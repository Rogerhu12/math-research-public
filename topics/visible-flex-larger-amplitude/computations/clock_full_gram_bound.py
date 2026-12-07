"""Continuous complete finite-clock Gram versus an immutable material Fourier metric."""
import argparse
from fractions import Fraction
import hashlib
import numpy as np
import clock_physical_metric_error as algebra


def difference(state,metric):
    rows,D,radial,ell=algebra.full_gram(state,transport_only=False)
    freq=metric["frequency"]
    z=metric["coefficient"]
    if (freq.ndim!=2 or freq.shape[1]!=2 or z.shape!=(3,len(freq))
            or not np.issubdtype(freq.dtype,np.integer) or not np.isfinite(z).all()):
        raise ValueError("invalid canonical metric")
    signed={tuple(map(int,w)):z[:,i] for i,w in enumerate(freq)}
    if len(signed)!=len(freq) or any((-n,-m) not in signed or
            not np.array_equal(v,signed[-n,-m].conj()) for (n,m),v in signed.items()):
        raise ValueError("material metric must have a unique real signed Fourier representation")
    floats=np.r_[z.real.ravel(),z.imag.ravel()]
    U=max([D]+[float(v).as_integer_ratio()[1] for v in floats])
    def num(v):
        p,q=float(v).as_integer_ratio();return p*(U//q)
    for row in rows:
        for key,val in row.items():
            row[key]=[[n*(U//D) for n in comp] for comp in val]
    frozen=[{} for _ in range(3)]
    for i,(n,m) in enumerate(freq):
        n,m=int(n),int(m)
        if abs(n)>radial or m%4:
            raise ValueError("this checker expects a resolved C4 material metric")
        wave=m,-m//4
        for j in range(3):
            for dest in (rows[j],frozen[j]):
                if wave not in dest:
                    dest[wave]=[[0]*(2*radial+1) for x in range(2)]
            for k,t in enumerate((z[j,i].real,z[j,i].imag)):
                v=num(t)
                rows[j][wave][k][n+radial]-=v
                frozen[j][wave][k][n+radial]+=v
    return rows,frozen,U,radial


def coeff_l1(rows,den):
    bounds=[]
    for row in rows:
        v=sum(sum(abs(x) for x in arr) for zz in row.values() for arr in zz)
        bounds.append(Fraction(v,den))
    return bounds


def upward(a,b):
    return -((-a)//b)


def roots_and_reversal(N,unit):
    """Dyadic centers of roots of unity and a uniform Euclidean error in units."""
    import math
    h=N.bit_length()-1
    if N!=1<<h or h<3:
        raise ValueError("power-of-two radial grid required")
    lo=hi=0  # cos(pi/2)
    for j in range(h-2):
        lo=math.isqrt((unit+lo)*unit//2)
        v=upward((unit+hi)*unit,2)
        hi=math.isqrt(v)
        if hi*hi<v:hi+=1
    clo,chi=lo,hi
    low=max(0,unit*unit-chi*chi); high=max(0,unit*unit-clo*clo)
    slo=math.isqrt(low); shi=math.isqrt(high)
    if shi*shi<high:shi+=1
    def scale_box(a,b,c,d):
        z=(a*c,a*d,b*c,b*d)
        return min(z)//unit,upward(max(z),unit)
    box=(unit,unit,0,0)
    roots=[(0,0)]*N
    error=0
    for k in range(N//4):
        a,b,c,d=box
        x,y=(a+b)//2,(c+d)//2
        error=max(error,max(b-x,x-a)+max(d-y,y-c))
        roots[k]=(x,y); roots[k+N//4]=(-y,x)
        roots[k+N//2]=(-x,-y);roots[k+3*N//4]=(y,-x)
        pc=scale_box(a,b,clo,chi); qs=scale_box(c,d,slo,shi)
        ps=scale_box(a,b,slo,shi); qc=scale_box(c,d,clo,chi)
        box=(pc[0]-qs[1],pc[1]-qs[0],ps[0]+qc[0],ps[1]+qc[1])
    reverse=[0]*N
    for i in range(1,N):
        reverse[i]=(reverse[i>>1]>>1)|((i&1)<<(h-1))
    return roots,reverse,error


def radial_transform(real,imag,d,U,unit,roots,reverse,root_error):
    """All exact polynomial sample values within a single per-entry radius."""
    N=len(roots); h=N.bit_length()-1
    ra=[0]*N; ia=[0]*N
    for n in range(-d,d+1):
        k=reverse[n%N]
        ra[k]=real[n+d]*unit//U; ia[k]=imag[n+d]*unit//U
    length=2
    while length<=N:
        half=length//2
        step=N//length
        for j in range(half):
            u,v=roots[j*step]
            for i in range(j,N,length):
                k=i+half
                x,y=ra[k],ia[k]
                xx=(u*x-v*y)//unit; yy=(u*y+v*x)//unit
                p,q=ra[i],ia[i]
                ra[i],ia[i]=p+xx,q+yy
                ra[k],ia[k]=p-xx,q-yy
        length*=2
    total=sum(map(abs,real))+sum(map(abs,imag))
    # Every exact intermediate FFT value has modulus <= the input l1 norm.
    # One butterfly's absolute complex error obeys
    # e_new <= (2+root_error/unit)*e_old + (root_error/unit)*l1 + 2/unit.
    # Initially e_old <= 2/unit. The displayed coarse bound dominates h stages.
    if root_error>=unit:
        raise ArithmeticError("twiddle enclosure is too wide")
    err=3**h*(5+root_error*upward(total,U))
    derivative=sum(abs(n)*(abs(real[n+d])+abs(imag[n+d])) for n in range(-d,d+1))
    # Every meridian lies within pi/N of one grid node. Archimedes gives pi<22/7.
    err+=upward(22*unit*derivative,7*N*U)
    return ra,ia,err


def entire_bound(diff,metric,U,d,N,eps):
    """Check both signs of eps*g +/- (G-g) by diagonal minor inequalities."""
    import math
    unit=1<<112
    roots,reverse,root_error=roots_and_reversal(N,unit)
    if N<=2*d:
        raise ValueError("radial grid too short")
    D=[[0]*N for _ in range(3)]
    gdiag=[[0]*N for _ in range(2)]
    gmix=[0]*N
    for whole,rows in enumerate((diff,metric)):
        for c,row in enumerate(rows):
            for (m,k),(re,im) in row.items():
                if not any(re) and not any(im):
                    continue
                xs,ys,err=radial_transform(re,im,d,U,unit,roots,reverse,root_error)
                if whole and c!=1 and (m,k)==(0,0):
                    for j,x in enumerate(xs):
                        gdiag[c//2][j]+=x-err
                    continue
                for j,(x,y) in enumerate(zip(xs,ys)):
                    # Integer Euclidean modulus upper bound at the radial node,
                    # including the complete radial cell, before angular phases.
                    rad=math.isqrt(x*x+y*y)+1+err
                    if not whole:
                        D[c][j]+=rad
                    elif c==1:
                        gmix[j]+=rad
                    else:
                        gdiag[c//2][j]-=rad
    a,b=eps.numerator,eps.denominator
    margin=None
    worst=0
    def passes(v):
        nr,den=v.numerator,v.denominator
        for j in range(N):
            p=nr*gdiag[0][j]-den*D[0][j]
            r=nr*gdiag[1][j]-den*D[2][j]
            q=nr*gmix[j]+den*D[1][j]
            if min(p,r)<=0 or p*r<=q*q:
                return False
        return True
    for j in range(N):
        p=a*gdiag[0][j]-b*D[0][j]
        r=a*gdiag[1][j]-b*D[2][j]
        q=a*gmix[j]+b*D[1][j]
        z=p*r-q*q
        if min(p,r)<=0 or z<=0:
            raise ArithmeticError("failed strict Loewner bounds on meridian cell "+str(j))
        if margin is None or z<margin:
            margin=z
            worst=j
    # A decimal upper rounded up, using only exact integer cell tests.
    hi=upward(eps.numerator*10**12,eps.denominator); lo=0
    while hi-lo>1:
        mid=(hi+lo)//2
        if passes(Fraction(mid,10**12)):
            hi=mid
        else:
            lo=mid
    print("certified all-s/all-angle/all-time relative Gram <",hi,"/ 1000000000000")
    print("strict determinant margin at requested epsilon, in exact unreduced units",
          margin,"/",(b*unit)**2,"lowest determinant cell",worst,"of",N)
    return Fraction(hi,10**12)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("word");p.add_argument("metric")
    p.add_argument("--radial",type=int,default=4096)
    p.add_argument("--epsilon",type=Fraction,default=Fraction(1,1000000))
    args=p.parse_args()
    from pathlib import Path
    for path in (args.word,args.metric):
        print(path,"sha256",hashlib.sha256(Path(path).read_bytes()).hexdigest(),flush=True)
    if args.epsilon<=0:
        raise ValueError("positive tolerance required")
    with np.load(args.word,allow_pickle=False) as x,np.load(args.metric,allow_pickle=False) as g:
        dd,ff,U,d=difference(x,g)
    v=coeff_l1(dd,U)
    op=max(v[0]+v[1],v[1]+v[2])
    print("raw exact Fourier l1 by E,F,G",list(map(float,v)),"operator",float(op),flush=True)
    entire_bound(dd,ff,U,d,args.radial,args.epsilon)
