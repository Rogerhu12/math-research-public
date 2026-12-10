"""Restore historical notes source versions (standard unified diffs, no research run).
From the topic directory: python3 scripts/restore_archived_versions.py DESTINATION.
Use an empty scratch destination; overlay the restored notes on a scratch checkout
for any legacy consumer which addresses historical original source paths directly.
"""
import hashlib,json,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1]
out=pathlib.Path(sys.argv[1]).resolve()
if out==root or (out.exists() and any(out.iterdir())):raise SystemExit("Use an empty scratch tree.")
(out/'notes').mkdir(exist_ok=True,parents=True)
manifest=json.loads((root/'notes/2026-12-10-archived-source-versions.json').read_text())
def verify(data,rec):
    assert len(data)==rec['size'] and hashlib.sha256(data).hexdigest()==rec['sha256']
    assert hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest()==rec['blob']
def put(name,data,rec):
    assert pathlib.Path(name).name==name
    verify(data,rec)
    dest=out/'notes'/name
    dest.write_bytes(data)
    dest.chmod(int(rec['mode'],8)&0o777)
    verify(dest.read_bytes(),rec)
for name,rec in manifest['bases'].items():
    data=(root/'notes'/name).read_bytes()
    put(name,data,rec)
for name,rec in manifest['variants'].items():
    base=out/'notes'/rec['base']
    patch=(root/'notes'/(name+'.diff')).read_bytes()
    assert hashlib.sha256(patch).hexdigest()==rec['patch_sha256']
    data=subprocess.check_output(['patch','-s','--batch','--forward','--fuzz=0','-o','-',str(base)],input=patch)
    put(name,data,rec)
print("All archived source bytes verified:",len(manifest['bases']),"bases,",len(manifest['variants']),"variants.")
