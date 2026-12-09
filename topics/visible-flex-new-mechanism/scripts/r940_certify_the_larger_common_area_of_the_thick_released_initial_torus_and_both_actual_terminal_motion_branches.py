"""Change the actual initial torus, its diameter and its prescribed physical
area. Keep the whole admissible parallel interval for the old thick movie
and certify both endpoint motions with the new initial Gauss map.
"""
from pathlib import Path
from fractions import Fraction as F
import json,subprocess
import numpy as np
from flint import arb,ctx
import spline
from terminal_signed_gauss_energy import CPP,PRE,GAUSS
from true_changed_terminal_and_parallel_motion import ev,qa
from certify_complete_areas_and_material_motion import quadratic

def aq(x):
    a=F(x);return arb(a.numerator)/a.denominator

def main():
    ctx.prec=224;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    dat=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    K=dat['controls'];den=int(dat['denominator'])
    if den<=0 or den&(den-1) or np.abs(K).max()>2**52:raise ArithmeticError('exact input')
    obs=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    g=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    A0=arb(g['initial_area'][0]).union(arb(g['initial_area'][1]))
    labels=obs['exact_material_labels'];alllabels=labels+dat['raw_chord_labels'].tolist()
    base=spline.CPP.split('int main(int argc,char**argv){')[0].replace('constexpr int n=81,m=73;',f'constexpr int n={K.shape[1]},m={K.shape[2]};')
    lib=CPP.replace('namespace full_integrals {','namespace full_integrals {\n'+PRE+GAUSS)
    Path('released-area.cpp').write_text(base+lib)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','released-area.cpp','-o','released-area'],check=True)
    Path('terminal-world-bumps.txt').write_text('0\n');intervals=[];counts=[]
    for ix in (0,-1):
        (K[ix].astype(float)/den).tofile(o/'world-time-spline-sites.bin')
        rr=subprocess.run(['./released-area'],capture_output=True,text=True,check=True)
        v=(o/'terminal-full-physical-gauss-energy-integrals.txt').read_text().split()
        block=[qa(float(v[i])).union(qa(float(v[i+1]))) for i in (0,2)]
        intervals.append(block);counts.append(v[4:])
    (o/'world-time-spline-sites.bin').unlink()
    (o/'terminal-full-physical-gauss-energy-integrals.txt').unlink()
    Araw1,M1=intervals[1];M0=intervals[0][1]
    if not M0>0 or not M1>0:raise ArithmeticError('parameter-normal orientation')
    sA=(A0/Araw1).sqrt();M1*=sA
    G0=[ev(K[0],den,j,[]) for j in labels]
    G1=[ev(K[-1],den,j,[]) for j in alllabels]
    d0=aq(F(57,5000));dm=aq(F(3,5000))
    D=aq(F('2.63241983'))+2*d0;rnew=D/10;old=aq(F('0.263241983'))
    u0=aq(F('0.28620599'));V0=aq(F('0.26339299'))
    target=A0+2*d0*M0;boost=(target/A0).sqrt()
    # k^-1 signs of the old movie are both at least old. h is bounded in
    # absolute value by 1/(2 old) using positivity of signed torus areas.
    C=(rnew/boost).upper()
    if not (u0-d0)/((1+d0/old).sqrt())>C or not old>C:
        raise ArithmeticError('new initial area does not cover the full scale floor')
    if not (old-dm)/((1+dm/old).sqrt())>C:
        raise ArithmeticError('positive tail offset lacks reserve')
    X=np.array([np.asarray(x,object)-d0*np.asarray(no,object) for x,no in G0],object)
    d1=dm;sf=(target/(A0+2*d1*M1)).sqrt()
    Y=np.array([sf*(sA*np.asarray(x,object)-d1*np.asarray(no,object)) for x,no in G1],object)
    def center(P):
        mid=np.array([[qa(float(y.mid())) for y in x] for x in P],object)
        err=[arb(sum((v-u)**2 for v,u in zip(x,xx)).upper()).sqrt() for x,xx in zip(P,mid)]
        return mid,err
    xm,ex=center(X);ym,ey=center(Y);signed=[]
    for w in obs['signed_measures']:
        A,B,Cov=quadratic(xm,ym[:len(X)],w)
        ids=w['labels'];wt=[qa(i) for i in w['weights']]
        err=(sum(v*(ex[i]+ey[i])**2 for i,v in zip(ids,wt))/sum(wt)).sqrt()
        signed.append(((A+B-2*Cov).sqrt()-err)/D)
    chord=ym[-1]-ym[-2];gap=((chord@chord).sqrt()-ey[-1]-ey[-2]-D)/2
    ans=dict(parameter_normal_mean_integrals=[[str(x) for x in z] for z in intervals],integration=counts,
        prescribed_area=str(target),initial_diameter_upper=str(D),initial_reach_lower=str(min(u0-d0,V0+d0)),
        uniform_area_boost=str(boost),required_old_normalized_radius=str(C),terminal_area_scale=str(sf),
        whole_tube_margin_at_terminal_choice=str(((old-dm)*boost/(1+dm/old).sqrt()-rnew).lower()),
        actual_new_signed_motion_over_D=[str(z.lower()) for z in signed],actual_new_unmarked_lower=str(gap.lower()),
        d0='0.0114',d_terminal='0.0006',both_macro=bool(min(signed)>aq(F(3,10)) and gap>0))
    (o/'true_larger_fixed_area_released_initial_torus_and_its_actual_registered_motion.json').write_text(json.dumps(ans))
    print('released-initial-area-and-genuine-motions',ans,flush=True)
if __name__=='__main__':main()
