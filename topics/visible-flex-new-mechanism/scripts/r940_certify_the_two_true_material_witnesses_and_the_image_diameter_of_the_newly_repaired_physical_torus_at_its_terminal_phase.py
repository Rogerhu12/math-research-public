"""Directed simultaneous image and material displacement of the new physical repair."""
from fractions import Fraction as F
from pathlib import Path
import math
import json
import time
import numpy as np
from flint import arb,ctx
import r940_certify_the_repaired_torus_initial_diameter_and_both_physical_curvature_contacts_using_its_complete_ambient_maps as dom
first=dom.first;A=first.A


def cardinal(x):
    return sum((-1)**j*math.comb(6,j)*(x-j)**5 for j in range(7) if x>j)/120


def chart(c,p,unit):
    dims=c.shape[:2];par=[(p[0]-F(1,8))*dims[0],p[1]*dims[1]];ix=[math.floor(x) for x in par]
    wt=[[cardinal(x-i+3-j) for j in range(-2,4)] for x,i in zip(par,ix)]
    assert all(sum(w)==1 and min(w)>=0 for w in wt)
    return [p[k]+sum(F(int(c[(ix[0]+a-2)%dims[0],(ix[1]+b-2)%dims[1],k]),unit)*wt[0][a]*wt[1][b]
                    for a in range(6) for b in range(6)) for k in range(2)]


def pos(mp,p):
    x=mp.under.raw(p,1)[0]
    return mp.world_point(x)


def chord(mp,p):
    a,b=[pos(mp,z) for z in p]
    return dom.length(first.minus(a,b))


def marked(mp,t,w):
    film=w.m.film;atlas=first.driver.film.atlas;c=film.charts[t*32];cert=film.check
    lo,hi=atlas.box(c);max_entry=int(np.max(np.maximum(np.abs(lo),np.abs(hi))))
    upper=F(2*max_entry,14400*atlas.UNIT);dmin=F(int(cert['numerator']),int(cert['denominator']))
    if dmin<=0:raise ArithmeticError('missing degree one chart')
    inv=upper/dmin
    a,b=F(3,8),F(7,8)
    exact_marks=[chart(film.charts[0],p,atlas.UNIT) for p in ((a,F(1,4)),(b,F(1,4)))]
    shift=[dom.ff(z) for z in film.shifts[t*32]]
    goal=[[v+z for v,z in zip(q,shift)] for q in exact_marks]
    num=atlas.inverse(film.chart(float(t)),np.array(goal,dtype=float))[0]
    x=[tuple(dom.ff(v) for v in q) for q in num]
    e=F(0);flo=F(0)
    for j,zz in enumerate(x):
        u=chart(c,zz,atlas.UNIT);v=[a-b for a,b in zip(u,goal[j])]
        e=max(e,sum(abs(z-round(z)) for z in v))
        flo=max(flo,sum(abs(y-dom.ff(a)) for y,a in zip(exact_marks[j],w.m.anchors[j])))
    # Both the exact cardinal lift convention and its binary stored representative are included.
    e+=flo
    P=mp.under.data;den=mp.under.denom
    bound_raw=sum(F(5*n*int(np.max(np.sum(abs(np.diff(P,axis=k)),axis=-1))),den) for k,n in ((2,96),(3,32)))
    L=mp.coeff_bounds()[0]*bound_raw
    radius=inv*e*L;d=chord(mp,x)
    return d+arb(0,float(2*radius)*1.00000001+1.e-25),dict(inverse_lipschitz=float(inv),chart_residual=float(e),world_radius=float(radius),
          exact_label=[[str(k) for k in q] for q in exact_marks],raw_centers=[[str(y) for y in q] for q in x])


def main():
    ctx.prec=128;start=time.monotonic()
    c=json.loads(next(Path('full-dia').rglob('all-initial-pairs-and-two-exact-focal-contact-enclosures.json')).read_text())
    if c['whole_initial_pairs'][-1][3] or not c['selected_contacts_both_clear']:raise ArithmeticError('initial diameter proof')
    D=F(c['initial_diameter_upper']);w=first.driver.World()
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    prior=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
    q=[dom.Map(w,z['controls'],z['labels'],F(t)) for t in (0,1)]
    curves=[marked(m,i,w) for i,m in enumerate(q)];macro=abs(curves[1][0]-curves[0][0])/2
    ends=prior['independent']['sampled_diameter_labels'][-1];q1=[tuple(dom.ff(x) for x in p) for p in ends]
    term=chord(q[1],q1);image=(term-A(D))/2
    if not (macro>A(3*D/10) and image>0):raise ArithmeticError(('no certified threshold',str(macro),str(image)))
    out=dict(initial_diameter_upper=str(D),target_macro_upper=str(3*D/10),
          actual_material_displacement_lower=str(dom.lower(macro,10**9)),terminal_diameter_lower=str(dom.lower(term,10**9)),
          actual_image_hausdorff_modulo_isometry_lower=str(dom.lower(image,10**9)),
          marked_chords=[str(z[0]) for z in curves],material_inverse_proofs=[z[1] for z in curves],seconds=time.monotonic()-start)
    Path('both-directed-terminal-witnesses-on-repaired-torus.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
