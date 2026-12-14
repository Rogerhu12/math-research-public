"""Restore byte-exact legacy source from readable line edits.

The original source is assembled and verified before it is compiled.
Only historical independent sources without executable hash or loader pins
are shared. No scientific budget is executed by this restoration module.
"""
from pathlib import Path
import hashlib
def restore(caller,base,base_sha,source_sha,edits):
    root=next(p for p in Path(caller).resolve().parents if p.name=="visible-flex-larger-amplitude")
    path=root/base
    assert path.resolve().is_relative_to(root)
    if base=='scripts/resume_20261120_curvature_qp_v4a.py':
        import runpy
        data=runpy.run_path(str(path.with_name('restore_qp_body.py')))['restore_qp'](path)
    else:
        data=path.read_bytes()
    assert hashlib.sha256(data).hexdigest()==base_sha
    lines=data.decode().splitlines(keepends=True)
    for i,j,value in reversed(edits):
        lines[i:j]=[value] if value else []
    source="".join(lines)
    assert hashlib.sha256(source.encode()).hexdigest()==source_sha
    return source
