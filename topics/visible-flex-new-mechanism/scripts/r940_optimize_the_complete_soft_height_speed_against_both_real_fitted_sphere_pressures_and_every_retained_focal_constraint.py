"""Continue only the true retained parent with a free soft-height speed and both global area/Green derivatives."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from curved_material_quadratic import make_rows,stiffness,solve,add_work
from curved_green_stress import cov,apply,dot,new_price,independent_adjoint
from whole_round_green import stable_sech
from joined_material import member
from full_height_law import height_columns,WIDTHS
from signed_fitted_height import BLOCKS
from global_height_inclusion import FreeHeight,Replay,vertical_work,Active,full_margins


def missing_fields(rows,n,waist,tail,old_v,old_p):
    K=stiffness(rows,n);r=np.zeros(n);r[tail]=2*np.pi
    v=old_v+solve(K,r-K@old_v,waist);rp=np.zeros(n)
    for ids,T,B,w,A,area in rows:
        g=cov(B,v,ids);sp=np.sqrt(dot(g,apply(A,g))/area)
        vec=np.stack((-g[:,:,1],g[:,:,0]),axis=2)
        add_work(rp,ids,B,w,(stable_sech(v[ids]@T.T)/sp)[:,:,None]*vec)
    psi=old_p+solve(K,rp-K@old_p,[tail])
    return v,psi


def prices(levels,model,c):
    out=[]
    for source,angles,radial in levels:
        _,p,_=model.values(source['y'],c)
        replay=Replay(source,p);rows,n,waist,tail,_=make_rows(replay,angles,radial,3)
        if replay.pos!=len(source['y']):raise ArithmeticError('incomplete changed full material')
        out.append(float(new_price(rows,n,waist,tail)))
    return np.array(out)


def all_height_diameter(model,data,c):
    value=0.
    for j in range(0,len(data),20000):
        P=data[j:j+20000];h=model.values(P[:,0],c)[0]
        value=max(value,float(np.max(2*np.sqrt(P[:,1]+h*h))))
    return value


def start_rows(coords,z):
    cuts=set()
    for grid in np.unique(coords[:,0]):
        for block in np.unique(coords[coords[:,0]==grid,1]):
            jj=np.flatnonzero((coords[:,0]==grid)&(coords[:,1]==block))
            for k in range(6):
                if z[jj,k].min()>.6:continue
                idx=jj[np.argsort(z[jj,k])[:3]]
                cuts.update((int(i),k) for i in idx)
    for k in range(6):
        cuts.add((int(np.argmin(z[:,k])),k))
    return cuts


def safe_splines(levels,model,grad,oldJ,data,coords,d0,out,verify):
    zero=np.zeros(model.count)
    z0=full_margins(model,data,zero,d0)
    old_diam=all_height_diameter(model,data,zero)
    uniform_speed_floor=1-(35/32)*np.sum(np.abs(model.base)/WIDTHS)
    if uniform_speed_floor<=0:raise ArithmeticError("unverified parent monotonicity")
    amplitude=min(.22,.78*uniform_speed_floor)
    cuts=start_rows(coords,z0)
    report=[]
    c=zero.copy();d=d0;seen=set()
    for stage,trust in enumerate((.004,.015,.045,.09)):
        z=np.r_[c,d,max(0.,-z0.min()),max(grad@c)]
        for exchange in range(12):
            arr=np.asarray(sorted(cuts),int);ii=arr[:,0];jj=arr[:,1]
            allidx=np.unique(ii);mapidx=np.searchsorted(allidx,ii)
            active=Active(model,data[allidx])
            def constraint(v,jac=False):
                w,der=active.evaluate(v[:model.count],v[-3],True)
                pick=w[mapidx,jj];work=der[mapidx,jj]
                if not jac:return np.r_[pick+v[-2]-1.e-7,v[-1]-grad@v[:model.count]]
                geom=np.column_stack((work,np.ones(len(ii)),np.zeros(len(ii))))
                mat=np.column_stack((-grad,np.zeros((len(grad),2)),np.ones(len(grad))))
                return np.concatenate((geom,mat))
            def f(v):return 450*v[-2]+v[-1]+.004*np.dot(v[:model.count],v[:model.count])
            def jac(v):return np.r_[.008*v[:model.count],0.,450.,1.]
            bounds=[(max(-amplitude,v-trust),min(amplitude,v+trust)) for v in c]+[(9.,9.55),(0,4),(-1,1)]
            sol=minimize(f,z,jac=jac,method='SLSQP',bounds=bounds,
                         constraints=[dict(type='ineq',fun=constraint,jac=lambda v:constraint(v,True))],
                         options=dict(maxiter=165,ftol=1.e-12))
            z=sol.x
            if not np.all(np.isfinite(z)):raise ArithmeticError('invalid finite control')
            test=full_margins(model,data,z[:model.count],z[-3])
            w=test.min(0);hot=np.argmin(test,axis=0)
            record=dict(stage=stage,exchange=exchange,e=float(z[-2]),d=float(z[-3]),ncut=len(cuts),
                        minimum=w.tolist(),physical_feet=coords[hot].tolist(),relative_model_slopes=(grad@z[:model.count]).tolist(),
                        c=z[:model.count].tolist(),optimizer=str(sol.message))
            report.append(record)
            (out/'full-function-candidates-and-focal-state-exchanges.json').write_text(json.dumps(report,indent=2))
            print('FREE_HEIGHT_COMPLETE_STATE_SCREEN',json.dumps(record),flush=True)
            if min(w)>=5.e-8 and max(grad@z[:model.count])<-1.e-8:
                for factor in (1.,.7,.4,.15):
                    xc=z[:model.count]*factor;xd=d0+(z[-3]-d0)*factor
                    key=tuple(np.round(xc,13))
                    if key in seen:continue
                    seen.add(key)
                    slack=full_margins(model,data,xc,xd).min(0)
                    if min(slack)<5.e-8:continue
                    J=prices(levels,model,xc)
                    diam=all_height_diameter(model,data,xc)
                    ratios=J/oldJ
                    normalized=ratios*(old_diam/diam)**2
                    rec=dict(J=J.tolist(),ratios=ratios.tolist(),diameter_normalized=normalized.tolist(),
                             d=float(xd),sample_diameter=diam,slack=slack.tolist(),factor=factor)
                    print('BOTH_ACTUAL_GREEN_PRICES_AND_TRUE_HEIGHT_DIAMETER_SCALE',json.dumps(rec),flush=True)
                    if max(ratios)<1-.00000001:
                        if not verify(xc,xd):continue
                        np.savez_compressed(out/'first-genuine-free-height-on-the-two-fixed-clipping-interfaces.npz',
                            c=xc,base=model.base,d=xd,knots=model.q.t,columns=model.q.c,hi=model.hi,lo=model.lo,
                            J=J,old_J=oldJ,sampled_diameter=diam,original_sampled_diameter=old_diam,slacks=slack)
                        return
            if min(w)>=1.e-7-z[-2]-1.e-8:c=z[:model.count].copy();d=float(z[-3]);break
            old=len(cuts)
            for k in range(6):
                bad=np.flatnonzero(test[:,k]<1.e-7-z[-2]-2.e-9)
                if len(bad):cuts.update((int(i),k) for i in bad[np.argsort(test[bad,k])[:25]])
            if old==len(cuts):break
    print('NO_FREE_HEIGHT_PROPOSAL_PASSED_THE_TWO_ACTUAL_PRICES_AND_ALL_REGISTERED_SPATIAL_TESTS',flush=True)


def check_registered_feet(cfg,root,model,data,coords,c,d):
    from fitted_both_edges import Fitted,build_model
    from polar_width_sweep import material_feet
    from curved_pressure_exchange import margins,sample_metrics
    import strong_polar_source as polar
    physical,_=build_model(cfg,root);polar.DEL=.00060
    atlas=Fitted(physical,cfg['speed_coefficients'])
    class Selected:
        def add(self,kind,x,t,W,orig=None):self.W=W
    atlas.window=Selected()
    sl=full_margins(model,data,c,d)
    ids=list(np.linspace(0,len(data)-1,31,dtype=int))
    for k in range(6):ids.extend(np.argsort(sl[:,k])[:6].tolist())
    ids=np.unique(ids)
    W=[]
    for i in ids:
        grid,kind,x,t=coords[i];kind=BLOCKS[int(kind)]
        if kind=='polar_extra':
            xz=material_feet(np.array([x]),np.array([t]))
            jet=physical.move(physical.base.polar_patch(xz[:,0],xz[:,1]))
        else:
            atlas.tensors(kind,np.array([x]),float(t))
            jet=atlas.window.W
        W.append(jet[0])
    W=np.asarray(W)
    h,p,a=model.values(W[:,0,1],c);z=W.copy();z[:,0,1]=h
    z[:,1:3,1]*=p[:,None]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        z[:,k,1]=p*W[:,k,1]+a*W[:,i,1]*W[:,j,1]
    actual=margins(sample_metrics(z),d).min(0)
    print('INDEPENDENT_TRUE_MATERIAL_FEET_AND_RAW_WORLD_TWO_JETS',len(ids),actual.tolist(),flush=True)
    return np.min(actual)>0


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    bank=root/str(cfg['geometry_archive']);fitted=root/str(cfg['fitted_archive'])
    with np.load(member(bank,'registered-full-fitted-height-geometry-invariants.npz')) as f:
        data=f['invariants'];coords=f['materials']
    parents=list(bank.rglob('accepted-whole-sphere-fitted-height-and-two-actual-new-prices.npz'))
    if parents:
        with np.load(parents[0]) as f:base=f['coefficients'];d0=float(f['d']);parentJ=f['J']
    else:
        base=np.zeros(7);d0=float(cfg['initial_d']);parentJ=None
    model=FreeHeight(base,min(float(np.max(np.abs(data[:,0]))-.06),4.18),cfg['speed_segments'])
    levels=[];gradient=[];oldJ=[]
    for j in range(2):
        with np.load(member(fitted,f'whole-height-exact-material-metric-and-pressure-{j}.npz')) as f:
            source={k:f[k] for k in ('J','relative_Myy','E','y','A','area')}
            angles=f['angles'];radial=[(k,f[k]) for k in BLOCKS[:8]]
        levels.append((source,angles,radial))
        _,speeds,_=model.base_values(source['y'])
        replay=Replay(source,speeds);rows,n,waist,tail,_=make_rows(replay,angles,radial,3)
        same=(not np.any(base))
        with np.load(member(fitted,f'global-fitted-curved-polar-primal-flux-and-closed-test-{j}.npz')) as f:
            v=f['green'];p=f['test']
        if not same:v,p=missing_fields(rows,n,waist,tail,v,p)
        if same and j==1:
            with np.load(member(fitted,'real-world-adjoint-on-one-seam-fitted-polar-material-sphere.npz')) as f:
                adj=f['adjoint'];J=float(f['J']);reference=f['M'][:,1,1]
        else:adj,J=independent_adjoint(rows,n,waist,v,p);reference=None
        work=vertical_work(rows,source,speeds,v,p,adj)
        if same:
            err=np.max(abs(work@height_columns(source['y'])[1]/J-source['relative_Myy']))
            if err>1.e-8:raise ArithmeticError(('seven retained shape pressures changed',err))
        if reference is not None and np.max(abs(work-reference))>1.e-9:raise ArithmeticError('full retained vertical stress')
        if parentJ is not None and abs(parentJ[j]-J)>2.e-8:raise ArithmeticError('not the saved feasible parent')
        B=model.matrices(source['y'])[1]
        gradient.append(work@B/J);oldJ.append(J)
        np.savez_compressed(out/f'continuous-soft-height-sensitivity-from-the-actual-two-dimensional-fields-{j}.npz',
                            original_y=source['y'],vertical_work=work,J=J,columns=gradient[-1],baseline=base)
    print('COMPLETE_FREE_SPEED_PRESSURES_ON_THE_REGISTERED_REAL_BASE',np.array(gradient).tolist(),oldJ,flush=True)
    safe_splines(levels,model,np.asarray(gradient),np.asarray(oldJ),data,coords,d0,out,
                 lambda c,d:check_registered_feet(cfg,root,model,data,coords,c,d))


if __name__=='__main__':main()
