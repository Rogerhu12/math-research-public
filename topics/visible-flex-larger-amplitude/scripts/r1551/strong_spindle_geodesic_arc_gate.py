"""Directed arc gate for the real q=+-pi/2 geodesics of the coaxial installation."""
import json
from pathlib import Path
from directed_coaxial_axis import f,R,PI,atan,trig,sq,Q
def run():
    E=2*atan(f(1,3));b=f(5,16);d=f(5,3);phi=E/b
    c=trig(phi,0);v=trig(phi,1);t=f(207,500);Rc=f(37,25);H=R(2.16);bs=f(7,16)
    Y=d*b*v;B=(phi-PI/2)*t;gap=H+d*b*(c-1)-bs*(1+PI/40);L=(sq(Rc-Y)+sq(gap)).sqrt()
    # asin(t/d) by the positive half-angle, entirely in the directed chart.
    u=t/d;de=d*E;sTau=2*d*atan(u/(1+(1-sq(u)).sqrt()))
    tests=[v-f(88,100),f(884,1000)-v,phi-PI/2,f(1,2)-(phi-PI/2),-c,
           Y-(-c)*B/v,2*(de+B-sTau)-PI*t,2*(L-B)-PI*t,
           t*(2-v)-Y,Y-f(2,5)*(2-v)]
    out=dict(Q=str(Q),lower=list(map(lambda a:str(a.l),tests)),allPositive=all(a.l>0 for a in tests),
             conservative1e8=[a.l*10**8//Q for a in tests],tauCritical=[(Y/(2-v)).l*10**8//Q,-((-(Y/(2-v)).h*10**8)//Q)],
             gap=[gap.l*10**8//Q,-((-gap.h*10**8)//Q)])
    assert out['allPositive'];print('PARALLEL_ARC_GATE '+json.dumps(out));return out
if __name__=='__main__':Path('full_parallel_arc_gate.json').write_text(json.dumps(run()))
