"""Correlated finite-bridge and arithmetic-reference radial and angular jet enclosures."""
import bisect
from functools import lru_cache
from fractions import Fraction as Q
import importlib.util
import math
from pathlib import Path
import numpy as np
from mpmath import iv

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("strong_true_frame",HERE/"3f95_strong_99958_correlated_frame.py")
angular=importlib.util.module_from_spec(spec)
spec.loader.exec_module(angular)
M=angular.M
I=M.I
outer=M.outer
KEYS=((1,0),(0,1),(2,0),(1,1),(0,2))
iv.dps=45


def box_abs(q):
    return np.maximum(abs(q[0]),abs(q[1]))


def vector_union(a,b):
    return [I.union(x,y) for x,y in zip(a,b)]


@lru_cache(maxsize=512)
def exponent_powers(t,L):
    return M.exponent_table(t,L,np.arange(81))


@lru_cache(maxsize=512)
def native_factors(t0,t1,L,r):
    return M.inlet_factors(t0,t1,L,r)


class Physical:
    def __init__(self,F,frame,cut,actual=True,rows=None):
        self.L=F.L
        self.frame=frame
        self.rows=[(t,w,coef[:3]) for t,w,coef in M.algebra(F,cut,actual)] if rows is None else rows
        self.ends=[y[0] for y in self.rows]+[Q(1)]
        self.ids=frame.k//3

    def where(self,t):
        return min(len(self.rows)-1,max(0,bisect.bisect_right(self.ends,t)-1))

    def one(self,i,t0,t1,angle_width,keys):
        T,W,C=self.rows[i]
        if t0<T or t1>T+W or t0>t1:
            raise ValueError("A physical enclosure crossed a radial definition")
        z=((M.qbox((t0-T)/W))[0],(M.qbox((t1-T)/W))[1])
        e=exponent_powers(t1,self.L)[0][self.ids],exponent_powers(t0,self.L)[1][self.ids]
        terms={}
        modes={}
        factors={}
        result={}
        for r,b in keys:
            if r not in factors:
                factors[r]=native_factors(t0,t1,self.L,r) if T<Q(.095) else None
            if r not in modes:
                p,q=C[r]
                modes[r]=I.add(outer.horner(p,z),I.mult(outer.horner(q,z),e))
            def at_order(j):
                if (r,j) not in terms:
                    modesum=self.frame.evaluate(modes[r],j)
                    kern=self.frame.germ(r,j,factors[r])
                    terms[r,j]=[I.add(v,w) for v,w in zip(modesum,kern)]
                return terms[r,j]
            box=at_order(b)
            if np.max(angle_width)>0:
                def global_norm(j):
                    val=angular.positive_sum(box_abs(modes[r])*(self.frame.k+1.)**j)
                    if factors[r] is not None:
                        for d,f in enumerate(factors[r]):
                            val=float(I.hi(val+I.hi(box_abs(f)*self.frame.global_bound[d,j])))
                    return val
                budget=global_norm(b+1)
                if b<=1:
                    # First angular Taylor term in a single fixed frame at theta_i.
                    # A global Cartesian bound on the next derivative pays every intermediate angle.
                    der=at_order(b+1)
                    curvature=global_norm(b+2)
                    width=[I.hi(angle_width*I.hi(box_abs(v)+I.hi(.5*I.hi(angle_width*curvature)))) for v in der]
                    top=I.hi(angle_width*budget)
                    width=[np.minimum(x,top) for x in width]
                else:
                    width=[I.hi(angle_width*budget)]*3
                box=[angular.widen(v,w) for v,w in zip(box,width)]
            result[r,b]=box
        return result

    def jets(self,t0,t1,angle_width=0.,keys=KEYS):
        if t0<0 or t1>1 or t0>t1:
            raise ValueError("Application left the material bridge")
        first,last=self.where(t0),self.where(t1)
        found=None
        for i in range(first,last+1):
            a=max(t0,self.ends[i])
            b=min(t1,self.ends[i+1])
            if a>b:
                continue
            q=self.one(i,a,b,angle_width,keys)
            found=q if found is None else {k:vector_union(found[k],q[k]) for k in keys}
        return found


def weighted_metric(jets):
    V,U,A,B=map(jets.get,((1,0),(0,1),(2,0),(1,1)))
    E=I.add(M.pos_average(I.normsq(V)),I.pt(2.**-60))
    G=I.add(M.pos_average(I.normsq(U)),I.pt(2.**-60))
    def signed_mean(z):
        # Signed sum with a magnitude-dependent outward allowance.
        l,h=z
        error=angular.positive_sum(np.maximum(abs(l),abs(h)))*2e-12+1e-280
        return I.lo((l.sum()-error)/len(l)),I.hi((h.sum()+error)/len(l))
    return E,G,I.mult(I.pt(2.),signed_mean(I.dot(V,A))),I.mult(I.pt(2.),signed_mean(I.dot(U,B)))


class Target:
    def __init__(self,raw):
        if raw.frame.n!=181:
            raise ValueError("The registered target uses exactly 181 material angles")
        self.raw=raw

    @lru_cache(maxsize=512)
    def interval(self,t0,t1):
        E,G,Es,Gs=weighted_metric(self.raw.jets(t0,t1,0.,KEYS[:4]))
        edge=False
        if t0<Q(.0002):
            x=iv.mpf(.16)+iv.mpf(self.raw.L)*iv.mpf([M.qbox(t0)[0],M.qbox(t1)[1]])
            E=I.union(E,I.pt(1.))
            G=I.union(G,tuple(I.iv_pair((1+10*x**4)**2)))
            edge=True
        if t1>1-Q(.0002):
            t=iv.mpf([M.qbox(t0)[0],M.qbox(t1)[1]])
            r=iv.mpf(.675)+iv.mpf(self.raw.L)*(1-t)
            w=iv.mpf(.000055)*(r/iv.mpf(.5))**(-17)
            E=I.union(E,tuple(I.iv_pair(1+w**2)))
            G=I.union(G,tuple(I.iv_pair(r**2)))
            edge=True
        if E[0]<=0 or G[0]<=0:
            raise ArithmeticError("Positive target floor was not demonstrated")
        return E,G,Es,Gs,edge


class Chart:
    """The literal cosine/sine displacement and all six derivatives of the material map."""
    def __init__(self,F,clock,frame):
        with np.load(clock,allow_pickle=False) as data:
            C=data["C"].copy()
            self.cap=Q(float(data["cap"]))
            self.sp=int(data["spans"])
            self.mo=int(data["modes"])
            if (not 0<=self.mo<=80 or self.sp<2 or not 0<self.cap<=1 or C.shape!=(self.sp-1,2*self.mo+1)
                or not np.isfinite(C).all()):
                raise ValueError("Unsupported chart dimensions or closed support")
            if str(data["frozenSHA"])!=F.ids[2] or float(data["L"])!=F.L:
                raise ValueError("The chart belongs to another frozen problem")
        self.L=Q(F.L)
        self.n=frame.n
        self.zero=not np.any(C)
        self.k=np.r_[np.arange(self.mo+1),np.arange(1,self.mo+1)]*3
        self.radial=np.arange(len(self.k))<=self.mo
        ph=frame.angles.bands(self.k)
        self.tables={}
        for j in range(3):
            i=(j-(~self.radial).astype(int))%4
            trig=(i==0)*ph[0]-(i==1)*ph[1]-(i==2)*ph[0]+(i==3)*ph[1]
            self.tables[j]=trig*self.k**j
        self.rows=[]
        for span in range(self.sp):
            basis,T,W=outer.bspline_controls(self.sp,span)
            T,W=T*self.cap,W*self.cap
            matrix=np.array([[sum(w[j]*Q(C[k,i]) for k,w in basis.items()) for i in range(C.shape[1])] for j in range(6)],dtype=object)
            derivative=[]
            for j in range(3):
                derivative.append((I.lo(np.asarray(matrix,float)),I.hi(np.asarray(matrix,float))))
                matrix=np.array([(k+1)*r/(W*self.L) for k,r in enumerate(matrix[1:])],dtype=object)
            self.rows.append((T,W,derivative))
        self.edges=[v[0] for v in self.rows]+[self.cap]

    def jets(self,t0,t1,halfangle):
        keys=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        zero=I.pt(np.zeros(self.n))
        zjet={q:(zero,zero) for q in keys}
        if self.zero or t0>=self.cap:
            return zjet
        found=zjet if t1>self.cap else None
        for ra,rw,dx in self.rows:
            a=max(ra,t0)
            b=min(ra+rw,t1)
            if a>b:
                continue
            z=(M.qbox((a-ra)/rw)[0],M.qbox((b-ra)/rw)[1])
            out={}
            for r,j in keys:
                co=outer.horner(dx[r],z)
                values=[]
                for ids in (self.radial,~self.radial):
                    l,h=co[0][ids],co[1][ids]
                    coeff=(l+h)/2
                    mag=np.maximum(abs(l),abs(h))
                    widths=(h-l)/2+4e-15*(mag+1e-290)
                    weights=self.k[ids]**j
                    amp=angular.positive_sum(mag*weights)
                    err=angular.positive_sum(widths*weights)+3e-12*(amp+1e-280)
                    err=I.hi(err+I.hi(halfangle*angular.positive_sum(mag*weights*self.k[ids])))
                    mid=self.tables[j][:,ids]@coeff
                    values.append(angular.widen(I.pt(mid),err))
                out[r,j]=values
            found=out if found is None else {q:[I.union(x,y) for x,y in zip(found[q],out[q])] for q in keys}
        if found is None:
            raise ArithmeticError("Uncovered material-chart support")
        return found
