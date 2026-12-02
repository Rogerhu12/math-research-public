"""Whole-sphere Gram enclosure from one archived full Cayley rotation.

Only the stored nonzero state is read; there is no nonlinear solve here.
The octic and each binary64 spherical coefficient are kept exactly. The
physical net uses rational stereographic quadrants, exact rational
Legendre recurrences and dyadic square-root enclosures. A bounded real
matrix contraction supplies the sampled arithmetic allowance. A polynomial
reference envelope is used only for the Bernstein net-to-sphere step.
"""
import argparse
import hashlib
import json
from fractions import Fraction as Q
from math import factorial, isqrt
from pathlib import Path
from time import monotonic_ns

import mpmath as mp
import numpy as np

import r935_the_isolated_13_26_39_52_fourth_order_cap_transfer as dy


def add(a,b):
    return [(a[j] if j<len(a) else 0)+(b[j] if j<len(b) else 0) for j in range(max(len(a),len(b)))]


def product(a,b):
    v=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j]+=x*y/2
            v[abs(i-j)]+=x*y/2
    return v


def coefficients(metric):
    a=Q(metric["a"])
    b,d=map(Q,metric["bd"])
    return [b,1-b+a-d,3*d-a,-2*d]


def octic_bounds(metric,cells):
    dy.S=1<<170
    I=dy.I
    pol=coefficients(metric)
    pp=list(map(I.rational,pol))
    qq=I.rational(Q(metric["q_squared"])).sqrt()
    sig=I.rational(Q(metric["sigma"]))
    ax=(sig+qq).sqrt().inv()
    ay=(sig-qq).sqrt().inv()
    a2=(sig+qq).inv()
    pmin=10*dy.S
    musq=10*dy.S
    dpmax=0
    for i in range(cells):
        t=I(I.rational(Q(i,cells)).lo,I.rational(Q(i+1,cells)).hi)
        P=((pp[3]*t+pp[2])*t+pp[1])*t+pp[0]
        Pt=(3*pp[3]*t+2*pp[2])*t+pp[1]
        if P.lo<=0:
            raise ArithmeticError("unresolved octic positivity cell")
        mer=1-t+a2*t*(P-(1-t)*Pt).square()*P.inv()
        musq=min(musq,mer.lo,(a2*P).lo)
        pmin=min(pmin,P.lo)
        dpmax=max(dpmax,2*Pt.absup())
    if musq<=0:
        raise ArithmeticError("no strictly positive material singular-value bound")
    return pp,ax,ay,Q(pmin,dy.S),Q(dpmax,dy.S),Q(isqrt(musq*dy.S),dy.S)


def poly_envelope(metric,pmin,dpmax,proposals,tolerance):
    pol=coefficients(metric)
    t=[Q(1,2),Q(1,2)]
    Pj=[Q(0)]
    for a in reversed(pol):
        Pj=add(product(Pj,t),[a])
    mp.mp.dps=85
    def m(q):
        q=Q(q)
        return mp.mpf(q.numerator)/q.denominator
    recorded=[]
    for degree in proposals:
        count=degree+1
        angles=[mp.pi*(j+mp.mpf(".5"))/count for j in range(count)]
        vals=[]
        for a in angles:
            r=(1+mp.cos(a))/2
            vals.append(mp.sqrt(sum(m(v)*r**i for i,v in enumerate(pol))))
        # These high precision values propose rational dyadic coefficients;
        # only the following exact square residual enters the certificate.
        S=[]
        for i in range(count):
            v=(1 if i==0 else 2)*sum(y*mp.cos(i*theta) for y,theta in zip(vals,angles))/count
            S.append(Q(int(mp.nint(v*(1<<150))),1<<150))
        if sum(v*(-1)**i for i,v in enumerate(S))<=0:
            raise ArithmeticError("wrong square-root sign at the equator")
        H=add(product(S,S),[-v for v in Pj])
        e0=sum(abs(v) for v in H)
        e1=4*sum(i*i*abs(v) for i,v in enumerate(H))
        if e0>=pmin:
            continue
        lower=lambda x:Q(dy.I.rational(x).sqrt().lo,dy.S)
        sp,sv=lower(pmin-e0),lower(pmin)
        d0=e0/(sp+sv)
        d1=(e1+d0*dpmax/sv)/(2*sp)
        recorded.append(dict(degree_in_2z2_minus_1=degree,square_residual=float(e0),
                             residual_z_derivative=float(e1),delta0=float(d0),delta1=float(d1)))
        if d0+d1<tolerance:
            return degree,d0+d1,recorded
    raise ArithmeticError("requested square-root envelope did not resolve")


def ordering(L):
    keys=[]
    for k in range(3):
        for m in range(L+1):
            if k in (0,2) and m==0:
                continue
            for l in range(m+(k<2),L+1,2):
                keys.append((k,l,m))
    return keys


def angular(M,L):
    # For phi=2 atan(t), exp(i phi) is rational complex. Powers are
    # exact integer complex products divided by exact integer denominators.
    # Reflect the first quadrant to the second; p -> -p covers the rest.
    tr=np.empty((2,L+1,2*M))
    for i in range(M):
        a,b=2*i+1,2*M
        vr,vi,vden=b*b-a*a,2*a*b,b*b+a*a
        rr,ii,den=1,0,1
        for m in range(L+1):
            co,si=float(Q(rr,den)),float(Q(ii,den))
            tr[0,m,i],tr[1,m,i]=co,si
            tr[0,m,M+i],tr[1,m,M+i]=(-1)**m*co,(-1)**(m+1)*si
            rr,ii,den=rr*vr-ii*vi,rr*vi+ii*vr,den*vden
    return tr


class Radial:
    def __init__(self,L,coeff,bits=135):
        self.L,self.bits,self.normal_bits=L,bits,960
        self.scale=1<<bits
        self.cache={}
        for (k,l,m),c in zip(ordering(L),coeff,strict=True):
            if not c:
                continue
            q=Q((1 if m==0 else 2)*(2*l+1)*factorial(l-m),factorial(l+m))
            a=q.numerator<<(2*self.normal_bits)
            den=q.denominator
            lo=isqrt(a//den)
            hi=lo+int(lo*lo*den<a)
            self.cache.setdefault((l,m),[]).append((k,Q(float(c)),lo,hi))

    def enclose(self,x,lo,hi):
        a=x.numerator<<self.bits
        b=x.denominator<<self.normal_bits
        l,u=(a*lo,a*hi) if a>=0 else (a*hi,a*lo)
        return l//b,-((-u)//b)

    def row(self,z,u):
        # All P_l^m(z) and theta derivatives are rationals at the
        # stereographic latitude. No cancellation is hidden inside a
        # floating associated-Legendre recurrence.
        L=self.L
        lo=np.zeros((2,3,L+1),dtype=object)
        hi=np.zeros_like(lo)
        diag=Q(1)
        for m in range(L+1):
            if m:
                diag*=-(2*m-1)*u
            prev=Q(0)
            val=diag
            for l in range(m,L+1):
                derivative=(l*z*val-(l+m)*prev)/u
                for k,c,a,b in self.cache.get((l,m),[]):
                    for j,f in ((0,val),(1,derivative)):
                        x,y=self.enclose(c*f,a,b)
                        lo[j,k,m]+=x
                        hi[j,k,m]+=y
                nxt=((2*l+1)*z*val-(l+m)*prev)/(l-m+1)
                prev,val=val,nxt
        vals=np.empty((3,3,L+1))
        errs=np.empty_like(vals)
        eps=np.finfo(float).eps
        for k in range(3):
            for m in range(L+1):
                for d in range(3):
                    j=0 if d==2 else d
                    a,b=Q(int(lo[j,k,m]),self.scale),Q(int(hi[j,k,m]),self.scale)
                    if d==2:
                        a,b=a*m/u,b*m/u
                    center=float((a+b)/2)
                    vals[d,k,m]=center
                    errs[d,k,m]=float(b-a)+4*eps*abs(center)+1.e-290
        return vals,errs


def interval_float(a):
    mid=float(Q(a.lo+a.hi,2*dy.S))
    return mid,float(Q(a.hi-a.lo,dy.S))+4*np.finfo(float).eps*abs(mid)+1.e-290


def reading(metric,L,coeff,opt,progress):
    I=dy.I
    eps=np.finfo(float).eps
    pp,ax,ay,pmin,dpmax,mu=octic_bounds(metric,int(opt.get("octic_cells",4096)))
    deg,dv,poly=poly_envelope(metric,pmin,dpmax,opt.get("approximation_degrees",[20,30,42,56,72,96]),
                              Q(str(opt.get("sqrt_C1_target","3e-13"))))
    B=2*L+2*deg
    M=int(opt.get("latitude_cells",max(256,int(np.ceil(2.8*B)))))
    N=int(opt.get("quadrant_cells",max(256,int(np.ceil(2.8*B)))))
    # A rational upper for sqrt(M^-2+N^-2), fully independent of libm.
    h2=I.rational(Q(1,M*M)+Q(1,N*N)).sqrt()
    h=Q(h2.hi,dy.S)
    if B*h>=1:
        raise ValueError("the specified rational material net does not resolve this spatial degree")
    w0=sum(abs(Q(float(v)))*(2*l+1) for v,(_,l,m) in zip(coeff,ordering(L),strict=True))
    dw=sum(abs(Q(float(v)))*l*(2*l+1) for v,(_,l,m) in zip(coeff,ordering(L),strict=True))
    envelope=2*(1+w0)*dw*dv*Q(max(ax.hi,ay.hi),dy.S)
    tr=angular(N,L)
    cr,sr=tr[0,1],tr[1,1]
    calc=Radial(L,coeff)
    peak,raw_peak,arith_peak=0.,0.,0.
    hit=None
    for i in range(M):
        b,a=2*M,2*i+1
        z,u=Q(b*b-a*a,b*b+a*a),Q(2*a*b,b*b+a*a)
        t=I.rational(z*z)
        P=((pp[3]*t+pp[2])*t+pp[1])*t+pp[0]
        Pt=(3*pp[3]*t+2*pp[2])*t+pp[1]
        V=P.sqrt()
        rad=I.rational(z)*(P-(1-t)*Pt)*V.inv()
        refs=[interval_float(v) for v in (rad*ax,rad*ay,V*ax,V*ay,I.rational(u))]
        (a0,e0),(a1,e1),(b0,f0),(b1,f1),(sf,ef)=refs
        E=np.column_stack((a0*cr,a1*sr,np.full(len(cr),-sf)))
        H=np.column_stack((-b0*sr,b1*cr,np.zeros(len(cr))))
        # 1-norms dominate Euclidean and are submultiplicative for the
        # cross product. Each rounded sine/cosine differs by <2 eps.
        En=2*(abs(a0)+abs(a1)+abs(sf)+e0+e1+ef)
        Hn=2*(abs(b0)+abs(b1)+f0+f1)
        eE=4*(e0+e1+ef)+16*eps*En+1.e-280
        eH=4*(f0+f1)+16*eps*Hn+1.e-280
        a,unc=calc.row(z,u)
        field=np.empty((3,2*N,3))
        limits=[]
        errors=[]
        for d in range(3):
            for k in range(3):
                sine=k in (0,2)
                sel=int(not sine) if d==2 else int(sine)
                sign=-1 if d==2 and not sine else 1
                field[d,:,k]=sign*(a[d,k]@tr[sel])
            asum=float(np.sum(abs(a[d])))
            er=float(np.sum(unc[d]))
            # Standard length n dot bound gamma_(2n); this allowance also
            # covers rounded rational trig inputs, sums and FMA evaluation.
            errors.append(4*er+(10*(L+1)+100)*eps*asum+1.e-280)
            limits.append(2*(asum+er)+1.e-280)
        w,dt,dp=field
        W,T,S=limits
        ew,et,ep=errors
        U=dt-np.cross(w,dt)
        Vp=dp-np.cross(w,dp)
        Ku=np.cross(U,H)-np.cross(Vp,E)
        # For exact and rounded factors bounded by the displayed limits,
        # bilinearity bounds U by (1+W)T and its data error by
        # (1+W)et+T*ew; identical reasoning applies to the azimuthal column.
        allowance=(((1+W)*et+T*ew)*Hn+(1+W)*T*eH+
                   ((1+W)*ep+S*ew)*En+(1+W)*S*eE+
                   300*eps*(1+W)*(T*Hn+S*En)+1.e-250)
        allowance=np.nextafter((1+1.e-12)*allowance,np.inf)
        vals=np.sqrt(np.sum(Ku*Ku,axis=1))
        idx=int(np.argmax(vals))
        rowmax=np.nextafter((1+16*eps)*vals[idx]+allowance,np.inf)
        raw_peak=max(raw_peak,float(vals[idx]))
        arith_peak=max(arith_peak,float(allowance))
        if rowmax>peak:
            peak,hit=float(rowmax),[i,idx]
        if (i+1)%max(1,M//8)==0:
            progress(dict(latitude_rows=i+1,total_latitudes=M,current_net_upper=peak))
    A=Q(peak)
    total=envelope+(A+envelope)/(1-B*h)
    # The actual field is one Cayley state with D=1, hence b>=1.
    # 2*(pi/2)*total <= (22/7)*total bounds the global differential error.
    e=Q(22,7)*total
    gram=2*e/mu+(e/mu)**2
    def up(q):
        return float(np.nextafter(float(q),np.inf))
    return dict(spatial_degree=L,approximate_reference_degree=2*deg+1,degree_bound=B,
                rational_mesh=[M,N],explicit_net_points=2*M*N,net_peak_index=hit,coverage_radius_upper=up(h),
                Bernstein_factor=up(1/(1-B*h)),square_root_enclosures=poly,
                octic_P_min_lower=float(np.nextafter(float(pmin),-np.inf)),
                material_singular_value_lower=float(np.nextafter(float(mu),-np.inf)),
                reference_numerator_envelope_upper=up(envelope),sampled_raw_peak=raw_peak,
                sampled_arithmetic_allowance_max=arith_peak,certified_sampled_numerator_upper=peak,
                full_material_numerator_upper=up(total),full_material_body_curl_upper=up(2*total),
                global_Hodge_differential_error_upper=up(e),global_relative_Gram_upper=up(gram),
                strictly_below_one_millionth=bool(gram<Q(1,10**6)))


def main(previous,cfg,out):
    start=monotonic_ns()
    excluded=0
    opt=cfg["search"].get("state_bound",{})
    degree=int(opt.get("degree",max(v["degree"] for v in previous["levels"])))
    load=float(opt.get("load",.036))
    def emit(name,x):
        nonlocal excluded
        tic=monotonic_ns()
        print("R935_GLOBAL_GRAM",name,json.dumps(x,separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-tic
    report=dict(identity=cfg["identity"],frozen_metric=previous["metric"],degree=degree,load=load)
    try:
        level=next(v for v in previous["levels"] if v["degree"]==degree)
        row=next(v for v in level["loads"] if v["load"]==load)
        coeff=row["coefficients"]
        if len(coeff)!=len(ordering(degree)):
            raise ValueError("the stored material harmonic ordering is inconsistent")
        report["archived_independent_curl"]=row["independent_cayley"]
        report["certificate"]=reading(previous["metric"],degree,coeff,opt,lambda v:emit("net",v))
        report["status"]="entire material sphere enclosed for this one archived nonzero rotation state"
        emit("certificate",report["certificate"])
    except (ArithmeticError,ValueError,StopIteration,OverflowError) as e:
        report.update(status="material enclosure incomplete",error=repr(e))
        emit("failure",dict(error=repr(e),degree=degree,load=load))
    report["exclusive_science_ns"]=monotonic_ns()-start-excluded
    out.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(report,separators=(",",":"),allow_nan=False)+"\n").encode()
    (out/"summary.json").write_bytes(raw)
    emit("receipt",dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),
                        exclusive_science_ns=report["exclusive_science_ns"]))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    for k in ("previous","config","out"):
        p.add_argument("--"+k,type=Path,required=True)
    a=p.parse_args()
    main(json.loads(a.previous.read_text()),json.loads(a.config.read_text()),a.out)
