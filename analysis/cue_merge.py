"""Merge CUE result files (one row per matrix size N) into one file, sorted by N.

Usage:
    python analysis/cue_merge.py results/cue.json results/cue_base.json results/cue_large_N48.json results/cue_large_N64.json results/cue_large_N96.json

The first path is the output. A matrix size may appear in only one input (the runs use different seeds and
different numbers of coils, so rows are not averaged here).
"""
import json, sys


def main():
    out, inputs = sys.argv[1], sys.argv[2:]
    rows = {}
    for path in inputs:
        for r in json.load(open(path)):
            if r['N'] in rows:
                sys.exit(f"N = {r['N']} appears twice (second time in {path})")
            rows[r['N']] = r
    merged = [rows[n] for n in sorted(rows)]
    json.dump(merged, open(out, 'w'), indent=1)
    print(f"wrote {out}: {len(merged)} sizes, N = {merged[0]['N']} to {merged[-1]['N']}")


if __name__ == '__main__':
    main()
