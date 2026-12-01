"""Consume two exact returned archives for a mixed-boundary continuation and physical shoulder replay."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
GEO=HERE.parent/'geometry'
FIXED={
    'field':'f51939c9c9f83bab8a58f7c5a8d73b9f006daf5ffb86827d19f1b0105cb42975',
    'geom':'c915f8a843b67377461ac500c1b3b0681316d45d02a9f346afd794b31bbc10b1',
    'metric':'7dbece97bee21ef7c3c7ea5c340752e391896712bd0edc115d6dd1c910ca077c',
    'cut':'5b630d9bde632b177d8cc97fcfce75d579aa73a8a1e6231b11f94e534ada533e',
    'cut_native_J':'c81c2dac8e79d3954905e80028008b342e23049cc25c15c13231784c4ac6484d',
    'root':'a4652023adfc1770731a698beff13fb2f6cf56d3dfba5019c7187289d6eb76c6',
    'wire':'9089bfb9d7037ae2ef90b7b07392dec756c4560140307a58c74a078df1d87c5b',
    'raw':'a17cef96631f95b67a8820847f0e5a667522838d0f5f339a5832d459184da20c',
    'physical':'d63dbc011d4b601009eb6177a62ab2cd3ae2d09068bac721212abed61eebf38f',
    'outer':'e1965643a1b4d16525b44c325a640c65f064e82d90f21253f10d5b1178fa1d12',
    'native_binding':'496dfe37af18aba2907bfea1047040df4f5a2394e3be4f4c857ad817d251fc2c',
    'tangent':'de3c6437d87e1dc6abd8ee40df53905c3a90a196f70a80ee2816314c80e4b5bd'}
def sha(p):
    with p.open('rb') as handle:return hashlib.file_digest(handle,'sha256').hexdigest()
def read(p):return json.loads(p.read_text())
def write(p,data):p.write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')
def locate(root,pattern,expected,eligible=lambda p:True):
    found=[p for p in sorted(root.rglob(pattern)) if p.is_file() and eligible(p) and sha(p)==expected]
    if not found:raise FileNotFoundError(f'{pattern} with original SHA-256 {expected} in {root}')
    return found[0]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--operation',choices=('ring','shoulder'),required=True)
    for name in ('joint','feedback','out'):
        parser.add_argument('--'+name,type=Path,required=True)
    parser.add_argument('--rings',type=Path)
    parser.add_argument('--source',type=Path)
    parser.add_argument('--index',type=int)
    parser.add_argument('--factors',type=Path)
    parser.add_argument('--fractions',default='.01,.04,.125,.4,1')
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    joint=a.joint;feedback=a.feedback
    field=locate(joint,'field-*.npz',FIXED['field'],lambda p:(p.parent/'history.json').is_file())
    rows=read(field.parent/'history.json')
    records=[r for r in rows if r['accepted'] and r['field_sha256']==FIXED['field'] and r['metric']==FIXED['metric']]
    if len(records)!=1:raise ValueError('Require exactly one actual annulus record')
    rr=records[0];geom=field.parent/rr['geometry']
    if sha(geom)!=FIXED['geom']:raise ValueError('Changed fixed physical annulus metric')
    cut=locate(feedback,'boundary.npz',FIXED['cut'],lambda p:p.with_name('return.json').is_file())
    deep=read(cut.with_name('return.json'))
    raw=locate(feedback,'state.npz',FIXED['raw'],lambda p:p.with_name('summary.json').is_file() and p.with_name('physical.npz').is_file())
    seed=raw.parent;meta=read(seed/'summary.json')
    jac=locate(feedback,'shoulder-dn.npz',FIXED['tangent']);sj=read(jac.with_suffix('.json'))
    outer=locate(feedback,'outer-dn.npz',FIXED['outer']);outer_record=read(outer.with_suffix('.json'))
    # The F/J payload and root were already returned. Hash the exact saved originals and consume their bound cut.
    root=locate(feedback,'*state.npz',FIXED['root']);wire=locate(feedback,'004.output',FIXED['wire'])
    if not (deep['saved_root']==sha(root) and deep['bound_native_J']==FIXED['cut_native_J'] and sha(wire)==FIXED['wire'] and deep['verified_nonlinear_deep']
            and deep['verified'] and deep['field']==sha(field) and deep['metric']==FIXED['metric']
            and deep['boundary_sha256']==sha(cut) and deep['J_shape']==[98,32] and max(deep['root_blocks'].values())<1e-9
            and sha(seed/'physical.npz')==FIXED['physical']==meta['quintic_sha256']==sj['physical']
            and sj['state']==sha(raw)==meta['raw_sha256'] and sj['packet']==sha(jac) and sj['columns']==32
            and sj['rows']==70745 and sj['tangent_backward']<2e-12 and sj['verified_nonlinear_deep']
            and sj['tail']==outer_record['packet']==sha(outer) and outer_record['verified_nonlinear_deep']
            and outer_record['affine_native_binding']==FIXED['native_binding'] and outer_record['source_field']==sha(field)
            and outer_record['endpoint_source']==sha(cut)):
        raise ValueError('Original nonlinear root, field, shoulder, source Jacobian or common trace differs')
    write(a.out/'binding.json',dict(**FIXED,root_blocks=deep['root_blocks'],shoulder_backward=sj['tangent_backward'],
         original_shoulder_rows=sj['rows'],angles=rr['angles'],fractions=a.fractions,
         original_artifacts={'joint':15507745739,'fresh':15513542776}))
    if a.operation=='ring':
        argv=[GEO/'annulus_mixed_rim.py','--field',field,'--geometry',geom,'--native-anchor-field',field,
              '--boundary',cut,'--shoulder',seed,'--shoulder-jet',jac,'--angles',rr['angles'],
              '--fractions',a.fractions,'--tol','3e-10','--iterations',11,'--out',a.out/'rings']
    else:
        if a.rings is None or a.source is None or a.index is None or a.factors is None:parser.error('shoulder requires --rings, --source, --index, --factors')
        rows=read(a.rings/'history.json');r=rows[a.index];trial=a.rings/r['field'];g=a.rings/r['geometry']
        if not (r['accepted'] and r['source_annulus']==FIXED['field'] and r['field_sha256']==sha(trial)
                and r['source_shoulder_jacobian']==sha(jac) and r['source_inner_cut']==sha(cut)
                and r['geometry_file_sha256']==sha(g)==FIXED['geom']):raise ValueError('Different mixed ring')
        argv=[HERE/'e459_mixed_shoulder.py','--source',a.source,'--seed',seed,'--seed-jet',jac,
              '--base-field',field,'--mixed-field',trial,'--geometry',g,'--native-anchor-field',field,
              '--boundary',cut,'--tol','2e-8','--warm-stride',3,'--max-nodes',4000,'--out',a.out/'actual',
              '--paged-storage',a.factors/'paged','--factor-work',a.factors/'columns']
    command=[sys.executable,'-u',*map(str,argv)]
    write(a.out/'command.json',command)
    subprocess.run(command,check=True)
if __name__=='__main__':main()
