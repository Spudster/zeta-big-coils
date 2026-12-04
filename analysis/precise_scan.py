"""Precise scan of zeta zeros and coil sizes at great height. Writes the same CSV as the ZetaCoils scanner.

Why this exists. ZetaCoils works in double precision. Near zero number 10^12 the phases theta(t) and t ln n are about
3e12, so a double resolves them only to 5e-4, and Z(t) carries rounding noise of about 1e-3. Where two zeros are very
close, Z stays inside that noise between them, the scanner counts fake zeros, and its count check fails for the whole
chunk. This script computes the same things without that noise, so it can replace a damaged window or check a good one.

Usage:
    python analysis/precise_scan.py --from 1000000000000 --count 100000 --out data/z1e12a.csv
        [--compare data/z1e12a.needs_repair.csv] [--reference results/accuracy_1e12.json] [--validate 8]
        [--report results/precise_scan_1e12a] [--procs 8]

How it removes the noise (same Riemann-Siegel formula as the scanner, main sum plus the C0 term):
  * t is written as t0 + d with t0 a whole number. The phase of term n at t0, (t0 ln n) mod 2 pi, is computed exactly
    with whole-number arithmetic (ln n / 2 pi is stored to 120 binary digits), and theta(t0) with mpmath at 50 digits.
    Only the small remainder d (ln n) is left to double precision, which is good to about 1e-12.
  * The line is cut into cells of width 0.5. Inside a cell, Z is a polynomial in the distance from the cell centre
    (Taylor series of each term, 30 terms, summed over n once per cell). After that, Z anywhere costs almost nothing.
What it does with Z:
  * Zeros: sign changes on a grid of 256 points per cell, refined by bisection. Where |Z| has a local minimum on the
    grid without a sign change, the true minimum is located; a close pair of zeros is two sign changes there.
  * Numbering: zero number n sits near theta(t)/pi = n - 3/2, and the wobble around that (the function S) averages to
    zero. The zeros found are numbered consecutively, the starting number is fixed by that average, and every block
    of 500 zeros must again average to zero. A missed or doubled zero would shift every later block by 1.
  * Coil sizes: exactly the scanner's definition (64 equal steps between the two zeros; x = Z cos(theta),
    y = -Z sin(theta); flat length, 3D length, reach = largest |Z| at a sample point, crest = where).
Checks it can run on itself:
  --validate N    compares Z with mpmath's siegelz (30 digits) at N random points
  --reference F   compares zeros and sizes with the 30-digit reference of analysis/accuracy_check.py (its .json)
  --compare F     compares with a ZetaCoils CSV of the same window: which rows agree, which are mislabeled
"""
import os
for _v in ('OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ.setdefault(_v, '1')
import argparse, json, math, sys, time
import multiprocessing as mpc
import numpy as np
import mpmath as mp

H = 0.5         # cell width in t
K = 30          # Taylor terms per cell: (0.25 * 12.3)^30 / 30! is about 1e-18
SEG = 512       # cells per segment; each segment has its own whole-number reference height t0
GRID = 256      # grid points per cell for the sign scan (spacing 1/512 in t, about 1/130 of a mean gap here)
SAMPLES = 64    # steps per coil, as in ZetaCoils
FBITS = 120     # binary digits kept of ln n / (2 pi)
BATCH = 16      # cells per matrix product in a worker
BLOCK = 500     # zeros per block in the numbering check
TWO_PI = 2 * math.pi

_F = None; _LNN = None; _ISQ = None


def log_table(nmax):
    """F[n] = floor(ln n / (2 pi) * 2^FBITS) as whole numbers. Logs of primes from mpmath, the rest by adding."""
    mp.mp.dps = 60
    scale = mp.mpf(2) ** FBITS / (2 * mp.pi)
    spf = list(range(nmax + 1))
    for i in range(2, int(nmax ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, nmax + 1, i):
                if spf[j] == j:
                    spf[j] = i
    F = [0] * (nmax + 1)
    for n in range(2, nmax + 1):
        F[n] = int(mp.floor(mp.log(n) * scale)) if spf[n] == n else F[spf[n]] + F[n // spf[n]]
    return F


def _init(F, nmax):
    global _F, _LNN, _ISQ
    _F = F
    n = np.arange(1, nmax + 1, dtype=np.float64)
    _LNN = np.log(n); _ISQ = 1 / np.sqrt(n)


def seg_worker(args):
    """Taylor moments of the main sum for every cell of one segment."""
    s, B0, c0, c1 = args
    O = (s * SEG + SEG // 2) * H
    assert O == int(O)
    O = int(O); t0 = B0 + O
    mp.mp.dps = 50
    T0 = mp.mpf(t0); two_pi = 2 * mp.pi
    th = mp.siegeltheta(T0)
    th0mod = float(th - two_pi * mp.floor(th / two_pi))
    K0 = int(mp.floor(th / mp.pi)); f0 = float(th / mp.pi - K0)
    L0 = float(mp.log(T0 / two_pi) / 2 - 1 / (48 * T0 ** 2))       # theta'(t0)
    th2 = float(1 / (2 * T0) + 1 / (24 * T0 ** 3))                 # theta''(t0)
    th3 = float(-1 / (2 * T0 ** 2))                                # theta'''(t0)
    cells = np.arange(c0, c1)
    dc = (cells + 0.5) * H - O                                     # cell centres relative to t0
    ncell = np.floor(np.sqrt((t0 + dc) / TWO_PI)).astype(np.int64)  # number of terms in each cell
    nmax = int(ncell.max())
    if nmax > len(_LNN):
        raise RuntimeError('term table too small')
    mask = (1 << FBITS) - 1; sh = FBITS - 62
    x = np.fromiter((((t0 * _F[n]) & mask) >> sh for n in range(1, nmax + 1)), dtype=np.int64, count=nmax)
    phi = x.astype(np.float64) * (TWO_PI / 2.0 ** 62)              # (t0 ln n) mod 2 pi
    lnn = _LNN[:nmax]
    w = (L0 - lnn) * (H / 2)
    V = np.empty((K, nmax)); V[0] = _ISQ[:nmax]
    for k in range(1, K):
        V[k] = V[k - 1] * w / k
    Pc = np.empty((len(cells), K)); Ps = np.empty((len(cells), K))
    for b in range(0, len(cells), BATCH):
        d = dc[b:b + BATCH]
        dth = d * L0 + d * d * (th2 / 2) + d ** 3 * (th3 / 6)
        psi = np.multiply.outer(d, lnn)                            # minus the phase: t ln n - theta
        psi += phi
        psi -= (th0mod + dth)[:, None]
        cm = np.cos(psi); sm = np.sin(psi); sm *= -1               # cos and sin of theta - t ln n
        for i, nc in enumerate(ncell[b:b + BATCH]):
            if nc < nmax:
                cm[i, nc:] = 0; sm[i, nc:] = 0
        Pc[b:b + BATCH] = (V @ cm.T).T
        Ps[b:b + BATCH] = (V @ sm.T).T
    return dict(s=s, O=O, th0mod=th0mod, K0=K0, f0=f0, L0=L0, th2=th2, th3=th3, ncell=ncell, Pc=Pc, Ps=Ps)


def c0(p):
    return np.cos(TWO_PI * (p * p - p - 1.0 / 16)) / np.cos(TWO_PI * p)


def C0(p):
    p = np.asarray(p, dtype=np.float64)
    bad = np.abs(np.cos(TWO_PI * p)) < 1e-5
    out = c0(np.where(bad, 0.1, p))
    if bad.any():
        out = np.where(bad, (c0(p - 1e-4) + c0(p + 1e-4)) / 2, out)
    return out


def horner(coef, xi):
    acc = coef[:, K - 1].copy()
    for k in range(K - 2, -1, -1):
        acc *= xi; acc += coef[:, k]
    return acc


class Field:
    """Z(t) and theta(t) on B0 <= t < B0 + ncells * H, with t given as the offset d = t - B0."""

    def __init__(self, B0, ncells, parts):
        self.B0 = B0; self.ncells = ncells
        nseg = len(parts)
        self.O = np.zeros(nseg); self.th0mod = np.zeros(nseg); self.f0 = np.zeros(nseg); self.L0 = np.zeros(nseg)
        self.th2 = np.zeros(nseg); self.th3 = np.zeros(nseg); self.K0 = [0] * nseg
        self.coefA = np.empty((ncells, K)); self.coefB = np.empty((ncells, K)); self.ncell = np.empty(ncells, dtype=np.int64)
        for p in parts:
            s = p['s']; c0_ = s * SEG; c1_ = c0_ + len(p['ncell'])
            self.O[s] = p['O']; self.th0mod[s] = p['th0mod']; self.f0[s] = p['f0']; self.L0[s] = p['L0']
            self.th2[s] = p['th2']; self.th3[s] = p['th3']; self.K0[s] = p['K0']
            Pc, Ps = p['Pc'], p['Ps']
            for k in range(K):                       # derivatives of cos and sin cycle with period 4
                self.coefA[c0_:c1_, k] = (Pc[:, k], -Ps[:, k], -Pc[:, k], Ps[:, k])[k % 4]
                self.coefB[c0_:c1_, k] = (Ps[:, k], Pc[:, k], -Ps[:, k], -Pc[:, k])[k % 4]
            self.ncell[c0_:c1_] = p['ncell']
        self.Kbase = self.K0[0]
        self.K0rel = np.array([k - self.Kbase for k in self.K0], dtype=np.float64)

    def cell(self, d):
        return np.clip(np.floor(d / H).astype(np.int64), 0, self.ncells - 1)

    def remainder(self, d, ncell):
        a = np.sqrt((self.B0 + d) / TWO_PI)
        return np.where(ncell % 2 == 1, 1.0, -1.0) * a ** -0.5 * C0(a - ncell)

    def Z(self, d):
        d = np.asarray(d, dtype=np.float64)
        out = np.empty(d.shape)
        flat = d.ravel(); o = out.ravel()
        for i in range(0, len(flat), 200000):
            x = flat[i:i + 200000]
            c = self.cell(x); s = c // SEG
            eps = x - (c + 0.5) * H
            xi = eps / (H / 2)
            A = horner(self.coefA[c], xi); B = horner(self.coefB[c], xi)
            dc = (c + 0.5) * H - self.O[s]
            eta = (self.th2[s] / 2) * eps * (2 * dc + eps) + (self.th3[s] / 6) * eps * (3 * dc * dc + 3 * dc * eps + eps * eps)
            o[i:i + 200000] = 2 * (np.cos(eta) * A - np.sin(eta) * B) + self.remainder(x, self.ncell[c])
        return out

    def _dtheta(self, d):
        s = self.cell(d) // SEG
        dl = d - self.O[s]
        return s, dl * self.L0[s] + dl * dl * (self.th2[s] / 2) + dl ** 3 * (self.th3[s] / 6)

    def theta_mod(self, d):
        """theta(t) up to a multiple of 2 pi."""
        s, dth = self._dtheta(np.asarray(d, dtype=np.float64))
        return self.th0mod[s] + dth

    def theta_pi_rel(self, d):
        """theta(t)/pi minus the whole number Kbase."""
        s, dth = self._dtheta(np.asarray(d, dtype=np.float64))
        return self.K0rel[s] + self.f0[s] + dth / math.pi

    def grid(self):
        xi = -1 + 2 * np.arange(GRID) / GRID
        P = xi[:, None] ** np.arange(K)[None, :]
        e = (xi * (H / 2))[None, :]
        Zg = np.empty(self.ncells * GRID)
        for a in range(0, self.ncells, 2048):
            c = np.arange(a, min(self.ncells, a + 2048)); s = c // SEG
            A = self.coefA[c] @ P.T; B = self.coefB[c] @ P.T
            dc = ((c + 0.5) * H - self.O[s])[:, None]
            th2 = self.th2[s][:, None]; th3 = self.th3[s][:, None]
            eta = (th2 / 2) * e * (2 * dc + e) + (th3 / 6) * e * (3 * dc * dc + 3 * dc * e + e * e)
            d = (c[:, None] + 0.5) * H + e
            Zg[a * GRID:(a + len(c)) * GRID] = (2 * (np.cos(eta) * A - np.sin(eta) * B) + self.remainder(d, self.ncell[c][:, None])).ravel()
        return Zg


def bisect(F, lo, hi, pos_lo, iters=44):
    lo = np.array(lo, dtype=np.float64); hi = np.array(hi, dtype=np.float64)
    for _ in range(iters):
        md = 0.5 * (lo + hi)
        same = (F.Z(md) > 0) == pos_lo
        lo = np.where(same, md, lo); hi = np.where(same, hi, md)
    return 0.5 * (lo + hi)


def refine_dip(F, a, b, sgn):
    """Smallest value of sgn * Z on [a, b] by golden section; stops early once the sign has flipped."""
    f = lambda x: sgn * float(F.Z(np.array([x]))[0])
    gr = (math.sqrt(5) - 1) / 2
    c = b - gr * (b - a); d = a + gr * (b - a); fc, fd = f(c), f(d)
    for _ in range(90):
        if fc < 0 or fd < 0:
            break
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - gr * (b - a); fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + gr * (b - a); fd = f(d)
    return (c, fc) if fc < fd else (d, fd)


def find_zeros(F):
    Zg = F.grid()
    step = H / GRID
    pos = Zg > 0
    i = np.flatnonzero(pos[:-1] != pos[1:])
    zeros = [bisect(F, i * step, (i + 1) * step, pos[i])]
    az = np.abs(Zg)
    m = np.flatnonzero((pos[:-2] == pos[1:-1]) & (pos[1:-1] == pos[2:]) & (az[1:-1] <= az[:-2]) & (az[1:-1] < az[2:])) + 1
    pairs, odd = [], []
    for j in m:
        a, b = (j - 1) * step, (j + 1) * step
        sgn = 1.0 if pos[j] else -1.0
        x, v = refine_dip(F, a, b, sgn)
        if v < 0:
            z = bisect(F, [a, x], [x, b], np.array([pos[j], not pos[j]]))
            pairs.append((float(z[0]), float(z[1]), float(-v)))
            zeros.append(z)
        else:
            odd.append((float(x), float(v)))
    z = np.sort(np.concatenate(zeros))
    return z, pairs, odd, Zg


def smooth_t(n):
    """Where the smooth zero count puts zero number n: theta(t)/pi = n - 3/2."""
    mp.mp.dps = 40
    target = (mp.mpf(n) - mp.mpf('1.5')) * mp.pi
    t = 2 * mp.pi * n / mp.log(n)
    for _ in range(100):
        t = t - (mp.siegeltheta(t) - target) / (mp.log(t / (2 * mp.pi)) / 2)
    return t


def coil_sizes(F, za, zb):
    """Flat length, 3D length, reach and crest for coils between zeros za[i] and zb[i] (offsets), as ZetaCoils does."""
    n = len(za)
    flat = np.empty(n); len3 = np.empty(n); reach = np.empty(n); crest = np.empty(n)
    j = np.arange(1, SAMPLES)[None, :] / SAMPLES
    for i in range(0, n, 2000):
        a = za[i:i + 2000][:, None]; g = (zb[i:i + 2000] - za[i:i + 2000])[:, None]
        d = a + g * j
        z = F.Z(d); T = F.theta_mod(d)
        X = np.zeros((d.shape[0], SAMPLES + 1)); Y = np.zeros_like(X)
        X[:, 1:-1] = z * np.cos(T); Y[:, 1:-1] = -z * np.sin(T)
        q = np.diff(X, axis=1) ** 2 + np.diff(Y, axis=1) ** 2
        flat[i:i + 2000] = np.sqrt(q).sum(axis=1)
        len3[i:i + 2000] = np.sqrt(q + (g / SAMPLES) ** 2).sum(axis=1)
        az = np.abs(z); k = az.argmax(axis=1); r = np.arange(d.shape[0])
        reach[i:i + 2000] = az[r, k]; crest[i:i + 2000] = d[r, k]
    return flat, len3, reach, crest


def fmt_t(B0, d):
    ip = int(math.floor(d)); micro = int(round((d - ip) * 1e6))
    if micro >= 1000000:
        ip += 1; micro -= 1000000
    return '%d.%06d' % (B0 + ip, micro)


def big_flags(size):
    b = np.zeros(len(size), dtype=bool)
    b[1:-1] = (size[1:-1] > size[:-2]) & (size[1:-1] > size[2:])
    return b


def B_of(size):
    idx = np.flatnonzero(big_flags(size))
    return float(np.mean(np.diff(idx) - 1)) if len(idx) > 1 else float('nan')


def read_csv(path):
    with open(path, encoding='utf-8') as f:
        head = f.readline().strip().split(',')
        rows = [ln.rstrip('\n').split(',') for ln in f if ln.strip()]
    return {h: i for i, h in enumerate(head)}, rows


def offsets(strings, base):
    """Decimal strings minus a whole number, without losing digits."""
    out = np.empty(len(strings))
    for i, s in enumerate(strings):
        ip, _, fp = s.partition('.')
        out[i] = (int(ip) - base) + (float('0.' + fp) if fp else 0.0)
    return out


def compare_files(precise, scanner, tight=1e-3, loose=0.02):
    """Row by row: does the scanner's coil number k lie between the same two zeros as here?
    tight: the scanner's usual accuracy. loose: clearly the same zero, placed less accurately (a mean gap is about 0.26)."""
    ixp, P = read_csv(precise); ixs, S = read_csv(scanner)
    base = int(P[0][ixp['start_t']].split('.')[0])
    col = lambda rows, ix, name: np.array([float(r[ix[name]]) for r in rows])
    pk = np.array([int(r[ixp['coil_start_zero']]) for r in P]); n = len(P); first = int(pk[0])
    pa = offsets([r[ixp['start_t']] for r in P], base); pb = offsets([r[ixp['end_t']] for r in P], base)
    sk = np.array([int(r[ixs['coil_start_zero']]) for r in S])
    sa = offsets([r[ixs['start_t']] for r in S], base); sb = offsets([r[ixs['end_t']] for r in S], base)
    inwin = (sk >= first) & (sk <= int(pk[-1]))
    ii = np.clip(sk - first, 0, n - 1)
    da = np.abs(sa - pa[ii]); db = np.abs(sb - pb[ii])
    ok_t = inwin & (da < tight) & (db < tight)
    ok_l = inwin & (da < loose) & (db < loose)
    runs = []
    for k in sk[inwin & ~ok_l]:
        if runs and k <= runs[-1][1] + 1: runs[-1][1] = int(k)
        else: runs.append([int(k), int(k)])
    c = dict(file=os.path.basename(scanner), rows=int(inwin.sum()), tight=tight, loose=loose, agree=int(ok_t.sum()),
             agree_loosely=int((ok_l & ~ok_t).sum()), mislabeled=int((inwin & ~ok_l).sum()), mislabeled_runs=runs[:40], mislabeled_run_count=len(runs))
    if (ok_l & ~ok_t).any():
        c['loose_zero_diff_max'] = float(np.maximum(da, db)[ok_l & ~ok_t].max())
    if ok_l.any():
        g = ii[ok_l]
        c['zero_diff_rms'] = float(np.sqrt(np.mean((sa[ok_l] - pa[g]) ** 2))); c['zero_diff_max'] = float(da[ok_l].max())
        okf = np.zeros(n, dtype=bool); okf[g] = True
        tri = okf[1:-1] & okf[:-2] & okf[2:]
        for name, cn in (('flat', 'flat_length'), ('len3', 'length_3d'), ('reach', 'reach')):
            pv = col(P, ixp, cn); sv = col(S, ixs, cn)
            dlt = sv[ok_l] - pv[g]
            c[name + '_diff_rms'] = float(np.sqrt(np.mean(dlt ** 2))); c[name + '_diff_max'] = float(np.abs(dlt).max())
            sc = np.full(n, np.nan); sc[g] = sv[ok_l]
            with np.errstate(invalid='ignore'):
                b_sc = (sc[1:-1] > sc[:-2]) & (sc[1:-1] > sc[2:])
            b_me = (pv[1:-1] > pv[:-2]) & (pv[1:-1] > pv[2:])
            c[name + '_big_compared'] = int(tri.sum()); c[name + '_big_differ'] = int((b_sc[tri] != b_me[tri]).sum())
            c[name + '_big_scanner'] = int(b_sc[tri].sum()); c[name + '_big_here'] = int(b_me[tri].sum())
    print(f'against {c["file"]}: {c["agree"]:,} of {c["rows"]:,} rows agree within {tight:g}, {c["agree_loosely"]:,} more within {loose:g}; '
          f'{c["mislabeled"]:,} are mislabeled, in {len(runs)} stretch(es)', flush=True)
    return c


def mp_Z(args):
    B0, d = args
    mp.mp.dps = 30
    return float(mp.siegelz(mp.mpf(B0) + mp.mpf(d)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='first', type=int, required=True, help='first coil (zero N to zero N+1)')
    ap.add_argument('--count', type=int, required=True)
    ap.add_argument('--out', required=True, help='CSV to write (same columns as ZetaCoils)')
    ap.add_argument('--report', default=None, help='prefix for the .md and .json report (default: results/precise_scan_<name of --out>)')
    ap.add_argument('--compare', default=None, help='a ZetaCoils CSV of the same window to compare with')
    ap.add_argument('--reference', default=None, help='the .json of analysis/accuracy_check.py for this height')
    ap.add_argument('--validate', type=int, default=0, help='compare Z with mpmath at this many random points')
    ap.add_argument('--procs', type=int, default=8)
    ap.add_argument('--compare-only', action='store_true', help='no scan: redo the comparison of an existing --out with --compare and rewrite the report')
    a = ap.parse_args()
    rep = a.report or os.path.join('results', 'precise_scan_' + os.path.splitext(os.path.basename(a.out))[0])
    if a.compare_only:
        res = json.load(open(rep + '.json'))
        res['compare'] = compare_files(a.out, a.compare)
        json.dump(res, open(rep + '.json', 'w'), indent=1)
        write_report(res, rep + '.md', os.path.basename(a.out))
        print(f'rewrote {rep}.md')
        return
    t_start = time.time()
    first, count = a.first, a.count
    zlo, zhi = first - 1, first + count + 1            # zeros needed: one extra coil on each side
    lo = smooth_t(zlo) - 6; hi = smooth_t(zhi) + 6
    B0 = int(mp.floor(lo)); ncells = int(mp.ceil((hi - B0) / H))
    nmax = int(math.sqrt(float(hi) / TWO_PI)) + 2
    print(f'scan t from {B0} to {B0 + ncells * H:.1f}: {ncells:,} cells, about {nmax:,} terms per value of Z', flush=True)
    F_tab = log_table(nmax)
    print(f'log table ready ({time.time() - t_start:.0f} s)', flush=True)
    jobs = [(s, B0, s * SEG, min(ncells, (s + 1) * SEG)) for s in range((ncells + SEG - 1) // SEG)]
    parts = []
    with mpc.Pool(a.procs, initializer=_init, initargs=(F_tab, nmax)) as pool:
        for r in pool.imap_unordered(seg_worker, jobs):
            parts.append(r)
            print(f'\rsegments {len(parts)}/{len(jobs)}   ', end='', flush=True)
        print()
        F = Field(B0, ncells, parts)
        t_field = time.time() - t_start
        val = None
        if a.validate:
            rng = np.random.default_rng(12345)
            dv = np.sort(rng.uniform(1, ncells * H - 1, a.validate))
            ref = np.array(pool.map(mp_Z, [(B0, float(x)) for x in dv]))
            mine = F.Z(dv)
            val = dict(points=[float(x) for x in dv], mpmath=[float(x) for x in ref], here=[float(x) for x in mine], max_abs_diff=float(np.abs(ref - mine).max()))
            print(f'Z against mpmath at {a.validate} points: largest difference {val["max_abs_diff"]:.2e}', flush=True)

    z, pairs, odd, Zg = find_zeros(F)
    del Zg
    # sign of Z between consecutive zeros must alternate
    mid = F.Z(0.5 * (z[:-1] + z[1:])) > 0
    alternate = bool(np.all(mid[:-1] != mid[1:]))
    # numbering from the smooth count
    y = F.theta_pi_rel(z) + 1.5
    j = np.arange(len(z))
    m_float = float(np.mean(y - j)); m0 = int(round(m_float))
    u = y - j - m0
    labels0 = F.Kbase + m0                          # number of the first zero found
    nb = len(z) // BLOCK
    bm = u[:nb * BLOCK].reshape(nb, BLOCK).mean(axis=1)
    numbering = dict(mean_u=float(u.mean()), frac_before_rounding=m_float - m0, sd_u=float(u.std()), min_u=float(u.min()), max_u=float(u.max()),
                     block=BLOCK, blocks=int(nb), block_mean_max_abs=float(np.abs(bm).max()), block_mean_sd=float(bm.std()))
    print(f'zeros found: {len(z):,} (numbers {labels0:,} to {labels0 + len(z) - 1:,}); close pairs found at a dip: {len(pairs)}; '
          f'dips without a zero: {len(odd)}; signs alternate: {alternate}', flush=True)
    print(f'numbering: mean offset {numbering["mean_u"]:+.4f}, largest block mean {numbering["block_mean_max_abs"]:.4f} (blocks of {BLOCK})', flush=True)
    problems = []
    if not alternate: problems.append('the sign of Z does not alternate between consecutive zeros')
    if odd: problems.append(f'{len(odd)} dip(s) of |Z| without a zero (smallest |Z| there: {min(v for _, v in odd):.2e})')
    if abs(m_float - m0) > 0.1: problems.append('the numbering is ambiguous (mean offset is not near a whole number)')
    if numbering['block_mean_max_abs'] > 0.1: problems.append('a block of zeros is off the smooth count: a zero was missed or doubled')
    i0 = zlo - labels0
    if i0 < 0 or i0 + count + 3 > len(z): problems.append('the scan does not cover the requested zeros')
    if problems:
        sys.exit('STOP, nothing written: ' + '; '.join(problems))

    zz = z[i0:i0 + count + 3]                       # zeros zlo .. zhi
    flat, len3, reach, crest = coil_sizes(F, zz[:-1], zz[1:])    # coils zlo .. zhi-1, i.e. count + 2 coils
    nC = count + 2
    big = np.zeros(nC, dtype=bool)
    big[1:-1] = (len3[1:-1] > len3[:-2]) & (len3[1:-1] > len3[2:])          # ZetaCoils: "big" by 3D length
    nxt = np.full(nC, -1); bi = np.flatnonzero(big); nxt[bi[:-1]] = np.diff(bi) - 1
    ba_next = np.full(nC, np.nan); ba_next[:-1] = np.abs(reach[:-1] - reach[1:]) / (reach[:-1] + reach[1:])
    ba_in = np.full(nC, np.nan)
    rn = np.maximum(reach[:-2], reach[2:]); r = reach[1:-1]
    ba_in[1:-1] = np.where(r < rn, (rn - r) / (rn + r), 0.0)
    tp = F.theta_pi_rel(zz)
    turn = np.diff(tp); gram = np.diff(np.floor(tp)).astype(int)
    tmid = B0 + 0.5 * (zz[:-1] + zz[1:])
    gap = np.diff(zz); ug = gap * np.log(tmid / TWO_PI) / TWO_PI
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out + '.partial', 'w', encoding='utf-8', newline='\n') as w:
        w.write('coil_start_zero,coil_end_zero,start_t,end_t,gap,unfolded_gap,turn_pi,flat_length,length_3d,reach,crest_t,type,smaller_to_next_big,b_over_a_with_next,inner_loop_b_over_a,gram_turn\n')
        for i in range(1, nC - 1):
            k = zlo + i
            w.write(','.join((str(k), str(k + 1), fmt_t(B0, zz[i]), fmt_t(B0, zz[i + 1]), '%.6f' % gap[i], '%.6f' % ug[i], '%.4f' % turn[i],
                              '%.5f' % flat[i], '%.5f' % len3[i], '%.5f' % reach[i], fmt_t(B0, crest[i]), 'big' if big[i] else 'small',
                              str(nxt[i]) if big[i] and nxt[i] >= 0 else '', '%.5f' % ba_next[i], '%.5f' % ba_in[i],
                              'two' if gram[i] == 0 else 'skip' if gram[i] >= 2 else 'ok')) + '\n')
    os.replace(a.out + '.partial', a.out)
    sl = slice(1, nC - 1)
    res = dict(first=first, count=count, B0=B0, ncells=ncells, terms=nmax - 2, seconds=None, seconds_field=t_field, zeros_found=int(len(z)),
               numbering=numbering, close_pairs_at_dips=[dict(t=fmt_t(B0, p[0]), gap=p[1] - p[0], depth=p[2]) for p in pairs],
               dips_without_zero=odd, validate=val,
               smallest_unfolded_gap=float(ug[sl].min()), smallest_reach=float(reach[sl].min()), largest_unfolded_gap=float(ug[sl].max()),
               B=dict(flat=B_of(flat[sl]), len3=B_of(len3[sl]), reach=B_of(reach[sl]), gap=B_of(ug[sl])))
    tiny = np.flatnonzero(ug[sl] < 0.03) + 1
    res['tiny_coils'] = [dict(zero=int(zlo + i), t=fmt_t(B0, zz[i]), unfolded_gap=float(ug[i]), reach=float(reach[i])) for i in tiny]

    if a.reference:
        R = json.load(open(a.reference))
        mp.mp.dps = 30
        k0 = R['first_zero']; rz = R['ref_zeros']; rs = R['ref_sizes']
        if k0 < zlo or k0 + len(rz) - 1 > zhi:
            res['reference'] = dict(file=os.path.basename(a.reference), note='reference zeros are outside this window')
        else:
            dz = [float(mp.mpf(s) - B0) - zz[k0 - zlo + i] for i, s in enumerate(rz)]
            df = [flat[k0 - zlo + i] - rs[i][0] for i in range(len(rs))]
            dr = [reach[k0 - zlo + i] - rs[i][1] for i in range(len(rs))]
            res['reference'] = dict(file=os.path.basename(a.reference), zeros=len(rz), coils=len(rs), zero_max=float(np.abs(dz).max()),
                                    flat_max=float(np.abs(df).max()), reach_max=float(np.abs(dr).max()),
                                    flat_rel_max=float(max(abs(x) / s[0] for x, s in zip(df, rs))), reach_rel_max=float(max(abs(x) / s[1] for x, s in zip(dr, rs))))
            print(f'against the 30-digit reference: zeros within {res["reference"]["zero_max"]:.1e}, flat within {res["reference"]["flat_max"]:.1e}, reach within {res["reference"]["reach_max"]:.1e}', flush=True)

    if a.compare:
        res['compare'] = compare_files(a.out, a.compare)

    res['seconds'] = time.time() - t_start
    json.dump(res, open(rep + '.json', 'w'), indent=1)
    write_report(res, rep + '.md', os.path.basename(a.out))
    print(f'wrote {a.out} and {rep}.md ({res["seconds"]:.0f} s)')


def write_report(r, path, name):
    nb = r['numbering']
    L = [f'# Precise scan: {name}', '',
         f'Coils #{r["first"]:,} to #{r["first"] + r["count"] - 1:,} ({r["count"]:,} coils), computed by `analysis/precise_scan.py`. '
         f'It uses the same Riemann-Siegel formula as the ZetaCoils scanner ({r["terms"]:,} terms plus the C0 term) but keeps the phases '
         'exact, so Z carries no visible rounding noise (the scanner has about 1e-3 at this height).', '',
         '## Zero count', '',
         f'- Zeros found in the scanned stretch: {r["zeros_found"]:,}. The sign of Z alternates between every pair of consecutive zeros.',
         f'- Places where |Z| dips without a sign change on the grid: {len(r["close_pairs_at_dips"])}. '
         + ('Each one is a close pair of zeros (listed below).' if r['close_pairs_at_dips'] else 'None needed a closer look.'),
         f'- Dips where Z does not reach zero: {len(r["dips_without_zero"])}.',
         f'- Numbering. Zero number n sits near theta(t)/pi = n - 3/2. Offset from that, over all zeros: mean {nb["mean_u"]:+.4f}, '
         f'standard deviation {nb["sd_u"]:.3f}, range {nb["min_u"]:+.2f} to {nb["max_u"]:+.2f}. In blocks of {nb["block"]} zeros ({nb["blocks"]} blocks) '
         f'the mean offset is never larger than {nb["block_mean_max_abs"]:.4f} (standard deviation {nb["block_mean_sd"]:.4f}). '
         'A missed or doubled zero would shift every later block by 1.', '']
    if r['close_pairs_at_dips']:
        L += ['| close pair near t | distance between the two zeros | largest \\|Z\\| between them |', '|---|---|---|']
        L += [f'| {p["t"]} | {p["gap"]:.2e} | {p["depth"]:.2e} |' for p in r['close_pairs_at_dips']] + ['']
    L += ['## Smallest coils', '',
          f'Smallest unfolded gap in the window: {r["smallest_unfolded_gap"]:.4f}. Smallest reach: {r["smallest_reach"]:.5f}. Largest unfolded gap: {r["largest_unfolded_gap"]:.3f}.', '']
    if r['tiny_coils']:
        L += ['Coils with an unfolded gap under 0.03:', '', '| from zero # | t | unfolded gap | reach (largest \\|Z\\| in the coil) |', '|---|---|---|---|']
        L += [f'| {c["zero"]:,} | {c["t"]} | {c["unfolded_gap"]:.4f} | {c["reach"]:.5f} |' for c in r['tiny_coils']] + ['']
    L += ['## Checks against independent calculations', '']
    v = r.get('validate')
    if v:
        L.append(f'- Z against mpmath (`siegelz`, 30 digits) at {len(v["points"])} random points: largest difference {v["max_abs_diff"]:.1e}. '
                 'The formula used here stops at the C0 term, which leaves about 1e-9 at this height.')
    ref = r.get('reference')
    if ref and 'zeros' in ref:
        L.append(f'- Against the 30-digit reference of the accuracy test (`{ref["file"]}`): {ref["zeros"]} zeros agree within {ref["zero_max"]:.1e}; '
                 f'flat length of {ref["coils"]} coils within {ref["flat_max"]:.1e} (relative {ref["flat_rel_max"]:.1e}); reach within {ref["reach_max"]:.1e} (relative {ref["reach_rel_max"]:.1e}).')
    c = r.get('compare')
    if c:
        L.append(f'- Against the ZetaCoils file `{c["file"]}`, row by row ({c["rows"]:,} rows): **{c["agree"]:,} rows** lie between the same two zeros '
                 f'within {c["tight"]:g} (the scanner\'s usual accuracy); {c["agree_loosely"]:,} more lie between the same two zeros with one of them placed less '
                 f'accurately' + (f' (by up to {c["loose_zero_diff_max"]:.1e})' if 'loose_zero_diff_max' in c else '') + f'; **{c["mislabeled"]:,} rows are mislabeled** '
                 '(the scanner\'s zero with that number is a different zero).')
        if c['mislabeled_runs']:
            more = '' if c['mislabeled_run_count'] <= len(c['mislabeled_runs']) else f' (first {len(c["mislabeled_runs"])} of {c["mislabeled_run_count"]})'
            L.append(f'  Mislabeled stretches{more}, by coil number: ' + '; '.join(f'{x:,} to {y:,} ({y - x + 1:,} rows)' for x, y in c['mislabeled_runs']) + '.')
        if 'zero_diff_rms' in c:
            L += ['', 'On the rows that lie between the same two zeros, scanner minus precise value:', '',
                  '| quantity | rms difference | largest difference | "big" compared | "big" differs |', '|---|---|---|---|---|',
                  f'| zero position | {c["zero_diff_rms"]:.1e} | {c["zero_diff_max"]:.1e} | | |']
            for key, lab in (('flat', 'flat length'), ('len3', '3D length'), ('reach', 'reach')):
                L.append(f'| {lab} | {c[key + "_diff_rms"]:.1e} | {c[key + "_diff_max"]:.1e} | {c[key + "_big_compared"]:,} | {c[key + "_big_differ"]:,} '
                         f'(scanner {c[key + "_big_scanner"]:,} big, here {c[key + "_big_here"]:,}) |')
    L += ['', '## B on this file (quick look, no error bars; `analysis/stats.py` gives the proper numbers)', '',
          f'flat {r["B"]["flat"]:.4f} · 3D {r["B"]["len3"]:.4f} · reach {r["B"]["reach"]:.4f} · gap {r["B"]["gap"]:.4f}', '',
          f'Run time: {r["seconds"]:.0f} s ({r["seconds_field"]:.0f} s for the sums over n).', '']
    open(path, 'w', encoding='utf-8').write('\n'.join(L))


if __name__ == '__main__':
    sys.stdout.reconfigure(errors='replace')
    main()
