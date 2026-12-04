"""Release true waist radii on a fixed-width cylindrical core grafted to the archived closed shoulder."""
import argparse
import json
from math import comb
from collections import OrderedDict
from types import SimpleNamespace
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.fft import dct
from scipy.integrate import simpson
from scipy.interpolate import BSpline
from scipy.linalg import qr
from scipy.sparse.linalg import splu

import c9e73f4a_hamiltonian_world as ham
from bbc97128_conformal_radial import Graph
from bbc97128_federer_radial import screen
from bbc97128_polar_conformal import Polar
from c9e73f4a_conformal_exchange import Model, emit, geometry, transfer

SLOTS=ham.SLOTS


def prod(a,b,slot):
    i,j=slot
    return sum(comb(i,p)*comb(j,q)*a[p,q]*b[i-p,j-q]
               for p in range(i+1) for q in range(j+1))


def taper(t,edge,end):
    q=np.clip((t-edge)/(end-edge),0.,1.)
    coeff=[1.,0.,0.,-10.,15.,-6.]
    vals={}
    for i,j in SLOTS:
        v=np.polynomial.polynomial.polyval(q,np.polynomial.polynomial.polyder(coeff,i))/(end-edge)**i
        if i:v=np.where((t>edge)&(t<end),v,0.)
        vals[i,j]=v[:,None] if j==0 else np.zeros((len(t),1))
    return vals


def reciprocal_radius(jets,a,b):
    w={s:jets[s][1]/b+1j*jets[s][2]/a for s in SLOTS}
    q={s:prod(w,{k:x.conjugate() for k,x in w.items()},s).real for s in SLOTS}
    v=q[0,0]
    if np.min(v)<=1e-12:raise ArithmeticError('polar radius collapsed in body collar')
    out={(0,0):v**-.5}
    for k in [(1,0),(0,1)]:out[k]=-.5*q[k]*v**-1.5
    for k,l in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
        s=tuple(x+y for x,y in zip(k,l))
        out[s]=.75*v**-2.5*q[k]*q[l]-.5*v**-1.5*q[s]
    return out


class EllipseCore:
    def __init__(self,old,core,close,outer,mobile):
        self.old,self.core,self.close,self.outer=old,core,close,outer
        self.orders=2*np.arange(mobile)
        waist=old.at([0.],np.array([0.,np.pi/2]))[:,0]
        self.a,self.b=abs(waist[2,0]),abs(waist[1,1])
        self.conformal_breaks=np.unique(np.r_[old.conformal_breaks,core,close,outer])
        if outer>=1-old.endcap.width/old.l:
            raise ValueError('projected ellipse must end before the rolled-cap lift')
        self.cache=None

    def __getattr__(self,k):return getattr(self.old,k)

    def data(self,t,u):
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        if self.cache is not None and np.array_equal(t,self.cache[0]) and np.array_equal(u,self.cache[1]):
            return self.cache[2:]
        old=dict(zip(SLOTS,self.old.world_jets(t,u)))
        zero=np.zeros((len(t),len(u)))
        angle_cols={s:np.zeros(zero.shape+(len(self.orders),)) for s in SLOTS}
        new={s:q.copy() for s,q in old.items()}
        sl=t<self.outer
        if sl.any():
            tt=t[sl]
            X={s:q[:,sl] for s,q in old.items()}
            edge=dict(zip(SLOTS,self.old.world_jets(np.array([0.]),u)))
            current=reciprocal_radius(X,self.a,self.b)
            waist=reciprocal_radius(edge,self.a,self.b)
            waist={s:(q if s[0]==0 else 0.) for s,q in waist.items()}
            waist[0,0]=waist[0,0]-1.
            outer=taper(tt,self.core,self.outer)
            inner=taper(tt,self.core,self.close)
            drift={s:prod(outer,waist,s) for s in SLOTS}
            drift[0,0]+=1.
            delta={s:current[s]-drift[s] for s in SLOTS}
            scale={s:drift[s]+prod(inner,delta,s) for s in SLOTS}
            for s in SLOTS:new[s][1:,sl]=prod(scale,{k:q[1:] for k,q in X.items()},s)
            z={s:q[2]-1j*q[1] for s,q in X.items()}
            W=z[0,0]
            phase={(0,0):np.angle(W)}
            for s in [(1,0),(0,1)]:phase[s]=(z[s]/W).imag
            for k,l in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
                s=tuple(x+y for x,y in zip(k,l))
                phase[s]=(z[s]/W-z[k]*z[l]/W**2).imag
            k=self.orders
            co=np.cos(phase[0,0][...,None]*k)
            first=-k*np.sin(phase[0,0][...,None]*k)
            trig={(0,0):co}
            for s in [(1,0),(0,1)]:trig[s]=first*phase[s][...,None]
            for i,j in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
                s=tuple(x+y for x,y in zip(i,j))
                trig[s]=first*phase[s][...,None]-k*k*co*(phase[i]*phase[j])[...,None]
            cut={s:q[...,None] for s,q in outer.items()}
            for s in SLOTS:angle_cols[s][sl]=prod(cut,trig,s)
        self.cache=(t.copy(),u.copy(),old,new,angle_cols)
        return old,new,angle_cols

    def at(self,t,u,a=0,b=0):
        return self.data(t,u)[1][a,b].copy()


class Mobile(Graph):
    def __init__(self,core,modes,z=None):
        super().__init__(core,modes,inner=core.conformal_breaks,free_cardinal=True)
        self.kept=np.where((self.sp.t[:-4]>=core.core)&(np.arange(len(self.sp.t)-4)<len(self.sp.t)-7))[0]
        self.nb=len(core.orders)
        self.dim=len(self.kept)*(modes+1)+self.nb
        self.z=np.zeros(self.dim) if z is None else np.asarray(z)
        if self.z.shape!=(self.dim,):raise ValueError('wrong mobile-waist coefficient count')

    def at(self,t,u,a=0,b=0):
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        step=max(1,4500//len(u))
        if len(t)>step:
            return np.concatenate([super(Mobile,self).at(t[i:i+step],u,a,b) for i in range(0,len(t),step)],axis=1)
        return super().at(t,u,a,b)

    def design(self,t,u,a,b):
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        B=self.sp(t,a)[:,self.kept]
        k=self.kk
        ang=k**b*np.cos(k*u[:,None]+b*np.pi/2)
        shoulder=(B[:,None,:,None]*ang[None,:,None,:]).reshape(len(t),len(u),-1)
        return np.concatenate((shoulder,self.base.data(t,u)[2][a,b]),axis=2)


def radius(g,n):
    x,w=np.polynomial.legendre.leggauss(n)
    phi=(x+1)*np.pi/4
    s,c=np.sin(phi),np.cos(phi)
    a,b=g.base.a,g.base.b
    R=(s*s/b**2+c*c/a**2)**-.5
    Rp=-R**3*s*c*(1/b**2-1/a**2)
    k=g.base.orders
    B=np.cos(phi[:,None]*k);Bp=-k*np.sin(phi[:,None]*k)
    Y=R[:,None]*B;Yp=Rp[:,None]*B+R[:,None]*Bp
    beta=g.z[-g.nb:]
    val=R+Y@beta;der=Rp+Yp@beta
    speed=np.hypot(val,der)
    return .5*w@speed, .5*w@((val[:,None]*Y+der[:,None]*Yp)/speed[:,None])


class CoreStream:
    def __init__(self,g,modes,factor=2):
        self.g,self.L,self.rho=g,g.l,g.rho
        self.k=2*np.arange(1,modes+1)
        self.radius,self.dr=radius(g,128)
        low,_=radius(g,64)
        self.length_check=float(abs(low-self.radius))
        if self.length_check>2e-9:raise ArithmeticError('mobile waist arclength quadrature failed')
        self.breaks=np.unique(np.r_[0.,np.linspace(0,1,g.j*factor+1),g.conformal_breaks,
                                    1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),1.])
        self.breaks=self.breaks[np.r_[True,np.diff(self.breaks)>1e-11]]
        inside=self.breaks[self.breaks>=g.base.core]
        self.edge=inside[0]
        knots=np.r_[np.full(4,self.edge),inside,np.ones(4)]
        B=BSpline(knots,np.eye(len(knots)-5),4)
        def basis(angular):
            rows=[B(self.edge,i) for i in range(3)]+[B(1.,1),B(1.,2)]
            if angular:rows.append(B(1.))
            A=np.array(rows);A/=abs(A).max(axis=1)[:,None]
            ix=qr(A,mode='economic',pivoting=True)[2][:len(A)]
            other=np.setdiff1d(np.arange(A.shape[1]),ix)
            T=np.eye(A.shape[1])[:,other]
            T[ix]=-np.linalg.solve(A[:,ix],A[:,other])
            return BSpline(knots,T,4)
        self.mean,self.angle=basis(False),basis(True)
        self.n=self.mean.c.shape[1]+self.angle.c.shape[1]*len(self.k)
        self.cache=None

    def hard(self,t,u):
        if self.cache is not None and np.array_equal(t,self.cache[0]) and np.array_equal(u,self.cache[1]):
            return self.cache[2:]
        old,_,low=self.g.base.data(t,u)
        x={s:q[0] for s,q in old.items()}
        xcol={s:q[...,None] for s,q in x.items()}
        dx={s:prod(xcol,low,s) for s in SLOTS}
        beta=self.g.z[-self.g.nb:]
        xb={s:x[s]+dx[s]@beta for s in SLOTS}
        dt,taper_end=self.g.base.core,self.g.base.close
        cut=taper(t,dt,taper_end)
        cap={}
        p=[0.,self.L*self.rho+.5*self.L**2,0.,-self.L**2/6]
        for i,j in SLOTS:
            cap[i,j]=np.polynomial.polynomial.polyval(t,np.polynomial.polynomial.polyder(p,i))[:,None] if j==0 else 0.
        fromcap={s:self.radius*xb[s]-cap[s] for s in SLOTS}
        hard={s:cap[s]+prod(cut,fromcap,s) for s in SLOTS}
        dc={s:q[...,None] for s,q in cut.items()}
        dstream={s:self.dr*xb[s][...,None]+self.radius*dx[s] for s in SLOTS}
        dstream={s:prod(dc,dstream,s) for s in SLOTS}
        self.cache=(t.copy(),u.copy(),hard,dstream)
        return hard,dstream

    def radial(self,basis,t,a):
        return basis(np.maximum(t,self.edge),a)*(t>=self.edge)[:,None]

    def field(self,t,u,a,b):
        hard=self.hard(t,u)[0][a,b]
        B=self.radial(self.angle,t,a)
        ang=self.k**b*np.cos(u[:,None]*self.k+b*np.pi/2)
        vec=(B[:,None,:,None]*ang[None,:,None,:]).reshape(len(t),len(u),-1)
        mean=self.radial(self.mean,t,a)[:,None,:]*np.ones((1,len(u),1))*(b==0)
        return np.concatenate((hard[:,:,None],mean,vec),axis=2)

    def value(self,t,u,a,b,coeff):
        m=self.mean.c.shape[1]
        hard=self.hard(t,u)[0][a,b]
        mean=(self.radial(self.mean,t,a)@coeff[1:m+1])[:,None]*(b==0)
        amp=self.radial(self.angle,t,a)@coeff[m+1:].reshape(-1,len(self.k))
        angular=self.k**b*np.cos(u[:,None]*self.k+b*np.pi/2)
        return hard+mean+amp@angular.T


def fit(g,space,nang,grad=False):
    t,u,weight=ham.stations(space,nang)
    rows,weights=[],[]
    for i in range(0,len(t),4):
        tt=t[i:i+4];conn=ham.connection(g.world_jets(tt,u))
        fields=[space.field(tt,u,*s) for s in SLOTS[1:]]
        rows.append(sparse.csr_matrix(ham.strain(conn,fields).reshape(-1,space.n+1)))
        weights.append(np.repeat(np.sqrt(conn[3]*weight[i:i+4]).ravel(),2))
    A=sparse.vstack(rows,format='csr');w=np.concatenate(weights)
    B=A.multiply(w[:,None]).tocsc()
    rhs=-B[:,0].toarray().ravel();B=B[:,1:]
    scale=np.sqrt(np.asarray(B.power(2).sum(axis=0)).ravel())
    if min(scale)<=1e-14:raise ArithmeticError('unsupported exterior stream control')
    C=B@sparse.diags(1/scale)
    fac=splu((C.T@C+1e-13*sparse.eye(space.n)).tocsc())
    c=np.r_[1.,fac.solve(np.asarray(C.T@rhs))/scale]
    r=(A@c).reshape(len(t),len(u),2)
    if not grad:return c,r,None
    J=[]
    for i in range(0,len(t),4):
        tt=t[i:i+4];hf=[space.value(tt,u,*s,c) for s in SLOTS[1:]]
        jac=ham.shape_strain(g,tt,u,hf)
        hard=space.hard(tt,u)[1]
        jac[...,-g.nb:]+=ham.strain(ham.connection(g.world_jets(tt,u)),[hard[s] for s in SLOTS[1:]])
        J.append(jac.reshape(-1,g.dim))
    J=np.concatenate(J)
    da=-fac.solve(np.asarray(C.T@(w[:,None]*J)))/scale[:,None]
    return c,r,(J+A[:,1:]@da).reshape(len(t),len(u),2,g.dim)


def transform(values):
    n,m=np.array(values.shape[:2])-1
    co=dct(dct(values,type=1,axis=0),type=1,axis=1)/(n*m)
    co[[0,-1]]*=.5;co[:,[0,-1]]*=.5
    return co


def lower_tile(values):
    # After replacing the affine radial coordinate by cos(psi), each tensor
    # Chebyshev/Fourier term is an ordinary cosine in psi and in 2u. The
    # global derivative bounds below control the spaces between all nodes.
    n,m=np.array(values.shape[:2])-1
    co=transform(values)
    ab=abs(co)
    radial=np.einsum('i,ijc->c',np.arange(n+1),ab)
    angle=np.einsum('j,ijc->c',np.arange(m+1),ab)
    return (values.min(axis=(0,1))-np.pi*radial/(2*n)-np.pi*angle/(2*m)
            -2e-10*np.maximum(1.,ab.sum(axis=(0,1))))


def core_chart(core):
    edges=np.unique(np.r_[0.,core.core,np.arange(core.j+1)/core.j,core.old.conformal_breaks])
    edges=edges[edges<=core.core]
    cap=core.old.k+2*core.old.modes
    n,m=32,max(128,2*cap)
    u=np.linspace(0.,np.pi/2,m+1)
    def two(tt):
        X,S,V,*_=core.old.world_jets(tt,u)
        W=X[2]-1j*X[1];U=(W.conj()*(V[2]-1j*V[1])).imag
        T=(W.conj()*(S[2]-1j*S[1])).imag
        return np.stack([U,S[0]*U-V[0]*T],axis=-1)
    low=np.full(2,np.inf)
    for l,r in zip(edges[:-1],edges[1:]):
        t=(l+r)/2+(r-l)*np.cos(np.pi*np.arange(n+1)/n)/2
        values=np.concatenate([two(t[i:i+4]) for i in range(0,len(t),4)])
        low=np.minimum(low,lower_tile(values))
    x=core.old.at([core.core],u)[0,0]
    co=dct(x,type=1)/m;co[[0,-1]]*=.5
    margin=np.pi/(2*m)*(abs(co)@np.arange(m+1))+2e-10*abs(co).sum()
    minx=float(x.min()-margin);maxx=float(x.max()+margin)
    if min(*low,minx)<=0:
        raise ArithmeticError('the proposed full physical core failed its native chart bound')
    return dict(U_lower_estimate=float(low[0]),J_numerator_lower_estimate=float(low[1]),
                incoming_face_x_lower_estimate=minx,incoming_face_x_upper_estimate=maxx,common_axial_half_width=.8*minx,
                radial_degree_upper=17,angular_degree_upper=3*cap)


def guard(space,c):
    # Only in the frozen-source unrolled region does the explicit polar phase enter h.
    # cos(2m phi) is rational in the native finite trig jets with denominator |p|^(2m).
    # Multiplication by |p|^(2m+2) clears h_t; all denominators are positive there.
    g=space.g;M=g.nb-1;cap=g.base.old.k;old=g.base.old.base
    bounds=[]
    for left,right in zip(space.breaks[:-1],space.breaks[1:]):
        polar=right<=g.base.close+1e-12
        n=max(48,6*(M+1)+20) if polar else 12
        m=max(160,cap*(M+1)+(cap+2*g.base.old.modes)//2+12) if polar else max(32,len(space.k)+8)
        u=np.linspace(0.,np.pi/2,m+1)
        t=(left+right)/2+(right-left)*np.cos(np.pi*np.arange(n+1)/n)/2
        numer=[];denmax=1.
        for i in range(0,len(t),4):
            tt=t[i:i+4];val=space.value(tt,u,1,0,c)
            if polar:
                X=old.at(tt,u)
                den=(X[1]**2+X[2]**2)**(M+1)
                numer.append(np.stack((val*den,-den),axis=-1))
            else:numer.append(val[...,None])
        b=lower_tile(np.concatenate(numer))
        if polar:denmax=-float(b[1])
        bounds.append(float(b[0]/denmax) if b[0]>0 else float(b[0]))
    return min(bounds)


def clock(g,space,c,r,dense=False):
    t,u,_=ham.stations(space,33 if not dense else 69,dense)
    mins=[]
    for i in range(0,len(t),6):
        mins.append(float(np.min(space.value(t[i:i+6],u,1,0,c))))
    w=np.linspace(0.,np.pi/2,257)
    X,S,V,*_=g.world_jets(np.array([0.]),w)
    area=np.linalg.norm(np.cross(V,S,axis=0),axis=0)[0]
    ht=space.value(np.array([0.]),w,1,0,c)[0]
    T=float(simpson(area/ht,x=w))
    amp=np.linalg.norm(r,axis=2)
    return dict(peak=float(amp.max()),rms=float(np.sqrt(np.mean(amp**2))),quarter_time=T,
                sampled_exponent=2*T*float(amp.max()),min_native_ht_sample=min(mins),
                waist_length_quadrature_discrepancy=space.length_check)


def score(m,h):
    return (m['sampled_exponent']+.3*m['rms']+.085*max(0.,h['kD']-10.)
            +1.5*max(0.,-h.get('phi_normalized_min',0.))
            +.5*max(0.,.200001-h['delta_over_D'])
            +10.*max(0.,1e-6-m['min_native_ht_sample']))


def differential_check(g,make,space,c):
    t=np.array([.3*g.base.core,.7*g.base.core,.5*(g.base.core+g.base.close),.32,.68])
    u=np.array([.19,.72,1.27])
    fields=[space.value(t,u,*s,c) for s in SLOTS[1:]]
    d=ham.shape_strain(g,t,u,fields)
    moved=space.hard(t,u)[1]
    d[...,-g.nb:]+=ham.strain(ham.connection(g.world_jets(t,u)),[moved[s] for s in SLOTS[1:]])
    vec=np.random.default_rng(89417).normal(size=g.dim);vec/=abs(vec).max()
    def rr(z):
        obj=make(z);sp=CoreStream(obj,len(space.k))
        f=[sp.value(t,u,*s,c) for s in SLOTS[1:]]
        return ham.strain(ham.connection(obj.world_jets(t,u)),f),sp.radius
    for eps in (2e-7,6e-8):
        hi,hr=rr(g.z+eps*vec);lo,lr=rr(g.z-eps*vec)
        fd=(hi-lo)/(2*eps)
        err=float(np.linalg.norm(fd-d@vec)/max(1.,np.linalg.norm(fd)))
        re=abs(float((hr-lr)/(2*eps)-space.dr@vec[-g.nb:]))
        emit('moving_waist_and_calibrated_stream_direction',eps=eps,relative=err,radius_error=re)
        if err>3e-5 or re>1e-6:raise ArithmeticError('actual mobile clock derivative failed')


class Budget(Model):
    def __init__(self,g,r,J,geo,trust,target):
        super().__init__(g,r,J,geo,trust,target)
        # Sum of absolute amplitudes bounds every alpha(phi) and the same
        # positive physical cylinder width persists at every allowed design.
        # A thick target at the final embedding permits infeasible design iterates.
        # An affine rescaling of each sampled signed constraint raises its common
        # lower bound without altering the joint diameter derivative in Model.
        self.physical_phi_min=float(self.phi.min())
        improvement=min(.035,.24*max(0.,-self.physical_phi_min))
        self.chord_floor=min(0.,self.physical_phi_min+improvement)
        self.phi=(self.phi-self.chord_floor)/(1.-self.chord_floor)
        self.dphi/=1.-self.chord_floor
        from itertools import product
        for signs in product((-1.,1.),repeat=g.nb):
            row=np.r_[np.zeros(g.dim-g.nb),signs]
            self.add(row,0.,.2-row@g.z)


def flow(g,space,c,T):
    def fields(state):
        t,u=np.array([np.clip(state[0],0.,1.)]),np.array([state[1]])
        jets=g.world_jets(t,u);E,F,G,area,Gamma=ham.connection(jets)
        ht,hu,htt,htu,huu=[space.value(t,u,*s,c).item() for s in SLOTS[1:]]
        v=np.array([-hu,ht])/area.item()
        dl=np.array([Gamma[0][0].item()+Gamma[1][1].item(),Gamma[1][0].item()+Gamma[2][1].item()])
        dv=np.array([[-htu,-huu],[htt,htu]])/area.item()-np.outer(v,dl)
        return v,dv,np.array([[E.item(),F.item()],[F.item(),G.item()]])
    peak=0.
    for t in (0.,g.base.core/2,.16,.42,.81):
        for u in (0.,.47,1.21):
            st=np.r_[t,u,np.eye(2).ravel()]
            _,_,G=fields(st);L=np.linalg.inv(np.linalg.cholesky(G))
            def rhs(_,y):
                v,dv,_=fields(y)
                return np.r_[v,(dv@y[2:].reshape(2,2)).ravel()]
            sol=ham.solve_ivp(rhs,(0.,T),st,method='DOP853',rtol=4e-8,atol=1e-9,t_eval=np.linspace(0.,T,7))
            if not sol.success:return dict(status=sol.message)
            for v in sol.y.T:
                Q=v[2:].reshape(2,2)
                _,_,GT=fields(v)
                peak=max(peak,float(abs(np.linalg.eigvalsh(L@(Q.T@GT@Q-G)@L.T)).max()))
    return dict(status='integrated',sites=15,phases=7,relative_Gram_peak=peak)


class PairSource:
    """The two archived Fourier splines, evaluated at paired rather than Cartesian stations."""
    def __init__(self,old):
        self.raw=old.base
        k=old.modes
        c=np.zeros((len(old.sp.t)-4,k+1))
        n=old.na*(k+1);c[2:-3]=old.z[:n].reshape(old.na,k+1)
        e=old.z[n:n+k-1]
        c[:2,:k-1]+=e;c[:2,2:]-=e
        if old.free_cardinal:c[:2,:2]+=old.z[-2:]
        self.rad=BSpline(old.sp.t,c,3)
        self.rawk=np.arange(old.k+1);self.k=old.kk

    def fields(self,t,u):
        # The retained transfer only uses cells before the exact rolled-cap lift.
        raw={};rad={}
        for a in (0,1,2):
            rc=self.raw.sp(t,a);fc=self.rad(t,a)
            for b in range(3-a):
                k=self.rawk;th=u[:,None]*k+b*np.pi/2
                co=np.cos(th)*k**b;si=np.sin(th)*k**b
                raw[a,b]=np.array([np.sum(rc[:,j]*(si if j==1 else co),axis=1) for j in range(3)])
                rad[a,b]=np.sum(fc*np.cos(u[:,None]*self.k+b*np.pi/2)*self.k**b,axis=1)
        rad[0,0]+=1.
        return {s:prod(rad,raw,s) for s in SLOTS}

    def charts(self,t,u):
        jets=self.fields(t,u)
        x={s:a[0] for s,a in jets.items()}
        z={s:a[2]-1j*a[1] for s,a in jets.items()}
        Z=z[0,0];rho=abs(Z)
        r={(0,0):rho};a={(0,0):np.angle(Z)}
        for s in ((1,0),(0,1)):
            d=z[s]/Z;r[s]=rho*d.real;a[s]=d.imag
        for i,j in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
            s=tuple(i0+j0 for i0,j0 in zip(i,j))
            r[s]=((Z.conj()*z[s]+z[i].conj()*z[j]).real-r[i]*r[j])/rho
            a[s]=(z[s]/Z-z[i]*z[j]/Z**2).imag
        return x,a,r

    def inverse(self,xx,phi,t,u,limit):
        t=t.copy();u=u.copy()
        for attempt in range(14):
            x,a,r=self.charts(t,u)
            err=x[0,0]-xx
            ang=np.arctan2(np.sin(a[0,0]-phi),np.cos(a[0,0]-phi))
            if max(abs(err).max(),abs(ang).max())<3e-13:break
            det=x[1,0]*a[0,1]-x[0,1]*a[1,0]
            if det.min()<=0:raise ArithmeticError('physical shoulder inverse reached a folded native chart')
            dt=(err*a[0,1]-ang*x[0,1])/det
            du=(ang*x[1,0]-err*a[1,0])/det
            t=np.clip(t-dt,0.,limit);u-=du
        else:raise ArithmeticError('actual physical shoulder inversion did not converge')
        def gradient(q):return np.stack([q[1,0],q[0,1]],axis=1)
        def hessian(q):return np.stack((q[2,0],q[1,1],q[1,1],q[0,2]),axis=1).reshape(-1,2,2)
        frame=np.stack((gradient(x),gradient(a)),axis=1)
        inverse=np.linalg.inv(frame)
        grad=np.einsum('ni,nij->nj',gradient(r),inverse)
        hess=hessian(r)-grad[:,0,None,None]*hessian(x)-grad[:,1,None,None]*hessian(a)
        hess=inverse.transpose(0,2,1)@hess@inverse
        return r[0,0],grad,hess


def composition(profile,x):
    v,d,dd=profile
    out={(0,0):v}
    for s in ((1,0),(0,1)):out[s]=d*x[s]
    for i,j in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
        s=tuple(a+b for a,b in zip(i,j));out[s]=dd*x[i]*x[j]+d*x[s]
    return out


def carried(field,x,angle):
    val,grad,H=field;out={(0,0):val}
    for s in ((1,0),(0,1)):out[s]=grad[:,0]*x[s]+grad[:,1]*angle[s]
    for i,j in [((1,0),(1,0)),((1,0),(0,1)),((0,1),(0,1))]:
        s=tuple(a+b for a,b in zip(i,j))
        out[s]=(grad[:,0]*x[s]+grad[:,1]*angle[s]+H[:,0,0]*x[i]*x[j]
                +H[:,0,1]*(x[i]*angle[j]+angle[i]*x[j])+H[:,1,1]*angle[i]*angle[j])
    return out


def division(f,g):
    out={}
    for i,j in SLOTS:
        result=f[i,j].copy()
        for p in range(i+1):
            for q in range(j+1):
                if p+q:result-=comb(i,p)*comb(j,q)*g[p,q]*out[i-p,j-q]
        out[i,j]=result/g[0,0]
    return out


def smoother(x,left,right):
    v=np.clip((x-left)/(right-left),0.,1.)
    coeff=[0.,0.,0.,10.,-15.,6.]
    poly=np.polynomial.polynomial
    return [poly.polyval(v,poly.polyder(coeff,k))/(right-left)**k for k in range(3)]


class CarriedCore(EllipseCore):
    def __init__(self,old,core,close,outer,mobile,flat=.068,ramp=.035,return_x=.8):
        super().__init__(old,core,close,outer,mobile)
        self.pair=PairSource(old);self.flat=flat;self.ramp=ramp;self.return_x=return_x
        self.return_fraction=.20
        self.memo=OrderedDict();self.memo_bytes=0
        self.carried_cache=None
        if not 0<flat<flat+ramp<return_x:raise ValueError('invalid physical return interval')

    def advance(self,x):
        flat,ell,end=self.flat,self.ramp,self.return_x
        d=flat+.5*ell
        z=np.clip((x-flat)/ell,0.,1.)
        s0,s1,_=smoother(x,flat,flat+ell)
        start=flat+ell
        width=self.return_fraction*(end-start)
        def primitive(y):
            v=np.clip(y/width,0.,1.)
            return width*(2.5*v**4-3*v**5+v**6)+np.maximum(0.,y-width)
        a,a1,_=smoother(x,start,start+width)
        b,b1,_=smoother(x,end-width,end)
        k=d/(end-start-width)
        shift=k*(primitive(x-start)-primitive(x-end+width))
        integral=ell*(2.5*z**4-3*z**5+z**6)
        hi=x>=start
        val=np.where(hi,x-d+shift,integral)
        slope=np.where(hi,1.+k*(a-b),s0)
        acc=np.where(hi,k*(a1-b1),s1)
        return val,slope,acc

    def data(self,t,u):
        t,u=np.atleast_1d(t),np.atleast_1d(u)
        if self.carried_cache is not None and np.array_equal(t,self.carried_cache[0]) and np.array_equal(u,self.carried_cache[1]):
            return self.carried_cache[2:]
        key=(t.tobytes(),u.tobytes())
        hit=self.memo.pop(key,None)
        if hit is not None:
            self.memo[key]=hit
            self.carried_cache=(t.copy(),u.copy(),*hit[1])
            return hit[1]
        old,_,angle_cols=super().data(t,u)
        world={s:q.copy() for s,q in old.items()}
        T,U=np.meshgrid(t,u,indexing='ij')
        active=(T<self.outer)&(old[0,0][0]<self.return_x)
        if np.any(active):
            tt,uu=T[active],U[active]
            x,angle,r=self.pair.charts(tt,uu)
            Q=composition(self.advance(x[0,0]),x)
            phi=angle[0,0]
            init=np.divide(tt*Q[0,0],x[0,0],out=np.zeros_like(tt),where=x[0,0]>1e-11)
            moved=self.pair.inverse(Q[0,0],phi,init,uu,self.outer)
            zero=self.pair.inverse(np.zeros_like(tt),phi,np.zeros_like(tt),uu,self.outer)
            R=carried(moved,Q,angle)
            # Endpoint radius is an actual ellipse minus the actual original waist at the same physical azimuth.
            ss,cc=np.sin(phi),np.cos(phi);d=1/self.b**2-1/self.a**2
            e=(ss**2/self.b**2+cc**2/self.a**2)**-.5
            ep=-e**3*ss*cc*d
            epp=3*e**5*(ss*cc*d)**2-e**3*(cc*cc-ss*ss)*d
            delta=composition((e-zero[0],ep-zero[1][:,1],epp-zero[2][:,1,1]),angle)
            c,c1,c2=smoother(x[0,0],self.flat,self.return_x)
            cut=composition((1-c,-c1,-c2),x)
            desired={s:v+prod(cut,delta,s) for s,v in R.items()}
            scale=division(desired,r)
            orig={s:q[1:,active] for s,q in old.items()}
            for s in SLOTS:world[s][1:,active]=prod(scale,orig,s)
        result=(old,world,angle_cols)
        self.carried_cache=(t.copy(),u.copy(),*result)
        size=sum(v.nbytes for collection in result for v in collection.values())+len(key[0])+len(key[1])
        if size<=48*1024**2:
            self.memo[key]=(size,result)
            self.memo_bytes+=size
            while self.memo_bytes>48*1024**2:
                _,evicted=self.memo.popitem(last=False)
                self.memo_bytes-=evicted[0]
        return result


def check_transport(g):
    t=np.array([.0141,.0793,.1173,.2371,.3313,.4111,.503]);u=np.array([.22,1.03,.68,.97,.31,1.29,.87])
    src=g.pair.fields(t,u)
    err=max(float(abs(src[s]-np.diagonal(g.old.at(t,u,*s),axis1=1,axis2=2)).max()) for s in SLOTS)
    if err>3e-10:raise ArithmeticError('paired physical source jets differ from archive')
    errors=[]
    for tt,uu in zip(t,u):
        for (a,b),(i,j) in [((1,0),(1,0)),((0,1),(1,0)),((0,1),(0,1))]:
            eps=2e-7
            fd=(g.at([tt+eps*i],[uu+eps*j],a,b)-g.at([tt-eps*i],[uu-eps*j],a,b))/(2*eps)
            jet=g.at([tt],[uu],a+i,b+j)
            errors.append(float(np.linalg.norm(fd-jet)/max(1.,np.linalg.norm(jet))))
    emit('physical_transport_spatial_derivatives',archive_six_jet_max=err,maximum_relative=max(errors))
    if max(errors)>1.e-4:raise ArithmeticError('transported shape spatial second derivative failed')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source');ap.add_argument('warm');ap.add_argument('out',type=Path)
    ap.add_argument('--core',type=float,default=.025);ap.add_argument('--close',type=float,default=.18)
    ap.add_argument('--outer',type=float,default=.55);ap.add_argument('--mobile-modes',type=int,default=4)
    ap.add_argument('--shape-modes',type=int,default=8);ap.add_argument('--stream-modes',type=int,default=18)
    ap.add_argument('--nang',type=int,default=49);ap.add_argument('--steps',type=int,default=8)
    ap.add_argument('--trust',type=float,default=.0018)
    args=ap.parse_args()
    _,old=transfer(Path(args.source),Path(args.warm))
    if not 0<args.core<args.close<args.outer<1:raise ValueError('unordered collar cuts')
    if not 1<=args.mobile_modes<=6:raise ValueError('choose one to six axisymmetric/even design modes')
    graft=CarriedCore(old,args.core,args.close,args.outer,args.mobile_modes)
    wide=core_chart(SimpleNamespace(old=old,core=args.outer,j=old.j))
    if wide['incoming_face_x_lower_estimate']<=graft.return_x:
        raise ArithmeticError('the physical return was not completed before the native cut')
    emit('whole_physical_shoulder_chart',physical_return=graft.return_x,**wide)
    make=lambda z:Mobile(graft,args.shape_modes,z)
    g=make(None)
    certificate=core_chart(graft)
    if certificate['incoming_face_x_upper_estimate']>=graft.flat:
        raise ArithmeticError('the flattened physical interval does not cover the chosen native core')
    check_transport(graft)
    emit('fixed_physical_cylinder',ellipse_axes=[float(graft.a),float(graft.b)],**certificate)
    args.out.mkdir(parents=True,exist_ok=True)
    geo=ham.state_geometry(g)
    def write(k,coeff):
        info=dict(core=args.core,close=args.close,outer=args.outer,shape_modes=args.shape_modes,
                  mobile_modes=args.mobile_modes,stream_modes=args.stream_modes,stream_radial_factor=2,shape=g.z.tolist(),
                  stream=coeff.tolist(),common_cylinder_half_width=certificate['common_axial_half_width'])
        (args.out/f'mobile{k}.json').write_text(json.dumps(info,sort_keys=True)+'\n')
    for it in range(args.steps):
        sp=CoreStream(g,args.stream_modes)
        c,r,J=fit(g,sp,args.nang,True)
        met=clock(g,sp,c,r)
        if it==0:
            differential_check(g,make,sp,c)
            write(0,c)
        emit('source',iteration=it,clock=met,shape=geo,waist=g.material_pair()[0],
             mobile=g.z[-g.nb:].tolist(),circumradius=sp.radius)
        aa,jj=ham.octagon(r,J)
        target=max(9.985,geo['kD']-min(.75,max(.035,.22*max(0.,geo['kD']-10.))))
        initial=score(met,geo)
        model=Budget(g,aa,jj,geo,args.trust,target)
        best=None
        for trial in range(4):
            model.trust=args.trust*.6**trial
            x,pred=model.solve()
            emit('mobile_world_model',iteration=it,exchange=trial,target=target,
                 sampled_phi_source=model.physical_phi_min,sampled_phi_floor=model.chord_floor,**pred)
            if x is None:
                if target<geo['kD']:
                    target=geo['kD']+.002
                    model=Budget(g,aa,jj,geo,model.trust,target)
                    continue
                break
            for alpha in (1.,.5,.25,.125,.0625,.03125):
                dz=alpha*x[:g.dim];obj=make(g.z+dz)
                if abs(obj.z[-g.nb:]).sum()>.2+2e-8:continue
                h=geometry(obj)
                if h['kD']>target+.003:model.exchange(obj,h,dz)
                if h['kD']>max(10.11,geo['kD']+.08) or h['delta_over_D']<.19995:continue
                ss=CoreStream(obj,args.stream_modes)
                cc,rr,_=fit(obj,ss,args.nang)
                mm=clock(obj,ss,cc,rr)
                if mm['min_native_ht_sample']<=0. or score(mm,h)>=initial-1e-7:continue
                h.update(screen(obj,h['D_sample'],True))
                value=score(mm,h)
                if value<initial-1e-7 and (best is None or value<best[0]):
                    best=(value,obj,cc,mm,h,alpha)
            if best is not None:break
        del J,jj,model
        if best is None:
            emit('mobile_joint_stall',iteration=it)
            break
        _,g,c,met,geo,alpha=best
        write(it+1,c)
        emit('mobile_actual_step',iteration=it+1,fraction=alpha,clock=met,geometry=geo,
             mobile=g.z[-g.nb:].tolist(),cardinal_gap=g.material_pair()[0])
    # Retain the same physical shape and measured generator when testing its finite phase flow.
    sp=CoreStream(g,args.stream_modes);c,_,_=fit(g,sp,args.nang)
    t,u,_=ham.stations(sp,max(69,2*args.nang+1),True)
    rs=[]
    for i in range(0,len(t),4):
        tt=t[i:i+4];f=[sp.value(tt,u,*s,c) for s in SLOTS[1:]]
        rs.append(ham.strain(ham.connection(g.world_jets(tt,u)),f))
    mr=clock(g,sp,c,np.concatenate(rs),True)
    lower=guard(sp,c)
    time_flow=flow(g,sp,c,mr['quarter_time']) if lower>0. else {'status':'positive fixed stream requires finer enclosure'}
    pp=Polar(g,42,5);pp.solve()
    emit('independent_mobile_world',generator=mr,whole_ht_lower_estimate=lower,actual_flow=time_flow,
         polar=pp.audit(),geometry=ham.state_geometry(g),core=certificate)


if __name__=='__main__':
    main()
