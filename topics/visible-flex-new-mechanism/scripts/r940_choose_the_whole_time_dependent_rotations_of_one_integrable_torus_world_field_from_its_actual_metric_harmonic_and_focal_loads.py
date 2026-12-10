"""Select the moving orientations of a common physical field from whole-surface measured loads."""
import numpy as np
from finite_cylindrical_world_cones import shape,spectrum
from affine_conformal_rows import Periods
from integrable_rotating_cylinder_world import RotationTable


class FourierField:
    def __init__(self):
        self.waves=np.array([(i,j) for i in range(4) for j in range(-3,4)
            if 0<i*i+j*j<=10 and (i>0 or j>0)],int)
        self.freq=np.repeat(2*np.pi*self.waves,2,axis=0)
        self.phase=np.tile([0.,np.pi/2],len(self.waves))
        self.scale=1/(np.linalg.norm(self.freq,axis=1)*(1+.075*np.sum((self.freq/(2*np.pi))**2,axis=1)))

    def jets(self,q):
        x=q@self.freq.T-self.phase
        co=self.scale*np.cos(x);si=-self.scale*np.sin(x);a,b=self.freq.T
        return np.stack((co,si*a,si*b,-co*a*a,-co*a*b,-co*b*b),axis=1)


def contract(B,W):
    return np.einsum('pim,pia->am',B[:,1:3],W,optimize=True)


def metric_load(W,H,B,w):
    T=W[:,1:3];s,L,U,V=spectrum(T,H)
    R=U@U.swapaxes(-1,-2)-np.eye(2)
    rms=4*w[:,None,None]*(L.swapaxes(-1,-2)@R@U)
    weight=np.exp(45*(s-s.max()));weight/=weight.sum()
    hot=np.zeros_like(rms)
    for k,sign in ((0,-1),(1,1)):
        v=V[:,:,k];v0=(L.swapaxes(-1,-2)@v[:,:,None])[:,:,0]
        w0=np.einsum('pi,pia->pa',v,U)
        hot+=2*sign*weight[:,k,None,None]*v0[:,:,None]*w0[:,None,:]
    return contract(B,rms),contract(B,hot),float(s.max())


def marked_load(W,B,grid,classes,H):
    T=W[:,1:3];n=len(T);P=Periods(T.reshape(*grid,2,3))
    alpha=np.einsum('pij,kj->pki',P.D.reshape(n,2,2),classes)
    inv=P.inverse.reshape(n,2,2)
    vec=np.einsum('pij,pkj->pki',inv,alpha)
    power=(vec*alpha).sum(axis=2)
    en=np.einsum('ki,ij,kj->k',classes,P.H,classes)
    target=np.einsum('ki,ij,kj->k',classes,H,classes)
    residual=np.log(en/target)
    stress=.5*power[:,:,None,None]*inv[:,None]-vec[:,:,:,None]*vec[:,:,None,:]
    world=2*(stress@T[:,None])*P.density.reshape(n,1,1,1)/(n*en[None,:,None,None])
    rows=np.einsum('pim,pkia->kam',B[:,1:3],world,optimize=True)
    return residual,rows


def active_shape_load(W,B,fun,r):
    scores,aux=shape(W,fun,r)
    G,n,k,v,ids,d,length,e=aux
    active=np.argsort(scores.ravel())[-32:];weights=np.exp(75*(scores.ravel()[active]-1))
    out=np.zeros((3,B.shape[2]))
    for row,w in zip(active,weights):
        p,j=divmod(int(row),4);a=j%2;sg=2*a-1;T=W[p,1:3];du=B[p,1:3]
        if j<2:
            u=v[p,:,a];u2=np.array([u[0]**2,2*u[0]*u[1],u[1]**2])
            vv=u2@W[p,3:];lk=np.linalg.solve(G[p],T@vv)
            force=n[p,:,None]*(u2@B[p,3:]-lk@du)-2*k[p,a]*(u@T)[:,None]*(u@du)
        else:
            z=ids[p,a];delta=B[z,0]-B[p,0];dist=d[p,a];m=length[p,a]
            if m<1e-22:continue
            lk=np.linalg.solve(G[p],T@dist)
            force=2*((n[p]-e[p,a]*dist)[:,None]*delta-n[p,:,None]*(lk@du))/m
        out+=w*sg*r*force/len(active)
    return out,float(scores.max())


def proper(A):
    U,s,V=np.linalg.svd(A)
    U[:,:,-1]*=np.linalg.det(U@V)[:,None]
    return U@V


def maximize_pairing(load,times,curvature=.11):
    """Minimize the linearized world loss over one normalized field and a continuous rotation path."""
    n=len(times);wt=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    A=load*wt[:,None,None];C=-A.sum(axis=0);C/=max(1e-14,np.linalg.norm(C))
    R=np.tile(np.eye(3),(n,1,1));adj=curvature*np.linalg.norm(A,axis=(1,2)).mean()
    def value(r,c):
        world=np.einsum('tam,tak,km->',A,r,c,optimize=True)
        smooth=.5*adj*np.sum((r[1:]-r[:-1])**2)
        return float(world),float(world+smooth)
    old=value(R,C);hist=[old]
    for it in range(18):
        M=-A@C.T
        for odd in (0,1):
            ix=np.arange(odd,n,2)
            T=M[ix].copy()
            has_left=ix>0;has_right=ix<n-1
            T[has_left]+=adj*R[ix[has_left]-1];T[has_right]+=adj*R[ix[has_right]+1]
            R[ix]=proper(T)
        cc=-np.einsum('tak,tam->km',R,A,optimize=True)
        nrm=np.linalg.norm(cc)
        if nrm<=1e-12:raise ArithmeticError('zero entire-world rotated load')
        C=cc/nrm;v=value(R,C)
        if v[1]>hist[-1][1]+2e-10:raise ArithmeticError(('orientation descent',it,hist[-1],v))
        hist.append(v)
    C=R[0]@C;R=R@R[0].T
    curve=RotationTable(times,R)
    return C.T,curve,dict(unrotated=old,iterations=hist,last=value(R,C),largest_rotation_step=float(np.linalg.norm(R[1:]-R[:-1],axis=(1,2)).max()))


def audit(B,field,t,q,hq,grid,gq):
    from scipy.special import logsumexp
    weights=np.ones(len(q))/len(q);H=B.oldref.at(q);W=B.jets(t,q);P=field.jets(q)
    s=np.linspace(.35,1.59,len(field.freq)*3).reshape(-1,3)
    s=np.sin(11*s+np.cos(3*s));s/=np.linalg.norm(s)
    Z=P@s;M,A,_=metric_load(W,H,P,weights)
    hh=1e-6
    def metric_value(y):
        e,L,T,v=spectrum(y[:,1:3],H)
        return np.array([weights@np.sum(e*e,axis=1),logsumexp(45*e)/45])
    fd=(metric_value(W+hh*Z)-metric_value(W-hh*Z))/(2*hh)
    expected=np.array([np.sum(K*s.T) for K in (M,A)])
    ep=float(np.max(abs(fd-expected)))
    n=np.arange(8)*np.pi/8;classes=np.stack((np.cos(n),np.sin(n)),axis=1)
    H0=B.oldref.period(grid);Y=B.jets(t,hq);f=field.jets(hq);o,dh=marked_load(Y,f,grid,classes,H0)
    def loge(qv):
        h=Periods(qv[:,1:3].reshape(*grid,2,3)).H
        return np.log(np.einsum('ki,ij,kj->k',classes,h,classes))
    hp=float(np.max(abs((loge(Y+hh*(f@s))-loge(Y-hh*(f@s)))/(2*hh)-np.einsum('kam,ma->k',dh,s))))
    yy=B.jets(t,gq);ph=field.jets(gq);rad=B.g['D']/10;F,base=active_shape_load(yy,ph,B.g['fun'],rad)
    sc,aux=shape(yy,B.g['fun'],rad)
    active=np.argsort(sc.ravel())[-32:]
    def gprice(ys):
        tangent=ys[:,1:3];normal=np.cross(tangent[:,0],tangent[:,1])
        normal/=np.linalg.norm(normal,axis=1)[:,None]
        values=[]
        for row in active:
            pt,j=divmod(int(row),4);k=j%2;sign=2*k-1
            if j<2:
                v=aux[3][pt,:,k];dv=v@tangent[pt]
                second=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])@ys[pt,3:]
                values.append(sign*rad*(second@normal[pt])/(dv@dv))
            else:
                dp=ys[aux[4][pt,k],0]-ys[pt,0]
                values.append(sign*rad*2*(dp@normal[pt])/(dp@dp))
        return np.mean(np.exp(75*(np.asarray(values)-1)))/75
    gfd=(gprice(yy+hh*(ph@s))-gprice(yy-hh*(ph@s)))/(2*hh)
    gp=float(abs(gfd-np.sum(F*s.T)))
    if ep>1e-5 or hp>4e-6 or gp>2e-4*max(1.,abs(gfd)):
        raise ArithmeticError(('global stress finite difference',ep,hp,gp,gfd))
    return dict(metric=ep,marked_energy=hp,focal_and_ball=gp)

def build(B,field,times,q,hq,grid,gq):
    from actual_integrable_bent_cylinder_torus_step import points
    Mt=B.oldref.at(q);w=np.sqrt(np.linalg.det(Mt));w/=w.sum()
    v=np.arange(10)*np.pi/10;cls=np.stack((np.cos(v),np.sin(v)),axis=1);H=B.oldref.period(grid)
    Bm=field.jets(q);Bh=field.jets(hq);Bg=field.jets(gq);rows=[];res=[];hloads=[];severity=[]
    for t in times:
        W=B.jets(t,q);m,hot,p=metric_load(W,Mt,Bm,w)
        h,dh=marked_load(B.jets(t,hq),Bh,grid,cls,H)
        Y=B.jets(t,gq);geo,f=active_shape_load(Y,Bg,B.g['fun'],B.g['D']/10)
        rows.append([m,hot,geo]);res.append(h);hloads.append(dh);severity.append([p,f])
    rows=np.array(rows);res=np.array(res);hloads=np.array(hloads)
    hforce=np.einsum('tk,tkam->tam',2*res/res.shape[1],hloads)
    ranges=res-res.mean(axis=0)
    hforce+=np.einsum('tk,tkam->tam',3*ranges/res.shape[1],hloads)
    # Spectral phases carrying the global peak receive more of the active-eigenvalue load.
    peak=np.array(severity)[:,0];fraction=np.exp(18*(peak-peak.max()))
    arr=np.stack((rows[:,0],rows[:,1]*fraction[:,None,None],hforce,rows[:,2]),axis=1)
    magnitude=np.sqrt((arr*arr).sum(axis=(0,2,3))/len(times))
    arr/=np.maximum(magnitude,1e-10)[None,:,None,None]
    out=[]
    for mixing in [[.36,.61,.75,.20],[.28,.60,1.1,.62],[.25,1.,.37,.36]]:
        cost=np.einsum('j,tjam->tam',mixing,arr)
        c,r,h=maximize_pairing(cost,times);h['mix']=mixing
        e=np.einsum('tam,tak,mk->t',cost,np.stack([r.at(t) for t in times]),c)
        if not np.isfinite(e).all():raise ArithmeticError('nonfinite reconstructed orientation field')
        out.append((c,r,h))
    return out,res,np.asarray(severity),magnitude
