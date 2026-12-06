"""Fit a single real annulus, with tilted rigid inner insert and fixed independent outer cap."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.integrate import solve_ivp
from scipy.spatial import ConvexHull,cKDTree,distance


def smooth(q):
    x=np.clip(q,0.,1.);active=(q>0)&(q<1)
    return x**3*(10-15*x+6*x*x),30*x*x*(1-x)**2*active,60*x*(1-x)*(1-2*x)*active


def world_rotation(angle,axis):
    c=np.cos(angle);s=np.sin(angle)
    if axis=='y':return np.array([[c,0,s],[0,1.,0],[-s,0,c]])
    return np.array([[c,-s,0],[s,c,0],[0,0,1.]])


def cap_shapes(cfg,tilt,u,n):
    a=cfg['a'];b=cfg['b'];h=cfg['height']
    cs=np.cos(u);sn=np.sin(u)
    def grid(radius):
        t=(np.arange(n)+.5)/n*radius
        return t[:,None]*cs,t[:,None]*sn
    def graph(x,y,dx,width,amp):
        xx=x-dx;r2=(xx*xx+y*y)/width**2
        g=np.maximum(1-r2,0.);z=amp*g**3
        return z,-6*amp*xx*g**2/width**2,-6*amp*y*g**2/width**2
    def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
    x,y=grid(a)
    z,zx,zy=graph(x,y,.19*a,.66*a,.14*a)
    Pi=np.stack((x,y,z),axis=-1);Ni=unit(np.stack((-zx,-zy,np.ones_like(x)),axis=-1))
    eps=.04;roll=cfg['roll_radius'];L=np.pi*roll/(1-eps)
    def angle(x):
        x=np.asarray(x)
        def A(t):
            t=np.clip(t,0.,1.);return t**3-.5*t**4
        val=np.where(x<eps,eps*A(x/eps),np.where(x<=1-eps,x-eps/2,1-eps-eps*A((1-x)/eps)))
        return np.pi*val/(1-eps)
    sol=solve_ivp(lambda t,y:[L*np.cos(angle(t)),-L*np.sin(angle(t))],(0,1),[b,0.],
                  dense_output=True,max_step=.01,rtol=2e-12,atol=2e-14)
    q=(np.arange(n)+.5)/n;rad,zz=sol.sol(q);ang=angle(q)
    def vector(v):return np.stack(np.broadcast_arrays(*v),axis=-1)
    wall=vector([rad[:,None]*cs,rad[:,None]*sn,zz[:,None]])
    Nwall=vector([np.sin(ang[:,None])*cs,np.sin(ang[:,None])*sn,np.cos(ang[:,None])])
    x,y=grid(b)
    z,zx,zy=graph(x,y,-.47*b,.45*b,-.07*b);z+=sol.y[1,-1]
    bottom=vector([x,y,z]);Nbot=unit(vector([zx,zy,-np.ones_like(x)]))
    top=world_rotation(tilt,'y')
    return (Pi.reshape(-1,3)@top.T+[0,0,h],Ni.reshape(-1,3)@top.T,
            np.concatenate([wall.reshape(-1,3),bottom.reshape(-1,3)]),
            np.concatenate([Nwall.reshape(-1,3),Nbot.reshape(-1,3)]))


class Annulus:
    def __init__(self,cfg,tilt):
        self.cfg=cfg;self.tilt=tilt
        m=cfg['radial_functions'];deg=5
        knots=np.r_[[0.]*(deg+1),np.linspace(0,1,m-deg+1)[1:-1],[1.]*(deg+1)]
        self.B=BSpline(knots,np.eye(m),deg)
        self.columns=[(axis,n,j) for axis in range(3) for n in range(1 if axis==1 else 0,cfg['harmonics']+1)
                      for j in range(m)]
    def seed(self,sg):
        return np.array([(.26*sg if n==2 else -.21*sg) if axis==2 and n in (2,3) else 0.
                         for axis,n,j in self.columns])
    def layout(self,q,u):
        cfg=self.cfg;a,b,h=cfg['a'],cfg['b'],cfg['height']
        rad=a+(b-a)*q;dr=b-a
        edge=cfg['edge'];length=1-2*edge;x=(q-edge)/length
        c,dc,ddc=smooth(x);dc/=length;ddc/=length**2
        alpha=self.tilt*(1-c);ap=-self.tilt*dc;app=-self.tilt*ddc
        co=np.cos(alpha);sn=np.sin(alpha)
        A=np.stack((rad*co,rad,-rad*sn),axis=1)
        A1=np.stack((dr*co-rad*sn*ap,dr+0*q,-dr*sn-rad*co*ap),axis=1)
        A2=np.stack((-2*dr*sn*ap-rad*co*ap**2-rad*sn*app,0*q,
                     -2*dr*co*ap+rad*sn*ap**2-rad*co*app),axis=1)
        V=np.stack((np.cos(u),np.sin(u),np.cos(u)),axis=1)
        V1=np.stack((-np.sin(u),np.cos(u),-np.sin(u)),axis=1)
        raw=[A[:,None,:]*V,A1[:,None,:]*V,A[:,None,:]*V1,A2[:,None,:]*V,A1[:,None,:]*V1,-A[:,None,:]*V]
        raw[0][:,:,2]+=h*(1-c[:,None]);raw[1][:,:,2]-=h*dc[:,None];raw[3][:,:,2]-=h*ddc[:,None]
        xx=np.clip(x,0,1);xx1=xx*(1-xx)
        w=64*xx1**3;w1=192*xx1**2*(1-2*xx)/length
        w2=192*(2*xx1*(1-2*xx)**2-2*xx1**2)/length**2
        C=self.B(xx);C1=self.B.derivative()(xx)/length;C2=self.B.derivative(2)(xx)/length**2
        U=w[:,None]*C;U1=w1[:,None]*C+w[:,None]*C1;U2=w2[:,None]*C+2*w1[:,None]*C1+w[:,None]*C2
        axes,n,j=np.asarray(self.columns).T
        nu=u[:,None]*n;ang=np.where(axes==1,np.sin(nu),np.cos(nu))
        dang=np.where(axes==1,np.cos(nu),-np.sin(nu))*n
        B0=U[:,None,j]*ang[None,:,:];Bq=U1[:,None,j]*ang[None,:,:];Bu=U[:,None,j]*dang[None,:,:]
        selfshape=(len(q),len(u))
        jac=[B0,Bq,Bu,U2[:,None,j]*ang[None,:,:],U1[:,None,j]*dang[None,:,:],-B0*n*n]
        return raw,jac,axes,selfshape


def field(layout,coef):
    raw,B,axis,shape=layout
    ans=[]
    for v,tab in zip(raw,B):
        Y=v.copy()
        for i in range(3):Y[:,:,i]+=np.einsum('qab,b->qa',tab[:,:,axis==i],coef[axis==i])
        ans.append(Y)
    return ans


def geometry(Y):
    X,P,Q,H,T,J=Y;dot=lambda a,b:np.einsum('...i,...i->...',a,b)
    U=np.cross(P,Q);area=np.linalg.norm(U,axis=-1);N=U/np.maximum(area,1e-12)[:,:,None]
    E=dot(P,P);F=dot(P,Q);G=dot(Q,Q);im=np.stack((np.stack((E,F),axis=-1),np.stack((F,G),axis=-1)),axis=-2)
    en=E.mean(axis=1,keepdims=True);gn=G.mean(axis=1,keepdims=True)
    ge=np.stack((E/en-1,G/gn-1,F/np.sqrt(en*gn)),axis=-1)
    L=np.linalg.cholesky(im+1e-14*np.eye(2));C=np.swapaxes(np.linalg.inv(L),-1,-2)
    b0,b1,b2=dot(H,N),dot(T,N),dot(J,N)
    II=np.stack((np.stack((b0,b1),axis=-1),np.stack((b1,b2),axis=-1)),axis=-2)
    kv,ev=np.linalg.eigh(np.swapaxes(C,-1,-2)@II@C)
    radii=C@ev
    spec=(abs(ge[:,:,0]+ge[:,:,1])+np.hypot(ge[:,:,0]-ge[:,:,1],2*ge[:,:,2]))/2
    return ge,kv,radii,im,N,en,gn,spec


def system(layout,coef,cfg,rows=True):
    Y=field(layout,coef);ge,kv,V,I,N,en,gn,spec=geometry(Y)
    K=cfg['working_curvature'];flat=np.abs(kv)
    topB=float(flat.max());topG=float(spec.max());low=float(N[:,:,2].min())
    # The cost includes both full eigenvalue deviation and actual principal bends.
    err=np.r_[ge[:,:,0].ravel(),ge[:,:,1].ravel(),np.sqrt(2.)*ge[:,:,2].ravel()]
    score=np.mean(err**2)+np.mean(np.maximum(flat/K-1,0.)**2)*1.3+np.mean(np.maximum(.08-N[:,:,2],0.)**2)*2
    stats=dict(metric=topG,curvature=topB,min_normal_z=low,cost=float(score))
    if not rows:return stats,Y
    X,P,Q,H,T,J=Y
    _,B,ax,_=layout;_,Dq,Du,Dqq,Dqu,Duu=B
    def component(X):return X[:,:,ax]
    dE=2*component(P)*Dq;dG=2*component(Q)*Du;dF=component(Q)*Dq+component(P)*Du
    de=dE.mean(axis=1,keepdims=True);dg=dG.mean(axis=1,keepdims=True)
    dg0=(dE-(ge[:,:,0,None]+1)*de)/en[:,:,None]
    dg1=(dG-(ge[:,:,1,None]+1)*dg)/gn[:,:,None]
    dg2=dF/np.sqrt(en*gn)[:,:,None]-.5*ge[:,:,2,None]*(de/en[:,:,None]+dg/gn[:,:,None])
    M=np.concatenate([dg0.reshape(-1,len(ax)),dg1.reshape(-1,len(ax)),np.sqrt(2.)*dg2.reshape(-1,len(ax))])
    mats=[M];loads=[err]
    ids=np.argwhere(flat>K)
    if len(ids)>cfg['bend_rows']:
        order=np.argsort(flat[tuple(ids.T)]);ids=ids[order[-cfg['bend_rows']:]]
    if len(ids):
        i,j,k=ids.T;v=V[i,j,:,k];v0,v1=v.T
        Hvv=H[i,j]*v0[:,None]**2+2*T[i,j]*(v0*v1)[:,None]+J[i,j]*v1[:,None]**2
        tang=np.linalg.solve(I[i,j],np.stack((np.sum(P[i,j]*Hvv,axis=1),np.sum(Q[i,j]*Hvv,axis=1)),axis=1)[:,:,None])[:,:,0]
        bs=Dqq[i,j]*v0[:,None]**2+2*Dqu[i,j]*(v0*v1)[:,None]+Duu[i,j]*v1[:,None]**2
        bs-=Dq[i,j]*tang[:,0,None]+Du[i,j]*tang[:,1,None]
        w=P[i,j]*v0[:,None]+Q[i,j]*v1[:,None]
        d=bs*N[i,j][:,ax]-2*kv[i,j,k,None]*w[:,ax]*(v0[:,None]*Dq[i,j]+v1[:,None]*Du[i,j])
        weight=1.4
        mats.append(weight*np.sign(kv[i,j,k])[:,None]*d/K)
        loads.append(weight*(flat[i,j,k]/K-1))
    ids=np.argwhere(N[:,:,2]<.08)
    if len(ids):
        i,j=ids.T
        ez=np.broadcast_to(np.array([0.,0,1.]),N[i,j].shape)
        tang=np.linalg.solve(I[i,j],np.stack((P[i,j,2],Q[i,j,2]),axis=1)[:,:,None])[:,:,0]
        part=N[i,j][:,ax]*(tang[:,0,None]*Dq[i,j]+tang[:,1,None]*Du[i,j])
        mats.append(2*part);loads.append(2*(.08-N[i,j,2]))
    return stats,np.vstack(mats),np.concatenate(loads)


def physical(o,c,grid,phases):
    cfg=o.cfg;nq,na=grid
    q=(np.arange(nq)+.5)/nq;u=(np.arange(na)+.29)*2*np.pi/na
    top=world_rotation(o.tilt,'y');ic=np.array([0,0,cfg['height']])
    inner,ni,outer,no=cap_shapes(cfg,o.tilt,u,max(10,nq//2))
    initial=None;series=[]
    for t in phases:
        Y=field(o.layout(q,u+t),c);ge,k,V,I,N,en,gn,spec=geometry(Y)
        Z=world_rotation(-t,'z');R=Z@top@world_rotation(t,'z')@top.T
        X=np.concatenate((Y[0].reshape(-1,3)@Z.T,(inner-ic)@R.T+ic@Z.T,outer))
        norm=np.concatenate((N.reshape(-1,3)@Z.T,ni@R.T,no))
        if initial is None:initial=X.copy()
        hull=X[ConvexHull(X).vertices];D=float(distance.pdist(hull).max())
        radius=cfg['read_radius']
        tree=cKDTree(X)
        def ordered(sg):
            d,ix=tree.query(X+sg*radius*norm,k=4)
            d[ix==np.arange(len(X))[:,None]]=np.inf
            return float(radius-d.min())
        # The Procrustes residual includes all O(3) and translations, for these common marks.
        p=initial-initial.mean(axis=0);y=X-X.mean(axis=0)
        cov=p.T@y/len(X)
        rms=np.sqrt(max(0.,np.mean(np.sum(p*p+y*y,axis=1))-2*np.linalg.svd(cov,compute_uv=False).sum()))
        series.append(dict(phase=float(t),sample_diameter=D,complete_reference_error=float(spec.max()),
                           annulus_curvature=float(abs(k).max()),normal_balls=[ordered(-1),ordered(1)],
                           marked_rms_lower=float(rms),raw_shift=float(np.max(np.linalg.norm(X-initial,axis=1))),
                           min_horizontal_normal=float(N[:,:,2].min())))
    return series


def run(cfg,out):
    out.mkdir(exist_ok=True,parents=True);data=[]
    def save():(out/'continuation.json').write_text(json.dumps(data,indent=2)+'\n')
    for i,tilt in enumerate(cfg['tilts']):
        o=Annulus(cfg,tilt);c=o.seed(cfg['seed']);q=np.unique(np.r_[(np.arange(cfg['nq'])+.5)/cfg['nq'],
              cfg['edge']+(1-2*cfg['edge'])*np.linspace(0,1,17)])
        u=2*np.pi*np.arange(cfg['na'])/cfg['na'];L=o.layout(q,u)
        item=dict(tilt=tilt,history=[]);data.append(item);save()
        for k in range(cfg['steps']):
            old,M,r=system(L,c,cfg);item['history'].append(dict(base=old));save()
            col=np.maximum(np.linalg.norm(M,axis=0),1.)
            A=M/col;H=A.T@A+cfg['ridge']*np.eye(len(c))
            d=np.linalg.solve(H,-A.T@r)/col
            d/=max(1.,np.max(abs(d))/cfg['max_step'])
            found=None
            for scale in (1.,.5,.25,.125,.0625):
                v,_=system(L,c+scale*d,cfg,rows=False)
                if v['cost']<old['cost']-1.e-12 and v['min_normal_z']>min(old['min_normal_z']-.018,-.02):
                    c+=scale*d;found=dict(scale=scale,actual=v);break
            item['history'][-1]['accepted']=found;save()
            if found is None:break
        item['world']=physical(o,c,cfg['held_grid'],cfg['phases'])
        np.savez_compressed(out/f'tilted-complete-body-{i}.npz',coeff=c,columns=o.columns,work_q=q,work_phi=u)
        save();print('ONE_TRUE_TILTED_ANNULUS_AND_THE_CLOSED_PHASE_FAMILY',json.dumps(item),flush=True)
if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
