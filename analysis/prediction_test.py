"""Test of the predictions for B near zero #10^12 (note, section 6), near zero #10^13 (note, section 10) and
near zero #10^14 (note, section 11) against the windows scanned there.

Usage:
    python analysis/prediction_test.py --window results/z1e12  --out results/z1e12_test     (the planned 300,000 coils)
    python analysis/prediction_test.py --window results/phase2 --out results/z1e12x_test    (the whole window)
    python analysis/prediction_test.py --window results/phase2 --test-from 10000000000000 --out results/z1e13_test
    python analysis/prediction_test.py --window results/phase2 --test-from 100000000000000 --out results/z1e14_test

--test-from is the zero number the tested window starts at (default 10^12). The predictions come from the windows
below that number only. For #10^13 and #10^14 the note announced the two fitted forms, for flat length, reach and
the gaps; it announced no two-part prediction there, so none is computed. For those windows the report also shows
what the fits of the earlier stages give at the new height; those are marked as not announced.

Reads:
    <window>_flat.json, <window>_reach.json, <window>_gap.json    statistics from analysis/stats.py; the row that
                                                                  starts at zero #10^12 or higher is the one tested
    results/phase2_<size>.json                                    the windows below zero #10^12
    results/cue.json                                              random matrices (for the CUE limit)
    results/slow_wave_cut.json                                    the slow-wave analysis
The predictions are recomputed here from the windows below zero #10^12 only, in the same way as
analysis/fit_alpha.py and analysis/slow_wave_cut.py, so they cannot depend on the window that is tested. They are
evaluated at that window's own N0. They reproduce the numbers printed in draft 2 of the note, which was committed
before the scan.

The three descriptions of the shortfall d = (CUE limit) - B:
    A  d = a/N0 + b/N0^2
    B  d = a/N0^2 + b/N0^3
    C  the two-part picture: B = L - (slow-wave part at this height), with the remainder staying where it is

The error of "measured minus predicted B". The measured B has its own error. A fitted form predicts
B = Binf - g.beta, where beta comes from the lower windows' shortfalls Binf - B_i; so the prediction is a linear
combination of the lower windows' B_i and of Binf, and its variance follows from their errors (the windows are
independent; the error of Binf is one shared number). The two-part prediction does not involve Binf at all.
"""
import argparse, json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from fit_alpha import cue_limit, chi2_sf, zero_name, TESTS, PREDICTED_IN
from slow_wave_cut import two_part, NEW_FROM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORMS = (('a/N₀ + b/N₀²', (-1.0, -2.0)), ('a/N₀² + b/N₀³', (-2.0, -3.0)))
DRAFT_OF = {10 ** 13: 3, 10 ** 14: 4}      # the draft of the note that recorded the predictions for the window


def lower_rows(key, T=NEW_FROM):
    Z = sorted(json.load(open(os.path.join(ROOT, 'results', f'phase2_{key}.json'))), key=lambda r: r['N0'])
    return [r for r in Z if r['first_zero'] < T]


def tested_row(prefix, key, T=NEW_FROM):
    """The window that starts at zero number T (the next test window starts at 10 T)."""
    rows = [r for r in json.load(open(f'{prefix}_{key}.json')) if T <= r['first_zero'] < 10 * T]
    if len(rows) != 1:
        sys.exit(f'{prefix}_{key}.json: expected one window from zero #{T:,} on, found {len(rows)}')
    return rows[0]


def predictions(key, N0new, with_two_part=True, drop_first=False, T=NEW_FROM):
    C = json.load(open(os.path.join(ROOT, 'results', 'cue.json')))
    Binf, Binf_se = cue_limit(C, key)
    Z = lower_rows(key, T)
    if drop_first:
        Z = [r for r in Z if r['first_zero'] != 1]
    N0 = np.array([r['N0'] for r in Z]); B = np.array([r['B'] for r in Z]); se = np.array([r['se_B'] for r in Z])
    d = Binf - B
    Ci = np.linalg.inv(np.diag(se ** 2) + Binf_se ** 2)
    out = []
    for name, pw in FORMS:
        X = np.vstack([N0 ** pw[0], N0 ** pw[1]]).T
        cb = np.linalg.inv(X.T @ Ci @ X)
        g = np.array([N0new ** pw[0], N0new ** pw[1]])
        a = g @ cb @ X.T @ Ci                       # predicted shortfall = a . d
        dp = float(a @ d); r = d - X @ (cb @ X.T @ Ci @ d)
        dse = float(math.sqrt(g @ cb @ g))          # error of the predicted shortfall, as quoted in the note
        # predicted B = Binf (1 - sum a) + a . B_i
        Bse = float(math.sqrt((a ** 2 * se ** 2).sum() + Binf_se ** 2 * (1 - a.sum()) ** 2))
        out.append(dict(name=name, shortfall=dp, se=dse, B=Binf - dp, B_se=Bse, chi2_fit=float(r @ Ci @ r), dof_fit=len(Z) - 2))
    if with_two_part:
        S = json.load(open(os.path.join(ROOT, 'results', 'slow_wave_cut.json')))
        tp = two_part(S, key, lower_only=True)
        if tp is not None:
            p = min(S['predict'], key=lambda q: abs(q['N0'] - N0new))
            part, part_se = p['part'][key]['d'], p['part'][key]['se']
            Bp = tp['L'] - part
            bse = math.hypot(tp['se_zeta'], max(tp['se_cue'], part_se))     # as in slow_wave_cut.py: the CUE errors are shared
            out.append(dict(name='two-part picture with a fixed remainder (section 9.3)', shortfall=Binf - Bp, se=math.hypot(bse, Binf_se),
                            B=Bp, B_se=bse, N0_of_part=p['N0'], chi2_fit=tp['chi2'], dof_fit=tp['dof']))
    return Binf, Binf_se, len(Z), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--window', required=True, help='prefix of the stats files that hold the tested window: <prefix>_flat.json and so on')
    ap.add_argument('--out', required=True)
    ap.add_argument('--test-from', type=int, default=NEW_FROM, help='zero number the tested window starts at')
    a = ap.parse_args()
    T = a.test_from; first = T == NEW_FROM; zn = zero_name(T)
    res = {}
    if first:
        L = ['# The predictions for zero #10¹² against the window scanned there', '',
             'Draft 2 of the note (section 6) gave three predictions for flat length and reach before the window existed. '
             'Here they are recomputed from the windows below zero #10¹² only and compared with the measurement. '
             'Shortfall means the random-matrix limit minus zeta\'s B.', '']
    else:
        L = [f'# The predictions for zero #{zn} against the window scanned there', '',
             f'Draft {DRAFT_OF[T]} of the note (section {PREDICTED_IN[T]}, "The next test") gave two predictions each for flat length, reach and the gaps before the '
             f'window existed, and fixed its size. Here they are recomputed from the windows below zero #{zn} only and compared with the '
             'measurement. Shortfall means the random-matrix limit minus zeta\'s B.', '']
    for key, title in (('flat', 'Flat length'), ('reach', 'Reach'), ('gap', 'Gaps (control)')):
        if not os.path.exists(f'{a.window}_{key}.json'):
            continue
        W = tested_row(a.window, key, T)
        Binf, Binf_se, nwin, P = predictions(key, W['N0'], with_two_part=first and key != 'gap', T=T)
        d_meas = Binf - W['B']
        files = W['file'].split('+')
        src = f'`{files[0]}`' if len(files) == 1 else f'`{files[0]}` to `{files[-1]}` ({len(files)} files)'
        L += [f'## {title}', '']
        if key == 'gap' and first:
            L += ['The note gave no prediction for the gaps. The two fitted forms below were in the fit report of the lower windows '
                  '(`phase2_alpha_gap.md`), so the comparison is fair, but it was not announced.', '']
        L += [f'Tested window: {src}, {W["n"]:,} coils from zero #{W["first_zero"]:,}, N₀ = {W["N0"]:.3f}. '
              f'**B = {W["B"]:.4f} ± {W["se_B"]:.4f}**. Random-matrix limit {Binf:.4f} ± {Binf_se:.4f}, so the shortfall is '
              f'**{d_meas:.4f} ± {math.hypot(W["se_B"], Binf_se):.4f}**. Predictions from the {nwin} windows below zero #{zn}.', '',
              '| description | predicted B | predicted shortfall | measured minus predicted B | in standard errors |', '|---|---|---|---|---|']
        rows = []
        for p in P:
            comb = math.hypot(W['se_B'], p['B_se'])
            z = (W['B'] - p['B']) / comb
            rows.append(dict(p, diff=W['B'] - p['B'], comb=comb, z=z, p_two_sided=chi2_sf(z * z, 1)))
            L.append(f'| {p["name"]} | {p["B"]:.4f} | {p["shortfall"]:.4f} ± {p["se"]:.4f} | {W["B"] - p["B"]:+.4f} ± {comb:.4f} | {z:+.1f} |')
        zl = (W['B'] - Binf) / math.hypot(W['se_B'], Binf_se)
        L.append(f'| no shortfall (the random-matrix limit itself) | {Binf:.4f} | 0 | {W["B"] - Binf:+.4f} ± {math.hypot(W["se_B"], Binf_se):.4f} | {zl:+.1f} |')
        L += ['', 'The error of "measured minus predicted" combines the tested window\'s own error with the error of the prediction '
              '(the errors of the lower windows carried through the fit, and the error of the random-matrix limit where it enters).', '']
        # robustness: the choice between the two fitted forms leaned on the wide lowest window (note, section 6)
        _, _, nwin2, P2 = predictions(key, W['N0'], with_two_part=False, drop_first=True, T=T)
        L += [f'The same two forms fitted without the lowest window (zeros 1–500k), that is, to {nwin2} windows. '
              'These were not the announced predictions; they show how much the outcome leans on that window.', '',
              '| description | predicted B | predicted shortfall | measured minus predicted B | in standard errors |', '|---|---|---|---|---|']
        rows2 = []
        for p in P2:
            comb = math.hypot(W['se_B'], p['B_se'])
            z = (W['B'] - p['B']) / comb
            rows2.append(dict(p, diff=W['B'] - p['B'], comb=comb, z=z))
            L.append(f'| {p["name"]} | {p["B"]:.4f} | {p["shortfall"]:.4f} ± {p["se"]:.4f} | {W["B"] - p["B"]:+.4f} ± {comb:.4f} | {z:+.1f} |')
        L.append('')
        extra = {}
        if not first:
            # the fits of the earlier stages, carried up to this height. The first of them (windows below zero #10^12) is
            # what Figure 2 of the note shows.
            rows3, earlier = [], {}
            for Tp in [Tq for Tq in TESTS if Tq < T]:
                since = [Tq for Tq in TESTS if Tp <= Tq < T]           # the test windows that had already tested these fits
                had = (f'the window at zero #{zero_name(since[0])} had already tested them once.' if len(since) == 1 else
                       'the windows at zeros ' + ' and '.join('#' + zero_name(Tq) for Tq in since) + ' had already tested them.')
                _, _, nwin3, P3 = predictions(key, W['N0'], with_two_part=Tp == NEW_FROM and key != 'gap', T=Tp)
                what = ('The descriptions of the first test' if Tp == NEW_FROM else f'The two forms of the test at zero #{zero_name(Tp)}')
                if earlier or rows3:
                    L.append('')
                L += [f'{what}, fitted to the {nwin3} windows below zero #{zero_name(Tp)} only and carried up to this '
                      f'height. These were not the announced predictions either: {had}', '',
                      '| description | predicted B | predicted shortfall | measured minus predicted B | in standard errors |', '|---|---|---|---|---|']
                rows_p = []
                for p in P3:
                    comb = math.hypot(W['se_B'], p['B_se'])
                    z = (W['B'] - p['B']) / comb
                    rows_p.append(dict(p, diff=W['B'] - p['B'], comb=comb, z=z))
                    L.append(f'| {p["name"]} | {p["B"]:.4f} | {p["shortfall"]:.4f} ± {p["se"]:.4f} | {W["B"] - p["B"]:+.4f} ± {comb:.4f} | {z:+.1f} |')
                if Tp == NEW_FROM:
                    rows3 = rows_p
                else:
                    earlier[str(Tp)] = rows_p
            # the step from the highest window below: the random-matrix limit drops out of this difference
            V = lower_rows(key, T)[-1]
            step, step_se = W['B'] - V['B'], math.hypot(W['se_B'], V['se_B'])
            L += ['', f'**The step from the window below.** The highest window below this one starts at zero #{V["first_zero"]:,} '
                  f'(N₀ = {V["N0"]:.3f}) and has B = {V["B"]:.4f} ± {V["se_B"]:.4f}. B is higher here by {step:+.4f} ± {step_se:.4f} '
                  f'({step / step_se:+.1f} standard errors). The random-matrix limit does not enter this difference.', '']
            extra = dict(first_test_fits=rows3, step_from_window_below=dict(first_zero=V['first_zero'], N0=V['N0'], B=V['B'], se_B=V['se_B'],
                                                                           step=step, se=step_se))
            if earlier:
                extra['earlier_fits'] = earlier
        res[key] = dict(window=W, Binf=Binf, Binf_se=Binf_se, shortfall=d_meas, shortfall_se=math.hypot(W['se_B'], Binf_se), predictions=rows,
                        without_lowest_window=rows2, z_limit=zl, **extra)
    open(a.out + '.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump(res, open(a.out + '.json', 'w'), indent=1)
    sys.stdout.reconfigure(errors='replace')
    print('\n'.join(L))


if __name__ == '__main__':
    main()
