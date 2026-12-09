"""Directed scalar checks for the analytic low-j infinite Morse-tail cone.

This checks the displayed uniform majorants, not a finite-prefix integrator.
All quantified reductions and the all-order flatness argument are in the
companion proof. It neither certifies the earlier Magnus quadrature nor
claims an all-angular nonlinear inverse.
"""
import hashlib,json,sys,time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
def ar(x):
    q=F(str(x));return arb(q.numerator)/q.denominator
def sym(x):return (-x).union(x)
def bounds(x):return [str(x.lower()),str(x.upper())]
def require(test,name,records,value=None):
    if not test:raise AssertionError(name)
    row=dict(check=name,strict=True)
    if value is not None:row["enclosure"]=bounds(value)
    records.append(row)
def main():
    cfgpath,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
    raw=cfgpath.read_bytes();cfg=json.loads(raw);ctx.prec=cfg["precision_bits"]
    began=time.perf_counter();rows=[];A=ar("1e-20");B=A**9
    M0=ar("33/16");M1=ar("21/8");T=10/(A.sqrt().sqrt().sqrt())
    R=(1+ar("1/100")*A**5*T)/(1-A*M0-B*T*T/2)
    dr=(ar("1/100")*A**5*T+B*T*T*R/2+4*B*(T+1))/(1-A*M0)
    dv=ar("1/100")*A**5+A*M1*dr+B*T*R+4*B
    require(R.upper()<ar("1001/1000").lower(),"radius Volterra norm below 1.001",rows,R)
    require(dr.upper()<(A**4).lower(),"radius error below A^4",rows,dr/A**4)
    require(dv.upper()<(3*A**5).lower(),"radius derivative error below 3 A^5",rows,dv/A**5)
    require((9*A*M0).upper()<ar("1/100").lower(),"all low-mode Volterra inverses",rows,9*A*M0)
    # log(1/A) <= A^(-1/8) below A=1e-20; monotonicity is proved in the text.
    require((-A.log()*A.sqrt().sqrt().sqrt()).upper()<1,"long well length majorant",rows,
            -A.log()*A.sqrt().sqrt().sqrt())
    Q=ar("99/100")*(68-40*arb(2).sqrt()).exp()
    require(Q.lower()>80000,"uniform Q lower bound at n=7",rows,Q)
    require((24-ar("15/4")*arb(8).sqrt()).lower()>0,"Q lower exponent is increasing",rows,
            24-ar("15/4")*arb(8).sqrt())
    ratio=2*arb(-15).exp();Anext=A*ratio
    require(ratio.upper()<ar("1/1000000").lower(),"successive A ratio bound",rows,ratio)
    require((40000*Anext**2/A).upper()<ar("1e-24").lower(),
            "analytic germ extension is a tiny fraction of the long ramp",rows,40000*Anext**2/A)
    require((2002*A**11).upper()<ar("1/100").lower(),
            "deep log-germ endpoint derivative integral",rows,2002*A**11)
    for m in (4,9):
        Lam=m*(m-1)
        fp=ar("3/8");F0=ar("-15/16");Gp=ar("-9/256");alpha=ar("27/32")
        # The exact constant and linear terms cancel over the rationals.
        assert F(3,8)*F(27,32)==F(-9,256)-F(-15,16)*F(3,8)
        eX=sym(arb(9));eY=sym(arb(23))
        eU=sym(arb(9*m*m));eV=sym(arb(23*m*m))
        c2=fp*eU+Gp*m*F0+eY
        c3=Gp*eU+eY*m*F0
        c4=eY*eU
        n2=m*(eV+F0*m*Gp+eX*fp)-m*c2-alpha*Lam*(Gp+m*F0*fp)
        n3=m*(F0*eV+eX*m*Gp)-m*c3-alpha*Lam*c2
        n4=m*eX*eV-m*c4-alpha*Lam*c3
        n5=-alpha*Lam*c4
        higher=arb(n3.abs_upper())+arb(n4.abs_upper())+arb(n5.abs_upper())
        require(n2.abs_upper()<20000,"m=%s ratio quadratic coefficient"%m,rows,sym(arb(n2.abs_upper())))
        require(higher.upper()<2000000,"m=%s higher ratio coefficients"%m,rows,higher)
        denominator=(fp+A*Gp+A*A*eY)*(1+m*A*F0+A*A*eU)
        require(denominator.lower()>ar("1/3").upper(),"m=%s ratio denominator"%m,rows,denominator)
        require((M0*M0/(1-m*A*M0)).upper()<9,"m=%s Neumann value coefficient"%m,rows,
                M0*M0/(1-m*A*M0))
        require((M1*M0*M0/(1-m*A*M0)).upper()<23,"m=%s Neumann derivative coefficient"%m,rows,
                M1*M0*M0/(1-m*A*M0))
        theta=200*A**4
        U=(1+theta*T)/(1-m*A*M0-m*B*T*T/2)
        du=(theta*T+m*B*T*T*U/2+4*m*B*(T+1))/(1-m*A*M0)
        dup=theta+m*A*M1*du+m*B*T*U+4*m*B
        require(du.upper()<(A**3).lower(),"m=%s well field error below A^3"%m,rows,du/A**3)
        require(dup.upper()<(300*A**4).lower(),"m=%s well derivative error below 300 A^4"%m,rows,dup/A**4)
        mass_product=70*Lam*ratio**5
        require(mass_product.upper()<ar("1e-24").lower(),"m=%s join mass-resistance product"%m,rows,mass_product)
        join_relative=3*Anext+mass_product
        require(join_relative.upper()<ar("1e-23").lower(),"m=%s join flux change"%m,rows,join_relative)
        outer_ratio=1500/(Lam*Q)+100000*Anext**2/A
        require(outer_ratio.upper()<ar("1/400").lower(),"m=%s join value versus long-ramp slope"%m,rows,outer_ratio)
        require((ar("99/100")**3*ar("1/2")*ar("28/100")*ar("1/100")).lower()>ar("1/2000").upper(),
                "m=%s true incoming field amplification"%m,rows)
        error_ratio=(60001*A+1000*A*A)/Lam
        require(error_ratio.upper()<ar("7/160").lower(),"m=%s strict cone margin"%m,rows,error_ratio)
        contraction=ar(8000000)*A*A/(Lam*Lam*Q)
        require(contraction.upper()<ar("1e-38").lower(),"m=%s physically normalized contraction"%m,rows,contraction)
    report=dict(config_sha256=hashlib.sha256(raw).hexdigest(),precision_bits=ctx.prec,
        strict_checks=len(rows),checks=rows,wall_seconds=time.perf_counter()-began,
        scope="Uniform scalar majorants for the companion analytic n>=7 low-frequency cone proof; not a certificate of finite Magnus quadrature or all-angular nonlinear inversion.")
    target=out/"actual-low-j-infinite-morse-cone-constant-checks.json"
    target.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print("ACTUAL_INFINITE_MORSE_CONE_CONSTANTS",json.dumps(dict(
        output_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        config_sha256=report["config_sha256"],precision_bits=ctx.prec,strict_checks=len(rows),
        wall_seconds=report["wall_seconds"],Q7_lower_enclosure=bounds(Q))),flush=True)
if __name__=="__main__":main()
