"""Generate directed physical coefficient bounds and run the backward interval transfer."""
import json
import math
import subprocess
import sys
import tempfile
from array import array
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


def rational(s):
    q = Fraction(str(s))
    return arb(q.numerator) / q.denominator


def lo(x):
    return math.nextafter(float(x.lower()), -math.inf)


def hi(x):
    return math.nextafter(float(x.upper()), math.inf)


def rec(f, *values):
    array("d", values).tofile(f)


def step(k, n):
    if k == 0:
        return arb(0)
    if k == n:
        return arb(1)
    t = arb(k) / n
    return 1 / (1 + (1/t - 1/(1-t)).exp())


def main():
    cfg, dest = map(Path, sys.argv[1:])
    cfg = json.loads(cfg.read_text())
    dest.mkdir(exist_ok=True)
    ctx.prec = cfg["bits"]
    nstep = cfg["panels"]
    assert nstep % 64 == 0
    tstep = [step(i, nstep) for i in range(nstep+1)]
    slope = []
    for i in range(nstep):
        if i < nstep//64 or i >= nstep - nstep//64:
            slope.append(1e-18)
            continue
        t = (arb(i)/nstep).union(arb(i+1)/nstep)
        v = tstep[i].union(tstep[i+1])
        slope.append(hi(v*(1-v)*(1/t**2+1/(1-t)**2)))
    rcut, d, width = map(rational, [cfg.get("cut_radius",".985"), ".001", cfg.get("entry_width",".08")])
    nu = rational(".03")
    wcut = nu/(1-nu**2).sqrt()
    flat = [wcut]
    for i in range(nstep):
        v = nu-rational("2.4")*d*(arb(i)/nstep).union(arb(i+1)/nstep)
        S = tstep[i].union(tstep[i+1])
        decrement = rational("2.4")*d/nstep*(1-S)/((1-v*v)*(1-v*v).sqrt())
        flat.append(flat[-1]-decrement)
    cells = []
    r = rcut+d+width
    for n in range(1, 513):
        h = rational(cfg.get("first_h",".09"))/n**2
        high = rational(cfg.get("high_scale",".0001"))*(1-arb(n).sqrt()).exp()
        low = high*(h/r)**2
        cells.append((r,h,high,low))
        r += 3*h
    constant = rational(".000001")
    # exp(49)<=d7<=exp(49)+2. The physical IVP comparison is (9)--(11)
    # in the actual infinite-tail cone theorem, evaluated at t=3/2.
    unit_error=rational("1e-19")
    A = (1-unit_error).union(1+unit_error)*(-arb(49)).exp()
    rem=20*A**2
    ri=1-rational("15/16")*A+(-rem).union(rem)
    rem=20*A**3
    vi=rational("3/8")*A-rational("9/256")*A**2+(-rem).union(rem)
    s7=(r+constant)/(ri-A*A)
    germ_width=s7*A*A
    w7=rational("1e-7")*s7*vi
    r7=r+constant+germ_width
    stages = [[(rcut,d,wcut,flat[-1],2)], [(rcut+d,width,flat[-1],cells[0][3],1)]]
    for i,(cr,h,H,L) in enumerate(cells):
        L1=cells[i+1][3] if i<511 else w7
        blend=4 if i<cfg.get("reciprocal_layers",0) else 1
        stages.append([(cr,h,L,L,0),(cr+h,h/2,L,H,blend),(cr+3*h/2,h,H,H,0),(cr+5*h/2,h/2,H,L1,blend)])
    stages.extend([[(r,constant,w7,w7,0)],[(r+constant,germ_width,w7,w7,3)]])
    with tempfile.TemporaryDirectory() as temp:
        temp=Path(temp)
        exe=temp/"enclose"
        subprocess.run(["g++","-O3","-std=c++17","-ffp-contract=off","-fno-fast-math",
            str(Path(__file__).with_name("r940_interval_transfer_on_the_512_physical_layers.cpp")),"-o",str(exe)],check=True)
        dat=temp/"physical.bin"
        with dat.open("wb") as f:
            rec(f,lo(w7),hi(w7),lo(A),hi(A),lo(r7),hi(r7),lo(wcut),hi(wcut))
            for si in reversed(range(len(stages))):
                stage=stages[si]
                if si==0:
                    unit=flat[-1]
                elif si==1:
                    unit=(flat[-1]*cells[0][3]).sqrt()
                elif si<=513:
                    cr,h,H,L=cells[si-2]
                    unit=H*h/(cr*cr)
                else:
                    unit=w7
                rec(f,lo(unit),hi(unit))
                for cr,length,w0,w1,kind in reversed(stage):
                    rec(f,lo(cr),hi(cr),lo(length),hi(length),kind)
                    if kind==0:
                        rec(f,lo(w0),hi(w0))
                    elif kind==3:
                        eps=germ_width*rational(".000008")
                        rec(f,lo(w7-eps),hi(w7+eps),.000008)
                    else:
                        if kind==1:
                            gap=(w1/w0).log()
                            ws=[w0*(gap*t).exp() for t in tstep]
                        elif kind==4:
                            gap=abs(1/w1-1/w0)
                            ws=[1/((1-t)/w0+t/w1) for t in tstep]
                        else:
                            ws=flat
                        table=array("d")
                        for i in range(nstep-1,-1,-1):
                            wrange=ws[i].union(ws[i+1])
                            # The log-step derivative is bounded on the entire subinterval.
                            wr=hi(abs(gap)*slope[i]*wrange/length) if kind==1 else 2.41
                            if kind==4:
                                wr=hi(gap*slope[i]*wrange**2/length)
                            table.extend([lo(wrange),hi(wrange),wr])
                        table.tofile(f)
        report={}
        for mode in (2,3):
            v=subprocess.run([str(exe),str(dat),str(nstep),str(mode),str(lo(rcut)),str(hi(rcut))],text=True,capture_output=True)
            if v.returncode:
                raise RuntimeError(v.stderr+v.stdout)
            row=json.loads(v.stdout)
            product=arb(1)
            maxima=[arb(0) for _ in range(6)]
            for left,right,*bounds in row.pop("stages"):
                product *= arb(left)
                maxima=[max(x,arb(y)/product, key=hi) for x,y in zip(maxima,bounds)]
            row["inverse_attenuation_log_lower"]=lo(product.log())
            row["inverse_attenuation_log10_lower"]=lo(product.log()/arb(10).log())
            row["radial_heights_then_horizontal_amplitudes_through_order_two"]=[hi(x) for x in maxima]
            f,fr,frr,a,da,dda=maxima
            rmin=rcut
            # World polar vector entries through two, followed by Cartesian conversion.
            p0=f+2*a; pr=fr+2*da; pu=mode*f+2*(mode+1)*a
            prr=frr+2*dda; pru=mode*fr+2*(mode+1)*da; puu=mode**2*f+2*(mode+1)**2*a
            total=prr+2*pru/rmin+puu/rmin**2+pr/rmin+2*pu/rmin**2
            row["complete_cartesian_jet_upper"]=max(hi(x) for x in (total,p0,pr+pu/rmin,prr,pru,puu))
            print("DIRECTED_ENTIRE_PHYSICAL_FILTER",mode,json.dumps(row),flush=True)
            assert row["inverse_attenuation_log_lower"]>hi(arb(600)*arb(10).log())
            assert row["cut"][0]>3 and row["cut"][1]<12
            report[str(mode)]=row
        if cfg.get("sharp_prefix"):
            tail_input={**cfg,**cfg["sharp_prefix"],"proved_ninth_flux_intervals":{}}
            for mode,row in report.items():
                aa,bb=row["ninth_physical_ratio"]
                tail_input["proved_ninth_flux_intervals"][mode]=[str(math.nextafter(aa,-math.inf)),str(math.nextafter(bb,math.inf))]
            (dest/"new-ninth-for-the-same-physical-tail.json").write_text(json.dumps(tail_input))
        (dest/"complete-directed-finite-filter-transfer.json").write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    main()
