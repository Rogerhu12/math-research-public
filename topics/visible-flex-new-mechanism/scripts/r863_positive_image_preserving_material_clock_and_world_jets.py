"""R863 finite material diffeomorphism of one unchanged complete spatial image."""
from fractions import Fraction as Q
from math import comb
import numpy as np

TWO_JETS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def bernstein(r,M):
    if not isinstance(M,int) or M<0:raise ValueError('nonnegative Bernstein degree required')
    r=np.asarray(r,float)
    return np.stack([comb(M,j)*r**j*(1-r)**(M-j) for j in range(M+1)],axis=-1)


def Fourier(c,s):
    """Odd basis columns (constant, cos 1, sin 1, ...), all angles are raw radians."""
    coeff=np.asarray(c,float);s=np.asarray(s,float)
    if coeff.ndim!=2 or coeff.shape[1]%2!=1 or not np.isfinite(coeff).all():
        raise ValueError('need finite real full-angle coefficients')
    k=np.arange(1,(coeff.shape[1]+1)//2)
    E=np.exp(1j*s[...,None]*k)
    z=coeff[:,1::2]-1j*coeff[:,2::2]
    return np.stack([(E*(1j*k)**i)@z.T for i in range(3)]).real+np.stack([
        np.broadcast_to(coeff[:,0],s.shape+(len(coeff),)),np.zeros(s.shape+(len(coeff),)),
        np.zeros(s.shape+(len(coeff),))])


def wave(t,N):
    v=np.asarray(t,float);x=(v-.125)/.75
    u=np.clip(x,0.,1.);g=u*(1-u);d=1-2*u
    mask=(x>0)&(x<1)
    chi=64*g**3
    dx=192*g**2*d/.75
    ddx=np.where(mask,384*g*(d*d-g)/.75**2,0.)
    k=2*np.pi*N;y=k*v
    return np.stack((chi*np.sin(y)/k,dx*np.sin(y)/k+chi*np.cos(y),
                     ddx*np.sin(y)/k+2*dx*np.cos(y)-k*chi*np.sin(y)))


def contract(b,c):return np.sum(b*c,axis=-1)


class MaterialMap:
    """Coordinates are exact real polynomial/trigonometric/exp expressions in these binary data."""
    def __init__(self,N,amplitude,clock_logs):
        self.a=np.asarray(amplitude,float)
        self.g=np.asarray(clock_logs,float)
        if type(N) is not int or N<1 or self.a.ndim!=1 or self.g.ndim!=2 or not len(self.g) or self.a.size%2!=1 or self.g.shape[1]%2!=1:
            raise ValueError('positive integer N, real amplitude and a full rectangular log-density array required')
        if not (np.isfinite(self.a).all() and np.isfinite(self.g).all()):
            raise ValueError('all material coefficients must be finite')
        if np.any(self.g[-1]!=0):raise ValueError('the last interior log is the zero reference')
        self.N=N;self.M=len(self.g)+3
        # A rigorous input-only global angular lower bound from 2*pi>6.
        k=Q(0)
        for j in range(1,(len(self.a)+1)//2):
            k+=j*sum(abs(Q.from_float(float(v))) for v in self.a[2*j-1:2*j+1])
        self.guard=1-k/(6*N)
        if self.guard<=0:raise ValueError('the specified coefficient gate cannot certify the angular diffeomorphism')
        self.maxlog=max(sum(abs(Q.from_float(float(v))) for v in row) for row in self.g)

    def coefficient_receipt(self):
        from math import ceil
        # log lower on every interior density from (M-3)*exp(-G)/[(M-3)*exp(G)].
        return dict(N=self.N,M=self.M,angular_J_lower=[str(self.guard.numerator),str(self.guard.denominator)],
                    radial_J_lower_as_power_of_three=[3,-2*ceil(self.maxlog)],both_cylinder_end_two_jets_exact=True)

    def clocks(self,r,phi,direction=None):
        r,phi=np.broadcast_arrays(np.asarray(r,float),np.asarray(phi,float))
        if not np.all((r>=0)&(r<=1)) or not np.isfinite(phi).all():
            raise ValueError('finite material labels in the closed cylinder required')
        A=Fourier(self.a[None,:],phi)[...,0];G=Fourier(self.g,phi)
        probs=np.exp(G[0]-np.max(G[0],axis=-1,keepdims=True))
        probs/=probs.sum(axis=-1,keepdims=True)
        if np.any(probs<=0):raise FloatingPointError('floating density underflow in this positive real representation')
        p=(self.M-3)*probs
        mu=contract(probs,G[1])[...,None];sg=G[1]-mu
        p1=p*sg
        p2=p*(G[2]-contract(probs,G[2])[...,None]+sg**2-contract(probs,sg**2)[...,None])
        rows=np.zeros((3,)+r.shape+(self.M+1,));rows[0,...,[0,1,self.M-1,self.M]]=1.
        rows[...,2:-2]=np.stack([p,p1,p2]);b=bernstein(r,self.M)
        bs=bernstein(r,self.M-1)
        anti=np.flip(np.cumsum(np.flip(bernstein(r,self.M+1)[...,1:],axis=-1),axis=-1),axis=-1)/(self.M+1)
        t=contract(anti,rows[0]);rt=contract(b,rows[0]);pt=contract(anti,rows[1])
        rrt=self.M*contract(bs,np.diff(rows[0],axis=-1));rpt=contract(b,rows[1]);ppt=contract(anti,rows[2])
        ends=(r==0)|(r==1)
        t=np.where(ends,r,t);rt=np.where(ends,1.,rt);pt=np.where(ends,0.,pt)
        rrt=np.where(ends,0.,rrt);rpt=np.where(ends,0.,rpt);ppt=np.where(ends,0.,ppt)
        B=wave(t,self.N);z=phi+A[0]*B[0];zt=A[0]*B[1];zp=1+A[1]*B[0]
        if np.any(rt<=0) or np.any(zp<=0):raise FloatingPointError('failed numerical orientation on this grid')
        zr=zt*rt;zf=zt*pt+zp
        zrr=zt*rrt+A[0]*B[2]*rt**2
        zrf=zt*rpt+A[0]*B[2]*rt*pt+A[1]*B[1]*rt
        zff=zt*ppt+A[0]*B[2]*pt**2+2*A[1]*B[1]*pt+A[2]*B[0]
        result=dict(t=np.stack((t,rt,pt,rrt,rpt,ppt)),s=np.stack((z,zr,zf,zrr,zrf,zff)),actual_J=rt*zp)
        if direction is None:return result
        da,dg=(np.asarray(x,float) for x in direction)
        if da.shape!=self.a.shape or dg.shape!=self.g.shape or np.any(dg[-1]!=0):
            raise ValueError('direction must have the same full coefficients and fixed reference')
        L=Fourier(dg,phi);aa=Fourier(da[None,:],phi)[...,0]
        dl=L[0]-contract(probs,L[0])[...,None]
        dc=p*dl
        dc1=p1*dl+p*(L[1]-contract(probs,L[1]+sg*L[0])[...,None])
        all0=np.zeros_like(rows[0]);all1=np.zeros_like(rows[0])
        all0[...,2:-2]=dc;all1[...,2:-2]=dc1
        dt=np.where(ends,0.,contract(anti,all0));dtr=np.where(ends,0.,contract(b,all0))
        dtp=np.where(ends,0.,contract(anti,all1))
        ds=aa[0]*B[0]+zt*dt;dzt=aa[0]*B[1]+A[0]*B[2]*dt
        dzp=aa[1]*B[0]+A[1]*B[1]*dt
        result['dt']=np.stack((dt,dtr,dtp));result['ds']=np.stack((ds,dzt*rt+zt*dtr,dzt*pt+zt*dtp+dzp))
        return result


def world_six(source,c,*,delta_source=None):
    """source(t,s,orders) returns world-coordinate arrays in exactly the requested order."""
    t,rt,pt,rrt,rpt,ppt=c['t'];s,rs,ps,rrs,rps,pps=c['s']
    x,A,B,AA,AB,BB=np.asarray(source(t,s,TWO_JETS))
    def mul(k,v):return k[...,None]*v
    Yr=mul(rt,A)+mul(rs,B);Yp=mul(pt,A)+mul(ps,B)
    def second(i,j,p,q,a,b):
        return mul(i*j,AA)+mul(i*q+j*p,AB)+mul(p*q,BB)+mul(a,A)+mul(b,B)
    F=np.stack((x,Yr,Yp,second(rt,rt,rs,rs,rrt,rrs),
                second(rt,pt,rs,ps,rpt,rps),second(pt,pt,ps,ps,ppt,pps)))
    if 'dt' not in c and delta_source is None:return F
    u,ur,up=c.get('dt',np.zeros((3,)+t.shape));v,vr,vp=c.get('ds',np.zeros((3,)+s.shape))
    if delta_source is None:dX,dA,dB=np.zeros((3,)+x.shape)
    else:dX,dA,dB=np.asarray(delta_source(t,s,TWO_JETS[:3]))
    dX=dX+mul(u,A)+mul(v,B);dA=dA+mul(u,AA)+mul(v,AB);dB=dB+mul(u,AB)+mul(v,BB)
    dYr=mul(rt,dA)+mul(rs,dB)+mul(ur,A)+mul(vr,B)
    dYp=mul(pt,dA)+mul(ps,dB)+mul(up,A)+mul(vp,B)
    return F,np.stack((dX,dYr,dYp))


def three_grams(F,m,D,dF=None,dlogm=0.,dlogD=0.):
    """Broadcast m,D to the material grid before calling."""
    A,B=F[1:3];m=np.broadcast_to(np.asarray(m),A.shape[:-1]);D=np.broadcast_to(np.asarray(D),A.shape[:-1])
    if np.any(m<=0) or np.any(D<=0):raise ValueError('positive material speeds required')
    dot=lambda x,y:np.sum(x*y,axis=-1)
    vals=np.stack((dot(A,A)/m**2,dot(A,B)/(m*D),dot(B,B)/D**2))
    rows=vals-np.array([1.,0.,1.]).reshape((3,)+(1,)*m.ndim)
    if dF is None:return rows
    U,V=dF[1:3]
    change=np.stack((2*dot(U,A)/m**2,(dot(U,B)+dot(V,A))/(m*D),2*dot(V,B)/D**2))
    change[0]-=2*vals[0]*dlogm;change[1]-=vals[1]*(dlogm+dlogD);change[2]-=2*vals[2]*dlogD
    return rows,change
