"""First-order angular frames coupled to one free elliptic height, on a single shear.
Numerical development only. The stored controls are the actual finite states.
"""
import os, json, time, math, hashlib
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Legendre,Chebyshev
from scipy.special import eval_jacobi
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import cho_factor,cho_solve
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from actual_endpoints import phi,PARAMETERS
import directed_geometry as g

B=.5704;L=.2415*(1+PARAMETERS[0][3]);e=.332
b=.004;d=.00000294301450533
s=np.sqrt(1+b*b);c=np.sqrt(1+b*b+d*d);X=3.2
P=B*Polynomial([float(y) for y in phi])
P1=P.deriv()*Polynomial([1.,0.,-1.])
P2=P1.deriv()*Polynomial([1.,0.,-1.])
def ode(x,state):
    G,Gp,I,lh=state
    t=np.tanh(x);p=P(t)
    return [Gp,(p*p-.5*P1(t))*G,1/G**2,-2*p]
sol=solve_ivp(ode,(0.,27.),[1.,0.,0.,0.],method='DOP853',rtol=7e-14,atol=1e-15,max_step=.045,dense_output=True)
assert sol.success
rb=1/sol.sol(X)[0]
def jet(x):
    x=x[:,None];G,Gp,I,lh=sol.sol(x[:,0])[:,:,None]
    r=1/G;t=np.tanh(x);p=P(t);pp=P1(t);ppp=P2(t)
    h=np.exp(lh);u=Gp/G;up=p*p-.5*pp-u*u;upp=2*p*pp-.5*ppp-2*u*up
    w=u+p/2;wp=up+pp/2;wpp=upp+ppp/2
    a=r*h;am=-a*(u+2*p);amm=a*((u+2*p)**2-up-2*pp)
    f=h*w/L;fm=h*(wp-2*p*w)/L;fmm=h*(wpp-4*p*wp+(4*p*p-2*pp)*w)/L
    return [(r,a,f,L*I),(-u*r,am,fm,L*r*r),((u*u-up)*r,amm,fmm,-2*u*L*r*r)]
def p3(x,y,z):
    return np.stack(np.broadcast_arrays(x,y,z),axis=-1)
def dot(x,y):return np.sum(x*y,axis=-1)
def length(x):return np.sqrt(dot(x,x))
def mul(z,x):return z[...,None]*x
def det2(x,y):return x[...,0]*y[...,1]-x[...,1]*y[...,0]
def pair(row,q,k):
    r,a,f,z=row
    def cs(n):
        return n**k*np.cos(n*q+np.pi*k/2),n**k*np.sin(n*q+np.pi*k/2)
    z1,w1=cs(1);z2,w2=cs(2);z3,w3=cs(3)
    x=p3(r*z1,r*w1,z if not k else 0.)
    y=p3(e*a*(3*z1+z3)/4,e*a*(-3*w1+w3)/4,e*f*z2)
    p=x+y;m=x-y
    p0,p1,p2=np.moveaxis(p,-1,0);m0,m1,m2=np.moveaxis(m,-1,0)
    v=c*p0+d*m0
    return (p3((v+b*(m2-p2))/s,p1,(b*v+b*b*m2+p2)/s),p3((c*m0+d*p0)/s,m1,(b*v+s*s*m2)/s))
def geometry(x,q):
    j0,j1,j2=jet(x)
    return list(zip(pair(j0,q,0),pair(j1,q,0),pair(j0,q,1),pair(j2,q,0),pair(j1,q,1),pair(j0,q,2)))
def axis(data):
    pos,U,V,R,S,Y=data
    v=length(V);T=mul(1/v,V)
    a=dot(U,T);D0=U-mul(a,T);h=length(D0);D=mul(1/h,D0);N=np.cross(T,D)
    cp=length(T[...,:2]);alpha=np.arctan2(T[...,2],cp);th=np.arctan2(T[...,1],T[...,0])
    om=np.arctan2(N[...,2],D[...,2])
    def direction(Ui,Vi):
        vi=dot(T,Vi);Ti=mul(1/v,Vi-mul(vi,T))
        ai=dot(Ui,T)+dot(U,Ti)
        Bi=Ui-mul(ai,T)-mul(a,Ti)
        hi=dot(D,Bi);Di=mul(1/h,Bi-mul(hi,D))
        Ni=np.cross(Ti,D)+np.cross(T,Di)
        return (Ti[...,2]/cp,det2(T,Ti)/cp**2,
                (D[...,2]*Ni[...,2]-N[...,2]*Di[...,2])/cp**2,vi,ai,hi)
    rx=direction(R,S);rq=direction(S,Y)
    K=(dot(R,N)*dot(Y,N)-dot(S,N)**2)/(v*h)**2
    frame=np.stack([alpha,th,om,*rx[:3],*rq[:3]],axis=-1)
    intrinsic=np.stack([v,a,h,rq[4]-rx[3],rq[5],K],axis=-1)
    return frame,intrinsic
def dense(A):
    return A.reshape(-1,A.shape[-1])
def ref_frames(x,q):
    z,p=map(axis,geometry(x,q))
    err=np.max(abs(z[1]-p[1]))
    assert err<1e-8,err
    diff=p[0]-z[0]
    diff[...,:3]=np.arctan2(np.sin(diff[...,:3]),np.cos(diff[...,:3]))
    return dense(z[0]),dense(diff),dense(z[1])
def cap_data(rho,q):
    r=rho*rb
    x=np.array([brentq(lambda x:sol.sol(x)[0]*r0-1,X-1e-6,27.) for r0 in r])
    j0,j1,j2=jet(x);rp=j1[0];rpp=j2[0];r=r[:,None]
    caps=geometry(x,q)
    def chart(cap):
        pos,U,V,R,S,Y=cap
        u=U/rp[...,None];v=V/r[...,None]
        A=(R-rpp[...,None]*u)/rp[...,None]**2
        H=(S/rp[...,None]-v)/r[...,None]
        C=(Y+r[...,None]*u)/r[...,None]**2
        N=np.cross(u,v);J=dot(N,N);E=dot(u,u);F=dot(u,v);G=dot(v,v)
        def form(T):
            l=dot(N,T)
            return [l*N[...,2]/J,(G*dot(u,T)-F*dot(v,T))/J,
                    (E*dot(v,T)-F*dot(u,T))/J,l]
        aa,hh,cc=(form(T) for T in (A,H,C))
        KJ=(aa[-1]*cc[-1]-hh[-1]**2)/J
        base=np.stack([u[...,2],v[...,2],A[...,2],H[...,2],C[...,2]],axis=-1)
        intr=np.stack([G/J,-F/J,E/J,KJ,aa[1],aa[2],hh[1],hh[2],cc[1],cc[2]],axis=-1)
        return dense(base),dense(intr)
    (z0,i),(z1,l)=map(chart,caps)
    assert np.max(abs(i-l))<5e-8
    return z0,z1-z0,i
def jacobi_value(deg,m,t):
    def fn(i):
        if deg<i:return np.zeros_like(t)
        return math.prod((deg+m+k)/2 for k in range(1,i+1))*eval_jacobi(deg-i,i,m+i,2*t**2-1)
    f=fn(0);fp=fn(1)*4*t;fpp=fn(1)*4+fn(2)*16*t*t
    return t**m*f,t**m*fp+m*t**(m-1)*f,t**m*fpp+2*m*t**(m-1)*fp+m*(m-1)*t**(m-2)*f
def cap_basis(rho,q,mc,kc):
    t=rho[:,None];out=[]
    for m in range(mc+1):
        for k in range(kc):
            if m==k==0:continue
            f,p,jj=jacobi_value(k,m,t);co=np.cos(m*q);sn=-m*np.sin(m*q)
            scale=1./(1+m*m+(k+1)**3)
            L1=p*co/rb;L2=f*sn/(rb*t)
            R=jj*co/rb**2;S=(p-f/t)*sn/(t*rb**2)
            Y=(p-m*m*f/t)*co/(t*rb**2)
            out.append(np.stack([L1,L2,R,S,Y],axis=-1)*scale)
    return np.stack(out,axis=-1).reshape(-1,5,len(out))
def frame_basis(x,q,mx,kx):
    n=len(x)*len(q);out=[];t=x[:,None]/X
    for field in range(3):
        for m in range(0 if field==2 else 1,mx+1):
            free=(field==1)==(m%2==0)
            N=Legendre.basis(kx)
            top=N(2*t-1);topd=N.deriv()(2*t-1)*2/X
            for k in range(kx):
                basis=Legendre.basis(k)
                r=basis(2*t-1);rx=basis.deriv()(2*t-1)*2/X
                if not free:rx,r=rx*t+r/X,r*t
                else:
                    a=(-1)**(k+kx)*k*(k+1)/(kx*(kx+1))
                    r=r-a*top;rx=rx-a*topd
                p,pp=(np.cos(m*q),-m*np.sin(m*q)) if field==2 else (np.sin(m*q),m*np.cos(m*q))
                col=np.zeros((n,9))
                col[:,field]=(r*p).ravel()
                col[:,field+3]=(rx*p).ravel()
                col[:,field+6]=(r*pp).ravel()
                out.append(col/(1+m+k))
    return np.stack(out,axis=-1)


def field_local(y,g0):
    al,th,om,ax,tx,ox,aq,tq,oq=y
    v,a,h,B0,hq,K=g0
    ca,sa,co,so=j.cos(al),j.sin(al),j.cos(om),j.sin(om)
    m=sa*tq-oq
    # Closure components divided by v*h. The first is tangential.
    a0=(B0-h*(aq*co+ca*tq*so))/(v*h)
    a1=(a*aq+hq*co+h*m*so-v*ax)/(v*h)
    a2=(a*ca*tq+hq*so-h*m*co-v*ca*tx)/(v*h)
    kn=(aq*so-ca*tq*co)/v
    ell=(sa*tx-ox-a*m/v)/h
    gauss=kn*ell-(m/v)**2-K
    disc=j.sqrt((kn-ell)**2+4*(m/v)**2+1e-20)
    k1=(kn+ell+disc)/2;k2=(kn+ell-disc)/2
    return j.array([a0,a1,a2,gauss,k1,k2,ca])
def disk_local(y,g0):
    u,v,A,H,C=y
    a,b,c,KJ,r1,r2,s1,s2,t1,t2=g0
    A=A-u*r1-v*r2;H=H-u*s1-v*s2;C=C-u*t1-v*t2
    p=1-a*u*u-2*b*u*v-c*v*v
    row=(A*C-H*H)/KJ-p
    tr=a*A+2*b*H+c*C
    disc=j.sqrt(j.maximum(1e-18,tr**2-4*(A*C-H*H)*(a*c-b*b)))
    den=2*j.sqrt(j.maximum(.0001,p))
    return j.array([row,(tr+disc)/den,(tr-disc)/den,p])
def rim_local(y,g0):
    al,th,om=y[:3];u,v=y[9:11]
    a,b,c=g0[:3]
    # V is the angular derivative divided by rho*rb. D points inwards.
    return j.array([j.sin(al)-v*j.sqrt(c-b*b/a),j.cos(om)*j.cos(al)+(a*u+b*v)/j.sqrt(a),
                    j.sin(om)*j.cos(al)])
def make_fns(arm,levels):
    def f(y,g):
        a=arm(y,g);pos=lambda x:j.maximum(0.,x)
        if levels==0:
            return j.array([*a[:3],.024*a[3],.22*pos(a[4]-2.992),.22*pos(-2.992-a[5]),pos(.18-a[6])])
        if levels==1:
            return j.array([.45*a[0],.21*pos(a[1]+.014),.21*pos(-2.995-a[2]),2*pos(.025-a[3])])
        return j.array([2.5*a[0],2.5*a[1],1.5*pos(.135-a[2])])
    return tuple(jax.jit(jax.vmap(op)) for op in [arm,f,jax.jacfwd(f)])
ops=[make_fns(f,i) for i,f in enumerate([field_local,disk_local,rim_local])]
def kronmul(A,x):
    return (A.reshape(-1,A.shape[-1])@x).reshape(A.shape[:2])
def rowmax(x):
    return [float(np.max(np.abs(z))) for z in x.T]
def ranges(x):
    return [[float(np.min(z)),float(np.max(z))] for z in x.T]
def closure_vector(y,g0):
    al,th,om=y[:3];v,_,h=g0[:3]
    ca,sa,ct,st=j.cos(al),j.sin(al),j.cos(th),j.sin(th)
    w=field_local(y,g0)
    A,B,U=w[:3]
    return j.array([(A*ca-B*sa)*ct-U*st,(A*ca-B*sa)*st+U*ct,A*sa+B*ca])*v*h
closevec=jax.jit(jax.vmap(closure_vector))
closejac=jax.jit(jax.vmap(jax.jacfwd(closure_vector)))
def lifted(z,old,new):
    def labels(cfg):
        mx,kx,mc,kc,nt=cfg
        return [(d,m,k) for d in range(3) for m in range(0 if d==2 else 1,mx+1) for k in range(kx)]+[(3,m,k) for m in range(mc+1) for k in range(kc) if m+k]
    keys={v:i for i,v in enumerate(labels(new))}
    V=np.zeros((new[-1],len(keys)))
    I=[keys[l] for l in labels(old)]
    V[:old[-1],I]=z.reshape(old[-1],-1)
    assert np.array_equal(z,V[:old[-1],I].reshape(-1))
    return V.ravel()
def integrate_sum(W,P):
    nx=W.shape[1]
    return (W@P.reshape(nx,-1)).reshape(P.shape)
def pair_basis(x,q,mx,kx,co):
    xx=2*x/X-1
    t=xx[:,None]
    base=np.polynomial.legendre.legvander(xx,kx-1)
    D=np.stack([Legendre.basis(i).deriv()(xx)*2/X for i in range(kx)],axis=1)
    out=np.zeros((len(x),len(q),9));ctl=co.reshape(-1,kx)
    offset=0
    for field in range(3):
        m0=int(field!=2);end=offset+mx+1-m0
        mm=np.arange(m0,mx+1)[:,None]
        T=np.cos(mm*q) if field==2 else np.sin(mm*q)
        Q=-mm*np.sin(mm*q) if field==2 else mm*np.cos(mm*q)
        W=(ctl[offset:end]/(1+mm+np.arange(kx))).T
        val=base@W;dx=D@W
        fix=(field==1)!=(mm[:,0]%2==0)
        j1=np.arange(kx)
        a=(-1)**(j1+kx)*j1*(j1+1)/(kx*(kx+1))
        Z=a@W[:,~fix]
        N=Legendre.basis(kx)
        val[:,~fix]-=N(xx)[:,None]*Z
        dx[:,~fix]-=N.deriv()(xx)[:,None]*(2/X)*Z
        dx[:,fix]=dx[:,fix]*(1+t)/2+val[:,fix]/X
        val[:,fix]*=(1+t)/2
        out[:,:,field]=val@T;out[:,:,field+3]=dx@T;out[:,:,field+6]=val@Q
        offset=end
    return dense(out)

def project(z,old,new,t):
    xp=np.polynomial.chebyshev.chebvander(np.array([2*t-1]),old[-1]-1)[0]@z.reshape(old[-1],-1)
    N=old[1];B=(3*old[0]+1)*N;K=new[1]
    z1=lifted(xp,old[:-1]+(1,),new)
    n=(3*new[0]+1)*K
    orig=xp[:B].reshape(-1,N)
    M=z1[:n].reshape(-1,K)
    # Convert a previous factor x/X to a Legendre series before the Neumann projection.
    for field,off,start in [(0,0,1),(2,2*old[0],0)]:
        for m in range(1,old[0]+1,2):
            oldi=off+m-start;newi=(0 if field==0 else 2*new[0])+m-start
            a=orig[oldi]/(1+m+np.arange(N))
            p=np.polynomial.legendre.legmul(a,[.5,.5])
            M[newi,:]=0.;M[newi,:len(p)]=p*(1+m+np.arange(len(p)))
    return z1
def cartesian(y,g0):
    al,th,om=y[:3]
    ca,sa,ct,st,co,so=j.cos(al),j.sin(al),j.cos(th),j.sin(th),j.cos(om),j.sin(om)
    T=j.array([ca*ct,ca*st,sa])
    D=j.array([-sa*ct*co-st*so,-sa*st*co+ct*so,ca*co])
    return T,g0[1]*T+g0[2]*D
def physical(y,g0):
    T,H=cartesian(y,g0)
    U=y[9:]
    return j.array([j.dot(H,U)/j.linalg.norm(H),2*j.dot(T,U)+j.dot(U,U)])
def physical_rim(y,g0):
    T,H=cartesian(y,g0)
    V=T+y[9:12];V=V/j.linalg.norm(V)
    D=H-V*j.dot(H,V);D=D/j.linalg.norm(D)
    a,b,c=g0[6:9];u,v=y[12:14]
    return j.array([V[2]-v*j.sqrt(c-b*b/a),D[2]+(a*u+b*v)/j.sqrt(a),j.maximum(0.,.17-j.cross(V,D)[2])])
def pairs(func):
    return [jax.jit(jax.vmap(f)) for f in (func,jax.jacfwd(func))]
phys,physD=pairs(physical)
rim,rimD=pairs(physical_rim)
def frame_vectors(y,g):return cartesian(y,g)[0]*g[0]
waist,waistD=pairs(frame_vectors)
def chord_params(mx,kx):
    q=np.pi*(np.arange(132)+.5)/132
    odd=np.arange(1,132,2)
    wt=(-2./132)*(np.sin(q[:,None]*odd)@(1./odd))
    data=ref_frames(np.array([0.]),q)
    return wt,data,frame_basis(np.array([0.]),q,mx,kx)

class Model:
    def __init__(self,config,dims,verify=False):
        mx,kx,mc,kc,self.nt=config
        nx,nq,nc,nt=dims
        self.q=np.pi*(np.arange(nq)+(.31 if verify else .5))/nq
        self.x=(1-np.cos(np.pi*np.arange(nx)/(nx-1)))*X/2
        rho=np.r_[.5+.5*np.polynomial.legendre.leggauss(nc-1)[0],1.]
        self.t=np.array([phase])
        self.shape=nx,nq
        self.chord=chord_params(mx,kx)
        signs=2*self.x/X-1
        M=np.polynomial.chebyshev.chebvander(signs,nx-1)
        self.W=np.stack([Chebyshev.basis(i).integ(lbnd=-1)(signs)*X/2 for i in range(nx)],axis=1)@np.linalg.inv(M)
        self.z=ref_frames(self.x,self.q)
        self.y=cap_data(rho,self.q)
        Q=frame_basis(self.x,self.q,mx,kx);P0=cap_basis(rho,self.q,mc,kc)
        self.nf=Q.shape[-1];self.nc=P0.shape[-1];self.n=self.nf+self.nc
        self.coeff=np.polynomial.chebyshev.chebvander(2*self.t-1,self.nt-1)*(4*self.t*(1-self.t))[:,None]
        U=np.zeros((nq,14,self.n));U[:,:9,:self.nf]=Q[-nq:];U[:,9:,self.nf:]=P0[-nq:]
        self.Z=Q;self.P=P0
        self.blocks=[(slice(0,self.nf),self.z[2],Q),(slice(self.nf,None),self.y[2],P0),(slice(None),self.y[2][-nq:],U)]
        self.scale=[1/np.sqrt(len(G)) for sl,G,Y in self.blocks]
    def state(self,t,w):
        frame=self.z[0]+t*self.z[1]+kronmul(self.Z,w[:self.nf])
        cap=self.y[0]+t*self.y[1]+kronmul(self.P,w[self.nf:])
        n=len(self.q)
        return [frame,cap,np.column_stack([frame[-n:],cap[-n:]])]
    def feature(self,i,t,w,raw=False,normal=False):
        fields,cap,joined=self.state(t,w)
        v=self.z[2][:,0];G=self.z[2];n=len(self.q);U=self.y[2]
        if raw:
            return [ranges(np.asarray(ops[k][0](Y,block[1]))) for k,(block,Y) in enumerate(zip(self.blocks,[fields,cap,joined]))]
        rows=[];sl=slice(0,self.nf);disk=slice(self.nf,None);all_=slice(None)
        if normal:
            A=np.zeros((self.n,self.n));gvec=np.zeros(self.n)
        def term(r,J,weight,s):
            rows.append((r*weight).ravel())
            if normal:
                J=J.reshape(-1,J.shape[-1])*weight
                A[s,s]+=J.T@J;gvec[s]+=J.T@rows[-1]
        local=ops[0]
        term(np.asarray(local[1](fields,G)),np.asarray(local[2](fields,G))@self.Z if normal else None,reg*self.scale[0],sl)
        local=ops[1]
        term(np.asarray(local[1](cap,U)),np.asarray(local[2](cap,U))@self.P if normal else None,reg*self.scale[1],disk)
        C=integrate_sum(self.W,np.asarray(closevec(fields,G)))/v[:,None]
        dC=integrate_sum(self.W,np.asarray(closejac(fields,G))@self.Z)/v[:,None,None] if normal else None
        term(C,dC,1.6*reg*self.scale[0],sl)
        lhs=np.column_stack([fields,C])
        J=None
        if normal:
            grad=np.asarray(physD(lhs,G))
            J=grad[:,:,:9]@self.Z+grad[:,:,9:]@dC
        term(np.asarray(phys(lhs,G)),J,self.scale[0],sl)
        rhs=np.column_stack([lhs[-n:],cap[-n:]])
        bdy=np.column_stack([G[-n:],U[-n:]])
        if normal:
            g=np.asarray(rimD(rhs,bdy))
            J=np.concatenate([g[:,:,:9]@self.Z[-n:]+g[:,:,9:12]@dC[-n:],g[:,:,12:]@self.P[-n:]],axis=-1)
        term(np.asarray(rim(rhs,bdy)),J,(.15+reg)*self.scale[2],all_)
        wt,(start,delta,angle),basis=self.chord
        yt=start+t*delta+kronmul(basis,w[sl])
        pos=wt@np.asarray(waist(yt,angle))
        R=np.linalg.norm(pos)
        if normal:
            hj=np.einsum('n,nij->ij',wt,np.asarray(waistD(yt,angle))@basis)
            J=(pos@hj/R).reshape(1,1,-1)
        term(np.array([R-mark]),J,1.2,sl)
        r=np.concatenate(rows)
        if not np.isfinite(r).all():raise ValueError('nonfinite metric')
        return (r,A,gvec) if normal else r
    def residual(self,x,normal=False):
        X=x.reshape(self.nt,self.n)
        if normal:
            A=np.zeros((x.size,x.size));grad=np.zeros(x.size)
        rows=[]
        for i,(t,cc) in enumerate(zip(self.t,self.coeff)):
            out=self.feature(i,t,cc@X,normal=normal)
            if normal:
                r,B,g0=out
                A+=np.kron(np.outer(cc,cc),B)
                grad+=np.kron(cc,g0)
            else:r=out
            rows.append(r)
        r=np.concatenate(rows)
        return (r,A,grad) if normal else r
    def diagnostics(self,x):
        a=[]
        for t,cc in zip(np.r_[0.,self.t,1.],np.vstack([np.zeros(self.nt),self.coeff,np.zeros(self.nt)])):
            a.append(self.feature(0,t,cc@x.reshape(self.nt,self.n),raw=True))
        def reduce(k,entries):
            b=np.array([a0[k] for a0 in entries])
            return np.column_stack([b[:,:,0].min(axis=0),b[:,:,1].max(axis=0)]).tolist()
        return dict(interior=[reduce(i,a[1:-1]) for i in range(3)],ends=[reduce(i,[a[0],a[-1]]) for i in range(3)])
def field_vectors(f):
    al,th,om,ax,tx,ox,aq,tq,oq=np.moveaxis(f,-1,0)
    ca,sa,co,so=np.cos(al),np.sin(al),np.cos(om),np.sin(om)
    t=p3(ca*np.cos(th),ca*np.sin(th),sa)
    w=p3(-sa*np.cos(th),-sa*np.sin(th),ca)
    u=p3(-np.sin(th),np.cos(th),0.)
    D=mul(co,w)+mul(so,u)
    return t,w,u,D
def derivative_q(a):
    n=a.shape[1];k=np.fft.fftfreq(n,1/n)
    return np.fft.ifft(np.fft.fft(a,axis=1)*(1j*k[None,:,None]),axis=1).real
def integrated(x,config,nx,nq,ts):
    # Develop the actual shoulder from the waist by the longitudinal vector and
    # independently recover its angular derivative by periodic differentiation.
    mx,kx,mc,kc,nt=config
    q=2*np.pi*np.arange(nq)/nq
    r=-np.cos(np.pi*np.arange(nx)/(nx-1));xx=X*(r+1)/2
    frame,delta,gin=ref_frames(xx,q)
    ncoef=(3*mx+1)*kx
    M=np.polynomial.chebyshev.chebvander(r,nx-1)
    mi=np.linalg.inv(M)
    Int=np.stack([Chebyshev.basis(i).integ(lbnd=-1)(r)*X/2 for i in range(nx)],axis=1)@mi
    Der=np.stack([Chebyshev.basis(i).deriv()(r)*2/X for i in range(nx)],axis=1)@mi
    v,a,h,*_=gin.T
    out=[]
    for t in ts:
        cc=np.polynomial.chebyshev.chebvander(np.array([2*t-1]),nt-1)[0]*4*t*(1-t)
        w=cc@x.reshape(nt,-1)
        raw=frame+t*delta
        raw+=pair_basis(xx,q,mx,kx,w[:ncoef])
        T,W,U,D=field_vectors(raw)
        Fx=(mul(a,T)+mul(h,D)).reshape(nx,nq,3)
        V=mul(v,T).reshape(nx,nq,3);k=np.fft.fftfreq(nq,1/nq)
        spec=np.fft.fft(V[0],axis=0);spec[0]=0.;k[0]=1
        curve=np.fft.ifft(spec/(1j*k[:,None]),axis=0).real
        F=curve[None]+(Int@Fx.reshape(nx,-1)).reshape(nx,nq,3)
        Fq=derivative_q(F)
        Fxx=(Der@Fx.reshape(nx,-1)).reshape(nx,nq,3)
        Fxq=derivative_q(Fx);Fqq=derivative_q(Fq)
        E=(a*a+h*h).reshape(nx,nq);G=(v*v).reshape(nx,nq)
        mixed=(a*v).reshape(nx,nq)
        errors=np.stack([dot(Fx,Fx)/E-1,(dot(Fx,Fq)-mixed)/np.sqrt(E*G),dot(Fq,Fq)/G-1],axis=-1)
        N=np.cross(Fq,Fx);J=dot(N,N);N=N/np.sqrt(J[...,None])
        ell=dot(Fxx,N);m=dot(Fxq,N);kn=dot(Fqq,N)
        tr=(ell*dot(Fq,Fq)+kn*dot(Fx,Fx)-2*m*dot(Fx,Fq))/J
        kap=(np.abs(tr)+np.sqrt(np.maximum(0,tr**2-4*(ell*kn-m*m)/J)))/2
        weight=np.array([1.,1.,.12])
        output=dict(t=float(t),gram=rowmax(errors.reshape(-1,3)),principal=float(np.max(kap)),
                    mixedArea=float(np.min(np.sqrt(J/(E*G)))),weightedSupportMargin=float(np.min(dot(F*weight,N)-.33134*dot(N*weight,N))),
                    maxAngularGap=float(np.max(length(Fq-V))),waistPeriod=float(2*np.pi*np.linalg.norm(V[0].mean(axis=0))))
        def refl(array,sign):
            p=array[0];return float(np.max(abs(p+sign*np.roll(p,nq//2,axis=0))))
        output['waistSeams']=[refl(A,sgn) for A,sgn in zip([F,Fx,Fq,Fxx,Fxq,Fqq],[1,-1,1,1,-1,1])]
        output['halfChord']=float(np.linalg.norm(F[0,0]-F[0,nq//2])/2)
        output['waistSpan']=float(np.ptp(F[0,:,2]))
        if t in (0.,1.):
            phys=geometry(xx,q)[int(t)][0]
            output['endpointPosition']=float(length(phys-F).max())
        out.append(output)
    return out


def main():
    index=int(os.environ['SECTION'])
    global phase,mark,reg
    phase=[.5,.125,1/24,.5][index]
    reg=[.08,.12,.12,.025][index]
    radii=[float(np.linalg.norm(item[0][0,0])) for item in geometry(np.array([0.]),np.array([0.]))]
    mark=(1-phase)*radii[0]+phase*radii[1]
    cfg,fit,limit=(((19,18,17,9,1),(39,55,23,1),30) if index!=3 else ((27,24,21,11,1),(47,69,29,1),28))
    init=dict(mark=mark,ends=radii,reg=reg,phase=phase,word=index,config=cfg,fit=fit,b=b,d=d,L=L,stepsRequested=limit)
    print('PROFILE_SYSTEM',json.dumps(init),flush=True)
    model=Model(cfg,fit)
    import urllib.request, zipfile,io
    which,sha,paid=[[16509371425,"4f5b1860271276611a0f8b4b1ce8e79b0a9edae14eb0f20377f9b2d710c7078c",24],[16509761228,"03ebc330ddcf3928cd18cfb7ae2423804b3f46b2dcbd79f7ecf44c720ed887bc",22],[16509526188,"00bc2eb90de80b099ff39e73f07424da01fcdbc672c570c20adbca0eac139748",16],[16509351435,"b9437eb1b3ac9fb9ba25aefe183d60ab021fc261b8c64ec5a74ae6ef58eb556c",23]][index]
    req=urllib.request.Request("https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/%d/zip"%which,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"]})
    class RemoveAuth(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k):
            r=super().redirect_request(*a,**k)
            if r:r.remove_header("Authorization")
            return r
    with urllib.request.build_opener(RemoveAuth()).open(req,timeout=60) as resp: data=resp.read()
    assert hashlib.sha256(data).hexdigest()==sha
    ar=zipfile.ZipFile(io.BytesIO(data))
    for name in ('coupled-state.npz','coupled-progress.json'):
        assert ar.getinfo(name).file_size<200000
        Path(name).write_bytes(ar.read(name))
    history=json.loads(Path('coupled-progress.json').read_text())['history']
    with np.load('coupled-state.npz',allow_pickle=False) as rec:
        z=rec['controls']
        assert len(history)==rec['paid']==paid and np.array_equal(cfg,rec['config']) and d==rec['d']
    pin0=integrated(z,cfg,83,256,[phase])[0]
    print('UNPINNED_MATERIAL',json.dumps(pin0),flush=True)
    print('EXPANDED',z.size,history[-1],flush=True)
    xm=np.linspace(0,X,19);qm=np.linspace(0,np.pi,31)
    c0=z[:model.nf]
    assert np.max(abs(pair_basis(xm,qm,*cfg[:2],c0)-kronmul(frame_basis(xm,qm,*cfg[:2]),c0)))<5e-11
    st=time.monotonic()
    damping=.00001;history=[]
    def save():
        np.savez_compressed('coupled-state.npz',controls=z,config=cfg,fit=fit,d=d,limit=limit,paid=len(history),damping=damping)
        Path('coupled-progress.json').write_text(json.dumps(dict(init=init,history=history))+'\n')
    save()
    r,A,grad=model.residual(z,True)
    vec=np.random.default_rng(418+index).normal(size=z.shape)
    vec/=np.linalg.norm(vec)
    checks=[]
    for eps in (2e-5,2e-6,2e-7):
        diff=(model.residual(z+eps*vec)-model.residual(z-eps*vec))/(2*eps)
        checks.append([eps,float(abs(np.dot(r,diff)-grad@vec)/(1+abs(grad@vec))),float(abs(diff@diff-vec@A@vec)/(1+diff@diff))])
    print('DIFFERENTIAL',checks,flush=True)
    before=model.diagnostics(z)
    print('UNFIT',json.dumps(before),flush=True)
    if max(checks[-1][1:])>5e-6 or max(max(abs(x) for x in row) for row in before['ends'][0][:4]+before['ends'][1][:1]+before['ends'][2][:2])>5e-7:
        raise ArithmeticError('endpoint or differential check')
    for it in range(limit):
        if it:r,A,grad=model.residual(z,True)
        diag=np.maximum(A.diagonal(),1.e-7)
        rr=float(r@r);accepted=False
        for attempt in range(18):
            B0=A.copy();B0.flat[::B0.shape[0]+1]+=damping*diag
            p=cho_solve(cho_factor(B0,lower=True,overwrite_a=True),-grad)
            norm=np.sqrt(diag@(p*p))
            p*=min(1.,1./max(1.e-15,norm))
            trial=model.residual(z+p);new=float(trial@trial)
            pred=-2*grad@p-p@A@p
            ratio=float((rr-new)/max(1.e-30,pred))
            if new<rr and pred>0:
                z=z+p
                damping=max(5e-12,damping*(.35 if ratio>.80 else 1.8 if ratio<.20 else 1.))
                accepted=True
                break
            damping*=6
        print('ACCEPT',it+1,accepted,rr,new,ratio,damping,attempt+1,round(time.monotonic()-st,3),flush=True)
        if not accepted:
            print('EXHAUSTED_DECREASE',it,damping,flush=True);break
        history.append(dict(step=it+1,squared=new,predicted=float(pred),ratio=ratio,mu=damping,trial=attempt+1));save()
    fitted=model.diagnostics(z)
    print('FIT_NORM',np.linalg.norm(model.residual(z)),flush=True)
    del model,A,grad
    check=(51,81,29,1) if index!=3 else (65,97,37,1)
    other=Model(cfg,check,True)
    val=other.diagnostics(z)
    print('INDEPENDENT_NORM',np.linalg.norm(other.residual(z)),flush=True)
    print('VERIFIED_FIELDS',json.dumps(val),flush=True)
    grid=(101,320) if index!=3 else (129,384)
    cart=integrated(z,cfg,*grid,np.array([0.,phase,1.]))
    for k in cart:print('ACTUAL_ANNULUS',json.dumps(k),flush=True)
    report=dict(init=init,differential=checks,initial=before,final=fitted,independent=val,checkShape=check,cartesianGrid=grid,actual=cart,history=history,
        stateHash=hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest())
    Path('coupled-report.json').write_text(json.dumps(report)+'\n')
    print('FINISHED_COUPLED',len(history),report['stateHash'],flush=True)
if __name__=='__main__':main()
