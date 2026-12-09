"""Evaluate the physical marks and the full admissible area-similarity
interval of the selected nonlinear two-period return. All defining
affine coefficients come from the output, not a displayed matrix.
"""
from pathlib import Path
from fractions import Fraction as F
import json,numpy as np
from flint import arb,arb_mat,ctx
from true_changed_terminal_and_parallel_motion import ev,qa
from certify_complete_areas_and_material_motion import quadratic
def frac(x):
    q=F(x);return arb(q.numerator)/q.denominator
def vecnorm(x):return sum(z**2 for z in x).sqrt()
def main():
    ctx.prec=224;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    aa=np.load(p/'five_actual_world_sections_per_segment_with_a_positive_material_dependent_denominator.npz')
    data=np.load(p/'period_shooting_and_geometry_on_the_released_torus.npz')
    report=json.loads((p/'true_larger_fixed_area_released_initial_torus_and_its_actual_registered_motion.json').read_text())
    area=json.loads((p/'accurate_real_area_and_certified_surviving_focal_and_ball_ratios_on_actual_positive_pairs.json').read_text())
    wf=json.loads((p/'globally-bounded-initial-and-terminal-areas-of-the-direct-cartesian-torus.json').read_text())
    A=arb(area['initial_area'][0]).union(arb(area['initial_area'][1]))
    S=(A/arb(report['parameter_normal_mean_integrals'][1][0])).sqrt()
    M=S*arb(report['parameter_normal_mean_integrals'][1][1]);Astar=arb(report['prescribed_area'])
    C=data['controls'];cc=[qa(z) for z in C[-1]];a,b,c,d,e=cc[:5]
    q2=arb(2).sqrt();q6=arb(6).sqrt()
    P=arb_mat([[a/q2+b/q6,c/q2,d/q2],[c/q2,-a/q2+b/q6,e/q2],[d/q2,e/q2,-2*b/q6]])
    L=P.exp();matrix=np.array([[L[i,j] for j in range(3)] for i in range(3)],object)
    rad=vecnorm(cc[:5]);de=cc[5];s0=(Astar/(A+2*de*M)).sqrt()
    # Traceless real symmetric P has spectral radius <=sqrt(2/3)||P||_F.
    sr=arb(2).sqrt()/arb(3).sqrt()*rad
    slo=(s0*(-sr/2).exp()).lower();shi=(s0*(sr/2).exp()).upper()
    dd=frac(F('0.0114'));D=arb('2.65521983')
    idx=wf['exact_material_labels'];K=aa['controls'];den=int(aa['denominator'])
    G0=[ev(K[0],den,i,[]) for i in idx]
    G1=[ev(K[-1],den,i,[]) for i in idx+aa['raw_chord_labels'].tolist()]
    X=np.array([np.asarray(x,object)-dd*np.asarray(n,object) for x,n in G0])
    Y=np.array([matrix@(S*np.asarray(x,object)-de*np.asarray(n,object)) for x,n in G1])
    def centers(B):
        mid=np.array([[qa(float(x.mid())) for x in v] for v in B],object)
        err=[arb(sum((a-b)**2 for a,b in zip(t,u)).upper()).sqrt() for t,u in zip(B,mid)]
        return mid,err
    xm,ex=centers(X);ym,ey=centers(Y);out=[]
    for wr in wf['signed_measures']:
        A0,B0,C0=quadratic(xm,ym[:len(X)],wr);ids=wr['labels'];w=[qa(v) for v in wr['weights']]
        err=(sum(v*(ex[j]+shi*ey[j])**2 for v,j in zip(w,ids))/sum(w)).sqrt()
        if slo*B0>C0:v=A0+slo*slo*B0-2*slo*C0
        elif shi*B0<C0:v=A0+shi*shi*B0-2*shi*C0
        else:v=A0-C0**2/B0
        out.append(((v.sqrt()-err)/D).lower())
    g=((vecnorm(ym[-1]-ym[-2])-ey[-1]-ey[-2])*slo-D)/2
    # PCHIP values are between the neighboring tabulated endpoint values
    # coordinate by coordinate. The old two-sided r applies at every u.
    cap=max(vecnorm([max(abs(qa(r0[j])),abs(qa(r1[j]))) for j in range(5)]).upper() for r0,r1 in zip(C[:-1],C[1:]))
    maximum=max(max(abs(qa(float(z))) for z in C[:,5]),dd)
    old=arb('0.263241983')
    conservative=(Astar/A).sqrt()*(old-maximum)/(1+maximum/old).sqrt()*(-arb('3.5')*cap).exp()
    z=dict(actual_end_offset=str(de),matrix_spectral_bound=str(sr.upper()),scale_window=[str(slo),str(shi)],
        signed_over_D=[str(x) for x in out],absolute_gap=str(g.lower()),all_time_affine_Frobenius=str(cap),
        all_time_embedding_reach_lower=str(conservative.lower()),both_motion=bool(min(out)>arb('.3') and g>0))
    (o/'period_return_directed_terminal_motion_and_embedding.json').write_text(json.dumps(z))
    print('actual-shot-terminal-certificates',z,flush=True)
if __name__=='__main__':main()
