"""Strict scalar side-separation and radial projection inequalities for every closed normal parallel."""
import json
import sys
import time
from fractions import Fraction as F
from pathlib import Path
from flint import arb,ctx
import r940_certify_every_turn_duration_the_full_initial_bounding_radius_and_four_material_witnesses_of_the_shortened_closed_longitude_band as g

Q=g.Q
def gate(lo,hi):
    l=g.I(lo,hi);h=l*g.P;c=(1-g.sq(h)).sqrt();phi=2*h.asin()
    rel=phi/(2*g.P.asin());psi=Q(F(21,50))*rel;beta=Q(F(7,20))*rel
    m=beta.tan()
    ax,az=g.coords(g.CUT,lo,hi);bx,bz=g.coords(g.END,lo,hi)
    eta=c*ax+h*az+Q(g.L/2);d=eta+c*bx-h*bz;z=h*bx+c*bz
    zbridge=-h*ax+c*az
    # Hard endpoint minus bridge center in z-tan(beta)x, for both signed extremes.
    ends=[z-m*d-zbridge+sign*(phi.cos()+m*phi.sin()-1) for sign in (-1,1)]
    # Wave has density ds>=R|dtheta|, total excess R|phi-psi|e/(1-e).
    # Dropping the nonnegative R sin(phi) gives the below all-phase lower bound.
    neck=d-1-Q(g.R)-Q(g.R*g.e/(1-g.e))*(phi-psi)
    overshoot=Q(F(99,10000))
    start_angle_gap=arb.pi()-(phi+2*overshoot)
    return ends+[neck,psi-beta,start_angle_gap,arb.pi()/2-beta]

def main(out):
    ctx.prec=160;start=time.perf_counter();out.mkdir(exist_ok=True)
    todo=[(F(1,50)+F(49,50)*i/64,F(1,50)+F(49,50)*(i+1)/64,0) for i in range(64)]
    done=[];margin=[Q(20) for _ in range(6)]
    while todo:
        a,b,depth=todo.pop();vals=gate(a,b)
        if all(x.is_finite() and x>0 for x in vals):
            done.append((a,b,depth))
            margin=[min(x,v.lower()) for x,v in zip(margin,vals)]
        else:
            if depth>=13:raise ArithmeticError((a,b,depth,vals))
            m=(a+b)/2;todo.extend(((a,m,depth+1),(m,b,depth+1)))
    assert sum(b-a for a,b,k in done)==F(49,50)
    # Global C1 continuation of q, as needed solely for each one-side native graph:
    # taper q'=0.009 down to zero on 1<=y<=1.1 with reversed quintic.
    qm=Q(F(39,20000));bmin=(1-(qm/Q(F(1,50)))**2).sqrt();wmin=(1-qm**2).sqrt()
    graphK=max(Q(F(99,100)),Q(F(9,1000))/(Q(F(1,50))*bmin))/(wmin*(1-qm))
    # v=|y|-.5 in [0,.5].  f/lambda<=.15v^4; 1-b/W<=.181v^6.
    # The opposite signed center test has the largest threshold, two.
    ygap=(1-Q(F(3,40))**2).sqrt()-Q(F(601,1000))/4
    transverse=ygap**2-4*(Q(F(15,100))/4+Q(F(181,1000))/16)
    # Native opposite-side normals on the plus-p plateau can project backwards by at most .0099.
    opposed=Q(g.L)-1-Q(F(99,10000))-2
    assert graphK<Q(F(993,1000)) and ygap>Q(F(84,100)) and transverse>Q(F(1,2)) and opposed>Q(F(9,100))
    rec=dict(phase_cells=len(done),depth=max(k for a,b,k in done),
        offset_end_minus_bridge_at_minus_one=str(margin[0]),offset_end_minus_bridge_at_plus_one=str(margin[1]),
        early_return_halfspace=str(margin[2]),soft_open_semicircle_margin=str(margin[3]),
        hard_open_semicircle_margin=str(margin[4]),late_abscissa_monotonicity_margin=str(margin[5]),
        graph_curvature_upper=str(graphK.upper()),transverse_squared_gap_coefficient=str(transverse.lower()),
        opposed_native_centers_excess=str(opposed.lower()),seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('TUBE_PROJECTION',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
