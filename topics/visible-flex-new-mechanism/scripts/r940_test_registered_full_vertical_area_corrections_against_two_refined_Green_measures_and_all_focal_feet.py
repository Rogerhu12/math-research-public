"""Use accurately resolved Green registrations to change true surface area and both density errors together."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from closed_rational_ritz import Grid,Q,CurvatureMetric,RadialPrimitive
from resolved_vertical_variation import SideSix,Slopes,PhysicalLevel,state,price
from signed_fitted_height import BLOCKS
from joined_material import member
from ray_graph_world import spectrum
from frozen_shape_step import save_report,chunked


def registered_levels(cfg,root,out):
    base=root/str(cfg['physical_archive'])
    refined=root/str(cfg['refined_fields_archive'])
    actual=SideSix(cfg,root);shell=[];material=[];levels=[]
    for j in range(2):
        orig=member(base,f'closed-sphere-two-measure-Green-fields-and-current-loads-{j}.npz')
        with np.load(orig) as z:
            lv={k:z[k] for k in ['X','D','area','A','angles',*BLOCKS[:8]]}
        with np.load(member(refined,f'true-missing-side-metric-{j}-split-8.npz')) as z:
            ids=set(z['original_cells']);edges=z['side']
            newA=z['new_density'];newarea=z['new_side_area']
        small=Grid(lv,2,3);ys=[];dys=[];sp=[];sm=[];offset=0;n0=0
        newbase={k:lv[k] for k in ['angles',*BLOCKS[:8]]}
        newbase.update(A=newA,area=newarea,side=edges)
        for b,ir,k,x,t,w,A,ar in small.quadrature():
            sl=slice(offset,offset+len(x));offset+=len(x)
            if b!=2 or ir not in ids:
                ys.append(lv['X'][sl,1]);dys.append(lv['D'][sl,:,1]);n0+=len(x);continue
            if k!=0:continue
            cuts=np.linspace(small.rad[b][ir],small.rad[b][ir+1],9)
            for lo,hi in zip(cuts,cuts[1:]):
                for node in Q:
                    tv=lo+(hi-lo)*node
                    y,dy,P,area,coef=actual.full_point(x,tv)
                    keep=slice(n0,n0+len(x));n0+=len(x)
                    err=max(np.max(abs(coef-newA[keep])/(1+abs(coef))),np.max(abs(area-newarea[keep])/(1+area)))
                    if err>3e-8:raise ArithmeticError(('new material jets disagree with previously solved metric',err))
                    ys.append(y);dys.append(dy);sp.append(P)
                    sm.append(np.column_stack((np.full(len(x),6+j),np.full(len(x),2),x,np.full(len(x),tv))))
        y=np.concatenate(ys);dy=np.concatenate(dys)
        if len(y)!=len(newarea):raise ArithmeticError('wrong complete registered hemisphere')
        levels.append(PhysicalLevel(newbase,y,dy));shell.append(np.concatenate(sp));material.append(np.concatenate(sm))
        np.savez_compressed(out/f'eightfold-integrated-material-vertical-and-new-world-feet-{j}.npz',
                            y=y,dy=dy,P=shell[-1],M=material[-1],side=edges,angles=lv['angles'])
    return levels,np.concatenate(shell),np.concatenate(material)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    parent=root/str(cfg['physical_archive']);refined=root/str(cfg['refined_fields_archive'])
    with np.load(member(parent,cfg['parent_member'])) as z:P,M,d=z['P'],z['M'],float(z['d'])
    g=CurvatureMetric()
    with np.load(member(parent,'one-positive-curvature-screened-material-weight-for-all-real-sphere-steps.npz')) as z:
        if not np.array_equal(z['knots'],g.knots):raise ArithmeticError('frozen radius or latitude knots changed')
        g.coeff[:]=z['coeff']
    g=RadialPrimitive(g);target_area=2*np.pi*g.hlim
    levels,newP,newM=registered_levels(cfg,root,out)
    newsl=spectrum(newP,d)
    print('EXTRA_TRUE_JETS_FOCAL_SUPPORT_AND_DIAMETER',len(newP),newsl.min(0).tolist(),
          newM[np.argmin(newsl,axis=0)].tolist(),flush=True)
    P=np.vstack((P,newP));M=np.vstack((M,newM));fun=Slopes();zero=np.zeros(fun.n)
    with np.load(member(refined,'fixed-ninth-world-radial-cubic-1-split-8.npz')) as z:old=z['green']
    base_sol=state(levels[1],zero,old,True);base=[price(base_sol,j,zero,g) for j in levels]
    saved=json.loads(member(refined,'same-world-local-side-refinement-and-independent-prices.json').read_text())
    for j in range(2):
        record=next(x for x in saved if x['source_level']==1 and x['split']==8 and x['verification_level']==j and x['verification_split']==8)
        if max(abs(base[j]['norms']-np.array([record['second'],record['sixth']])) )>2.e-8:raise ArithmeticError('recovered Green price')
    direction=np.cos(1+np.arange(fun.n));direction/=np.linalg.norm(direction);h=1e-6
    check=[]
    for sign in (1,-1):
        c=sign*h*direction;sol=state(levels[1],c);check.append([price(sol,j,c,g) for j in levels])
    dz=np.vstack([x['dlognorm'] for x in base])
    fd=((np.log(np.array([x['norms'] for x in check[0]]))-np.log(np.array([x['norms'] for x in check[1]])))/(2*h)).ravel()
    actual=dz@direction
    ferr=float(max(abs(actual-fd)/(1+abs(actual))))
    save_report(out,'recovered-prices-curved-physical-Green-derivatives-and-extra-focal-feet.json',
                dict(base=base,actual=actual.tolist(),fd=fd.tolist(),error=ferr,
                     new_minimum=newsl.min(0).tolist(),new_feet=newM[np.argmin(newsl,axis=0)].tolist()))
    print('FINE_EIGHTFOLD_PHYSICAL_GREEN_AND_BOTH_GEOMETRIC_AREA_DERIVATIVES',json.dumps(base),fd.tolist(),actual.tolist(),ferr,flush=True)
    if ferr>3e-4:raise ArithmeticError('shape sensitivity of full curved solution')
    gc=spectrum(P,d)
    active=set()
    for tag,chart in np.unique(M[:,:2],axis=0):
        ids=np.flatnonzero((M[:,0]==tag)&(M[:,1]==chart))
        for k in range(6):
            active.update((int(i),k) for i in ids[np.argsort(gc[ids,k])[:8]])
    previous=float(max(0.,-gc.min()));hist=[]
    darea=np.vstack([x['darea'] for x in base])
    current=np.array([x['physical_area'] for x in base])
    norms=np.array([x['norms'] for x in base]).ravel()
    obj=np.vstack((dz,-darea/(target_area-current)[:,None]))
    if previous>2e-6:
        repair=np.zeros(fun.n);repair_d=d;zbase=gc.copy()
        for stage in range(1,5):
            baseline=float(max(0.,-np.min(zbase)))
            if baseline<2e-6:break
            accepted=False
            for exchange in range(12):
                for k in range(6):active.update((int(i),k) for i in np.argsort(zbase[:,k])[:40])
                rows=np.array(sorted(active),int);ids=np.unique(rows[:,0]);i=np.searchsorted(ids,rows[:,0]);j=rows[:,1]
                ds=np.empty((len(rows),fun.n+1))
                for k,unit in enumerate(np.eye(fun.n)):
                    u=unit*1e-6
                    ds[:,k]=(spectrum(fun.packed(P[ids],repair+u),repair_d)[i,j]-spectrum(fun.packed(P[ids],repair-u),repair_d)[i,j])/2e-6
                p0=fun.packed(P[ids],repair)
                ds[:,-1]=(spectrum(p0,repair_d+h)[i,j]-spectrum(p0,repair_d-h)[i,j])/(2*h)
                g0=zbase[rows[:,0],j]
                res=linprog(np.r_[np.zeros(fun.n+1),1.],A_ub=np.c_[-ds,-np.ones(len(rows))],b_ub=g0-3e-6,
                            bounds=[(-.035,.035)]*fun.n+[(max(-.15,8.8-repair_d),min(.15,9.62-repair_d)),(0.,None)],method='highs')
                if not res.success or res.fun>=baseline*(1-1e-4):break
                cuts=set()
                for alpha in (1.,.5,.25,.125,.0625,.03125):
                    c=repair+alpha*res.x[:fun.n];diam=repair_d+alpha*res.x[-2]
                    if fun.global_speed_lower(c)<.1:continue
                    z=chunked(P,lambda a:spectrum(fun.packed(a,c),diam),12000)
                    violation=float(max(0.,-z.min()))
                    for k in range(6):cuts.update((int(i),k) for i in np.argsort(z[:,k])[:30] if z[i,k]<2e-6)
                    item=dict(phase='physical geometry recovery',stage=stage,alpha=alpha,violation=violation,
                              slacks=z.min(0).tolist(),feet=M[np.argmin(z,axis=0)].tolist(),d=diam)
                    hist.append(item)
                    if violation<baseline*.97:
                        repair,repair_d,zbase=c,diam,z;accepted=True
                        np.savez_compressed(out/'actual-height-only-geometry-recovery-of-newly-added-side-feet.npz',
                                              P=chunked(P,lambda a:fun.packed(a,c),12000),M=M,d=diam,c=c,
                                              edges=fun.edges,slacks=z.min(0),violation=violation)
                        print('NEW_CURVED_FEET_PHYSICAL_RECOVERY_CHECKPOINT',json.dumps(item),flush=True)
                        break
                active.update(cuts)
                if accepted or not cuts:break
            if not accepted:break
        final=state(levels[1],repair) if max(abs(repair)) else base_sol
        rec=[price(final,j,repair,g) for j in levels]
        save_report(out,'achieved-geometry-recovery-and-independent-Green-prices.json',
                    dict(original_violation=previous,last_slacks=zbase.min(0),d=repair_d,c=repair,prices=rec))
        save_report(out,'every-actual-physical-area-ray-and-Green-trial.json',hist)
        print('RECOVERY_IS_DISTINCT_FROM_A_GEOMETRICALLY_ADMISSIBLE_AREA_STEP',previous,zbase.min(0).tolist(),flush=True)
        return
    for bound in (.025,.008,.05,.002):
        for exchange in range(12):
            rows=np.array(sorted(active),int);ids=np.unique(rows[:,0]);i=np.searchsorted(ids,rows[:,0]);j=rows[:,1]
            ds=np.empty((len(rows),fun.n+1))
            for k,unit in enumerate(np.eye(fun.n)):
                u=1e-6*unit
                ds[:,k]=(spectrum(fun.packed(P[ids],u),d)[i,j]-spectrum(fun.packed(P[ids],-u),d)[i,j])/2e-6
            ds[:,-1]=(spectrum(P[ids],d+h)[i,j]-spectrum(P[ids],d-h)[i,j])/(2*h)
            z0=gc[rows[:,0],j];guard=np.minimum(np.maximum(z0,0.)/3,1e-5)
            A=np.vstack((np.c_[-ds,np.zeros(len(rows))],np.c_[obj,np.zeros(len(obj)),-np.ones(len(obj))]))
            b=np.r_[z0-guard,np.zeros(len(obj))]
            res=linprog(np.r_[np.zeros(fun.n+1),1.],A_ub=A,b_ub=b,
                        bounds=[(-bound,bound)]*fun.n+[(max(-.2,.1-d),min(.25,9.62-d)),(-1.,1.)],method='highs')
            if not res.success or res.x[-1]>=-2e-8:
                hist.append(dict(bound=bound,exchange=exchange,status=res.message,objective=res.fun))
                break
            u,dd=res.x[:fun.n],res.x[-2];add=set()
            for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                c=alpha*u;diam=d+alpha*dd
                if fun.global_speed_lower(c)<=.1:continue
                newz=chunked(P,lambda a:spectrum(fun.packed(a,c),diam),12000)
                minima=newz.min(0);feet=np.argmin(newz,axis=0)
                trial=dict(bound=bound,exchange=exchange,alpha=alpha,d=diam,minimum=minima.tolist(),feet=M[feet].tolist(),
                           speed_lower=float(fun.global_speed_lower(c)),iteration=len(hist))
                if min(minima)<2e-6:
                    for k in range(6):
                        add.update((int(i),k) for i in np.argsort(newz[:,k])[:26] if newz[i,k]<3e-6)
                    hist.append(trial)
                    if alpha>=.25 and len(add-active)>=3:break
                    continue
                sol=state(levels[1],c);rec=[price(sol,j,c,g) for j in levels]
                vals=np.array([x['norms'] for x in rec]).ravel()
                areas=np.array([x['physical_area'] for x in rec])
                mass=np.array([x['represented_target_area'] for x in rec])
                trial.update(norms=vals.tolist(),physical_areas=areas.tolist(),represented_areas=mass.tolist())
                hist.append(trial)
                if (np.all(vals<norms*(1-1e-7)) and np.all(abs(target_area-areas)<abs(target_area-current)*(1-1e-7))
                    and min(mass)>107.1788843 and max(mass)<107.2475005):
                    accepted=chunked(P,lambda b0:fun.packed(b0,c),12000)
                    np.savez_compressed(out/'complete-actual-area-and-Green-corrected-sphere-at-an-admissible-physical-height.npz',
                                        P=accepted,M=M,d=diam,c=c,edges=fun.edges,green=sol[1],norms=vals,area=areas,mass=mass)
                    save_report(out,'every-actual-physical-area-ray-and-Green-trial.json',hist)
                    print('ACCEPTED_COMPLETE_ACTUAL_HEIGHT_AREA_AND_BOTH_CURVED_GREEN_MEASURES',json.dumps(trial),c.tolist(),flush=True)
                    return
            save_report(out,'every-actual-physical-area-ray-and-Green-trial.json',hist)
            if not add-active:break
            active.update(add)
    save_report(out,'every-actual-physical-area-ray-and-Green-trial.json',hist)
    print('GLOBAL_HEIGHT_AND_AREA_TRIAL_FINISHED_WITHOUT_AN_ACCEPTANCE',previous,len(hist),json.dumps(hist[-2:]),flush=True)

if __name__=='__main__':main()
