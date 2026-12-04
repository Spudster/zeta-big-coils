// ZetaCoils: scans a range of zeta zeros on the critical line and writes per-coil metrics to CSV.
// Same math as the Zeta corkscrew generator page: Riemann–Siegel Z(t) with the C0 correction,
// zeros numbered from a good Gram point, fine rescan at near-misses, count check at a second Gram point.
//
// Usage:
//   dotnet run -c Release -- --from 1 --count 100000 --out coils.csv
// Options:
//   --from N       first coil (zero N to zero N+1). Default 1
//   --count N      number of coils. Default 10000
//   --out PATH     CSV path. Default coils.csv
//   --samples N    points per coil for lengths and reach. Default 64
//   --chunk N      zeros per parallel chunk. Default 4000
//   --threads N    worker threads. Default: all cores
//   --top N        rows in the near-miss summaries. Default 15

using System.Collections.Concurrent;
using System.Diagnostics;
using System.Globalization;
using System.Text;

static class Zeta
{
    public const double TP = 2 * Math.PI;
    static double[] LN = Array.Empty<double>(), IS = Array.Empty<double>();

    public static void Prepare(double tMax)
    {
        int n = (int)Math.Sqrt(tMax / TP) + 4;
        LN = new double[n + 1]; IS = new double[n + 1];
        for (int i = 1; i <= n; i++) { LN[i] = Math.Log(i); IS[i] = 1 / Math.Sqrt(i); }
    }

    public static double Theta(double t) =>
        t / 2 * Math.Log(t / TP) - t / 2 - Math.PI / 8 + 1 / (48 * t) + 7 / (5760 * t * t * t) + 31 / (80640 * Math.Pow(t, 5));

    public static double Density(double t) => Math.Log(t / TP) / TP;

    static double c0(double p) => Math.Cos(TP * (p * p - p - 1.0 / 16)) / Math.Cos(TP * p);
    static double C0(double p) => Math.Abs(Math.Cos(TP * p)) < 1e-5 ? (c0(p - 1e-4) + c0(p + 1e-4)) / 2 : c0(p);

    public static double Z(double t)
    {
        double a = Math.Sqrt(t / TP); int N = (int)Math.Floor(a); double p = a - N, T = Theta(t), s = 0;
        if (N >= LN.Length) throw new InvalidOperationException("Term table too small; call Prepare with a larger t.");
        for (int n = 1; n <= N; n++) s += Math.Cos(T - t * LN[n]) * IS[n];
        return 2 * s + (N % 2 == 1 ? 1 : -1) * Math.Pow(a, -0.5) * C0(p);
    }

    public static double Gram(long m)
    {
        double lo = TP, hi = 20, target = m * Math.PI;
        while (Theta(hi) < target) hi *= 2;
        for (int i = 0; i < 90; i++) { double md = (lo + hi) / 2; if (Theta(md) < target) lo = md; else hi = md; }
        return (lo + hi) / 2;
    }

    static bool Good(long m) { double z = Z(Gram(m)); return (m % 2 == 0 ? z : -z) > 0; }

    static double Bis(double lo, double hi, double zl, int iters)
    {
        for (int i = 0; i < iters; i++) { double md = (lo + hi) / 2, zm = Z(md); if ((zm > 0) == (zl > 0)) { lo = md; zl = zm; } else hi = md; }
        return (lo + hi) / 2;
    }

    public static double TApprox(long k)
    {
        double t = Math.Max(20, TP * k / Math.Log(k + 2));
        for (int i = 0; i < 8; i++) t = TP * (k - 7.0 / 8) / Math.Max(0.5, Math.Log(t / TP) - 1);
        return Math.Max(14, t);
    }

    public record ScanResult(Dictionary<long, double> Zeros, int Check, int Refined);

    // Zeros with index ka..kb (1-based), anchored at good Gram points below and above.
    // A good Gram point is only right up to an even number of zeros (Rosser's rule has exceptions, the first
    // near Gram point 13,999,525), so a failed check can be the anchor's fault. far moves both anchors that
    // many Gram points further out, clear of such a spot.
    public static ScanResult Scan(long ka, long kb, int div, int far = 0)
    {
        ka = Math.Max(1, ka);
        long m = Math.Max(-1, ka - 3 - far); while (m > -1 && !Good(m)) m--;
        long count = m + 1; double t = Gram(m), z = Z(t);
        double? tA = null, zA = null; double fineTo = double.NegativeInfinity, gM = double.PositiveInfinity; long? M = null; int refined = 0;
        var zt = new Dictionary<long, double>();
        void Hit(double lo, double hi, double zl) { count++; if (count >= ka && count <= kb) zt[count] = Bis(lo, hi, zl, 40); }
        while (true)
        {
            double dt = TP / Math.Log(Math.Max(t, 20) / TP) / div, t2 = Math.Min(t + dt, gM), z2 = Z(t2);
            if ((z > 0) != (z2 > 0)) Hit(t, t2, z);
            else if (tA.HasValue && (zA!.Value > 0) == (z > 0) && Math.Abs(z) < Math.Abs(zA.Value) && Math.Abs(z) < Math.Abs(z2) && Math.Abs(z) < 0.5)
            {
                double fd = dt / 40, u = Math.Max(tA.Value, fineTo), zu = Z(u);
                while (u < t2 - 1e-12) { double u2 = Math.Min(u + fd, t2), zu2 = Z(u2); if ((zu > 0) != (zu2 > 0)) { Hit(u, u2, zu); refined++; } u = u2; zu = zu2; }
                fineTo = t2;
            }
            tA = t; zA = z; t = t2; z = z2;
            if (count >= kb && M == null) { long mm = (long)Math.Ceiling(Theta(t) / Math.PI) + 1 + far; while (!Good(mm)) mm++; M = mm; gM = Gram(mm); }
            if (M != null && t >= gM) break;
        }
        return new ScanResult(zt, (int)(M!.Value + 1 - count), refined);
    }
}

struct Coil
{
    public long K; public double A, B, Flat, Len, Reach, Crest; public int GramDelta;
    public bool Big; public int Next; public double BaNext, BaInner;
}

static class Program
{
    static int Main(string[] args)
    {
        long from = 1, count = 10000; string outPath = "coils.csv"; int samples = 64, chunk = 4000, threads = Environment.ProcessorCount, top = 15;
        try
        {
        for (int i = 0; i < args.Length; i++)
        {
            string a = args[i], v = i + 1 < args.Length ? args[i + 1] : "";
            switch (a)
            {
                case "--from": from = long.Parse(v); i++; break;
                case "--count": count = long.Parse(v); i++; break;
                case "--out": outPath = v; i++; break;
                case "--samples": samples = int.Parse(v); i++; break;
                case "--chunk": chunk = int.Parse(v); i++; break;
                case "--threads": threads = int.Parse(v); i++; break;
                case "--top": top = int.Parse(v); i++; break;
                case "-h": case "--help": Console.WriteLine("dotnet run -c Release -- --from 1 --count 100000 --out coils.csv [--samples 64] [--chunk 4000] [--threads N] [--top 15]"); return 0;
                default: Console.Error.WriteLine("Unknown option " + a); return 1;
            }
        }
        }
        catch (Exception e) when (e is FormatException or OverflowException) { Console.Error.WriteLine("Every option needs a whole-number value (--out needs a path). See --help."); return 1; }
        if (from < 1 || count < 3) { Console.Error.WriteLine("--from must be >= 1 and --count >= 3"); return 1; }
        if (samples < 2 || chunk < 1 || threads < 1 || top < 0 || outPath == "") { Console.Error.WriteLine("--samples must be >= 2, --chunk and --threads >= 1, --top >= 0, and --out needs a path"); return 1; }
        if (count > int.MaxValue - 8) { Console.Error.WriteLine("--count is too large"); return 1; }
        var sw = Stopwatch.StartNew();
        long first = from, last = from + count - 1;               // coils first..last need zeros first..last+1
        long zFirst = Math.Max(1, first - 1), zLast = last + 2;   // one extra coil each side for neighbor comparisons
        Zeta.Prepare(Zeta.TApprox(zLast + 50) * 1.05 + 100);

        var chunks = new List<(long a, long b)>();
        for (long a = zFirst; a <= zLast; a += chunk) chunks.Add((a, Math.Min(zLast, a + chunk)));   // chunks overlap by one zero
        var zeros = new ConcurrentDictionary<long, double>();
        int bad = 0, refinedTotal = 0, done = 0;
        Parallel.ForEach(chunks, new ParallelOptions { MaxDegreeOfParallelism = threads }, c =>
        {
            var r = Zeta.Scan(c.a, c.b, 40);
            if (r.Check != 0) r = Zeta.Scan(c.a, c.b, 160, 40);
            if (r.Check != 0) Interlocked.Increment(ref bad);
            Interlocked.Add(ref refinedTotal, r.Refined);
            foreach (var kv in r.Zeros) zeros[kv.Key] = kv.Value;
            int d = Interlocked.Increment(ref done);
            Console.Error.Write($"\rZeros: {d}/{chunks.Count} chunks   ");
        });
        Console.Error.WriteLine();
        for (long k = zFirst; k <= zLast; k++) if (!zeros.ContainsKey(k)) { Console.Error.WriteLine($"Missing zero #{k}"); return 2; }

        long nC = zLast - zFirst;   // coils zFirst..zLast-1
        var coils = new Coil[nC];
        int doneC = 0;
        Parallel.For(0, (int)nC, new ParallelOptions { MaxDegreeOfParallelism = threads }, i =>
        {
            long k = zFirst + i; double a = zeros[k], b = zeros[k + 1];
            double flat = 0, len = 0, reach = 0, crest = (a + b) / 2, px = 0, py = 0, pt = a;
            for (int j = 0; j <= samples; j++)
            {
                double t = a + (b - a) * j / samples, z = (j == 0 || j == samples) ? 0 : Zeta.Z(t), T = Zeta.Theta(t), x = z * Math.Cos(T), y = -z * Math.Sin(T);
                if (j > 0) { double dx = x - px, dy = y - py, dd = t - pt; flat += Math.Sqrt(dx * dx + dy * dy); len += Math.Sqrt(dx * dx + dy * dy + dd * dd); }
                if (Math.Abs(z) > reach) { reach = Math.Abs(z); crest = t; } px = x; py = y; pt = t;
            }
            long j0 = (long)Math.Floor(Zeta.Theta(a) / Math.PI), j1 = (long)Math.Floor(Zeta.Theta(b) / Math.PI);
            coils[i] = new Coil { K = k, A = a, B = b, Flat = flat, Len = len, Reach = reach, Crest = crest, GramDelta = (int)(j1 - j0), Next = -1 };
            int d = Interlocked.Increment(ref doneC);
            if (d % 2000 == 0) Console.Error.Write($"\rCoils: {d:N0}/{nC:N0}   ");
        });
        Console.Error.WriteLine();

        for (int i = 0; i < nC; i++)
        {
            bool hasL = i > 0 || coils[i].K == 1, hasR = i + 1 < nC;
            coils[i].Big = (!(i > 0) || coils[i].Len > coils[i - 1].Len) && hasR && coils[i].Len > coils[i + 1].Len;
            if (!hasL) coils[i].Big = false;
            coils[i].BaNext = hasR ? Math.Abs(coils[i].Reach - coils[i + 1].Reach) / (coils[i].Reach + coils[i + 1].Reach) : double.NaN;
            if (i > 0 && hasR) { double rn = Math.Max(coils[i - 1].Reach, coils[i + 1].Reach), r = coils[i].Reach; coils[i].BaInner = r < rn ? (rn - r) / (rn + r) : 0; }
            else coils[i].BaInner = double.NaN;
        }
        int prevBig = -1;
        for (int i = 0; i < nC; i++) if (coils[i].Big) { if (prevBig >= 0) coils[prevBig].Next = i - prevBig - 1; prevBig = i; }

        var inv = CultureInfo.InvariantCulture;
        using (var w = new StreamWriter(outPath, false, new UTF8Encoding(false), 1 << 20))
        {
            w.WriteLine("coil_start_zero,coil_end_zero,start_t,end_t,gap,unfolded_gap,turn_pi,flat_length,length_3d,reach,crest_t,type,smaller_to_next_big,b_over_a_with_next,inner_loop_b_over_a,gram_turn");
            foreach (var c in coils)
            {
                if (c.K < first || c.K > last) continue;
                double gap = c.B - c.A, ug = gap * Zeta.Density((c.A + c.B) / 2), turn = (Zeta.Theta(c.B) - Zeta.Theta(c.A)) / Math.PI;
                string gram = c.GramDelta == 0 ? "two" : c.GramDelta >= 2 ? "skip" : "ok";
                w.WriteLine(string.Join(",", c.K.ToString(inv), (c.K + 1).ToString(inv), c.A.ToString("F6", inv), c.B.ToString("F6", inv), gap.ToString("F6", inv), ug.ToString("F6", inv),
                    turn.ToString("F4", inv), c.Flat.ToString("F5", inv), c.Len.ToString("F5", inv), c.Reach.ToString("F5", inv), c.Crest.ToString("F6", inv), c.Big ? "big" : "small",
                    c.Big && c.Next >= 0 ? c.Next.ToString(inv) : "", double.IsNaN(c.BaNext) ? "" : c.BaNext.ToString("F5", inv),
                    double.IsNaN(c.BaInner) ? "" : c.BaInner.ToString("F5", inv), gram));
            }
        }

        // Summary
        var view = coils.Where(c => c.K >= first && c.K <= last).ToArray();
        var between = view.Where(c => c.Big && c.Next >= 0).Select(c => c.Next).ToArray();
        long j0All = (long)Math.Floor(Zeta.Theta(view[0].A) / Math.PI), j1All = (long)Math.Floor(Zeta.Theta(view[^1].B) / Math.PI);
        var perTurn = new Dictionary<long, int>();
        foreach (var c in view) { long j = (long)Math.Floor(Zeta.Theta(c.A) / Math.PI); perTurn[j] = perTurn.GetValueOrDefault(j) + 1; }
        long turns = 0, fails = 0;
        for (long j = j0All + 1; j < j1All; j++) { turns++; if (perTurn.GetValueOrDefault(j) != 1) fails++; }

        Console.WriteLine($"Coils #{first:N0}–#{last:N0} (t {view[0].A:F3} to {view[^1].B:F3}) written to {outPath} in {sw.Elapsed.TotalSeconds:F1} s");
        Console.WriteLine($"Count checks: {(bad == 0 ? "all passed" : bad + " chunk(s) failed, zero numbers there may be shifted")} · fine scan caught {refinedTotal} close-pair zeros");
        Console.WriteLine($"Big coils: {view.Count(c => c.Big):N0} of {view.Length:N0} · average smaller between bigs {(between.Length > 0 ? between.Average() : double.NaN):F3} (random: 2.000)");
        Console.WriteLine("Smaller between bigs: " + string.Join("  ", between.GroupBy(x => Math.Min(x, 6)).OrderBy(g => g.Key).Select(g => $"{(g.Key == 6 ? "6+" : g.Key.ToString())}: {100.0 * g.Count() / between.Length:F1}%")) + "   (random: 1: 39.9%  2: 33.5%  3: 17.1%  4: 6.6%  5: 2.1%  6+: 0.8%)");
        Console.WriteLine($"Missed turns (Gram failures): {fails:N0} of {turns:N0} turns ({100.0 * fails / Math.Max(1, turns):F2}%)");
        Console.WriteLine($"Average unfolded gap: {view.Average(c => (c.B - c.A) * Zeta.Density((c.A + c.B) / 2)):F4}");
        Console.WriteLine($"\nClosest to the cardioid (inner-loop b/a):");
        foreach (var c in view.Where(c => !double.IsNaN(c.BaInner)).OrderByDescending(c => c.BaInner).Take(top))
            Console.WriteLine($"  #{c.K:N0} → #{c.K + 1:N0}  t {c.A:F3}  b/a {c.BaInner:F5}  gap {c.B - c.A:F5}  unfolded {(c.B - c.A) * Zeta.Density(c.A):F5}");
        Console.WriteLine($"\nNarrowest unfolded gaps:");
        foreach (var c in view.OrderBy(c => (c.B - c.A) * Zeta.Density((c.A + c.B) / 2)).Take(top))
            Console.WriteLine($"  #{c.K:N0} → #{c.K + 1:N0}  t {c.A:F3}  unfolded {(c.B - c.A) * Zeta.Density((c.A + c.B) / 2):F5}  gap {c.B - c.A:F5}");
        return bad == 0 ? 0 : 3;
    }
}
