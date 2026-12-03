"""Check the actual assembled frozen field against the reference and its trial before a nested solve."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from bbc97128_fixed_clock import FixedModel, Metric, frozen, metric_audit, same_endpoints
from bbc97128_weak_cylindrical import CurvedRaw, check, SLOTS
from bbc97128_sparse_free import optimize

def exact_start(model,raw):
    if model.j%raw.j or model.k<raw.k:raise ValueError('a nested radial/angular space is required')
    spl=raw.sp;ratio=model.j//raw.j
    for i in range(1,model.j):
        if i%ratio:spl=spl.insert_knot(i/model.j)
    x=np.zeros(model.next)
    for c,k,A,p,ids in model.rows:
        dest=spl.c[:,c,k] if k<=raw.k else np.zeros(len(p))
        x[ids]=np.linalg.lstsq(A,dest-p,rcond=1e-13)[0]
    return x[model.kept]

def inspect(model,z,raw,ref):
    x=model.xp+model.T@z;diffs=np.zeros(6);abc=np.zeros(3);cost=0.;peak=0.;training_diff=0.
    for t in model.grid:
        b,ids=model.ring(t,model.settings);y=x[ids];F,_=b.fields(y)
        direct=np.array([raw.at([t],model.u,a,d)[:,0]/raw.l**a for a,d in SLOTS])
        diffs=np.maximum(diffs,np.max(abs(F-direct),axis=(1,2)))
        target=b.target;core=frozen(F[1],F[2],F[4],target);abc=np.maximum(abc,abs(core).max(1))
        val=b.build(y).reshape(-1,model.nu)
        expected=core*np.sqrt(1+(core/b.frozen_peak)**2) if b.frozen_peak else core
        training_diff=max(training_diff,abs(val[:3]-expected).max())
        cost+=.5*np.sum((val[:,model.active]*model.w)**2)
        a,d,c=core;peak=max(peak,(abs((a+c)/2)+np.hypot((a-c)/2,d)).max())
    return dict(world_six_max_diff=diffs.tolist(),assembled_ABC=abc.tolist(),assembled_spectral=float(peak),
                training_cost=float(cost),implemented_row_diff=float(training_diff))

def waist_test(raw,ref,nu):
    u=np.arange(nu)*2*np.pi/nu
    def at(x,a,b):return x.at([0.],u,a,b)[:,0]
    dot=lambda a,b:np.einsum('ij,ij->j',a,b)
    V=at(ref,0,1);Vt=at(ref,1,1);Vtt=at(ref,2,1);S=at(ref,1,0);w=np.sqrt(dot(V,V));r=w.mean()
    # The reflected geodesic waist has r_t=F=0 and its arclength drift vanishes there.
    E0=(dot(S,S)*w).mean()/r
    rtt=np.mean((dot(Vt,Vt)+dot(V,Vtt))/w-dot(V,Vt)**2/w**3)
    K=-rtt/(r*E0)
    V=at(raw,0,1);VV=at(raw,0,2);cur=(V[1]*VV[2]-V[2]*VV[1])/dot(V,V)**1.5
    minabs=abs(cur).min();cross=bool(cur.min()<0<cur.max())
    required=None if cross or minabs<=1.e-14 else float(abs(K)/minabs)
    return dict(angles=nu,reference_Gauss_at_waist=float(K),signed_waist_curvature_range=[float(cur.min()),float(cur.max())],
                sign_crossing=cross,required_meridional_curvature_for_retained_waist=required)

def main():
    q=argparse.ArgumentParser(description=__doc__);q.add_argument('ref');q.add_argument('source');q.add_argument('out')
    q.add_argument('--k',type=int,default=24);q.add_argument('--j',type=int,default=30);q.add_argument('--steps',type=int,default=50)
    q.add_argument('--peak',type=float,default=.006);q.add_argument('--projected',action='store_true');q.add_argument('--baseline-only',action='store_true')
    d=q.parse_args();raw=CurvedRaw(d.source);ref=CurvedRaw(d.ref);same_endpoints(raw,ref)
    digest=hashlib.sha256(Path(d.ref).read_bytes()).hexdigest()
    if raw.d.get('fixed_metric_reference_sha256',digest)!=digest:raise ValueError('different target metric')
    opts=dict(peak=0.,frozen_peak=d.peak,collar_points=20,stream=True,gauge=0.,arc_fair=0.,cw=.65,kr=3.86,
              rw=1.,rb=1.29,ball_weight=8.,mirror_ball=.255,support=.254,support_weight=1.)
    model=FixedModel(d.k,d.j,raw.l,float(raw.tw),np.pi/2,.520,4*d.k,3,opts,raw.endcap,reference=Metric(ref,512))
    init=model.initial(raw) if d.projected else exact_start(model,raw)
    report=inspect(model,init,raw,ref);print(json.dumps(dict(reference_sha256=digest,initial=report,waist_compatibility=[waist_test(raw,ref,512),waist_test(raw,ref,1024)])),flush=True)
    if not d.projected and (max(report['world_six_max_diff'])>1.e-7 or report['implemented_row_diff']>1.e-10):
        raise ArithmeticError('nested starting map verification failed')
    if d.baseline_only:return
    target=Path(d.out);model.write(init,target)
    initial=metric_audit(CurvedRaw(target),ref,8,208);best=initial['fixed_spectral'];best_path=target.with_name(target.stem+'-best.json')
    best_path.write_bytes(target.read_bytes());write=model.write
    def checkpoint(z,file):
        nonlocal best
        write(z,file);rr=CurvedRaw(file);a=metric_audit(rr,ref,4,112)
        if a['fixed_spectral']<best:
            full=metric_audit(rr,ref,8,208)
            if full['fixed_spectral']<best:best=full['fixed_spectral'];best_path.write_bytes(Path(file).read_bytes())
    model.write=checkpoint;optimize(model,init,d.steps,str(target))
    for p in (target,best_path):
        data=json.loads(p.read_text());data['fixed_metric_reference_sha256']=digest;p.write_text(json.dumps(data,separators=(',',':'))+'\n')
        out=metric_audit(CurvedRaw(p),ref,8,208)
        print(json.dumps(dict(checkpoint=p.name,**out,geometry=check(p,8,208,False))),flush=True)
if __name__=='__main__':main()
