"""Rerun analyses that need no downloads and compare their output with the committed results.

Usage: python3 -I scripts/reproduce_check.py [--quick]
--quick skips the slower reruns (about a minute). Exit code 1 if any output differs.
Each entry: the script, its arguments ({out} is a fresh temporary folder), the file it writes,
and the committed file it must match. Floats must agree to a relative tolerance of 1e-9.
"""
import json, math, os, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHECKS = [  # (label, script, args, written file, committed file, slow)
    ('SO2 sink budget (Amendment 10A)', 'so2_budget/01_so2_sink_budget.py', ['{out}/so2_sink_budget.json'],
     'so2_sink_budget.json', 'so2_budget/so2_sink_budget.json', False),
    ('O2 threshold for formaldehyde carbon (Amendment 21)', 'formaldehyde/o2_threshold.py', ['{out}'],
     'o2_threshold.json', 'formaldehyde/out/o2_threshold.json', True),
]


def same(a, b, path='$'):
    if isinstance(a, float) or isinstance(b, float):
        if isinstance(a, (int, float)) and isinstance(b, (int, float)) and math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-300):
            return None
        return f'{path}: {a!r} != {b!r}'
    if type(a) is not type(b):
        return f'{path}: type {type(a).__name__} != {type(b).__name__}'
    if isinstance(a, dict):
        if a.keys() != b.keys():
            return f'{path}: keys differ'
        for k in a:
            d = same(a[k], b[k], f'{path}.{k}')
            if d:
                return d
        return None
    if isinstance(a, list):
        if len(a) != len(b):
            return f'{path}: length {len(a)} != {len(b)}'
        for i, (x, y) in enumerate(zip(a, b)):
            d = same(x, y, f'{path}[{i}]')
            if d:
                return d
        return None
    return None if a == b else f'{path}: {a!r} != {b!r}'


def main():
    quick = '--quick' in sys.argv[1:]
    bad = 0
    for label, script, args, written, committed, slow in CHECKS:
        if quick and slow:
            print(f'SKIP  {label} (slow)')
            continue
        with tempfile.TemporaryDirectory() as out:
            cmd = [sys.executable, '-I', os.path.join(ROOT, script)] + [a.format(out=out) for a in args]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode:
                print(f'FAIL  {label}: script exited {r.returncode}\n{r.stderr[-2000:]}')
                bad += 1
                continue
            with open(os.path.join(out, written)) as f:
                new = json.load(f)
        with open(os.path.join(ROOT, committed)) as f:
            old = json.load(f)
        diff = same(new, old)
        print(f'{"FAIL" if diff else "OK"}    {label}' + (f': {diff}' if diff else ''))
        bad += bool(diff)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
