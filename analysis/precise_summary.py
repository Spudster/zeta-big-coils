"""Collects the reports of the precise scans of one window into one page.

Usage:
    python analysis/precise_summary.py --dir results/precise_1e12 --out results/precise_scan_1e12

Reads every <letter>.json that analysis/precise_scan.py wrote into --dir and writes <out>.md and <out>.json:
the zero-count check of every run, the checks against mpmath and against the ZetaCoils scanner, and the closest pairs
of zeros (the places where the double-precision scanner gets into trouble).
"""
import argparse, glob, json, os, sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--where', default='10^12', help='the zero number the window starts at, written 10^12; printed in the title')
    ap.add_argument('--script', default='scripts/precise_1e12.ps1', help='the script that made the runs')
    a = ap.parse_args()
    where = a.where.replace('^', '').translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')).replace('¹⁰', '10', 1) if '^' in a.where else a.where
    runs = []
    for p in sorted(glob.glob(os.path.join(a.dir, '*.json'))):
        r = json.load(open(p)); r['name'] = os.path.splitext(os.path.basename(p))[0]
        runs.append(r)
    runs.sort(key=lambda r: r['first'])
    if not runs:
        sys.exit('no reports in ' + a.dir)
    coils = sum(r['count'] for r in runs)
    contiguous = all(runs[i]['first'] + runs[i]['count'] == runs[i + 1]['first'] for i in range(len(runs) - 1))
    val = [r['validate']['max_abs_diff'] for r in runs if r.get('validate')]
    npts = sum(len(r['validate']['points']) for r in runs if r.get('validate'))
    worst_block = max(r['numbering']['block_mean_max_abs'] for r in runs)
    dips = sum(len(r['close_pairs_at_dips']) for r in runs); odd = sum(len(r['dips_without_zero']) for r in runs)
    tiny = sorted((c for r in runs for c in r['tiny_coils']), key=lambda c: c['unfolded_gap'])
    L = [f'# Precise scan near zero #{where}: all runs', '',
         f'{len(runs)} runs, {coils:,} coils, from coil #{runs[0]["first"]:,} to #{runs[-1]["first"] + runs[-1]["count"] - 1:,}'
         + (' without a break.' if contiguous else ' (**the runs are not contiguous**).'),
         f'Computed by `analysis/precise_scan.py` (`{a.script}`); one report per run is in `' + a.dir.replace('\\', '/') + '/`.', '',
         '## Checks', '',
         f'- **Zero count.** In every run the sign of Z alternates between consecutive zeros, and the zero numbers agree with the smooth count: '
         f'over all runs, the mean offset of a block of {runs[0]["numbering"]["block"]} zeros is never larger than {worst_block:.4f} '
         '(a missed or doubled zero would shift every later block by 1).',
         f'- **Dips of |Z| without a sign change on the grid:** {dips} (each resolved into a close pair of zeros); dips where Z does not reach zero: {odd}.']
    if val:
        L.append(f'- **Z against mpmath** (`siegelz`, 30 digits) at {npts} random points over all runs: largest difference {max(val):.1e}.')
    ref = [r['reference'] for r in runs if r.get('reference') and 'zeros' in r['reference']]
    for f in ref:
        L.append(f'- **Against the 30-digit reference of the accuracy test** (`{f["file"]}`): {f["zeros"]} zeros agree within {f["zero_max"]:.1e}; '
                 f'flat length of {f["coils"]} coils within {f["flat_max"]:.1e}; reach within {f["reach_max"]:.1e}.')
    cmp_ = [(r['name'], r['compare']) for r in runs if r.get('compare')]
    if cmp_:
        rows = sum(c['rows'] for _, c in cmp_); agree = sum(c['agree'] for _, c in cmp_); loose = sum(c['agree_loosely'] for _, c in cmp_)
        mis = sum(c['mislabeled'] for _, c in cmp_)
        nst = sum(len(c['mislabeled_runs']) for _, c in cmp_)
        L.append(f'- **Against the ZetaCoils scanner** ({len(cmp_)} run(s), {rows:,} rows): {agree:,} rows lie between the same two zeros within '
                 f'{cmp_[0][1]["tight"]:g}; {loose:,} more with one zero placed less accurately; {mis:,} rows of the scanner are mislabeled, '
                 f'in {nst} stretch(es). So {agree + loose:,} rows describe the same coil in both.')
        bd = [(c['flat_big_differ'], c['flat_big_compared']) for _, c in cmp_ if 'flat_big_differ' in c]
        if bd:
            L.append(f'- **"Big" on the rows that agree:** by flat length it differs for {sum(b[0] for b in bd):,} of {sum(b[1] for b in bd):,} coils '
                     '(a coil is compared when it and both neighbours are among the agreeing rows).')
    secs = sum(r['seconds'] for r in runs)
    L.append(f'- **Time:** {secs / 60:.0f} minutes for all runs together ({secs / len(runs):.0f} seconds per run on average).')
    L += ['', '## Run by run', '',
          '| run | first coil | zeros found | largest block offset | Z vs mpmath | smallest unfolded gap | smallest reach | scanner rows: agree / loosely / mislabeled | "big" by flat length differs | seconds |',
          '|---|---|---|---|---|---|---|---|---|---|']
    for r in runs:
        c = r.get('compare')
        cs = f'{c["agree"]:,} / {c["agree_loosely"]:,} / {c["mislabeled"]:,}' if c else 'not run'
        bd = f'{c["flat_big_differ"]:,} of {c["flat_big_compared"]:,}' if c and 'flat_big_differ' in c else ''
        v = f'{r["validate"]["max_abs_diff"]:.1e}' if r.get('validate') else ''
        L.append(f'| {r["name"]} | {r["first"]:,} | {r["zeros_found"]:,} | {r["numbering"]["block_mean_max_abs"]:.4f} | {v} | '
                 f'{r["smallest_unfolded_gap"]:.4f} | {r["smallest_reach"]:.5f} | {cs} | {bd} | {r["seconds"]:.0f} |')
    # B of each run on its own: the scatter between runs is an error estimate that does not use the bootstrap
    if len(runs) >= 5 and all('B' in r for r in runs):
        L += ['', '## B run by run', '',
              'B of each run alone. The scatter between runs gives the error of the whole window without the bootstrap: '
              'standard deviation divided by the square root of the number of runs. "Trend" is the slope of B against the run number, '
              'which should be zero within its error.', '',
              '| size | ' + ' | '.join(r['name'] for r in runs) + ' | standard deviation | error of the mean | trend per run |',
              '|---|' + '---|' * (len(runs) + 3)]
        import math
        for key, title in (('flat', 'flat length'), ('len3', '3D length'), ('reach', 'reach'), ('gap', 'gap')):
            v = [r['B'][key] for r in runs]; n = len(v); m = sum(v) / n
            sd = math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1))
            xm = (n - 1) / 2; sxx = sum((i - xm) ** 2 for i in range(n))
            slope = sum((i - xm) * (x - m) for i, x in enumerate(v)) / sxx
            L.append(f'| {title} | ' + ' | '.join(f'{x:.4f}' for x in v) + f' | {sd:.4f} | {sd / math.sqrt(n):.4f} | {slope:+.5f} ± {sd / math.sqrt(sxx):.5f} |')
    L += ['', '## Closest pairs of zeros', '',
          'Coils with an unfolded gap under 0.03. The reach is the largest |Z| between the two zeros. Where it is below about 0.001, '
          'the double-precision scanner cannot tell the pair from its own rounding noise.', '',
          '| from zero # | t | unfolded gap | reach |', '|---|---|---|---|']
    L += [f'| {c["zero"]:,} | {c["t"]} | {c["unfolded_gap"]:.4f} | {c["reach"]:.5f} |' for c in tiny]
    if cmp_:
        L += ['', '## Scanner against precise values', '',
              'On the rows that lie between the same two zeros, scanner minus precise value (rms / largest):', '',
              '| run | zero position | flat length | 3D length | reach | mislabeled stretches (coil numbers) |', '|---|---|---|---|---|---|']
        for name, c in cmp_:
            st = '; '.join(f'{x:,} to {y:,}' for x, y in c['mislabeled_runs']) or 'none'
            if 'zero_diff_rms' in c:
                L.append(f'| {name} | {c["zero_diff_rms"]:.1e} / {c["zero_diff_max"]:.1e} | {c["flat_diff_rms"]:.1e} / {c["flat_diff_max"]:.1e} | '
                         f'{c["len3_diff_rms"]:.1e} / {c["len3_diff_max"]:.1e} | {c["reach_diff_rms"]:.1e} / {c["reach_diff_max"]:.1e} | {st} |')
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump(dict(runs=len(runs), coils=coils, contiguous=contiguous, worst_block=worst_block, dips=dips, dips_without_zero=odd,
                   validate_points=npts, validate_max=max(val) if val else None, tiny_coils=tiny,
                   compare={n: c for n, c in cmp_}), open(a.out + '.json', 'w'), indent=1)
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(L[:14]))


if __name__ == '__main__':
    main()
