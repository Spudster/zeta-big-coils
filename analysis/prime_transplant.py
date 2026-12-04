"""Can zeta's B be built from random matrices plus primes? Slow CUE waves replaced by the primes' waves.

Usage:
    python analysis/prime_transplant.py --out results/prime_transplant        (several minutes)

The model, at height N0 = log(t / 2 pi), with a split frequency nu_c (cycles per zero):
  1. Take the unfolded eigenangles of a Haar unitary matrix, x_n = n + u_n.
  2. Remove from the displacement u_n every wave slower than nu_c (as in spectral_filter.py).
  3. Put in the waves the explicit formula gives the zeros of zeta, one per prime power p^k < e^{nu_c N0}:
         (1/pi) sin(2 pi nu x + k phi_p) / (k p^{k/2}),   nu = k log p / N0,
     with an independent random phase phi_p for each prime (x is the zero's own position, solved by iteration).
  4. Measure B on the resulting points: from the gaps, and from coil sizes rebuilt from the points (zeros_only.py).

Unlike the hybrid model of analysis/hybrid.py, the zeros themselves carry the primes' waves here, and the coil sizes
follow from the zeros, so zeros and sizes stay consistent. The split nu_c plays the role of X = e^{nu_c N0}; if the
model is sound its B should not depend on where the split is put.

The eigenangle sequence is periodic but the prime waves are not, so only coils whose 2K + 2 zeros lie inside one
copy are used (no wrap-around).
"""
import argparse, json, math, os, sys, time
for _v in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):   # one math thread per worker process
    os.environ.setdefault(_v, '1')
import multiprocessing as mpc
import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from zeros_only import ROOT, surrogate_flags

NU_SPLITS = [0.15, 0.20, 0.25, 0.30]


def prime_powers(P):
    """(prime index, k, log p, p^k) for all prime powers p^k < P."""
    top = int(math.ceil(P))
    sieve = np.ones(top + 1, bool); sieve[:2] = False
    for i in range(2, int(top ** 0.5) + 1):
        if sieve[i]: sieve[i * i::i] = False
    out = []
    for j, p in enumerate(np.flatnonzero(sieve)):
        q, k = int(p), 1
        while q < P:
            out.append((j, k, math.log(p), q)); q *= int(p); k += 1
    return out


def task(args):
    seed, N, nmat, K, M, configs = args
    from cue import haar_angles
    rng = np.random.default_rng(seed)
    xu = haar_angles(N, nmat, rng) * N / (2 * math.pi)
    idx = np.arange(N)[None, :]
    Uf = np.fft.fft(xu - idx, axis=1)
    freq = np.abs(np.fft.fftfreq(N))
    cen = np.arange(K + 1, N - K - 2)                               # coil and both neighbours inside one copy
    out = {}
    for N0, nu in configs:
        V = Uf.copy(); V[:, freq < nu] = 0; V[:, 0] = 0
        fast = np.fft.ifft(V, axis=1).real
        base = idx + fast
        if N0 == 'swap':
            # control: the slow waves of ANOTHER matrix of the same batch (independent of the fast part)
            slow = (xu - idx) - fast
            x = base + np.roll(slow, 1, axis=0)
            pp = []
        else:
            pp = prime_powers(math.exp(nu * N0))
            nprimes = 1 + max([j for j, _, _, _ in pp], default=-1)
            phi = rng.uniform(0, 2 * math.pi, (nmat, max(nprimes, 1)))
            x = base.copy()
            for _ in range(6):                                      # x = base + P(x); the map is a contraction
                P = np.zeros_like(base)
                for j, k, lp, q in pp:
                    P += np.sin(2 * math.pi * (k * lp / N0) * x + k * phi[:, j][:, None]) / (k * math.sqrt(q))
                x = base + P / math.pi
        neg = float((np.diff(x, axis=1) <= 0).mean())
        xs = np.sort(x, axis=1)
        g = np.diff(xs, axis=1)
        gb = (g[:, cen] > g[:, cen - 1]) & (g[:, cen] > g[:, cen + 1])
        X = xs + (10.0 * N) * np.arange(nmat)[:, None]
        centers = (np.arange(nmat)[:, None] * N + cen[None, :]).ravel()
        f = surrogate_flags(X.ravel(), centers, [K], M)[K]
        out[(N0, nu)] = (float(gb.mean()), float(f[0].mean()), float(f[1].mean()), neg, len(pp))
    return out, nmat * len(cen)


def main():
    sys.stdout.reconfigure(errors='replace')
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--procs', type=int, default=max(1, (os.cpu_count() or 4) - 4))
    ap.add_argument('--K', type=int, default=64)
    ap.add_argument('--samples', type=int, default=32)
    ap.add_argument('--cue-n', type=int, default=256)
    ap.add_argument('--cue-mats', type=int, default=4000)
    ap.add_argument('--target', default=os.path.join(ROOT, 'results', 'spectral_filter.json'),
                    help='zeta values to compare with: the unfiltered rows of spectral_filter.py (same rebuilding)')
    a = ap.parse_args()
    T = json.load(open(a.target))
    heights = [w['N0'] for w in T['windows']]
    configs = [(N0, nu) for N0 in heights for nu in NU_SPLITS] + [('swap', nu) for nu in NU_SPLITS]
    per = 100
    t0 = time.time()
    with mpc.Pool(a.procs) as pool:
        parts = pool.map(task, [(9000 + i, a.cue_n, per, a.K, a.samples, configs) for i in range(a.cue_mats // per)])
    res = dict(K=a.K, cue_N=a.cue_n, coils=int(sum(p[1] for p in parts)), splits=NU_SPLITS, heights=[])
    for wi, N0 in enumerate(heights):
        w = T['windows'][wi]
        row = dict(name=w['name'], N0=N0, zeta={k: w['rows']['0.0'][k] for k in ('gap', 'flat', 'reach')}, model={})
        for nu in NU_SPLITS:
            m = {}
            for j, key in enumerate(('gap', 'flat', 'reach')):
                ps = np.array([p[0][(N0, nu)][j] for p in parts]); B = 1 / ps - 1
                m[key] = dict(B=float(1 / ps.mean() - 1), se=float(B.std(ddof=1) / math.sqrt(len(B))))
            m['neg_gaps'] = float(np.mean([p[0][(N0, nu)][3] for p in parts]))
            m['prime_powers'] = int(parts[0][0][(N0, nu)][4]); m['P'] = math.exp(nu * N0)
            row['model'][str(nu)] = m
        res['heights'].append(row)
    res['cue'] = {k: T['cue']['0.0'][k] for k in ('gap', 'flat', 'reach')}
    res['swap'] = {}
    for nu in NU_SPLITS:
        m = {}
        for j, key in enumerate(('gap', 'flat', 'reach')):
            ps = np.array([p[0][('swap', nu)][j] for p in parts]); B = 1 / ps - 1
            m[key] = dict(B=float(1 / ps.mean() - 1), se=float(B.std(ddof=1) / math.sqrt(len(B))))
        res['swap'][str(nu)] = m
    res['seconds'] = time.time() - t0
    json.dump(res, open(a.out + '.json', 'w'), indent=1)
    write_report(res, a.out)


def write_report(res, out):
    H = res['heights']
    lines = ["# Random matrices with the primes' waves put in", "",
             f"CUE eigenangles (matrix size {res['cue_N']}, {res['coils']:,} coils) with every wave slower than ν_c removed and replaced by the "
             f"explicit-formula waves of the prime powers below e^(ν_c·N₀), random phase per prime (see `analysis/prime_transplant.py`). "
             f"Coil sizes are rebuilt from the {res['K']} nearest points on each side.", "",
             "- **Zeta:** the same rebuilding applied to zeta's zeros.",
             "- **Plain CUE:** untouched eigenangles.",
             "- **Control:** CUE with its slow waves replaced by the slow waves of another CUE matrix. It shows what gluing two independent "
             "pieces together does on its own, so the model is compared with the control at the same split.", "",
             "## The control: does gluing independent pieces change B?", "",
             "| | plain CUE | " + " | ".join(f"control, ν_c = {nu:g}" for nu in res['splits']) + " |", "|---|---|" + "---|" * len(res['splits'])]
    for key, title in (('flat', 'flat length'), ('reach', 'reach'), ('gap', 'gaps')):
        c = res['cue'][key]
        lines.append(f"| {title} | {c['B']:.4f} ± {c['se']:.4f} | " + " | ".join(f"{res['swap'][str(nu)][key]['B']:.4f} ± {res['swap'][str(nu)][key]['se']:.4f}" for nu in res['splits']) + " |")
    for key, title in (('flat', 'rebuilt flat length'), ('reach', 'rebuilt reach'), ('gap', 'the gaps')):
        c = res['cue'][key]
        lines += ["", f"## B from {title}", "",
                  "| window | N₀ | zeta | " + " | ".join(f"model, ν_c = {nu:g}" for nu in res['splits']) + " |",
                  "|---|---|---|" + "---|" * len(res['splits'])]
        for h in H:
            lines.append(f"| {h['name']} | {h['N0']:.2f} | {h['zeta'][key]['B']:.4f} ± {h['zeta'][key]['se']:.4f} | "
                         + " | ".join(f"{h['model'][str(nu)][key]['B']:.4f} ± {h['model'][str(nu)][key]['se']:.4f}" for nu in res['splits']) + " |")
        lines += ["", f"Shortfall from {title}: the real one (plain CUE minus zeta) against the model's (control minus model, same split):", "",
                  "| window | real | " + " | ".join(f"model, ν_c = {nu:g}" for nu in res['splits']) + " |", "|---|---|" + "---|" * len(res['splits'])]
        for h in H:
            z = h['zeta'][key]
            cells = []
            for nu in res['splits']:
                sw, m = res['swap'][str(nu)][key], h['model'][str(nu)][key]
                cells.append(f"{sw['B'] - m['B']:+.4f} ± {math.hypot(sw['se'], m['se']):.4f}")
            lines.append(f"| {h['name']} | {c['B'] - z['B']:+.4f} ± {math.hypot(c['se'], z['se']):.4f} | " + " | ".join(cells) + " |")
    lines += ["", "## Prime powers used", "", "| window | " + " | ".join(f"ν_c = {nu:g}" for nu in res['splits']) + " |", "|---|" + "---|" * len(res['splits'])]
    for h in H:
        lines.append(f"| {h['name']} | " + " | ".join(f"{h['model'][str(nu)]['prime_powers']} (below {h['model'][str(nu)]['P']:.1f})" for nu in res['splits']) + " |")
    lines += ["", "Largest share of negative gaps before re-sorting, over all settings: "
              f"{max(h['model'][str(nu)]['neg_gaps'] for h in H for nu in res['splits']):.2%}."]
    NL = chr(10)
    open(out + '.md', 'w', encoding='utf-8').write(NL.join(lines) + NL)
    sys.stdout.reconfigure(errors='replace')
    print(NL.join(lines))


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--report':
        write_report(json.load(open(sys.argv[2] + '.json')), sys.argv[2])
    else:
        main()
