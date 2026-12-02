#!/usr/bin/env python3
"""Finite two-cap position BVP with an exact curved developable waist.

Selection requires an actually checked unequal pair with positive width,
thick initial geometry and the genuine two-sided cubic trace match.
The central curve's tangent controls move both physical belt interfaces
together. Each cap has regular disk coordinates and independent free spatial
controls. All normal curvatures and metric defects are obtained from XYZ.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline, BSpline
import r938_unequal_cap_flux_columns_and_analytic_belt_width as pair
import r938_free_Hopf_polar_disk_and_full_waist_to_pole_boundary_fit as free
flat=pair.flat
PI=np.pi
A_KEYS=('X','U','T','UU','UT','TT')

def norm(x): return np.linalg.norm(x,axis=-1)
def dot(x,y): return np.einsum('...i,...i->...',x,y)

def reference(src,t,u):
    p,z,h,sy,pp,zz=src.values(t); er=np.column_stack((np.cos(u),np.sin(u),0*u)); e=np.column_stack((-np.sin(u),np.cos(u),0*u))
    def combo(a,b,angular=er):
        x=a[:,None,None]*angular; x[:,:,2]+=b[:,None]; return x
    return [combo(p,z),combo(np.ones(len(t)),0*p,e),combo(h,sy),combo(-1/p,0*p),
            combo(h/p,0*p,e),combo(pp,zz)]


class Basis:
    def __init__(self,src,radial=7,order=7):
        self.src=src; self.order=order; self.radial=radial
        internal=np.linspace(0,1,radial+1)[1:-1]
        boundaries=((src.end-np.array([src.beg+src.pos*.7,src.neg0,src.deep,src.polar]))/src.end)**2
        self.knots=np.r_[[0.]*4,np.unique(np.r_[internal,boundaries[(boundaries>.01)&(boundaries<.99)]]),[1.]*4]
        n=len(self.knots)-4; self.spline=BSpline(self.knots,np.eye(n),3)
        self.count=n-3
        self.channels=[[(k,j) for k in range(1,order+1,2) for j in range(self.count)] for _ in range(2)]
        self.channels+=[[(k,j) for k in range(0,order+1,2) for j in range(self.count)]]
        self.widths=list(map(len,self.channels)); self.total=sum(self.widths)
    def radial_basis(self,t,k):
        x=(self.src.end-t)/self.src.end; f=x*x; S=self.spline(f)[:,:self.count]
        d=self.spline(f,1)[:,:self.count]; dd=self.spline(f,2)[:,:self.count]
        x=x[:,None]; r=x**k*S
        rx=k*x**max(k-1,0)*S+2*x**(k+1)*d
        rxx=k*(k-1)*x**max(k-2,0)*S+2*(2*k+1)*x**k*d+4*x**(k+2)*dd
        return r,-rx/self.src.end,rxx/self.src.end**2
    def matrices(self,t,u):
        p=self.src.values(t)[0]; pw=p[:,None,None]; ans=[]
        rad={k:self.radial_basis(t,k) for k in range(self.order+1)}
        for axis,channels in enumerate(self.channels):
            data=[[] for _ in A_KEYS]
            for k in sorted(set(q[0] for q in channels)):
                r,d,dd=[v[:,None,:] for v in rad[k]]
                cc=np.sin(k*u) if axis==1 else np.cos(k*u)
                du=k*np.cos(k*u) if axis==1 else -k*np.sin(k*u)
                cc=cc[None,:,None]; du=du[None,:,None]
                for bucket,v in zip(data,(r*cc,r*du/pw,d*cc,-k*k*r*cc/pw**2,d*du/pw,dd*cc)): bucket.append(v)
            ans.append([np.concatenate(v,axis=2).reshape(len(t)*len(u),-1) for v in data])
        return ans


def sampling(src,rad,extra=False):
    # Endpoints of every physical turn, plus interior shoulder nodes and regular polar radii.
    r=src.end-np.linspace(0,src.end,rad+1)
    r=r[r>1e-10]
    knots=list(src.all_edges[:-1]); more=[]
    for lo,hi in zip(src.all_edges[:-1],src.all_edges[1:]):
        n=5 if extra and hi-lo<4e-5 else (2 if extra else 1)
        more.extend(lo+(hi-lo)*np.arange(1,n+1)/(n+1))
    t=np.unique(np.r_[src.end-r,knots,more,src.end-np.array([.17,.07,.025,.008] if not extra else [.20,.13,.07,.025,.008,.002])])
    return t[(t>=0)&(t<src.end-1e-9)]


class Grid:
    def __init__(self,basis,t,u):
        self.t=t; self.u=u; self.src=basis.src; self.basis=basis
        self.ref=reference(self.src,t,u); self.mx=basis.matrices(t,u); self.size=len(t)*len(u)
    def values(self,base,co):
        vals=[v.copy() for v in base]; ix=0
        for axis,width in enumerate(self.basis.widths):
            c=co[ix:ix+width]; ix+=width
            for dest,mx in zip(vals,self.mx[axis]): dest[:,axis]+=mx@c
        return vals


def fields(vals):
    x,U,T,H,J,L=vals; cross=np.cross(U,T); area=np.maximum(norm(cross),1e-12); N=cross/area[:,None]
    gu=dot(U,U); gm=dot(U,T); gt=dot(T,T)
    return gu,gm,gt,N,area,dot(N,H),dot(N,J),dot(N,L)


def energy(grid,vals,bound,wcur,need):
    x,U,T,H,J,L=vals; gu,gm,gt,N,area,bu,bm,bt=fields(vals)
    rs=[gu-1,np.sqrt(2)*gm,gt-1]; JJ=[[] for _ in range(5)] if need else None
    if need:
        for ax,mx in enumerate(grid.mx):
            bx,du,dt,duu,dut,dtt=mx
            JJ[0].append(2*U[:,ax,None]*du)
            JJ[1].append(np.sqrt(2)*(T[:,ax,None]*du+U[:,ax,None]*dt))
            JJ[2].append(2*T[:,ax,None]*dt)
    for idx,sgn in enumerate((-1.,1.)):
        a=bound*gu+sgn*bu; b=bound*gm+sgn*bm; c=bound*gt+sgn*bt
        theta=.5*np.arctan2(2*b,a-c)
        # The orthogonal direction to the largest-eigenvalue direction gives lambda_min.
        v=-np.sin(theta); w=np.cos(theta)
        lam=a*v*v+2*b*v*w+c*w*w; active=lam<0; rs.append(wcur*np.minimum(lam,0))
        if not need: continue
        v=v[:,None]; w=w[:,None]; V=v*U+w*T; Y=v*v*H+2*v*w*J+w*w*L
        tan=Y-N*dot(Y,N)[:,None]; NU=np.cross(T,tan)/area[:,None]; NT=np.cross(tan,U)/area[:,None]
        for ax,mx in enumerate(grid.mx):
            bx,du,dt,duu,dut,dtt=mx
            dG=2*V[:,ax,None]*(v*du+w*dt)
            dII=N[:,ax,None]*(v*v*duu+2*v*w*dut+w*w*dtt)+NU[:,ax,None]*du+NT[:,ax,None]*dt
            JJ[3+idx].append(wcur*active[:,None]*(bound*dG+sgn*dII))
    resid=np.concatenate(rs)
    return resid,(np.vstack([np.column_stack(v) for v in JJ]) if need else None)


def diagnose(g,base,co):
    vals=g.values(base,co); X,U,T,H,J,L=vals
    a,b,c,N,ar,l,m,n=fields(vals); det=np.maximum(a*c-b*b,1e-20)
    tr=(c*l-2*b*m+a*n)/det; K=(l*n-m*m)/det
    root=np.sqrt(np.maximum(0,tr**2-4*K)); cur=(abs(tr)+root)/2
    ii=int(np.argmax(cur)); gr=np.stack((abs(a-1),abs(b),abs(c-1)))
    out=dict(Gram=list(map(float,np.max(gr,axis=1))),max_metric=float(gr.max()),
             actual_principal_abs_max=float(cur[ii]),curvature_location=[float(g.t[ii//len(g.u)]),float(g.u[ii%len(g.u)])],
             signed_area_min=float(ar.min()),max_surface_height=float(X[:,2].max()),min_upper_height=float(X[:,2].min()))
    return out





class Source:
    def __init__(self,label,profile,q,v,a):
        self.label=label; self.q=q; self.v=v; self.start=a
        self.disk=q[0] if label=='two' else flat.D
        self.parts=[]; edges=[0.]; y=np.array([1.,a]); P=q[None]; vv=np.array([v])
        for width,angle in pair.intervals(label,profile,P,vv):
            w=width[0]
            if w<=1e-15: continue
            def fun(t,y):
                b,n=angle(t); return w*np.array([-np.cos(b[0]),np.sin(b[0])])
            iv=solve_ivp(fun,(0.,1.),y,rtol=3e-13,atol=3e-15,max_step=1/16,method='DOP853',dense_output=True)
            if not iv.success: raise ValueError(iv.message)
            self.parts.append((edges[-1],w,angle,iv.sol)); edges.append(edges[-1]+w); y=iv.y[:,-1]
        self.seam_error=float(y[0]-np.sin(self.disk)); self.zseam=y[1]; self.polar=edges[-1]
        self.end=self.polar+self.disk; self.all_edges=np.array(edges+[self.end])
        self.beg=0.; self.pos=edges[3]; self.neg0=edges[3]; self.deep=edges[-3]
        self.cache={}
    def values(self,t):
        t=np.asarray(t,float); key=t.tobytes()
        if key in self.cache: return self.cache[key]
        p=np.empty(len(t)); z=p.copy(); bb=p.copy(); nb=p.copy(); p[:]=np.nan
        for start,w,angle,geom in self.parts:
            m=(t>=start-1e-14)&(t<=start+w+1e-14)
            if not np.any(m): continue
            x=np.clip((t[m]-start)/w,0,1); p[m],z[m]=geom(x)
            b=np.array([[w[0] for w in angle(y)] for y in x]); bb[m],nb[m]=b.T
        inside=t>=self.polar-1e-14
        r=self.end-t[inside]; p[inside]=np.sin(r); z[inside]=self.zseam+np.cos(r)-np.cos(self.disk)
        bb[inside]=r; nb[inside]=1.
        if not np.all(np.isfinite(p)): raise ValueError('point outside the genuine cap')
        co=np.cos(bb); si=np.sin(bb); res=(p,z,-co,si,-si*nb,-co*nb)
        if len(self.cache)<150: self.cache[key]=res
        return res


def fftder(x,n=1):
    k=np.fft.fftfreq(len(x),1/len(x)); shape=(len(x),)+(1,)*(x.ndim-1)
    return np.fft.ifft(np.fft.fft(x,axis=0)*(1j*k.reshape(shape))**n,axis=0).real


def periodic_integral(x):
    k=np.fft.fftfreq(len(x),1/len(x)); k[0]=1
    hat=np.fft.fft(x,axis=0); hat[0]=0
    return np.fft.ifft(hat/(1j*k[:,None]),axis=0).real


class Belt:
    def __init__(self,a,c4,f4,c6,f6,f3,n=1024):
        self.a=a; self.n=n; self.base=free.Waist(n); self.u=self.base.uf
        c=self.base.c2; self.c=c
        self.c4=c4*c*c; self.c6=c6*c**3
        g4=f4*c*c/60
        self.g4=g4; self.g2=(f3*c**3/2+4.5*c*g4)/3; self.g6=(f6*c**3/6+12.5*c*g4)/35
        self.smax=min(.11,(.02/(1+abs(self.g2)+abs(self.g6)))**(1/3),np.sqrt(.03/(1+abs(self.g4))),
                      (.05/(1+abs(self.c6)))**(1/3),np.sqrt(.05/(1+abs(self.c4))))
    def data(self,s,controls,cloud=False):
        u=self.u; k=self.base.freq
        if s==0: theta=u
        elif s==1:
            E=self.base.exact(1.,u)[1]; theta=np.unwrap(np.arctan2(-E[:,0],E[:,1]))
        else:
            co=np.zeros_like(self.base.fft); even=k%2==0
            co[even]=s**(np.abs(k[even])/2)*self.base.fft[even]
            nz=k!=0; integ=0*co; integ[nz]=co[nz]/(1j*k[nz])
            theta=u+(np.fft.ifft(integ)*len(k)).real-integ.sum().real
        x=np.clip(2*abs(s)/self.smax-1,0,1)
        if x<=0: cutoff=1.
        elif x>=1: cutoff=0.
        else: cutoff=np.exp(-1/(1-x))/(np.exp(-1/x)+np.exp(-1/(1-x)))
        c4po=2*self.base.fft[4].real; c6po=2*self.base.fft[6].real
        theta=theta+cutoff*((self.c4-c4po)*s*s*np.sin(4*u)/4+(self.c6-c6po)*s**3*np.sin(6*u)/6)
        psi=cutoff*(s*s*self.g4*np.sin(4*u)+s**3*(self.g2*np.sin(2*u)+self.g6*np.sin(6*u)))
        unlocked=s**4/(self.smax**4+s**4)*(1-s)**2
        theta+=unlocked*(.16*controls[0]*np.sin(2*u)+.07*controls[1]*np.sin(4*u))
        psi+=unlocked*(.06*controls[2]*np.sin(2*u)+.012*controls[3]*np.sin(4*u))
        T=np.column_stack((-np.cos(psi)*np.sin(theta),np.cos(psi)*np.cos(theta),np.sin(psi)))
        cp=periodic_integral(T); deriv=fftder(T); kap=norm(deriv)
        if kap.min()<1e-9: raise ValueError('central Frenet frame degenerate')
        N=deriv/kap[:,None]; B=np.cross(T,N); tau=dot(B,fftder(T,2))/kap; eta=tau/kap
        de=fftder(eta); reg=1-self.a*float(np.max(abs(de)))
        if reg<=0: raise ValueError('finite developed material coordinates outside accepted chart')
        eu=np.r_[u,2*PI]
        def spline(ar): return CubicSpline(eu,np.concatenate((ar,ar[:1])),axis=0,bc_type='periodic')
        pe=spline(eta); pcp=spline(cp); pN=spline(N); pB=spline(B); pT=spline(T); pk=spline(kap)
        maxerr=[0.]
        def material(x,y):
            q=x.copy()
            for _ in range(7): q-=(q+y*pe(q%(2*PI))-x)/(1+y*pe(q%(2*PI),1))
            bad=abs(q+y*pe(q%(2*PI))-x)>4e-12
            if np.any(bad):
                scale=abs(y)*(np.max(abs(eta))+.002)+.002
                l=x[bad]-scale; r=x[bad]+scale
                for _ in range(50):
                    m=(l+r)/2; left=m+y*pe(m%(2*PI))>=x[bad]
                    r=np.where(left,m,r); l=np.where(left,l,m)
                q[bad]=(l+r)/2
            maxerr[0]=max(maxerr[0],float(np.max(abs(q+y*pe(q%(2*PI))-x))))
            return q%(2*PI)
        both=[]
        for sign in (1.,-1.):
            y=sign*self.a; x=material(u,y); h=pe(x); E=pT(x); normal=pN(x)
            actual=pcp(x)+y*(pB(x)+h[:,None]*E)
            vel=sign*pB(x); acc=pk(x)[:,None]*h[:,None]**2/(1+y*pe(x,1))[:,None]*normal
            for f in (actual,vel,acc): f[:,2]*=sign
            delta=actual-np.column_stack((np.cos(u),np.sin(u),0*u+self.a))
            vel[:,2]-=1
            coeff=[]
            for f in (delta,vel,acc):
                F=np.fft.rfft(f,axis=0)/len(u); F[1:-1]*=2; coeff.append(F)
            both.append(coeff)
        if cloud:
            px=[]; nx=[]; x=u[::max(1,len(u)//48)]
            for y in np.linspace(-self.a,self.a,9):
                q=material(x,y); px.append(pcp(q)+y*(pB(q)+pe(q)[:,None]*pT(q))); nx.append(-pN(q))
            self.last_cloud=(np.vstack(px),np.vstack(nx))
            def point(x,y):
                q=material(x,y); return pcp(q)+y*(pB(q)+pe(q)[:,None]*pT(q))
            eps=3e-6; x=u[::max(1,len(u)//43)]; gerr=0.
            for y in np.linspace(-self.a*.9,self.a*.9,5):
                du=(point(x+eps,y)-point(x-eps,y))/(2*eps); dv=(point(x,y+eps)-point(x,y-eps))/(2*eps)
                gerr=max(gerr,float(np.max(abs(dot(du,du)-1))),float(np.max(abs(dot(du,dv)))),float(np.max(abs(dot(dv,dv)-1))))
        else: gerr=None
        return both,dict(material_registration_residual=maxerr[0],independent_belt_position_Gram=gerr,min_developing_jacobian=reg,max_middle_curvature=float(kap.max()),
            max_belt_principal=float(np.max(kap*(1+eta**2)/(1-self.a*abs(de)))),
            closure_of_integrated_tangent=float(norm(T.mean(axis=0))))
    def raw(self,s): return self.data(s,np.zeros(4))[0]


def extension(src,t,u,coeff):
    p,z,h,sy,pp,zz=src.values(t); ks=np.flatnonzero(np.max(abs(coeff),axis=1)>2e-15)
    if not len(ks): return [np.zeros((len(t),len(u),3)) for j in A_KEYS]
    k=ks[None,:]; cf=coeff[ks]; P=p[:,None]; f=P**k
    fd=k*P**np.maximum(k-1,0); fdd=k*(k-1)*P**np.maximum(k-2,0)
    eu=np.exp(1j*ks[:,None]*u[None,:])
    return [np.einsum('tk,ku,kc->tuc',V,eu,cf,optimize=True).real for V in
        (f,1j*k*f/P,fd*h[:,None],-k*k*f/P**2,1j*k*fd*h[:,None]/P,fdd*h[:,None]**2+fd*pp[:,None])]


def baseline(g,coeff):
    t=g.t; u=g.u; z=np.clip(t/(.72*g.src.polar),0,1); sw=1-z**3*(10-15*z+6*z*z)
    w=.72*g.src.polar; ds=-30*z*z*(1-z)**2/w; dds=-60*z*(1-z)*(1-2*z)/w**2
    res=[x.copy() for x in g.ref]
    for idx,(f,d,dd) in enumerate(((1+0*t,0*t,0*t),(t*sw,sw+t*ds,2*ds+t*dds),
                                    (.5*t*t*sw,t*sw+.5*t*t*ds,sw+2*t*ds+.5*t*t*dds))):
        m=extension(g.src,t,u,coeff[idx]); f=f[:,None,None]; d=d[:,None,None]; dd=dd[:,None,None]
        for b,a in zip(res,(f*m[0],f*m[1],f*m[2]+d*m[0],f*m[3],f*m[4]+d*m[1],f*m[5]+2*d*m[2]+dd*m[0])): b+=a
    return [x.reshape(-1,3) for x in res]


def initial_jets(u,y,c4,f4,c6,f6,f3):
    sign=np.sign(y); er=np.column_stack((np.cos(u),np.sin(u),0*u)); et=np.column_stack((-np.sin(u),np.cos(u),0*u))
    ez=0*et; ez[:,2]=1
    t1=np.sin(2*u)/2; t2=c4*np.sin(4*u)/4; t3=c6*np.sin(6*u)/6
    g4=f4/60; p2=g4*np.sin(4*u)
    p3=(f3/2+4.5*g4)*np.sin(2*u)/3+(f6/6+12.5*g4)*np.sin(6*u)/35
    times=lambda v,x:v[:,None]*x
    T=[et,-times(t1,er),-times(t2,er)-times(t1*t1/2,et)+times(p2,ez),
       times(-t3+t1**3/6,er)-times(t1*t2,et)+times(p3,ez)]
    curvature=[1+0*u,np.cos(2*u),c4*np.cos(4*u),c6*np.cos(6*u)]; n=[]
    for i in range(4):
        z=fftder(T[i])
        for k in range(1,i+1): z-=times(curvature[k],n[i-k])
        n.append(z)
    b=[sum(np.cross(T[j],n[i-j]) for j in range(i+1)) for i in range(4)]
    m2=f4*np.sin(4*u)/4; m3=f3*np.sin(2*u)/2+f6*np.sin(6*u)/6
    shift2=y*m2; shift3=y*(m3-curvature[1]*m2)
    def reg(z): return [z[0],z[1],z[2]+times(shift2,fftder(z[0])),
                         z[3]+times(shift3,fftder(z[0]))+times(shift2,fftder(z[1]))]
    Q=np.array([1.,1.,sign]); re=reg(T); rv=reg(b); rn=reg(n)
    F=[np.stack((Q*re[j],sign*Q*rv[j],Q*rn[j]),axis=2) for j in range(4)]
    prod=lambda i,j:F[i]@np.swapaxes(F[j],1,2)
    vec=lambda A:np.column_stack((A[:,2,1]-A[:,1,2],A[:,0,2]-A[:,2,0],A[:,1,0]-A[:,0,1]))/2
    w=[vec(prod(1,0)),vec(prod(2,0)+prod(1,1)/2),vec(prod(3,0)+(2*prod(2,1)+prod(1,2))/3)]
    xx=[Q*(periodic_integral(T[j])+y*b[j]) for j in (1,2,3)]
    vv=[sign*Q*rv[j] for j in (1,2,3)]
    return np.stack(w+xx).ravel(),xx,vv


def physical(src,profile,sign,a,c4,f4,c6,f6,f3,t,u):
    ac=c4+sign*a*f4; fc=sign*f4
    info,path,last,d=pair.third(src.label,profile,src.q,src.v,6e-13,ac,fc,sign*a*f3,sign*f3,c6+sign*a*f6,sign*f6,keep=True)
    y,xx,vv=initial_jets(u,sign*a,c4,f4,c6,f6,f3)
    er=np.column_stack((np.cos(u),np.sin(u),0*u)); e=np.column_stack((-np.sin(u),np.cos(u),0*u)); ez=0*e; ez[:,2]=1
    co=[np.cos(k*u)[:,None] for k in (2,4,6)]; sn=[np.sin(k*u)[:,None] for k in (2,4,6)]; cross=np.cross
    def frames(s,T):
        w1,w2,w3,x1,x2,x3=s.reshape(6,-1,3)
        u1=cross(w1,T); u2=cross(w2,T)+cross(w1,u1)/2
        return [u1,u2,cross(w3,T)+(cross(w1,u2)+2*cross(w2,u1))/3]
    def evolve(s,b,F):
        m,nn,n0,m4,n4,m32,n32,m36,n36=F; w1,w2=s.reshape(6,-1,3)[:2]
        T=-np.cos(b)*er+np.sin(b)*ez
        B1=-nn*co[0]*e+m*sn[0]*T; B2=-(n0+n4*co[1])*e+m4*sn[1]*T
        B3=-(n32*co[0]+n36*co[2])*e+(m32*sn[0]+m36*sn[2])*T
        return np.stack([B1,B2+cross(w1,B1)/2,B3+2*cross(w1,B2)/3+cross(w2,B1)/3+cross(w1,cross(w1,B1))/6,
                         *frames(s,T)]).ravel()
    seg=[]
    for start,w,angle,sol in path:
        def rhs(x,s):
            b,n=angle(x); b=b[0]; n=n[0]; data=sol(x); p=data[0]; sy=np.sin(b); z=data[1:16]
            _,e2,_,l,m,nn,l0,n0,l4,m4,n4,*_=pair.jet.shape(p,-np.cos(b),sy,n,z[:10])
            e6=(-m*m4-l*n4/2-nn*l4/2)*p/sy; aa,ff,c,j=data[16:]
            return w*evolve(s,b,(m,nn,n0,m4,n4,ff/(2*p*p),e2-n*aa/sy**2,j/(6*p*p),e6-n*c/sy**2))
        eq=solve_ivp(rhs,(0.,1.),y,method='DOP853',rtol=1.5e-12,atol=3e-13,max_step=1/8,dense_output=True)
        if not eq.success: raise ValueError(eq.message)
        seg.append((start,start+w,lambda t,st=start,w=w,f=eq.sol:f((t-st)/w))); y=eq.y[:,-1]
    ad=last[1]; bd=last[3]; aa,ff,aa6,ff6=last[16:]; R=np.tan(d/2)
    c0=(ad*bd/8-ad**3/32)/R**6; c1=-ad**3/(48*R**6)
    make=lambda A,B:np.polynomial.polynomial.polymul(np.polynomial.polynomial.polymul([1,1],[A,B]),[c0,c1])
    plus=make(3,1); minus=make(1,3)
    def sphere(x,s):
        r=d-x; rho=np.tan(r/2); r2=rho*rho; g=(1+r2)**2/4; pd=-np.cos(r)
        l=ad*g/R**2; m=-l; n0=-((pd*l+m)**2-(pd*l-m)**2/3)/8+l*l
        l4=bd*r2*g/R**4; l6=aa6*rho**4*g/R**6
        dp=8*r2*sum(c*r2**i/(6+2*i) for i,c in enumerate(plus))
        dm=(ff-2*aa)/R**2-8*sum(c*(R**(2+2*i)-rho**(2+2*i))/(2+2*i) for i,c in enumerate(minus))
        l32=g*(dp-dm)/4; m32=g*(dp+dm)/4; n32=r2*(1+r2)**4*(c0+c1*r2)-l32
        return evolve(s,r,(m,-l,n0,-l4,-l4,m32,n32,-l6,-l6))
    eq=solve_ivp(sphere,(0.,d),y,method='DOP853',rtol=1.5e-12,atol=3e-13,max_step=d/22,dense_output=True)
    if not eq.success: raise ValueError(eq.message)
    seg.append((src.polar,src.end,lambda t:eq.sol(t-src.polar))); ends=[s[1] for s in seg]
    vals=np.stack([seg[min(np.searchsorted(ends,x),len(seg)-1)][2](x) for x in t])
    p,z,h,sy,pp,zz=src.values(t); dts=np.stack([frames(state,pd*er+b*ez) for state,pd,b in zip(vals,h,sy)])
    xs=vals.reshape(len(t),6,-1,3)[:,3:]; end=eq.y[:,-1].reshape(6,-1,3)[3:]
    spreads=[float(norm(x-x.mean(axis=0)).max()) for x in end]
    ux=[np.broadcast_to(e,(len(t),len(u),3))]; tt=[h[:,None,None]*er+sy[:,None,None]*ez]
    freq=np.fft.fftfreq(len(u),1/len(u))[None,:,None]
    for k in range(3):
        ux.append(np.fft.ifft(np.fft.fft(xs[:,k],axis=1)*(1j*freq),axis=1).real/p[:,None,None])
        tt.append(dts[:,k])
    position_scales=[max(1.,float(norm(xs[:,k]).max())) for k in range(3)]
    derivative=[max(1.,float(norm(du).max()),float(norm(dt).max())) for du,dt in zip(ux,tt)]
    gram=[]
    for k in (1,2,3):
        coeff=lambda a,b:sum(dot(a[j],b[k-j]) for j in range(k+1))
        raw=[float(np.max(abs(x))) for x in (coeff(ux,ux),coeff(ux,tt),coeff(tt,tt))]
        scale=sum(derivative[j]*derivative[k-j] for j in range(k+1))
        gram.append(dict(raw=raw,scale=scale,relative=max(raw)/scale))
    info.update(raw_Gram_coefficients=gram,position_scales=position_scales,
                relative_pole_spreads=[x/y for x,y in zip(spreads,position_scales)])
    trace=[]
    for x,vv0 in zip(xx,vv):
        h=[]
        for arr in (x,vv0,0*vv0):
            fc=np.fft.rfft(arr,axis=0)/len(u); fc[1:]*=2; h.append(fc)
        trace.append(h)
    return xs,dts,trace,spreads,info


def projection(g,profile,sign,a,c4,f4,c6,f6,f3):
    x,xt,trace,spread,info=physical(g.src,profile,sign,a,c4,f4,c6,f6,f3,g.t,g.u)
    co=[]; err=[]
    for j in range(3):
        b=baseline(g,trace[j]); X=x[:,j].reshape(-1,3)-(b[0]-g.ref[0].reshape(-1,3))
        T=xt[:,j].reshape(-1,3)-(b[2]-g.ref[2].reshape(-1,3)); qq=[]; e=[]
        for axis in range(3):
            d=g.mx[axis]; ht=np.vstack((d[0],.25*d[2])); rhs=np.r_[X[:,axis],.25*T[:,axis]]
            l=np.linalg.lstsq(ht,rhs,rcond=2e-11)[0]; qq.append(l)
            e.append([float(np.max(abs(d[0]@l-X[:,axis]))),float(np.max(abs(d[2]@l-T[:,axis])))])
        co.append(np.concatenate(qq)); err.append(e)
    return np.stack(co),dict(physical_pole_spreads=spread,projection_X_T_error=err,true_cubic_disk=info)


def outer_system(grids,belt,s,coeff,z,need):
    phys,diag=belt.data(s,z)
    bs=[baseline(g,tr) for g,tr in zip(grids,phys)]
    evals=[energy(g,g.values(b,c),outer_system.bound,.08,need) for g,b,c in zip(grids,bs,coeff)]
    res=[v[0] for v in evals]; rs=np.concatenate(res)
    cp=.15*max(0,diag['max_belt_principal']-outer_system.bound)
    if not need: return np.r_[rs,cp],None
    N=sum(g.basis.total for g in grids); full=np.zeros((len(rs)+1,N+4))
    k=0; r=0
    for g,(res,J) in zip(grids,evals):
        full[r:r+len(res),k:k+g.basis.total]=J
        r+=len(res); k+=g.basis.total
    if 0<s<1:
        for j in range(4):
            dz=np.zeros(4); dz[j]=3e-5
            rp=outer_system(grids,belt,s,coeff,z+dz,False)[0]; rm=outer_system(grids,belt,s,coeff,z-dz,False)[0]
            full[:,-4+j]=(rp-rm)/(2*dz[j])
    return np.r_[rs,cp],full


def optimize(grids,belt,s,init,bound,steps):
    outer_system.bound=bound; n=grids[0].basis.total; m=grids[1].basis.total; x=init.copy(); hist=[]; mu=.002
    def fun(v,der):
        return outer_system(grids,belt,s,[v[:n],v[n:n+m]],v[-4:],der)
    for _ in range(steps):
        r,A=fun(x,True); cost=float(r@r); gram=A.T@A; diag=np.maximum(np.diag(gram),1e-5)
        dx=np.linalg.solve(gram+np.diag(diag*mu),-A.T@r)
        dx/=max(1.,np.max(abs(dx))/.28)
        if s==1: dx[-4:]=0.
        ok=False
        for alpha in (1.,.5,.25,.125,.0625):
            try: rr=fun(x+alpha*dx,False)[0]
            except ValueError: continue
            cc=float(rr@rr)
            if cc<cost:
                x+=alpha*dx; mu=max(1e-8,mu*.6); ok=True; break
        if not ok: cc=cost; mu=min(1e6,mu*5); alpha=0.
        hist.append([cost,cc,mu,alpha])
        if np.max(abs(dx))<1e-10: break
    return x,hist


def physical_checks(grids,belt,s,x,with_chords):
    n,m=[g.basis.total for g in grids]; cs=[x[:n],x[n:n+m]]
    data,stat=belt.data(s,x[-4:],with_chords); rec=dict(belt=stat,caps=[]); cloud=[]; normals=[]
    for sign,g,tr,c in zip((1,-1),grids,data,cs):
        base=baseline(g,tr); dd=diagnose(g,base,c)
        rec['caps'].append(dd)
        if with_chords:
            val=g.values(base,c); X=val[0].reshape(len(g.t),len(g.u),3)
            N=fields(val)[3].reshape(X.shape)
            ri=np.unique(np.linspace(0,len(g.t)-1,min(len(g.t),32),dtype=int)); ui=np.unique(np.linspace(0,len(g.u)-1,min(len(g.u),44),dtype=int))
            Q=np.array([1,1,sign]); cloud.append((X[ri][:,ui]*Q).reshape(-1,3)); normals.append((N[ri][:,ui]*Q).reshape(-1,3))
    rec['max_Gram']=max(q['max_metric'] for q in rec['caps'])
    rec['actual_principal_abs_max']=max(stat['max_belt_principal'],*(q['actual_principal_abs_max'] for q in rec['caps']))
    if with_chords:
        cloud.append(belt.last_cloud[0]); normals.append(belt.last_cloud[1]); A=np.vstack(cloud); N=np.vstack(normals); best=np.inf
        for i in range(0,len(A),96):
            d=A[None]-A[i:i+96,None]; ss=np.einsum('ijk,ijk->ij',d,d); dn=2*abs(np.einsum('ijk,ik->ij',d,N[i:i+96]))
            ok=(ss>1e-12)&(dn>1e-12)
            if np.any(ok): best=min(best,float(np.min(ss[ok]/dn[ok])))
        rec['sampled_whole_surface_normal_chord']=best
    return rec


def direct_positions(basis,t,u,trace,c):
    # Independent finite differences use only the actual position. The evaluation below avoids the analytic derivative matrices.
    src=basis.src; p,z,*_=src.values(t); er=np.column_stack((np.cos(u),np.sin(u),0*u))
    X=p[:,None,None]*er; X[:,:,2]+=z[:,None]; sw=np.clip(t/(.72*src.polar),0,1)
    sw=1-sw**3*(10-15*sw+6*sw**2); lifts=(1+0*t,t*sw,.5*t*t*sw)
    for fac,co in zip(lifts,trace):
        ks=np.flatnonzero(np.max(abs(co),axis=1)>2e-15)
        if len(ks):
            X+=fac[:,None,None]*np.einsum('tk,ku,kc->tuc',p[:,None]**ks,
                    np.exp(1j*ks[:,None]*u),co[ks],optimize=True).real
    rad={}; at=0
    for ax,ch in enumerate(basis.channels):
        for k in sorted(set(q[0] for q in ch)):
            if k not in rad: rad[k]=basis.radial_basis(t,k)[0]
            az=np.sin(k*u) if ax==1 else np.cos(k*u)
            X[:,:,ax]+=(rad[k]@c[at:at+basis.count])[:,None]*az; at+=basis.count
    return X


def independent(basis,tr,c):
    src=basis.src; t=np.unique(np.r_[np.linspace(.01,src.end-.01,15),src.all_edges[1:-1],src.end-.002])
    u=2*PI*np.arange(13)/13; p=src.values(t)[0]; ans=[]
    for eps in (2e-5,6e-6,2e-6):
        U=(direct_positions(basis,t,u+eps,tr,c)-direct_positions(basis,t,u-eps,tr,c))/(2*eps*p[:,None,None])
        T=(direct_positions(basis,t+eps,u,tr,c)-direct_positions(basis,t-eps,u,tr,c))/(2*eps)
        ans.append([eps,float(np.max(abs(dot(U,U)-1))),float(np.max(abs(dot(U,T)))),float(np.max(abs(dot(T,T)-1)))])
    return ans


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--two-summary',required=True); ap.add_argument('--expected-two-sha',required=True)
    ap.add_argument('--pair-summary'); ap.add_argument('--expected-pair-sha')
    ap.add_argument('--selection',choices=('symmetric','unequal'),required=True)
    ap.add_argument('--output',default='r938_two_cap_positions.json'); ap.add_argument('--state-dir',default='r938_two_cap_positions_states')
    ap.add_argument('--iterations',type=int,default=11); ap.add_argument('--order',type=int,default=7)
    ap.add_argument('--radial',type=int,default=7)
    args=ap.parse_args(); start=time.perf_counter_ns(); dest=Path(args.state_dir); dest.mkdir(exist_ok=True,parents=True)
    def receipt(filename,sha):
        raw=Path(filename).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=sha: raise ValueError('source artifact checksum differs')
        return json.loads(raw)
    first=receipt(args.two_summary,args.expected_two_sha)
    out=dict(source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),two_source=args.expected_two_sha,
             selection=args.selection,training=[],fixed_evaluation=[],independent=[])
    flat.old.he.geometry('short-wide'); pr=flat.old.he.IntegratedProfile(720)
    if args.selection=='symmetric':
        options=[v for v in first['new_roots'] if v.get('status')=='verified numerically on same physical source'
                 and v.get('condition')=='cubic' and v['geometry']['scaled_curvature']<1 and v['geometry']['macro_lower']>.3]
        options.sort(key=lambda p:(abs(p['parameters'][0]-.44)+abs(p['parameters'][1]-.40529881403),abs(p['fixed'][-1]['cubic'])))
    else:
        if not args.pair_summary or not args.expected_pair_sha: raise ValueError('provide both unequal-pair receipt fields')
        other=receipt(args.pair_summary,args.expected_pair_sha); parents=other['input_sha256']
        direct=args.expected_two_sha in parents
        resumed=first.get('resumed_from') in parents and first.get('state',{}).get('sha256')=='fa98991ca9d887c74215f7970b5af5fe81c3be00163a8f16bfc39815a482322f'
        if not (direct or resumed): raise ValueError('the underlying archived material table differs')
        options=[v for v in other['refined'] if v.get('status','').startswith('independent real cap')
               and v['initial_geometry']['physical_width'] and v['initial_geometry']['scaled_curvature']<1
               and v['initial_geometry']['macro_lower']>.3 and 'matched_third_fields' in v]
        options.sort(key=lambda v:v['initial_geometry']['scaled_curvature']); out['pair_source']=args.expected_pair_sha
    out['entry_trials']=[]; out['entry_tolerances']=dict(true_normalized_Robin=5e-7,relative_spatial_spread=5e-6,
       true_relative_Gram_coefficients=5e-6,first_probe_Gram=1e-6,first_probe_spread_over_D=1e-7)
    accepted=False
    for pick in options:
        entry={}; out['entry_trials'].append(entry)
        if args.selection=='symmetric':
            row=np.array(pick['parameters']); beta=pick['beta']; original_peak=row[1]
            entry['archived']=[float(row[1]),float(beta)]; its=[]
            for tol in (4e-12,5e-13,1.2e-13):
                for it in range(2):
                    def evaluate(r,b):
                        zz=pair.new.exact(r,b,tol)
                        return np.array([zz['R2'],zz['cubic']]),zz
                    residual,st=evaluate(row,beta); mat=[]
                    for axis,dx in ((0,1.4e-6),(1,5e-7)):
                        ra=row.copy(); rb=row.copy(); va=vb=beta
                        if axis==0: ra[1]+=dx; rb[1]-=dx
                        else: va+=dx; vb-=dx
                        mat.append((evaluate(ra,va)[0]-evaluate(rb,vb)[0])/(2*dx))
                    correction=np.linalg.solve(np.stack(mat,axis=1),-residual); adj=correction/max(1.,norm(correction)/1e-4)
                    its.append(dict(tol=tol,peak=float(row[1]),beta=float(beta),R2=float(residual[0]),
                                    cubic=float(residual[1]),increment=adj.tolist()))
                    row[1]+=adj[0]; beta+=adj[1]
            entry['independent_local_Newton']=its
            if abs(row[1]-original_peak)>4e-4:
                entry['accepted']=False; entry['reason']='left recorded local root'; flat.save(args.output,out); continue
            entry['fixed_material_repeat']=[pair.new.exact(row,beta,tol) for tol in (3e-10,4e-12,1.2e-13)]
            sk=entry['fixed_material_repeat'][-1]; a=.1175; c4=sk['c4']; f4=f3=f6=0.
            forced=pair.third('two',pr,row,beta,7e-13,c4,0.)
            c6=-forced['R36_true']/sk['R6']; geo=pair.new.geometry(row[None],np.array([beta]),4096)
            Dmax=float(geo['D_upper'][0]); entry['reevaluated_initial_geometry']={k:float(x[0]) for k,x in geo.items()}
            tags=['two','two']; rows=[row,row]; betas=[beta,beta]
        else:
            w=pick['fixed_refinements'][-1]['width_solution']; a=w['half_width']; c4=w['coefficient4']; f4=w['flux4']; f3=w['flux3']
            c6=pick['matched_third_fields']['waist6']; f6=pick['matched_third_fields']['flux6']
            Dmax=pick['initial_geometry']['D_upper']; tags=pick['labels']; rows=list(map(np.array,pick['rows']))
            betas=pick['fixed_refinements'][-1]['beta']; entry['archived']=pick['indices']
        sources=[Source(tag,pr,row,v,a) for tag,row,v in zip(tags,rows,betas)]
        bases=[Basis(src,args.radial,args.order) for src in sources]; belt=Belt(a,c4,f4,c6,f6,f3); bound=10/Dmax
        entry.update(labels=tags,rows=[r.tolist() for r in rows],beta=list(map(float,betas)),
            half_width=a,centre_coefficients=[c4,f4,c6,f6,f3],source_seam_errors=[s.seam_error for s in sources],
            D_upper=Dmax,true_curvature_limit=bound,waist_cutoff=belt.smax)
        flat.save(args.output,out); J=[]; entry['full_spatial_jets']=[]; entry['forced_compatibilities']=[]
        gates=[]
        if args.selection=='symmetric':
            gates+=[float(geo['scaled_curvature'][0])<1,float(geo['macro_lower'][0])>=.3]
        for i,(basis,src) in enumerate(zip(bases,sources)):
            sign=1-2*i; q=src.q; v=src.v; tag=tags[i]; cov=[]
            for tol in (5e-11,7e-13):
                sc=pair.exact(tag,pr,q,v,tol,c4+sign*a*f4,sign*f4)
                th=pair.third(tag,pr,q,v,tol,c4+sign*a*f4,sign*f4,sign*a*f3,sign*f3,c6+sign*a*f6,sign*f6)
                r2=sc['R2']; a2=sc['sphere_A2']; r4=sc['R4forced']; a4=sc['sphere_A4_part']
                rel=[abs(r2)/(1+2*abs(a2)+abs(r2-2*a2)),abs(r4)/(1+4*abs(a4)+abs(r4-4*a4)),
                    abs(th['R32_true'])/(1+2*abs(th['A32'])+abs(th['F32'])+abs(th['regular_disk_Robin'])),
                    abs(th['R36_true'])/(1+6*abs(th['A36'])+abs(th['R36_true']-6*th['A36']))]
                cov.append(dict(tol=tol,relative=rel,raw=[r2,r4,th['R32_true'],th['R36_true']],third=th))
            entry['forced_compatibilities'].append(cov)
            g=Grid(basis,sampling(src,72,True),2*PI*np.arange(21)/21)
            co,report=projection(g,pr,sign,a,c4,f4,c6,f6,f3); J.append(co)
            ji=report['true_cubic_disk']; true_a=belt.c*min(.001,belt.smax/3)
            weighted=sum(true_a**k*max(rr['raw']) for k,rr in enumerate(ji['raw_Gram_coefficients'],1))
            ps=sum(true_a**k*x for k,x in enumerate(report['physical_pole_spreads'],1))/Dmax
            report.update(normalized_probe_amplitude=true_a,raw_jet_Gram_at_probe=weighted,raw_jet_spread_at_probe_over_D=ps)
            entry['full_spatial_jets'].append(report)
            gates.extend([max(cov[-1]['relative'])<=5e-7,
                max(abs(u-w) for u,w in zip(cov[0]['relative'],cov[-1]['relative']))<=5e-7,
                max(ji['relative_pole_spreads'])<=5e-6,max(x['relative'] for x in ji['raw_Gram_coefficients'])<=5e-6,
                weighted<=1e-6,ps<=1e-7])
            flat.save(args.output,out)
        accepted=all(gates); entry['accepted']=accepted; flat.save(args.output,out)
        print(json.dumps(dict(actual_entry=entry['beta'],accepted=accepted,upper_raw=entry['forced_compatibilities'][0][-1]['raw'],
          upper_spread=entry['full_spatial_jets'][0]['physical_pole_spreads'])),flush=True)
        if accepted: break
    if not accepted:
        out['status']='no candidate traversed the full spatial and true Robin entry tests'
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out); return
    out.update(status='entry checked on frozen material',labels=tags,rows=[r.tolist() for r in rows],beta=list(map(float,betas)),
       half_width=a,centre_coefficients=[c4,f4,c6,f6,f3],D_upper=Dmax,waist_cutoff=belt.smax)
    J=np.concatenate(J,axis=1); J=np.column_stack((J,np.zeros((3,4))))
    scale=max(2.,max(np.max(abs(j))**(1/(i+1)) for i,j in enumerate(J)))
    def anchor(s):
        t=belt.c*s/(1+(scale*belt.c*s)**4)**.25
        return t*J[0]+t*t*J[1]+t**3*J[2]
    def grids(n,r,extra=False):
        return [Grid(b,sampling(src,r,extra),2*PI*np.arange(n)/n) for src,b in zip(sources,bases)]
    coarse=grids(26,22); medium=grids(36,36)
    times=np.unique(np.r_[0.,min(belt.smax/3,.005),.0125,.035,.075,.125,.25,.375,.5,.625,.75,.875,1.])
    params=[]; out['anchor_projection_scale']=scale
    for j,s in enumerate(times):
        if j==0: x=0*J[0]; h1=[]; h2=[]
        else:
            prev=params[-1]; g=prev+anchor(s)-anchor(times[j-1])
            if j>=2:
                slope=(prev-params[-2])/(times[j-1]-times[j-2]); extra=prev+min(1.5*(times[j-1]-times[j-2]),s-times[j-1])*slope
                if s==1: extra[-4:]=0.
                n=bases[0].total; m=bases[1].total; outer_system.bound=bound
                choices=[prev,g,anchor(s),extra]; feasible=[]
                for v in choices:
                    try: rr=outer_system(coarse,belt,s,[v[:n],v[n:n+m]],v[-4:],False)[0]; feasible.append((rr@rr,v))
                    except ValueError: continue
                if feasible: g=min(feasible,key=lambda p:p[0])[1]
            if s==1: g=g.copy(); g[-4:]=0.
            x,h1=optimize(coarse,belt,float(s),g,bound,args.iterations); x,h2=optimize(medium,belt,float(s),x,bound,max(3,args.iterations//2))
        params.append(x); rec=dict(s=float(s),coarse=h1,medium=h2,actual=physical_checks(medium,belt,float(s),x,False))
        out['training'].append(rec); fn=dest/'two_cap_controls.npz'
        np.savez_compressed(fn,time=times[:len(params)],coefficients=np.stack(params),projected_jets=J,upper_knots=bases[0].knots,lower_knots=bases[1].knots)
        out['checkpoint']=dict(name=fn.name,sha256=hashlib.sha256(fn.read_bytes()).hexdigest())
        out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
        print(json.dumps(dict(s=float(s),gram=rec['actual']['max_Gram'],curv=rec['actual']['actual_principal_abs_max'])),flush=True)
    spline=CubicSpline(times,np.stack(params),axis=0,bc_type=((1,belt.c*J[0]),(2,0*J[0])))
    def clock(s):
        if s>=times[1]: return spline(s)
        u=s/times[1]; w=u**4*(35-84*u+70*u*u-20*u**3); a=belt.c*s
        physical=a*J[0]+a*a*J[1]+a**3*J[2]
        return physical+w*(spline(s)-physical)
    ts=np.unique(np.r_[times,(times[:-1]+times[1:])/2])
    for n,r in ((48,49),(72,73),(96,97)):
        checkgrids=grids(n,r,True); rec=dict(angle=n,meridian=[len(g.t) for g in checkgrids],rows=[])
        for s in ts: rec['rows'].append(dict(s=float(s),**physical_checks(checkgrids,belt,float(s),clock(s),s in (0.,.125,.5,1.))))
        out['fixed_evaluation'].append(rec); out['elapsed_ns']=time.perf_counter_ns()-start; flat.save(args.output,out)
    n=bases[0].total; m=bases[1].total
    for s in (0.,.0125,.125,.5,1.):
        x=clock(s); trace,_=belt.data(s,x[-4:])
        out['independent'].append(dict(s=s,caps=[independent(b,tr,c) for b,tr,c in zip(bases,trace,(x[:n],x[n:n+m]))]))
    last=belt.base.exact(1.,belt.base.uf)[0]; span=float(np.ptp(last[:,0]))
    out.update(status='finite position BVP completed',fixed_label_macro_lower=.718175/Dmax,terminal_waist_x_span=span,
               image_Hausdorff_lower=max(0,span-Dmax)/(2*Dmax),elapsed_ns=time.perf_counter_ns()-start); flat.save(args.output,out)


if __name__=='__main__':
    main()
