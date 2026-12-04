"""Checks of docs/paper.tex that need no LaTeX installation.

Usage:
    python analysis/check_paper_tex.py

1. The file is plain ASCII without tabs or other control characters (accents and symbols are LaTeX commands).
2. Braces, environments and inline math are balanced.
3. Every \\cite and \\ref has its \\bibitem or \\label, and every \\bibitem is cited.
4. Every figure file exists.
5. The numbers with three or more decimals are the same, with the same counts, as in docs/paper.md.
   So the two versions cannot drift apart unnoticed. (Whether they are right is the job of
   analysis/check_note.py, which accepts either file.)
"""
import collections, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NUM = re.compile(r'(?<![\w.])\d+\.\d{3,}(?!\d)')


def numbers(text):
    text = re.sub(r'arXiv:\S+', '', text)
    return collections.Counter(NUM.findall(text))


def main():
    sys.stdout.reconfigure(errors='replace')
    tex_path = os.path.join(ROOT, 'docs', 'paper.tex')
    tex = open(tex_path, encoding='utf-8').read()
    md = open(os.path.join(ROOT, 'docs', 'paper.md'), encoding='utf-8').read()
    problems = []
    # 1. ASCII
    for ln, line in enumerate(tex.split('\n'), 1):
        bad = [c for c in line.rstrip('\r') if ord(c) > 126 or ord(c) < 32]     # also tabs and other control characters
        if bad:
            problems.append(f'line {ln}: non-ASCII or control character(s) {"".join(sorted(set(bad)))!r}')
    body = '\n'.join(l.split('%')[0] if not re.search(r'\\%', l) else re.sub(r'(?<!\\)%.*', '', l) for l in tex.split('\n'))
    # 2. braces, environments, inline math
    depth = 0
    for ln, line in enumerate(body.split('\n'), 1):
        for i, c in enumerate(line):
            if i and line[i - 1] == '\\':
                continue
            depth += (c == '{') - (c == '}')
            if depth < 0:
                problems.append(f'line {ln}: closing brace without an opening one'); depth = 0
    if depth:
        problems.append(f'{depth} brace(s) left open')
    stack = []
    for m in re.finditer(r'\\(begin|end)\{([^}]+)\}', body):
        if m.group(1) == 'begin':
            stack.append(m.group(2))
        elif not stack or stack.pop() != m.group(2):
            problems.append(f'\\end{{{m.group(2)}}} does not match')
    if stack:
        problems.append(f'environment(s) left open: {stack}')
    for ln, line in enumerate(body.split('\n'), 1):
        if len(re.findall(r'(?<!\\)\$', line)) % 2:
            problems.append(f'line {ln}: odd number of $ signs')
    # 3. citations and references
    bib = set(re.findall(r'\\bibitem\[[^\]]*\]\{([^}]+)\}', body))
    cited = {k.strip() for g in re.findall(r'\\cite\{([^}]+)\}', body) for k in g.split(',')}
    labels = set(re.findall(r'\\label\{([^}]+)\}', body))
    refs = set(re.findall(r'\\ref\{([^}]+)\}', body))
    for k in sorted(cited - bib): problems.append(f'\\cite{{{k}}} has no \\bibitem')
    for k in sorted(bib - cited): problems.append(f'\\bibitem {k} is never cited')
    for k in sorted(refs - labels): problems.append(f'\\ref{{{k}}} has no \\label')
    for k in sorted(labels - refs): problems.append(f'\\label{{{k}}} is never referenced')
    # 4. figures
    gp = re.search(r'\\graphicspath\{\{([^}]*)\}\}', body)
    figdir = os.path.normpath(os.path.join(ROOT, 'docs', gp.group(1) if gp else '.'))
    figs = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}', body)
    for f in figs:
        if not os.path.exists(os.path.join(figdir, f)):
            problems.append(f'figure file not found: {f}')
    # 5. the same numbers as the Markdown version
    a, b = numbers(tex), numbers(md)
    for k in sorted(set(a) | set(b)):
        if a[k] != b[k]:
            problems.append(f'number {k}: {a[k]} time(s) in paper.tex, {b[k]} in paper.md')
    print(f'paper.tex: {len(tex.split())} words of source, {len(bib)} references, {len(figs)} figures, '
          f'{sum(a.values())} numbers with 3+ decimals')
    print('all checks passed' if not problems else '\n'.join('  ' + p for p in problems))
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
