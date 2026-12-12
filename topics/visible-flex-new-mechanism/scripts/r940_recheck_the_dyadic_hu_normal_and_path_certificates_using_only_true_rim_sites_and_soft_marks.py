"""Recheck the real Hu normal and short-path witnesses without using a surrogate equatorial coordinate."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

import r940_test_the_actual_dyadic_macro_marks_of_the_double_hu_cap_against_every_short_chord_path_on_both_closed_endpoints as original


def run(parent,out):
    p=next(Path(parent).rglob('exact-endpoint-hu-pairs-and-the-two-rational-rigid-motion-matrices.json'))
    old=next(Path(parent).rglob('both-endpoint-short-chord-paths-between-the-literal-opposed-hu-marks.json'))
    doc=json.loads(p.read_text());witness=json.loads(old.read_text())
    soft=len(doc['patches']);n=soft+64
    hard=[original.literal.hard_point(j) for j in range(64)]
    surfaces=[[tuple(Q(v,doc['denominator']) for v in b[key]) for b in doc['patches']] for key in ('p','q')]
    res=dict(former_integer_labels=n*2,soft_labels=soft,exact_rim_labels=32,formerly_surrogate_equatorial_labels=32,endpoints=[])
    for points,old_gate in zip(surfaces,witness['normal_necessity']):
        pts=points+hard;whole=pts+[tuple(-v for v in z) for z in pts]
        cert=[];valid=[];radial_bounds=[]
        for b in old_gate['upper_limits_for_any_reach']:
            i=b['material'];jj=b['neighbors'];bad=[j for j in [i,*jj] if j%n>=soft+32]
            if not bad:valid.append(Q(b['any_compatible_reach_at_most']))
            radial=None
            if bad:
                eta=Q(1295,10**6)+original.EPS
                losses=[]
                for k in jj:
                    e=eta*((i%n>=soft+32)+(k%n>=soft+32))
                    e+=original.EPS*((soft<=i%n<soft+32)+(soft<=k%n<soft+32))
                    delta=[a-b for a,b in zip(whole[i],whole[k])]
                    ell=original.sqrt_ticks(sum(v*v for v in delta))[0]
                    if ell<=e:break
                    losses.append(2*original.R*e/(ell*(ell-e)))
                if len(losses)==len(jj):
                    margin=Q(b['polar_inradius_lower'])-max(losses)
                    if margin>0:radial=original.R/margin
            else:radial=Q(b['any_compatible_reach_at_most'])
            if radial is not None:radial_bounds.append(radial)
            cert.append(dict(material=i,neighbors=jj,surrogate_equator_used=bad,
                             original_upper=b['any_compatible_reach_at_most'],true_radial_box_upper=str(radial) if radial is not None else None))
        restricted=original.supporting_normal_gate(points+hard[:32],soft)
        upper=[Q(p['any_compatible_reach_at_most']) for p in restricted['upper_limits_for_any_reach']]
        bound=min(valid+upper) if valid or upper else None
        ms=[sum(q*q for q in x) for x in points];j=min(range(len(ms)),key=ms.__getitem__)
        squared=ms[j];r=Q(27,100);ro=Q(1351295,10**6);ae=Q(135,100)
        # Actual opposite equatorial radii are >=ae. Only this monotone
        # squared-radius inequality is used in the unmarked lower bound.
        dist=max(Q(0),min(r/2,(r*r+ae*ae-ro*ro-squared)/(2*(r+ro))))
        center_bound=original.sqrt_ticks(squared)[1]
        res['endpoints'].append(dict(old_records=cert,strictly_real_rim_and_soft_only=restricted,
                                  genuine_upper=str(bound) if bound else None,
                                  with_static_equator_radial_enclosures=str(min(upper+radial_bounds)) if upper or radial_bounds else None,
                                  smallest_radius_soft_mark=j,smallest_soft_radius_squared=str(squared),
                                  symmetric_reach_at_most=str(center_bound),unmarked_shell_bound=str(dist)))
    worst=witness['history'][0]['worst']
    path=worst['materials'];literal_path=all(i%n<soft+32 for i in path)
    if not literal_path:raise ArithmeticError('the cited decisive path uses a virtual point')
    res['initial_to_terminal_contradiction']=dict(actual_materials=path,comparison_margin=worst['margin'],
                                                 movement=witness['compulsory_change_of_at_least_one_mark'])
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    (out/'hu-opposed-sphere-short-path-and-normal-bounds-from-only-true-soft-and-rim-coordinates.json').write_text(json.dumps(res,separators=(',',':')))
    for endpoint in res['endpoints']:
        print('LITERAL HU SOFT AND RIM MARKS WITHOUT ANY SURROGATE EQUATOR',
              endpoint['genuine_upper'],[(t['material'],len(t['surrogate_equator_used'])) for t in endpoint['old_records']],
              len(endpoint['strictly_real_rim_and_soft_only']['certificates']),endpoint['smallest_radius_soft_mark'],
              endpoint['symmetric_reach_at_most'],endpoint['unmarked_shell_bound'],endpoint['with_static_equator_radial_enclosures'],flush=True)
    print('SOFT-ONLY CENTRAL HU PATH',res['initial_to_terminal_contradiction'],flush=True)
    return res


if __name__=='__main__':
    run(sys.argv[1],sys.argv[2])
