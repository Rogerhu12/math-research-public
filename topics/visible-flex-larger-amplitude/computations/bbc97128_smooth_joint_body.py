"""Compare and fit a fixed-arclength radius on a true crossed sphere with a freely varying exact waist."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from bbc97128_crossed_cap_body import current,cross_geometry,CurvedRaw,SLOTS,six,sha,REF
from bbc97128_regular_matched_body import metric
from bbc97128_regular_material_seed import ck_belt
from bbc97128_joint_turning_waist import Joint
from bbc97128_smooth_waist_metric import Smooth
from bbc97128_sparse_free import optimize

def inspect(path,ref,per,nu,full=False):
    r=current(path,ref);d=cross_geometry(r,ref,per,nu,full);old=d['cubic_fixed_spectral']
    d.update(metric(r,ref,per,nu,Smooth));d['previous_fixed_spectral']=old
    d['smooth_fixed_spectral']=d.pop('cubic_fixed_spectral');d['smooth_fixed_ABC']=d.pop('cubic_fixed_ABC')
    return d
def compact(a):
    g=a['world_geometry'];return dict(spectrum=a['smooth_fixed_spectral'],ABC=a['smooth_fixed_ABC'],kappaD=g['kappa_times_sample_D'],
        material_ratio=g['waist_ratio_sample'],min_area=a['minimum_area_over_target'],peak=a['peak'])
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['solve','audit']);p.add_argument('ref');p.add_argument('source')
    p.add_argument('out',nargs='?');p.add_argument('--steps',type=int,default=60);p.add_argument('--per',type=int,default=8)
    p.add_argument('--nu',type=int,default=224);d=p.parse_args()
    if sha(d.ref)!=REF:raise ValueError('wrong reference')
    ref=CurvedRaw(d.ref)
    if d.mode=='audit':print(json.dumps(inspect(d.source,ref,d.per,d.nu,True)),flush=True);return
    if d.out is None:raise ValueError('missing whole checkpoint')
    raw=current(d.source,ref);m=Joint(ref,raw.recipe,raw.k,raw.j);z=m.start(raw.raw);m.release();z=np.r_[z,np.zeros(m.nd)]
    out=Path(d.out);stem=out.with_suffix('')
    path=lambda name:stem.with_name(stem.name+'-'+name+'.json')
    m.write(z,path('initial'));check=six(current(path('initial'),ref),raw)
    if max(check['whole'])>1e-7:raise ArithmeticError('initial complete surface changed')
    v=z.copy();v[-m.nd:]=.0004*np.sin(np.arange(m.nd)+.5);m.write(v,path('nonzero-test'));w=current(path('nonzero-test'),ref)
    x=m.xp+m.T@v;errs=np.zeros(6)
    for t in [0.,.017,.135,.326,.481]:
        b,ids=m.ring(t,m.settings);A,_=b.fields(x[ids])
        for i,(a,j) in enumerate(SLOTS):errs[i]=max(errs[i],np.max(abs(A[i]-w.at([t],m.u,a,j)[:,0]/w.l**a)))
    path('nonzero-test').unlink()
    if max(errs)>1e-7:raise ArithmeticError('moving waist disagrees with saved map')
    _,_,ck=ck_belt(m.waist,m.reference)
    print(json.dumps(dict(restart_six=check['whole'],nonzero_waist_six=errs.tolist(),metric=m.reference.intrinsic_report(),belt=ck,
                          waist_variables=m.nd,parameters=len(z))),flush=True)
    H,g=m.normal(z);D=np.maximum(H.diagonal(),1e-6);n=len(z);res=m.residual(z);base_cost=float(np.dot(res,res)/2)
    def score(a):return a['spectrum']+.012*max(0.,a['kappaD']-10)
    ans=compact(inspect(path('initial'),ref,6,192));best=z.copy();bs=score(ans)
    print(json.dumps(dict(initial=ans,training_cost=base_cost)),flush=True)
    for name,num in [('locked',n-m.nd),('released',n)]:
        dx=np.zeros(n);dx[:num]=spsolve(H[:num,:num]+sparse.diags(.005*D[:num],format='csc'),-g[:num]);v=z.copy();cost=base_cost
        for frac in [1.,.5,.25,.125,.0625,.03125]:
            tmp=z+frac*dx;rr=m.residual(tmp);q=float(np.dot(rr,rr)/2)
            if q<cost:v=tmp;cost=q;break
        m.write(v,path(name));a=compact(inspect(path(name),ref,6,192))
        print(json.dumps(dict(probe=name,training_cost=cost,world=a,waist_change=float(max(abs(v[-m.nd:]))))),flush=True)
        if score(a)<bs:bs=score(a);best=v.copy()
    del H,g
    write=m.write
    def save(x,path0):
        write(x,path0);a=compact(inspect(path0,ref,6,192))
        nonlocal bs
        if score(a)<bs or not path('best').exists():bs=min(bs,score(a));path('best').write_bytes(Path(path0).read_bytes())
        print(json.dumps(dict(checkpoint=a,max_waist_change=float(max(abs(x[-m.nd:]))))),flush=True)
    write(best,out);path('best').write_bytes(out.read_bytes());m.write=save
    optimize(m,best,d.steps,str(out))
    print(json.dumps(dict(final=compact(inspect(out,ref,d.per,d.nu)),best=compact(inspect(path('best'),ref,d.per,d.nu)))),flush=True)
if __name__=='__main__':main()
