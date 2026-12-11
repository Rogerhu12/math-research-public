"""Price a true common physical offset on the full-tensor spherical movie at genuine spacetime contact candidates."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from scipy.spatial.transform import Rotation
from flint import arb,ctx
import r940_price_an_arbitrary_static_tensor_on_the_registered_direct_spherical_movie_with_exact_four_time_physical_jets as four
import r940_change_a_thick_spherical_movie_and_one_global_positive_tensor_built_from_its_actual_pullback_metrics as fit

prev=four.prev;core=four.core;free=four.free;joint=four.joint;movie=four.movie;initial=four.initial;dy=four.dy;bridge=four.bridge


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=176
    get=lambda f:np.load(next(root.rglob(f)))
    obj=get('global-spherical-tensor-and-real-joint-physical-movie.npz');raw=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz');marks=get('literal-physical-movie-and-its-registered-ends.npz')
    P=obj['physical'];axes=obj['axes'];field=obj['field'];en,mid=obj['material'];off=dy(float(bal['offset']));Pseed=obj['seed'];L=int(np.sqrt(field.shape[1]))-1;d0=raw['donor']
    m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    quad,w=joint.quad(112);tab=m.tab(quad);F=bridge.mass.build_samples(axes,np.stack([*P,raw['coeff'][0]]))
    M0=initial.price.true_moments(F[:,:,3])[0];a,mref=M0;E=mref*mref-4*arb.pi()*a
    def coefficient(t):return (1-t)*P[0]+t*P[1]+4*t*(1-t)*P[2]
    def section(c,h=0.):return free.prev.Section(m,c,float(off.mid())+h,tab,w,d0,[float(mref.mid()),float(E.mid())])
    def phy(t,h=0.):return section(coefficient(t),h)
    def angular(t,update=True):
        ang=(1-t)*field[0]+t*field[1]+t*(1-t)*np.einsum('i,ijk->jk',np.cos(np.arange(len(field)-2)*np.arccos(2*t-1)),field[2:])
        if update:ang[:len(en)]+=t*en+4*t*(1-t)*mid
        return ang
    def par(t):
        X=(1-t)*F[:,:,0]+t*F[:,:,1]+4*t*(1-t)*F[:,:,2]
        (ar,me),_,_=initial.price.true_moments(X);sc=(E/(me*me-4*arb.pi()*ar)).sqrt()
        return sc,off+(mref-sc*me)/(4*arb.pi())
    ss,dd=par(0.);D,H=initial.price.raw_diam(F[:,:,0],cfg['diameter_grid']);D0=ss*D+2*dd
    Dfloat=float(D0.upper());print('ORIGINAL SECOND-MOVIE PHYSICAL DIAMETER OFFSET ENVELOPE',str(D0),flush=True)
    z=np.cos((np.arange(38)+.5)*np.pi/38);secs=[phy((1+x)/2) for x in z]
    cs=np.polynomial.chebyshev.chebfit(z,[[q.s,q.d] for q in secs],37)
    def fast(t):return np.polynomial.chebyshev.chebval(2*t-1,cs)
    chk=max(np.max(abs(fast(t)-[q.s,q.d])) for t,q in [(t,phy(t)) for t in np.linspace(0,1,79)])
    def prices(B,t):
        u,g,h,a,b,c=B@coefficient(t);x=g/u;y=h/u;v=1+x*x+y*y
        tr=(a+c-(a*x*x+2*b*x*y+c*y*y)/v)/np.sqrt(v);gap=np.sqrt(np.maximum(0,tr*tr-4*(a*c-b*b)/v**2))
        kp=(tr+gap)/2;km=(gap-tr)/2;s,d=fast(t)
        return np.array([s/np.maximum(kp,1e-12)+d,s/np.maximum(km,1e-12)-d,s/(u*np.sqrt(v))+d]).T
    grids=[]
    for level,rot in [(5,[0,0,0]),(5,[.241,.174,-.125])]:
        nodes,faces=joint.sphere(level)[:2];nodes=nodes@Rotation.from_rotvec(rot).as_matrix();faces=np.asarray(faces)
        grids.append((nodes,free.first.last.RawGeometry(axes,nodes).B,faces.ravel(),faces[:,[1,2,0]].ravel()))
    candidates=[[],[],[]];times=np.linspace(0,1,49)
    for nodes,B,i,j in grids:
        for t in times:
            pp=prices(B,t);near=np.full_like(pp,np.inf);np.minimum.at(near,i,pp[j]);np.minimum.at(near,j,pp[i])
            for k in range(3):
                good=np.flatnonzero((pp[:,k]<=near[:,k])&(pp[:,k]<2.));good=good[np.argsort(pp[good,k])[:6]]
                for q in good:candidates[k].append((float(pp[q,k]),t,nodes[q]))
    found=[]
    for k,group in enumerate(candidates):
        seeds=[]
        for v,t,n in sorted(group,key=lambda o:o[0]):
            if all(abs(t-a)>.075 or n@b<.976 for a,b in seeds):seeds.append((t,n))
            if len(seeds)>=cfg['per_sign']:break
        solutions=[]
        for t,n in seeds:
            basis=core.frames(n[None])[0]
            def data(x):
                ray=n+basis@x[1:];ray/=np.linalg.norm(ray);return ray
            def fun(x):return prices(free.first.last.RawGeometry(axes,data(x)[None]).B,x[0])[0,k]
            res=minimize(fun,[t,0.,0.],method='L-BFGS-B',bounds=[(0,1),(-.11,.11),(-.11,.11)],options=dict(ftol=2e-15,gtol=3e-8,maxiter=60))
            solutions.append((float(res.fun),float(res.x[0]),data(res.x).tolist()))
        assert solutions;found.append(sorted(solutions,key=lambda o:o[0]))
    raw_min=np.array([q[0][0] for q in found]);n0=core.normalize(marks['directions']);nt=core.normalize(core.smooth.basis(n0,L)[0]@angular(1.));ws=marks['weights']
    def pair(sc,n):return core.physical(sc,n)[1]
    def signed(h,weights):
        X=pair(phy(0,h),n0);Y=pair(phy(1,h),nt)
        return np.array([core.smooth_motion(X,Y,q,k)[0] for q,k in zip(weights,(1,-1))])
    exact=[]
    for k,(price,t,n) in enumerate([a[0] for a in found]):
        sc,d=par(t);tt=dy(t);coef=[(1-tt)*dy(a)+tt*dy(b)+4*tt*(1-tt)*dy(c) for a,b,c in zip(*P)]
        q=bridge.bridge.section_values(n,coef,[[dy(z) for z in row] for row in axes],sc,d)
        if q is not None and q[k] is not None:exact.append(str(q[k]))
        else:exact.append(None)
    def metrics(h,weights):
        D=Dfloat+2*h;budget=raw_min+np.array([h,-h,h]);mg=signed(h,weights)
        return np.r_[budget-.1*D,mg-.3*D]
    x0=(raw_min[1]-min(raw_min[0],raw_min[2]))/2
    X=pair(phy(0,x0),n0);Y=pair(phy(1,x0),nt)
    new_weights=[free.weights(X,Y,k,1000) for k in (1,-1)]
    # Compare the stiffer of two witness distributions for each sign, then keep it fixed for directed follow-up.
    ww=np.array([b if a<=c else d for a,c,b,d in zip(signed(x0,ws),signed(x0,new_weights),new_weights,ws)])
    opt=minimize_scalar(lambda h:-min(metrics(h,ww)),bounds=(-.03,.03),method='bounded',options=dict(xatol=2e-12))
    hs=sorted(set([0.,float(np.clip(x0,-.03,.03)),float(opt.x)]));table=[]
    for h in hs:table.append([h,*metrics(h,ww),*signed(h,ww),Dfloat+2*h])
    best=hs[np.argmax([min(row[1:6]) for row in table])]
    coeff=angular(1.)
    print('TRUE CONTINUOUS SECOND-MOVIE CONTACTS',raw_min.tolist(),[(r[0][1],r[0][2]) for r in found],exact,'scale fit error',chk,flush=True)
    print('SAME TWO-INTEGRAL SPHERICAL FAMILY COMMON OFFSET TRIALS',table,'chosen',best,flush=True)
    np.savez_compressed(out/'continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz',physical=P,offset=best,angular=coeff,
                         field=field,extra=obj['material'],axes=axes,marked=n0,weights=ww,history=table,contacts=np.array([[k,t,*n,v] for k,grp in enumerate(found) for v,t,n in grp]))
    (out/'true-continuous-contacts-and-the-physical-common-offset-window.json').write_text(json.dumps(dict(diameter=str(D0),price=exact,contacts=found,results=table,best=best),default=float))
    ref_t=obj['tensor_times'];base_shapes=[section((1-t)*Pseed[0]+t*Pseed[1]+4*t*(1-t)*Pseed[2]) for t in ref_t]
    nodes=joint.sphere(4)[0]@Rotation.from_rotvec([-.051,.093,.017]).as_matrix();g=fit.TargetGrid(nodes,section(Pseed[0]),L)
    g.prepare([angular(t,False) for t in ref_t],base_shapes,int(np.sqrt(obj['target'].shape[1]))-1);g.set_metric(obj['target'])
    spectra=[]
    for t in np.linspace(0,1,49):spectra.append(float(np.max(abs(g.evaluate(angular(t),phy(t,best))[0]))))
    print('ACTUAL OFFSET WORLD AND THE SAME FROZEN MATERIAL TENSOR',max(spectra),flush=True)
    np.savez_compressed(out/'actual-common-tensor-on-the-forty-nine-offset-sections.npz',clock=np.linspace(0,1,49),full_log=spectra)
if __name__=='__main__':main()
