"""Fast repository checks that need no data: every Python file compiles, and every relative link
in the top-level Markdown files points at a file or folder that exists.

Usage: python3 -I scripts/check_repo.py
"""
import os, re, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP = {'.git', '__pycache__', 'node_modules'}
bad = 0
n = 0
for d, dirs, files in os.walk(ROOT):
    dirs[:] = [x for x in dirs if x not in SKIP]
    for f in files:
        if f.endswith('.py'):
            n += 1
            path = os.path.join(d, f)
            try:
                compile(open(path, encoding='utf-8').read(), path, 'exec')
            except SyntaxError as e:
                print('does not compile:', os.path.relpath(path, ROOT), e)
                bad += 1
print(f'{n} Python files checked')
for md in sorted(f for f in os.listdir(ROOT) if f.endswith('.md')):
    text = open(os.path.join(ROOT, md), encoding='utf-8').read()
    for target in re.findall(r'\]\(([^)\s]+)\)', text):
        if re.match(r'[a-z]+:', target) or target.startswith('#'):
            continue
        p = urllib.parse.unquote(target.split('#')[0])
        if p and not os.path.exists(os.path.join(ROOT, p)):
            print(f'{md}: broken link {target}')
            bad += 1
print('links checked in top-level Markdown files')
sys.exit(1 if bad else 0)
