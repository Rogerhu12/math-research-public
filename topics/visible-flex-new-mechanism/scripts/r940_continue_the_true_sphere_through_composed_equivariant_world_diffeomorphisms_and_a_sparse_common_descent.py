"""Continue the actual eleventh sphere using composed spatial orbits, sparse descent, and complete material prices."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from composed_orbit_flows import ComposedWorld
from mirrored_contact_homotheties import make_sites
from global_refined_green_loads import compute
from joined_material import member
from closed_rational_ritz import CurvatureMetric,RadialPrimitive
from ray_graph_world import spectrum,geodesic
from frozen_shape_step import chunked,save_report


def metrics(report):
    norms=np.asarray([q['norms'] for q in report]).ravel()
    areas=np.asarray([q['physical_area'] for q in report])
    mass=np.asarray([q['represented_target_area'] for q in report])
    return norms,areas,mass


def two_stage(direction,ds,z,d,box):
    n=len(box)
    reserve=np.minimum(z,np.maximum(2.05e-6,np.minimum(.00020,.25*z)))
    a=np.vstack((np.c_[-ds,np.zeros(len(ds))],np.c_[direction,np.zeros(6),-np.ones(6)]))
    b=np.r_[z-reserve,np.zeros(6)]
    bounds=[(-q,q) for q in box]+[(max(-.12,8.8-d),min(.12,9.58-d)),(-1.,1.)]
    first=linprog(np.r_[np.zeros(n+1),1.],A_ub=a,b_ub=b,bounds=bounds,method='highs')
    if not first.success or first.fun>=-4e-8:return None,dict(status=first.message,cost=first.fun)
    # Keep a specified common decrease. A secondary signed-L1 solve drops arbitrary
    # saturated columns of the nonunique first LP, including the diameter epigraph.
    k=n+1;weights=np.r_[box,.12]
    zero=np.zeros((len(a),k))
    eye=np.eye(k);ab=np.vstack((np.c_[a,zero],np.c_[eye,np.zeros(k),-np.diag(weights)],
                              np.c_[-eye,np.zeros(k),-np.diag(weights)]))
    second=linprog(np.r_[np.zeros(k+1),np.ones(k)],A_ub=ab,b_ub=np.r_[b,np.zeros(2*k)],
                   bounds=bounds[:-1]+[(-1.,.76*first.fun)]+[(0.,None)]*k,method='highs')
    if not second.success:return None,dict(first=first.fun,status=second.message)
    step=second.x[:n];dd=second.x[n]
    return (step,dd),dict(best=first.fun,retained=second.x[n+1],l1=second.fun,
                          active_columns=int(np.sum(abs(step)>1e-10)))


def curvature_derivatives(fun,P,d,rows):
    ids=np.unique(rows[:,0]);ii=np.searchsorted(ids,rows[:,0]);j=rows[:,1]
    ds=np.empty((len(rows),fun.n+1));eps=9.e-7
    for k,e in enumerate(np.eye(fun.n)):
        ds[:,k]=(spectrum(fun.packed(P[ids],eps*e),d)[ii,j]-
                 spectrum(fun.packed(P[ids],-eps*e),d)[ii,j])/(2*eps)
    ds[:,-1]=(spectrum(P[ids],d+eps)[ii,j]-spectrum(P[ids],d-eps)[ii,j])/(2*eps)
    return ds


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    src=root/str(cfg['parent_archive']);hist=[]
    last=json.loads(Path(member(src,'entire-contact-relief-world-history.json')).read_text())
    print('ACTUAL_ELEVENTH_ACCEPTANCE_AND_REJECTED_LINE_SEARCHES',
          [(q.get('alpha'),q.get('global_derivative_bound'),q.get('limits'),q.get('norms')) for q in last[-18:]],flush=True)
    with np.load(member(src,cfg['parent_member'])) as z:
        P,M,d,u=z['P'],z['M'],float(z['d']),z['green']
        norms,areas=z['norms'],z['areas']
    levels=[]
    for j in range(2):
        with np.load(member(src,f'accepted-whole-refined-material-frame-bank-{j}.npz')) as z:
            levels.append({k:z[k] for k in z.files})
    g=CurvatureMetric()
    with np.load(member(root/str(cfg['ninth_world_archive']),'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('fixed metric knots')
        g.coeff[:]=z['coeff']
        np.savez_compressed(out/'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz',**{k:z[k] for k in z.files})
    target=RadialPrimitive(g);actual_area=2*np.pi*target.hlim;motions=[]
    for iteration in range(cfg['maximum_physical_steps']):
        u,rec,loads,adjerr=compute(levels,target,u,True)
        nv,ar,_=metrics(rec)
        if max(abs(nv-norms))>6e-8 or max(abs(ar-areas))>2e-6:
            raise ArithmeticError(('parent recovery',iteration,nv-norms,ar-areas))
        fun=ComposedWorld(make_sites(P,d));n=fun.n
        grad=sum(fun.gradient(lv['X'],stress) for lv,stress in zip(levels,loads))
        del loads
        if iteration==0:
            e=np.sin(.83*np.arange(1,n+1));e/=np.linalg.norm(e);h=6e-7;val=[]
            for sign in (1.,-1.):
                _,r,_,_=compute([fun.level(lv,sign*h*e) for lv in levels],target)
                nr,aa,_=metrics(r);val.append(np.log(np.r_[nr,actual_area-aa]))
            num=(val[0]-val[1])/(2*h);ana=grad@e
            err=max(abs(num-ana)/(1+abs(ana)))
            if err>4e-4:raise ArithmeticError(('composed physical derivative',num,ana,err))
            print('AUDIT_NEW_COMPOSED_WORLDS',adjerr,float(err),flush=True)
        z0=spectrum(P,d);active=set()
        for level,kind in np.unique(M[:,:2],axis=0):
            ids=np.flatnonzero((M[:,0]==level)&(M[:,1]==kind))
            for k in range(6):active.update((int(i),k) for i in ids[np.argsort(z0[ids,k])[:12]])
        accepted=False
        for bound in (.035,.012,.004,.060):
            for exchange in range(12):
                rows=np.asarray(sorted(active),int);ds=curvature_derivatives(fun,P,d,rows)
                box=np.r_[np.full(fun.slopes.n,bound),np.tile([bound,.55*bound],len(fun.sites))]
                prop,card=two_stage(grad,ds,z0[rows[:,0],rows[:,1]],d,box)
                if prop is None:
                    hist.append(dict(physical_index=11+iteration,bound=bound,exchange=exchange,LP=card));break
                step,dd=prop;cuts=set()
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    c=alpha*step;diam=d+alpha*dd;marg=fun.minimum_invertibility(c)
                    entry=dict(physical_index=11+iteration,bound=bound,exchange=exchange,alpha=alpha,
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
                    entry.update(norms=nr,areas=aa,mass=mass);hist.append(entry)
                    if not(np.all(nr<norms*(1-1e-7)) and np.all(abs(actual_area-aa)<abs(actual_area-areas)*(1-1e-7))
                           and min(mass)>107.1788843 and max(mass)<107.2475005):continue
                    P=chunked(P,lambda x:fun.packed(x,c),12000)
                    motions.append(dict(sites=fun.sites,c=c,d=diam,certificate=marg))
                    levels,u,d,norms,areas=trial,v,diam,nr,aa;accepted=True
                    np.savez_compressed(out/'full-current-composed-world-and-frozen-target-green.npz',
                                        P=P,M=M,d=d,green=u,norms=norms,areas=areas,mass=mass,limits=mins)
                    for j,lv in enumerate(levels):
                        np.savez_compressed(out/f'accepted-whole-refined-material-frame-bank-{j}.npz',**lv)
                    save_report(out,'accepted-global-c2-world-diffeomorphisms.json',motions)
                    print('GENUINE_COMPOSED_PHYSICAL_STEP',12+iteration,alpha,card,diam,mins.tolist(),nr.tolist(),aa.tolist(),mass.tolist(),flush=True)
                    break
                save_report(out,'entire-composed-finite-world-history.json',hist)
                if accepted or not cuts-active:break
                active.update(cuts)
            if accepted:break
        if not accepted:break
    print('FINAL_ACCEPTED_COMPOSED_WORLDS',11+len(motions),len(hist),norms.tolist(),areas.tolist(),flush=True)
    save_report(out,'entire-composed-finite-world-history.json',hist)


if __name__=='__main__':
    main()
