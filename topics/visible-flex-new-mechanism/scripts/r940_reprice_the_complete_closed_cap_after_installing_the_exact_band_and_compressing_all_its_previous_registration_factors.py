"""Reprice the actual installed closed world in the single new global disk chart and independently verify that chart's old factors."""
from pathlib import Path
from fractions import Fraction
from types import SimpleNamespace
import json,time
import numpy as np
import r940_attach_the_new_exact_intrinsically_rotational_circle_data_to_both_sides_of_the_actual_seventy_fifth_gamma20_world as ed
import r940_freeze_the_entire_previous_disk_registration_to_the_identity_on_the_actual_new_open_cauchy_collar as bridge
def main():
    start=time.perf_counter();w,H,x,q0,q1,q,h,reg=ed.restore();C=ed.actual_rim();clock=ed.Clock(C)
    [j]=list(Path("directed-circle").rglob("*.json"));K=Fraction(json.loads(j.read_text())["gauss_rational"])
    w.C=ed.Corrected(w.C,ed.exact.Edge(C,K));sh=ed.fit.prior.parent.Shears()
    cc=ed.certificate.Coefficients(sh);all_bounds=cc.directed(q1)+cc.directed(q)
    [b]=list(Path("true-install").rglob("*.npz"));[bc]=list(Path("true-install").rglob("*.json"))
    local=json.loads(bc.read_text());width=Fraction(local["strict_analytic_focal"]["entire_two_sided_true_GC_focal_half_width"])
    if Fraction(float(w.S))*(1-Fraction(bridge.INNER))<=width:raise ArithmeticError("identity annulus is too narrow")
    totals=[]
    for n,m in ((81,146),(169,270)):
        ev=ed.fit.current.Evaluator(w,H,reg,q0,q1,sh,n,m,False);ev.evaluate(x,q,h)
        dat=ev.data;P,O,D=dat[:3];r,u=ev.r,ev.u;s=w.S*(1-r)
        if np.any((s>0)&(s<2*float(width)/3)):raise ArithmeticError("a core world point requires its installed field")
        Q,A=bridge.evaluate(r,u,w,reg,q0,q1,q,sh)
        seq=np.unique(np.linspace(0,len(Q)-1,2003).astype(int));y,dy=bridge.evaluate(r[seq],u[seq],w,reg,q0,q1,q,sh,1.)
        diff=[float(abs(O[seq]-y).max()),float(abs(D[seq]-dy).max())]
        view=SimpleNamespace(w=w,r=r,u=u,target=H,data=(P,Q,A,*dat[3:]),evaluate=lambda *x:None)
        price=ed.gram_price(view,x,q,h,clock,K)
        totals.append(dict(grid=[n,m],global_changed_chart_gram=price,old_chart_reference_check=diff,
            change_in_chart_value_and_derivative=[float(abs(Q-O).max()),float(abs(A-D).max())],
            minimum_anglewise_native_area=float(np.linalg.det(A).min())))
        print("ACTUAL OPEN-IDENTITY GLOBAL REGISTRATION",totals[-1],flush=True)
        if max(diff)>5e-9:raise ArithmeticError(("old chart differential",diff))
    # Base q0 has its quoted complete directed determinant lower from the thirty-fourth physical chart.
    # The later q1 and q are each two explicit shear factors; compression is a similarity conjugation.
    lo=Fraction(250993015,10**10)
    for v in all_bounds:lo*=Fraction(v)
    [a]=list(Path("actual-corrected-world").rglob("*.json"));aro=json.loads(a.read_text())["exact_whole_arclength_clock"]
    lo*=1-Fraction(aro["max_abs_clock_derivative_minus_one"])
    z=float(lo);z=float(np.nextafter(z,-np.inf)) if Fraction(z)>lo else z
    if Fraction(z)>lo:raise ArithmeticError("determinant rounding")
    with np.load(b) as bank:
        trace=np.asarray(bank["1_world"]);u=np.arange(trace.shape[1])*2*np.pi/trace.shape[1]
        grad=ed.exact.raw(C,u,0,1)[1];speed=np.linalg.norm(grad,axis=1);rad=bank["complete_widths"]
        cv=clock.radius*(1-float(ed.exact.KG)*rad-float(K)*rad*rad/2)
        J=trace[:,:,[1,2]].copy();J[:,:,1]/=(cv[:,None]*speed/clock.radius)[:,:,None]
        g=J@J.swapaxes(-1,-2);evs=np.linalg.eigvalsh(g)
        central=float(np.max(abs(evs-1)))
    out=dict(actual_world=48369428133,true_identity_outer_annulus=repr(bridge.INNER),rational_width=str(width),
             original_q0_whole_determinant_lower="0.02509930150",proved_four_shear_factors=all_bounds,
             full_positive_clock_and_disk_determinant_lower=z,full_old_and_new_prices=totals,
             physical_seam_and_open_band_finite_gram=central,runtime=time.perf_counter()-start)
    Path("true-chart-and-complete-registered-cap-with-exact-analytic-open-band.json").write_text(json.dumps(out,separators=(",",":"),allow_nan=False))
    print("ONE CHART AND ONE INSTALLED CLOSED CAP",json.dumps(out,separators=(",",":")),flush=True)
if __name__=="__main__":main()
