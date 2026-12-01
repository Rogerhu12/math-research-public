"""Recover the computational radial two-jets of every original shooting circle."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess

import numpy as np


def read(p):
    return json.loads(p.read_bytes())


def sha(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def main():
    arg=argparse.ArgumentParser(description=__doc__)
    for name in ('work','root','cut-jets','collar','out'):
        arg.add_argument('--'+name,type=Path,required=True)
    arg.add_argument('--block',type=int,default=64)
    a=arg.parse_args()
    work=a.work.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
    cfg=read(work/'runtime.json');bind=read(work/'binding.json');ret=read(a.collar/'return.json')
    m=cfg['modes'];n=144*cfg['depth'];state=a.root/'verified-state.npz'
    assert 1<=a.block<=n and m==ret['modes'] and n==ret['stages']
    assert sha(state)==ret['source_state'] and sha(work/'binding.json')==ret['native_binding']
    assert ret['original_FJ_wire_pair_verified'] and ret['field']==bind['annulus_sha256'] and ret['metric']==bind['annulus_geometry']
    last=read(a.root/'history.json')[-1]
    assert last['fresh_jacobian'] and max(last['blocks'].values())==last['norm']<1e-9
    assert min(last['A'],last['D'])>0 and last['input_fingerprint']==ret['root_input_fingerprint']
    with np.load(state) as z:
        states=z['states']
        assert states.shape==(n+1,2*m) and np.isfinite(states).all()
    ns=work/'native';sc=ns/'scripts';op=sc/'950f-tail-stage-port-v3.mjs';core=sc/'950f-tail-stage-core.mjs'
    src=core.read_text()
    piece=src[src.index(' function cutJets(node){'):src.index(' const graphCache=')]
    assert piece.count('function cutJets(node){')==piece.count('y[M+j]*=rho')==1
    piece=piece.replace('function cutJets(node){','function jetsAt(c,node,x,port){const engine=c.engine,profile=c.profiles[0],jetsEvaluator=createMomentumPhysicalJetEvaluator(engine,{spacing:2});const spacing=2;').replace('y[M+j]*=rho','y[M+j]*=port').replace('profile,1','profile,x')
    pre=op.read_text().split('let last=null,call=0',1)[0]
    post="""
const {createMomentumPhysicalJetEvaluator}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs')));
const K=2*M;
const req=JSON.parse(fs.readFileSync(process.argv[3])),N=dn.tail.cells.length;
const rows=req.states.map(({n,state})=>{
 const c=dn.tail.cells[Math.min(n,N-1)],v=jetsAt(c,Float64Array.from(state),n===N?0:1,n===N?1:c.portRatio);
 return [n,v.radius,...v.height,...v.slope,...v.second,v.meanSlopeCorrection,v.meanSecondCorrection];
});
fs.writeFileSync(process.argv[4],JSON.stringify({source:req.source,first:req.states[0].n,rows}));
"""
    driver=sc/'q151-computational-circles.mjs';driver.write_text(pre+piece+post)
    ref=ns/'repro/source-root';env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),
        CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(work/'graph.json'),
        M3_FULL_GRAPH_SHA256=sha(work/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(ns/'native-manifest.json'),
        VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=sha(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    for name in ('LD_LIBRARY_PATH','LD_PRELOAD'):
        env.pop(name,None)
    source=dict(state=sha(state),binding=sha(work/'binding.json'),graph=sha(work/'graph.json'),runtime=sha(work/'runtime.json'),
                source=sha(driver),native_core=sha(core),native_port=sha(op),cut_jets=sha(a.cut_jets),collar=sha(a.collar/'return.json'))
    rows=[];batches={}
    for first in range(0,n+1,a.block):
        end=min(first+a.block,n+1);part=out/f'circles-{first:04d}-{end:04d}.json';request=out/'request.json'
        if not part.exists():
            request.write_text(json.dumps(dict(source=source,states=[dict(n=i,state=states[i].tolist()) for i in range(first,end)]),separators=(',',':')))
            tmp=part.with_suffix('.tmp')
            subprocess.run(['node','--max-old-space-size=400',driver,work/'runtime.json',request,tmp],env=env,check=True)
            tmp.replace(part)
        row=read(part)
        assert row['source']==source and row['first']==first and [v[0] for v in row['rows']]==list(range(first,end))
        batches[part.name]=sha(part);rows.extend(row['rows'])
    data=np.array(rows);assert data.shape==(n+1,3*m+4) and np.isfinite(data).all() and (np.diff(data[:,1])<0).all()
    circles=read(a.collar/'terminal/circles.json');cut=read(a.cut_jets)['jets']
    def numbers(z):
        return [z['radius'],*z['height'],*z['slope'],*z['second'],z['meanSlopeCorrection'],z['meanSecondCorrection']]
    assert rows[0][1:]==numbers(cut) and rows[-1][1:]==numbers(circles['circles'][-1])
    dest=out/'computational-circles.npz'
    np.savez_compressed(dest,nodes=data,source_state=source['state'],field=ret['field'],metric=ret['metric'])
    packet=dict(input=source,batches=batches,field=ret['field'],metric=ret['metric'],modes=m,stages=n,
                all_circles_sha256=sha(dest),nodes=n+1,inner_terminal_and_outer_cut_words_checked=True)
    (out/'return.json').write_text(json.dumps(packet,indent=2)+'\n')
    print(json.dumps({k:v for k,v in packet.items() if k not in ('input','batches')}),flush=True)


if __name__=='__main__':
    main()
