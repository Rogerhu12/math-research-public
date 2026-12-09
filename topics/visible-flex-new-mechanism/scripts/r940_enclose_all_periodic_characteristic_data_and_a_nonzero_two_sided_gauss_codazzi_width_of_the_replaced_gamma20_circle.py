"""Enclose the new Gamma20 circle's two characteristic invariants and a positive two-sided physical Cauchy width."""
from pathlib import Path
from fractions import Fraction as F
import json,math
import numpy as np
from flint import acb,arb,ctx
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as edge
ctx.prec=160
N=8192
def directed_fft(C):
    bits=N.bit_length()-1;rev=[int(f"{i:0{bits}b}"[::-1],2) for i in range(N)]
    roots=[acb(0,arb.pi()*(2*j)/N).exp() for j in range(N//2)]
    result=[];bounds=[]
    for d in range(1,6):
        V=[];B=[]
        for j in range(3):
            a=[acb(0)]*N;l=arb(0)
            for k in range(1,len(C)):
                z=acb(edge.rat(float(C[k,0,j].real)),edge.rat(float(C[k,0,j].imag)))*acb(0,k)**d
                a[rev[k]]=z;l+=k*abs(z)
            m=2
            while m<=N:
                half=m//2;stride=N//m
                for i in range(0,N,m):
                    for h in range(half):
                        x=a[i+h];y=roots[h*stride]*a[i+h+half];a[i+h]=x+y;a[i+h+half]=x-y
                m*=2
            V.append([z.real for z in a]);B.append(l)
        result.append(V);bounds.append(B)
    return result,bounds
def fprod(a,b,op):
    return [sum((op(a[j],b[i-j]) for j in range(i+1)),0) for i in range(min(len(a),len(b)))]
def mult(a,b):return fprod(a,b,lambda x,y:x*y)
def inner(a,b):return fprod(a,b,lambda x,y:np.dot(x,y))
def cross(a,b):return fprod(a,b,lambda x,y:np.cross(x,y))
def rec(a):
    b=[1/a[0]]
    for i in range(1,len(a)):b.append(-sum((a[j]*b[i-j] for j in range(1,i+1)),arb(0))/a[0])
    return b
def bounded(x,lo,hi):
    a=max(F(edge.rm(x)),F(lo));b=min(F(edge.dm(x)),F(hi))
    if a>b:raise ArithmeticError("incompatible independent bounds")
    return edge.rat((a+b)/2)+arb(0,edge.dm(edge.rat((b-a)/2)))
def root(a,lo,hi):
    q=[bounded(a[0],F(lo)**2,F(hi)**2).sqrt()]
    for i in range(1,len(a)):q.append((a[i]-sum((q[j]*q[i-j] for j in range(1,i)),arb(0)))/(2*q[0]))
    return q
def sub(a,b):return [x-y for x,y in zip(a,b)]
def work(C,proof,K):
    values,bounds=directed_fft(C);hl=arb.pi()/N
    hi=proof["curvature_upper"];lo=proof["curvature_lower"];vl=proof["speed_lower"];vh=proof["speed_upper"]
    cn=proof["new_absolute_normal_curvature_lower"];sg=proof["inward_root"]
    Emax=0.;Pmax=0.;bmax=0.;cmax=0.;initial_shape=0.;la=(-edge.rat(K)).sqrt()
    for j in range(N):
        der=[]
        for d in range(4):
            coords=[]
            for k in range(3):
                # True derivative at center, first Taylor term, rigorous second-order tail.
                rad=abs(values[d+1][k][j])*hl+bounds[d+1][k]*hl**2/2
                coords.append(values[d][k][j]+arb(0,edge.dm(rad)))
            der.append(np.asarray(coords,dtype=object))
        vel=[der[0],der[1],der[2]/2];acc=[der[1],der[2],der[3]/2]
        speed=root(inner(vel,vel),vl,vh);T=mult(vel,rec(speed))
        kv=mult(sub(acc,mult(T,inner(T,acc))),rec(mult(speed,speed)))
        kap=root(inner(kv,kv),lo,hi);p=mult(kv,rec(kap));bb=cross(T,p)
        c0=[edge.rat(edge.KG)*v for v in rec(kap)];q=[-a for a in mult(c0,c0)];q[0]+=1
        si=[sg*v for v in root(q,F(cn)/F(hi),1)];e=[x+y for x,y in zip(mult(p,c0),mult(bb,si))]
        n=cross(e,T);c=inner(n,kv)
        # In this convention c and sg have the same sign.
        c[0]=sg*bounded(sg*c[0],cn,hi)
        du=[e[1],2*e[2]];b=mult(inner(du,n),rec(speed))
        a0=(edge.rat(K)+b[0]**2)/c[0]
        trace=edge.rat(edge.dm(abs(a0+c[0])));dev=edge.rat(edge.dm(abs(a0-c[0])));mix=edge.rat(edge.dm(abs(b[0])))
        initial_shape=max(initial_shape,edge.dm((trace+(dev**2+4*mix**2).sqrt())/2))
        for sign in (-1,1):
            a=[b[0]+sign*la,b[1]];r=mult(a,rec(c));Emax=max(Emax,edge.dm(abs(r[0])))
            Pmax=max(Pmax,edge.dm(abs(r[1])*edge.rat(vh)/speed[0]))
        bmax=max(bmax,edge.dm(abs(b[0])));cmax=max(cmax,edge.dm(abs(c[0])))
    M0=F.from_float(Emax);P0=F.from_float(Pmax);M=max(2*M0,M0+1);P=max(2*P0,P0+1)
    separation=edge.rat(2)*la/edge.rat(cmax)
    for n in range(7,180):
        d=F(1,2**n);den=1-abs(edge.KG)*d-abs(K)*d*d/2
        if den<=0:continue
        Cmin=F(vl)*den;v=(abs(edge.KG)+abs(K)*d)/den
        force=v*M*(F(3,2)+M*M);L=v*(F(3,2)+3*M*M)
        mm=M-M0-d*force;pp=P-P0-d*(L*P+P*P/Cmin)
        dd=separation/2-edge.rat(2*d*(force+M*P/Cmin))
        if mm>0 and pp>0 and dd>0:break
    else:raise ArithmeticError("no two-sided physical width")
    installed=None;state_focal=None
    if F(101,100)*F(initial_shape)<1:
        for j in range(70):
            w=d/2**j
            # Variation at a fixed marked angle follows from the characteristic bootstrap.
            mv=edge.rat(w*(force+M*P/Cmin));gap=separation-2*mv
            if not gap>0:continue
            hh=abs(edge.KG)*w+abs(K)*w*w/2
            hi=1/edge.rat(1-hh).sqrt()-1
            dl=la*hi
            dc=2*dl/gap+4*la*mv/(separation*gap)
            db=dc*edge.rat(M)+edge.rat(cmax)*mv
            da=dc*edge.rat(M)**2+2*edge.rat(cmax)*edge.rat(M)*mv
            f=edge.rat(F(101,100))*(edge.rat(initial_shape)+da+2*db+dc)
            if f<1:
                installed=w;state_focal=edge.dm(f);break
    return dict(initial_max_riemann=Emax,initial_shape_upper=initial_shape,complete_exact_collar_focal_price=state_focal,
        exact_collar_focal_width=(str(installed) if installed else None),initial_max_theta_derivative=Pmax,initial_max_b=bmax,initial_max_c=cmax,
        lower_separation=edge.rm(separation),common_majorant_amplitude=float(M),common_majorant_angle_derivative=float(P),
        full_cauchy_signed_width=str(d),central_exact_band_abs_s_at_most=str(d/3),
        transition_to_same_bicollar_completed_by_abs_s=str(2*d/3),
        amplitude_bootstrap_margin=edge.rm(edge.rat(mm)),derivative_bootstrap_margin=edge.rm(edge.rat(pp)),
        separation_bootstrap_margin=edge.rm(dd),directed_angle_boxes=N,arith_bits=ctx.prec)
def main():
    [f]=list(Path("canonical").rglob("*.npz"));[j]=list(Path("directed-circle").rglob("*.json"))
    with np.load(f) as z:C=z["hard"]
    a=json.loads(j.read_text());K=F(a["gauss_rational"])
    if K>=0:raise ArithmeticError("strictly negative radial Gauss law required")
    r=work(C,a["directed"],K);r["true_rim_kg"]=str(edge.KG);r["gauss_at_zero"]=str(K)
    Path("corrected-gamma20-directed-periodic-cauchy-width.json").write_text(json.dumps(r,separators=(",",":")))
    print("TRUE PERIODIC CAUCHY WIDTH FOR BOTH SIDES OF THE NEW SEAM",json.dumps(r,separators=(",",":")),flush=True)
if __name__=="__main__":main()
