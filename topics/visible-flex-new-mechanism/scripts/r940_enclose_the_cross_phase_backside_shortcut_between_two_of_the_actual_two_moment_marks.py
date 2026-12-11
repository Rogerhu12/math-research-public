"""Use the true rolling perimeter and the two retimed material feet to price a cross-phase shortcut."""
import sys,json
from pathlib import Path
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import ar,front,norm,Directed,Boundary,load_single
from r940_select_roll_material_marks_under_the_certified_continuous_steiner_control_boxes import brarb,geom_end


def main():
    ctx.prec=180;q=json.loads(Path(sys.argv[1]).read_text());ws=json.loads(Path(sys.argv[3]).read_text())['waists']
    pg=load_single(sys.argv[4]);d=Directed(Boundary(ws[pg['waist']],pg).waist)
    out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    lo,hi=ar('-5.92'),ar('5.18');left=front(d,lo);right=front(d,hi)
    # The smooth curve has the same full integral of curvature as the step curve on these straight ends.
    _,a=d.at(lo);_,b=d.at(hi);C=hi-lo-ar('.955')*(b-a)+norm([v-u for v,u in zip(right,left)])
    per=C+2*arb.pi()*ar('1.195')
    x0,z0=map(ar,q['marks'][0]);x1,z1=map(ar,q['marks'][1]);angle=ar('.86')
    u=(x1-x0)*angle.cos()-(z1-z0)*angle.sin();v=(x1-x0)*angle.sin()+(z1-z0)*angle.cos()
    assert u>0 and per-u>0
    path=norm([per-u,v])
    M00=ar(q['m0'][0]);M01=ar(q['m0'][1]);M10=ar(q['m1'][0]);M11=ar(q['m1'][1])
    A00,A01=map(ar,q['a0']);A10,A11=map(ar,q['a1']);pi=arb.pi()
    E0=brarb(M00,M01)**2-4*pi*brarb(A00,A01);E1=brarb(M10,M11)**2-4*pi*brarb(A10,A11)
    sc=(E0/E1).sqrt()
    def cuts(a,b,n):return [(a+(b-a)*i/n,a+(b-a)*(i+1)/n) for i in range(n)]
    least=ar(100)
    for c,k in cuts(sc.lower(),sc.upper(),20):
        for e,f in cuts(M10,M11,3):
            for g,h in cuts(M00,M01,3):
                a,b=geom_end(d,q,q['marks'],1,q['clock'],brarb(c,k),brarb(e,f),brarb(g,h))
                least=min(least,norm([v-u for v,u in zip(a,b)]).lower())
    ep=(least**2-path**2)/(least**2+path**2)
    assert ep>ar('.005')
    res={'perimeter_upper':str(per.upper()),'initial_path_upper':str(path.upper()),'terminal_chord_lower':str(least),
         'common_metric_relative_floor':str(ep.lower()),'maximum_C1_material_length_and_relative_chord_loss_for_one_ppm':str((least/path*((1-ar('.000001'))/(1+ar('.000001'))).sqrt()-1).lower())}
    print('PROJECTED BACKSIDE',json.dumps(res),flush=True)
    (out/'projected-backside-and-endpoint-floor.json').write_text(json.dumps(res,indent=2))
if __name__=='__main__':main()
