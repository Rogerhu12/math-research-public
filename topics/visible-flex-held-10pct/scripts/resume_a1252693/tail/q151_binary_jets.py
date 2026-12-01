"""Bind the original physical cut jets and (3M+2) by M DN to a fresh binary root."""
import argparse,gzip,json,os,subprocess
from pathlib import Path
import numpy as np
from q151_annulus import W,R,digest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ('work','root','out'):p.add_argument('--'+n,type=Path,required=True)
    p.add_argument('--audit-block',type=int,default=64)
    a=p.parse_args();assert 1<=a.audit_block<=1152;work=a.work.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True);bind=json.loads((work/'binding.json').read_text());history=json.loads((a.root/'history.json').read_text());last=history[-1]
    assert last['fresh_jacobian'] and last['norm']==max(last['blocks'].values())<1e-9 and min(last['A'],last['D'])>0
    state=a.root/'verified-state.npz';ns=(work/'native').resolve();op=ns/'scripts/950f-tail-stage-port-v3.mjs';core=ns/'scripts/950f-tail-stage-core.mjs'
    M=len(bind['normalized_U']);assert M in (24,32,40,42,44,48)
    with np.load(state) as z:
        states=z['states'];G=z['graph'];assert states.shape==(144*json.loads((work/'runtime.json').read_text())['depth']+1,2*M) and G.shape==(M,M) and np.isfinite(states).all() and np.isfinite(G).all() and float(z['linear_backward_error'])<1e-11
        assert np.allclose(states[0,:M]*R**4,bind['computational_H'],rtol=1e-11,atol=max(abs(states[0,:M]))*R**4*1e-15)
    # Use the original source body unchanged, supplying the independently verified
    # exact same full-node tangent result to its tangentGraphAtCut call.
    s=core.read_text();start=s.index(' function heightJetJacobian(');stop=s.index(' function audit(',start)
    fn=s[start:stop].replace('tangentGraphAtCut(sol)','Float64Array.from(sol.graph)').replace('cutJets(plus)','dn.cutJets(plus)').replace('cutJets(minus)','dn.cutJets(minus)').replace('r=profile(1).r','r=zero.radius')
    if fn==s[start:stop] or 'function ' in fn.strip()[9:]:raise RuntimeError('Unexpected jet evaluator source')
    pre=op.read_text().split('let last=null,call=0',1)[0];suffix='''
const sol=JSON.parse(fs.readFileSync(process.argv[3],'utf8'));
if(!fs.existsSync(process.argv[4])){
  const jets=dn.cutJets(Float64Array.from(sol.states[0]));const J=heightJetJacobian(sol);
  fs.writeFileSync(process.argv[4],JSON.stringify({jets,J}));
}
const first=Number(process.argv[6]),end=Number(process.argv[7]);
if(!(first>=0&&first<end&&end<=dn.tail.cells.length&&dn.tail.cells.length===sol.states.length-1))throw Error('Invalid physical audit range');
dn.tail.cells=dn.tail.cells.slice(first,end);sol.states=sol.states.slice(first,end+1);
const audit=dn.audit(sol,cfg.auditSteps??cfg.steps);fs.writeFileSync(process.argv[5],JSON.stringify({first,end,audit}));
'''
    driver=ns/'scripts/q151-verified-cut.mjs';driver.write_text(pre+fn+suffix);source=out/'state.json';source.write_text(json.dumps(dict(states=states.tolist(),graph=G.ravel().tolist()),separators=(',',':')))
    refroot=ns/'repro/source-root';env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(refroot),CLOSING_TAIL_CACHE=str(refroot/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(work/'graph.json'),M3_FULL_GRAPH_SHA256=digest(work/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    # The original native manifest forbids unreviewed loader overrides.
    # Keep that guard; do not inject the parent Python toolchain into Node.
    for key in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key,None)
    results=[]
    def run_block(first,end):
        part=out/f'audit-{first:04d}-{end:04d}.json'
        if not part.exists():
            cmd=['node','--max-old-space-size=300','--max-semi-space-size=4',driver,work/'runtime.json',source,out/'jets.json',part,str(first),str(end)]
            try:subprocess.run(cmd,env=env,check=True)
            except subprocess.CalledProcessError as e:
                if e.returncode not in (-6,-9,134,137) or end-first<2:raise
                mid=(first+end)//2;run_block(first,mid);run_block(mid,end);return
        item=json.loads(part.read_text());assert (item['first'],item['end'])==(first,end) and all(np.isfinite(z) for z in item['audit'].values());results.append(item['audit'])
    for first in range(0,len(states)-1,a.audit_block):run_block(first,min(len(states)-1,first+a.audit_block))
    a1={k:(min if k in ('minD','minLeading') else max)(r[k] for r in results) for k in results[0]};(out/'audit.json').write_text(json.dumps(a1)+'\n');j=json.loads((out/'jets.json').read_text());H=np.asarray(bind['computational_H']);U=np.asarray(bind['normalized_U']);w=bind['physical_w'];jets=j['jets'];js=np.asarray(j['J']['matrix'],float).reshape(3*M+2,M)
    assert np.isfinite(js).all() and min(jets['minD'],jets['minLeading'],a1['minD'],a1['minLeading'])>0
    P=np.r_[jets['meanSlopeCorrection'],jets['slope']]/w;J=R*np.vstack([js[2*M],js[:M]]);second=np.r_[jets['meanSecondCorrection'],jets['second']]/bind['h'];dest=out/'boundary.npz'
    assert np.isfinite(P).all() and np.isfinite(J).all() and np.isfinite(second).all()
    np.savez_compressed(dest,U=U,P=P,J=J,physical_second=second,geometry=bind['annulus_geometry'],source_field=bind['annulus_sha256'])
    record=dict(verified=True,saved_root=digest(state),rho=bind['physical_ri'],field=bind['annulus_sha256'],metric=bind['annulus_geometry'],scale=bind['annulus_scale'],root_blocks=last['blocks'],
                J_shape=list(js.shape),min_A=last['A'],min_D=last['D'],Pnorm=float(max(abs(P))),max_second=float(max(abs(second))),audit=a1,boundary_sha256=digest(dest))
    (out/'return.json').write_text(json.dumps(record,indent=2)+'\n');print(record,flush=True)

if __name__=='__main__':main()
