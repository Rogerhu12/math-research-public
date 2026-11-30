"""Enclose the actual developable minus its material plane and all six jets."""
import importlib.util
from pathlib import Path
import numpy as np

spec=importlib.util.spec_from_file_location('edge',Path(__file__).with_name('3f95_strong_waist_rolled_edge_bounds.py'))
E=importlib.util.module_from_spec(spec);spec.loader.exec_module(E)
I,Q,rat=E.I,E.Q,E.rat


def atan_small(x):
    assert np.max(E.sup(x))<.12
    v=I(0)
    for j in reversed(range(8)):v=rat(Q((-1)**j,2*j+1))+x.square()*v
    return E.wide(x*v,rat(Q(12,100)**17/17))


class Ranges:
    """Query componentwise interval hulls over arbitrarily long contiguous index ranges."""
    def __init__(self,data):
        self.lo=[np.concatenate([d.l[None,:] for d in data],axis=0)]
        self.hi=[np.concatenate([d.h[None,:] for d in data],axis=0)]
        self.n=self.lo[0].shape[1];half=1
        while half<self.n:
            lo=self.lo[-1];hi=self.hi[-1]
            self.lo.append(np.minimum(lo,np.roll(lo,-half,axis=1)))
            self.hi.append(np.maximum(hi,np.roll(hi,-half,axis=1)))
            half*=2
    def __call__(self,i,j):
        length=j-i+1
        assert min(length)>0 and max(length)<=self.n
        ansl=np.empty((len(self.lo[0]),len(i)));ansh=np.empty_like(ansl)
        for k in range(len(self.lo)):
            take=(length>=2**k)&(length<2**(k+1))
            if not take.any():continue
            a=i[take]%self.n;b=(j[take]-2**k+1)%self.n
            ansl[:,take]=np.minimum(self.lo[k][:,a],self.lo[k][:,b])
            ansh[:,take]=np.maximum(self.hi[k][:,a],self.hi[k][:,b])
        return [I(l,h) for l,h in zip(ansl,ansh)]


class Developed:
    def __init__(self,num):
        assert num%6==0
        j=np.arange(num);self.n=num
        ga,de,_,delta,*_=E.analytic(num)
        self.lam=(self.k().square()-1).sqrt()
        x=E.Jet(E.trig(num,j,3),3*E.trig(num,j,3,True))*rat(E.alpha)
        dx=E.Jet(E.trig(num,j,3,True),-3*E.trig(num,j,3))*rat(3*E.alpha)
        s,c=x.sin(),x.cos();w=(c*c+dx*dx).sqrt()
        b=-((c*c+2*dx*dx)*s-9*c*x)*self.k()/self.lam/(w*w*w)
        self.beta=b.v
        bp=b.d*self.k()/w.v
        self.angle=I((2*E.PI*I(j)/num).l,(2*E.PI*I(j+1)/num).h)-delta
        dt=[z/rat(E.r0) for z in ga[1]];e=de[0]
        n=E.S.cross([e[0]+1,e[1],e[2]],[dt[0],dt[1]+1,dt[2]])
        self.gather=Ranges([b.v,bp,*ga[0],*e,*dt,*n])
    @staticmethod
    def k():return rat(Q(1))+rat(2*E.alpha**2)+E.S.box(-12*E.alpha**4,E.alpha**4/12)
    @staticmethod
    def ruling(r,b):
        z=(r-rat(E.r0))*(r+rat(E.r0));r0=rat(E.r0)
        return z/(r0+(r0.square()+(1+b.square())*z).sqrt())
    def jets(self,r,target):
        r=I(r.l.item(),r.h.item());r0=rat(E.r0)
        v=self.ruling(r,self.beta)
        image=self.angle+atan_small(-v*self.beta/(r0+v))
        lifts=[image-2*E.PI,image,image+2*E.PI]
        lo=np.concatenate([a.l for a in lifts]);hi=np.concatenate([a.h for a in lifts])
        first=np.searchsorted(np.maximum.accumulate(hi),target.l,side='left')
        last=np.searchsorted(np.minimum.accumulate(lo[::-1])[::-1],target.h,side='right')-1
        assert np.all((first>0)&(last<3*self.n-1)&(first<=last))
        data=self.gather(first-self.n,last-self.n)
        b,bp=data[:2];gamma,de,dt,normal=[data[j:j+3] for j in (2,5,8,11)]
        v=self.ruling(r,b);J=r0+v*(1-bp+b.square())
        assert np.min(J.l)>.2
        cd,sd=E.unit((r0+v)/r),E.unit(-v*b/r)
        gr=b*cd+sd;gu=r*(cd-b*sd);cur=self.lam/J
        out=[[],[],[],[],[],[]]
        for G,e,t,n in zip(gamma,de,dt,normal):
            vr=cd*e+sd*t;vt=-sd*e+cd*t
            for row,q in zip(out,(G+v*(e-b*t),vr,r*vt,cur*gr.square()*n,vt+cur*gr*gu*n,-r*vr+cur*gu.square()*n)):
                row.append(q)
        # Common upper orientation: the rolled core is vertically reflected there.
        return [(cd*x+sd*y,-sd*x+cd*y,-z) for x,y,z in out]
