"""Bound the true principal curvatures of the analytic two-sided collar from correlated invariant Frenet scalars."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import json
import numpy as np
from flint import arb,acb,ctx,fmpz_poly
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as edge

def multiply(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cross(a,b):
    out=[]
    for j in range(3):
        x=multiply(a[(j+1)%3],b[(j+2)%3]);y=multiply(a[(j+2)%3],b[(j+1)%3])
        out.append((x[0]-y[0],x[1]-y[1]))
    return out
def dot(a,b):
    z=[multiply(x,y) for x,y in zip(a,b)]
    return sum(x for x,y in z),sum(y for x,y in z)
def spectrum(C):
    n=len(C)-1
    den=2*max(F(float(v)).denominator for z in C[:,0].ravel() for v in (z.real,z.imag))
    jets=[]
    for order in (1,2,3):
        v=[]
        for ax in range(3):
            x=[0]*(2*n+1);y=x.copy()
            for k,z in enumerate(C[:,0,ax]):
                re=F(float(z.real));im=F(float(z.imag))
                for j in range(order):re,im=-k*im,k*re
                x[n+k]=int(re*den/2);y[n+k]=int(im*den/2)
                x[n-k]=x[n+k];y[n-k]=-y[n+k]
            v.append((fmpz_poly(x),fmpz_poly(y)))
        jets.append(v)
    vel,acc,jerk=jets;va=cross(vel,acc)
    return n,den,[(dot(vel,vel),2,1),(dot(va,va),4,1),(dot(va,jerk),3,0)]
def price(C,pre,K,witness,N):
    n,den,poly=spectrum(C);bits=N.bit_length()-1;h=arb.pi()/N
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
    (G,Gp),(Q,Qp),(D,)=[enclose(*z) for z in poly]
    kg=edge.rat(edge.KG);K=edge.rat(K);cu=pre["new_absolute_normal_curvature_lower"];sg=pre["inward_root"]
    S=0.;mix=0.;trace=0.
    for g,gp,q,qp,d in zip(G,Gp,Q,Qp,D):
        if not g>0 or not q>0:raise ArithmeticError("unresolved scalar denominator")
        c2=q/(g*g*g)-kg*kg
        lo=max(F(cu)**2,F(edge.rm(c2)));hi=F(edge.dm(c2))
        if lo>hi:raise ArithmeticError("independent scalar curvature intervals disagree")
        c=sg*(edge.rat((lo+hi)/2)+arb(0,edge.dm(edge.rat((hi-lo)/2)))).sqrt()
        b=-d/q-kg*(qp/q-3*gp/g)/(2*c*g.sqrt())
        # tr(S)=c+(K+b^2)/c and det(S)=K are exact for the new Gram.
        tr=edge.rat(edge.dm(abs(c+(K+b*b)/c)))
        ab=edge.rat(edge.dm(abs(b)));mix=max(mix,edge.dm(ab));trace=max(trace,edge.dm(tr))
        S=max(S,edge.dm((tr+(tr*tr-4*K).sqrt())/2))
    M=F(witness["common_majorant_amplitude"]);P=F(witness["common_majorant_angle_derivative"])
    rad=F(witness["full_cauchy_signed_width"]);gap=F(witness["lower_separation"])
    k=F(witness["gauss_at_zero"]);l=(-edge.rat(k)).sqrt();baseC=F(pre["speed_lower"])
    den=1-abs(edge.KG)*rad-abs(k)*rad**2/2
    V=(abs(edge.KG)+abs(k)*rad)/den
    Fmax=V*M*(F(3,2)+M*M)
    cap=F(pre["curvature_upper"])
    installed=None;focal=None
    if F(S)*F(101,100)<1:
        for i in range(64):
            z=rad/2**i;mu=edge.rat(z*(Fmax+M*P/(den*baseC)))
            g=edge.rat(gap)-2*mu
            if not g>0:continue
            h=abs(edge.KG)*z+abs(k)*z*z/2;dl=l*(1/edge.rat(1-h).sqrt()-1)
            dc=2*dl/g+4*l*mu/(edge.rat(gap)*g)
            db=dc*edge.rat(M)+edge.rat(cap)*mu
            da=dc*edge.rat(M*M)+2*edge.rat(cap*M)*mu
            price=edge.rat(F(101,100))*(edge.rat(S)+da+2*db+dc)
            if price<1:installed=str(z);focal=edge.dm(price);break
    return dict(true_maximum_absolute_principal_curvature_on_circle=S,true_max_abs_trace=trace,true_max_abs_mixed=mix,
                installed_two_sided_analytic_focal_half_width=installed,full_two_sided_r_1p01_focal_upper=focal,
                complete_angular_cells=N,method="integer Laurent speed, curvature, torsion and curvature derivative; Frenet formula and directed real Taylor remainders; fixed-angle characteristic bootstrap")
def main():
    [npz]=list(Path("canonical").rglob("*.npz"));[p]=list(Path("directed-circle").rglob("*.json"));[w]=list(Path("true-width").rglob("*.json"))
    P=json.loads(p.read_text());W=json.loads(w.read_text())
    with np.load(npz) as z:C=z["hard"]
    report=price(C,P["directed"],F(P["gauss_rational"]),W,8192)
    Path("true-focal-radius-of-the-complete-new-analytic-collar.json").write_text(json.dumps(report,separators=(",",":")))
    print("TRUE ANALYTIC REPLACEMENT BAND AND ITS REAL CURVATURE PRICE",report,flush=True)
if __name__=="__main__":main()
