"""Select the source dependencies of the proof of classical integer abc.

Run from an empty directory with one argument, the upstream checkout.
Only source files and licensing notices are selected.
"""
from pathlib import Path
import re
import shutil
import subprocess
import sys

REV = "0a7d702ba75db81ba09de7600adeefcd637588c1"
root = Path(sys.argv[1]).resolve()
assert subprocess.check_output(
    ["git", "rev-parse", "HEAD"], cwd=root, text=True).strip() == REV
source = root / 'lean'
todo = ['OAI.NumberTheory.ABC.Main', 'OAI.NumberTheory.ABC.Effective.Main']
seen = set()
total = lines = 0
while todo:
    mod = todo.pop()
    if mod in seen:
        continue
    seen.add(mod)
    assert re.fullmatch(r'OAI(?:\.[\w\']+)+', mod), mod
    path = Path(mod.replace('.', '/') + '.lean')
    src = source / path
    assert not src.is_symlink() and src.resolve().is_relative_to(source)
    data = src.read_text(encoding='utf-8')
    for line in data.splitlines():
        match = re.match(r'^\s*(?:(?:public|private|meta|protected)\s+)*import\s+(?:all\s+)?(OAI\.[\w.\']+)', line)
        if match:
            todo.append(match.group(1))
    path.parent.mkdir(parents=True, exist_ok=True)
    assert not path.exists()
    shutil.copyfile(src, path)
    total += path.stat().st_size
    lines += len(data.splitlines())
print("Proof modules", len(seen), "lines", lines, "source bytes", total, flush=True)
assert len(seen) == 585 and total < 25000000
for name in ('LICENSE', 'lean-toolchain'):
    shutil.copyfile(source / name, name)
for directory, tag in ((source, 'LEAN'), (root, 'ROOT')):
    if (directory / 'NOTICE').is_file():
        shutil.copyfile(directory / 'NOTICE', 'NOTICE.' + tag)
assert Path('lean-toolchain').read_text().strip() == 'leanprover/lean4:v4.34.1'
