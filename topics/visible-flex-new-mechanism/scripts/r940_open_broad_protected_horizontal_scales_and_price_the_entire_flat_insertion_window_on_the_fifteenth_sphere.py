"""Use broad protected transverse scale fields and eliminate one physical area debt on the complete frozen sphere."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from protected_transverse_scales import ProtectedRings
from composed_physical_descent import metrics,curvature_derivatives,two_stage
from mirrored_contact_homotheties import make_sites
from global_refined_green_loads import compute
from joined_material import member
from closed_rational_ritz import CurvatureMetric,RadialPrimitive
from ray_graph_world import spectrum,source_frame
from frozen_shape_step import chunked,save_report


def insertion_window(P,M,d,norms,areas,Astar,out):
    x,n,_,S=source_frame(P);k=(abs(S[:,0]+S[:,2])+np.hypot(S[:,0]-S[:,2],2*S[:,1]))/2.
    ik=int(np.argmax(k));dcap=10./k[ik]
    # Every actual point strictly above the splitting height follows the upper rigid translation.
    ids=np.flatnonzero(abs(x[:,1])>1.0800000001)
    hh=x[ids,0]**2+x[ids,2]**2;y=abs(x[ids,1])
    slack=np.sqrt(np.maximum(0.,(dcap/2)**2-hh))-y;lim=ids[np.argmin(slack)]
    per=2*np.pi*3.00501275241261852
    lengths=(Astar-areas)/per
    ddi=[2*np.sqrt(np.max(hh+(y+l)**2)) for l in lengths]
    data=dict(d=d,diameter_upper_from_one_curvature=dcap,worst_curvature=k[ik],curvature_tag=M[ik],
        candidate_length_cap=float(np.min(slack)),diameter_tag=M[lim],diameter_xyz=x[lim],
        actual_half_areas=areas,target_half_area=Astar,estimated_lengths=lengths,
        diameter_lower_for_estimated_lengths=ddi,assumption='translate the complete upper cap; point values are floating evaluations')
    save_report(out,'actual-flat-insertion-window-at-fifteen.json',data)
    print('FIFTEENTH_TRUE_POINT_AND_CURVATURE_WINDOW_FOR_RIGID_CAP_INSERTION',data,flush=True)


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
    g=CurvatureMetric()
    with np.load(member(src,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('fixed metric knots')
        g.coeff[:]=z['coeff']
        np.savez_compressed(out/'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz',**{k:z[k] for k in z.files})
    target=RadialPrimitive(g);actual_area=2*np.pi*target.hlim;motions=[]
    insertion_window(P,M,d,norms,areas,actual_area,out)
    for iteration in range(cfg['maximum_physical_steps']):
        u,rec,loads,adjerr=compute(levels,target,u,True)
        nv,ar,_=metrics(rec)
        if max(abs(nv-norms))>6e-8 or max(abs(ar-areas))>2e-6:
            raise ArithmeticError(('parent recovery',iteration,nv-norms,ar-areas))
        fun=ProtectedRings(make_sites(P,d));n=fun.n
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
            print('AUDIT_HORIZONTAL_WORLD_EXPONENTS',adjerr,float(err),flush=True)
        z0=spectrum(P,d);active=set()
        for level,kind in np.unique(M[:,:2],axis=0):
            ids=np.flatnonzero((M[:,0]==level)&(M[:,1]==kind))
            for k in range(6):active.update((int(i),k) for i in ids[np.argsort(z0[ids,k])[:12]])
        accepted=False
        for bound in (.035,.012,.004,.060):
            for exchange in range(12):
                rows=np.asarray(sorted(active),int);ds=curvature_derivatives(fun,P,d,rows)
                box=np.r_[np.full(fun.slopes.n,bound),np.tile([bound,.55*bound],len(fun.sites)),np.full(2*len(fun.profiles),bound*.70)]
                prop,card=area_descent(grad,ds,z0[rows[:,0],rows[:,1]],d,box)
                if prop is None:
                    hist.append(dict(physical_index=15+iteration,bound=bound,exchange=exchange,LP=card));break
                step,dd=prop;cuts=set()
                for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625):
                    c=alpha*step;diam=d+alpha*dd;marg=fun.minimum_invertibility(c)
                    entry=dict(physical_index=15+iteration,bound=bound,exchange=exchange,alpha=alpha,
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
                    np.savez_compressed(out/'full-current-transverse-scale-world-and-frozen-target-green.npz',
                                        P=P,M=M,d=d,green=u,norms=norms,areas=areas,mass=mass,limits=mins)
                    for j,lv in enumerate(levels):
                        np.savez_compressed(out/f'accepted-whole-refined-material-frame-bank-{j}.npz',**lv)
                    save_report(out,'accepted-global-c2-world-diffeomorphisms.json',motions)
                    print('GENUINE_WIDE_TRANSVERSE_AND_AREA_STEP',16+iteration,alpha,card,diam,mins.tolist(),nr.tolist(),aa.tolist(),mass.tolist(),flush=True)
                    break
                save_report(out,'entire-composed-finite-world-history.json',hist)
                if accepted or not cuts-active:break
                active.update(cuts)
            if accepted:break
        if not accepted:break
    print('FINAL_ACCEPTED_WIDE_TRANSVERSE_WORLDS',15+len(motions),len(hist),norms.tolist(),areas.tolist(),flush=True)
    save_report(out,'entire-composed-finite-world-history.json',hist)


if __name__=='__main__':
    main()
