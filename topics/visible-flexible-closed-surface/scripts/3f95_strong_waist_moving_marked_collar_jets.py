"""Six material jets of a moving equal-length rolled annulus with four original normal marks."""
import argparse
from functools import lru_cache
import importlib.util
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

spec=importlib.util.spec_from_file_location('marked',Path(__file__).with_name('3f95_strong_waist_rolled_normal_marker.py'))
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
R=M.R
LEFT,RIGHT=1/5,41/50
TAU=2*np.pi


class Series:
    """Taylor coefficients about an independent spherical angle, in increasing order."""
    def __init__(self,coeff):
        self.c=list(coeff);self.order=len(coeff)-1
    @classmethod
    def variable(cls,x,degree):
        return cls([np.asarray(x)]+[1.]+[0.]*(degree-1))
    def other(self,b):
        return b if isinstance(b,Series) else Series([b]+[0.]*self.order)
    def __add__(self,b):
        return Series([v+w for v,w in zip(self.c,self.other(b).c)])
    __radd__=__add__
    def __neg__(self):return Series([-x for x in self.c])
    def __sub__(self,b):return self+(-self.other(b))
    def __rsub__(self,b):return self.other(b)-self
    def __mul__(self,b):
        z=self.other(b).c
        return Series([sum(self.c[j]*z[i-j] for j in range(i+1)) for i in range(self.order+1)])
    __rmul__=__mul__
    def __truediv__(self,b):
        b=self.other(b).c;v=[]
        for i,a in enumerate(self.c):v.append((a-sum(b[j]*v[i-j] for j in range(1,i+1)))/b[0])
        return Series(v)
    def sqrt(self):
        v=[np.sqrt(self.c[0])]
        for i in range(1,self.order+1):v.append((self.c[i]-sum(v[j]*v[i-j] for j in range(1,i)))/(2*v[0]))
        return Series(v)
    def trig(self):
        s=[np.sin(self.c[0])];c=[np.cos(self.c[0])]
        for i in range(1,self.order+1):
            s.append(sum(j*self.c[j]*c[i-j] for j in range(1,i+1))/i)
            c.append(-sum(j*self.c[j]*s[i-j] for j in range(1,i+1))/i)
        return Series(s),Series(c)


def templates(raw,degree):
    x=Series.variable(raw,degree)
    s,c=(3*x).trig();l=s*(1/64);d=c*(3/64);dd=-9*l
    h,g=l.trig();w=(g*g+d*d).sqrt()
    wp=d*(dd-g*h)/w
    lm=-(g*h+dd)/w+d*wp/(w*w)
    sa,ca=(x-np.pi/3).trig()
    bm=ca*(-w*h+g*lm+d*d*h/w)+sa*g*d/w
    z=(x-LEFT)/(RIGHT-LEFT)
    y=4*z*(1-z);y2=y*y;chi=y2*y2*y2
    return l,chi*bm,chi*lm,lm,bm,chi


def quad_axes(lo,hi,nodes,weights):
    h=(np.asarray(hi)-np.asarray(lo))/2
    return np.asarray(lo)[...,None]+h[...,None]*(1+nodes),h[...,None]*weights


class MovingCollar(M.MarkedCollar):
    def __init__(self,parameter,panels=96):
        super().__init__()
        self.parameter=float(parameter);self.panels=panels
        self.nodes,self.weights=np.polynomial.legendre.leggauss(12)
        self.knots=np.linspace(LEFT,RIGHT,panels+1)
        x,w=quad_axes(self.knots[:-1],self.knots[1:],self.nodes,self.weights)
        l,a,b,lm,bm,chi=templates(x,1)
        ll=np.sum(w*chi.c[0]*lm.c[0]**2)
        self.gauge=float(np.sum(w*chi.c[0]*lm.c[0]*bm.c[0])/ll)
        a=a-self.gauge*b
        def length(z):
            change=self.parameter*a+z*b
            wl=self.rate_change(l,change)
            return float(np.sum(w*wl))
        if self.parameter==0:self.root=0.
        else:
            span=max(1e-9,abs(self.parameter)/5)
            self.root=brentq(length,-span,span,xtol=1e-19,rtol=1e-15)
        self.length_residual=length(self.root)
        dy=self.derivative_change(x)
        cell=np.einsum('ij,ijk->ik',w,dy)
        self.prefix=np.vstack((np.zeros(4),np.cumsum(cell,axis=0)))
        self.total=self.prefix[-1].copy()
        self.total[0]=0.  # exact integral vanishes at the defining local root

    @staticmethod
    def rate_change(l,dl):
        l0,d0=l.c[:2];a,d=dl.c[:2]
        w0=np.hypot(np.cos(l0),d0);w=np.hypot(np.cos(l0+a),d0+d)
        return (-np.sin(2*l0+a)*np.sin(a)+d*(2*d0+d))/(w+w0)

    def delta(self,x,degree):
        l,a,b,*_=templates(x,degree)
        return l,self.parameter*(a-self.gauge*b)+self.root*b

    def derivative_change(self,x):
        l,dl=self.delta(x,1);q=dl.c[0];mid=l.c[0]+q/2
        dw=self.rate_change(l,dl)
        w0=np.hypot(np.cos(l.c[0]),l.c[1]);v=l.c[0]+q
        h=np.cos(v)*dw-2*w0*np.sin(mid)*np.sin(q/2)
        z=np.sin(v)*dw+2*w0*np.cos(mid)*np.sin(q/2)
        return np.stack((dw,-R.R0*np.sin(x)*h,R.R0*np.cos(x)*h,R.R0*z),axis=-1)/self.roll.k

    def phase_primitive(self,x):
        x=np.asarray(x)%TAU
        anti=x>=np.pi
        z=x-np.pi*anti
        q=np.clip(z,LEFT,RIGHT)
        idx=np.clip(np.searchsorted(self.knots,q,side='right')-1,0,self.panels-1)
        v=self.prefix[idx].copy()
        interior=(z>LEFT)&(z<RIGHT)
        if np.any(interior):
            y,w=quad_axes(self.knots[idx[interior]],q[interior],self.nodes,self.weights)
            v[interior]+=np.einsum('ij,ijk->ik',w,self.derivative_change(y))
        v[z<=LEFT]=0.;v[z>=RIGHT]=self.total
        v[...,1:]=np.where(anti[...,None],self.total[1:]-v[...,1:],v[...,1:])
        return v

    def physical_latitude(self,x,degree):
        x=np.asarray(x);a=x%TAU;anti=a>=np.pi;z=a-np.pi*anti
        si,co=np.sin(3*x),np.cos(3*x)
        raw=[v*3**i/(64*math.factorial(i)) for i,v in enumerate((si,co,-si,-co,si)[:degree+1])]
        use=(z>LEFT)&(z<RIGHT)
        if np.any(use):
            _,change=self.delta(z[use],degree)
            sign=np.where(anti[use],-1.,1.)
            for i,p in enumerate(raw):p[use]+=sign*change.c[i]
        return raw

    def angle_jets(self,x,full):
        c=self.physical_latitude(x,4 if full else 3)
        J=M.F.Jet
        def j(values):
            return J(*values) if full else J(values[0],values[1])
        v=j([c[0],c[1],2*c[2]])
        d=j([c[1],2*c[2],6*c[3]])
        dd=j([2*c[2],6*c[3],24*c[4]] if full else [2*c[2],6*c[3]])
        st,ct=v.sin(),v.cos()
        w=(ct*ct+d*d).sqrt()
        U=(ct*ct+2*d*d)*st+ct*dd
        be=-self.roll.k*U/(self.roll.lam*w*w*w)
        rate=self.roll.k/w.x
        bp=rate*be.d;bpp=rate**2*(be.dd-be.d*w.d/w.x) if full else None
        return v.x,d.x,w.x,be.x,bp,bpp

    def coords(self,rr,angle):
        x=angle.copy();roll=self.roll;r0=R.R0
        for _ in range(14):
            xm=x%TAU
            data=roll.ode.sol(xm.ravel()).reshape((4,)+x.shape)+np.moveaxis(self.phase_primitive(xm),-1,0)
            a=data[0]+TAU*np.floor(x/TAU)
            _,_,w,b,bp,_=self.angle_jets(x,False)
            disc=r0*r0+(1+b*b)*(rr-r0)*(rr+r0)
            if np.min(disc)<=0:raise ArithmeticError('negative ruling discriminant')
            v=(rr-r0)*(rr+r0)/(r0+np.sqrt(disc))
            jac=r0+v*(1-bp+b*b)
            f=a+np.arctan2(-b*v,r0+v)-angle
            if np.max(abs(f))<3e-15:break
            x-=f*((r0+v*(1+b*b))*roll.k)/(w*jac)
        if np.max(abs(f))>5e-13 or np.min(jac)<.1:raise ArithmeticError('material ruling inverse')
        return x,a,v,jac,data

    def bare(self,r,u):
        rr,angle=np.meshgrid(r,u,indexing='ij')
        if np.min(rr)<1-2e-14 or np.max(rr)>R.R0+2e-14:raise ValueError('true material annulus 1..1.02 required')
        x,a,v,den,data=self.coords(rr,angle)
        gamma=data[1:].transpose(1,2,0)-self.roll.center
        roll=self.roll
        vv,dd,w,beta,bp,bpp=self.angle_jets(x,True)
        st,ct=np.sin(vv),np.cos(vv)
        sx,cx=np.sin(x),np.cos(x)
        T=np.stack((-ct*sx,ct*cx,st),axis=-1)
        N=np.stack((-ct*cx+dd*st*sx,-ct*sx-dd*st*cx,dd*ct),axis=-1)/w[...,None]
        e=(-N+roll.lam*np.cross(T,N))/roll.k;n=np.cross(e,T)
        k=roll.k
        eu=T+times(roll.lam*beta,n)
        na=-roll.lam*(times(beta,e)+T)
        naa=-roll.lam*(times(bp,e)+times(beta,eu)+k*N)
        st,ct=sincos(angle-a);er=times(ct,e)+times(st,T);et=-times(st,e)+times(ct,T)
        gr=beta*ct+st;gu=rr*(ct-beta*st);cur=roll.lam/den
        base=[gamma+times(v,e-times(beta,T)),er,times(rr,et),times(cur*gr**2,n),
              et+times(cur*gr*gu,n),-times(rr,er)+times(cur*gu**2,n)]
        # Invert the material differential in the frame at the original seam label.
        def inv(dx,dy):
            da=(beta*dx+dy)/den
            return da,dx-v*beta*da
        ar,vr=inv(ct,st);au,vu=inv(-rr*st,rr*ct)
        qxx=-R.R0+v*(2*bp-1);qxy=v*(beta-bpp)
        def second(dx,dy,ai,vi,aj,vj):
            ai2=ai*aj;cross=ai*vj+vi*aj
            return inv(dx-qxx*ai2-beta*cross,dy-qxy*ai2-(1-bp)*cross)[0]
        arr=second(0.,0.,ar,vr,ar,vr)
        aru=second(-st,ct,ar,vr,au,vu)
        auu=second(-rr*ct,-rr*st,au,vu,au,vu)
        nod=[n,times(ar,na),times(au,na),times(ar**2,naa)+times(arr,na),
             times(ar*au,naa)+times(aru,na),times(au**2,naa)+times(auu,na)]
        return base,nod


    def marked(self,r,u,upper=True):
        # This time family changes the spherical data. There is no material azimuth shift.
        return np.stack(self.six(r,u,0.,upper,True))


times=M.times
sincos=M.sincos


def fixture(n):
    base=MovingCollar(0.)
    uu=np.array([0.,.2101,.32,.503,.76,.817,1.04,2*np.pi/3,2.3,np.pi+.48,4*np.pi/3])
    r=np.array([1.002,1.0098,1.0134,1.019])
    ps=base.marked(r,uu)
    original=np.stack(M.MarkedCollar().six(r,uu,0.,True,True))
    gap=np.max(abs(ps-original))
    results=[]
    for t in (1e-4,.001,.003,.005):
        f=MovingCollar(t)
        eps=2e-6
        v=f.marked(r,uu);xp=f.marked(r+eps,uu);xm=f.marked(r-eps,uu)
        yp=f.marked(r,uu+eps);ym=f.marked(r,uu-eps)
        fd=max(np.max(abs((p[k]-m[k])/(2*eps)-v[j])) for p,m,k,j in
            ((xp,xm,0,1),(yp,ym,0,2),(xp,xm,1,3),(yp,ym,1,4),(yp,ym,2,5)))
        ang=np.unique(np.r_[TAU*np.arange(n)/n,0.,2*np.pi/3,4*np.pi/3,.001,2*np.pi/3+.001])
        rr=np.array([1.,1.007,1.009,1.0101,1.012,1.02])
        peak=0.;cur=0.;markjet=0.
        for top in (True,False):
            fixed=base.marked(rr,ang,top);s=f.marked(rr,ang,top)
            ja=np.moveaxis(fixed[1:3],0,-2);j=np.moveaxis(s[1:3],0,-2)
            target=ja@ja.swapaxes(-1,-2);li=np.linalg.inv(np.linalg.cholesky(target))
            peak=max(peak,float(np.max(abs(np.linalg.eigvalsh(li@(j@j.swapaxes(-1,-2))@li.swapaxes(-1,-2)-np.eye(2))))))
            normal=np.cross(s[1],s[2]);normal/=np.linalg.norm(normal,axis=-1)[...,None]
            p,q,k=[np.sum(normal*z,axis=-1) for z in s[3:6]]
            form=np.stack((p,q,q,k),axis=-1).reshape(target.shape)
            cur=max(cur,float(np.max(abs(np.linalg.eigvalsh(li@form@li.swapaxes(-1,-2))))))
            angle=0 if not top else 2*np.pi/3
            points=np.array([angle-.0011,angle,angle+.00023])
            d=f.marked(rr[1:5],points,top)-base.marked(rr[1:5],points,top)
            markjet=max(markjet,float(np.max(abs(d[1:]))))
        mark=np.array([0,2*np.pi/3])
        a=base.marked(np.array([1.01]),mark)[0,0];b=f.marked(np.array([1.01]),mark)[0,0]
        d=a[1]-a[0];v=(b[1]-a[1])-(b[0]-a[0])
        delta=float(np.dot(v,2*d+v)/(np.linalg.norm(d+v)+np.linalg.norm(d)))
        row=dict(parameter=t,implicit_root=f.root,length_residual=f.length_residual,
            world_six_fd=float(fd),sampled_relative_gram=peak,physical_chord_change=delta,sampled_curvature=cur,
            protected_first_and_second_jet_difference=markjet)
        if fd>3e-5 or peak>1e-11 or markjet>3e-12 or delta<=0:raise ArithmeticError(row)
        results.append(row)
    if gap>3e-10:raise ArithmeticError(('original whole cuff mismatch',gap))
    return dict(original_six_difference=float(gap),observations=results)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--angles',type=int,default=151)
    print(json.dumps(fixture(p.parse_args().angles)),flush=True)
