"""Directed curvature and area for one exact binary Fourier field times a C4 quintic scalar.

Only scalar outputs enter the repository. All world positions are read from the
already returned family. The scalar uniform change at the end acts on the metric.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import math
import time
import numpy as np
from flint import arb,ctx
import r940_repair_a_frozen_torus_metric_by_its_true_conformal_laplacian_and_every_returned_physical_gram_component as fit
ctx.prec=110
U=3.e-14
TINY=1.e-280


def up(x):return np.nextafter(x,np.inf)
def dn(x):return np.nextafter(x,-np.inf)
def widen(a):return up(a*(1+U)+TINY)


class Ball:
    def __init__(self,m,r=0.):self.m=m;self.r=r
    def __neg__(self):return Ball(-self.m,self.r)
    def __add__(self,b):
        if not isinstance(b,Ball):b=Ball(b)
        m=self.m+b.m
        return Ball(m,widen(self.r+b.r+U*abs(m)))
    __radd__=__add__
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if not isinstance(b,Ball):b=Ball(b)
        m=self.m*b.m
        return Ball(m,widen(abs(self.m)*b.r+abs(b.m)*self.r+self.r*b.r+U*abs(m)))
    __rmul__=__mul__
    def inv(self):
        margin=dn(abs(self.m)-self.r)
        if np.any(margin<=0):raise ArithmeticError('zero in reciprocal')
        m=1/self.m
        return Ball(m,widen((self.r/margin+U)*abs(m)))
    def __truediv__(self,b):
        return self*(b.inv() if isinstance(b,Ball) else Ball(b).inv())
    def __rtruediv__(self,b):return self.inv()*b
    def mag(self):return widen(abs(self.m)+self.r)
    def exp(self):
        if np.max(self.mag())>16:raise ArithmeticError('exponential outside covered reduction')
        y=self/128;p=Ball(1.)
        for j in range(14,0,-1):p=1+y*p/j
        # exp(1/8)*(1/8)^15/15! < 1e-24.
        p=Ball(p.m,widen(p.r+1e-24))
        for unused in range(7):p=p*p
        return p


class Jet:
    size=6
    def __init__(self,list_):self.d=list_
    def __neg__(self):return Jet([-v for v in self.d])
    def __add__(a,b):
        if isinstance(b,Jet):return Jet([x+y for x,y in zip(a.d,b.d)])
        return Jet([a.d[0]+b]+a.d[1:])
    __radd__=__add__
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        if not isinstance(b,Jet):return Jet([x*b for x in a.d])
        a=a.d;b=b.d
        c=[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2]]
        if len(a)>3:
            for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
                c.append(a[k]*b[0]+a[0]*b[k]+a[i]*b[j]+a[j]*b[i])
        return Jet(c)
    __rmul__=__mul__
    def compose(self,c,p,q):
        a=self.d;z=[c,p*a[1],p*a[2]]
        if len(a)>3:
            for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):z.append(p*a[k]+q*a[i]*a[j])
        return Jet(z)
    def inv(self):
        v=self.d[0].inv();s=v*v
        return self.compose(v,-s,2*s*v)
    def exp(self):
        v=self.d[0].exp();return self.compose(v,v,v)
    def __truediv__(a,b):return a*(b.inv() if isinstance(b,Jet) else Ball(b).inv())


def tensor(source,is_box,nu,nv):
    order=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)) if is_box else ((0,0),(1,0),(0,1))
    def get(ch,i,j):
        factor=(2*nu)**i*(2*nv)**j
        return Jet([source[i+k,j+l][ch]*factor for k,l in order])
    x,b,z,u=[get(j,0,0) for j in range(4)]
    xu,bu,zu,uu=[get(j,1,0) for j in range(4)]
    xv,bv,zv,uv=[get(j,0,1) for j in range(4)]
    a=x.exp();c=z.exp();ac=a*c
    w=(a*xv-bu)/c
    v=(b*w-c*zu)/a
    wu=(a*(get(0,1,1)+xu*xv)-get(1,2,0))/c-w*zu
    wv=(a*(get(0,0,2)+xv*xv)-get(1,1,1))/c-w*zv
    vu=(bu*w+b*wu-c*(get(2,2,0)+zu*zu))/a-v*xu
    ca=c/a+b*b/ac;cb=-b/c;cc=a/c
    du=(c/a*(zu-xu)+2*b*bu/ac-b*b*(xu+zu)/ac-bv/c+b*zv/c)
    dv=-bu/c+b*zu/c+(a/c)*(xv-zv)
    # One common division by ac retains cancellation in the two signed terms.
    numer=(vu-wv-ca*get(3,2,0)-2*cb*get(3,1,1)-cc*get(3,0,2)-du*uu-dv*uv)
    normalized=numer/ac
    return normalized*(-2*u).exp(),ac*(2*u).exp()


def roots(n,k):
    out=np.empty(2*n,complex)
    def mid(v):
        x=float(v.mid());a,b=x.as_integer_ratio()
        if not (abs(v-arb(a)/b)<arb(1)/10**14):raise ArithmeticError('root conversion')
        return x
    for i in range(2*n):
        arg=arb.pi()*i/n
        out[i]=complex(mid(arg.cos()),mid(arg.sin()))
    ix=(np.arange(n)[:,None]*2+1)*k
    return out[ix%(2*n)]


def weights(n,sub,order):
    # The centered root-cell sample is (j+1/2)/sub in knot units.
    # Use finite differences of exact binary controls and positive lower-degree
    # cardinal splines, keeping squared and high-derivative intervals small.
    B=[]
    for j in range(sub):
        f=F(2*j+1,2*sub);a=[]
        for e in range(-2,4):
            t=f+3-e;d=5-order
            z=sum((-1)**l*math.comb(d+1,l)*(t-l)**d for l in range(max(0,min(d+1,math.floor(t))+1)))/math.factorial(d)
            if z<0:raise ArithmeticError('negative exact spline weight')
            a.append(float(z))
        if abs(sum(a)-1)>1e-14:raise ArithmeticError('spline partition')
        B.append(a)
    return np.asarray(B)


class Coeff:
    def __init__(self,c,ctrl,sub):
        self.ctrl=ctrl;self.sub=sub;self.nx,self.ny=np.array(ctrl.shape)*sub
        self.k=fit.frozen.freqs(c.shape[0]);self.l=fit.frozen.freqs(c.shape[1])
        ones=np.ones_like(self.k)
        self.X=roots(self.nx,self.k);self.Y=roots(self.ny,self.l)
        modes={}
        for i in range(6):
            for j in range(6-i):
                # Sum of absolute complex coefficients dominates every derivative at all points.
                amp=(3.142*abs(self.k)/self.nx)[:,None]**i*(3.142*abs(self.l)/self.ny)[None,:]**j
                m=widen((np.abs(c.real)+np.abs(c.imag)).__mul__(amp[:,:,None]).sum(axis=(0,1))*(1+2e-10))
                w=ctrl.copy()
                for unused in range(i):w=w-np.roll(w,1,axis=0)
                for unused in range(j):w=w-np.roll(w,1,axis=1)
                z=(.5/sub)**(i+j);w=w*z
                # Five nested differences have at most 32 terms. This includes
                # their rounding and the final non-power-of-two scaling.
                se=(abs(ctrl).max()+TINY)*2.e-12*2**(i+j)*z
                sup=float(widen(abs(w).max()+se))
                if i+j<=4:
                    cf=c*(((1j*np.pi*self.k/self.nx)**i)[:,None]*((1j*np.pi*self.l/self.ny)**j)[None,:])[:,:,None]
                    # IEEE double dot, under any association of at most 99 products:
                    # gamma_1000 < 1.12e-13. All three table, coefficient, real and
                    # imaginary product errors together are below 1e-11 of the l1 mass.
                    u=np.stack([self.X@cf[:,:,h] for h in range(3)],axis=-1)
                    modes[i,j]=(u,w,weights(ctrl.shape[0],sub,i),weights(ctrl.shape[1],sub,j),se)
                setattr(self,'bound_'+str((i,j)),np.r_[m,sup])
        self.modes=modes
    def bound(self,i,j):return getattr(self,'bound_'+str((i,j)))
    def values(self,ix,iy):
        row=ix//self.sub;col=iy//self.sub;ou=np.arange(-2,4)
        ru=(row[:,None]+ou)%self.ctrl.shape[0];cv=(col[:,None]+ou)%self.ctrl.shape[1]
        xp=ix%self.sub;yp=iy%self.sub;Y=self.Y[iy];center={};box={}
        for key,(u,w,A,B,se) in self.modes.items():
            m=np.einsum('pl,plk->pk',Y,u[ix],optimize=False).real
            v=np.einsum('pi,pij,pj->p',A[xp],w[ru[:,:,None],cv[:,None,:]],B[yp],optimize=False)
            sup=self.bound(*key)
            center[key]=[Ball(m[:,k],widen(2.e-11*sup[k]+TINY)) for k in range(3)]+[Ball(v,widen(se+2.e-12*sup[3]))]
        for (i,j),y in center.items():
            if i+j==4:
                r=widen(self.bound(i+1,j)+self.bound(i,j+1))
                box[i,j]=[Ball(z.m,widen(z.r+r[h])) for h,z in enumerate(y)]
            else:
                r=widen(.5*(self.bound(i+2,j)+2*self.bound(i+1,j+1)+self.bound(i,j+2)))
                box[i,j]=[Ball(z.m,widen(z.r+center[i+1,j][h].mag()+center[i,j+1][h].mag()+r[h])) for h,z in enumerate(y)]
        return center,box


def price(E,ix,iy):
    C,B=E.values(ix,iy)
    a,unused=tensor(C,False,E.nx,E.ny);z,area=tensor(B,True,E.nx,E.ny)
    v=a.d[0]
    rem=widen(v.r+a.d[1].mag()+a.d[2].mag()+.5*(z.d[3].mag()+2*z.d[4].mag()+z.d[5].mag()))
    lo=np.maximum(dn(z.d[0].m-z.d[0].r),dn(v.m-rem));hi=np.minimum(up(z.d[0].m+z.d[0].r),up(v.m+rem))
    if np.any(lo>hi):raise ArithmeticError('incompatible true enclosures')
    a=area.d[0];ar0=dn(a.m-a.r);ar1=up(a.m+a.r)
    return lo,hi,ar0,ar1,float(np.max(abs(v.m)-v.r))


def main():
    inp=np.load(next(Path('saved-target').rglob('full-free-conformal-target-for-all-actual-six-exchange-worlds.npz')))
    c=inp['base'];ctrl=inp['controls']
    if np.any(~np.isfinite(ctrl)) or np.any(~np.isfinite(c)):raise ArithmeticError('nonfinite source')
    if not (arb('3.1415926535897930')<arb.pi()<arb('3.1415926535897935')):raise ArithmeticError('pi enclosure')
    rx,ry=ctrl.shape;N=1
    ix,iy=np.meshgrid(np.arange(rx),np.arange(ry),indexing='ij');ix=ix.ravel();iy=iy.ravel()
    global_hi=0.;point=0.;area0=0.;area1=0.;positive=0.;leaves=0;history=[];start=time.monotonic();coverage=F()
    for lev in range(7):
        E=Coeff(c,ctrl,N);newx=[];newy=[];cnt=0;prev=len(ix)
        for start_id in range(0,len(ix),4096):
            xx=ix[start_id:start_id+4096];yy=iy[start_id:start_id+4096]
            try:lo,hi,ar0,ar1,actual=price(E,xx,yy)
            except ArithmeticError:
                if lev>=6:raise
                newx.append(xx);newy.append(yy);continue
            upper=np.maximum(-lo,hi)
            if not all(np.all(np.isfinite(v)) for v in (lo,hi,ar0,ar1)):raise ArithmeticError('nonfinite curvature cell')
            point=max(point,actual)
            save=(upper<=1.175)&(ar0>0)&((lev>=2)|((hi-lo)<.12))
            if lev==6:save=ar0>0
            if np.any(save):
                count=int(save.sum());cnt+=count;leaves+=count
                den=int(E.nx*E.ny);coverage+=F(count,den)
                # Guard positive sum roundoff for 4096 leaves and all outer additions.
                area0=dn(area0+dn(np.maximum(ar0[save],0).sum()*(1-1e-11)/den))
                area1=up(area1+up(ar1[save].sum()*(1+1e-11)/den))
                positive=dn(positive+dn((np.maximum(lo[save],0)*ar0[save]).sum()*(1-1e-11)/den))
                global_hi=max(global_hi,float(upper[save].max()))
            newx.append(xx[~save]);newy.append(yy[~save])
        xx=np.concatenate(newx);yy=np.concatenate(newy);history.append([N,prev,cnt,len(xx),global_hi,positive])
        print('DIRECTED LEVEL',history[-1],flush=True)
        if not len(xx):break
        ix=np.repeat(2*xx,4)+np.tile([0,0,1,1],len(xx));iy=np.repeat(2*yy,4)+np.tile([0,1,0,1],len(yy));N*=2
    if coverage!=1:raise ArithmeticError('uncovered true material cells '+str(coverage))
    global_hi=math.nextafter(global_hi,math.inf)
    scale_integer=math.ceil(up(global_hi*.948**2*1.003)*1e8)+1
    scale=F(max(10**8,scale_integer),10**8);den=float(scale)
    z=np.load(next(Path('saved-frozen').rglob('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz')))
    g=fit.geometry(c,96,32);u,_=fit.data(g,ctrl.shape,ctrl[None]);v=fit.world_spectrum(z['six'],g)-2*u.ravel().reshape(1,96,32,1)-np.log(den)
    curve=F.from_float(global_hi)/scale
    if not curve*F(948,1000)**2<1:raise ArithmeticError('working bound')
    out=dict(history=history,leaves=leaves,unresolved=0,coverage=str(coverage),original_actual_point_lower=point,
       unscaled_absolute_curvature_upper=global_hi,unscaled_area=[area0,area1],scale_on_metric=str(scale),
       new_curvature_upper=str(curve),area_times_abs_curvature_upper=up(area1*global_hi),
       new_curvature_test=bool(curve*F(948,1000)**2<1),both_positive_and_negative_mass_lower=positive,
       positive_budget_pass=bool(F.from_float(positive)>F(1256638,100000)),relative=float(abs(np.expm1(v)).max()),log=float(abs(v).max()),
       rms=float(np.sqrt(np.mean(v**2))),seconds=time.monotonic()-start)
    Path('complete-continuous-corrected-torus-curvature-density-and-physical-spectrum.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
