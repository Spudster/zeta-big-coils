"""Figures for docs/note.md. Everything is drawn from files in results/; nothing is typed in by hand.
Figure 5 needs results/slow_wave_cut.json (analysis/slow_wave_cut.py).

Usage:
    python analysis/figures.py            (writes results/fig1_overview.png ... fig7_third_test.png)

Colours follow the entity in every figure: zeta = blue, random matrices (CUE) = orange, hybrid model = aqua.
Fitted curves and reference lines are grey ink with a direct label. One y-axis per plot.
"""
import json, math, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(__file__))
from fit_alpha import cue_limit, gls, n0_of_zero, NEW_FROM, zero_name
from hybrid_report import zeta_at
from slow_wave_cut import two_part

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, 'results')
SURFACE, INK, INK2, MUTED, GRID, AXIS = '#fcfcfb', '#0b0b0b', '#52514e', '#898781', '#e1e0d9', '#c3c2b7'
ZETA, CUE, HYB = '#2a78d6', '#eb6834', '#1baf7a'

plt.rcParams.update({
    'font.family': ['Segoe UI', 'DejaVu Sans'], 'font.size': 9.5,
    'figure.facecolor': SURFACE, 'axes.facecolor': SURFACE, 'savefig.facecolor': SURFACE,
    'axes.edgecolor': AXIS, 'axes.linewidth': 0.8, 'axes.labelcolor': INK2, 'axes.titlecolor': INK,
    'axes.titlesize': 11, 'axes.titleweight': 'semibold', 'axes.titlelocation': 'left', 'axes.titlepad': 10,
    'xtick.color': MUTED, 'ytick.color': MUTED, 'xtick.labelcolor': INK2, 'ytick.labelcolor': INK2,
    'xtick.major.size': 3, 'ytick.major.size': 0, 'xtick.minor.size': 0,
    'axes.grid': True, 'axes.grid.axis': 'y', 'grid.color': GRID, 'grid.linewidth': 0.8, 'grid.linestyle': '-',
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.spines.left': False,
    'legend.frameon': False, 'legend.fontsize': 8.5, 'legend.labelcolor': INK2,
})


def load(name):
    return json.load(open(os.path.join(RES, name)))


def dots(ax, x, y, se, color, label, filled=True, marker='o', z=4, ms=7.5):
    ax.errorbar(x, y, yerr=se, fmt='none', ecolor=color, elinewidth=1.2, zorder=z)
    ax.plot(x, y, linestyle='none', marker=marker, markersize=ms, zorder=z + 1, label=label,
            markerfacecolor=color if filled else SURFACE, markeredgecolor=SURFACE if filled else color,
            markeredgewidth=1.4 if filled else 1.6)


def save(fig, name):
    fig.savefig(os.path.join(RES, name), dpi=200, bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)
    print('wrote results/' + name)


def fig1_overview():
    """CUE's B against matrix size, with zeta placed at N0 and at the BBLM effective size."""
    C = load('cue.json'); Z = sorted(load('phase2_flat.json'), key=lambda r: r['N0'])
    Binf, _ = cue_limit(C, 'flat')
    cN = np.array([r['N'] for r in C if r['N'] >= 3], float)
    cB = np.array([r['flat']['B'] for r in C if r['N'] >= 3]); cse = np.array([r['flat']['se_B'] for r in C if r['N'] >= 3])
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.axhline(2.0, color=AXIS, lw=1.0, zorder=1)
    ax.text(100, 2.003, 'independent sizes: exactly 2', ha='right', va='bottom', color=MUTED, fontsize=8.5)
    ax.plot(cN, cB, color=CUE, lw=2, zorder=3, solid_capstyle='round')
    dots(ax, cN, cB, cse, CUE, 'Random matrices (CUE), matrix size N')
    zN0 = np.array([r['N0'] for r in Z]); zB = np.array([r['B'] for r in Z]); zse = np.array([r['se_B'] for r in Z])
    dots(ax, zN0, zB, zse, ZETA, 'Zeta, placed at N₀ = ln(t/2π)')
    dots(ax, np.array([r['Neff'] for r in Z]), zB, zse, ZETA, 'Zeta, placed at the effective size of [BBLM]', filled=False)
    ax.text(1.012, Binf, f'limit {Binf:.4f}', transform=ax.get_yaxis_transform(), ha='left', va='center', color=INK2, fontsize=8.5)
    ax.set_xscale('log'); ax.set_xlim(2.1, 106); ax.set_ylim(1.985, 2.215)
    ax.set_xticks([3, 4, 6, 10, 20, 40, 96]); ax.set_xticklabels(['3', '4', '6', '10', '20', '40', '96'])
    ax.set_xlabel('matrix size N (log scale)'); ax.set_ylabel('B, flat length')
    ax.set_title('Neither choice of matrix size puts zeta on the random-matrix curve')
    ax.legend(loc='lower right', bbox_to_anchor=(1.0, 0.2))
    save(fig, 'fig1_overview.png')


def two_term_fits(Z, Binf, Binf_se, with_cov=False):
    N0 = np.array([r['N0'] for r in Z]); B = np.array([r['B'] for r in Z]); se = np.array([r['se_B'] for r in Z])
    cov = np.diag(se ** 2) + Binf_se ** 2
    bA, cA, _ = gls(np.vstack([N0 ** -1.0, N0 ** -2.0]).T, Binf - B, cov)
    bB, cB, _ = gls(np.vstack([N0 ** -2.0, N0 ** -3.0]).T, Binf - B, cov)
    return (bA, cA, bB, cB) if with_cov else (bA, bB)


def fig2_height():
    """Zeta's B against height. The three curves are fitted to the windows below zero number 10^12 only and extended
    upwards; the windows from 10^12 on, scanned afterwards, are the tests (note, sections 10 to 12)."""
    C = load('cue.json'); Z = sorted(load('phase2_flat.json'), key=lambda r: r['N0'])
    low = [r for r in Z if r['first_zero'] < NEW_FROM]; new = [r for r in Z if r['first_zero'] >= NEW_FROM]
    Binf, Binf_se = cue_limit(C, 'flat')
    bA, bB = two_term_fits(low, Binf, Binf_se)
    xmax = max(28.2, max(r['N0'] for r in Z) + 1.5)
    x = np.linspace(9.4, xmax, 300)
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    ax.axhline(Binf, color=CUE, lw=2, zorder=2, label='Random matrices (CUE), large-N limit')
    yA = Binf - (bA[0] / x + bA[1] / x ** 2); yB = Binf - (bB[0] / x ** 2 + bB[1] / x ** 3)
    ax.plot(x, yA, color=INK2, lw=1.6, zorder=3, label='Fitted below #10¹²: deficit = a/N₀ + b/N₀²')
    ax.plot(x, yB, color=INK2, lw=1.6, ls=(0, (5, 3)), zorder=3, label='Fitted below #10¹²: deficit = a/N₀² + b/N₀³')
    # the two-part picture of section 9: a fixed level minus the slow-wave part, which is derived from CUE alone.
    # It is drawn from the top of the lowest window, where that window's cut is set (the window itself is wide and
    # is plotted at its mean height).
    S = load('slow_wave_cut.json'); tp = two_part(S, 'flat', lower_only=True)
    xC = x[x >= min(w['N0top'] for w in S['windows'])]
    yC = tp['L'] - tp['q'] * (S['fraction'] * math.log(2) / xC) ** 2
    ax.plot(xC, yC, color=INK2, lw=1.6, ls=(0, (1, 2.2)), zorder=3, label='Section 9: slow-wave part plus a fixed remainder')
    zN0 = np.array([r['N0'] for r in low]); zB = np.array([r['B'] for r in low]); zse = np.array([r['se_B'] for r in low])
    dots(ax, zN0, zB, zse, ZETA, f'Zeta, the {len(low)} windows the curves were fitted to (±1 standard error)')
    if new:
        nN0 = np.array([r['N0'] for r in new]); nB = np.array([r['B'] for r in new]); nse = np.array([r['se_B'] for r in new])
        lab = (f"Zeta from zero #10¹², {new[0]['n']:,} coils, scanned afterwards (the test)" if len(new) == 1 else
               'Zeta, the windows scanned afterwards as tests')
        dots(ax, nN0, nB, nse, ZETA, lab, marker='D', ms=6.5)
        if len(new) > 1:
            for r in new:
                e = len(str(r['first_zero'])) - 1
                # below the diamond, and below the a/N0 + b/N0^2 curve where that curve would cross the label
                ylab = min(r['B'] - 0.0045, Binf - (bA[0] / r['N0'] + bA[1] / r['N0'] ** 2) - 0.0008)
                ax.text(r['N0'], ylab, 'zero #10' + str(e).translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹')),
                        ha='center', va='top', color=INK2, fontsize=8.5)
    if len(new) < 2:
        x13 = n0_of_zero(1e13)
        ax.plot([x13, x13], [2.1215, 2.1235], color=MUTED, lw=1.0, zorder=1)
        ax.text(x13, 2.1245, 'zero #10¹³', ha='center', va='bottom', color=MUTED, fontsize=8.5)
    ax.text(zN0[0] + 0.25, zB[0] - 0.0012, 'zeros 1–500k', ha='left', va='top', color=INK2, fontsize=8.5)
    ax.text(zN0[-1] + 0.3, zB[-1] - 0.0022, 'from zero #10¹⁰', ha='left', va='top', color=INK2, fontsize=8.5)
    ax.set_xlim(9.2, xmax + 0.2); ax.set_ylim(2.121, 2.197)
    ax.set_xlabel('height, N₀ = ln(t/2π)'); ax.set_ylabel('B, flat length')

    def nearest_is_first(r):
        """Is the a/N0 + b/N0^2 curve the nearest of the three at this window?"""
        n0 = r['N0']
        c = [Binf - (bA[0] / n0 + bA[1] / n0 ** 2), Binf - (bB[0] / n0 ** 2 + bB[1] / n0 ** 3),
             tp['L'] - tp['q'] * (S['fraction'] * math.log(2) / n0) ** 2]
        return int(np.argmin(np.abs(np.array(c) - r['B']))) == 0

    if len(new) < 2:
        ax.set_title('Of three curves fitted lower down, the window at zero #10¹² lands on the 1/N₀ one')
    elif all(nearest_is_first(r) for r in new):
        ax.set_title('Of three curves fitted below zero #10¹², the later windows lie nearest the 1/N₀ one')
    else:
        ax.set_title('Three curves fitted below zero #10¹², and the windows scanned afterwards')
    ax.legend(loc='upper left', bbox_to_anchor=(0.0, 0.9))
    save(fig, 'fig2_height.png')


def fig3_deficits():
    """Deficit below the CUE limit for coil sizes and for the zero gaps, log-log."""
    C = load('cue.json')
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    first = {}
    for size, lab, filled, marker in (('flat', 'Coil size (flat length)', True, 'o'), ('gap', 'Zero gaps (control)', False, 's')):
        Z = sorted(load(f'phase2_{size}.json'), key=lambda r: r['N0'])
        Binf, Binf_se = cue_limit(C, size)
        N0 = np.array([r['N0'] for r in Z]); d = Binf - np.array([r['B'] for r in Z])
        se = np.sqrt(np.array([r['se_B'] for r in Z]) ** 2 + Binf_se ** 2)
        dots(ax, N0, d, se, ZETA, lab, filled=filled, marker=marker)
        first[size] = (N0[0], d[0]); last = float(N0[-1])
    x = np.array([first['flat'][0], last])
    x0, d0 = first['flat']
    for p, lab, dy in ((1, 'slope of 1/N₀', 1.0), (2, 'slope of 1/N₀²', 1.0)):
        y = 1.22 * d0 * (x / x0) ** -p
        ax.plot(x, y, color=AXIS, lw=1.4, zorder=1)
        ax.text(x[-1] * 1.012, y[-1], lab, ha='left', va='center', color=MUTED, fontsize=8.5)
    ax.set_xscale('log'); ax.set_yscale('log'); ax.set_xlim(9.3, 29.5); ax.set_ylim(0.0042, 0.1)
    ax.set_xticks([10, 12, 14, 16, 18, 20, 24, 27]); ax.set_xticklabels(['10', '12', '14', '16', '18', '20', '24', '27'])
    ax.set_yticks([0.005, 0.01, 0.02, 0.05, 0.1]); ax.set_yticklabels(['0.005', '0.01', '0.02', '0.05', '0.1'])
    ax.minorticks_off()
    ax.set_xlabel('height, N₀ = ln(t/2π) (log scale)'); ax.set_ylabel('deficit: CUE limit − zeta B (log scale)')
    ax.set_title('The zero gaps alone also fall short of the random-matrix value')
    ax.legend(loc='lower left')
    save(fig, 'fig3_deficits.png')


def fig4_hybrid():
    """Hybrid model B against the Euler-product length X at three heights, with zeta and the CUE limit."""
    C = load('cue.json'); Z = load('phase2_flat.json'); R = load('hybrid_scan.json')
    Binf, _ = cue_limit(C, 'flat')
    heights = [10.0, 15.0, 20.0]
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 3.5), sharey=True)
    for ax, N0 in zip(axes, heights):
        rows = sorted([r for r in R if r['nmode'] == 'match' and r['weight'] == 'smooth' and r['N0'] == N0], key=lambda r: r['X'])
        X = np.array([r['X'] for r in rows]); B = np.array([r['flat']['B'] for r in rows]); se = np.array([r['flat']['se_B'] for r in rows])
        zb, zse = zeta_at(Z, N0)
        ax.axhline(Binf, color=CUE, lw=2, zorder=2, label='Random matrices (CUE), large-N limit')
        ax.axhspan(zb - zse, zb + zse, color=ZETA, alpha=0.12, lw=0, zorder=1)
        ax.axhline(zb, color=ZETA, lw=2, zorder=2, label='Zeta at this height (band: ±1 standard error)')
        ax.plot(X, B, color=HYB, lw=2, zorder=3, solid_capstyle='round')
        dots(ax, X, B, se, HYB, 'Hybrid model, primes up to X')
        ax.set_xscale('log'); ax.set_xlim(0.75, 135)
        ax.set_xticks([1, 3, 10, 30, 100]); ax.set_xticklabels(['1', '3', '10', '30', '100']); ax.minorticks_off()
        ax.set_title(f'N₀ = {N0:g}', fontsize=10, pad=6)
        ax.set_xlabel('X (log scale); X = 1 means no primes')
    axes[0].set_ylabel('B, flat length'); axes[0].set_ylim(2.005, 2.215)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc='lower center', ncol=3, bbox_to_anchor=(0.5, -0.09))
    fig.suptitle('The hybrid model has no single answer: its B falls as more primes are included',
                 x=0.065, ha='left', color=INK, fontsize=11, fontweight='semibold', y=1.02)
    fig.subplots_adjust(wspace=0.08)
    save(fig, 'fig4_hybrid.png')


def fig5_slow_waves():
    """Plain CUE, CUE without the waves slower than zeta's slowest (the prime 2's), and zeta. B from rebuilt flat length."""
    R = load('slow_wave_cut.json'); W = R['windows']
    c = R['cue_plain']['flat']
    N0 = np.array([w['N0'] for w in W])
    zB = np.array([w['zeta']['plain']['flat']['B'] for w in W]); zse = np.array([w['zeta']['plain']['flat']['se'] for w in W])
    cB = np.array([w['cue_cut']['flat']['B'] for w in W]); cse = np.array([w['cue_cut']['flat']['se'] for w in W])
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    ax.axhline(c['B'], color=CUE, lw=2, zorder=2, label='Random matrices (CUE), all waves')
    ax.plot(N0, cB, color=CUE, lw=1.2, zorder=3)
    dots(ax, N0, cB, cse, CUE, 'Random matrices without the waves slower than the prime-2 wave', filled=False)
    dots(ax, N0, zB, zse, ZETA, 'Zeta (±1 standard error)')
    # the two parts of the shortfall, marked between the first two windows
    xa = 0.5 * (N0[0] + N0[1])
    ya = [np.interp(xa, N0, zB), np.interp(xa, N0, cB), c['B']]
    for lo, hi, lab in ((ya[1], ya[2], 'waves zeta cannot have'), (ya[0], ya[1], 'remainder, not explained')):
        ax.annotate('', xy=(xa, hi - 0.0012), xytext=(xa, lo + 0.0012), zorder=1,
                    arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1.0, shrinkA=0, shrinkB=0))
        ax.text(xa + 0.22, 0.5 * (lo + hi) + 0.002, lab, ha='left', va='center', color=INK2, fontsize=8.5)
    ax.set_xlim(9.2, float(N0.max()) + 0.9); ax.set_ylim(2.119, 2.2)
    ax.set_xlabel('height, N₀ = ln(t/2π)'); ax.set_ylabel('B, flat length rebuilt from the zeros')
    ax.set_title('Without the slow waves zeta lacks, random matrices come closer to zeta, not onto it')
    ax.legend(loc='lower right')
    save(fig, 'fig5_slow_waves.png')


def test_figure(T, fname, x0, x1, ylo):
    """A test fixed in advance: the two two-term forms fitted to the windows below zero number T, with the error of
    what they predict, and the window scanned there afterwards. Upper heights only (x0 to x1)."""
    C = load('cue.json'); Z = sorted(load('phase2_flat.json'), key=lambda r: r['N0'])
    low = [r for r in Z if r['first_zero'] < T]; new = [r for r in Z if T <= r['first_zero'] < 10 * T]
    if not new:
        print(f'{fname}: no window from zero number {T:,} yet, skipped'); return
    Binf, Binf_se = cue_limit(C, 'flat')
    bA, cA, bB, cB = two_term_fits(low, Binf, Binf_se, with_cov=True)
    x = np.linspace(x0, x1, 300)
    fig, ax = plt.subplots(figsize=(7.4, 4.5))
    ax.axhline(Binf, color=CUE, lw=2, zorder=2, label='Random matrices (CUE), large-N limit')
    at = []
    for beta, cb, pw, ls, name in ((bA, cA, (-1.0, -2.0), '-', 'a/N₀ + b/N₀²'), (bB, cB, (-2.0, -3.0), (0, (5, 3)), 'a/N₀² + b/N₀³')):
        G = np.vstack([x ** pw[0], x ** pw[1]]).T
        y = Binf - G @ beta; e = np.sqrt(np.einsum('ij,jk,ik->i', G, cb, G))
        ax.fill_between(x, y - e, y + e, color=INK2, alpha=0.13, lw=0, zorder=1)
        ax.plot(x, y, color=INK2, lw=1.6, ls=ls, zorder=3)
        ax.text(x[-1] + 0.12, y[-1], name, ha='left', va='center', color=INK2, fontsize=8.5)
        at.append(Binf - (beta[0] * new[0]['N0'] ** pw[0] + beta[1] * new[0]['N0'] ** pw[1]))     # the curve at the tested window
    keep = [r for r in low if r['N0'] > x[0]]
    dots(ax, np.array([r['N0'] for r in keep]), np.array([r['B'] for r in keep]), np.array([r['se_B'] for r in keep]), ZETA,
         f'Zeta, windows the curves were fitted to (the upper {len(keep)} of {len(low)}; ±1 standard error)')
    dots(ax, np.array([r['N0'] for r in new]), np.array([r['B'] for r in new]), np.array([r['se_B'] for r in new]), ZETA,
         f"Zeta from zero #{zero_name(T)}, {new[0]['n']:,} coils, scanned afterwards (the test)", marker='D', ms=6.5)
    xn = n0_of_zero(10 * T)
    ax.plot([xn, xn], [ylo + 0.0005, ylo + 0.0017], color=MUTED, lw=1.0, zorder=1)
    ax.text(xn, ylo + 0.0022, f'zero #{zero_name(10 * T)}', ha='center', va='bottom', color=MUTED, fontsize=8.5)
    ax.set_xlim(x0 - 0.2, x1 + 0.2); ax.set_ylim(ylo, 2.197)
    ax.set_xlabel('height, N₀ = ln(t/2π)'); ax.set_ylabel('B, flat length')
    b = new[0]['B']
    where = ('falls between the two curves' if min(at) < b < max(at) else 'lies above both curves' if b >= max(at) else 'lies below both curves')
    ax.set_title(f'The window at zero #{zero_name(T)} {where} fitted below it')
    ax.legend(loc='upper left', bbox_to_anchor=(0.0, 0.93))
    save(fig, fname)


def fig6_second_test():
    """The second test, near zero number 10^13 (note, section 11)."""
    test_figure(10 ** 13, 'fig6_second_test.png', 16.6, 29.6, 2.144)


def fig7_third_test():
    """The third test, near zero number 10^14 (note, section 12). Skipped while that window does not exist."""
    test_figure(10 ** 14, 'fig7_third_test.png', 19.0, 31.8, 2.148)


if __name__ == '__main__':
    fig1_overview(); fig2_height(); fig3_deficits(); fig4_hybrid(); fig5_slow_waves(); fig6_second_test(); fig7_third_test()
