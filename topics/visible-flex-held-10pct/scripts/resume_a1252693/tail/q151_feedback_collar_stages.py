"""Bind the actual 40 percent feedback output and pay its canonical two-depth return."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys

HERE=Path(__file__).resolve().parent
FIELD='f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975'
METRIC='7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c'
BASE_FIELD='5b492b4ea5841b54020f457b5661c1e27235af301bb8a9b428c1d48e50ac47cf'
BASE_CUT='1eda4b0d35a054d232d28453d27a06b66d63a6be708ab6b0f96d03c13519cf96'
ORIGINAL='8269f46bb405ec999c17a462a305c7f2ad5e3d3a842bf96e0ac31499b061172d'


def read(p):return json.loads(p.read_bytes())
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def rules(r):
    d=r/'rules'
    subprocess.run(['git','-C',d,'pull','--rebase','origin','main'],check=True)
    subprocess.run(['git','-C',d,'diff','--exit-code',os.environ['RULES_READ'],'HEAD','--','README.md',os.environ['TOPIC']+'/README.md'],check=True)
    with (r/'rules-read-heads.txt').open('a') as f:subprocess.run(['git','-C',d,'rev-parse','HEAD'],stdout=f,check=True)


def command(r,argv):
    rules(r)
    with subprocess.Popen(list(map(str,argv)),start_new_session=True) as child:
        try:
            while True:
                try:
                    status=child.wait(timeout=120)
                    if status:raise subprocess.CalledProcessError(status,argv)
                    return
                except subprocess.TimeoutExpired:rules(r)
        except BaseException:
            if child.poll() is None:os.killpg(child.pid,signal.SIGTERM)
            raise


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,required=True)
    a=p.parse_args();r=a.root.resolve();d=r/'design';j=r/'joint';b=r/'base';f=r/'feedback'
    ring=j/'ring-target-002';field=ring/'field-008.npz';geo=ring/'geometry-008.json';history=ring/'history.json'
    assert digest(field)==FIELD and digest(geo)=='c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1'
    accepted=next(v for v in read(history) if v['field_sha256']==FIELD and v['accepted'])
    assert accepted['metric']==METRIC and accepted['modes']==32 and accepted['angles']==264
    target=j/'proposals-full/target-002.json';assert digest(target)==accepted['target_sha256']
    path=[p for p in f.rglob('binding.json') if p.parent.name=='portable-native' and p.parent.parent.name=='deep-00' and read(p)['annulus_sha256']==FIELD]
    assert len(path)==1
    portable=path[0].parent;stage=portable.parent;root8=stage/'root';cut=stage/'independent-cut/boundary.npz'
    wires=stage/'portable-wire'
    anchor=d/'replay/field-021.npz';p8=d/'port32/linear-port.json';old=b/'jets09341/boundary.npz';ab=b/'native09341/binding.json'
    assert digest(anchor)==BASE_FIELD and digest(old)==BASE_CUT and read(ab)['annulus_sha256']==BASE_FIELD
    template=next(q.parent for q in (r/'template').rglob('design.json') if digest(q)==ORIGINAL)
    factory=r/'factory/bundle/topics/visible-flexible-closed-surface';chord=r/'source-work/chord-source'
    output=r/'canonical-science';output.mkdir(exist_ok=True);n8=r/'installed-eight'
    def py(name,*argv):command(r,[sys.executable,'-u',HERE/name,*argv])
    py('q151_native_dn.py','--work',n8,'--chord',chord,'--factory',factory,'--template',template,
       '--annulus',field,'--history',history,'--geometry',geo,'--angular-port',p8,'--affine-base-field',anchor,
       '--affine-target',target,'--affine-anchor-field',anchor,'--affine-anchor-boundary',old,
       '--affine-anchor-binding',ab,'--workers',3,'--export-input-only')
    if not cut.with_name('return.json').is_file():
        jet=output/'recovered-eight-jets';cut=output/'recovered-eight-cut/boundary.npz'
        py('q151_binary_jets.py','--work',n8,'--root',root8,'--out',jet,'--audit-block',48)
        py('q151_bound_cut.py','--work',n8,'--root',root8,'--jets',jet,'--out',cut.parent)
    ret=read(cut.with_name('return.json'))
    assert ret['verified_nonlinear_deep'] and ret['field']==FIELD and ret['metric']==METRIC
    assert ret['saved_root']==digest(root8/'verified-state.npz') and ret['boundary_sha256']==digest(cut)
    py('q151_canonical_collar.py','--native',n8,'--root',root8,'--boundary',cut,'--field',field,'--portable',portable,'--wires',wires,'--out',output/'canonical8')
    # The installed original physical factory lives inside the native working directory.
    # Compute each mode again at the deeper cutoff before its independent prefix verification.
    graphdir=output/'graphs';graphdir.mkdir(exist_ok=True)
    for m,prev in [(24,[]),(32,[graphdir/'m24/linear-port.json'])]:
        command(r,['node','--no-use-std-math-pow','--expose-gc','--max-old-space-size=160','--max-semi-space-size=4',
                   HERE/'q151_extension.mjs',n8/'factory',template,graphdir/f'm{m}',m,10,*prev])
    py('q151_canonical_deepen.py','--native8',portable,'--root8',root8,'--boundary8',cut,'--collar8',output/'canonical8',
       '--field',field,'--history',history,'--geometry',geo,'--port8',p8,'--port10',graphdir/'m32/linear-port.json',
       '--prefix10',graphdir/'m24/linear-port.json','--chord',chord,'--factory',factory,'--template',template,
       '--out',r/'deep-scratch','--angles',264,'--workers',3,'--span',18,'--audit-block',48)
    rules(r)


if __name__=='__main__':main()
