"""Reconstruct a completed 2026-11-13 publisher/pack-maintenance snapshot.

The caller's named sibling is the unchanged complete administrative program.
A half-open pair copies original byte lines; strings are literal UTF-8 edits.
With --emit-historical-source, print the original bytes without executing it.
"""
from hashlib import sha256
from pathlib import Path
import sys


def restore(namespace, basis, basis_sha, original_sha, parts):
    path = Path(namespace["__file__"])
    if Path(basis).name != basis:
        raise ValueError("expected a sibling maintenance program")
    source = path.with_name(basis).read_bytes()
    if sha256(source).hexdigest() != basis_sha:
        raise ValueError("administrative basis has changed")
    lines = source.splitlines(keepends=True)
    blocks = []
    for part in parts:
        if isinstance(part, str):
            blocks.append(part.encode("utf-8"))
        else:
            first, last = part
            if not 0 <= first <= last <= len(lines):
                raise ValueError("invalid source line range")
            blocks.append(b"".join(lines[first:last]))
    original = b"".join(blocks)
    if sha256(original).hexdigest() != original_sha:
        raise ValueError("historical publisher bytes differ")
    if namespace.get("__name__") == "__main__" and sys.argv[1:] == ["--emit-historical-source"]:
        sys.stdout.buffer.write(original)
    else:
        exec(compile(original, str(path), "exec"), namespace)
