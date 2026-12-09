"""Full common radial disk positions, including regular apex, exact splice and finite rim."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.interpolate import BPoly
from scipy.linalg import qr
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist
import r940_change_the_whole_positive_darboux_disk_with_higher_boundary_modes_and_shoot_its_actual_material_reflection_trace as donor
import r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere as formal_disk
from r940_price_finite_phases_and_the_seventh_reflection_load_on_the_fifth_order_closed_meridian import Metric


class BoundaryBasis(donor.Basis):
    def __init__(self,a,X,modes,orders):
        super().__init__(a,X,modes,orders)
        out=[];Z=(self.x[:,0]+1j*self.x[:,1])/a
        for n in modes:
            if n<14:continue
            w=Z**n;dw=n/a*Z**(n-1);dd=n*(n-1)/a**2*Z**(n-2)
            self.ids.append((n,-1))
            out.append(np.c_[w.real,dw.real,-dw.imag,dd.real,-dd.imag,-dd.real])
        if out:
            self.F=np.concatenate([self.F,np.stack(out,axis=2)],axis=2)
            self.bdry=np.array([j for j,(n,k) in enumerate(self.ids) if k==-1])


donor.Basis=BoundaryBasis
formal_disk.Basis=BoundaryBasis


class FullPolar(formal_disk.PolarDisk):
    def __init__(self,a,R,orders,j,N):
        super().__init__(a,R,orders,j,N)
        for n in range(14,2*j+1,2):
            ids=np.array([i for i,(m,k) in enumerate(self.b.ids) if m==n and k>=0])
            b=self.b.ids.index((n,-1))
            c=np.zeros(len(self.b.ids));c[b]=1
            ls=self.L[:,ids];scale=np.linalg.norm(ls,axis=0)
            c[ids]=np.linalg.lstsq(ls/scale,-self.L[:,b],rcond=2e-13)[0]/scale
            k,m=self.rim_data(np.stack([self.rawrim[0],self.rim.F@c]))
            self.hom[n]=(c,self.coef(k[1],n,False),self.coef(m[1],n,True))


def formal(cap,q,d,steps):
    a=cap.a;R=2*a*(1-a*a)/cap.B;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    cs=[np.zeros(len(cap.b.ids))];heights=[];res=[];errors=[]
    for j in range(1,cap.order+1):
        c,k,m,err=cap.particular(j,cs);modes=np.arange(2*j,2,-4,dtype=np.int64)
        A=np.zeros((j+1,2*j+1));B=np.zeros_like(A)
        for i in range(1,j+1):
            for l in range(-i,i+1,2):
                A[i,j+l]=np.mean(k[i]*np.cos(2*l*cap.theta))
                B[i,j+l]=-np.mean(m[i]*np.sin(2*l*cap.theta))
        lin=np.array([[cap.hom[n][1],cap.hom[n][2]] for n in modes]).ravel()
        state=formal_disk.transport(np.r_[R,h,A.ravel(),B.ravel(),lin],d,q,steps,j,modes)
        b=-2*state[2+A.size:2+2*A.size].reshape(B.shape)[j]
        H={}
        for i,n in enumerate(modes):
            response=state[2+2*A.size+2*i+1]
            if abs(response)<1e-12:raise ArithmeticError('singular homogeneous boundary control')
            H[int(n)]=float(-b[j+n//2]/response);c+=H[int(n)]*cap.hom[n][0]
        cs.append(c);heights.append(H);errors.append(float(err))
        if j%2:res.append(float(b[j+1]))
    return np.array([state[1]]+res),heights,errors


def polish(cfg):
    a,R=cfg['a'],cfg['R'];q=np.array(cfg['q']);d=np.array(cfg['d'])
    p=FullPolar(a,R,23,7,48)
    def allvalue(x):
        return formal(p,x,d,60)[0]/np.array([1.,1.,10.,500.,30000.])
    e=2e-6;actual=np.eye(len(q))[1:]
    J=np.column_stack([(allvalue(q+e*v)-allvalue(q-e*v))/(2*e) for v in actual])
    ids=np.array(qr(J,pivoting=True,mode='economic')[2][:5])+1
    def reduced(y):
        w=q.copy();w[ids]=y;return allvalue(w)
    fit=least_squares(reduced,q[ids],x_scale='jac',max_nfev=15,gtol=1e-14,xtol=1e-14,ftol=1e-14)
    q[ids]=fit.x
    small=formal(p,q,d,60)
    fine=formal(FullPolar(a,R,28,7,56),q,d,100)
    return q,d,dict(controls=ids.tolist(),loads=small[0].tolist(),check_loads=fine[0].tolist(),
                    fine_heights=fine[1],MA=fine[2],q=q.tolist(),d=d.tolist())


class FiniteShape:
    def __init__(self,profile,N,steps,mmax,order):
        self.p=profile;self.N=N;self.mmax=mmax
        self.th=np.arange(N)*2*np.pi/N
        self.er=np.c_[np.cos(self.th),np.sin(self.th)]
        self.et=np.c_[-np.sin(self.th),np.cos(self.th)]
        self.modes=np.arange(0,mmax+1,2)
        s=(1-np.cos(np.pi*(np.arange(order+8)+.5)/(order+8)))/2
        alpha=(np.arange(mmax+3)+.5)*np.pi/(2*(mmax+3))
        r,t=np.meshgrid(profile.a*np.sqrt(s),alpha,indexing='ij')
        self.polar=BoundaryBasis(profile.a,donor.points(r,t),self.modes,order)
        self.edge=BoundaryBasis(profile.a,profile.a*self.er,self.modes,order)
        r,t=np.meshgrid(profile.a*np.linspace(0,1,2*order+5),(np.arange(mmax+6)+.29)*np.pi/(2*(mmax+6)),indexing='ij')
        self.check=BoundaryBasis(profile.a,donor.points(r,t),self.modes,order)
        self.order=order
        depth=[];met=[]
        # Every true affine-q knot is its own propagation boundary.
        for i in range(len(profile.starts)-1):
            vv=np.linspace(profile.starts[i],profile.starts[i+1],2*steps+1)
            vv=vv if not depth else vv[1:]
            depth.extend(vv);met.extend(profile.at(v) for v in vv)
        self.depth=np.array(depth);self.d=np.diff(self.depth[::2]);self.met=met
        self.freq=1j*np.arange(N//2+1);self.freq[-1]=0
        self.proj=(np.arange(N//2+1)<=mmax)&(np.arange(N//2+1)%2==0)
        self.free=self.modes[2:]

    def derivative(self,x,j=1):
        return np.fft.irfft(np.fft.rfft(x,axis=0)*(self.freq**j).reshape((-1,)+(1,)*(x.ndim-1)),n=self.N,axis=0)

    def truncate(self,x):
        z=np.fft.rfft(x,axis=0);z[~self.proj]=0.
        return np.fft.irfft(z,n=self.N,axis=0)

    def initial(self,t,h,jac):
        b=self.polar;e=self.edge;B=self.p.B
        self.c,_=b.solve(h,t,B)
        jet,H,w,res=self.check.evaluate(self.c,t,B)
        self.ma=float(abs(res).max());self.mu=float(w.min())
        if self.mu<.001 or self.ma>.015:raise ArithmeticError('polar equation leaves real elliptic domain')
        z,H,mu,res=e.evaluate(self.c,t,B)
        s=(2/B*(1-self.p.a**2))**2
        Hmat=H[:,[0,1,1,2]].reshape(-1,2,2);II=-Hmat/(s*np.sqrt(mu))[:,None,None]
        dot=lambda x,mat,y:np.einsum('ni,nij,nj->n',x,mat,y)
        k=dot(self.et,II,self.et);m=dot(self.et,II,self.er)
        if not jac:return np.c_[self.truncate(k),self.truncate(m)]
        z,Hb,_,_=b.evaluate(self.c,t,B)
        L=b.cov(b.F)
        J=B**2/16*(Hb[:,2,None]*L[:,0]+Hb[:,0,None]*L[:,2]-2*Hb[:,1,None]*L[:,1])
        J+=2*np.einsum('ni,nij->nj',z[:,1:3],b.F[:,1:3])/(2/B*b.h[:,None])**2
        dc=np.zeros((len(b.ids),len(h)));dc[b.bdry]=np.eye(len(h))
        sc=np.maximum(np.linalg.norm(J[:,b.free],axis=0),1e-13)
        dc[b.free]=np.linalg.lstsq(J[:,b.free]/sc,-J[:,b.bdry],rcond=2e-13)[0]/sc[:,None]
        E=e.F@dc;MM=e.cov(E)
        ze=e.raw(t,B)+e.F@self.c
        dmu=-2*np.einsum('ni,nij->nj',ze[:,1:3],E[:,1:3])/s
        dm=-MM/(s*np.sqrt(mu))[:,None,None]+H[:,:,None]*dmu[:,None,:]/(2*s*mu**1.5)[:,None,None]
        dm=dm[:,[0,1,1,2]].reshape(self.N,2,2,-1)
        dk=np.einsum('ni,nijc,nj->nc',self.et,dm,self.et)
        ddm=np.einsum('ni,nijc,nj->nc',self.et,dm,self.er)
        return np.c_[self.truncate(k),self.truncate(m),self.truncate(dk),self.truncate(ddm)]

    def rhs(self,Y,metric):
        f,j,K=metric;k=Y[:,0];m=Y[:,1]
        if not np.isfinite(Y).all() or k.min()<.015 or abs(m).max()>6:raise ArithmeticError('mixed propagation domain')
        n=self.truncate((K+m*m)/k)
        base=np.c_[self.derivative(m)/f+j/f*(n-k),self.derivative(n)/f-2*j/f*m]
        if Y.shape[1]==2:return base
        H=(Y.shape[1]-2)//2;dk=Y[:,2:2+H];dm=Y[:,2+H:]
        # Differentiate the projected nonlinear meridional curvature before taking
        # its angular derivative, using the unprojected normal quotient at each node.
        dn=self.truncate((2*m[:,None]*dm-((K+m*m)/k)[:,None]*dk)/k[:,None])
        return np.c_[base,self.derivative(dm)/f+j/f*(dn-dk),self.derivative(dn)/f-2*j/f*dm]

    def integrate(self,t,h,jac=False,save=False):
        y=self.initial(t,h,jac);hist=[]
        for i,dt in enumerate(self.d):
            v=2*i;a=self.rhs(y,self.met[v]);y1=y+dt*a/2
            b=self.rhs(y1,self.met[v+1]);y2=y+dt*b/2
            c=self.rhs(y2,self.met[v+1]);y3=y+dt*c
            g=self.rhs(y3,self.met[v+2])
            if save:hist.append([z[:,:2].copy() for z in (y,y1,y2,y3)])
            y+=dt/6*(a+2*b+2*c+g)
        sin=np.sin(np.outer(self.th,self.modes[1:]))
        modes=2*np.mean(sin*y[:,1,None],axis=0)
        if jac:return modes,2*sin.T@y[:,2+len(h):]/self.N
        return (modes,hist,y) if save else modes

    def fit(self,t,h):
        for j in range(13):
            y,J=self.integrate(t,h,jac=True);norm=np.linalg.norm(y[1:])
            if norm<2e-10:break
            sc=np.maximum(np.linalg.norm(J[1:],axis=0),1e-15)
            move=np.linalg.lstsq(J[1:]/sc,-y[1:],rcond=1e-12)[0]/sc
            move*=min(1.,.03/max(1e-15,abs(move).max()))
            for b in [1.,.5,.25,.125,.0625,.03125]:
                try:new=self.integrate(t,h+b*move)
                except ArithmeticError:continue
                if np.linalg.norm(new[1:])<norm*(1-1e-6):
                    h+=b*move;break
            else:break
        return h
