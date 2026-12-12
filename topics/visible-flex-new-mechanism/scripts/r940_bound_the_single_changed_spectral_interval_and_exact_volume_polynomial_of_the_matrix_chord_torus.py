"""Prove the one fresh spectral interval and measure its complete cubic enclosed-volume difference."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from flint import ctx
from returned_integer_shift_window import NEW_PARAMS
from original_eighth_rectangle_repair import refine
from verified_cardinal_second_differences import verified_second_differences
from recovered_geometric_volume import recover, separation

CHORD='accepted_saved_integer_matrix_chord_world_with_its_own_diameter_and_focal_cover.npz'
REPORT='directed_geometry_of_saved_matrix_chords_with_representable_diameter_arguments.json'
OLD='complete_two_wider_tolerances_of_the_variance_reducing_integer_shift_torus.json'
OUT='single_changed_matrix_chord_spectral_interval_and_exact_volume_difference_polynomial.json'


def main():
    ctx.prec=220
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    old=json.loads((p/OLD).read_text())
    new=json.loads((p/REPORT).read_text())
    if not old['finished'] or old['old_grades']!=[148023539,177924796,27,10] or len(old['negative'])!=1:
        raise ValueError('wrong complete integer-shift donor')
    test=old['tests'][0]
    if not (test['threshold']=='171/512' and test['previous_positive']==325948335 and
            test['revisited']==37 and test['new_positive']==8710 and test['remaining']==0 and test['points']==[]):
        raise ValueError('the original global upper bound has not closed')
    adverse=old['negative'][0].split()
    if [int(adverse[i]) for i in (0,1,2,5)]!=[0,35,65,6]:
        raise ValueError('the original strict adverse directional point moved')
    if not new['finished'] or new['selected']!=9:
        raise ValueError('different actual matrix-chord selection')
    row=next(item for item in new['trials'] if item['candidate']==9)
    if not row['endpoint']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:
        raise ValueError('missing full rolling geometry')
    with np.load(p/NEW_PARAMS,allow_pickle=False) as a,np.load(p/CHORD,allow_pickle=False) as b:
        K=a['controls'];Y=b['controls'];d=int(a['spatial_denominator'])
        if int(b['choice'])!=9 or int(a['choice'])!=2 or hashlib.sha256(K.tobytes()).hexdigest()!=old['sha'] or hashlib.sha256(Y.tobytes()).hexdigest()!=row['sha256'] or str(b['world_sha256'].item())!=row['sha256']:
            raise ValueError('different input controls')
        keys=['clock','spatial_denominator','reference_controls','reference_spatial_denominator','initial_product','log_metric','log_metric_denominator']
        if any(not np.array_equal(a[key],b[key]) for key in keys) or not np.array_equal(Y[1:],K[1:]) or np.array_equal(Y[0],K[0]):
            raise ValueError('the changed interval is not exactly the first one')
        r=b['reference_controls'];rd=int(b['reference_spatial_denominator']);pr=b['initial_product']
        f=b['log_metric'];fd=int(b['log_metric_denominator'])
    radius=F(row['directed_diameter'])/10
    record=dict(finished=False,world=row['sha256'],donor=old['sha'],inherited=434,source_adverse=old['negative'],
                endpoint=row['endpoint'],volume_samples=[],tests=[])
    def save():(o/OUT).write_text(json.dumps(record))
    save()
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    for threshold in [F(171,512),F(345,1024)]:
        Path('revisit-scale-cells.txt').write_text(''.join(f'{i} {j} 0 1 0 1 0 1 0 0 1\n'
                                                          for i in range(97) for j in range(101)))
        (o/'confirmed-central-violations.txt').unlink(missing_ok=True)
        visits,positive,left,violations=refine(o,Y,r,w,c,threshold,d,rd)
        item=dict(threshold=str(threshold),roots=9797,visits=visits,positive=positive,unresolved=left,violations=violations,
                  whole_435=bool(left==0))
        record['tests'].append(item);save()
        print('actual one-edge spectrum plus 434 inherited intervals',item,flush=True)
        if not left:break
    samples=[]
    for t in [F(0),F(1,4),F(1,2)]:
        n,m=t.numerator,t.denominator
        def at(Z):return (m-n)*Z[0]+n*Z[1]
        v1,w1,p1=recover(at(K),m*d);v2,w2,p2=recover(at(Y),m*d)
        if v1*v2<=0:raise ArithmeticError('two embedded movies agreeing at the first terminal knot have opposite volume signs')
        q=(v2-v1)/(1-t);samples.append(q)
        image=separation(v1,v2,w1,w2,radius)
        record['volume_samples'].append(dict(time=str(t),volumes=[str(v1),str(v2)],witness=image,residues=[p1,p2]))
        print('exact unmarked volume and distance on the changed matrix chord',str(t),float(v2-v1),float(F(image['unmarked_hausdorff_lower'])),flush=True)
        save()
    c0=samples[0];c2=8*(samples[0]-2*samples[1]+samples[2]);c1=4*(samples[1]-c0)-c2/4
    critical=[F(0),F(1)]
    if c2 and 0<-c1/(2*c2)<1:critical.append(-c1/(2*c2))
    values=[c0+c1*t+c2*t*t for t in critical]
    record['volume_difference_polynomial']=dict(one_minus_t_factor=True,ascending_coefficients=list(map(str,[c0,c1,c2])),
       minimum=str(min(values)),maximum=str(max(values)),nonzero_on_whole_open_edge=bool(min(values)>0 or max(values)<0))
    record['finished']=True;save()
    print('entire exact signed-volume difference on the first physical chord',record['volume_difference_polynomial'],flush=True)

if __name__=='__main__':
    with verified_second_differences():
        main()
