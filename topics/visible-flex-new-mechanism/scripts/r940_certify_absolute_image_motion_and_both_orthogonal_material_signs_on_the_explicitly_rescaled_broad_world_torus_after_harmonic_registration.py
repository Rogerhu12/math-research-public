"""Certify unconditional motion for the prescribed raw time scales, including
the harmonic inverse and the actual broad physical perturbation at the end."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from actual_bowl_terminal_rolling_motion import World,cross,unit
from registered_period_return import patches,chart,lift_inverse
from directed_terminal_point import J,a,spline,dot
from certify_full_marked_world_positions import inverse,motion
from independent_registered_wide_torus import Wide
from canonical_joint_normal import report


class Broad:
    def __init__(self,old,z,t):
        self.old=old
        C=z['control'][0 if t==0 else -1];nb=len(z['broad_centers'])
        centers=np.vstack((z['broad_centers'],z['contact_centers']))
        self.bank=[];j=0
        for i,q in enumerate(centers):
            hs=(.45,.91) if i<nb else (.19,.19,.19)
            if not np.any(C[j:j+len(hs)]):j+=len(hs);continue
            jets=[old.actual([J(p,int(d==k)) for k,p in enumerate(q)]) for d in (0,1)]
            A=[p.x for p in jets[0]];T=np.array([[p.d for p in row] for row in jets],dtype=object)
            N=unit(cross(*T));E=unit(T[0]);V=cross(N,E);E2=[(x+y)/a(2).sqrt() for x,y in zip(E,V)]
            dirs=(None,None) if i<nb else (E,V,E2)
            for h,e,c in zip(hs,dirs,C[j:j+len(hs)]):
                if c:self.bank.append((A,N,e,a(h),a(c)))
            j+=len(hs)
        if j!=len(C):raise ArithmeticError('physical coefficient layout')
    def actual(self,q):
        X=self.old.actual(q);Y=list(X)
        for A,N,E,h,c in self.bank:
            d=[x-v for x,v in zip(X,A)];k=J(1)-dot(d,d)/(h*h)
            if k.x<=0:continue
            if not k.x>0:raise ArithmeticError('physical support seam')
            v=k*k*k*k*c
            if E is not None:
                e=dot(d,E);v=v*e*e/2
            Y=[u+v*n for u,n in zip(Y,N)]
        return Y

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=208
    local=np.load(p/'localized_quadratic_world_patches_after_the_full_period_and_area_return.npz')
    returned=np.load(p/'initial_diameter_preserving_period_return_with_focal_recovery_and_new_feet.npz')
    z=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
    sim=np.load(p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz')
    charts=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
    info=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())
    if sim['scale'][0]!=1 or min(sim['scale'])<=0 or np.any(z['control'][0]):raise ArithmeticError('initial identity or positive scales')
    den=int(charts['control_denominator']);end=[];wide=Wide(p);ch=None
    for t,j in ((0,0),(1,-1)):
        ids=np.flatnonzero(returned['tref']==t)
        if len(ids)!=1 or not np.array_equal(z['affine'][j],returned['affine'][ids[0]]):raise ArithmeticError('changed endpoint affinity')
        old=World(p,t,wide,returned,local);world=Broad(old,z,t);sc=a(sim['scale'][j])
        integer=charts['integer_periodic_quintic_controls'][j]
        if den!=2**32 or np.max(abs(integer))>=2**52:raise ArithmeticError('exact material dyadics')
        C=integer.astype(float)/den;P=patches(C)/14400;offs=charts['translations'][j];labels=charts['anchors']
        lift=lambda x:[vi+di for vi,di in zip(x,spline(x,C))]
        q=lift_inverse(labels+offs,P)[0]
        pre=q+np.rint(labels+offs-chart(q,P)[0]);Y=[]
        for i,(target,est) in enumerate(zip(labels,pre)):
            raw=inverse(lift,[a(h)+a(b) for h,b in zip(target,offs)],est,'broad marked harmonic inverse '+str(i))
            sq=[J(x.x-int(np.floor(float(x.x.mid())))) for x in raw]
            Y.append([v.x*sc for v in world.actual(sq)])
        end.append(Y)
        if t:
            W=[[v.x*sc for v in world.actual([J(x) for x in q])] for q in sim['terminal_raw_chord_pair']]
            ch=sum((v-x)**2 for v,x in zip(*W)).sqrt()
    cap=arb(2634433801231)/10**12
    signed=[(motion(*end,rec)/cap).lower() for rec in info['measures']]
    lip_b=arb(8)/arb(7).sqrt()*(arb(6)/7)**3
    sub=2*len(z['broad_centers']);h=list(map(a,[.45,.91]*len(z['broad_centers'])))
    L=max(lip_b*sum(abs(a(c))/r for c,r in zip(row[:sub],h))+arb(3)/8*a(.19)*sum(abs(a(c)) for c in row[sub:]) for row in z['control'])
    result=dict(terminal_exact_scale=str(a(sim['scale'][-1])),common_scale=str(a(sim['common_scale'].item())),
        signed_registered_lower=[str(v) for v in signed],unmarked_absolute_lower=str(((ch-cap)/2).lower()),
        unscaled_initial_diameter_upper=str(cap),terminal_chord_lower=str(ch.lower()),
        motion_pass=bool(all(v>arb(3)/10 for v in signed) and ch>cap),
        entire_additional_ambient_lipschitz_upper=str(L.upper()),positive_ambient_diffeomorphism_certified=bool(L<1))
    report(o,'unconditional-signed-registered-displacements-on-the-explicitly-rescaled-broad-world-torus.json',result)
    print('unconditional explicitly rescaled broad world motion',result,flush=True)
if __name__=='__main__':main()
