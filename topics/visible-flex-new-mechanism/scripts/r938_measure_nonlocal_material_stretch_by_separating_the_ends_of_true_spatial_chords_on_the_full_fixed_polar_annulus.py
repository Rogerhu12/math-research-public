"""Necessary chord lengths for any whole-sphere realization of a prescribed rotational metric.

Every path remaining in a radial band has length at least its flat-cylinder comparison
length there. Paths reaching either edge pay the two radial distances to that edge.
The bound therefore allows shortcuts over either pole or across the equatorial waist.
"""
from fractions import Fraction
import numpy as np
from flint import arb, fmpq

def exact(x):
    z=Fraction(float(x))
    return arb(fmpq(z.numerator,z.denominator))

def radial_boxes(model,step=128):
    x=np.unique(np.r_[model.rk,np.linspace(0,1,step+1)])
    lo=[];hi=[]
    for a,b in zip(x,x[1:]):
        i=np.searchsorted(model.old.rk,(a+b)/2,side='right')-1
        left=exact(model.old.rk[i]);dx=exact(model.old.rk[i+1])-left
        h=dx*exact(model.L);v=exact(model.old.V[i]);p=exact(model.old.P[i])
        z=((exact(a)-left)/dx).union((exact(b)-left)/dx)
        coeff=model.old.poly[i]
        A=arb(0)
        for j in range(len(coeff)-1,-1,-1):
            A=A*z+exact(coeff[j])/((j+1)*(j+2))
        old=p+h*z*v-(h*z)**2*A
        q=exact(model.hyp.q)
        t=q*exact(model.L)*exact(a).union(exact(b))
        hyp=exact(model.hyp.p0)*t.cosh()+exact(model.hyp.v0)*t.sinh()/q
        # The product interpolation weight is the clamped fifth degree smoothstep, in [0,1].
        val=hyp if b<=model.xh else old if a>=model.return_at else hyp.union(old)
        lo.append(float(np.nextafter(float(val.lower()),-np.inf)))
        hi.append(float(np.nextafter(float(val.upper()),np.inf)))
    lower=np.asarray(lo);upper=np.asarray(hi)
    if np.min(lower)<=0:raise ValueError('A radial box crosses zero')
    return x,lower,upper


class Radial:
    def __init__(self,model):
        self.x,self.lo,self.hi=radial_boxes(model);self.length=model.L
        n=len(self.lo);self.floor=np.zeros((n,n));self.roof=np.zeros((n,n))
        for i in range(n):
            self.floor[i,i:]=np.minimum.accumulate(self.lo[i:])
            self.roof[i,i:]=np.maximum.accumulate(self.hi[i:])

    def cells(self,a,b):
        n=len(self.lo)
        return (np.clip(np.searchsorted(self.x,a,side='left')-1,0,n-1),
                np.clip(np.searchsorted(self.x,b,side='right')-1,0,n-1))

    def measure(self,A,U,B,V,radius,epsilon,intervals):
        lo=np.minimum(A,B);hi=np.maximum(A,B);ds=(hi-lo)*self.length
        du=abs((V-U+np.pi)%(2*np.pi)-np.pi)
        i,j=self.cells(lo,hi)
        upper=np.hypot(ds,self.roof[i,j]*du)*np.sqrt(1+epsilon)
        best=ds.copy();saved=np.zeros(len(A),int)-1
        for k,width in enumerate(intervals):
            left=np.maximum(0.,lo-width);right=np.minimum(1.,hi+width)
            i,j=self.cells(left,right)
            inside=np.hypot(ds,self.floor[i,j]*du)
            escape=np.minimum((lo+hi-2*left)*self.length,(2*right-lo-hi)*self.length)
            now=np.minimum(inside,escape);better=now>best
            best[better]=now[better];saved[better]=k
        need=2*radius*np.sin(np.minimum(np.pi/2,best*np.sqrt(1-epsilon)/(2*radius)))
        return need,upper,saved

    def verify(self,X,A,U,Y,B,V,radius,eps,width):
        r=exact(radius);ep=exact(eps)
        lo0=min(A,B);hi0=max(A,B)
        ds=abs(exact(A)-exact(B))*exact(self.length)
        diff=exact(U)-exact(V)
        rewind=round(float(U-V)/(2*np.pi))
        du=abs(diff-2*arb.pi()*rewind)
        if du>arb.pi():du=2*arb.pi()-du
        if not (du>=0):raise ValueError('Angular difference is ambiguous')
        # A box within a last ulp of the cut locus can use the minimum of both lifts.
        if not du<=arb.pi():du=du.union(2*arb.pi()-du)
        k,j=self.cells(lo0,hi0)
        inf=ds
        if width is not None:
            left=max(0.,lo0-width);right=min(1.,hi0+width)
            i,j1=self.cells(left,right)
            inside=(ds**2+(exact(self.floor[i,j1])*du)**2).sqrt()
            esc1=(exact(A)+exact(B)-2*exact(left))*exact(self.length)
            esc2=(2*exact(right)-exact(A)-exact(B))*exact(self.length)
            inf=max(ds.lower(),min(inside.lower(),esc1.lower(),esc2.lower()))
        chord=sum(((exact(c)-exact(d))**2 for c,d in zip(X,Y)),arb(0)).sqrt()
        ratio=min(arb.pi().lower()/2,(inf*(1-ep).sqrt()/(2*r)).lower())
        req=2*r*ratio.sin()
        upper=(1+ep).sqrt()*(ds**2+(exact(self.roof[k,j])*du)**2).sqrt()
        return dict(material_lower=str(inf),required_chord=str(req),actual_chord=str(chord),
                    upper_chord=str(upper),short_gap=str((req-chord).lower()),long_gap=str((chord-upper).lower()),
                    short_pass=bool(req>chord),long_pass=bool(chord>upper),
                    position_allow_short=max(0.,float(np.nextafter(float((req-chord).lower()/2),-np.inf))),
                    position_allow_long=max(0.,float(np.nextafter(float((chord-upper).lower()/2),-np.inf))))


def read(model,x,u,X,q,v,r,eps,settings):
    R=Radial(model);rad,ia=np.unique(x,return_index=True);az=np.unique(u)
    if len(x)!=len(rad)*len(az) or np.max(abs(u.reshape(len(rad),-1)-az))>1e-13:
        raise ValueError('The supplied working coordinates are not one full tensor chart')
    # Select fixed complete angular orbits by their existing knots; the held file is never refitted.
    nr=len(rad);na=len(az);sample_i=np.arange(0,nr,settings['radial_stride'])
    sample_j=np.arange(0,na,settings['azimuth_stride']);i,j=np.meshgrid(sample_i,sample_j,indexing='ij')
    first=(i*na+j).ravel();rings=i.ravel();angle=j.ravel()
    lows=[];highs=[];recorded=0;ws=settings['widths']
    for dist in settings['radial_offsets']:
        dest=np.minimum(rad[rings]+dist,1.)
        ir=np.minimum(nr-1,np.searchsorted(rad,dest))
        for shift in settings['angular_offsets']:
            uu=(az[angle]+shift)%(2*np.pi)
            ju=np.searchsorted(az,uu)%na
            jm=(ju-1)%na
            choose=abs((uu-az[jm]+np.pi)%(2*np.pi)-np.pi)<abs((uu-az[ju]+np.pi)%(2*np.pi)-np.pi)
            jj=np.where(choose,jm,ju)
            last=ir*na+jj
            use=(q[first]>.01)&(q[last]<.995)&(first!=last)
            one=first[use];two=last[use]
            if not len(one):continue
            need,upper,k=R.measure(q[one],v[one],q[two],v[two],r,eps,ws)
            actual=np.linalg.norm(X[two]-X[one],axis=1);recorded+=len(actual)
            gaps=(need-actual,actual-upper)
            for arr,box in zip(gaps,[lows,highs]):
                it=int(np.argmax(arr));box.append((float(arr[it]),int(one[it]),int(two[it]),int(k[it])))
    def witness(row):
        val,i,j,k=row
        return dict(a=[int(i),float(x[i]),float(u[i]),float(q[i]),float(v[i])],b=[int(j),float(x[j]),float(u[j]),float(q[j]),float(v[j])],
                    X=X[i].tolist(),Y=X[j].tolist(),width=ws[k] if k>=0 else None,
                    directed=R.verify(X[i],q[i],v[i],X[j],q[j],v[j],r,eps,ws[k] if k>=0 else None))
    return dict(radius=r,rows=recorded,worst_short=witness(max(lows)),worst_long=witness(max(highs)),P_bounds=[R.lo.min(),R.hi.max()])
