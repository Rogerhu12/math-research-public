"""Bipolar Green coordinates and pole-regular Cartesian positions on the complete material sphere."""
from math import factorial
import numpy as np
from numpy.polynomial.legendre import Legendre
from scipy.linalg import cho_factor,cho_solve
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def times(A,B):
    a,ax,ay,axx,axy,ayy=A.T;b,bx,by,bxx,bxy,byy=B.T
    return np.stack((a*b,ax*b+a*bx,ay*b+a*by,axx*b+2*ax*bx+a*bxx,
                     axy*b+ax*by+ay*bx+a*bxy,ayy*b+2*ay*by+a*byy),axis=1)


def chain(Y,f,d,dd):
    v=Y[:,0];a=d(v);b=dd(v);out=a[:,None]*Y
    out[:,0]=f(v);out[:,3]+=b*Y[:,1]**2;out[:,4]+=b*Y[:,1]*Y[:,2];out[:,5]+=b*Y[:,2]**2
    return out


def sphere(theta,p,dt,dtt,poles=None):
    st,ct=np.sin(theta),np.cos(theta);sp,cp=np.sin(p),np.cos(p);z=np.zeros_like(st)
    n=np.stack((st*cp,st*sp,ct),axis=1)
    a=np.stack((ct*cp,ct*sp,-st),axis=1);b=np.stack((-st*sp,st*cp,z),axis=1)
    ab=np.stack((-ct*sp,ct*cp,z),axis=1);bb=np.stack((-st*cp,-st*sp,z),axis=1)
    h=np.stack((n,a*dt[:,None],b,-n*dt[:,None]**2+a*dtt[:,None],ab*dt[:,None],bb),axis=1)
    if poles is not None and np.any(poles):
        i=np.flatnonzero(poles);v=ct[i]*dt[i]
        h[i,0,:2]=0.;h[i,1]=np.stack((v*cp[i],v*sp[i],z[i]),axis=1)
        h[i,2]=np.stack((-v*sp[i],v*cp[i],z[i]),axis=1);h[i,4]=0.
        h[i,3]=np.stack((z[i],z[i],-ct[i]*dt[i]**2),axis=1);h[i,5]=h[i,3]
    return h


def basis(n,degree):
    w=n[:,:,2];e=n[:,:,0]+1j*n[:,:,1];unit=np.zeros(w.shape);unit[:,0]=1.
    powers=[unit]
    for _ in range(degree):powers.append(times(powers[-1],e))
    out=[];labels=[]
    for l in range(degree+1):
        Z=Legendre.basis(l)
        for m in range(l+1):
            P=Z.deriv(m);norm=np.sqrt((2*l+1)*factorial(l-m)/factorial(l+m))
            q=times(chain(w,P,P.deriv(),P.deriv(2)),powers[m])*norm
            out.append(q.real);labels.append((l,m,'cos'))
            if m:out.append(q.imag);labels.append((l,m,'sin'))
    return np.stack(out,axis=-1),labels


def radial(n,S):
    unit=np.zeros(n.shape[:2]);unit[:,0]=1.;w=n[:,:,2];sin2=unit-times(w,w)
    # The two pole gradients vanish in a regular Cartesian chart.
    return np.stack([unit,w]+[times(sin2,S[:,:,i]) for i in range(S.shape[2])],axis=-1)


def frame_fields(n,S,rc,f,v):
    R=radial(n,S)@rc;u=S[:,:,1:]@f;nu=S[:,:,1:]@v
    if np.max(abs(u[:,0]))>35. or np.min(R[:,0])<=0:raise ValueError('invalid finite sphere map or radius')
    ep=chain(u,np.exp,np.exp,np.exp);em=chain(-u,np.exp,np.exp,np.exp)
    ch=(ep+em)/2;sh=(ep-em)/2;w=n[:,:,2];d=ch-times(w,sh)
    if np.min(d[:,0])<=0:raise ArithmeticError('lost stereographic normalization')
    inv=chain(d,lambda x:1/x,lambda x:-1/x**2,lambda x:2/x**3)
    rot=chain(1j*nu,np.exp,np.exp,np.exp)
    xy=times(times(times(n[:,:,0]+1j*n[:,:,1],rot),inv),R)
    zz=times(times(times(w,ch)-sh,inv),R)
    return np.stack((xy.real,xy.imag,zz),axis=-1)


class Elliptic:
    @measured('C_bipolar_whole_sphere_Galerkin_mass_and_two_true_pole_singularities')
    def __init__(self,theta,p,g,weights,degree):
        self.theta=theta;one=np.ones_like(p);self.sphere=sphere(theta,p,one,0*one)
        self.S,_=basis(self.sphere,degree);self.rad=radial(self.sphere,self.S)
        self.s=np.sin(theta);self.W=weights;self.G=g.copy()
        self.G[:,1,:]/=self.s[:,None];self.G[:,:,1]/=self.s[:,None]
        self.grad=self.S[:,1:3,1:].copy();self.grad[:,1]/=self.s[:,None]
        self.B=self.rad[:,0];self.Rg=self.rad[:,1:3].copy();self.Rg[:,1]/=self.s[:,None]
        self.inv=np.linalg.inv(self.G)
        self.ref=np.stack((1/self.s,0*self.s),axis=1)
        self.eye=np.eye(2)[None];self.mass=self.gram(self.B,weights)
        self.circle=cho_factor(np.einsum('nim,n,nik->mk',self.grad,weights,self.grad,optimize=True))
    @staticmethod
    def gram(B,w):return B.T@(w[:,None]*B)
    def solve(self,rc):
        w=self.W;R=self.B@rc;dR=self.Rg@rc;h=self.G-dR[:,:,None]*dR[:,None,:]
        ev=np.linalg.eigvalsh(h)
        if min(float(ev.min()),float(R.min()))<=1e-9:raise ValueError('the sampled radial projection is not positive')
        H=np.linalg.inv(h);area=np.sqrt(ev.prod(axis=1));A=area[:,None,None]*H
        K=np.einsum('nim,n,nik->mk',self.grad,w,A@self.grad,optimize=True)
        rhs=-np.einsum('nim,ni,n->m',self.grad,((A-self.eye)@self.ref[:,:,None])[:,:,0],w)
        K=cho_factor(K);f=cho_solve(K,rhs);du=self.ref+self.grad@f
        flux=(A@du[:,:,None])[:,:,0];dv=np.stack((-flux[:,1],flux[:,0]-1/self.s),axis=1)
        v=cho_solve(self.circle,np.einsum('nim,ni,n->m',self.grad,dv,w))
        u=np.log(np.tan(self.theta/2))+self.S[:,0,1:]@f;z=(H@du[:,:,None])[:,:,0]
        V=np.sum(du*z,axis=1);lam=R**2*V/np.cosh(u)**2
        if np.min(lam)<=1.e-12 or not np.isfinite(lam).all():raise ValueError('sampled Green factor lost rank')
        return dict(f=f,v=v,K=K,H=H,A=A,area=area,du=du,z=z,V=V,R=R,dR=dR,u=u,lam=lam,
                    closure=float(np.sqrt(w@np.sum((self.grad@v-dv)**2,axis=1)/w.sum())))
    def angular(self,state):
        p=self.sphere[:,0];s=np.sqrt(1.-p[:,2]**2);v=self.S[:,0,1:]@state['v']
        co=np.cos(v);si=np.sin(v);se=1/np.cosh(state['u'])
        return np.column_stack((se*(co*p[:,0]-si*p[:,1])/s,se*(si*p[:,0]+co*p[:,1])/s,-np.tanh(state['u'])))
    def variations(self,state,indices):
        h=state;D=self.Rg[:,:,indices];dR=h['dR'];H=h['H']
        dh=-(np.einsum('nik,nj->nijk',D,dR)+np.einsum('ni,njk->nijk',dR,D))
        tr=np.einsum('nij,njik->nk',H,dh)
        A1=.5*h['A'][:,:,:,None]*tr[:,None,None,:]-h['area'][:,None,None,None]*np.einsum('nij,njkm,nkl->nilm',H,dh,H,optimize=True)
        flux=np.einsum('nijk,nj->nik',A1,h['du']);rhs=-np.einsum('nim,nik,n->mk',self.grad,flux,self.W,optimize=True)
        df=cho_solve(h['K'],rhs);du=self.grad@df;z=h['z']
        dV=2*np.einsum('ni,nik->nk',z,du)-np.einsum('ni,nijk,nj->nk',z,dh,z)
        return 2*self.B[:,indices]/h['R'][:,None]-2*np.tanh(h['u'])[:,None]*(self.S[:,0,1:]@df)+dV/h['V'][:,None]
    @measured('C_full_radial_green_variation_Mobius_normalization_and_physical_angle_projection')
    def fit(self,rr,derivative_fraction,reg):
        w=self.W;B=self.B;n=B.shape[1];diag=np.arange(n)/(n-1)
        M=self.mass+reg*w.sum()*np.diag(diag**2)
        rc=np.linalg.solve(M,B.T@(w*rr))
        dR=self.Rg@rc;ratio=np.einsum('ni,nij,nj->n',dR,self.inv,dR)
        factor=min(1.,derivative_fraction/np.sqrt(max(1e-12,float(ratio.max()))))
        center=float(w@(B@rc)/w.sum());rc*=factor;rc[0]+=(1-factor)*center
        h=self.solve(rc);p=self.angular(h);ids=np.arange(min(17,n))
        J=np.column_stack((self.variations(h,ids),-2*p));y=np.log(h['lam'])
        W=w*(.4+np.abs(y)/max(1e-8,np.max(np.abs(y))))
        scale=np.sqrt(np.maximum(np.mean(J**2,axis=0),.0001));A=J/scale
        delta=np.linalg.solve(self.gram(A,W)+.025*W.sum()*np.eye(A.shape[1]),-A.T@(W*y))/scale
        dr=np.zeros_like(rc);dr[ids]=delta[:-3];db=delta[-3:]
        def score(v):return float(np.sqrt(w@(v*v)/w.sum())+.18*np.max(abs(v)))
        best=(score(y),rc,h,np.zeros(3),0.)
        for g in (1.,.45,.18,.065):
            q=rc+g*dr;b=g*db
            try:
                u=self.solve(q);P=self.angular(u);l=np.log(u['lam'])-2*np.log(np.sqrt(1.+b@b)+P@b)
                val=score(l)
                if np.isfinite(val) and val<best[0]:best=(val,q,u,b,g)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
        val,rc,h,b,g=best
        detail=dict(radial_slope_factor=factor,radial_Newton_gain=g,finite_full_factor_score=val,
                    finite_scalar_metric_peak=float(np.max(abs(h['lam']-1.))),angular_residual=h['closure'])
        return rc,h['f'],h['v'],b,detail


def physical(sphere_points,S,rc,f,v,b):
    pos=frame_fields(sphere_points,S,rc,f,v)
    R=radial(sphere_points,S)@rc
    inv=chain(R,lambda y:1/y,lambda y:-1/y**2,lambda y:2/y**3)
    P=np.stack([times(pos[:,:,j],inv) for j in range(3)],axis=-1)
    a=np.sqrt(1.+b@b);j=P@b;den=j.copy();den[:,0]+=a
    invden=chain(den,lambda y:1/y,lambda y:-1/y**2,lambda y:2/y**3)
    out=P+j[:,:,None]*b/(1.+a);out[:,0]+=b
    r=times(R,invden)
    return np.stack([times(out[:,:,i],r) for i in range(3)],axis=-1)
