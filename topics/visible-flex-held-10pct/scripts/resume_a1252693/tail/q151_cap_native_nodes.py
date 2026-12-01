"""Recover every physical circle and metric sample from a verified original twofold native cap."""
import argparse,gzip,json,os,subprocess
from pathlib import Path
import numpy as np
from q151_annulus import digest

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('work','source','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap.add_argument('--root',type=Path,help='Verified binary all-node Newton solve, if the original cloud packet is absent');ap.add_argument('--substeps',type=int,default=8);a=ap.parse_args();work=a.work.resolve();source=a.source.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True)
    bind=json.loads((work/'binding.json').read_text());cfg=json.loads((work/'runtime.json').read_text());stages=144*cfg['depth'];assert 1<=a.substeps<=32 and cfg['spacing']==2 and cfg['modes'] in (24,32,40,42,44,48)
    if a.root:
        st=a.root/'verified-state.npz';raw=np.load(st)['states'];last=json.loads((a.root/'history.json').read_text())[-1];assert last['fresh_jacobian'] and last['norm']==max(last['blocks'].values())<1e-9
    else:
        st=work/'response.json.gz';rec=json.loads((work/'return.json').read_text());assert rec['packet']==digest(st) and rec['verified'] and rec['field']==bind['annulus_sha256'];b=json.loads(gzip.decompress(st.read_bytes()));resp=b['response'];raw=np.asarray(resp['checkpoint']['states']);assert resp['converged'] and resp['residual']==max(resp['blocks'].values())<1e-9 and resp['checkpoint']['cutHeight']==bind['computational_H']
    assert raw.shape==(stages+1,2*cfg['modes']) and np.isfinite(raw).all();ns=source/'native';sc=ns/'scripts';op=sc/'950f-tail-stage-port-v3.mjs';core=sc/'950f-tail-stage-core.mjs';body=core.read_text();f=body[body.index(' function cutJets(node){'):body.index(' const graphCache=')];f=f.replace('function cutJets(node){','function jetsAt(c,node,x,port){const engine=c.engine,profile=c.profiles[0],jetsEvaluator=createMomentumPhysicalJetEvaluator(engine,{spacing:2});const spacing=2;').replace('y[M+j]*=rho','y[M+j]*=port').replace('profile,1','profile,x')
    pre=op.read_text().split('let last=null,call=0',1)[0];suf='''
const {createMomentumPhysicalJetEvaluator}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs')));const K=2*M;
const fspec=JSON.parse(fs.readFileSync(process.argv[3])),rows=[],nodes=[],N=dn.tail.cells.length,h=fspec.h;
function metric(p,x){const z=p(x);rows.push([h*z.r,Math.exp(z.logw),Math.exp(z.logw)*z.dlogwdx/(h*z.drdx)]);}
for(const {n,state} of fspec.states){
 const c=dn.tail.cells[Math.min(n,N-1)],v=jetsAt(c,Float64Array.from(state),n===N?0:1,n===N?1:c.portRatio);
 nodes.push([h*v.radius,h*v.backgroundSecond,...v.height.map(z=>z*h),...v.slope,...v.second.map(z=>z/h),v.meanSlopeCorrection,v.meanSecondCorrection/h]);
 if(n<N){const p=c.profiles[0];for(let k=0;k<=fspec.substeps;k++)metric(p,k/fspec.substeps);for(const x of p.integrationBreakpoints??[])metric(p,x);}
 if(n===N){const c=physical.cells[cfg.depth];for(const p of c.profiles){for(let k=0;k<=16*fspec.substeps;k++)metric(p,k/(16*fspec.substeps));for(const x of p.integrationBreakpoints??[])metric(p,x);}}
}
fs.writeFileSync(process.argv[4],JSON.stringify({rows,nodes,cuff:h*physical.parameters.rCuff,lo:h*physical.cells[cfg.depth].profiles[0](0).r}));'''
    driver=sc/'q151-complete-node-readback.mjs';driver.write_text(pre+f+suf);ref=ns/'repro/source-root';graph=source/'graph.json';env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=digest(graph),VISIBLE_FLEX_NATIVE_MANIFEST=str(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'));key=digest(st);results=[]
    for key_name in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key_name,None)
    for b in range(0,stages+1,80):
        target=out/f'{key[:10]}-s{a.substeps}-{b:04d}.json';inp=out/'request.json';end=min(stages+1,b+80)
        if not target.exists():
            inp.write_text(json.dumps(dict(h=bind['h'],substeps=a.substeps,states=[dict(n=i,state=raw[i].tolist()) for i in range(b,end)]),separators=(',',':')))
            subprocess.run(['node','--max-old-space-size=450',driver,work/'runtime.json',inp,target],env=env,check=True)
        item=json.loads(target.read_text());assert len(item['nodes'])==end-b;results.append(item)
    nodes=np.concatenate([x['nodes'] for x in results]);nodes[:,1]/=bind['h']**2;g=np.concatenate([x['rows'] for x in results]);assert np.isfinite(g).all() and np.isfinite(nodes).all() and (np.diff(nodes[:,0])<0).all();ix=np.argsort(g[:,0]);g=g[ix];keep=np.r_[True,np.diff(g[:,0])>0];g=g[keep];lo=results[0]['lo'];cuff=results[0]['cuff'];assert 0<cuff<lo<nodes[-1,0] and abs(g[0,0]/lo-1)<1e-12
    dest=out/'physical.npz';np.savez_compressed(dest,nodes=nodes,background=g,cuff=cuff,rotational=lo,field=bind['annulus_sha256'],metric=bind['annulus_geometry'],source=key,substeps=a.substeps)
    record=dict(nodes=len(nodes),samples=len(g),physical=digest(dest),field=bind['annulus_sha256'],metric=bind['annulus_geometry'],source=key,cuff=cuff,rotational=lo,finite_terminal=nodes[-1,0]);(out/'physical.json').write_text(json.dumps(record,indent=2)+'\n');print(record)
if __name__=='__main__':main()
