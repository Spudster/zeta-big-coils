"""Check that the numbers quoted in the write-up appear in the result files.

Usage:
    python analysis/check_note.py [docs/note.md]

Every number in the note with three or more decimals is looked up among all numbers found in results/
(.md, .txt and .json files; JSON values are rounded to the note's number of decimals). Numbers that can't be
found are listed with their line. A miss is either a typo or a value derived by hand (a difference, a ratio),
which should then be explained in the text or produced by a script.
"""
import bisect, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# constants quoted from the literature (checked against the source, not produced by our scripts)
CITED = {'1.57314'}   # Lambda of Bogomolny, Bohigas, Leboeuf, Monastra (2006)
NUM = re.compile(r'(?<![\w.])[-+−]?\d+\.\d+(?:[eE][-+]?\d+)?')


def pool():
    vals = []
    for pat in ('*.md', '*.txt', '*.json'):
        for path in glob.glob(os.path.join(ROOT, 'results', pat)):
            if os.path.basename(path) == 'summary.md':
                continue  # prose written by hand, not script output
            text = open(path, encoding='utf-8', errors='replace').read()
            for m in NUM.finditer(text):
                try: vals.append(abs(float(m.group().replace('−', '-'))))
                except ValueError: pass
    return sorted(set(vals))


def found(vals, x, decimals):
    tol = 0.5 * 10 ** -decimals + 1e-12
    i = bisect.bisect_left(vals, x - tol)
    return i < len(vals) and vals[i] <= x + tol


def main():
    note = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'docs', 'note.md')
    sys.stdout.reconfigure(errors='replace')   # Windows consoles default to cp1252
    vals = pool()
    misses, checked = [], 0
    for ln, line in enumerate(open(note, encoding='utf-8'), 1):
        line = re.sub(r'arXiv:\S+', '', line)   # arXiv identifiers are not results
        for m in re.finditer(r'(?<![\w.])\d+\.\d{3,}(?!\d)', line):
            tok = m.group()
            if tok in CITED: continue
            checked += 1
            if not found(vals, float(tok), len(tok.split('.')[1])):
                misses.append((ln, tok, line.strip()[:110]))
    print(f"{checked} numbers with 3+ decimals checked against {len(vals):,} values from results/")
    if not misses:
        print("all found")
    for ln, tok, ctx in misses:
        print(f"  line {ln}: {tok}   | {ctx}")
    sys.exit(1 if misses else 0)


if __name__ == '__main__':
    main()
