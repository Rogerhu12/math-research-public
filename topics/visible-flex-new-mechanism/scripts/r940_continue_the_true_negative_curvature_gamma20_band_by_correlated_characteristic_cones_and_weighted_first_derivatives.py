"""Extend the true periodic negative-curvature collar by characteristic cones without a quadratic first-derivative blowup test."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt,ceil
import json
import numpy as np
from scipy.ndimage import minimum_filter1d,maximum_filter1d
from flint import arb,acb,fmpz_poly
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as edge
from r940_enclose_the_curvature_of_the_true_two_sided_analytic_replacement_band_from_its_correlated_frenet_invariants import dot,cross

D=1<<39
def lo(x):return (x.numerator*D)//x.denominator
def hi(x):return -((-x.numerator*D)//x.denominator)
def co(x):
    x=F(x);return lo(x),hi(x)
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def times(a,b):
    p=[i*j for i in a for j in b];return min(p)//D,-((-max(p))//D)
def sq(a):
    return (0 if a[0]<=0<=a[1] else min(x*x for x in a)//D),-((-max(x*x for x in a))//D)
def divide(a,b):
    if b[0]<=0<=b[1]:raise ArithmeticError("zero interval denominator")
    lows=[u*D//v for u in a for v in b];highs=[-((-u*D)//v) for u in a for v in b]
    return min(lows),max(highs)
def root(a):
    if a[0]<0:raise ArithmeticError(("negative radicand",a))
    z=isqrt(a[1]*D);return isqrt(a[0]*D),z+(z*z<a[1]*D)
def common(a,b):
    c=max(a[0],b[0]),min(a[1],b[1])
    if c[0]>c[1]:raise ArithmeticError(("disjoint bounds",a,b))
    return c
def mag(a):return max(abs(a[0]),abs(a[1]))
def true_initial(C,reg,proof,K):
    n=len(C)-1;den=2*max(F(float(v)).denominator for z in C.ravel() for v in (z.real,z.imag))
    vec=[]
    for ds,du in ((1,0),(0,1),(1,1),(0,2)):
        vs=[]
        for ax in range(3):
            x=[0]*(2*n+1);y=x.copy()
            for k,z in enumerate(C[:,ds,ax]):
                a=F(float(z.real));b=F(float(z.imag))
                for j in range(du):a,b=-k*b,k*a
                if k:
                    x[n+k]=int(a*den/2);y[n+k]=int(b*den/2);x[n-k]=x[n+k];y[n-k]=-y[n+k]
                else:x[n]=int(a*den)
            vs.append((fmpz_poly(x),fmpz_poly(y)))
        vec.append(vs)
    v,u,vu,uu=vec;normal=cross(v,u);N=8192;bits=N.bit_length()-1;h=arb.pi()/N
    reverse=[int(f"{j:0{bits}b}"[::-1],2) for j in range(N)]
    roots=[acb(0,2*arb.pi()*k/N).exp() for k in range(N//2)]
    def enclose(p,order,derivative):
        off=order*n;scale=den**order;rr,ii=p;co=[acb(edge.rat(F(int(rr[off]),scale)))]
        assert not ii[off]
        for k in range(1,off+1):
            a=int(rr[off+k]);b=int(ii[off+k])
            if a!=rr[off-k] or b!=-ii[off-k]:raise ArithmeticError("loss of real Fourier symmetry")
            co.append(acb(edge.rat(F(2*a,scale)),edge.rat(F(2*b,scale))))
        values=[]
        for j in range(derivative+3):
            out=[acb(0)]*N
            for k,z in enumerate(co):out[reverse[k]]=z*(acb(0,k)**j if j else 1)
            length=2
            while length<=N:
                half=length//2;step=N//length
                for start in range(0,N,length):
                    for l in range(half):
                        u=out[start+l];v=roots[l*step]*out[start+l+half]
                        out[start+l]=u+v;out[start+l+half]=u-v
                length*=2
            values.append([z.real for z in out])
        ret=[]
        for j in range(derivative+1):
            M=sum((k**(j+3)*abs(z) for k,z in enumerate(co)),arb(0))
            ret.append([a+arb(0,edge.dm(h*abs(b)+h*h*abs(c)/2+h**3*M/6)) for a,b,c in zip(*values[j:j+3])])
        return ret


    [mixed]=enclose(dot(normal,vu),3,0);[az]=enclose(dot(normal,uu),3,0)
    iv=reg["whole_original_to_new_circle_invariant_bounds"];bd=iv["absolute_angular_derivative_majorants"]
    gm=F(iv["mean_speed_squared_rational"]);dg=F(bd["G_minus_mean"][0]);f=F(bd["F"][0]);de=F(bd["E_minus_1"][0])
    g=(lo(gm-dg),hi(gm+dg));det=(lo(F(iv["true_minimum_rim_gram_determinant"])),hi((1+de)*(gm+dg)))
    tr=reg["whole_two_sided_position_transfer"];_,db,dc=map(F,tr["shape_entry_change_abc_upper"])
    one=co(1);l=root(co(-K));P=[];M=[];B=[];CC=[];vdet=root(det)
    for v,y in zip(mixed,az):
        a=(lo(F(edge.rm(v))),hi(F(edge.dm(v))));b=(lo(F(edge.rm(y))),hi(F(edge.dm(y))))
        oc=divide(b,times(g,vdet));mix=sub(divide(a,det),divide(times((-hi(f),hi(f)),oc),vdet))
        c=add(oc,(-hi(dc),hi(dc)));sg=proof["inward_root"];bounds=co(F(proof["curvature_upper"]))[1],co(F(proof["new_absolute_normal_curvature_lower"]))[0]
        c=common(c,(-bounds[0],-bounds[1]) if sg<0 else (bounds[1],bounds[0]));b=add(mix,(-hi(db),hi(db)))
        P.append(divide(add(b,l),c));M.append(divide(sub(b,l),c));B.append(b);CC.append(c)
    return [np.asarray(v,dtype=np.int64) for v in (P,M,B,CC)]
def bounded_case(p,m,Z,sign,reg,K):
    N=len(p);M0=F(int(max(abs(p).max(),abs(m).max())),D);kg=F(edge.KG)
    S=(0,hi(Z)) if sign>0 else (-hi(Z),0)
    one=co(1);half=co(F(1,2));quarter=co(F(1,4));three=co(F(3,4))
    den=sub(sub(one,times(co(kg),S)),times(co(K/2),sq(S)))
    if den[0]<=0:return dict(width=str(Z),sign=sign,reason="radial warp")
    v=divide(sub(co(-kg),times(co(K),S)),den)
    lam=root(divide(co(-K),den));C0=reg["exact_whole_arclength_clock"]
    cmin=F(C0["radius_C0_directed"][0])*F(den[0],D);phimin=1-F(C0["max_abs_clock_derivative_minus_one"])
    rate=F(mag(v),D);M=None
    for k in range(1,451):
        y=M0*(1+F(k,128))
        if M0+Z*rate*y*(F(3,2)+y*y)<y:M=y;break
    if M is None:return dict(width=str(Z),sign=sign,reason="amplitude bootstrap unresolved")
    radius=min(N//2,ceil(Z*M*N/(2*F("3.14159265358979")*cmin*phimin))+2)
    lower=lambda a:minimum_filter1d(a,size=2*radius+1,mode="wrap")
    upper=lambda a:maximum_filter1d(a,size=2*radius+1,mode="wrap")
    pp=lo(-M),hi(M);gap=D*10**4;focal=0;unresolved=0;worst=0
    for j,(pl,pu,ml,mu) in enumerate(zip(lower(p[:,0]),upper(p[:,1]),lower(m[:,0]),upper(m[:,1]))):
        p0=int(pl),int(pu);m0=int(ml),int(mu);P=pp;U=pp
        for _ in range(10):
            A=neg(times(v,add(times(U,add(three,sq(P))),times(quarter,P))))
            B=neg(times(v,add(times(P,add(three,sq(U))),times(quarter,U))))
            a=common(P,add(p0,times(S,A)));b=common(U,add(m0,times(S,B)))
            if a==P and b==U:break
            P,U=a,b
        g=U[0]-P[1]
        if g<=0:unresolved+=1;continue
        gap=min(gap,g)
        # (1+p*m)/(p-m) is decreasing in p and increasing in m away from the diagonal.
        def shape_trace(x,y):return divide(add(one,times((x,x),(y,y))),(x-y,x-y))
        vmin=shape_trace(P[1],U[0]);vmax=shape_trace(P[0],U[1])
        trace=times(times(co(2),lam),(vmin[0],vmax[1]));T=mag(trace)
        ev=times(half,add((T,T),root(add(sq((T,T)),times(co(4),sq(lam))))))
        price=times(co(F(101,100)),ev)[1]
        if price>focal:focal=price;worst=j
    return dict(width=str(Z),sign=sign,whole_characteristic_amplitude_rational=str(M),ancestor_half_angle_cells=radius,
       maximum_angular_cells=N,remaining_unseparated=unresolved,minimum_signed_gap_if_separated=gap/D if not unresolved else None,minimum_gap_numerator=gap if not unresolved else None,
       guaranteed_true_focal_if_separated=edge.dm(edge.rat(F(focal,D))) if not unresolved else None,maximum_focal_numerator=focal if not unresolved else None,focal_upper_worst_cell=worst,
       strict_amplitude_and_separation_complete=not unresolved)
def main():
    def data(path):
        [f]=list(Path(path).rglob("*.json"));return json.loads(f.read_text())
    [f]=list(Path("canonical").rglob("*.npz"))
    with np.load(f) as z:C=z["hard"]
    reg=data("actual-corrected-world");P=data("directed-circle");K=F(P["gauss_rational"])
    p,m,b,c=true_initial(C,reg,P["directed"],K)
    result=[]
    for sign in (1,-1):
        for z in (F(1,1024),F(1,256),F(1,64),F(1,32),F(1,16),F(1,8),F(1,4)):
            a=bounded_case(p,m,z,sign,reg,K);result.append(a);print("TRUE WIDER HYPERBOLIC BAND",a,flush=True)
            if not a.get("strict_amplitude_and_separation_complete") or not a["guaranteed_true_focal_if_separated"]<1:break
    out=dict(initial_q_plus_limits=[int(p[:,0].min())/D,int(p[:,1].max())/D],
       initial_q_minus_limits=[int(m[:,0].min())/D,int(m[:,1].max())/D],case=result,
       dyadic_denominator=D,angle_count=len(p),input_installed_world=48367203778)
    Path("wider-true-gamma20-hyperbolic-periodic-collar-and-focal-prices.json").write_text(json.dumps(out,separators=(",",":")))
if __name__=="__main__":main()
