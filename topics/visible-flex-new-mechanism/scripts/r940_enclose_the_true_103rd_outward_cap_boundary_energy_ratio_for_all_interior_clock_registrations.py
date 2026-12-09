"""Directed boundary Dirichlet comparison using the stored actual 103rd cap and two H1 trial functions."""
import hashlib
import json
import math
import sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
from r940_enclose_the_four_pole_mark_motion_and_diameter_of_the_actual_reflected_77th_world import ExactHeight,fact,hull
from r940_eliminate_the_full_orbit_metric_on_the_actual_registered_high_excess_world import FastProfile


def down(x):return np.nextafter(x,-np.inf)
def up(x):return np.nextafter(x,np.inf)


class I:
    """Finite binary64 bounds. Widen every rounded arithmetic endpoint once."""
    def __init__(self,a,b=None):
        self.a=np.asarray(a,dtype=float);self.b=self.a if b is None else np.asarray(b,dtype=float)
    def __add__(self,v):
        v=as_i(v)
        return I(down(self.a+v.a),up(self.b+v.b))
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,v):return self+(-as_i(v))
    def __rsub__(self,v):return as_i(v)+(-self)
    def __mul__(self,v):
        v=as_i(v)
        a,b,c,d=self.a*v.a,self.a*v.b,self.b*v.a,self.b*v.b
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def __truediv__(self,v):
        v=as_i(v)
        if np.any(v.a<=0):raise ArithmeticError('interval divisor crosses zero')
        return self*I(down(1./v.b),up(1./v.a))
    def sq(self):
        lo=np.maximum(np.maximum(self.a,-self.b),0.)
        hi=np.maximum(abs(self.a),abs(self.b))
        return I(np.maximum(0.,down(lo*lo)),up(hi*hi))
    def sqrt(self):
        return I(np.maximum(0.,down(np.sqrt(np.maximum(0.,self.a)))),up(np.sqrt(self.b)))


def as_i(v):
    if isinstance(v,I):return v
    if isinstance(v,arb):return I(down(float(v.lower())),up(float(v.upper())))
    return I(v)


def arr(q):
    return I(down(np.array([float(v.lower()) for v in q])),up(np.array([float(v.upper()) for v in q])))


def hull_array(A,B):
    return np.array([a.union(b) for a,b in zip(A.ravel(),B.ravel())],dtype=object).reshape(A.shape)


class Cubic:
    def __init__(self,raw,n,m):
        self.n=n;self.m=m
        z=np.full((n+3,m+1,3),arb(0),dtype=object)
        pos=0
        for j in range(3,n):
            for k in range(m+1):
                for a in range(3):
                    if a==2 and k==0:continue
                    z[j,k,a]=fact(float(raw[pos]));pos+=1
        if pos!=len(raw):raise ValueError('bank')
        self.k=[arb(v)/n for v in [0]*3+list(range(n+1))+[n]*3]
        self.z=z
        self.d=np.array([3*(z[i+1]-z[i])/(self.k[i+4]-self.k[i+1]) for i in range(len(z)-1)],dtype=object)
    def piece(self,t,span,d,K,Z):
        i=span+d
        row=[Z[j].copy() for j in range(i-d,i+1)]
        for lev in range(1,d+1):
            for j in reversed(range(lev,d+1)):
                a=i-d+j
                u=(t-K[a])/(K[a+d+1-lev]-K[a])
                row[j]=row[j-1]+(row[j]-row[j-1])*u
        return row[d]
    def at(self,t):
        zero=np.full((self.m+1,3),arb(0),dtype=object)
        if t.upper()<0 or t.lower()>1:return zero,zero.copy()
        low=max(0,int((t.lower()*self.n).floor().unique_fmpz()))
        high=min(self.n-1,int((t.upper()*self.n).floor().unique_fmpz()))
        val=der=None
        for j in range(low,high+1):
            u=hull(max(t.lower(),(arb(j)/self.n).lower()),min(t.upper(),(arb(j+1)/self.n).upper()))
            a=self.piece(u,j,3,self.k,self.z);b=self.piece(u,j,2,self.k[1:-1],self.d)
            val=a if val is None else hull_array(val,a)
            der=b if der is None else hull_array(der,b)
        if val is None:return zero,zero.copy()
        if t.lower()<0 or t.upper()>1:
            val=hull_array(val,zero);der=hull_array(der,zero)
        return val,der


class World:
    def __init__(self,raw):
        self.old=Cubic(raw['base_coefficients'],16,6)
        self.new=Cubic(raw['coefficients'],24,9)
        self.p=[fact(float(q)) for q in raw['pose']]
        if len(self.p)!=4:raise ValueError('actual 103 base pose')
        self.H=ExactHeight(65536)
        self.den=1-fact('.02')+self.H.h(arb(0))
        self.l=(1-fact('.997')+self.H.h(fact('.997')))/self.den
        self.right=(1-fact('.021')+self.H.h(fact('.021')))/self.den
    def coefficients(self,a,b):
        r=hull(a,b);h=self.H.h(r);w=-self.H.wrange(a,b)
        q=(1-r+h)/self.den;dq=(w-1)/self.den
        u=(q-self.l)/(self.right-self.l)
        C,D=self.new.at(u);c0,d0=self.old.at(u)
        C[:7]+=c0;D[:7]+=d0
        D*=dq/(self.right-self.l)
        a0,d,tx,ty=self.p
        phi=a0*d*h;s=phi.sin();c=phi.cos()
        v=(q-fact('.003'))/fact('.994')
        cl=hull(max(arb(0),min(arb(1),v.lower())),max(arb(0),min(arb(1),v.upper())))
        ds=30*cl**2*(1-cl)**2*dq/fact('.994')
        D[0,0]+=d*w*s+tx*ds;D[0,1]+=d*w*c+ty*ds
        D[1,0]+=c-a0*d*r*w*s;D[1,1]+=-s-a0*d*r*w*c;D[1,2]+=1
        C[1,0]+=r*c;C[1,1]-=r*s;C[1,2]+=r
        return C,D


def trig_table(m,sub,n=9):
    N=m*sub
    cs=[];sn=[]
    for k in range(n+1):
        t=[2*arb.pi()*k*hull(arb(j)/N,arb(j+1)/N) for j in range(N)]
        cs.append(arr([x.cos() for x in t]));sn.append(arr([x.sin() for x in t]))
    return cs,sn


def tangents(C,D,cs,sn):
    dr=[];dt=[]
    for a in range(3):
        f,df=(sn,cs) if a==2 else (cs,[-v for v in sn])
        U=as_i(D[0,a])*f[0];V=I(0.)
        for k in range(1,10):
            U+=as_i(D[k,a])*f[k]
            V+=as_i(C[k,a]*k)*df[k]
        dr.append(U);dt.append(V)
    return dr,dt


def inner_energy(v):
    u=[fact(float(x)) for x in v]
    m=len(u);h=2*arb.pi()/m;ave=sum(u)/m
    zero=[x-ave for x in u];tot=arb(0)
    for j,a in enumerate(zero):
        b=zero[(j+1)%m]
        tot+=h*(a*a+a*b+b*b)/6+(b-a)**2/(2*h)
    return tot


def angular_integrals(tr,lower,upper):
    modes=len(tr)//2;m=len(upper)
    h=2*arb.pi()/m;X=[fact(float(a)) for a in tr]
    phase=arb.pi()/2
    bnd=arb(0);cross=arb(0);base=arb(0)
    for k in range(1,modes+1):
        a,b=X[2*k-2:2*k]
        c=(k*phase).cos();s=(k*phase).sin()
        d,e=c*a-s*b,s*a+c*b
        power=fact('.02')**k
        base+=arb.pi()*k*power**2*(a*a+b*b)
        hwt=h*((k*h/2).sin()/(k*h/2))**2*k
        for j in range(m):
            C=(j*k*h).cos();S=(j*k*h).sin()
            bnd+=hwt*fact(float(lower[j]))*(d*S-e*C)
            cross+=hwt*power*fact(float(upper[j]))*(a*C+b*S)
    return base+2*cross,bnd


def fields(V,nextV,low,high,h,angular,part,index):
    a=as_i(V[index]);b=as_i(V[(index+1)%len(V)])
    c=as_i(nextV[index]);d=as_i(nextV[(index+1)%len(V)])
    slope1=(c-a)/as_i(high-low);slope2=(d-b)/as_i(high-low)
    radial=slope1+angular*(slope2-slope1)
    base=(b-a)/as_i(h);end=(d-c)/as_i(h)
    return radial,base+part*(end-base)


def integrate(world,edges,pv,dv,trace,sub,rate):
    m=pv.shape[1];N=m*sub;h=2*arb.pi()/m;tcell=2*arb.pi()/N
    cs,sn=trig_table(m,sub)
    ind=np.arange(N)//sub
    angular=I(down((np.arange(N)%sub)/sub),up((np.arange(N)%sub+1)/sub))
    upE=arb(0);dualE=arb(0);cells=0
    for i,(low,high) in enumerate(zip(edges[:-1],edges[1:])):
        n=max(4,int(math.ceil(float(high-low)*rate)))
        for j in range(n):
            a=low+(high-low)*j/n;b=low+(high-low)*(j+1)/n;r=as_i(hull(a,b))
            C,D=world.coefficients(a,b)
            U,V=tangents(C,D,cs,sn)
            nor=[U[(k+1)%3]*V[(k+2)%3]-U[(k+2)%3]*V[(k+1)%3] for k in range(3)]
            norm=sum(x.sq() for x in nor).sqrt()
            if np.any(norm.a<=0):return None,'inconclusive-immersion',i
            part=as_i(hull(arb(j)/n,arb(j+1)/n))
            gr,gt=fields(pv[i],pv[i+1],low,high,h,angular,part,ind)
            vr,vt=fields(dv[i],dv[i+1],low,high,h,angular,part,ind)
            power=I(1.)
            for k in range(1,len(trace)//2+1):
                ca,sa=trace[2*k-2:2*k]
                gr+=k*power*(cs[k]*ca+sn[k]*sa)
                power*=r
                gt+=k*power*(cs[k]*sa-sn[k]*ca)
            def price(x,y):
                term=sum((x*V[k]-y*U[k]).sq() for k in range(3))/norm
                # Positive summands. The denominator also covers a sequential (not only pairwise) sum.
                return fact(float(np.sum(term.b,dtype=np.float64)))/(1-fact(N)/2**52)*(b-a)*tcell
            upE+=price(gr,gt);dualE+=price(vr,vt);cells+=N
        if i%30==0:print('SHELLS_ENCLOSED',i,len(edges)-1,'cells',cells,flush=True)
    return (upE,dualE,cells),'complete',len(edges)-1


def main():
    cp,refp,wp,tp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True);ctx.prec=170
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('physical object')
    raw=np.load(wp);data=np.load(tp)
    if str(data['world'])!=cfg['world_sha'] or data['phase_index']*2!=data['phase_denominator']:raise ValueError('trial provenance')
    n,m=int(data['n']),int(data['m'])
    ref=FastProfile(refp,cfg['reference_parameters'])
    radii=np.unique(np.r_[np.linspace(.02,1.,n+1),ref.true.breakpoints,
                          np.interp(np.linspace(0.,1.,n+1),ref.q[::-1],ref.r[::-1])])
    radii=radii[(radii>=.02)&(radii<=1.)];radii=radii[np.r_[True,np.diff(radii)>1.e-12]]
    edges=[fact('.02'),*[fact(float(x)) for x in radii[1:-1]],arb(1)]
    pv=data['upper_correction'].reshape(len(edges),m);dv=data['lower_stream'].reshape(len(edges),m)
    trace=data['trace']
    if np.any(pv[-1]!=0):raise ValueError('upper boundary datum')
    cross,B=angular_integrals(trace,dv[-1],pv[0])
    inner_up=inner_energy(pv[0])+cross
    inner_dual=inner_energy(dv[0])
    world=World(raw)
    for sub,rate in cfg['directed_partitions']:
        val,status,where=integrate(world,edges,pv,dv,trace,sub,rate)
        if val is None:
            print('REFINE_TRIAL_ENCLOSURE',status,where,flush=True);continue
        upper,stream,cells=val
        up0=upper+inner_up
        low0=2*B-stream-inner_dual
        if low0.lower()<=0:continue
        ratio=low0.lower()/up0.upper()
        eps=(ratio-1)/(ratio+1)
        print('STRICT_BOUNDARY_PRICE',cells,sub,rate,'upper',up0.upper(),'lower',low0.lower(),
              'ratio at least',ratio.lower(),'epsilon at least',eps.lower(),flush=True)
        item=dict(cells=cells,sub=sub,rate=rate,upper=str(up0.upper()),lower=str(low0.lower()),
                  eps=str(eps.lower()),ratio=str(ratio.lower()))
        (out/'directed-boundary-comparison.json').write_text(json.dumps(item)+'\n')
        if eps>fact('1/10000'):return
    raise ArithmeticError('directed trial gap did not close')
if __name__=='__main__':
    main()
