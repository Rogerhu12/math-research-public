"""Directed scalar checks for the three-region complete Morse-cell bound."""
import hashlib,json,sys,time
from pathlib import Path
from fractions import Fraction as F
from flint import arb,ctx
def ar(x):
    f=F(str(x));return arb(f.numerator)/f.denominator
def bounds(x):return [str(x.lower()),str(x.upper())]
def main():
    path,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True);raw=path.read_bytes();cfg=json.loads(raw)
    ctx.prec=cfg["precision_bits"];began=time.perf_counter();rows=[]
    def check(label,x,limit):
        assert x.upper()<ar(limit).lower(),label
        rows.append(dict(check=label,enclosure=bounds(x),strict_upper=limit))
    A=ar("1/8000");a0=1-(1+arb(10).log())/10
    assert a0.lower()>ar(".5").upper()
    check("complete initial negative interval rho*r/V",ar(".751")*ar("1.001")/ar(".37"),"2.032")
    check("complete positive well rho*r/V",ar("1.001")/(ar(".99")*a0),"1.511")
    check("complete near-root and long-ramp rho*r/V",2002*A**4,"1")
    check("parallel curvature divided by lambda",ar("1.001")*A/ar(".99"),"2.04")
    lam7=ar(cfg["lambda_7"]);lam8=lam7*(49*arb(7).sqrt()-64*arb(8).sqrt()).exp()
    reciprocal_A8_upper=arb(64).exp()+2
    check("lambda8 / A8",lam8*reciprocal_A8_upper,".04")
    wide=12*lam7+12*lam8+ar("2.1")*ar("1.01")*lam8*reciprocal_A8_upper
    check("all n>=7 wide-join derivatives",wide,".1")
    check("new absolute logarithmic lambda constant",lam7.log()+49*arb(7).sqrt(),"114")
    n=arb(200);N=n+1
    deep=(2000*n*n).log()+114-N*N*N.sqrt()+11*N*N
    check("all deep-join derivative log bounds",deep,"-100000")
    check("deep logarithmic majorant derivative",2/n-ar("2.5")*N*N.sqrt()+22*N,"-1000")
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),checks=rows,
        wall_seconds=time.perf_counter()-began,
        scope="Scalar checks for the analytic three-region cell bound and the unchanged infinite part of a new finite-weight input. No finite new bridge or whole new geometry is certified here.")
    target=out/"actual-sharper-morse-cell-curvature-constants.json"
    target.write_text(json.dumps(report,indent=2)+"\n")
    print("ACTUAL_SHARPER_MORSE_CELL_CONSTANTS",json.dumps(dict(
        output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],checks=len(rows),
        positive_well_bound=bounds(ar("1.001")/(ar(".99")*a0)),
        negative_well_bound=bounds(ar(".751")*ar("1.001")/ar(".37")),
        remaining_wide_joins=bounds(wide),wall_seconds=report["wall_seconds"])),flush=True)
if __name__=="__main__":main()
