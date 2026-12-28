#!/usr/bin/env python3
"""Checks every circuit in this folder: AND gates, logic levels, and equality with the official truth table on all input patterns.

    python3 check.py                      standard Python only, a few seconds
    python3 check.py --contest DIR        takes the truth tables from your own clone of the contest repository
    python3 check.py ex161 ex183          only these functions

If ABC is installed (as abc or yosys-abc), it computes every truth table a second time.
"""
import csv, os, shutil, subprocess, sys, tarfile, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ABC = shutil.which('abc') or shutil.which('yosys-abc')


def simulate(path):
    """Reads a binary AIGER file. Returns gates, levels and one integer per output; bit p of it is the value for input pattern p."""
    data = open(path, 'rb').read()
    head, rest = data.split(b'\n', 1)
    _, m, i, latches, o, ands = head.split()[:6]
    m, i, latches, o, ands = int(m), int(i), int(latches), int(o), int(ands)
    assert latches == 0 and m == i + ands, path
    outs = []
    for _ in range(o):
        line, rest = rest.split(b'\n', 1)
        outs.append(int(line))
    patterns = 1 << i
    full = (1 << patterns) - 1
    value = [0] * (2 * m + 2)
    level = [0] * (m + 1)
    value[1] = full
    for k in range(i):
        step = 1 << k
        w, t = ((1 << step) - 1) << step, 2 * step
        while t < patterns:
            w |= w << t
            t *= 2
        value[2 * k + 2], value[2 * k + 3] = w, full ^ w
    pos = 0

    def delta():
        nonlocal pos
        x = shift = 0
        while True:
            c = rest[pos]
            pos += 1
            x |= (c & 127) << shift
            shift += 7
            if c < 128:
                return x

    for k in range(ands):
        g = 2 * (i + k + 1)
        a = g - delta()
        b = a - delta()
        value[g] = value[a] & value[b]
        value[g + 1] = full ^ value[g]
        level[g >> 1] = 1 + max(level[a >> 1], level[b >> 1])
    return ands, max(level[x >> 1] for x in outs), [value[x] for x in outs]


def abc_table(path, tmp):
    out = os.path.join(tmp, 'table')
    if os.path.exists(out):
        os.remove(out)
    subprocess.run([ABC, '-q', f'&read {path}; &write_truths {out}'], capture_output=True)
    return [int(x, 16) for x in open(out).read().split()] if os.path.exists(out) else None


def main():
    args = sys.argv[1:]
    clones = []
    if '--contest' in args:
        k = args.index('--contest')
        clones = [a for a in args[k + 1:] if os.path.isdir(a)]
        args = args[:k] + [a for a in args[k + 1:] if a not in clones]
    rows = [r for r in csv.DictReader(open(os.path.join(HERE, 'sizes.csv'))) if not args or r['function'] in args]
    wrong = checked = 0
    fewer, flat = set(), set()
    with tempfile.TemporaryDirectory() as tmp:
        if clones:
            where = [os.path.join(c, 'benchmarks') for c in clones]
        else:
            for f in sorted(x for x in os.listdir(os.path.join(HERE, 'truth')) if x.endswith('.tar.gz')):
                with tarfile.open(os.path.join(HERE, 'truth', f)) as t:
                    t.extractall(tmp, filter='data') if hasattr(tarfile, 'data_filter') else t.extractall(tmp)
            where = [tmp]
        tables = {f[:-6]: os.path.join(d, f) for w in where for d, _, fs in os.walk(w) for f in fs if f.endswith('.truth') and not f.startswith('.')}
        for r in rows:
            official = [int(x, 2) for x in open(tables[r['function']]).read().split()]
            published, contest_levels = int(r['published_gates']), int(r['contest_levels'])
            for kind in ('fewest', 'flat'):
                if not r[f'{kind}_gates']:
                    continue
                path = os.path.join(HERE, 'circuits', kind, r['function'] + '.aig')
                gates, levels, outs = simulate(path)
                ok = outs == official and (gates, levels) == (int(r[f'{kind}_gates']), int(r[f'{kind}_levels']))
                if ABC:
                    ok = ok and abc_table(path, tmp) == official
                checked += 1
                wrong += not ok
                if ok and gates <= 0.99 * published and gates <= published - 2:
                    fewer.add(r['function'])
                    if levels <= contest_levels:
                        flat.add(r['function'])
                print(f"{r['function']} {kind:6} {gates:5} gates {levels:4} levels, published {published:5} gates {contest_levels:4} levels"
                      f"  {100 * (gates / published - 1):+6.1f} %  {'equal' if ok else 'WRONG'}")
    print(f"{checked} circuits checked with {'two programs (this one and ABC)' if ABC else 'this program (ABC not found)'}, {wrong} wrong")
    print(f"{len(fewer)} functions with fewer gates than any published circuit I found, {len(flat)} of them with no more levels than the smallest circuit of the contest")
    return wrong > 0


if __name__ == '__main__':
    sys.exit(main())
