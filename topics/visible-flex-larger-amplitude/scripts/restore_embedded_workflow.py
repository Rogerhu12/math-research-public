"""Read the original single source of a historical workflow command.

When the local workflow changed, use an immutable commit in the local Git
history. A shallow checkout can fetch just that commit with the Git command
in the error message. No code or data is downloaded by this helper.
"""
from pathlib import Path
import subprocess, hashlib
def recover(caller, commit, name, start, count, indent, digest):
    root=next(x for x in Path(caller).resolve().parents if x.name=="visible-flex-larger-amplitude").parents[1]
    path=".github/workflows/"+name
    def extract(raw):
        rows=raw.splitlines(True)[start:start+count]
        b=b"".join(row[indent:] if row.startswith(b" "*indent) else row for row in rows)
        return b if hashlib.sha256(b).hexdigest()==digest else None
    local=root/path
    if local.is_file():
        out=extract(local.read_bytes())
        if out is not None:return out
    result=subprocess.run(["git","-C",str(root),"show",commit+":"+path],capture_output=True)
    if result.returncode==0:
        out=extract(result.stdout)
        if out is not None:return out
    raise RuntimeError("Missing original verified workflow. Use git fetch --depth=1 --filter=blob:none origin "+commit)
