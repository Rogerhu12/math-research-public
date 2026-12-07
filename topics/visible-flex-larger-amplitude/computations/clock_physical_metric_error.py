"""Rational coefficient certificate for a physically symmetric material jet.

The exact design domain is cos(ns)cos(mq) for E,G and sin(ns)sin(mq)
for F with m=4*l. An input with incompatible dependent jet rows fails.
A supplied real material Fourier export can include roundoff outside this
domain. Every signed frequency is debited in the uniform error estimate.
"""
import argparse
import hashlib
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np

import clock_intrinsic_rank as ar
import clock_global_spd


def packed_product(a,b):
    """Multiply two integer polynomials without roundoff by balanced packing."""
    ax=max(map(abs,a)); bx=max(map(abs,b))
    c=[0]*(len(a)+len(b)-1)
    if not ax or not bx:
        return c
    bits=(min(len(a),len(b))*ax*bx).bit_length()+2
    base=1<<bits
    def pack(v):
        z=0
        for t in reversed(v):
            z=(z<<bits)+t
        return z
    z=pack(a)*pack(b)
    for i in range(len(c)):
        v=z&(base-1)
        if 2*v>=base:
            v-=base
        c[i]=v
        z=(z-v)>>bits
    if z:
        raise ArithmeticError("packed polynomial overflow")
    return c


def gaussian_product(a,b):
    x,y=a
    u,v=b
    re=packed_product(x,u); im=packed_product(y,v)
    mixed=packed_product([e+f for e,f in zip(x,y)],[e+f for e,f in zip(u,v)])
    return ([p-q for p,q in zip(re,im)],
            [h-p-q for h,p,q in zip(mixed,re,im)])


def full_gram(data,transport_only=True):
    x,modes=data["x"],data["modes"]
    if modes.shape!=(len(x),4):
        raise ValueError("invalid mode layout")
    ns=int(max(modes[:,1]))
    ell=min(int(max(modes[:,2])),2*int(max(abs(modes[:,3]))))
    D=max(float(a).as_integer_ratio()[1] for a in x)
    def cols():
        return [[[[0]*(2*ns+1) for _ in range(2)] for _ in range(3)]
                for _ in range(2)]
    # Two columns of the true derivative in the rotating orthonormal frame.
    derivative=defaultdict(cols)
    for v,row in zip(x,modes):
        if v==0:
            continue
        c,n,j,k=map(int,row)
        sin_s=bool(j%2) if c<2 else not bool(j%2)
        a,b=float(v).as_integer_ratio()
        weight=a*(D//b)
        for e in (-1,1):
            for h in (-1,1):
                t=e*n+ns
                m=h*2*j
                phase=(-e*int(sin_s)-h*int(c==1))%4
                turn=(phase+1)%4
                M=derivative[m,h*k]
                w=weight*(1 if turn<2 else -1)
                M[0][c][turn%2][t]+=e*n*w
                M[1][c][turn%2][t]+=m*w
                if c<2:
                    w=weight*(1 if phase<2 else -1)
                    M[1][1-c][phase%2][t]+=(1 if c==0 else -1)*w
    rows=[defaultdict(lambda:[[0]*(4*ns+1) for _ in range(2)]) for _ in range(3)]
    for (m,k),left in derivative.items():
        for (h,l),right in derivative.items():
            if transport_only and m+h+4*(k+l):
                continue
            wave=m+h if transport_only else (m+h,k+l)
            for entry,(i,j) in enumerate(((0,0),(0,1),(1,1))):
                totals=rows[entry][wave]
                for c in range(3):
                    if not any(map(any,left[i][c])) or not any(map(any,right[j][c])):
                        continue
                    vals=gaussian_product(left[i][c],right[j][c])
                    for t in range(2):
                        totals[t]=[p+q for p,q in zip(totals[t],vals[t])]
    return rows,(4*D)**2,2*ns,ell


class K:
    """An element a+b*sqrt(3), with exact rational components."""
    __slots__=("a","b")
    def __init__(self,a=0,b=0):
        self.a,self.b=Fraction(a),Fraction(b)
    def __add__(self,v):
        return K(self.a+v.a,self.b+v.b)
    def __sub__(self,v):
        return K(self.a-v.a,self.b-v.b)
    def __mul__(self,v):
        return K(self.a*v.a+3*self.b*v.b,self.a*v.b+self.b*v.a)
    def scale(self,v):
        return K(self.a*v,self.b*v)
    def inv(self):
        den=self.a**2-3*self.b**2
        return K(self.a/den,-self.b/den)
    def __bool__(self):
        return bool(self.a or self.b)


zero=K()


def independent_system(matrix, right):
    """Solve the row system or reject an incompatible exact dependent row."""
    d=len(matrix)
    rows=[r[:]+[y] for r,y in zip(matrix,right)]
    pivots=[]
    for col in range(d):
        rank=len(pivots)
        p=next((i for i in range(rank,d) if rows[i][col]),None)
        if p is None:
            continue
        rows[rank],rows[p]=rows[p],rows[rank]
        inv=rows[rank][col].inv()
        rows[rank]=[v*inv for v in rows[rank]]
        for i in range(d):
            if i!=rank and rows[i][col]:
                mult=rows[i][col]
                rows[i]=[a-mult*b for a,b in zip(rows[i],rows[rank])]
        pivots.append(col)
    if any(r[-1] for r in rows[len(pivots):]):
        raise ArithmeticError("literal jets violate exact physical symmetry/band identities")
    out=[zero]*d
    for i,col in enumerate(pivots):
        out[col]=rows[i][-1]
    return out,len(pivots)


def fourier_derivatives(n,m,odd,order):
    # Twice each exact meridian trigonometric derivative, with its power n^a.
    out=[]
    for a,b in order:
        us=ar.COS2[(n+3*a-(3 if odd else 0))%12]
        qphase=(m//4+b-int(odd))%4
        tq=(1,0,-1,0)[qphase]
        z=n**a*m**b*tq
        out.append(K(Fraction(z*us[0],2),Fraction(z*us[1],2)))
    return out


def prescribed_coefficients(data, correction_norm=False):
    if not np.array_equal(data["pin_frequency"],np.arange(15)):
        raise ValueError("expected 45 material-jet constraints")
    order=[(a,b) for a in range(5) for b in range(5-a)]
    gram,D,radial,ell=full_gram(data)
    physical=[]
    ranks=[]
    differences=[]
    for idx in range(3):
        odd=idx==1
        freq=[(n,m) for n in range(int(odd),radial+1)
                     for m in range(4*int(odd),4*ell+1,4)]
        total={}
        gamma=[]
        W=[]
        A=[]
        for n,m in freq:
            real,imag=gram[idx][m]
            if imag[n+radial]:
                raise ArithmeticError("unexpected imaginary part of physical Gram")
            norm=(2 if n else 1)*(2 if m else 1)
            sgn=-1 if odd else 1
            gamma.append(Fraction(sgn*norm*real[n+radial],D))
            W.append(norm)
            A.append(fourier_derivatives(n,m,odd,order))
        # Exact proof of the claimed material symmetry for every signed wave.
        base=dict(zip(freq,gamma))
        for m,(real,imag) in gram[idx].items():
            for n,(a,b) in enumerate(zip(real,imag),start=-radial):
                pos=(abs(n),abs(m))
                norm=(2 if n else 1)*(2 if m else 1)
                sign=(-1 if n*m>0 else 1) if odd else 1
                if b or Fraction(a,D)!=base.get(pos,Fraction())*sign/norm:
                    raise ArithmeticError("physical Gram violates its claimed parity")
        # The angular derivative rows are sparse. Scale meridian/angle values
        # by two to accumulate integer pairs for the exact real Riesz matrix.
        ints=[[(int(2*v.a),int(2*v.b)) for v in av] for av in A]
        H=[[zero]*15 for _ in range(15)]
        for i in range(15):
            for j in range(i+1):
                a=b=0
                for vv,w in zip(ints,W):
                    x,y=vv[i]; u,v=vv[j]
                    a+=w*(x*u+3*y*v); b+=w*(x*v+y*u)
                H[i][j]=H[j][i]=K(Fraction(a,4),Fraction(b,4))
        # The Fourier Gram coefficients share denominator D.
        gi=[int(v*D) for v in gamma]
        bvec=[]
        literal=data["pin_coefficient"][idx]
        for i in range(15):
            a=sum(vv[i][0]*g for vv,g in zip(ints,gi))
            b=sum(vv[i][1]*g for vv,g in zip(ints,gi))
            bvec.append(K(Fraction.from_float(float(literal[i]))-Fraction(a,2*D),
                          -Fraction(b,2*D)))
        lam,r=independent_system(H,bvec)
        ranks.append(r)
        # Common rational denominator avoids repeated reductions over modes.
        unit=math.lcm(D,*[v.denominator for t in lam for v in (t.a,t.b)])
        ll=[(int(t.a*unit),int(t.b*unit)) for t in lam]
        row_error=Fraction()
        root=math.isqrt(3*ar.B*ar.B)
        low,high=Fraction(root,ar.B),Fraction(root+1,ar.B)
        for (n,m),vv,w,g in zip(freq,ints,W,gi):
            a=2*g*(unit//D)
            b=0
            for (u,v),(p,q) in zip(vv,ll):
                a+=w*(u*p+3*v*q)
                b+=w*(u*q+v*p)
            amplitude=K(Fraction(a,2*unit*w),Fraction(b,2*unit*w))
            if correction_norm:
                diff=amplitude.a*w-Fraction(g,D)
                row_error+=max(abs(diff+amplitude.b*w*low),abs(diff+amplitude.b*w*high))
            for sn in ({-n,n} if n else {0}):
                for sm in ({-m,m} if m else {0}):
                    sign=(-1 if sn*sm>0 else 1) if odd else 1
                    total[sn,sm]=amplitude.scale(sign)
        physical.append(total)
        differences.append(row_error)
    if correction_norm:
        bound=max(differences[0]+differences[1],differences[1]+differences[2])
        return physical,ranks,bound
    return physical,ranks


def certified_difference(exact,export):
    f=export["frequency"]; a=export["coefficient"]
    if f.ndim!=2 or f.shape[1]!=2 or a.shape!=(3,len(f)) or not np.isfinite(a).all():
        raise ValueError("invalid material Fourier export")
    if not np.issubdtype(f.dtype,np.integer):
        raise ValueError("material frequencies must be integers")
    numeric={tuple(map(int,r)):a[:,i] for i,r in enumerate(f)}
    if len(numeric)!=len(f):
        raise ValueError("repeated frequency in material Fourier export")
    for (n,m),z in numeric.items():
        if (-n,-m) not in numeric or not np.array_equal(numeric[-n,-m],z.conj()):
            raise ValueError("literal material export is not real")
    order=[(p,q) for p in range(5) for q in range(5-p)]
    norms=[[Fraction() for _ in order] for i in range(3)]
    s0=math.isqrt(3*ar.B*ar.B)
    low=Fraction(s0,ar.B); high=Fraction(s0+1,ar.B)
    for i,row in enumerate(exact):
        for n,m in row.keys()|numeric.keys():
            z=row.get((n,m),zero)
            eps=numeric.get((n,m),[0.,0.,0.])[i]
            real=Fraction.from_float(float(eps.real))-z.a
            imag=abs(Fraction.from_float(float(eps.imag)))
            bound=max(abs(real-z.b*low),abs(real-z.b*high))+imag
            if bound:
                for j,(p,q) in enumerate(order):
                    norms[i][j]+=abs(n)**p*abs(m)**q*bound
    return {key:max(norms[0][j]+norms[1][j],norms[1][j]+norms[2][j])
            for j,key in enumerate(order)}


def rounded_binary(v):
    """The uniquely rounded binary64 value of a+b*sqrt(3)."""
    if not v.b:
        return float(v.a)
    bits=128
    while bits<=8192:
        d=1<<bits
        s=math.isqrt(3*d*d)
        ends=(float(v.a+v.b*Fraction(s,d)),float(v.a+v.b*Fraction(s+1,d)))
        if ends[0]==ends[1]:
            return ends[0]
        bits*=2
    raise ArithmeticError("failed to decide nearest binary64 value")


def canonical_export(exact,path):
    frequency=sorted(set().union(*(r.keys() for r in exact)))
    values=np.array([[rounded_binary(row.get(key,zero))
                      for key in frequency] for row in exact],dtype=np.complex128)
    with path.open("xb") as f:
        np.savez_compressed(f,frequency=np.array(frequency,dtype=int),coefficient=values)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("state",type=Path)
    p.add_argument("export",type=Path)
    p.add_argument("--write-canonical",action="store_true",
                   help="write correctly rounded physical coefficients to a new output")
    p.add_argument("--expect-state-sha256")
    p.add_argument("--expect-export-sha256")
    p.add_argument("--max-metric-error",type=Fraction)
    p.add_argument("--max-derivative-error",type=Fraction,
                   help="require this uniform bound for every derivative of orders zero to four")
    p.add_argument("--certify-positive",action="store_true",help="also prove positivity of both metrics on this seed")
    args=p.parse_args()
    state_sha=hashlib.sha256(args.state.read_bytes()).hexdigest()
    if args.expect_state_sha256 and state_sha!=args.expect_state_sha256:
        raise ValueError("unrecognized input SHA-256")
    with np.load(args.state,allow_pickle=False) as d:
        if args.certify_positive:
            exact,ranks,correction=prescribed_coefficients(d,True)
            # The zero-fourth-pin verifier debits a nonnegative fourth-mode
            # error after deriving its Jensen bound, so its returned lower
            # bound also applies directly to the unmodified resonance average.
            lower=clock_global_spd.global_spd(dict(modes=d["modes"],x=d["x"],
                                                pin_coefficient=np.zeros((3,1))))-correction
        else:
            exact,ranks=prescribed_coefficients(d)
    if args.write_canonical:
        canonical_export(exact,args.export)
    export_sha=hashlib.sha256(args.export.read_bytes()).hexdigest()
    if args.expect_export_sha256 and export_sha!=args.expect_export_sha256:
        raise ValueError("unrecognized exported metric SHA-256")
    with np.load(args.export,allow_pickle=False) as e:
        bounds=certified_difference(exact,e)
    print(args.state.name,"sha256",state_sha)
    print(args.export.name,"sha256",export_sha)
    print("actual independent rows",ranks)
    print("uniform operator error, all raw derivatives through order four")
    for key,v in bounds.items():
        unit=10**20
        print(*key,ar.ceildiv(v.numerator*unit,v.denominator),"/",unit)
    if args.certify_positive:
        num_lower=lower-bounds[0,0]
        scale=10**15
        up=ar.ceildiv(correction.numerator*scale,correction.denominator)
        print("global norm of exact jet correction <=",up,"/",scale)
        print("global eigenvalue lower bounds for exact and exported metrics",
              lower.numerator*scale//lower.denominator,"/",scale,
              num_lower.numerator*scale//num_lower.denominator,"/",scale)
        if min(lower,num_lower)<=0:
            raise ArithmeticError("global positive definiteness was not established")
    if args.max_metric_error is not None and bounds[0,0]>args.max_metric_error:
        raise ArithmeticError("prescribed global metric error bound failed")
    if args.max_derivative_error is not None and max(bounds.values())>args.max_derivative_error:
        raise ArithmeticError("prescribed global derivative error bound failed")


if __name__=="__main__":
    main()

