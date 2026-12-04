"""One C2 four-quadrant position with both full mirror curvature traces at every meridian station."""
import json
from functools import lru_cache
from fractions import Fraction
import numpy as np
from numpy.polynomial import Polynomial as Poly
from numpy.polynomial.legendre import leggauss


def product(x,y):
    return np.stack((x[0]*y[0],x[1]*y[0]+x[0]*y[1],x[2]*y[0]+2*x[1]*y[1]+x[0]*y[2]))


def reciprocal(x):
    v=1/x[0];v1=-x[1]*v*v
    return np.stack((v,v1,-v*(x[2]*v+2*x[1]*v1)))


def cut(y):
    """Increasing quintic step, including the flat continuations."""
    z=np.clip(y,0,1);inside=(y>0)&(y<1)
    return np.stack((z**3*(10+z*(-15+6*z)),30*z*z*(1-z)**2*inside,60*z*(1-z)*(1-2*z)*inside))


class MirrorLift:
    def __init__(self,archive,angular_width=.32,width_ratio=.28,quadrature=32):
        self.L=float(archive['L']);self.knot=self.L*archive['spans']
        self.width=float(angular_width);self.ratio=float(width_ratio)
        if not (0<self.width<np.pi/4 and 0<self.ratio<.45):raise ValueError('The two mirror or corner neighborhoods overlap')
        D=json.loads(str(archive['data']));ref=json.loads(str(archive['rational_radius_definition']))
        self.p0=float(Fraction(ref['p0']));self.v0=float(Fraction(ref['v0']))
        m=len(self.knot);self.a=np.array([float(Fraction(x)) for x in ref['a']])
        self.b=archive['coefficients'][m:3*m].reshape(2,m);self.c=archive['long_short_carriers'];self.w=archive['weights_w']
        theta=np.array([q['angle'] for q in D['ports'][0]]);G=np.array([q['position'] for q in D['ports'][0]])
        self.donor_data=D;self.height=float(archive['height']);self.q,self.wq=leggauss(quadrature)
        self.spans=[];p,dp=self.p0,self.v0
        for j,ds in enumerate(np.diff(self.knot)):
            def line(v):return Poly([v[j],(v[j+1]-v[j])/ds])
            w=line(self.w);a=line(self.a);c=[line(v) for v in self.c];b=[line(v) for v in self.b]
            acc=w*c[0]*c[1]*a;P=acc.integ(2,k=[dp,p])
            M=[(w*c[i]*b[i]).integ(k=[theta[i]]) for i in range(2)]
            record=dict(p=P,angles=M,ell_numerators=[-c[1-i]*a for i in range(2)],b=b,G=G.copy())
            self.spans.append(record);G=G+self.increment(j,ds)
            p,dp=P(ds),P.deriv()(ds);theta=np.array([v(ds) for v in M])
        self.end=G
        self.knot_sizes=np.r_[0.,np.minimum(np.diff(self.knot)[:-1],np.diff(self.knot)[1:]),0.]
        self.endjets={}
        for k in range(1,m-1):
            for j in (k-1,k):
                self.endjets[k,j]=self.trace(self.knot[k],j)[2]

    def increment(self,j,d):
        state=self.spans[j];y=d*(1+self.q)/2
        a=np.array([v(y) for v in state['angles']])
        return np.stack((np.sin(a)@self.wq,np.cos(a)@self.wq),axis=1)*(d/2)

    @staticmethod
    def jet(poly,s):
        return np.array([poly.deriv(i)(s) for i in range(3)])

    @lru_cache(maxsize=4096)
    def trace(self,s,j):
        v=self.spans[j];d=s-self.knot[j];P=self.jet(v['p'],d);Ps=self.jet(v['p'].deriv(),d)
        theta=np.stack([self.jet(q,d) for q in v['angles']],axis=1)
        T=np.stack((np.sin(theta[0]),np.cos(theta[0])),axis=1)
        N=np.stack((T[:,1],-T[:,0]),axis=1);f=theta[1,:,None];g=theta[2,:,None]
        tj=np.stack((T,f*N,g*N-f*f*T));nj=np.stack((N,-f*T,-g*T-f*f*N))
        G=np.stack((v['G']+self.increment(j,d),T,f*N))
        along=-product(P,Ps)[:,None,None]
        # P^2 ell_i=P*(-c_other*a)/b_i, in the signed physical plane normal convention.
        across=np.stack([product(P,product(self.jet(num,d),reciprocal(self.jet(b,d))))
                         for num,b in zip(v['ell_numerators'],v['b'],strict=True)],axis=1)[:,:,None]
        ideal=product(along,tj)+product(across,nj)
        baseline=np.stack((2*P[:,None]-3*G[:,:,0],-2*(G[:,:,1]-G[:,::-1,1])),axis=-1)
        return P,G,ideal-baseline

    @lru_cache(maxsize=4096)
    def side_trace(self,s,j,k):
        # Use the genuine branch on its own half. On the opposite half use its quadratic
        # Taylor extension, so no continuation of a small positive denominator is required.
        d=s-self.knot[k]
        if (j==k and d>=0) or (j==k-1 and d<=0):return self.trace(s,j)[2]
        E=self.endjets[k,j]
        return np.stack((E[0]+d*E[1]+d*d*E[2]/2,E[1]+d*E[2],E[2]))

    def smooth_difference(self,s,w,axis,D):
        """Return D,Ds,Dw,Dss,Dsw,Dww inside an angular collar (positive distance w)."""
        zero=np.zeros(2);base=np.stack((D[0,axis],D[1,axis],zero,D[2,axis],zero,zero))
        if w<=0 or self.width<=w:return base
        i=int(np.searchsorted(self.knot,s));i=min(max(i,1),len(self.knot)-1)
        k=min((i-1,i),key=lambda j:abs(s-self.knot[j]))
        scale=self.ratio*self.knot_sizes[k]/self.width
        if scale<=0 or abs(s-self.knot[k])>=scale*w:return base
        y=.5+(s-self.knot[k])/(2*scale*w);q,q1,q2=cut(np.array(y))
        ys=.5/(scale*w);yw=-(y-.5)/w
        qs=q1*ys;qw=q1*yw;qss=q2*ys*ys;qsw=q2*ys*yw-q1*ys/w
        qww=q2*yw*yw-2*q1*yw/w
        A=self.side_trace(s,k-1,k)[:,axis];B=self.side_trace(s,k,k)[:,axis]-A
        return np.stack((A[0]+q*B[0],A[1]+q*B[1]+qs*B[0],qw*B[0],
            A[2]+q*B[2]+2*qs*B[1]+qss*B[0],qw*B[1]+qsw*B[0],qww*B[0]))

    def quadrant(self,s,u):
        j=min(max(0,int(np.searchsorted(self.knot,s,side='right')-1)),len(self.spans)-1)
        P,G,D=self.trace(s,j);out=np.zeros((6,3))
        for t,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            x,y=G[a,:,0];z0,z1=G[a,:,1]
            out[t,0]=((3*x+P[a])*np.cos(u+b*np.pi/2)+(x-P[a])*3**b*np.cos(3*u+b*np.pi/2))/4
            out[t,1]=((3*y+P[a])*np.sin(u+b*np.pi/2)+(P[a]-y)*3**b*np.sin(3*u+b*np.pi/2))/4
            out[t,2]=((z0+z1 if b==0 else 0)+(z0-z1)*2**b*np.cos(2*u+b*np.pi/2))/2
        for i,w in enumerate((u,np.pi/2-u)):
            if w<0 or w>=self.width:continue
            v,v1,v2=cut(np.array(w/self.width));h=1-v;h1=-v1/self.width;h2=-v2/self.width**2
            f=w*w*h/2;df=w*h+w*w*h1/2;ddf=h+2*w*h1+w*w*h2/2
            q,qs,qw,qss,qsw,qww=self.smooth_difference(s,w,i,D)
            sign=1-2*i;delta=np.stack((f*q,f*qs,sign*(df*q+f*qw),f*qss,sign*(df*qs+f*qsw),ddf*q+2*df*qw+f*qww))
            out[:,i]+=delta[:,0];out[:,2]+=delta[:,1]
        return out

    def rim(self,side,angles):
        """All nine terminal derivatives. At either radial endpoint each switch neighborhood is disjoint."""
        s=self.knot[-1] if side else 0.;j=len(self.spans)-1 if side else 0
        P,G,D=self.trace(s,j);out=np.zeros((3,3,len(angles),3))
        for iu,angle in enumerate(angles):
            a=float(angle%(2*np.pi));q=min(3,int(a/(np.pi/2)))
            u=(a-q*np.pi/2) if q%2==0 else ((q+1)*np.pi/2-a)
            xyz=np.array([1 if q in (0,3) else -1,1 if q in (0,1) else -1,1]);eta=1 if q%2==0 else -1
            for i in range(3):
                A,V=G[i,:,0];z0,z1=G[i,:,1]
                for k in range(3):
                    v=np.array([((3*A+P[i])*np.cos(u+k*np.pi/2)+(A-P[i])*3**k*np.cos(3*u+k*np.pi/2))/4,
                        ((3*V+P[i])*np.sin(u+k*np.pi/2)+(P[i]-V)*3**k*np.sin(3*u+k*np.pi/2))/4,
                        ((z0+z1 if k==0 else 0)+(z0-z1)*2**k*np.cos(2*u+k*np.pi/2))/2])
                    for axis,w in enumerate((u,np.pi/2-u)):
                        if w>=self.width:continue
                        l,l1,l2=cut(np.array(w/self.width));h=1-l;hs=-l1/self.width;hss=-l2/self.width**2
                        f=(w*w*h/2,w*h+w*w*hs/2,h+2*w*hs+w*w*hss/2)[k]*(1-2*axis)**k
                        v[axis]+=f*D[i,axis,0];v[2]+=f*D[i,axis,1]
                    out[i,k,iu]=v*xyz*eta**k
        return out

    def jets(self,stations,angles):
        # Mirror both the physical vector and odd angular derivative columns.
        values=np.empty((6,len(stations),len(angles),3))
        for k,u in enumerate(angles):
            a=float(u%(2*np.pi));q=min(3,int(a/(np.pi/2)))
            b=(a-q*np.pi/2) if q%2==0 else ((q+1)*np.pi/2-a)
            xyz=np.array([1 if q in (0,3) else -1,1 if q in (0,1) else -1,1])
            eta=1 if q%2==0 else -1
            for j,s in enumerate(stations):
                values[:,j,k]=self.quadrant(float(s),b)*xyz*np.array([1,1,eta,1,eta,1])[:,None]
        return values
