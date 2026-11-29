"""Read one named member of a completed scientific archive without modifying any bytes."""
import hashlib
from pathlib import Path


def checked(z,ix,name,size,digest,root):
    p=Path(name)
    if p.is_absolute() or '..' in p.parts or name not in ix:raise ValueError('Unsupported completed member '+name)
    info=ix[name]
    if info.file_size!=size:raise ValueError('Wrong byte count '+name)
    raw=z.read(info)
    if len(raw)!=size or hashlib.sha256(raw).hexdigest()!=digest:raise ValueError('Incorrect completed bytes '+name)
    dest=Path(root)/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
    return raw
