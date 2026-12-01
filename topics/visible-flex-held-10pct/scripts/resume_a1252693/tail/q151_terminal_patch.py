"""Read the physical terminal circle and enclose its explicit Hermite patch on the fixed cuff."""
import argparse,json,os,subprocess
from pathlib import Path
import numpy as np
from q151_annulus import digest

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('work','root','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();work=a.work.resolve();out=a.out.resolve();out.mkdir(exist_ok=True,parents=True);ns=work/'native';sc=ns/'scripts';op=sc/'950f-tail-stage-port-v3.mjs';core=sc/'950f-tail-stage-core.mjs';bind=json.loads((work/'binding.json').read_text());his=json.loads((a.root/'history.json').read_text());last=his[-1];assert last['fresh_jacobian'] and max(last['blocks'].values())<1e-9
    st=a.root/'verified-state.npz';Y=np.load(st)['states'];N=len(Y)-1;M=len(bind['normalized_U']);assert M in (24,32,40,42,44,48) and (N%144,Y.shape[1])==(0,2*M)
    # The inner end of each original native stage has local flux units. Its
    # stored state is already in that cell's chart and needs no port conversion.
    src=core.read_text();f=src[src.index(' function cutJets(node){'):src.index(' const graphCache=')];f=f.replace('function cutJets(node){','function jetsAt(c,node){const engine=c.engine,profile=c.profiles[0],jetsEvaluator=createMomentumPhysicalJetEvaluator(engine,{spacing:2});const spacing=2;').replace('for(let j=0;j<M;j++)y[M+j]*=rho;','').replace('profile,1','profile,0')
    pre=op.read_text().split('let last=null,call=0',1)[0];suf='''
const {createMomentumPhysicalJetEvaluator}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs')));const K=2*M;
const states=JSON.parse(fs.readFileSync(process.argv[3]));const depth=cfg.depth;
const circles=states.map(({n,state})=>({n,...jetsAt(dn.tail.cells[n-1],Float64Array.from(state))}));
const step=physical.cells[depth].profiles[0](0);
fs.writeFileSync(process.argv[4],JSON.stringify({circles,next_radius:step.r,flat_radius:physical.parameters.rCuff}));
''';driver=sc/'q151-actual-terminal.mjs';driver.write_text(pre+f+suf)
    req=out/'terminal-states.json';req.write_text(json.dumps([dict(n=n,state=Y[n].tolist()) for n in range(144,N+1,144)]));target=out/'circles.json';ref=ns/'repro/source-root';env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'),M3_FULL_GRAPH=str(work/'graph.json'),M3_FULL_GRAPH_SHA256=digest(work/'graph.json'),VISIBLE_FLEX_NATIVE_MANIFEST=str(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(ns/'native-manifest.json'),VISIBLE_FLEX_NATIVE_RUN_DIR=str(out/'unused-native'))
    for key_name in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key_name,None)
    subprocess.run(['node','--max-old-space-size=400',driver,work/'runtime.json',req,target],env=env,check=True)
    z=json.loads(target.read_text());h=bind['h'];term=z['circles'][-1];hi=term['radius']*h;lo=z['next_radius']*h;flat=z['flat_radius']*h;assert 0<flat<lo<hi
    delta=hi-lo;m=2*np.arange(M+1);height=h*np.r_[0.,term['height']];slope=np.r_[term['meanSlopeCorrection'],term['slope']];second=np.r_[term['meanSecondCorrection'],term['second']]/h
    # Bezier covariant C2 endpoint data are per Fourier coefficient of u. Its
    # additive mean constant fixes a vertical translation of the outside cap.
    coeff=np.array([np.zeros(M+1),np.zeros(M+1),np.zeros(M+1),height-2*delta*slope/5+delta**2*second/20,height-delta*slope/5,height]);d=5*np.diff(coeff,axis=0)/delta;dd=4*np.diff(d,axis=0)/delta
    amp=np.max(abs(coeff),axis=0);first=np.max(abs(d),axis=0);secondb=np.max(abs(dd),axis=0);grad=np.hypot(first.sum(),m@amp/lo);rtheta=m@first/lo+m@amp/(lo**2);thetatheta=first.sum()/lo+(m*m)@amp/lo**2;hess=secondb.sum()+2*rtheta+thetatheta
    # On the unchanged original template |w| <= 1.1*h*.13; w is a slope
    # under the uniform unit change, hence the first form bound is physical.
    wmax=.13*1.1*h;met=(2*wmax+grad)*grad
    report=dict(depth=N//144,physical_metric=bind['annulus_geometry'],source_state=digest(st),cuff=flat,terminal=hi,rotational_radius=lo,
     physical_nonaxis_height_l1=float(sum(abs(height[1:]))),physical_nonaxis_slope_l1=float(sum(abs(slope[1:]))),physical_nonaxis_second_l1=float(sum(abs(second[1:]))),
     physical_mean_slope=term['meanSlopeCorrection'],physical_mean_second=term['meanSecondCorrection']/h,
     gradient_correction_bound=float(grad),euclidean_polar_hessian_correction_bound=float(hess),relative_metric_correction_bound=float(met),
     scope='Explicit finite quintic C2 correction between the nonlinear terminal and the next raw radius, all angle and radius. Bernstein bounds use binary64 evaluations. Inside the latter radius use the exact unchanged rotational immersion, including the positive-radius flat disk. This local collar is evaluated in the canonical planar material parametrization.')
    (out/'patch.json').write_text(json.dumps(report,indent=2)+'\n');np.savez_compressed(out/'patch.npz',bernstein=coeff,physical_lo=lo,physical_hi=hi,metric=bind['annulus_geometry'])
    provenance=dict(source_state=digest(st),field=bind['annulus_sha256'],metric=bind['annulus_geometry'],depth=N//144,
                    binding=digest(work/'binding.json'),runtime=digest(work/'runtime.json'),graph=digest(work/'graph.json'),
                    terminal_states=digest(req),circles=digest(target),patch=digest(out/'patch.json'),driver=digest(driver))
    (out/'circle-source.json').write_text(json.dumps(provenance,indent=2)+'\n');print(report)
if __name__=='__main__':main()
