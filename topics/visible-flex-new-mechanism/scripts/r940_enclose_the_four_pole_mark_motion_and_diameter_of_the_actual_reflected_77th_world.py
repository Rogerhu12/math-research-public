"""Directed whole-disk position and the exact four-pole/anchor lower for the actual 77th world."""
import hashlib
import json
import math
import sys
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize_scalar
import r940_bend_the_actual_high_excess_annulus_at_finite_amplitude_and_fit_all_three_metric_entries_on_its_world as core
from r940_continue_the_actual_finite_high_excess_annulus_with_a_free_pose_and_its_own_diameter import World

def fact(v):
    x=Fraction(v)
    return arb(x.numerator)/arb(x.denominator)

def hull(a,b):return a.union(b)

def sigmoid(t):
    if t<=0:return arb(0)
    if t>=1:return arb(1)
    return 1/(1+(1/t-1/(1-t)).exp())


class ExactHeight:
    def __init__(self,N):
        self.n=N;self.p=fact('199/200');self.k=fact('12/5');self.left=fact('1/50')
        self.right=fact('499/500');self.eps=fact('1/1000');self.peak=self.left+self.p/self.k+self.eps
        self.qbox=hull(fact('3.48'),fact('3.52'));self.r0=fact('.51')
        self.w0=self.p/(1-self.p**2).sqrt()
        self.core_left=self.r0*(-self.qbox/50).exp();self.core_right=self.r0*(self.qbox/50).exp()
        self.delta=fact('1/250')
        self.m=1024
        table=[sigmoid(arb(i)/self.m) for i in range(self.m+1)]
        self.Il=[arb(0)];self.Ih=[arb(0)]
        for i in range(self.m):
            self.Il.append(self.Il[-1]+table[i]/self.m)
            self.Ih.append(self.Ih[-1]+table[i+1]/self.m)
        self.y=[None]*(N+1);self.y[-1]=arb(0)
        for k in range(N-1,-1,-1):
            a=arb(k)/N;b=arb(k+1)/N
            self.y[k]=self.y[k+1]+self.wrange(a,b)/N
    def iprim(self,t):
        lo=max(0,min(self.m,int((t.lower()*self.m).floor().unique_fmpz())))
        hi=max(0,min(self.m,int((t.upper()*self.m).ceil().unique_fmpz())))
        return hull(self.Il[lo].lower(),self.Ih[hi].upper())
    def ascend_at(self,x):
        u=x-self.left
        for cut,val in [(self.left,arb(0)),(self.left+self.eps,self.k*self.eps/2),
                        (self.peak-self.eps,self.p-self.k*self.eps/2),(self.peak,self.p)]:
            if x.overlaps(cut):
                return val+arb(0,(self.k*(x-cut).abs_upper()).abs_upper())
        if x<=self.left:return arb(0)
        if x>=self.peak:return self.p
        if u<self.eps:return self.k*self.eps*self.iprim(u/self.eps)
        if x<=self.peak-self.eps:return self.k*(u-self.eps/2)
        return self.p-self.k*self.eps*self.iprim((self.peak-x)/self.eps)
    def wrange(self,a,b):
        if b<self.core_left.lower()-self.delta or a>self.core_right.upper()+self.delta:
            if b<(self.left+self.right)/2:
                nu=hull(self.ascend_at(a),self.ascend_at(b))
            elif a>(self.left+self.right)/2:
                nu=hull(self.ascend_at(self.left+self.right-b),self.ascend_at(self.left+self.right-a))
            else:nu=self.p
            # w is monotone in nu; preserve the identical positive argument in numerator and denominator.
            def w(n):return n/(1-n*n).sqrt()
            return hull(w(nu.lower()),w(nu.upper()))
        X=(hull(a,b)/self.r0).log()/self.qbox
        slope=hull(fact('-1.4'),fact('-1.3991'))/self.qbox
        wc=self.w0*(X*slope).exp()
        return wc if a>=self.core_left.upper() and b<=self.core_right.lower() else hull(wc,self.w0)
    def h(self,r):
        lo=max(0,min(self.n,int((r.lower()*self.n).floor().unique_fmpz())))
        hi=max(0,min(self.n,int((r.upper()*self.n).ceil().unique_fmpz())))
        return hull(self.y[lo].upper(),self.y[hi].lower())


class BasisEnclosure:
    def __init__(self,file):
        raw=np.load(file);self.pose=[fact(float(p)) for p in raw['pose']]
        knots=[0]*3+list(range(17))+[16]*3
        self.knots=[fact(i)/16 for i in knots]
        self.C=np.zeros((19,7,3),dtype=object);self.C.fill(arb(0))
        i=0
        for j in range(3,16):
            for n in range(7):
                for ax in (0,1,2):
                    if ax==2 and n==0:continue
                    self.C[j,n,ax]=fact(float(raw['coefficients'][i]));i+=1
        if i!=len(raw['coefficients']):raise ValueError('world coefficients')
        self.bound=np.empty((7,3),dtype=object)
        for n in range(7):
            for ax in range(3):
                self.bound[n,ax]=max((3*(self.C[i+1,n,ax]-self.C[i,n,ax])/(self.knots[i+4]-self.knots[i+1])).abs_upper() for i in range(18))
    def at(self,t):
        if t<0 or t>1:return np.array([[arb(0) for ax in range(3)] for j in range(7)],dtype=object)
        t0=max(0.,min(1.,float(t.mid())))
        tt=fact(t0)
        j=min(18,3+int(t0*16))
        row=[self.C[i].copy() for i in range(j-3,j+1)]
        for level in (1,2,3):
            for m in reversed(range(level,4)):
                i=j-3+m
                a=(tt-self.knots[i])/(self.knots[i+4-level]-self.knots[i])
                row[m]=np.array([[(1-a)*row[m-1][n,ax]+a*row[m][n,ax] for ax in range(3)] for n in range(7)],dtype=object)
        rad=(t-tt).abs_upper()
        return np.array([[v+arb(0,(rad*self.bound[n,ax]).abs_upper()) for ax,v in enumerate(col)] for n,col in enumerate(row[3])],dtype=object)


def main():
    cfgp,refp,wp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cfgp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('parent SHA')
    ctx.prec=112
    ref=core.FrozenProfile(refp,cfg['reference_parameters']);raw=np.load(wp)
    rr,tt=ref.bank(110,144,.4);w=World(ref,rr,tt,cfg)
    P=w.evaluate(raw['pose'],raw['coefficients'])[:,0]
    def upper(cx):
        return max(.4+np.hypot(1.001+abs(cx),.005),np.linalg.norm(P-np.array([cx,-.405,0.]),axis=1).max())
    opt=minimize_scalar(upper,bounds=(0.,1.0),method='bounded')
    C=fact(round(opt.x*2**20)/2**20);mid=fact('-.405')
    H=ExactHeight(cfg['height_cells']);B=BasisEnclosure(wp)
    a,d,tx,ty=B.pose
    h0=H.h(arb(0));Bpole=(1-(a*d*h0).cos())/a+tx
    angle=fact('1/64');motion=Bpole*(1-(angle/2).sin())
    lim=motion.lower()/fact('.60')
    shell=fact('.4')+((fact('1.001')+C.abs_upper())**2+fact('.005')**2).sqrt()
    print('INITIAL_RIGOROUS_MOTION_AND_CANDIDATE_CONTAINING_BALL',Bpole,motion,C,float(opt.fun),lim,shell,flush=True)

    den=1-fact('.02')+h0
    def q(r,h):return (1-r+h)/den
    zl,zr=fact('.997'),fact('.021')
    qlo=q(zl,H.h(zl));qhi=q(zr,H.h(zr))
    cache={}
    def radial(i,N):
        key=(i,N)
        if key in cache:return cache[key]
        r=hull(arb(i)/N,arb(i+1)/N);h=H.h(r);qh=q(r,h)
        coeff=B.at((qh-qlo)/(qhi-qlo))
        phi=a*d*h;c=phi.cos();ss=phi.sin()
        s0=(qh-fact('.003'))/fact('.994')
        def val(v):
            if v<=0:return arb(0)
            if v>=1:return arb(1)
            return v**3*(10-15*v+6*v*v)
        S=hull(val(s0.lower()),val(s0.upper()))
        offx=(1-c)/a+S*tx;offy=ss/a+S*ty
        # q outside clamped spline support gives literal zero. The Lipschitz extension by zero is valid at both endpoints.
        ans=(r,c,ss,offx,offy,coeff)
        cache[key]=ans;return ans
    trig={}
    def circle(k,M):
        key=(k,M)
        if key not in trig:
            t=2*arb.pi()*hull(arb(k)/M,arb(k+1)/M)
            trig[key]=([(j*t).cos() for j in range(7)],[(j*t).sin() for j in range(7)])
        return trig[key]
    def enclosure(i,N,k,M):
        r,c,ss,x0,y0,cfs=radial(i,N);cs,sn=circle(k,M)
        x=x0-C+r*cs[1]*c+sum(cfs[n,0]*cs[n] for n in range(7))
        y=y0-mid-r*cs[1]*ss+sum(cfs[n,1]*cs[n] for n in range(7))
        z=r*sn[1]+sum(cfs[n,2]*sn[n] for n in range(7))
        return x,y,z
    # Certified support widths on a finite directional cover. The grid of directions
    # is the integer subdivision of all cube faces; its dominant-face sign is redundant.
    k0=cfg['direction_grid'];directions=set()
    for a0 in range(3):
        for b0 in range(-k0,k0+1):
            for c0 in range(-k0,k0+1):
                m=[0,0,0];m[a0]=k0;m[(a0+1)%3]=b0;m[(a0+2)%3]=c0;directions.add(tuple(m))
    directions=np.array(sorted(directions),dtype=np.int64)
    positive=np.maximum(directions,0);negative=np.minimum(directions,0)
    L=np.array([arb(int(np.dot(q,q))).sqrt() for q in directions],dtype=object)
    fix=np.array([fact('.4')*ln+fact('1.001')*arb(int(q[0]*q[0]+q[2]*q[2])).sqrt()+fact('.005')*int(abs(q[1])) for q,ln in zip(directions,L)],dtype=object)
    unit=2**25;maxdot=np.full(len(L),-2**62,dtype=np.int64);mindot=-maxdot
    cert=None
    for N,M in cfg['position_grids']:
        for i in range(N):
            lo=[];hi=[]
            for j0 in range(M):
                x,y,z=enclosure(i,N,j0,M)
                y=hull(y,-y)
                lower=[int((v.lower()*unit).floor().unique_fmpz()) for v in (x,y,z)]
                upper=[int((v.upper()*unit).ceil().unique_fmpz()) for v in (x,y,z)]
                if max(map(abs,lower+upper))>2**35:raise ArithmeticError('integer support range')
                lo.append(lower);hi.append(upper)
            lo=np.asarray(lo,dtype=np.int64);hi=np.asarray(hi,dtype=np.int64)
            maxdot=np.maximum(maxdot,(hi@positive.T+lo@negative.T).max(axis=0))
            mindot=np.minimum(mindot,(lo@positive.T+hi@negative.T).min(axis=0))
        widths=[]
        for k,(q,ln) in enumerate(zip(directions,L)):
            f=fix[k];dx=int(q[0])*C
            high=max((arb(int(maxdot[k]))/unit).upper(),(f-dx).upper())
            low=min((arb(int(mindot[k]))/unit).lower(),(-f-dx).lower())
            widths.append(((high-low)/ln).upper())
        cover=1-fact(1)/(4*k0**2)
        bound=max(widths)/cover
        print('COMPLETE_DIRECTIONAL_DIAMETER',N,M,len(directions),bound,'motion',motion,'ratio',motion/bound,flush=True)
        if motion>fact('.30')*bound:
            cert=(N,M,bound);break
        maxdot[:]=-2**62;mindot[:]=2**62
    res=dict(center=str(C),pole=str(Bpole),height=str(h0),marked_motion=str(motion),complete=cert is not None)
    if cert:
        res.update(diameter_upper=str(cert[2]),strict_ratio=str(motion/cert[2]),grid=cert[:2])
    (out/'conclusion.json').write_text(json.dumps(res))
    if cert is None:raise ArithmeticError('directional position bounds wide')


if __name__=='__main__':
    main()
