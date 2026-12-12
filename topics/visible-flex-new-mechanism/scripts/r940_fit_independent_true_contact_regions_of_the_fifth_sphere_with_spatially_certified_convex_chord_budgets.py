"""Certify spatially local convex weights of the actual initial fifth-sphere fields."""
from fractions import Fraction
from pathlib import Path
import json
import sys

import r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times as hull

import numpy as np
from scipy.sparse import block_diag, csr_matrix

SCALE=1<<24


def octant_rows(center,width):
    # Input coordinates are the exact IEEE dyadics used by the saved construction.
    raw=np.column_stack((center,width));unique,inv=np.unique(raw,axis=0,return_inverse=True)
    pts=[tuple(Fraction(float(x)) for x in v) for v in unique]
    matrix=[]
    for p in pts:
        for tags in range(8):
            box=[(p[k]-p[3],p[k]) if tags&(1<<k) else (p[k],p[k]+p[3]) for k in range(3)]
            values=[]
            for q in pts:
                d2=sum(max(lo-q[k],q[k]-hi,0)**2 for k,(lo,hi) in enumerate(box))
                if d2>=q[3]**2:
                    values.append(0)
                elif d2==0:
                    values.append(SCALE)
                else:
                    b=(1-d2/q[3]**2)**4
                    values.append(-((-SCALE*b.numerator)//b.denominator))
            matrix.append(values)
    # Identical rows of this positive box cover have exactly the same constraint.
    distinct=np.unique(np.array(matrix,dtype=np.int64),axis=0)
    return distinct[:,inv]


def certify(integer_rows,coefficients,limit=Fraction(17,20)):
    maxsum=Fraction(0)
    for c in coefficients:
        if np.min(c)<0:raise ArithmeticError('a true convex chord coefficient was negative')
        numbers=[val.as_integer_ratio() for val in map(float,c)]
        denominator=max(d for _,d in numbers)
        active=np.flatnonzero(c)
        if not len(active):continue
        numerators=np.array([numbers[i][0]*(denominator//numbers[i][1]) for i in active],dtype=object)
        maximum=int(np.max(integer_rows[:,active].astype(object)@numerators))
        exact=Fraction(maximum,denominator*SCALE);maxsum=max(maxsum,exact)
    return maxsum, maxsum<=limit


def temporal_budget(integer_rows,knots):
    one=csr_matrix(integer_rows/SCALE)
    return block_diag([one]*len(knots),format='csr')


def polarized(original,center,width,q,signs,labels):
    # Fixed signed coordinate axes are exactly unit even as IEEE dyadics.
    # Their two nonnegative half-weights add back to the original radial weight.
    target=original(0.,q)[:,0]*np.c_[np.ones((len(q),2)),signs]
    hot=original(0.,hull.sec.canonical(np.asarray(labels)))[:,0]
    proximity=np.min(np.linalg.norm(center[:,None]-hot[None,:],axis=2),axis=1)/width
    ranked=np.argsort(proximity,kind='stable');chosen=[];counts={}
    for i in ranked:
        k=tuple(center[i])
        if counts.get(k,0)>=2:continue
        counts[k]=counts.get(k,0)+1;chosen.append(int(i))
        if len(chosen)>=40:break
    ids=np.asarray(chosen,dtype=int)
    if not len(ids):return center,width,q,signs,np.zeros((len(q),3))
    delta=target[ids]-center[ids];dominant=np.argmax(np.abs(delta),axis=1)
    primary=np.eye(3)[dominant]
    second=np.eye(3)[(dominant+1+np.arange(len(ids))%2)%3]
    indices=np.r_[np.arange(len(q)),ids,ids,ids,ids]
    tilt=np.concatenate((np.zeros((len(q),3)),primary,-primary,second,-second))
    return center[indices],width[indices],q[indices],signs[indices],tilt


def main(path):
    doc=json.loads(Path(path).read_text());rows=octant_rows(doc['centers'],doc['widths'])
    value,ok=certify(rows,np.asarray(doc['controls']));print(rows.shape,str(value),ok)


def returned(orig,report):
    doc=json.loads(Path(report).read_text());centers=np.array(doc['centers']);width=np.array(doc['widths']);targetq=np.array(doc['target_material'])
    signs=np.array(doc['target_sign']);parity=np.c_[np.ones((len(signs),2)),signs];coeff=np.array(doc['controls']);knots=np.array(doc['knots']);targets={}
    materials=None
    if doc.get('material_circle_weights'):
        import r940_fit_material_supported_world_chords_up_to_both_protected_ends_of_the_actual_fifth_sphere as materials
    tilt=np.asarray(doc['weight_linear_axes']) if 'weight_linear_axes' in doc else None
    accepted=[s for s in doc['independent'] if s['rows'] and s['rows'][0]['t']==0. and s['rows'][-1]['t']==1.]
    if len(accepted)!=6:raise ArithmeticError('the six actual complete changing-initial-metric proposals are required')
    best=min(accepted,key=lambda v:hull.score(v['rows']));gain=float(best['gain'])
    def actual(t,p):
        Z=orig(t,p);c=gain*(hull.temporal(t,knots)@coeff);i=np.flatnonzero(c)
        if not len(i):return Z
        if t not in targets:targets[t]=orig(t,targetq)[:,0]*parity
        if materials is None:
            ref=Z if t==0. else orig(0.,p);W=hull.weights(ref,centers[i],width[i],None if tilt is None else tilt[i])
        else:
            W=materials.weights(p,centers[i],width[i])
        return hull.apply(Z,W,targets[t][i],c[i])
    return actual,best


def run(world,first,middle,axis,affine,nonlinear,initial,last,saved,ridge,report,grid,contact,r,folder,merit,local_report=None,paired_report=None,signed_report=None,signed_parent_gain=None,ordinary_report=None,focal_parent=None):
    orig,_=hull.restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,ridge,merit)
    shape,win=returned(orig,report)
    polar=None
    if local_report is not None:
        import r940_separate_the_complete_metric_windows_of_two_independently_moving_fifth_sphere_tangent_frames as polar
        shape,win=returned(shape,local_report)
    material=None
    if paired_report is not None:
        import r940_fit_material_supported_world_chords_up_to_both_protected_ends_of_the_actual_fifth_sphere as material
        shape,win=returned(shape,paired_report)
    # This continuation has a different initial-vs-later feasible cone and
    # therefore requires the exact saved preceding field, including its gains.
    signed_later=signed_report is not None
    if signed_later:
        if material is None or signed_parent_gain is None:
            raise ValueError('signed later sections need the prior material world and its selected gain')
        shape,win=returned(shape,signed_report)
        if win['gain']!=signed_parent_gain:
            raise ValueError('the selected physical parent gain was not recovered')
        print('RESTORED FULL MATERIAL CHORD WORLD FOR SIGNED LATER SECTIONS',win['gain'],Path(signed_report).name,flush=True)
    if ordinary_report is not None:
        if not signed_later:
            raise ValueError('the actual signed quarter step requires its preceding material layer')
        shape, win = returned(shape, ordinary_report)
        if win['gain'] != .25:
            raise ValueError('expected the measured signed quarter step')
        worst = max(win['rows'], key=lambda row: row['ordinary'])
        print('RESTORED SIGNED QUARTER STEP AND ITS TWO ORDINARY FEET',
              win['gain'], worst, flush=True)
    if focal_parent is not None:
        if ordinary_report is None:
            raise ValueError('missing signed quarter parent')
        shape,win=returned(shape,focal_parent)
        if win['gain'] != .125:
            raise ValueError('the independently selected eighth step was not recovered')
        print('RESTORED ACTUAL FOCAL EIGHTH-STEP WORLD',win['gain'],max(x['focal'] for x in win['rows']),flush=True)
        import r940_fit_normal_second_jets_on_the_true_focal_and_two_contact_feet_of_the_fifth_sphere as physical_focal
        return physical_focal.run(shape,win,grid,contact,r,folder)
    return hull.fit_sections(shape,win,grid,contact,r,folder,spatial=sys.modules[__name__],
                             polar=polar,material=material,signed_later=signed_later,
                             separate_feet=ordinary_report is not None)
