"""Directed cylindrical cell enclosure for a real material-clock world."""
import argparse
from fractions import Fraction
import hashlib
import math
from pathlib import Path
import numpy as np
from clock_full_gram_bound import roots_and_reversal,radial_transform,upward


B=1<<112
def down(x): return np.nextafter(x,-np.inf)
def up(x): return np.nextafter(x,np.inf)
class I:
    __slots__=("l","h")
    def __init__(self,l,h=None): self.l=l;self.h=l if h is None else h
    def __add__(self,z):return I(down(self.l+z.l),up(self.h+z.h))
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,z):return self+(-z)
    def __mul__(self,z):
        a,b,c,d=self.l*z.l,self.l*z.h,self.h*z.l,self.h*z.h
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),
                 up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    def inv(self):
        if np.min(self.l)<=0: raise ArithmeticError("nonpositive interval divisor")
        return I(down(1/self.h),up(1/self.l))
    def __truediv__(self,z):return self*z.inv()
    def sq(self):
        a,b=self.l*self.l,self.h*self.h
        return I(np.maximum(0,down(np.where((self.l<=0)&(self.h>=0),0,np.minimum(a,b)))),
                 up(np.maximum(a,b)))
    def sqrt(self):
        if np.min(self.l)<0:raise ArithmeticError("negative square-root lower endpoint")
        return I(np.maximum(0,down(np.sqrt(self.l))),up(np.sqrt(self.h)))
    def maxabs(self):return np.maximum(-self.l,self.h)


def dot(x,y):
    return (x[0]*y[0])+(x[1]*y[1])+(x[2]*y[2])
def norm2(x):
    return x[0].sq()+x[1].sq()+x[2].sq()
def cross(x,y):
    return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]
def vadd(x,y):
    return [p+q for p,q in zip(x,y)]
def vscale(k,x):
    return [k*t for t in x]
def rot(x):
    return [-x[1],x[0],I(0.)]
def frac(v):
    f=float(v)
    return I(down(f),up(f))


def radial_intervals(state,N):
    values,modes=state["x"],state["modes"]
    modes=np.asarray(modes,dtype=int); ns=max(modes[:,1]).item(); cfg={}
    if len(values)!=len(modes) or len(set(map(tuple,modes)))!=len(modes):
        raise ValueError("expected one scalar per distinct world Fourier atom")
    if N<=2*ns or any(c not in (0,1,2) or n<0 or j<0 for c,n,j,k in modes):
        raise ValueError("invalid world mode or insufficient radial grid")
    for row,v in zip(modes,values):
        if v:
            c,n,j,k=map(int,row)
            cfg.setdefault((c,j,k),{})[n]=Fraction.from_float(float(v))
    roots,rev,err=roots_and_reversal(N,B)
    result=[]
    for (c,j,k),a in cfg.items():
        D=max(x.denominator for x in a.values());U=2*D
        odd=bool(j%2) if c<2 else not bool(j%2)
        pol=[[0]*(2*ns+1) for t in range(2)]
        for n,value in a.items():
            v=int(value*D)
            for h in (-1,1):
                pol[int(odd)][ns+h*n]+=v*(-h if odd else 1)
        vals=[]; radii=[]; lip=[]
        for p in range(4):
            xs,_,rad=radial_transform(*pol,ns,U,B,roots,rev,err)
            first=sum(abs(n)*(abs(pol[0][ns+n])+abs(pol[1][ns+n])) for n in range(-ns,ns+1))
            second=sum(n*n*(abs(pol[0][ns+n])+abs(pol[1][ns+n])) for n in range(-ns,ns+1))
            direct=upward(22*B*first,7*N*U)
            quadratic=upward(22**2*B*second,2*7**2*N*N*U)
            vals.append(xs);radii.append(rad-direct);lip.append((direct,quadratic))
            pol=[[-n*t for n,t in enumerate(pol[1],start=-ns)],
                 [n*t for n,t in enumerate(pol[0],start=-ns)]]
        rows=[]
        for p in range(3):
            dr=[]
            for g in range(N):
                d1=abs(vals[p+1][g])+radii[p+1]
                dr.append(radii[p]+min(lip[p][0],upward(22*d1,7*N)+lip[p][1]))
            lo=down(np.array([(x-r)/B for x,r in zip(vals[p],dr)]))
            hi=up(np.array([(x+r)/B for x,r in zip(vals[p],dr)]))
            rows.append(I(lo,hi))
        result.append((c,2*j,k,rows))
    return result


def angular_bounds(m,k,c,order,M,U,roots,N,rooterr):
    if k and U==1:return I(-float(abs(m)**order),float(abs(m)**order))
    a=np.arange(M).reshape(1,M,1);u=np.arange(U).reshape(1,1,U)
    idx=(m*a*(N//M)+k*u*(N//U)+(order-int(c==1))*(N//4))%N
    rr=np.array([p/B for p,q in roots]); si=np.array([q/B for p,q in roots])
    co=I(down(down(rr[idx])-up(rooterr/B)),up(up(rr[idx])+up(rooterr/B)))
    dx=frac(Fraction(22,7)*(Fraction(abs(m),M)+Fraction(abs(k),U))).h if (m or k) else 0.
    # One short Taylor interval uses the derivative at the dyadic grid node.
    radius=up(up(up(up(np.abs(si[idx]))+up(rooterr/B))*dx)+up(.5*up(dx*dx)))
    q=I(np.maximum(-1.,down(co.l-radius)),np.minimum(1.,up(co.h+radius)))
    return q*I(float(m**order))


class Cells:
    def __init__(self,state,N,M,U):
        if N%M or N%U:raise ValueError("angular and temporal grids must divide radial FFT size")
        self.N,self.M,self.U=N,M,U
        self.parts=radial_intervals(state,N)
        roots,rev,err=roots_and_reversal(N,B)
        self.angular={(c,m,k,b):angular_bounds(m,k,c,b,M,U,roots,N,err)
                      for c,m,k,F in self.parts for b in range(3)}
    def fields(self,start,end):
        data={}
        for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            rr=[I(0.),I(0.),I(0.)]
            for c,m,k,F in self.parts:
                if b and not m:continue
                scale=self.angular[c,m,k,b]
                p=I(F[a].l[start:end,None,None],F[a].h[start:end,None,None])
                rr[c]=rr[c]+p*scale
            data[a,b]=rr
        P,S,Qt,SS,SQt,QQt=[data[v] for v in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]]
        Q=vadd(Qt,rot(P));SQ=vadd(SQt,rot(S))
        QQ=vadd(vadd(QQt,vscale(I(2.),rot(Qt))),rot(rot(P)))
        return P,S,Q,SS,SQ,QQ


def stats(state,N,M,U,C,D,offset,output=None):
    cells=Cells(state,N,M,U)
    lim=frac(C); h=frac(offset)
    cache=None
    if output is not None:
        if U!=1:raise ValueError("pair cache expects uniform full-time bounds")
        cache=np.memmap(output,dtype="<f4",mode="w+",shape=(N,M,12,2))
    result=dict(D=0.,curvature_fail=0,curvature_diagonal=float("inf"),det=float("inf"),
                max_azimuth_normal=0.,min_radius=10.,min_normal=10.,max_clock_tilt=0.,max_qspeed=0.)
    for s in range(0,N,48):
        w=cells.fields(s,min(s+48,N))
        P,S,Q,SS,SQ,QQ=w
        Nw=vscale(I(-1.),cross(S,Q));nn=norm2(Nw).sqrt(); nu=vscale(nn.inv(),Nw)
        E,F,G=norm2(S),dot(S,Q),norm2(Q)
        L,Bb,H=dot(Nw,SS),dot(Nw,SQ),dot(Nw,QQ)
        fac=lim*nn
        for sign in (-1.,1.):
            pm=I(sign)
            a,b,c=fac*E+pm*L,fac*F+pm*Bb,fac*G+pm*H
            det=a*c-b.sq()
            result['curvature_diagonal']=min(result['curvature_diagonal'],a.l.min(),c.l.min())
            result['det']=min(result['det'],det.l.min())
            result['curvature_fail']+=int(np.sum((a.l<=0)|(c.l<=0)|(det.l<=0)))
        r=(P[0].sq()+P[1].sq()).sqrt(); az=(P[0]*nu[1]-P[1]*nu[0])/r
        result["max_clock_tilt"]=max(result["max_clock_tilt"],(P[1]/P[0]).maxabs().max())
        result["max_qspeed"]=max(result["max_qspeed"],norm2(Q).sqrt().h.max())
        if cache is not None:
            vals=[*P,*S,*Q,r,norm2(S).sqrt(),norm2(Q).sqrt()]
            for i,v in enumerate(vals):
                cache[s:min(s+48,N),:,i,0]=np.nextafter(v.l[:,:,0].astype("<f4"),np.float32(-np.inf))
                cache[s:min(s+48,N),:,i,1]=np.nextafter(v.h[:,:,0].astype("<f4"),np.float32(np.inf))
        result['D']=max(result['D'],up(2*norm2(P).sqrt().h.max()))
        result['max_azimuth_normal']=max(result['max_azimuth_normal'],az.maxabs().max())
        result['min_radius']=min(result['min_radius'],r.l.min())
        result['min_normal']=min(result['min_normal'],nn.l.min())
    if cache is not None:cache.flush()
    print(result,flush=True)
    ok=(result["curvature_fail"]==0 and result["D"]<frac(D).l
        and result["max_azimuth_normal"]<frac(Fraction(18,1000)).l
        and result["max_clock_tilt"]<frac(Fraction(6,1000)).l
        and result["min_radius"]>frac(Fraction(28,100)).h
        and C*offset<1 and 2*offset>=D/Fraction(5))
    return ok


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("state",type=Path)
    p.add_argument("--radial",type=int,default=8192);p.add_argument("--angles",type=int,default=128)
    p.add_argument("--times",type=int,default=1)
    p.add_argument("--pair-cache",type=Path)
    args=p.parse_args();print("world",hashlib.sha256(args.state.read_bytes()).hexdigest(),args.radial,args.angles,args.times,flush=True)
    with np.load(args.state,allow_pickle=False) as state:
        ok=stats(state,args.radial,args.angles,args.times,Fraction(181,50),Fraction(11,4),Fraction(11,40),args.pair_cache)
    if not ok:raise SystemExit(1)
