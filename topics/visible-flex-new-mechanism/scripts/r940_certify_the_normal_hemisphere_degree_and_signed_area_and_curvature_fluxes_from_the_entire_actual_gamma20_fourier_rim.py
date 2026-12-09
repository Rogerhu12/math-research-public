"""Directed full-circle vector area, mean-curvature flux and Gauss-map degree from the frozen spatial rim."""
from fractions import Fraction
from pathlib import Path
import json,time,math
import numpy as np
from flint import arb,acb,ctx
from r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data import rat,dm,rm,KG
ctx.prec=144
OUT="entire-frozen-rim-signed-projection-area-mean-curvature-flux-and-north-gauss-degree"
def ft(vector,m,maxder=3):
    coeff=[acb(rat(Fraction(float(z.real))),rat(Fraction(float(z.imag)))) for z in vector];n=len(coeff);h=arb.pi()/m
    if n>m//2:raise ArithmeticError(("Fourier grid too small",n,m))
    bits=m.bit_length()-1;reverse=[int(f"{j:0{bits}b}"[::-1],2) for j in range(n)];roots=[acb(0,2*arb.pi()*j/m).exp() for j in range(m//2)];values=[]
    power=[acb(1)]*n;ik=[acb(0,j) for j in range(n)]
    for order in range(maxder+3):
        out=[acb(0)]*m
        for j,p in enumerate(coeff):out[reverse[j]]=p*power[j]
        size=2
        while size<=m:
            half=size//2;step=m//size
            for i in range(0,m,size):
                for k in range(half):
                    x=out[i+k];y=roots[k*step]*out[i+k+half];out[i+k]=x+y;out[i+k+half]=x-y
            size*=2
        values.append([a.real for a in out]);power=[a*b for a,b in zip(power,ik)]
    result=[]
    for j in range(maxder+1):
        tail=sum((k**(j+3)*abs(z) for k,z in enumerate(coeff)),arb(0))*h**3/6
        result.append([x+arb(0,dm(h*abs(y)+h*h*abs(z)/2+tail)) for x,y,z in zip(values[j],values[j+1],values[j+2])])
    return result
def dot(v,w):return sum((a*b for a,b in zip(v,w)),arb(0))
def cross(v,w):return [v[(j+1)%3]*w[(j+2)%3]-v[(j+2)%3]*w[(j+1)%3] for j in range(3)]
def mix(a,v,b,w):return [a*i+b*j for i,j in zip(v,w)]
def norm(v):return sum((a**2 for a in v),arb(0)).sqrt()
def divide(v,a):return [t/a for t in v]
def leg(x,n):
    val=[arb(1),x];der=[arb(0),arb(1)]
    for j in range(1,n):
        val.append(((2*j+1)*x*val[-1]-j*val[-2])/(j+1));der.append(((2*j+1)*(val[-2]+x*der[-1])-j*der[-2])/(j+1))
    return val,der
def endpoints(a):return [rm(a),dm(a)]
def main():
    ts=time.perf_counter();file,=Path("canonical").rglob("*.npz")
    with np.load(file) as f:C=f["hard"]
    proof,=Path("directed-circle").rglob("*.json");sgn=int(json.loads(proof.read_text())["directed"]["inward_root"]);kg=rat(KG)
    for m in (8192,32768,65536):
        pol=[ft(C[:,0,j],m) for j in range(3)];sums=[arb(0) for i in range(16)];yr=[1.,-1.];rem=0
        for i in range(m):
            X,v,a,b=[[pol[j][k][i] for j in range(3)] for k in range(4)];speed=norm(v);ch=cross(v,a);w=norm(ch)
            if not speed>0 or not w>0:rem+=1;continue
            T=divide(v,speed);B=divide(ch,w);U=cross(B,T);co=kg*speed**3/w;si=sgn*(1-co**2).sqrt()
            if not (si>0 or si<0):rem+=1;continue
            cp=cross(v,b);Tp=divide(mix(1,a,-dot(T,a),T),speed);Bp=divide(mix(1,cp,-dot(B,cp),B),w);Up=mix(1,cross(Bp,T),1,cross(B,Tp))
            cop=co*(3*dot(v,a)/speed**2-dot(ch,cp)/w**2);sip=-co*cop/si;N=mix(si,U,-co,B)
            D=mix(1,mix(sip,U,si,Up),1,mix(-cop,B,-co,Bp));z=N[1]
            if not z<0 or not z>-.99:rem+=1;continue
            yr=[min(yr[0],rm(z)),max(yr[1],dm(z))];az=cross(N,D)[1];_,dP=leg(z,12)
            vals=[speed,cross(X,v)[1],cross(N,v)[1],az/(1-z)]+[az*dP[j]/(j*(j+1)) for j in range(1,13)]
            sums=[u+y for u,y in zip(sums,vals)]
        if rem:
            print("RIM FLUX UNRESOLVED",m,rem,flush=True);continue
        # The oriented normal was defined N=e_in x T while the outward radial frame is -e_in,T.
        sign=-1;du=2*arb.pi()/m;L,area,mean,north,*mom=[du*x for x in sums];total=2*arb.pi()-kg*L;degree=(sign*total+north)/(4*arb.pi())
        ds=endpoints(degree);n0=math.ceil(ds[0]);n1=math.floor(ds[1])
        if n0!=n1:print("DEGREE INTERVAL",m,ds,flush=True);continue
        out=dict(complete_cells=m,unresolved=0,normal_y=yr,normal_orientation=sign,Gauss_degree_north=n0,degree_real_integral_interval=ds,rim_perimeter=endpoints(L),intrinsic_integral_K=endpoints(total),positive_normal_hemisphere_signed_integral_K=endpoints(sign*2*arb.pi()*n0),signed_projected_area=endpoints(sign*area/2),signed_integral_Hnu=endpoints(-sign*mean/2),signed_gaussian_legendre_moments=[endpoints(sign*q) for q in mom],seconds=time.perf_counter()-ts)
        Path(OUT+".json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False));print("DIRECTED ENTIRE RIM NORMAL DEGREE AND CURVATURE MEASURES",json.dumps(out,separators=(",",":")),flush=True);return
    raise ArithmeticError("actual normal height or Gauss degree still unresolved")
if __name__=="__main__":main()
