"""Directed half-sector Cartesian jets of the complete R327 strong bridge at material grid midpoints."""
import hashlib
import importlib.util
import math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from mpmath import iv

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("whole_meridian_data",HERE/"3f95_strong_99958_directed_meridian.py")
M=importlib.util.module_from_spec(sp)
sp.loader.exec_module(M)
I=M.I
outer=M.outer
iv.dps=45


def magnitude(x):
    return np.maximum(abs(x[0]),abs(x[1]))


def widen(x,error):
    return I.lo(x[0]-error),I.hi(x[1]+error)


def positive_sum(x):
    return float(I.hi(np.sum(x)*(1+2e-12)+1e-290))


class RationalAngles:
    """Certified sin/cos midpoints at all integer multiples of pi/(6*n)."""
    def __init__(self,n):
        self.n=n
        self.quarter=3*n
        self.sin=np.empty(self.quarter+1)
        for k in range(self.quarter+1):
            l,h=I.iv_pair(iv.sin(k*iv.pi/(6*n)))
            if h-l>1e-14:
                raise ArithmeticError("Insufficient directed trigonometric precision")
            self.sin[k]=(l+h)/2

    def lookup(self,phase):
        q=phase%(4*self.quarter)
        reflected=q%(2*self.quarter)
        index=np.minimum(reflected,2*self.quarter-reflected)
        return np.where(q>=2*self.quarter,-self.sin[index],self.sin[index])

    def bands(self,k,indices=None):
        if indices is None:
            indices=np.arange(self.n,dtype=np.int64)
        phase=(2*np.asarray(indices,dtype=np.int64)[:,None]+1)*np.asarray(k,dtype=np.int64)
        return self.lookup(phase+self.quarter),self.lookup(phase)


def native_all(S,angles):
    """All twelve actual native vectors in one small streamed angular transform."""
    n=S.shape[1]
    k=np.arange(n,dtype=np.int64)
    multiplier=np.full(n,2.)
    multiplier[[0,-1]]=1.
    real=[]
    imag=[]
    budget=[]
    for d in range(3):
        for b in range(4):
            weight=multiplier*(k**b)
            z=S[d]*((1,1j,-1,-1j)[b])*weight[:,None]
            real.append(z.real)
            imag.append(z.imag)
            budget.append((2e-12*((abs(S[d].real)+abs(S[d].imag))*weight[:,None]).sum(axis=0)+1e-285)*(1+2e-12))
    r=np.concatenate(real,axis=1)
    i=np.concatenate(imag,axis=1)
    values=np.empty((angles.n,r.shape[1]))
    for a in range(0,angles.n,48):
        ix=np.arange(a,min(angles.n,a+48))
        co,si=angles.bands(k,ix)
        values[ix]=co@r-si@i
    result={}
    for d in range(3):
        for b in range(4):
            j=4*d+b
            result[d,b]=[widen(I.pt(values[:,3*j+p]),I.hi(budget[j][p])) for p in range(3)]
    return result


def read_material(table,n):
    if (table["schema"]!="R327-anchored-true-position-and-tangent-v1" or table["grid"]!="half"
        or table["nodes"]!=n or table["generatorSHA256"]!=hashlib.sha256((HERE/"3f95_r327_position_enclosure.cjs").read_bytes()).hexdigest()
        or table["originalSHA256"]!="25f177678620c57338c52b84568b8ac2f08e8e35d904827b84bec311f52d0cfd"
        or [v[0] for v in table["rows"]]!=list(range(n))):
        raise ValueError("Wrong R327 true half-sector point/tangent table")
    z=np.array([v[1:] for v in table["rows"]])
    return [[(z[:,b,j,0],z[:,b,j,1]) for j in range(2)]+[I.pt(np.zeros(n))] for b in range(3)]


class AngularFrame:
    """Coordinates of Cartesian derivatives in the orthonormal frame of each cell center."""
    def __init__(self,F,n,table):
        self.n=n
        self.frame=read_material(table,n)
        desc,dc=F.ends.incoming_modes(80)
        comp,k=np.array(desc).T
        self.k=k
        # Basis of b-th global Cartesian derivative, expressed in the local frame at
        # theta_i. The frame is held fixed when Taylor expanding nearby Cartesian vectors.
        self.angles=RationalAngles(n)
        phase=self.angles.bands(k)
        self.basis={}
        def scalar(j):
            i=(j-(comp==1).astype(int))%4
            trig=(i==0)*phase[0]-(i==1)*phase[1]-(i==2)*phase[0]+(i==3)*phase[1]
            return trig*k**j
        for b in range(4):
            A=np.zeros((n,3,len(k)))
            for j in range(b+1):
                for i in (0,1):
                    a=(i+b-j)%4
                    A[:,a%2,comp==i]+=(-1.)**(a//2)*math.comb(b,j)*scalar(j)[:,comp==i]
            A[:,2,comp==2]=scalar(b)[:,comp==2]
            self.basis[b]=A
        cs=[widen(I.pt(q[:,0]),2e-14) for q in self.angles.bands([1])]
        S=F.ends.core.spectrum[-1]
        if S.shape!=(3,3073,3):
            raise ValueError("Incomplete native collar spectrum")
        full=native_all(S,self.angles)
        leak=M.inlet.symmetry_error(S)
        bare_position=float(I.hi(np.max(I.iroot(I.normsq(self.frame[0]))[1])+I.iv_pair(iv.pi/(6*n))[1]+1e-13))
        residual={}
        global_bound={}
        for d in range(3):
            for b in range(4):
                vec=full[d,b].copy()
                if d==0 and b<3:
                    vec=[I.add(v,w) for v,w in zip(vec,self.frame[b])]
                if d==0 and b==3:
                    # gamma'''=kappa' N-kappa^2 T; original |kappa'|<66.244,
                    # |kappa|<4.592. Using 90 in each coordinate is conservative.
                    vec[:2]=[widen(q,90.) for q in vec[:2]]
                if b==0 and d<2:
                    vec[2]=I.add(vec[2],I.add(I.pt(.35),I.pt(.16)) if d==0 else I.pt(1.))
                ex=[I.add(I.mult(cs[0],vec[0]),I.mult(cs[1],vec[1])),
                    I.sub(I.mult(cs[0],vec[1]),I.mult(cs[1],vec[0])),vec[2]]
                eff=self.evaluate(I.pt(dc[d]),b)
                cell=[I.sub(q,w) for q,w in zip(ex,eff)]
                if b<=2:
                    error=I.hi(2*leak[d,b])
                else:
                    # The norm of each full third-derivative native coefficient field,
                    # without any dihedral assumption, bounds twice its discrepancy.
                    raw=abs(S[d].real)+abs(S[d].imag)
                    kk=np.arange(len(raw),dtype=np.int64)
                    ww=np.full(len(raw),2.)
                    ww[[0,-1]]=1.
                    error=I.hi(2*positive_sum(raw*(ww*kk**3)[:,None]))
                residual[d,b]=[widen(q,error) for q in cell]
                # Independent uniform angular bounds retain every native mode. The
                # true gamma and its first three derivatives are bounded componentwise.
                kk=np.arange(len(S[d]),dtype=np.int64)
                ww=np.full(len(kk),2.)
                ww[[0,-1]]=1.
                term=positive_sum((abs(S[d].real)+abs(S[d].imag))*(ww*kk**b)[:,None])
                bare=(bare_position,1.,4.592,90.)[b] if d==0 else 0.
                if b==0 and d<2:
                    bare+=1.
                global_bound[d,b]=I.hi(bare+term+positive_sum(abs(dc[d])*(k+1.)**b)+1e-10)
        self.residual=residual
        self.global_bound=global_bound

    def evaluate(self,radial,b):
        l,h=radial
        mid=(l+h)/2
        mag=np.maximum(abs(l),abs(h))
        width=(h-l)/2+4e-15*(mag+1e-290)
        growth=(self.k+1.)**b
        bound=positive_sum(growth*width)+3e-12*(1+positive_sum(growth*mag))
        A=self.basis[b]
        return [widen(I.pt(A[:,j,:]@mid),I.hi(bound)) for j in range(3)]

    def germ(self,r,b,factors):
        ret=[I.pt(np.zeros(self.n)) for _ in range(3)]
        if factors is None:
            return ret
        for d,w in enumerate(factors):
            ret=[I.add(x,I.mult(w,y)) for x,y in zip(ret,self.residual[d,b])]
        return ret

    def field_value(self,coeff,r,b,z,ex,factor):
        p,q=coeff[r]
        radial=I.add(outer.horner(p,z),I.mult(outer.horner(q,z),ex))
        low=self.evaluate(radial,b)
        return [I.add(a,c) for a,c in zip(low,self.germ(r,b,factor))]

    def derivative_budget(self,coeff,r,b,z,ex,factor):
        p,q=coeff[r]
        radial=I.add(outer.horner(p,z),I.mult(outer.horner(q,z),ex))
        # For a single radial/azimuthal term rotating by e^{iu}, its b-th
        # Cartesian angular derivative has Euclidean norm <=(1+k)^b times amplitude.
        out=positive_sum(magnitude(radial)*(self.k+1.)**b)
        if factor is not None:
            for d,w in enumerate(factor):
                # The source estimates are Euclidean: gamma''' uses |k'|+k²<90.
                out=float(I.hi(out+I.hi(magnitude(w)*self.global_bound[d,b])))
        return float(I.hi(out))
