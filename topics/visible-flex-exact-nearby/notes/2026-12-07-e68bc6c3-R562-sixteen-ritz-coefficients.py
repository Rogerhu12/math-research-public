"""Use the byte-identified R512 Fourier enclosure at physical index 30 instead of 14."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

notes=Path(__file__).resolve().parent
name='2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs'
original=(notes/name).read_bytes()
identity=hashlib.sha1(b'blob '+str(len(original)).encode()+b'\0'+original).hexdigest()
if identity!='fe85d21aa95271a66d40a13633241602f254cbc0':
    raise ValueError('changed original coefficient enclosure')
source=original.decode()
if source.count('const O=2,M=14,half=256')!=1:raise ValueError('changed Fourier cutoff')
source=source.replace('const O=2,M=14,half=256','const O=2,M=30,half=256')
with TemporaryDirectory() as local:
    work=Path(local)
    for dependency in re.findall(r"from '\./([^']+)'",source):
        (work/dependency).symlink_to(notes/dependency)
    entry=work/name
    entry.write_text(source)
    subprocess.run(['node','--max-old-space-size=4550',str(entry),sys.argv[1],
       '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb',sys.argv[2]],check=True)
