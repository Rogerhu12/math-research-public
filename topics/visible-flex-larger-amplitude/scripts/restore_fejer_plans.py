"""Restore historical computation JSON plan versions (standard unified diffs, no research run).
From the topic directory: python3 scripts/restore_fejer_plans.py DESTINATION.
Use an empty scratch destination; overlay the restored computations on a scratch checkout
for any legacy consumer which addresses historical original source paths directly.
"""
import hashlib,json,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1]
out=pathlib.Path(sys.argv[1]).resolve()
if out==root or (out.exists() and any(out.iterdir())):raise SystemExit("Use an empty scratch tree.")
(out/'computations').mkdir(exist_ok=True,parents=True)
manifest=json.loads((root/'notes/2026-12-10-archived-fejer-plans.json').read_text())
def verify(data,rec):
    assert len(data)==rec['size'] and hashlib.sha256(data).hexdigest()==rec['sha256']
    assert hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()==rec['blob']
def put(name,data,rec):
    assert pathlib.Path(name).name==name
    verify(data,rec)
    dest=out/'computations'/name
    dest.write_bytes(data)
    dest.chmod(int(rec['mode'],8)&0o777)
    verify(dest.read_bytes(),rec)
import re
def split(raw):
    # Each original LF becomes the marker [LF]; each display separator
    # (a comma, escaped newline, or original LF) gets one virtual line break.
    assert b'[LF]' not in raw
    return re.sub(rb'(,|\\n|\[LF\])',rb'\1\n',raw.replace(b'\n',b'[LF]')).rstrip(b'\n')+b'\n'
def join(data):
    return data.replace(b'\n',b'').replace(b'[LF]',b'\n')
for name,rec in manifest['bases'].items():
    data=(root/'computations'/name).read_bytes()
    put(name,data,rec)
for name,rec in manifest['variants'].items():
    base=out/'computations'/rec['base']
    patch=(root/'computations'/(name+'.diff')).read_bytes()
    assert hashlib.sha256(patch).hexdigest()==rec['patch_sha256']
    view=out/"view.txt"
    view.write_bytes(split(base.read_bytes()))
    data=subprocess.check_output(['patch','-s','--batch','--forward','--fuzz=0','-o','-',str(view)],input=patch)
    view.unlink()
    data=join(data)
    put(name,data,rec)
print("All archived source bytes verified:",len(manifest['bases']),"bases,",len(manifest['variants']),"variants.")
