"""How accurate is the scanner at a given height? Compares a ZetaCoils CSV with mpmath at 30 digits.

Usage:
    python analysis/accuracy_check.py data/acc_1e12.csv --coils 48 --procs 16 --out results/accuracy_1e12

What it does, for the first --coils coils of the file:
  1. Zero positions: refines each of the scanner's zeros with mpmath's siegelz (root of the true Z(t) next to the
     scanner's value) and reports the differences.
  2. Zero numbering: computes mpmath's zetazero(k) for the first zero of the file (slow at great heights; skipped
     if it does not finish within --zero-timeout seconds).
  3. Coil sizes: recomputes flat length and reach the way the scanner does (64 equal steps between the two zeros,
     x = Z cos(theta), y = -Z sin(theta)), but with the true zeros and the true Z, and reports the differences.
  4. What that means for B: how many neighbouring coils in the whole file have sizes closer than the measured
     error (only those comparisons could come out differently), and whether "big" comes out the same for the
     reference coils.
The scanner works in double precision. A double near t = 2.7e11 resolves 3e-5, and the phases theta and t ln n
(about 3e12) resolve 5e-4, so its Z(t) carries noise of about 1e-3 at zero number 10^12.

--precise: the file comes from analysis/precise_scan.py, which has no such noise. The check is the same; only the
wording of the report changes (the differences are then the rounding of the file: six decimals for the heights,
five for the sizes).
"""
import argparse, json, math, os, sys, time
import multiprocessing as mpc
import mpmath as mp

DPS = 30
SAMPLES = 64


def refine_zero(ts):
    """True zero of Z next to the scanner's value ts (a string). Returns a string with 12 decimals."""
    mp.mp.dps = DPS
    x = mp.mpf(ts)
    for d in ('2e-4', '1e-3', '5e-3'):
        lo, hi = x - mp.mpf(d), x + mp.mpf(d)
        zl, zh = mp.siegelz(lo), mp.siegelz(hi)
        if zl * zh < 0:
            for _ in range(60):          # Illinois-type bracketing; stops at 1e-10
                md = (lo * zh - hi * zl) / (zh - zl)
                zm = mp.siegelz(md)
                if zm == 0 or hi - lo < mp.mpf('1e-10'):
                    return mp.nstr(md, 24)
                if zl * zm < 0:
                    hi, zh = md, zm; zl = zl / 2
                else:
                    lo, zl = md, zm; zh = zh / 2
            return mp.nstr((lo + hi) / 2, 24)
    return None


def coil_sizes(args):
    """Flat length and reach of the coil between true zeros a and b (strings), sampled like the scanner."""
    a_s, b_s = args
    mp.mp.dps = DPS
    a, b = mp.mpf(a_s), mp.mpf(b_s)
    flat, reach, px, py = mp.mpf(0), mp.mpf(0), mp.mpf(0), mp.mpf(0)
    for j in range(SAMPLES + 1):
        t = a + (b - a) * j / SAMPLES
        z = mp.mpf(0) if j in (0, SAMPLES) else mp.siegelz(t)
        T = mp.siegeltheta(t)
        x, y = z * mp.cos(T), -z * mp.sin(T)
        if j > 0:
            flat += mp.sqrt((x - px) ** 2 + (y - py) ** 2)
        if abs(z) > reach:
            reach = abs(z)
        px, py = x, y
    return float(flat), float(reach)


def zetazero_worker(k):
    """mpmath's own k-th zero. Run at standard precision: at 30 digits mpmath 1.3.0 fails its internal convergence
    test at great heights (its root polish cannot reach the tolerance it sets for itself)."""
    mp.mp.dps = 15
    try:
        return ('ok', mp.nstr(mp.im(mp.zetazero(k)), 20))
    except Exception as e:   # report, don't lose the rest of the check
        return ('error', str(e).splitlines()[0][:160])


def read_rows(path):
    f = open(path)
    head = f.readline().strip().split(',')
    idx = {h: i for i, h in enumerate(head)}
    rows = []
    for line in f:
        p = line.strip().split(',')
        rows.append(dict(k=int(p[idx['coil_start_zero']]), a=p[idx['start_t']], b=p[idx['end_t']],
                         flat=float(p[idx['flat_length']]), reach=float(p[idx['reach']])))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('csv')
    ap.add_argument('--coils', type=int, default=48)
    ap.add_argument('--procs', type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument('--zero-timeout', type=int, default=900)
    ap.add_argument('--precise', action='store_true', help='the file was written by analysis/precise_scan.py')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    R = read_rows(a.csv)
    n = min(a.coils, len(R))
    t_start = time.time()
    zeros_s = [R[i]['a'] for i in range(n)] + [R[n - 1]['b']]
    part = a.out + '.partial.json'
    cache = json.load(open(part)) if os.path.exists(part) else {}
    if cache.get('zeros_s') != zeros_s:
        cache = {'zeros_s': zeros_s}
    with mpc.Pool(a.procs) as pool:
        zz = None if 'zetazero' in cache else pool.apply_async(zetazero_worker, (R[0]['k'],))
        if 'ref_zeros' not in cache:
            cache['ref_zeros'] = pool.map(refine_zero, zeros_s)
            json.dump(cache, open(part, 'w'))
        ref_zeros = cache['ref_zeros']
        if any(z is None for z in ref_zeros):
            sys.exit('no sign change of the true Z near one of the scanner zeros: ' + str([s for s, z in zip(zeros_s, ref_zeros) if z is None]))
        if 'sizes' not in cache:
            cache['sizes'] = pool.map(coil_sizes, [(ref_zeros[i], ref_zeros[i + 1]) for i in range(n)])
            json.dump(cache, open(part, 'w'))
        sizes = cache['sizes']
        if zz is not None:
            try:
                cache['zetazero'] = list(zz.get(timeout=max(1, a.zero_timeout - int(time.time() - t_start))))
                json.dump(cache, open(part, 'w'))
            except mpc.TimeoutError:
                pool.terminate()
    zz_status, zz_val = cache.get('zetazero', ['timeout', None])
    mp.mp.dps = DPS
    t0 = float(mp.mpf(R[0]['a']))
    N0 = math.log(t0 / (2 * math.pi)); spacing = 2 * math.pi / N0
    dz = [float(mp.mpf(s) - mp.mpf(z)) for s, z in zip(zeros_s, ref_zeros)]
    rf = [(R[i]['flat'] - sizes[i][0]) / sizes[i][0] for i in range(n)]
    rr = [(R[i]['reach'] - sizes[i][1]) / sizes[i][1] for i in range(n)]
    rms = lambda v: math.sqrt(sum(x * x for x in v) / len(v))
    amax = lambda v: max(abs(x) for x in v)
    # ordering: is each interior reference coil "big" by the scanner and by the reference?
    agree = {}
    for name, col in (('flat', 0), ('reach', 1)):
        same = 0
        for i in range(1, n - 1):
            s_big = R[i][name] > R[i - 1][name] and R[i][name] > R[i + 1][name]
            r_big = sizes[i][col] > sizes[i - 1][col] and sizes[i][col] > sizes[i + 1][col]
            same += (s_big == r_big)
        agree[name] = (same, n - 2)
    # The scanner's error is an absolute noise in Z (about 1e-3 here), so it is roughly the same for small and large
    # coils. Near-ties in the whole file: neighbours whose sizes differ by less than 5 x the rms absolute error.
    af = [R[i]['flat'] - sizes[i][0] for i in range(n)]
    ar = [R[i]['reach'] - sizes[i][1] for i in range(n)]
    ties = {}
    for name, err in (('flat', rms(af)), ('reach', rms(ar))):
        thr = 5 * err
        c = sum(1 for i in range(len(R) - 1) if abs(R[i][name] - R[i + 1][name]) < thr)
        ties[name] = (c, len(R) - 1, thr)
    lines = [f"# {'Accuracy check of the precise scan' if a.precise else 'Scanner accuracy check'}: {os.path.basename(a.csv)}", "",
             f"First zero #{R[0]['k']:,} at t = {R[0]['a']}; N0 = {N0:.2f}; mean spacing {spacing:.4f}. "
             f"Reference: mpmath siegelz at {DPS} digits. Coils checked: {n} of {len(R):,}.", "",
             "## Zero positions", "",
             f"- Scanner minus true zero, {n + 1} zeros: rms {rms(dz):.2e}, largest {amax(dz):.2e} "
             f"({amax(dz) / spacing:.1e} of the mean spacing).",
             "- The file gives the heights to six decimals, so differences of up to 5e-7 are its rounding." if a.precise else
             f"- A double-precision number near this t resolves {math.ulp(t0):.1e}, so the scanner cannot place a zero more finely than that."]
    if zz_status == 'timeout':
        lines.append(f"- Numbering: mpmath's zetazero({R[0]['k']}) did not finish within {a.zero_timeout} s, so the zero number was not confirmed independently.")
    elif zz_status == 'error':
        lines.append(f"- Numbering: mpmath's zetazero({R[0]['k']}) failed ({zz_val}), so the zero number was not confirmed independently.")
    else:
        d = float(mp.mpf(zz_val) - mp.mpf(ref_zeros[0]))
        lines.append(f"- Numbering: mpmath's zetazero({R[0]['k']}) = {zz_val}, which differs from the refined first zero by {d:.1e}. "
                     + ("The zero number is confirmed." if abs(d) < spacing / 100 else "**The zero number does NOT match.**"))
    lines += ["", "## Coil sizes", "",
              ("Difference, file minus reference, over the checked coils. The file gives the sizes to five decimals, so absolute "
               "differences of up to 5e-6 are its rounding; that is a visible fraction only of the tiniest coils." if a.precise else
               "Difference, scanner minus reference, over the checked coils. The absolute difference is the meaningful one: "
               "the scanner's noise in Z is about the same size everywhere, so it is a large fraction only of the tiniest coils."), "",
              "| size | absolute: rms | absolute: largest | absolute: mean (bias) | relative: rms | relative: largest |", "|---|---|---|---|---|---|",
              f"| flat length | {rms(af):.1e} | {amax(af):.1e} | {sum(af) / n:+.1e} | {rms(rf):.1e} | {amax(rf):.1e} |",
              f"| reach | {rms(ar):.1e} | {amax(ar):.1e} | {sum(ar) / n:+.1e} | {rms(rr):.1e} | {amax(rr):.1e} |", "",
              f"The smallest reference coil checked has reach {min(s[1] for s in sizes):.4f}; the median reach in the whole file is "
              f"{sorted(r['reach'] for r in R)[len(R) // 2]:.2f}.", "",
              "## What it means for B", "",
              f"- \"Big\" comes out the same from the scanner and from the reference for {agree['flat'][0]} of {agree['flat'][1]} coils (flat length) "
              f"and {agree['reach'][0]} of {agree['reach'][1]} (reach).",
              f"- In the whole file, {ties['flat'][0]} of {ties['flat'][1]:,} neighbouring pairs have flat lengths within {ties['flat'][2]:.1e} "
              f"(5 times the rms absolute error) of each other, and {ties['reach'][0]} of {ties['reach'][1]:,} have reaches within {ties['reach'][2]:.1e}. "
              "Only those comparisons could come out differently, and errors in the two directions largely cancel.", "",
              "## Per coil", "",
              "| zero # | scanner − true zero | flat: scanner | flat: reference | rel. diff | reach: scanner | reach: reference | rel. diff |",
              "|---|---|---|---|---|---|---|---|"]
    for i in range(n):
        lines.append(f"| {R[i]['k']:,} | {dz[i]:+.1e} | {R[i]['flat']:.5f} | {sizes[i][0]:.5f} | {rf[i]:+.1e} | {R[i]['reach']:.5f} | {sizes[i][1]:.5f} | {rr[i]:+.1e} |")
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    json.dump(dict(first_zero=R[0]['k'], N0=N0, n=n, zero_rms=rms(dz), zero_max=amax(dz), flat_rms=rms(rf), flat_max=amax(rf),
                   reach_rms=rms(rr), reach_max=amax(rr), zetazero=[zz_status, zz_val], ref_zeros=ref_zeros, ref_sizes=sizes), open(a.out + '.json', 'w'), indent=1)
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(lines[:26]))


if __name__ == '__main__':
    main()
