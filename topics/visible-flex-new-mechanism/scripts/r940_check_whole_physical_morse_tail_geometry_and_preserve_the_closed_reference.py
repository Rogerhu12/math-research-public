"""Check uniform whole-tail geometry constants for the certified Morse input.

lambda_3<.021656 and the exact entry slope interval are reused from the
directed physical-prefix receipt 48333244819; no finite-prefix calculation
or old optimization is replayed here.
"""
import hashlib,json,sys,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
def ar(x):
    q=F(str(x));return arb(q.numerator)/q.denominator
def bounds(x):return [str(x.lower()),str(x.upper())]
def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    ctx.prec=cfg["precision_bits"];began=time.perf_counter();rows=[]
    def check(name,value,limit):
        assert value.upper()<ar(limit).lower(),name
        rows.append(dict(check=name,enclosure=bounds(value),strict_upper=str(limit)))
    A=ar("1/8000");B=A**9;M0=ar("33/16");M1=ar("21/8")
    T=20/(A.sqrt().sqrt())
    R=(1+ar("1/100")*A**5*T)/(1-A*M0-B*T*T/2)
    D=(ar("1/100")*A**5*T+B*T*T*R/2+4*B*(T+1))/(1-A*M0)
    V=ar("1/100")*A**5+A*M1*D+B*T*R+4*B
    check("uniform radius norm",R,"1.001")
    check("uniform radius error / A^4",D/A**4,"1")
    check("uniform derivative error / A^5",V/A**5,"3")
    check("radius deficit / A",M0/(1-A*M0)+A**3,"2.1")
    vi_low=ar("3/8")+A*ar("-9/256")-A*A*M1*M0*M0/(1-A*M0)-3*A**4
    vi_high=ar("3/8")+A*ar("9/256")+A*A*M1*M0*M0/(1-A*M0)+3*A**4
    assert vi_low.lower()>ar(".37").upper()
    check("inner derivative upper / A",vi_high,".38")
    positive_mass=ar(".99")*((1-arb(-1).exp())-(1-arb(-2).exp())/2-ar(".1"))
    check("positive-well rho*r/V bound",ar("1.001")/positive_mass,"12")
    check("negative initial-well rho*r/V bound",ar(".751")*ar("1.001")/ar(".37"),"3")
    check("near-right-root rho*r/V bound",2002*A**4,"1")
    check("extended entry-germ rho*r/V bound",ar("1.5")*ar("1.01")/ar(".185"),"12")
    lam3=ar(cfg["lambda_3_strict_upper"]);check("deep lambda exponential constant",lam3.log()+9*arb(3).sqrt(),"12")
    lam4=lam3*(9*arb(3).sqrt()-32).exp()
    d4=arb(8886111);A4=(1+2*d4**-4)**2/d4
    check("lambda4 / A4",lam4/A4,".01436")
    cut=ar(cfg["positive_cut_radius"]);ell=ar("1e-6")
    t=(ar(".998")-cut)/ar(".001");S=1/(1+(1/t-1/(1-t)).exp())
    oldder=ar("2.4")*S/(1-ar("1.0001e-6")**2)**ar("3/2")
    check("original entry germ derivative",oldder,".041")
    entry=12*lam3+5*(12*lam3+ar(".041"))
    check("whole entry bridge derivative",entry,"1.8")
    wide=12*lam3+12*lam4+ar("2.1")*ar("1.01")*lam4/A4
    check("all finite wide-join derivatives",wide,".3")
    sums=A4/(1-2*arb(-9).exp())
    radius=(cut+ell)/(1-ar("2.1")*A)*(ar(".001")*A+ar("2.3")*sums).exp()
    check("whole finite outer radius",radius,".9981")
    check("whole radial tail length",radius-cut,".0003")
    wmax=lam3*radius*ar("1.001")*A
    check("whole positive tail slope",wmax,".000003")
    arc=(radius-cut)*(1+wmax*wmax).sqrt()
    check("whole tail meridian length",arc,".0003")
    height=(radius-cut)*wmax
    check("whole added tail height",height,"9e-10")
    n=arb(200);N=n+1
    deep_log=(2000*n*n).log()+12-N*N*N.sqrt()+11*N*N
    check("deep-join derivative log bound",deep_log,"-100000")
    check("deep derivative log bound derivative",2/n-ar("5/2")*N*N.sqrt()+22*N,"-1000")
    rows.append(dict(reused_prefix_run=cfg["prefix_certificate_run"],
        scope="The exact old entry germ and lambda bound are proved by the cited directed prefix, not assumed from printed numerical convergence."))
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),checks=rows,
        whole_tail_curvature_upper="1.8",whole_tail_arc_length_upper=".0003",
        whole_tail_height_upper="9e-10",outer_radius_upper=".9981",
        wall_seconds=time.perf_counter()-began,
        scope="Uniform scalar majorants of the complete physical tail. Together with the analytic estimates in the proof, these preserve the certified original reference geometry. Modified 89-step descendants do not inherit that reference certificate.")
    target=out/"actual-whole-morse-tail-geometry-constants.json"
    target.write_text(json.dumps(report,indent=2)+"\n")
    print("ACTUAL_WHOLE_MORSE_TAIL_GEOMETRY",json.dumps(dict(
        checks=len(rows)-1,output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],wall_seconds=report["wall_seconds"],
        radius=bounds(radius),arc=bounds(arc),height=bounds(height),
        entry_derivative=bounds(entry),wide_join_derivative=bounds(wide))),flush=True)
if __name__=="__main__":main()
