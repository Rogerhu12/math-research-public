"""Use broad protected transverse scale fields and eliminate one physical area debt on the complete frozen sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from spherical_latitude_changes import LatitudeChanges
from composed_physical_descent import metrics,curvature_derivatives,two_stage
from mirrored_contact_homotheties import make_sites
from global_refined_green_loads import compute
from joined_material import member
from physical_saddle_shoulder import TrueShoulderMetric,ShoulderPrimitive
from ray_graph_world import spectrum,source_frame
from frozen_shape_step import chunked,save_report


def area_descent(grad,ds,z,d,box):
    # First get the actual best common relative slope under the curvature/diameter constraints.
    _,card=two_stage(grad,ds,z,d,box)
    if 'best' not in card:return None,card
    cost=card['best'];n=len(box);k=n+1
    reserve=np.minimum(z,np.maximum(2.05e-6,np.minimum(.00020,.25*z)))
    a=np.vstack((np.c_[-ds,np.zeros(len(ds))],np.c_[grad[:4],np.zeros((4,2))],
                 np.c_[grad[4:],np.zeros(2),-np.ones(2)]))
    b=np.r_[z-reserve,np.full(4,.55*cost),np.zeros(2)]
    bounds=[(-q,q) for q in box]+[(max(-.12,8.8-d),min(.12,9.58-d)),(-2.,1.)]
    area=linprog(np.r_[np.zeros(k),1.],A_ub=a,b_ub=b,bounds=bounds,method='highs')
    if not area.success:return None,dict(status=area.message,best=cost)
    w=np.r_[box,.12];eye=np.eye(k)
    ap=np.vstack((np.c_[a,np.zeros((len(a),k))],np.c_[eye,np.zeros(k),-np.diag(w)],np.c_[-eye,np.zeros(k),-np.diag(w)]))
    opt=linprog(np.r_[np.zeros(k+1),np.ones(k)],A_ub=ap,b_ub=np.r_[b,np.zeros(2*k)],
                bounds=bounds[:-1]+[(-2.,.78*area.fun)]+[(0.,None)]*k,method='highs')
    if not opt.success:return None,dict(status=opt.message,best=cost,area=area.fun)
    return (opt.x[:n],opt.x[n]),dict(best=cost,best_area=area.fun,retained_area=opt.x[k],
        area_price=grad[4:]@opt.x[:n],green_price=grad[:4]@opt.x[:n],l1=opt.fun,
        active_columns=int(np.sum(abs(opt.x[:n])>1e-10)))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    src=root/str(cfg['parent_archive']);hist=[]
    with np.load(member(src,cfg['parent_member'])) as z:
        P,M,d,u=z['P'],z['M'],float(z['d']),z['green']
        norms,areas=z['norms'],z['areas']
    levels=[]
    for j in range(2):
        with np.load(member(src,f'accepted-whole-refined-material-frame-bank-{j}.npz')) as z:
            levels.append({k:z[k] for k in z.files})
    g=TrueShoulderMetric()
    with np.load(member(root/str(cfg['metric_archive']),'one-physical-saddle-shoulder-and-regular-cap-metric.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('fixed metric knots')
        g.coeff[:]=z['coeff']
        np.savez_compressed(out/'one-physical-saddle-shoulder-and-regular-cap-metric.npz',**{k:z[k] for k in z.files})
    target=ShoulderPrimitive(g);actual_area=2*np.pi*target.hlim;motions=[]
    _,record,_,_=compute(levels,target,u,False)
    norms,areas,mass=metrics(record)
    print('INITIAL_TWENTY_SEVENTH_WORLD_NEW_FROZEN_SHOULDER_METRIC',d,norms.tolist(),areas.tolist(),mass.tolist(),actual_area,flush=True)
    if max(abs(norms-np.array([.11085324,.27839781,.10552694,.22447966])))>3.e-7:
        raise ArithmeticError('different starting state')
    baseline_mass=mass.copy()
    test=LatitudeChanges(make_sites(P,d))
    tt=np.arange(1,65.);x=np.column_stack((1.48+.54*np.cos(tt),2.35+.71*np.sin(1.31*tt),1.15+.69*np.cos(.41*tt)))
    dxyz=np.stack((np.sin(x+tt[:,None]),np.cos(2*x-.17*tt[:,None])),axis=1)
    sxyz=np.zeros((len(x),3,3));test_c=np.zeros(test.n)
    test_c[test.base.n:]=.026*np.cos(np.arange(test.n-test.base.n))
    xx,ee,ss=test.field(x,dxyz,test_c,sxyz)
    if max(abs(np.sum(xx**2-x**2,axis=1)))>1.e-13:raise ArithmeticError('angular radius identity')
    h=2.e-5
    for i,j,k in ((0,0,0),(0,1,1),(1,1,2)):
        xp=test.field(x+h*dxyz[:,i],dxyz,test_c)[1][:,j]
        xm=test.field(x-h*dxyz[:,i],dxyz,test_c)[1][:,j]
        err=np.max(abs((xp-xm)/(2*h)-ss[:,k]))
        if err>2.e-7:raise ArithmeticError(('section angle covariant second derivative',i,j,err))
        print('NEW_SECTION_ANGLE_MIXED_JET_TEST',i,j,err,flush=True)
    for iteration in range(cfg['maximum_physical_steps']):
        u,rec,loads,adjerr=compute(levels,target,u,True)
        nv,ar,_=metrics(rec)
        if max(abs(nv-norms))>6e-8 or max(abs(ar-areas))>2e-6:
            raise ArithmeticError(('parent recovery',iteration,nv-norms,ar-areas))
        fun=LatitudeChanges(make_sites(P,d));n=fun.n
        grad=sum(fun.gradient(lv['X'],stress) for lv,stress in zip(levels,loads))
        del loads
        if iteration==0:
            e=np.sin(.83*np.arange(1,n+1));e/=np.linalg.norm(e);h=6e-7;val=[]
            for sign in (1.,-1.):
                _,r,_,_=compute([fun.level(lv,sign*h*e) for lv in levels],target)
                nr,aa,_=metrics(r);val.append(np.log(np.r_[nr,abs(actual_area-aa)]))
            num=(val[0]-val[1])/(2*h);ana=grad@e
            err=max(abs(num-ana)/(1+abs(ana)))
            if err>4e-4:raise ArithmeticError(('composed physical derivative',num,ana,err))
            print('AUDIT_ACTUAL_HORIZONTAL_SECTION_ANGLES_AND_AREA',adjerr,float(err),flush=True)
        z0=spectrum(P,d);active=set()
        for level,kind in np.unique(M[:,:2],axis=0):
            ids=np.flatnonzero((M[:,0]==level)&(M[:,1]==kind))
            for k in range(6):active.update((int(i),k) for i in ids[np.argsort(z0[ids,k])[:12]])
        accepted=False
        for bound in (.035,.012,.004,.060):
            for exchange in range(12):
                rows=np.asarray(sorted(active),int);ds=curvature_derivatives(fun,P,d,rows)
                box=np.r_[np.full(fun.slopes.n,bound),np.tile([bound,.55*bound],len(fun.sites)),np.full(2*len(fun.rings.profiles),bound*.70),np.tile(bound/np.asarray(fun.base.orders),len(fun.base.windows)),np.full(len(fun.rings.profiles),bound*.28)]
                prop,card=area_descent(grad,ds,z0[rows[:,0],rows[:,1]],d,box)
                if prop is None:
                    hist.append(dict(physical_index=27+iteration,bound=bound,exchange=exchange,LP=card));break
                step,dd=prop;cuts=set()
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    c=alpha*step;diam=d+alpha*dd;marg=fun.minimum_invertibility(c)
                    entry=dict(physical_index=27+iteration,bound=bound,exchange=exchange,alpha=alpha,
                               invertible_lower=min(marg),LP=card,d=diam)
                    if min(marg)<=.06:
                        hist.append(entry);continue
                    guard=chunked(P,lambda x:spectrum(fun.packed(x,c),diam),12000)
                    mins=guard.min(0);feet=np.argmin(guard,axis=0)
                    entry.update(limits=mins,feet=M[feet])
                    if min(mins)<2e-6:
                        for k in range(6):cuts.update((int(i),k) for i in np.argsort(guard[:,k])[:35] if guard[i,k]<3e-6)
                        hist.append(entry)
                        if alpha>=.25 and len(cuts-active)>4:break
                        continue
                    trial=[fun.level(lv,c) for lv in levels];v,rr,_,_=compute(trial,target);nr,aa,mass=metrics(rr)
                    entry.update(norms=nr,areas=aa,mass=mass,angle_amplitude=float(np.max(abs(c[fun.base.n:]))));hist.append(entry)
                    if not(np.all(nr<norms*(1-1e-7)) and np.all(abs(actual_area-aa)<abs(actual_area-areas)*(1-1e-7))
                           and max(abs(mass-baseline_mass))<.026):continue
                    P=chunked(P,lambda x:fun.packed(x,c),12000)
                    motions.append(dict(sites=fun.sites,c=c,d=diam,certificate=marg,section_angles=c[fun.rings.n:fun.base.n].tolist(),latitude_changes=c[fun.base.n:].tolist()))
                    levels,u,d,norms,areas=trial,v,diam,nr,aa;accepted=True
                    np.savez_compressed(out/'full-current-transverse-scale-world-and-frozen-target-green.npz',
                                        P=P,M=M,d=d,green=u,norms=norms,areas=areas,mass=mass,limits=mins)
                    for j,lv in enumerate(levels):
                        np.savez_compressed(out/f'accepted-whole-refined-material-frame-bank-{j}.npz',**lv)
                    save_report(out,'accepted-global-c2-world-diffeomorphisms.json',motions)
                    print('ACTUAL_GENUINE_SHOULDER_TARGET_GLOBAL_PHYSICAL_STEP',28+iteration,alpha,card,diam,mins.tolist(),nr.tolist(),aa.tolist(),mass.tolist(),flush=True)
                    break
                save_report(out,'entire-composed-finite-world-history.json',hist)
                if accepted or not cuts-active:break
                active.update(cuts)
            if accepted:break
        if not accepted:break
    print('FINAL_WORLD_NUMBER_ON_ONE_TRUE_NEGATIVE_SHOULDER_METRIC',27+len(motions),len(hist),norms.tolist(),areas.tolist(),flush=True)
    save_report(out,'entire-composed-finite-world-history.json',hist)


if __name__=='__main__':
    main()
