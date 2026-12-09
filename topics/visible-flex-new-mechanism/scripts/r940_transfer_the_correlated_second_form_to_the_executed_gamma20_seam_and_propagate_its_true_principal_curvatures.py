"""Transport the actual old second form across the rigorously small rim change; then propagate the true GC curvature."""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
from flint import arb,acb,fmpz_poly
import r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data as edge
from r940_enclose_the_curvature_of_the_true_two_sided_analytic_replacement_band_from_its_correlated_frenet_invariants import dot,cross,multiply

def old_trace_numerator(C):
    n=len(C)-1
    den=2*max(F(float(v)).denominator for z in C.ravel() for v in (z.real,z.imag))
    vs=[]
    for ds,du in ((1,0),(0,1),(2,0),(1,1),(0,2)):
        v=[]
        for ax in range(3):
            x=[0]*(2*n+1);y=x.copy()
            for k,z in enumerate(C[:,ds,ax]):
                re=F(float(z.real));im=F(float(z.imag))
                for j in range(du):re,im=-k*im,k*re
                if k:
                    x[n+k]=int(re*den/2);y[n+k]=int(im*den/2)
                    x[n-k]=x[n+k];y[n-k]=-y[n+k]
                else:x[n]=int(re*den)
            v.append((fmpz_poly(x),fmpz_poly(y)))
        vs.append(v)
    a,b,aa,ab,bb=vs;normal=cross(a,b)
    l,m,e=[dot(normal,y) for y in (aa,ab,bb)]
    x,y,z=multiply(dot(b,b),l),multiply(dot(a,b),m),multiply(dot(a,a),e)
    return n,den,(x[0]-2*y[0]+z[0],x[1]-2*y[1]+z[1])

def price(C,pre,corrected,witness):
    N=8192;bits=N.bit_length()-1;h=arb.pi()/N
    n,den,p=old_trace_numerator(C)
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

    [trace_numerators]=enclose(p,5,0)
    inv=corrected["whole_original_to_new_circle_invariant_bounds"];transfer=corrected["whole_two_sided_position_transfer"]
    dd=edge.rat(inv["true_minimum_rim_gram_determinant"])
    if not dd>0:raise ArithmeticError("missing determinant lower bound")
    old=edge.rat(max(edge.dm(abs(v)) for v in trace_numerators))/(dd*dd.sqrt())
    da,db,dc=transfer["shape_entry_change_abc_upper"]
    trace=old+edge.rat(da)+edge.rat(dc);det=edge.rat(F(witness["gauss_at_zero"]))
    S=edge.dm((trace+(trace*trace-4*det).sqrt())/2)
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

    if installed is None:raise ArithmeticError(f"unresolved over all angles: old trace {old}; new shape {S}")
    return dict(circle_old_absolute_trace_upper=edge.dm(old),new_circle_absolute_trace_upper=edge.dm(trace),
       new_complete_circle_shape_operator_upper=S,entire_two_sided_true_GC_focal_half_width=installed,
       full_radius_1p01_focal_upper=focal,complete_true_angular_cells=N)
def main():
    def read(folder):
        [f]=list(Path(folder).rglob("*.json"));return json.loads(f.read_text())
    [f]=list(Path("canonical").rglob("*.npz"))
    with np.load(f) as z:C=z["hard"]
    result=price(C,read("directed-circle")["directed"],read("actual-corrected-world"),read("true-width"))
    Path("actual-focal-curvature-and-positive-width-of-the-analytic-corrected-gamma20-circle.json").write_text(json.dumps(result,separators=(",",":")))
    print("TRUE PERIODIC CORRECTED OPEN BAND AND ITS WHOLE FOCAL UPPER",json.dumps(result,separators=(",",":")),flush=True)
if __name__=="__main__":main()
