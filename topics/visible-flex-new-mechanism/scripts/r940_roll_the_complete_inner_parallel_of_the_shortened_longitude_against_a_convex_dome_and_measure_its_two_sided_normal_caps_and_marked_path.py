"""Roll each real shortened planar shoulder against a complete convex dome and test the whole edge trajectory."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import minimize_scalar
import r940_evaluate_the_whole_smooth_shortened_cap_wall_subunit_fillet_and_inner_disk_with_a_continuous_family_of_positive_spatial_shears as m
import r940_fit_a_single_continuous_family_of_both_smooth_caps_to_three_actual_physical_disks_and_read_the_true_curvature_and_both_ordered_balls as old
g=m.g;cap=m.cap;ey=m.ey;rad=.998;A=4.985
def profile(body,l):
    W=body.eval(l,l*0);T=W[1];nu=np.cross(T,W[2]);C=W[0];k=np.einsum('ij,ij->i',W[3],nu);Q=C+rad*nu
    return C,T,nu,k,Q
def roof(xz,axes,c):
    sx,sy,sz=axes;u=(xz-np.array([0,c]))/np.array([sx,sz]);d=1-(u*u).sum(axis=1)
    if d.min()<=0:return None
    b=sy*np.sqrt(d);grad=-(sy**2/b[:,None])*u/np.array([sx,sz])
    Hb=-(sy**2*np.diag([1/sx**2,1/sz**2])[None,:,:]+grad[:,:,None]*grad[:,None,:])/b[:,None,None]
    P=np.column_stack((xz[:,0],b,xz[:,1]));n=np.column_stack((-grad[:,0],np.ones(len(b)),-grad[:,1]));n/=np.linalg.norm(n,axis=1)[:,None]
    return b,grad,Hb,P,n
def instantaneous(body,l,axes,c):
    C,T,nu,k,Q=profile(body,l);z=roof(Q[:,[0,2]],axes,c)
    if z is None:return None
    b,G,B,P,n1=z;n0=-nu;co=np.einsum('ij,ij->i',n0,n1);phi=np.arccos(np.clip(co,-1,1));v=(n1-co[:,None]*n0)/np.sin(phi)[:,None]
    t=T[:,[0,2]];u=nu[:,[0,2]];gt=(G*t).sum(axis=1);kc=k/(1-rad*k)
    acc=kc[:,None]*nu;acc[:,1]=np.einsum('fi,fij,fj->f',t,B,t)+kc*(G*u).sum(axis=1);acc/=1+gt[:,None]**2
    p=(acc*n0).sum(axis=1);q=(acc*v).sum(axis=1)
    hi=np.maximum(p,p*np.cos(phi)+q*np.sin(phi));lo=np.minimum(p,p*np.cos(phi)+q*np.sin(phi));ang=np.mod(np.arctan2(q,p),2*np.pi)
    hi=np.where(ang<=phi,np.maximum(hi,np.hypot(p,q)),hi);lo=np.where(np.mod(ang+np.pi,2*np.pi)<=phi,np.minimum(lo,-np.hypot(p,q)),lo)
    gg=g.rim_width(l)[0];gamma=max(0.,-float(co.min()))
    return (dict(min_vertical_gap=float((b-gg).min()),min_b=float(b.min()),max_b=float(b.max()),min_normal_dot=float(co.min()),angle_reach_sufficient=min(rad,(1+rad)*np.sqrt(1-gamma*gamma)-rad),
            min_canal_factor=float((1-rad*hi).min()),longitudinal_curvature=[float(np.min(-hi/(1-rad*hi))),float(np.max(-lo/(1-rad*lo)))],max_center_radial=float(np.max(np.linalg.norm(Q[:,[0,2]]-[0,c],axis=1)))),(C,T,nu,k,Q,b,G,B,P,n0,n1,v,phi,p,q))
def path(body,axes,c):
    l=np.array([cap.p.p.END-cap.p.p.E]);z=instantaneous(body,l,axes,c)
    if z is None:return None
    C,T,nu,k,Q,b,G,B,P,n0,n1,v,phi,p,q=z[1];sx,sy,sz=axes;x=abs(Q[0,0]);zz=Q[0,2];xgrid=x*cap.p.p.GL
    xx=np.column_stack((xgrid,np.full(len(xgrid),zz)))
    rr=roof(xx,axes,c)
    h,gr,H,P0,n=rr;tt=np.column_stack((np.ones(len(xx)),gr[:,0],np.zeros(len(xx))));w=np.sqrt(1+(gr*gr).sum(axis=1))
    dn=np.column_stack((-H[:,0,0],np.zeros(len(xx)),-H[:,1,0]));dn=(dn-n*(dn*n).sum(axis=1)[:,None])/w[:,None]
    top=x*(cap.p.p.GW@np.linalg.norm(tt+rad*dn,axis=1));return dict(wall_each=float(b[0]),arc_each=float(rad*phi[0]),top=float(top),total=float(2*b[0]+2*rad*phi[0]+top),foot=Q.tolist(),true_rim_y=float(g.rim_width(l)[0][0]))
def geom_actual(body,l,axes,c):
    result=instantaneous(body,l,axes,c)
    if result is None:return None
    stat,vv=result;C,T,nu,k,Q,b,G,B,P,n0,n1,v,phi,p,q=vv
    original,stage=old.gather(body,len(l)//2);hard=stage==0;X=[original[0][hard]];N=[original[2][hard]];grp=[np.zeros(hard.sum(),int)];K=[np.zeros(hard.sum())]
    def add(x,n,ids,kv):X.append(x);N.append(n);grp.append(np.full(len(x),ids));K.append(kv)
    # Pure vertical portions of the actual outer wall. Mixed ear continuation is addressed separately.
    w=g.rim_width(l)[0];pure=w<.47
    for t in np.linspace(0,1,13):
        y=w+t*(b-w);xx=C+y[:,None]*ey
        add(xx[pure],n0[pure],1,abs(k[pure]))
    for t in np.linspace(0,1,25):
        a=phi*t;nn=np.cos(a)[:,None]*n0+np.sin(a)[:,None]*v;kc=p*np.cos(a)+q*np.sin(a)
        add(P+rad*nn,nn,2,np.maximum(1/rad,abs(kc/(1-rad*kc))))
    poly=Q[:,[0,2]];xx=np.meshgrid(*[np.arange(min(a)+.055,max(a),.11) for a in poly.T]);xy=np.column_stack([q0.ravel() for q0 in xx]);use=cap.p.prior.inside(xy,poly)&(cKDTree(poly).query(xy)[0]>.04)
    z=roof(xy[use],axes,c)
    if z is not None:
        bb,gg,Hb,pp,nn=z
        L=np.linalg.cholesky(np.eye(2)[None,:,:]+gg[:,:,None]*gg[:,None,:]);II=-Hb/np.sqrt(1+(gg*gg).sum(axis=1))[:,None,None];AA=np.linalg.solve(L,II);AA=np.linalg.solve(L,AA.transpose(0,2,1)).transpose(0,2,1)
        ev=np.linalg.eigvalsh(AA);add(pp+rad*nn,nn,3,(ev/(1+rad*ev)).max(axis=1))
    X=np.vstack(X);N=np.vstack(N);K=np.concatenate(K);group=np.concatenate(grp);sg=np.array([1,-1,1]);Y=np.vstack((X,X*sg));tree=cKDTree(Y)
    ia,ib=cap.p.farthest(Y);aabb=float(np.linalg.norm(Y[ia]-Y[ib]));g2=np.tile(group,2)
    signed=[]
    for sn in [-1,1]:
        peak=0.;witness=None
        for i in range(0,len(X),56):
            inds=np.arange(i,min(len(X),i+56));O=X[inds]+rad*sn*N[inds];ls=tree.query_ball_point(O,rad);f=np.repeat(inds,[len(u) for u in ls])
            if not len(f):continue
            t=np.concatenate([np.array(v,int) for v in ls if len(v)]);use=np.linalg.norm(Y[t]-X[f],axis=1)>.09
            if use.any():
                f,t=f[use],t[use];dd=np.linalg.norm(Y[t]-X[f]-rad*sn*N[f],axis=1);m0=dd.argmin()
                if rad-dd[m0]>peak:peak=float(rad-dd[m0]);witness=[int(group[f[m0]]),int(g2[t[m0]]),X[f[m0]].tolist(),Y[t[m0]].tolist()]
        signed.append((peak,witness))
    return dict(diameter=aabb,maximum_initial_ball_radius=float(np.linalg.norm(Y-np.array([0.,0.,c]),axis=1).max()),focal_four_patches=[float(K[group==i].max()) if np.any(group==i) else None for i in range(4)],signed=signed,points=len(X)),(X,N,K,group)
def main(src,out):
    start=time.perf_counter();allres=[]
    for j,lam in enumerate([1.,.8775,.755,.6325,.51,.3875,.265,.1425,.02]):
        body=g.Body(lam);l=np.linspace(0,g.PERIOD,240,endpoint=False);C,T,nu,k,Q=profile(body,l);S=A-rad;xx=max(abs(Q[:,0]));zz=(min(Q[:,2])+max(Q[:,2]))/2
        if j==0:axs=[(S,S,S)]
        else:axs=[(max(S,mul*xx+extra),vy,S*vz) for mul,extra in [(1.03,.25),(1.12,.4),(1.22,.35)] for vy in (3.,S,4.75) for vz in (.83,1.,1.17)]
        best=None;least=None
        for ax in axs:
            for c in np.linspace(zz-1.65,zz+1.65,81):
                ce=instantaneous(body,l,ax,c)
                if ce is None:continue
                rr,_=ce;pp=path(body,ax,c)
                # Integrality of all geometric pieces is measured on the full physical boundary and the fixed marked pair.
                score=5*min(rr['min_vertical_gap'],.42)+3*min(rr['min_normal_dot'],0.)+min(rr['min_canal_factor'],.06)+min(.25,pp['total']-12.6371)
                if best is None or score>best[0]:best=(score,ax,c,rr,pp)
        if best is None:
            w=g.rim_width(l)[0]
            rr=minimize_scalar(lambda c0:np.max(Q[:,0]**2+(Q[:,2]-c0)**2+w**2),bounds=(zz-4,zz+4),method='bounded')
            d=Q[:,0]**2+(Q[:,2]-rr.x)**2+w**2;ii=np.argsort(d)[-4:];allres.append(dict(lam=lam,failed='no registered dome contains the complete inward curve',best_sample_center=float(rr.x),needed_inner_sphere_radius=float(np.sqrt(rr.fun)),offending_material=l[ii].tolist(),offending_points=Q[ii].tolist(),maxabsx=xx));continue
        _,ax,c,_,_=best;lf=np.unique(np.r_[np.linspace(0,g.PERIOD,396,endpoint=False),cap.p.p.END-cap.p.p.E,g.LH,body.end_r,g.LH+np.array(body.end_r),g.PERIOD-np.array(body.end_r)])
        rr=instantaneous(body,lf,ax,c)
        if rr is None:allres.append(dict(lam=lam,failed='held complete cone inclusion',axes=ax,c=c));continue
        stat=rr[0];pp=path(body,ax,c)
        if stat['min_vertical_gap']<=0 or stat['min_canal_factor']<=0:
            allres.append(dict(lam=lam,axes=ax,c=c,shape=stat,path=pp,failed='actual canal or vertical clearance failed'));continue
        rep,ws=geom_actual(body,lf,ax,c)
        allres.append(dict(lam=lam,axes=ax,c=c,shape=stat,path=pp,geometry=rep))
        np.savez_compressed(out/f'whole-rolling-cap-and-hard-collar-{j}.npz',X=ws[0],N=ws[1],K=ws[2],patch=ws[3],lam=lam,axes=ax,c=c)
    rec=dict(phases=allres,r=rad,initial_outer_radius=A,seconds=time.perf_counter()-start);(out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('ROLLING_FULL_CROWN',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[2]),Path(sys.argv[3]))
