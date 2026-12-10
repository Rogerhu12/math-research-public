"""Restore the two exact trace-projection source packages; no scientific calculation."""
import hashlib,json,sys
from pathlib import Path
path=Path(__file__).with_name('trace-orthogonality-source.json')
buf=path.read_bytes()
def identity(s):
    return hashlib.sha1(b'blob '+str(len(s)).encode()+b'\0'+s).hexdigest()
assert identity(buf)=='316d008c6b03ba3f4b56d1aa27a0637ed6f56f7f'
obj=json.loads(buf);key='quarter_screw_trace_orthogonality.py'
fix='    # This restores the identical physical angular frame used by the parent Rings/Hull constructor.\n    C.canonical()\n'
assert obj['files'][key].count(fix)==1
obj['files'][key]=obj['files'][key].replace(fix,'')
assert obj['parents'].pop()=='5b4033e4b856eea69a07c5d7467983273dfdfb80'
old=json.dumps(obj,ensure_ascii=False,separators=(',',':')).encode()
assert len(old)==14095 and identity(old)=='5b4033e4b856eea69a07c5d7467983273dfdfb80'
if len(sys.argv)==2:Path(sys.argv[1]).write_bytes(old)
print('Exact corrected and import-failed source packages verified.')
