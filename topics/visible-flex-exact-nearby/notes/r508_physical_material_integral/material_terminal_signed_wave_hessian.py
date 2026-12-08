"""Directed projection of a material Hessian test on the physical P24 scalar."""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_directed import Basis
from material_terminal_slab import PhysicalField, on_cell
from r508_material_scalar import Ball, Scalar, EPS, dot_matrix
from r508_material_taylor import Taylor, poly


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def wave_basis(b):
    n=b.n
    j=np.arange(355)[:,None]
    index=(j*np.arange(n)[None,:])%n
    cos=Ball(b.root[index].real,3e-16)
    dsin=-Ball(3*j)*Ball(b.root[index].imag,3e-16)
    return cos,dsin


def wave_data(coeff,wave):
    """Seven boundary/lift coefficients, in the physical unnormalized cosine basis."""
    return [dot_matrix(Ball(coeff),v) for v in wave]


def evaluate_wave(data,l,r,a,b):
    h=Ball(r)-l
    t=Taylor.affine(((Ball(a)-l)+(Ball(b)-r))/h,(Ball(b)-a)/h)
    # t=2(tau-l)/h-1; d(Legendre_n-Legendre_{n-2})/d tau/(2n-1)
    # equals 2 Legendre_{n-1}/h exactly.
    P=[Taylor.const(1.),t]
    for n in range(2,7):
        P.append(((2*n-1)*t*P[-1]-(n-1)*P[-2])/n)
    val=[(1-t)*.5,(1+t)*.5]+[(P[n]-P[n-2])/(2*n-1) for n in range(2,7)]
    der=[Taylor.const(-1)/h,Taylor.const(1)/h]+[2*P[n-1]/h for n in range(2,7)]
    def apply(row,f):
        return sum((v*row.at(i) for i,v in enumerate(f)),Taylor.const(0.))
    return [apply(row,f) for row,f in ((data[0],val),(data[0],der),(data[1],val),(data[1],der))]


def complex_wave(coeff,h):
    # Full analytic l1 bound on |Im(3theta)|<=.017.  exp(354*.017)<412.
    j=3*np.arange(355)
    a=np.abs(coeff)
    return [float(414*np.sum(a*w[None,:]*g[:,None])) for g,w in
            ((np.ones(7),np.ones(355)),(np.full(7,2/h),np.ones(355)),
             (np.ones(7),j),(np.full(7,2/h),j))]


def complex_rows(fields,wr,ws):
    w,u,k,p,a,W,C,M,X,J,v,q=fields
    def size(x):return float(np.max(x.rng().mag()))
    # A true degree-96 polynomial in the Mobius angle is bounded on the
    # real axis by 1.24 times its mesh maximum (spacing times |dy/dphi|).
    # The .017 physical strip maps inside |Im y|=.045 and exp(96*.045)<76.
    vv,pp,qq=[96*size(f) for f in (v,p,q)]
    iw=size(w.recip());t=iw*iw;uu=size(u);kk=size(k);av=8*96*vv
    cv=1+t*((8*8*96**2+80*96)*vv+uu*pp)
    mv=t*(8*96*pp+uu*av);xv=1+t*(qq+uu*pp)
    r,rt,ra,rta=wr;s,st,sa,sta=ws
    A=2.34*t*rt*st;B=2.34*t*(rt*sa+ra*st);D=2.34*t*ra*sa
    H=2.34*(cv*rt*st+mv*(rt*sa+ra*st)+xv*ra*sa+2*kk*r*s)
    N=1.5*1.77*H
    Dt=(2*uu+3*1.77*(pp*xv+av*mv))*D+2.34*t*(rta*sa+ra*sta)
    return np.array([2*N,2*pp*t*N+uu*(A+D)+Dt,B,2*av*t*N+uu*B,A,D])*1.01+1e-180


def projection(b,z,analytic,odd=False):
    # Grid errors are taken before the normalized Fourier map.  Its
    # Euclidean norm is one in the cosine/sine Parseval convention.
    # Angular alias at j<=46 is <=2 exp(-.017*(4096-46))/(1-exp(-.017*4096)).
    shape=(b.n,)
    m=np.arange(47)
    scale=np.where(m,2.,1.)
    terms=[]
    for v in z.a:
        raw=Ball(np.broadcast_to(v.c,shape),np.broadcast_to(v.r,shape))
        t=b.fft(raw,46,0.,odd)*Ball(scale)
        terms.append(t)
    # Assign a separate safe component radius for the continuous alias,
    # including the factor two for positive real Fourier coefficients.
    err=(2*np.mean(np.broadcast_to(z.e,shape))+6e-30*analytic)*(1+(b.n+20)*EPS)+1e-223
    if odd:
        for t in terms:t.c[0]=0.;t.r[0]=0.
    return Taylor(terms,err)


def rows(b,base,rv,sv,analytic):
    w,u,k,p,a,W,C,M,X,J,v,q=base
    R,Rt,Ra,Rta=rv;S,St,Sa,Sta=sv
    iw=(w*w).recip();iwW=W.recip()
    tt=Rt*St;cross=Rt*Sa+Ra*St;aa=Ra*Sa
    H=-J*(C*tt-M*cross+X*aa+2*k*R*S);N=-1.5*H*iwW
    A=-J*iw*tt;B=J*iw*cross;D=-J*iw*aa
    Dt=(-2*u+3*(p*X+a*M)*iwW)*D - J*iw*(Rta*Sa+Ra*Sta)
    raw=[2*N,-2*p*iw*N+u*(A-D)-Dt,B,-2*a*iw*N-u*B,A,D]
    v,g,B,s,A,d=[projection(b,x,ac,i in (2,3)) for i,(x,ac) in enumerate(zip(raw,analytic))]
    j=Ball(3*np.arange(47))
    return v-(s+A*j)*j,g-B*j,d


def truncate(row,m):
    return Taylor([Ball(v.c[:m],np.broadcast_to(v.r,v.c.shape)[:m]) for v in row.a],
                  np.broadcast_to(row.e,(47,))[:m])


def l2_upper(f,g,h):
    weights=Ball(np.r_[1.,np.full(24,.5)])
    def square(row,weight):
        # Exact integral of the polynomial square, retaining all signed
        # time cross terms.  The remainder is estimated in L2 afterwards.
        a=Ball(0.)
        for i in range(4):
            for j in range(i%2,4,2):
                a=a+(row.a[i]*row.a[j]*weight).sum()/(1+i+j)
        c=float(a.c+a.r)
        er=float((Ball(row.e)*Ball(row.e)*weight).sum().mag())
        return (np.sqrt(max(c,0.))+np.sqrt(er))**2
    return float(h.mag()*(square(f,weights/(1+(3*np.arange(25))**2))+square(g,weights))*(1+200*EPS)+1e-223)


def save_rows(bank,a,b,rows):
    # Four dyadic centers followed by one uniform absolute error per mode.
    # Terms are powers of the local coordinate in [-1,1].
    data=[np.array([a,b],dtype="<f8")]
    for row in rows:
        for v in row.a:
            data.append(np.broadcast_to(v.c,(47,)))
        error=(sum(np.broadcast_to(v.r,(47,)) for v in row.a)+row.e)*(1+16*EPS)+1e-220
        data.append(error)
    bank.write(np.concatenate(data).astype("<f8",copy=False).tobytes())


def measure(opts):
    meta=opts.area/"meta.json";jets=opts.area/"jets.bin"
    z=Scalar(meta,jets);b=Basis(4096);w=wave_basis(b);AF=PhysicalField(z,b)
    nd=opts.trace/"nodes.npy";vv=opts.trace/"values.npy";inter=opts.inside/"interiors.npy"
    if sha(nd)!="83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff" or sha(vv)!="7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad":
        raise ValueError("changed frozen trace")
    info=json.loads((opts.inside/"summary.json").read_text())
    if sha(inter)!=opts.interior_sha or info["interiorSha256"]!=opts.interior_sha:
        raise ValueError("changed frozen polynomial lifts")
    clock=[json.loads(x) for x in opts.clock.read_text().splitlines()]
    if not clock or any(x["r"]!=y["l"] for x,y in zip(clock,clock[1:])):
        raise ValueError("noncontiguous metric clock")
    nodes=np.load(nd);vals=np.load(vv,mmap_mode="r");ins=np.load(inter,mmap_mode="r")
    if not info["first"]<=opts.first<opts.end<=info["end"] or not opts.parts>0:
        raise ValueError("outside downloaded closed panel range")
    ends=np.array([q["r"] for q in clock]);total=0.;pieces=0;cut=[];cut47=[]
    bank=opts.bank.open("wb") if opts.bank else None
    if bank:bank.write(b"HESSR046")
    for i in range(opts.first,opts.end):
        l,r=nodes[i:i+2];h=Ball(r)-l
        def get(j):
            co=np.vstack((vals[i:i+2,:,j],ins[i-info["first"],:,:,j]))
            return wave_data(co,w),complex_wave(co,float((h.c-h.r)*(1-EPS)))
        ar,cr=get(opts.test);ass,cs=get(opts.other) if opts.test!=opts.other else (ar,cr)
        n=np.searchsorted(ends,l,side="right");last=l
        while n<len(clock) and clock[n]["l"]<r:
            e=clock[n];L=max(e["l"],l);R=min(e["r"],r);n+=1
            br=np.unique(np.r_[L,z.times[(z.times>L)&(z.times<R)],np.array([x for x in (5.05,6.) if L<x<R]),R])
            for aa,bb in zip(br,br[1:]):
                pp=np.unique(np.linspace(aa,bb,opts.parts+1))
                if pp[0]!=aa or pp[-1]!=bb:raise ValueError("changed physical subcell endpoints")
                for a,bb0 in zip(pp,pp[1:]):
                    if a!=last or not a<bb0:raise ValueError(f"noncontiguous cell {i}: {a.hex()}, {bb0.hex()}, previous {last.hex()}")
                    base=on_cell(AF,e,a,bb0,physical=True)
                    rv=evaluate_wave(ar,l,r,a,bb0)
                    sv=evaluate_wave(ass,l,r,a,bb0) if opts.test!=opts.other else rv
                    fac=complex_rows(base,cr,cs);f,g,d=rows(b,base,rv,sv,fac)
                    if bank:save_rows(bank,a,bb0,(f,g))
                    f,g=truncate(f,25),truncate(g,25)
                    total=float(np.nextafter(total+l2_upper(f,g,Ball(bb0)-a),np.inf));pieces+=1;last=bb0
                    if (i==0 and a==l) or (i==len(nodes)-2 and bb0==r):
                        side=-1 if i==0 else 1
                        point=sum((a*(side**k) for k,a in enumerate(d.a)),Ball(0.))
                        bound=Ball(point.mag())+d.e
                        low=bound.at(slice(0,25));ww=Ball(np.r_[1.,np.full(24,.5)])
                        cut.append([side,float((ww*low*low).sum().mag())])
                        cut47.append([side,float((Ball(np.r_[1.,np.full(46,.5)])*bound*bound).sum().mag())])
        if last!=r:raise ValueError("uncovered test interval")
    if bank:bank.close()
    result=dict(first=opts.first,end=opts.end,test=opts.test,other=opts.other,pieces=pieces,
                squaredDualUpper=total,cutProjectedSquared=cut,input=opts.interior_sha)
    result["cut46ProjectedSquared"]=cut47
    if bank:result["rowSha256"]=sha(opts.bank)
    opts.output.write_text(json.dumps(result)+"\n");print(json.dumps(result),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("area","clock","trace","inside","output"):p.add_argument("--"+k,type=Path,required=True)
    for k in ("first","end","test","other","parts"):p.add_argument("--"+k,type=int,required=True)
    p.add_argument("--bank",type=Path)
    p.add_argument("--interior-sha",required=True)
    measure(p.parse_args())
