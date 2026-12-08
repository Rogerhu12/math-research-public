"""Compare shape-operator, Gauss-map and registered log-area modes on stored physical spheres.
This stage does not solve any uniformization system or modify a physical vertex."""
import json
import math
import sys
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from moving_whole_parent import Surface, moving_panel, unit
from refined_whole_parent import harmonics, actual_shape

def dot(a,b):
    return np.einsum('ij,ij->i',a,b)
def solid(q):
    a,b,c=q[:,0],q[:,1],q[:,2]
    return 2*np.arctan2(dot(a,np.cross(b,c)),1+dot(a,b)+dot(b,c)+dot(c,a))
def relative_shape(w,known):
    n=unit(np.cross(w[:,1],w[:,2]))
    n*=np.where(dot(n,known)>=0,1.,-1.)[:,None]
    E=dot(w[:,1],w[:,1]);F=dot(w[:,1],w[:,2]);G=dot(w[:,2],w[:,2])
    h=dot(n,w[:,3]);m=dot(n,w[:,4]);k=dot(n,w[:,5])
    return n,(h*k-m*m)/(E*G-F*F)
def read_world(base,poles,bare_norm,s,P,t,rows,angs,static,step=None):
    moved=base if static else moving_panel(base,bare_norm,s,P,t)[0]
    if step is not None:
        alpha,col,twist=step;full=np.concatenate([moved.reshape(-1,6,3),poles]);current=actual_shape(full,col,alpha,twist)
        moved=current[:-2].reshape(base.shape);poles=current[-2:]
    surf=Surface(moved,poles,s,P,t,rows,angs)
    subset=moved[rows][:,angs].reshape(-1,6,3)
    allw=np.concatenate([subset,poles])
    pn=unit(np.cross(poles[:,1],poles[:,2]))
    for i in range(2):
        if pn[i,1]*poles[i,0,1]<0:pn[i]*=-1
    alln=np.concatenate([bare_norm[rows][:,angs].reshape(-1,3),pn])
    err,idx=cKDTree(allw[:,0]).query(surf.v)
    if np.max(err)>1e-9 or len(np.unique(idx))!=len(idx):
        raise ValueError(('saved material registration',len(idx),len(np.unique(idx)),float(np.max(err))))
    N,K=relative_shape(allw[idx],alln[idx])
    return surf.v,surf.f,N,K
def price(x,faces,N,K,Q,L):
    x=x.astype(float);Q=unit(Q.astype(float));count=(L+1)**2
    acc=np.zeros((4,count));normvol=worldvol=0.;negN=negQ=negX=0;logs=[];quads=[];areas=[]
    a,b,c=(Q[faces[:,j]] for j in range(3))
    orient=1. if np.sum(dot(a,np.cross(b,c)))>0 else -1.
    X=x[faces];n=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0])
    wo=1. if np.sum(dot(n,N[faces[:,0]]))>0 else -1.
    sgn=dot(n,N[faces[:,0]])*wo
    negX=int((sgn<=0).sum())
    del X,n,sgn
    qs=[(np.repeat(1/3.,3),.225)]
    for aa,bb,ww in [(.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)]:
        for j in range(3):
            g=np.full(3,bb);g[j]=aa;qs.append((g,ww))
    # Each integration variable uses a physical face with true stored two jets.
    for st in range(0,len(faces),12288):
        f=faces[st:st+12288];X=x[f];q=Q[f];nf=N[f]
        A=.5*np.linalg.norm(np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]),axis=1)
        det=dot(q[:,0],np.cross(q[:,1],q[:,2]))
        ng=wo*solid(nf);gq=orient*solid(q)
        negQ+=int(np.sum(det*orient<=0));negN+=int(np.sum(ng<0))
        if np.any(abs(det)<1e-28) or np.any(A<1e-24):raise ArithmeticError('singular registered or physical face')
        if np.any(np.min(np.einsum('fij,fij->fi',q,np.roll(q,-1,axis=1)),axis=1)<-.94):
            raise ArithmeticError('target star spans near-antipodal edge')
        worldvol+=np.sum(ng);normvol+=np.sum(gq)
        Yavg=unit(q.sum(axis=1))
        for ind,y,_ in harmonics(Yavg,L,False):acc[0,ind]+=np.sum(ng*y)
        for bc,w in qs:
            v=np.einsum('j,fji->fi',bc,q);ll=np.linalg.norm(v,axis=1);u=v/ll[:,None]
            jac=abs(det)/(2*ll**3);logrho=np.log(A/jac);kphys=K[f]@bc
            for ind,y,_ in harmonics(u,L,False):
                acc[1,ind]+=w*np.sum(y*A*kphys)
                acc[2,ind]+=w*np.sum(y*jac*logrho)
                acc[3,ind]+=w*np.sum(y*A)
        bary=q.mean(axis=1);lenb=np.linalg.norm(bary,axis=1)
        jacb=abs(det)/(2*lenb**3);lrb=np.log(A/jacb)
        flat=np.stack([X[:,1]-X[:,0],X[:,2]-X[:,0]],axis=1)
        dq=q[:,1:]-q[:,:1];q0=bary/lenb[:,None];dq-=q0[:,None,:]*np.sum(dq*q0[:,None,:],axis=2)[:,:,None]
        dq/=lenb[:,None,None]
        G=np.einsum('fij,fkj->fik',flat,flat);S=np.einsum('fij,fkj->fik',dq,dq)
        # The determinant ratio is known from the exact barycentric spherical Jacobian.
        ratio=A/jacb
        tr=(G[:,0,0]*S[:,1,1]+G[:,1,1]*S[:,0,0]-2*G[:,0,1]*S[:,0,1])/(4*jacb**2*ratio)
        quad=np.arccosh(np.maximum(1.,.5*tr))
        logs.append(lrb);quads.append(quad);areas.append(A)
    l=np.repeat(np.arange(L+1),2*np.arange(L+1)+1);m=np.concatenate([np.arange(-i,i+1) for i in range(L+1)])
    lam=l*(l+1);inv=np.divide(2.,lam,out=np.zeros_like(lam,dtype=float),where=lam>0)
    pred=inv*acc[0];p2=inv*acc[1];off=m!=0;non=l!=0
    q=np.concatenate(quads);ar=np.concatenate(areas);lg=np.concatenate(logs)
    z=dict(orient=orient,physical_orientation=wo,physical_nonpositive=negX,target_nonpositive=negQ,
        target_solid_angle=normvol,normal_solid_angle=worldvol,negative_curvature_faces=negN,physical_area=float(ar.sum()),
        log_area_bary_range=[float(np.min(lg)),float(np.max(lg))],
        true_chart_log_anisotropy_rms=float(np.sqrt(np.sum(ar*q*q)/ar.sum())),true_chart_log_anisotropy_max=float(q.max()),
        offaxis_log_mode_norm=float(np.linalg.norm(acc[2,off])),gauss_predicted_offaxis_norm=float(np.linalg.norm(pred[off])),
        offaxis_mode_gap=float(np.linalg.norm((pred-acc[2])[off])),gauss_vs_shape_operator_modes=float(np.linalg.norm((pred-p2)[non])),
        all_nonconstant_mode_gap=float(np.linalg.norm((pred-acc[2])[non])),
        scope='finite mesh and two independent signed-curvature quadratures, with a direct mapped-area check')
    return z,dict(modes=np.stack([l,m]),signed_gauss_moments=acc[0],true_shape_operator_moments=acc[1],log_area_moments=acc[2],area_moments=acc[3],signed_curvature_log_prediction=pred)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());parent=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    ref=next(parent.rglob(cfg['parent_member']))
    with np.load(ref) as z:
        base=z['world_six_global_rows'];poles=z['pole_six'];nom=z['world_normal'];s=z['material_s'].ravel();P=float(z['period'])
    items=list(parent.rglob('new-fine-complete-map-*-*.npz'))
    for candidate in parent.rglob('*static*.npz'):
        with np.load(candidate) as z:
            if {'repaired_unit_sphere','material_rows','material_angle_ids'}.issubset(z.files):
                items.append(candidate)
    if not items:raise RuntimeError('No registered map in the declared source artifact')
    reports={}
    for path in sorted(items):
        static='static' in path.name
        with np.load(path) as z:
            if static:
                rr=z['material_rows'];aa=z['material_angle_ids'];Q=z['repaired_unit_sphere'];time=2
            else:
                rr=z['material_rows'];aa=z['material_angle_ids'];Q=z['registered_Q'];time=cfg['times'][int(path.stem.split('-')[-1])]
        X,F,N,K=read_world(base,poles,nom,s,P,time,rr,aa,static)
        report,mom=price(X,F,N,K,Q,cfg['order'])
        reports[path.stem]=report;print('REAL_REGISTERED_CURVATURE_AND_LOG_PRICE',path.stem,json.dumps(report),flush=True)
        np.savez_compressed(out/(path.stem+'-signed-curvature-and-log-area.npz'),**mom)
        (out/'all-completed-registered-curvature-prices.json').write_text(json.dumps(reports,indent=2)+'\n')
    stored=list(parent.rglob('best-two-grid-registered-physical-step.npz'))
    if stored:
        with np.load(stored[0]) as z:
            alpha=float(z['alpha']);Qs=z['corrected_registrations'];ph=z['phase_ids']
        for j in ph:
            reg=next(parent.rglob(f'new-fine-complete-map-1-{j}.npz'))
            with np.load(reg) as z:rr=z['material_rows'];aa=z['material_angle_ids']
            with np.load(next(parent.rglob(f'registered-full-pressure-adjoint-{j}.npz'))) as z:
                col=[(c,float(R),v,0.) for c,R,v in zip(z['selected_centers'],z['radii'],z['world_directions'])]
            t=cfg['times'][int(j)];key=f'accepted-step-fine-{j}'
            X,F,N,K=read_world(base,poles,nom,s,P,t,rr,aa,False,(alpha,col,j==0 or j==len(ph)-1))
            report,mom=price(X,F,N,K,Qs[int(j)],cfg['order']);report['alpha']=alpha
            reports[key]=report;print('ACCEPTED_PHYSICAL_CURVATURE_AND_LOG_PRICE',key,json.dumps(report),flush=True)
            np.savez_compressed(out/(key+'-signed-curvature-and-log-area.npz'),**mom)
            (out/'all-completed-registered-curvature-prices.json').write_text(json.dumps(reports,indent=2)+'\n')
if __name__=='__main__':main()
