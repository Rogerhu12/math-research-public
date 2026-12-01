"""Choose a guarded finite descent in all physical rim heights on one frozen metric."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/'geometry'),str(HERE.parent/'tail')]
from q151_annulus import Annulus,Q,R,W,fl,SOURCES,digest
from affine_macro_model import metric_key,specification,install_background
from annulus_node_nullspace import correction
from annulus_lobatto import assemble
from q151_macro_remote import guard_observer,WINDOWS
from shoulder_dirichlet import read_tail


def read(p):return json.loads(p.read_text())
def write(p,val):p.write_text(json.dumps(val,indent=2,allow_nan=False)+'\n')
def bits(a):return np.asarray(a,dtype='<f8').tobytes()


def nonsmooth_bounds(model,t,y,v,dirs,samples,which):
    """Weyl bound for a directional change of the physical symmetric curvature matrix."""
    m=model.M;k=2*m+1;dtheta=model.dt;ddtheta=model.dtt;co=model.co
    radial,w,A=model.background(t);results=np.empty((len(which),m))
    for node in np.unique(samples[which,0]).astype(int):
        out=np.flatnonzero(samples[which,0]==node)
        ii=samples[which[out],1].astype(int)
        T=co[:,ii].T;T1=dtheta[:,ii].T;T2=ddtheta[:,ii].T
        dy,dv=np.split(dirs[node],2,axis=0)
        u=T1[:,1:]@y[node,:m];utt=T2[:,1:]@y[node,:m];p=T@y[node,m:]
        b=T1@y[node,m:]-u;vp=T@v[node,m:];E=1+w[node]**2;a=w[node]/radial[node];aa=A[node]
        D=1-w[node]**2*((1+p)**2/E+u*u);assert np.min(D)>0
        X=a/E*(vp+aa*(1+p)/E)/np.sqrt(D);Y=a*b/np.sqrt(E*D);Z=a*((1+p)/E+utt)/np.sqrt(D)
        du=T1[:,1:]@dy[:m];dutt=T2[:,1:]@dy[:m];dp=T@dy[m:];db=T1@dy[m:]-du;dvp=T@dv[m:]
        dD=-2*w[node]**2*((1+p)[:,None]*dp/E+u[:,None]*du)
        dX=a/E*(dvp+aa*dp/E)/np.sqrt(D)[:,None]-X[:,None]*dD/(2*D[:,None])
        dY=a*db/np.sqrt(E*D)[:,None]-Y[:,None]*dD/(2*D[:,None])
        dZ=a*(dp/E+dutt)/np.sqrt(D)[:,None]-Z[:,None]*dD/(2*D[:,None])
        results[out]=(abs(dX+dZ)+np.hypot(dX-dZ,2*dY))/2
    assert np.isfinite(results).all();return results


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ('field','geometry','history','outer','boundary','shoulder','one-sided','out'):
        p.add_argument('--'+arg,type=Path,required=True)
    p.add_argument('--batch',type=int,default=8);p.add_argument('--trust',type=float,default=.25)
    p.add_argument('--retain-S',type=float,default=.85);p.add_argument('--K-limit',type=float,default=3.35)
    p.add_argument('--goal-ratio',type=float,default=.90)
    a=p.parse_args();a.out.mkdir(exist_ok=True,parents=True)
    assert a.batch>=1 and 0<a.trust<=1 and 0<a.retain_S<=1 and 0<a.goal_ratio<1 and a.K_limit>0
    sh=read(a.shoulder/'summary.json');sj=read(a.one_sided.with_suffix('.json'));actual=read_tail(a.outer)
    bo=read(a.outer.with_suffix('.json'));deep=read(a.boundary.with_name('return.json'))
    assert actual['verified_deep'] and deep['verified'] and (deep.get('verified_nonlinear_deep') or 'audit' in deep)
    assert max(deep['root_blocks'].values())<1e-9 and deep['boundary_sha256']==digest(a.boundary)==bo['endpoint_source']
    field=digest(a.field);g=read(a.geometry);row=next(r for r in read(a.history) if r['field_sha256']==field and r['accepted'])
    assert field==bo['source_field']==deep['field'] and g.get('macro_affine') and row['geometry_file_sha256']==digest(a.geometry)
    with np.load(a.field) as z,np.load(a.boundary) as cut,np.load(a.one_sided) as src:
        H=z['Hphysical'];m=len(H);k=2*m+1;coords=z['x'];y=z['y'].T;v=z['dy'].T
        assert m in (32,40,42,44,48) and z['geometry'].item()==metric_key(g)==deep['metric']==row['metric']==row['fixed_full_geometry']
        assert g==specification(g['log_bernstein'],z['coefficients']) and list(SOURCES)==row['source_sha256']
        assert deep['J_shape']==bo['J_shape']==[3*m+2,m] and bits(H)==bits(actual['physical_H'])==bits(src['H'])==bits(sh['imposed_height'])
        assert bits(cut['U'])==bits(y[0,:m]) and cut['source_field'].item()==field and cut['geometry'].item()==row['metric']
        assert sh['fixed'] and sh['solver_success'] and sh['terminal_kind']=='prescribed-physical-Dirichlet-height'
        assert src['annular_metric'].item()==sh['annular_metric']==row['metric'] and sj['packet']==digest(a.one_sided)
        assert src['shoulder'].item()==sh['raw_sha256']==digest(a.shoulder/'state.npz')==sj['state']
        assert src['physical'].item()==sh['quintic_sha256']==digest(a.shoulder/'physical.npz')==sj['physical']
        assert sj['tangent_backward']<2e-12 and src['J'].shape==actual['J'].shape==(3*m+2,m)
        js=src['J'].copy();dG=src['support_gap_height_jacobian'].copy();sv=src['value'].copy()
        fl.RO=Q('.00001');grid=fl.numerical([(Q(l),Q(r),list(map(Q,c))) for l,r,c in g['log_bernstein']])
        md=Annulus(grid,H.copy(),np.zeros(m),row['angles']);install_background(md,z['coefficients'])
        md.U0,md.P0,md.J0=cut['U'],cut['P'],cut['J']
    st=np.c_[y,v];F,dom=assemble(md,coords,st,1.)
    assert dom>0 and float(np.max(abs(F)))<3e-9 and m==row['modes']
    tang=np.empty((len(coords),2*k,m));report=[]
    for j in range(0,m,a.batch):
        sl=slice(j,min(m,j+a.batch));audit={}
        answer=correction(md,coords,st,1.,diagnostics=audit,outer_directions=np.eye(m)[:,sl])
        assert max(audit['original_blockwise_backward'].values())<1e-11
        tang[:,:,sl]=answer[:,:,1:];report.append(audit)
    A0=md.background(coords[-1:])[2][0]
    dp=W*tang[-1,m:k];dpp=(W/R)*(tang[-1,k+m:]+A0*tang[-1,m:k])
    check=np.r_[dp[1:],dpp[1:],dp[:1],dpp[:1],np.eye(m)]
    mismatch=float(np.max(abs(check-actual['J'])))
    assert mismatch<2e-8*max(1.,float(np.max(abs(actual['J']))))
    observer,complete=guard_observer(md,coords,y,v);nw=len(WINDOWS);zero=np.zeros((k,nw))
    for i in range(len(coords)):
        observer(i,np.c_[zero,tang[i,:k]],np.c_[zero,tang[i,k:]])
    guards,minS,maxK=complete();assert guards and minS>0
    samples=guards['guard_samples'];dS=guards['guard_dS'][:,nw:];dK=guards['guard_dK'][:,nw:]
    ties=np.flatnonzero(~np.all(np.isfinite(dK),axis=1));weyl=nonsmooth_bounds(md,coords,y,v,tang,samples,ties)
    basis=a.out/'guards.npz'
    np.savez_compressed(basis,samples=samples,dS=dS,dK=dK,nonsmooth_indices=ties,nonsmooth_Weyl=weyl,
                        field=field,cut=digest(a.boundary),actual_outer=digest(a.outer),full_response_max_difference=mismatch)
    jac=js-actual['J'];gap=sv-actual['value'];newton=np.linalg.solve(jac[:m],-gap[:m])
    frequency=2*np.arange(1,m+1)
    scale=np.maximum.reduce([abs(newton),.1*abs(H),max(abs(H[0]),1e-10)*1e-8/(frequency/2)**2])
    theta=2*np.pi*np.arange(1024)/1024
    L=np.cos(theta[:,None]*frequency[None,:])
    funcs=np.r_[gap[:m],gap[2*m]+L@gap[:m]]
    mapH=np.vstack((jac[:m],jac[2*m]+L@jac[:m]))
    norm=np.r_[np.full(m,max(abs(gap[:m]))),np.full(len(theta),max(abs(funcs[m:])))]
    assert np.min(norm)>0
    # Coordinates are x=delta_H/scale, v>=abs(x), t=linear minimax ratio, z=max(abs(x)).
    nvar=2*m+2;it=2*m;iz=it+1
    rows=[];rhs=[]
    def append(h,*,abs_terms=None,tcoef=None,zcoef=None,b):
        h=np.atleast_2d(h);nr=len(h);r=np.zeros((nr,nvar));r[:,:m]=h
        if abs_terms is not None:r[:,m:2*m]=abs_terms
        if tcoef is not None:r[:,it]=tcoef
        if zcoef is not None:r[:,iz]=zcoef
        b=np.broadcast_to(b,(nr,));denom=np.maximum.reduce([np.max(abs(r),axis=1),abs(b),np.full(nr,1e-18)])
        rows.append(r/denom[:,None]);rhs.append(b/denom)
    B=mapH*scale
    append(B,tcoef=-norm,b=-funcs);append(-B,tcoef=-norm,b=funcs)
    append(-dS*scale,b=samples[:,2]-a.retain_S*minS)
    finite=np.ones(len(samples),dtype=bool);finite[ties]=False
    append(dK[finite]*scale,b=a.K_limit-samples[finite,3])
    if len(ties):append(np.zeros((len(ties),m)),abs_terms=weyl*scale,b=a.K_limit-samples[ties,3])
    append(-dG*scale,b=0)
    I=np.eye(m);append(I,abs_terms=-I,b=0);append(-I,abs_terms=-I,b=0)
    append(I,zcoef=-1,b=0);append(-I,zcoef=-1,b=0)
    mat=np.vstack(rows);lim=np.concatenate(rhs);bounds=[(-a.trust,a.trust)]*m+[(0,a.trust)]*m+[(0,1),(0,a.trust)]
    cost=np.zeros(nvar);cost[it]=1.
    def optimize(obj,bounds):
        return linprog(obj,A_ub=mat,b_ub=lim,bounds=bounds,method='highs',options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    best=optimize(cost,bounds)
    summary=dict(metric=row['metric'],field=field,native_boundary=digest(a.boundary),actual_outer=digest(a.outer),
                 physical_shoulder=sh['quintic_sha256'],one_sided=digest(a.one_sided),angular=row['angles'],nodes=len(coords),
                 original_ring_rows=float(np.max(abs(F))),original_shoulder_rows=sj['rows'],sampled_minS=minS,sampled_maxK=maxK,
                 retained_S=a.retain_S*minS,K_limit=a.K_limit,guard_samples=len(samples),Weyl_rows=len(ties),guard_file=digest(basis),
                 original_tangent_replay=report,true_packet_reproduction_error=mismatch,linear_feasible=bool(best.success),
                 optim_message=best.message,actual_G=sh['axis_support_gap'],trust=a.trust,physical_degree=m,
                 status='No distinct guarded descent selected; the complete local arrays are retained.')
    if best.success and best.x[it]<1-1e-5:
        opt=float(best.x[it]);target=max(a.goal_ratio,(1+opt)/2)
        bounds[it]=(0,target);cost[:]=0;cost[iz]=1.
        second=optimize(cost,bounds)
        if not second.success:raise ArithmeticError(second.message)
        dh=scale*second.x[:m];x=dh/scale
        ray=float((newton/scale)@x/((newton/scale)@(newton/scale)))
        deviation=float(np.linalg.norm(x-ray*newton/scale)/np.linalg.norm(x))
        pred=np.max(abs(funcs+mapH@dh)/norm)
        assert pred<=target+3e-6 and np.min(samples[:,2]+dS@dh)>=a.retain_S*minS-1e-6 and dG@dh>=-1e-8
        Kpred=samples[:,3].copy();Kpred[finite]+=dK[finite]@dh
        if len(ties):Kpred[ties]+=weyl@abs(dh)
        assert np.max(Kpred)<=a.K_limit+1e-6
        summary.update(optimal_ratio=opt,predicted_ratio=float(pred),predicted_G_change=float(dG@dh),
                       predicted_guard_minS=float(np.min(samples[:,2]+dS@dh)),predicted_guard_maxK=float(np.max(Kpred)),
                       newton_ray_fraction=ray,scaled_relative_transverse_component=deviation,max_H_step=float(max(abs(dh))))
        if deviation>.025:
            targetfile=a.out/'absolute-rim.json'
            write(targetfile,dict(metric=row['metric'],target_height_hex=list(map(float.hex,map(float,H+dh))),
                                  fixed_peak_hex=float(sh['peak']).hex(),fixed_turn_caps_hex=list(map(float.hex,map(float,sh['turn_caps']))),
                                  source_shoulder=sh['raw_sha256'],source_true_outer=digest(a.outer),source_guards=digest(basis)))
            summary.update(status='Distinct guarded all-height direction for actual annulus and shoulder replay',target=digest(targetfile))
    write(a.out/'guarded-direction.json',summary)
    print('GUARDED_HEIGHT',json.dumps({k:v for k,v in summary.items() if k!='original_tangent_replay'}),flush=True)

if __name__=='__main__':main()
