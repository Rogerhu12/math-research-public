"""A new simultaneous world and material continuation of the five actual worlds on the fixed-area input."""
from pathlib import Path
from fractions import Fraction
import json
import math
import time
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import clarabel
import r940_repair_the_complete_torus_curvature_at_prescribed_total_area_by_a_periodic_implicit_conformal_step_and_reprice_all_five_world_updates as previous
base=previous.base
E=BSpline.basis_element(np.arange(7.),extrapolate=False)
NET=(13,8);N=math.prod(NET)
R=.94925;MAXD=9.4925


def net(p):
    out=[]
    for ax,n in enumerate(NET):
        z=p[:,ax]*n;k=np.floor(z).astype(int)[:,None]+np.arange(-2,4)
        val=z[:,None]-k+3;rows=np.broadcast_to(np.arange(len(p))[:,None],k.shape)
        def tab(order):
            a=np.zeros((len(z),n));np.add.at(a,(rows,k%n),np.nan_to_num(E(val,nu=order),nan=0.)*n**order);return a
        out.append([tab(i) for i in range(3)])
    return np.stack([(out[0][i][:,:,None]*out[1][j][:,None,:]).reshape(-1,N)
              for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)


def target():
    z=np.load(next(Path('resolvent').rglob('new-area-preserving-implicit-torus-target-and-original-input.npz')))
    cc=json.loads(next(Path('whole-cert').rglob('complete-area-and-curvature-certificate-for-the-new-resolvent-torus-target.json')).read_text())
    if cc['coverage']!='1' or cc['unresolved'] or not cc['r94925_test']:raise ArithmeticError('uncertified target')
    src=z['controls'];gb=base.parent.frozen(z['base']);lo,hi=[Fraction(x) for x in cc['true_scale']]
    cf=float((lo+hi)/2);scale_error=math.log(float(hi/lo))+1e-12
    def at(x):
        k=[];v=[]
        for j,n in enumerate(src.shape):
            a=x[:,j]*n;idx=np.floor(a).astype(int)[:,None]+np.arange(-2,4)
            k.append(idx%n);v.append(np.nan_to_num(E(a[:,None]-idx+3),nan=0.))
        u=np.einsum('pi,pij,pj->p',v[0],src[k[0][:,:,None],k[1][:,None,:]],v[1],optimize=True)
        return np.linalg.inv(np.linalg.cholesky(gb(x)*(cf*np.exp(2*u))[:,None,None]))
    return at,scale_error


def choose_world(F,t,p,K):
    W=np.stack([F.six(x,p) for x in t]);T=K[None]@W[:,:,1:3];v=np.linalg.eigvalsh(T@T.swapaxes(-1,-2))
    score=abs(np.log(v)).max(axis=(0,2));sel=[]
    for j in range(7):
        i=int(score.argmax());sel.append(i);d=(p-p[i]+.5)%1-.5
        score*=1-np.exp(-((d[:,0]/.13)**2+(d[:,1]/.19)**2))
    obj=base.Locations.__new__(base.Locations);obj.F0=F;obj.kn=t;obj.clock=t;obj.marks=p[sel]
    wc=W[:,sel];obj.C=wc[:,:,0];e=wc[:,:,1]/base.norm(wc[:,:,1])[:,:,None];n=np.cross(wc[:,:,1],wc[:,:,2]);n/=base.norm(n)[:,:,None]
    f=np.cross(n,e);obj.N=n
    obj.A=np.stack([np.broadcast_to(np.eye(3),(*n.shape[:2],3,3)),e[:,:,:,None]*e[:,:,None,:]-f[:,:,:,None]*f[:,:,None,:],
                    e[:,:,:,None]*f[:,:,None,:]+f[:,:,:,None]*e[:,:,None,:]],axis=2)
    obj.nd=4*len(sel)+6
    obj.sym=np.array([np.eye(3),np.diag([1.,-1.,0]),np.diag([.5,.5,-1.]),[[0,1,0],[1,0,0],[0,0,0]],
                           [[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])
    return obj


def plain(loc,z,h,w,der=False):
    return loc.deform(z,h,np.broadcast_to(w,(len(loc.kn),loc.nd)),der)

def netbound(c):
    x=c.reshape(*NET,2)
    return float(sum(NET[i]*np.max(np.sum(abs(x-np.roll(x,1,axis=i)),axis=2)) for i in range(2))*(1+2e-13)+2e-13)


def pack(loc,h,p,b,L,c,w,der=False):
    x=(p+b[:,0]@c)%1;J=np.eye(2)+b[:,1:3]@c;raw=loc.F0.six(h,x)
    if der:y,vy,weights=plain(loc,raw,h,w,True)
    else:y=plain(loc,raw,h,w)
    V=L@J;T=V@y[:,1:3];G=T@T.swapaxes(-1,-2);lam,Q=np.linalg.eigh(G);lg=np.log(lam)
    worst=np.unravel_index(abs(lg).argmax(),lg.shape)[0]
    stats=dict(peak=float(abs(lg).max()),relative=float(abs(lam-1).max()),mse=float(np.mean(lg**2)),worst=p[worst].tolist())
    if not der:return stats
    grad=[]
    for k in (0,1):
        u=Q[:,:,k];ut=np.einsum('pi,pid->pd',u,T);a=np.einsum('pi,pij->pj',u,L);v=np.einsum('pi,pij->pj',u,V)
        dt=np.einsum('pi,pij->pj',a,b[:,1:3])
        t=np.einsum('pid,pd->pi',y[:,1:3],ut)
        d2=np.einsum('pi,pijd,pd->pj',v,y[:,[3,4,4,5]].reshape(-1,2,2,3),ut,optimize=True)
        dm=dt[:,:,None]*t[:,None,:]+b[:,0,:,None]*d2[:,None,:]
        dw=np.einsum('pi,pidk,pd->pk',v,vy[:,1:3],ut,optimize=True)
        grad.append(np.column_stack([dm.reshape(len(p),-1),dw])*(2/lam[:,k,None]))
    return stats,lg,np.stack(grad,axis=1)


def geometry(loc,h,q,w):
    v=plain(loc,loc.F0.six(h,q),h,w)
    far,rows=base.far_sets(v,2);return [float(base.shape_data(v)[0].min()),float(far.min()),
               base.diameter_pairs(v[:,0],2)[1] if abs(h)<1e-12 else None]


def propose(loc,h,p,b,L,c,w,q,parentgeom):
    stat,lg,der=pack(loc,h,p,b,L,c,w,True)
    n=2*N+loc.nd;rows=[];rhs=[]
    for k in range(2):
        ids=np.unique(np.r_[np.argsort(abs(lg[:,k]))[-160:],np.arange(0,len(p),max(1,len(p)//80))])
        # Both signs preserve the local first-order interval at every retained eigen-direction.
        for sign in (1.,-1.):
            rows.extend(np.column_stack([sign*der[ids,k],-np.ones(len(ids))]));rhs.extend((-sign*lg[ids,k]).tolist())
    rw=loc.F0.six(h,q);y=plain(loc,rw,h,w);f,Nr=base.shape_data(y);far,fr=base.far_sets(y,2);ids=np.argsort(f)[:9]
    dd=base.diameter_pairs(y[:,0],4)[0] if abs(h)<1e-12 else np.empty((0,2),int)
    jj=np.unique(np.r_[ids,np.asarray([[a,b] for v,a,b,k in fr]).ravel(),dd.ravel()]).astype(int);ind=dict(zip(jj,range(len(jj))))
    z,d,unused=plain(loc,rw[jj],h,w,True)
    ii=np.asarray([ind[i] for i in ids]);xyz=z[ii];dv=np.moveaxis(d[ii],-1,1)
    def margins(T):
        a=T[...,1:3,:];g=a@a.swapaxes(-1,-2);B=np.linalg.inv(np.linalg.cholesky(g))
        nn=np.cross(a[...,0,:],a[...,1,:]);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
        hh=np.einsum('...id,...d->...i',T[...,3:,:],nn)[...,[0,1,1,2]].reshape(g.shape)
        k=np.linalg.eigvalsh(B@hh@B.swapaxes(-1,-2))
        return np.concatenate([1-R*k,1+R*k],axis=-1)
    def guard(val,jac):
        rows.append(np.r_[np.zeros(2*N),-jac,0.]);rhs.append(float(val))
    eps=2e-6;val=margins(xyz)
    jac=(margins(xyz[:,None]+eps*dv)-margins(xyz[:,None]-eps*dv))/(2*eps)
    for a in range(len(ii)):
        for j in range(4):guard(val[a,j]-1.5e-5,jac[a,:,j])
    for _,i,j,k in fr:
        loc2=[ind[i],ind[j]];zz=z[loc2];vv=d[loc2]
        def actual(Z):
            n=np.cross(Z[:,1],Z[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];v=Z[0,0]-Z[1,0];l=v@v
            if k<2:return 1-2*R*abs(v@n[k])/l
            return 1-(2*R*abs(v@n.sum(0))+R*R*((n[0]-n[1])@(n[0]-n[1])))/l
        gr=np.array([(actual(zz+eps*vv[:,:,:,m])-actual(zz-eps*vv[:,:,:,m]))/(2*eps) for m in range(loc.nd)])
        guard(actual(zz)-1.5e-5,gr)
    for i,j in dd:
        a,b0=ind[i],ind[j];ddv=z[a,0]-z[b0,0];lgth=np.linalg.norm(ddv)
        guard(MAXD-lgth,-ddv/lgth@(d[a,0]-d[b0,0]))
    mat=sparse.csc_matrix(np.asarray(rows));I=sparse.eye(n+1,format='csc')
    box=np.r_[np.full(2*N,.0038),np.full(loc.nd,.0015),1.]
    A=sparse.vstack([mat,I,-I],format='csc');rhs=np.r_[rhs,box,box[:-1],0.]
    smooth=sparse.eye(N,format='csc')*.15;grid=np.arange(N).reshape(NET)
    for ind0 in range(2):
        M=sparse.csr_matrix((np.tile([1.,-1.],N),(np.repeat(np.arange(N),2),np.stack([grid.ravel(),np.roll(grid,1,axis=ind0).ravel()],axis=1).ravel())),shape=(N,N))
        smooth+=M.T@M
    P=sparse.block_diag([sparse.kron(smooth,sparse.eye(2)),sparse.eye(loc.nd)*2.,sparse.csc_matrix([[1e-7]])],format='csc')
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=90
    ans=clarabel.DefaultSolver(P,np.r_[np.zeros(n),1.],A,rhs,[clarabel.NonnegativeConeT(len(rhs))],opts).solve()
    if str(ans.status) not in ('Solved','AlmostSolved'):return None,stat
    v=np.array(ans.x[:-1]);return (v[:2*N].reshape(N,2),v[2*N:]),stat


def main():
    tic=time.monotonic();raw,_,clock,_,witness,weights,replay=base.actual_parent()
    dat,model,t=previous.world_data();at,allow=target()
    pts=lambda a,b,x,y:(base.parent.chart.grid(a,b)+[x/a,y/b])%1
    q=pts(53,27,.32,.13);hp=pts(67,35,.19,.61);p0=pts(49,27,0,0);kn=np.linspace(t[0],t[-1],11)
    loc=choose_world(model,kn,p0,at(p0));ms=np.asarray(witness)
    nmat=np.zeros((len(kn),N,2));nworld=np.zeros((len(kn),loc.nd))
    rows=[];bh=net(hp);lh=at(hp);bm=net(ms)
    def pos(h,c,w):
        x=(ms+bm[:,0]@c)%1
        return plain(loc,model.six(h,x),h,w)[:,0]
    oldm=[pos(h,nmat[j],nworld[j]) for j,h in ((0,kn[0]),(-1,kn[-1]))]
    for j,h in enumerate(kn):
        c=nmat[j];w=nworld[j];qj=q;p=p0;bp=net(p);L=at(p);save=pack(loc,h,hp,bh,lh,c,w)
        gg=geometry(loc,h,qj,w);orig=save.copy()
        for it in range(4):
            pair,old=propose(loc,h,p,bp,L,c,w,qj,gg)
            if pair is None:break
            dc,dw=pair;ok=False
            for use in (1.,0.):
                for a in (1.,.5,.25,.125,.0625,.03125):
                    cc=c+a*dc;ww=w+use*a*dw
                    if netbound(cc)>.72:continue
                    now=pack(loc,h,p,bp,L,cc,ww)
                    if now['peak']>=old['peak']-1.5e-5:continue
                    cand=pack(loc,h,hp,bh,lh,cc,ww)
                    if cand['peak']>=save['peak']-1.8e-5:continue
                    geom=geometry(loc,h,qj,ww) if use else gg
                    if min(geom[:2])<R+1e-5 or (geom[2] is not None and geom[2]>MAXD):continue
                    if j in (0,len(kn)-1):
                        ref=oldm[0 if j==0 else 1];shift=pos(h,cc,ww)-ref
                        if np.sqrt(weights@(shift*shift).sum(1))>.031:continue
                    rows.append([j,it,a,use,old['peak'],now['peak'],save['peak'],cand['peak'],*geom])
                    c,w=cc,ww;save=cand;gg=geom;ok=True;break
                if ok:break
            p=np.vstack([p,np.asarray(save['worst'])[None]]);bp=net(p);L=at(p)
            if not ok:break
        nmat[j]=c;nworld[j]=w;print('REAL TWO FIELD KNOT',j,orig['peak'],save['peak'],gg,flush=True)
        np.savez_compressed('coupled-real-world-and-material-target-continuation.npz',time=kn,net=nmat,world=nworld,world_centers=loc.C,
             normal=loc.N,frame_matrices=loc.A,selected_world_material=loc.marks,net_shape=NET,world_parent=48094884600,target_source=48097638337)
    out=[];som=[];frm=[];gq=pts(99,55,.311,.193);grid=pts(103,57,.17,.39);bg=net(grid);lg=at(grid)
    for h in np.linspace(kn[0],kn[-1],57):
        idx=max(0,min(len(kn)-2,np.searchsorted(kn,h,side='right')-1));s=(h-kn[idx])/(kn[idx+1]-kn[idx])
        c=(1-s)*nmat[idx]+s*nmat[idx+1];w=(1-s)*nworld[idx]+s*nworld[idx+1]
        a=pack(loc,h,grid,bg,lg,c,w);b=pack(loc,h,grid,bg,lg,c*0,w*0);geom=geometry(loc,h,gq,w)
        out.append(a);som.append(b);frm.append(geom)
    def sums(x):return dict(log=max(z['peak'] for z in x),relative=max(z['relative'] for z in x),rms=float(np.sqrt(np.mean([z['mse'] for z in x]))))
    ua=base.macro([pos(kn[0],nmat[0],nworld[0]),pos(kn[-1],nmat[-1],nworld[-1])],weights)
    result=dict(before=sums(som),after=sums(out),strict_target_log_uncertainty=allow,steps=len(rows),world_steps=sum(z[3]>0 for z in rows),
                witness_count=len(ms),macro_before=base.macro(oldm,weights),macro_after=ua,minimum_focal=min(z[0] for z in frm),
                minimum_remote=min(z[1] for z in frm),initial_sampled_diameter=frm[0][2],global_material_lipschitz_correction=max(netbound(c) for c in nmat),
                time_mixing='piecewise linear between eleven true joint knots',seconds=time.monotonic()-tic)
    Path('whole-prescribed-area-target-joint-world-atlas-check.json').write_text(json.dumps(dict(summary=result,history=rows,held=out,geometry=frm)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
