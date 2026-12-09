"""Directed one-dimensional bound for every finite phase at every cap radius."""
import json
import sys
from fractions import Fraction
from pathlib import Path
from flint import arb,ctx

def a(s):
    f=Fraction(str(s))
    return arb(f.numerator)/f.denominator
def main():
    cfg,out=map(Path,sys.argv[1:]);cfg=json.loads(cfg.read_text());out.mkdir(exist_ok=True)
    ctx.prec=cfg['bits']
    q=a(cfg['split']);R=a('1.49');c=a('1.285');k=a('2.4');N=cfg['panels']
    C=(1+a('1e-6'))/(1-a('1e-6'))
    I=(R-c)*a('.031')**2
    for i in range(N):
        x=q+(c-q)*i/N;y=q+(c-q)*(i+1)/N
        nu=k*(a('1.2975')-x)
        I+=(c-q)/N*nu**2/(1-nu**2)*((y-q)*(y+q)).sqrt()/y
    d=((R-q)*(R+q)).sqrt()
    outer=2*((C-1)*d*d+C*d*I).sqrt()
    C3=arb.pi()/(3*(arb.pi()/6).cos())
    inner=C.sqrt()*q*C3
    motion=a('.3')*a('2.5')*R
    defect=(motion-inner)/(1+1/(2*(arb.pi()/6).cos()))
    assert inner<a('1.06833') and outer<a('.954') and defect>a('.03117')
    C2=arb.pi()/(2*(arb.pi()/4).cos())
    pole=motion/(C.sqrt()*C2)
    assert pole>a('.503')
    report=dict(integral_upper=str(I.upper()),all_radii_from_split_motion_upper=str(outer.upper()),
        inner_threefold_motion_upper=str(inner.upper()),required_motion_lower=str(motion.lower()),
        necessary_threefold_defect_lower=str(defect.lower()),minimum_twofold_active_radius=str(pole.lower()))
    print('TRUE_FINITE_CYCLIC_PHASE_MOTION',json.dumps(report),flush=True)
    (out/'complete-phase-ceiling.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':main()
