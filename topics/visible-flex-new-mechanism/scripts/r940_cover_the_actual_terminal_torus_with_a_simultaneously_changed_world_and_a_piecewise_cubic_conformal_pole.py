"""Cover every material pair on the five new physical slabs with the actual cubic correction to the conformal pole."""
import json
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from flint import arb,ctx

import conformal_weighted_area as conformal
import cover_released_conformal as tube
import registered_world_fourier_correction_on_the_closed_second_torus as saved
from selected_terminal_world_and_pole import ID,ZIP

SOURCE='one_more_actual_terminal_world_and_conformal_pole_with_both_motion_signs_and_marked_classes.json'
COEF='the_last_integer_torus_knots_and_the_independent_additive_conformal_pole_time_coefficients.npz'
OUT='continuous_geometry_at_the_new_physical_terminal_spline_and_its_simultaneously_changed_conformal_pole.json'


def joint_boxes(old_t,old_v,old_d,add_t,add_v,add_d):
    # Decimal conversion would change the time nodes. Every original binary64 clock is here an exact rational.
    old_t=list(map(lambda x:Q(float(x)),old_t));add_t=list(map(lambda x:Q(float(x)),add_t))
    old_v=[[Q(int(x),int(old_d)) for x in z] for z in old_v]
    add_v=[[Q(int(x),int(add_d)) for x in z] for z in add_v]
    def evaluate(t,i,j):
        duration=old_t[i+1]-old_t[i];length=add_t[j+1]-add_t[j]
        a=(t-old_t[i])/duration;u=(t-add_t[j])/length;h=u*u*(3-2*u);hp=6*u*(1-u)/length
        value=[];slope=[]
        for k in range(3):
            delta=add_v[j+1][k]-add_v[j][k];w=old_v[i+1][k]-old_v[i][k]
            value.append(old_v[i][k]+a*w+add_v[j][k]+h*delta)
            slope.append(w/duration+hp*delta)
        return np.array(value,object),np.array(slope,object)
    def boxes(t0,t1,knots,centers,den):
        t0,t1=Q(float(t0)),Q(float(t1))
        if t0<add_t[0] or t1>add_t[-1]:raise ArithmeticError('additive pole time support')
        knots=sorted({t0,t1,*[z for z in old_t+add_t if t0<z<t1]})
        points=[]
        for a,b in zip(knots[:-1],knots[1:]):
            mid=(a+b)/2
            i=next(i for i in range(len(old_t)-1) if old_t[i]<mid<old_t[i+1])
            j=next(i for i in range(len(add_t)-1) if add_t[i]<mid<add_t[i+1])
            # Each subdivision is the exact same cubic represented by its endpoint jets.
            for n in range(4):
                x=a+(b-a)*n/4;y=a+(b-a)*(n+1)/4
                A,D=evaluate(x,i,j);B,E=evaluate(y,i,j)
                points.extend([A,A+(y-x)*D/3,B-(y-x)*E/3,B])
        scale=2**45
        lo=np.array([min(v[k] for v in points)*scale for k in range(3)],object)
        hi=np.array([max(v[k] for v in points)*scale for k in range(3)],object)
        low=np.array([v.numerator//v.denominator for v in lo],np.int64)
        high=np.array([-((-v.numerator)//v.denominator) for v in hi],np.int64)
        if np.max(abs(np.r_[low,high]))>=2**52:raise ArithmeticError('dyadic pole conversion')
        return low,high,conformal.I(low.astype(float)/scale,high.astype(float)/scale)
    return boxes


def main():
    ctx.prec=190;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    m=read('bound_complete_physical_parent.json');rec=read(SOURCE)
    if (m['run']!=ID or m['sha256']!=ZIP or not rec['finished'] or rec['selected']<0 or
        not rec['endpoint']['valid'] or not rec['strict_terminal_improvement']):
        raise ArithmeticError('different accepted terminal world and pole')
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as z:
        K=z['integer_world'].copy();ts=z['clock'].copy()
        mp=dict(knots=z['pole_knots'].copy(),centers=z['pole_centers'].copy(),denominator=int(z['pole_denominator']))
    if saved.fit.digest(K)!=rec['original']:raise ArithmeticError('original certified pole and world')
    with np.load(p/COEF) as z:
        ids=z['indices'].copy();clock=z['clock'].copy();tail=z['accepted_integer_tail'].copy()
        pole=z['accepted_pole_ticks'].copy();den=int(z['pole_denominator'])
    if (not np.array_equal(ids,[327,330,332]) or not np.array_equal(clock,ts[ids]) or
        not np.array_equal(tail[0],K[327]) or np.any(pole[0]) or tail.shape!=K[327:].shape):
        raise ArithmeticError('terminal raw and pole seams')
    K[327:]=tail
    if saved.fit.digest(K)!=rec['raw_world']:raise ArithmeticError('new complete integer world')
    ep=read('a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json')['unchanged_endpoint_proof']
    cap=arb(read('prior_true_initial_cage_for_the_second_torus.json')['raw_cap'])
    if not cap<=arb(ep['raw_diameter']):raise ArithmeticError('initial diameter upper bound')
    conformal.b_slab=joint_boxes(mp['knots'],mp['centers'],mp['denominator'],clock,pole,den)
    original=tube.report
    def report(directory,name,r):
        ok=r['focal_remaining']==0 and r['pair_remaining']==0
        r.update(physical_world=rec['raw_world'],initial_diameter=ep['initial_physical_diameter'],
            additive_pole_ticks=pole.tolist(),pole_denominator=den,full_positions=ids.tolist(),
            proven_original_slabs=327,all_time_thickness_proved=ok,marked_0_terminal=rec['new_terminal_marked_bounds'],
            endpoint=rec['endpoint'],new_initial_comparison=np.asarray(rec['finite'][rec['selected']])[:2].tolist(),
            new_other_frozen_comparison=np.asarray(rec['finite'][rec['selected']])[2:4].tolist())
        original(directory,OUT,r);print('actual simultaneously changed raw spline and conformal pole geometry',r,flush=True)
    tube.actual=lambda:(K[327:],ts[327:],mp,dict(ep,raw_diameter=str(cap)));tube.report=report
    np.savez_compressed(o/'the_complete_integer_torus_and_its_two_combined_pole_clocks.npz',
        integer_world=K,clock=ts,pole_knots=mp['knots'],pole_centers=mp['centers'],pole_denominator=mp['denominator'],
        additive_knots=clock,additive_centers=pole,additive_denominator=den,world_sha=rec['raw_world'])
    tube.main()


if __name__=='__main__':main()
