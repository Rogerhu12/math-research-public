"""Make a different entire reference profile and prove both all-angular transfer bounds on it."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.special import comb

from r940_construct_a_whole_rotating_reference_for_the_frozen_g_before_bending_the_actual_elliptic_cap import exact_perimeter, rotate_proof
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import bfun
from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import I, true_target, dej, exact_inverse
from r940_certify_the_full_point_diameter_and_isotropic_offset_support_of_the_complete_elliptic_target_reference_sphere import main as certify_geometry

def main():
    data=dict(np.load(sys.argv[1]));out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    older=data['radius_controls'];R=exact_perimeter();k,cs,L,z=true_target(data,older,R)
    radius=Q(19,20);rho_max=Q(26,25)+Q(73,20)**2/Q(3,5)
    rf=Q(3,10)+L*(1-k[-7]);a=np.array(k,dtype=float);bs=bfun(a,5);ell=float(L);n=len(older)
    nodes=np.arange(6)/5
    sample=np.array([[comb(5,j)*x**j*(1-x)**(5-j) for j in range(6)] for x in nodes])
    basis=[[],[],[]];tag=[]
    for i in range(5,len(k)-6):
        for j in range(4):
            u=a[i]+(a[i+1]-a[i])*(j+nodes)/4
            for order in range(3):basis[order].extend(np.linalg.solve(sample,bs(u,nu=order))/ell**order)
            tag.extend([i]*6)
    C,V,H=map(np.array,basis);tag=np.array(tag);regular=tag<len(k)-8;nonflat=tag<len(k)-7;rows=[];rhs=[]
    def limit(M,hi,slack=4e-6):
        adjust=np.max(abs(M[:,3:-6]),axis=1)>1e-9
        rows.append(M);rhs.append(np.full(len(M),hi)-slack*adjust)
    guard=.958
    for theta in (np.arange(104)+.5)*2*np.pi/104:
        limit(np.cos(theta)*V[regular]+np.sin(theta)*guard*H[regular],np.cos(np.pi/104))
    delta=ell*(a[-7]-a[-8]);vstart=bs(a[-8],nu=1)/ell
    limq=2/(1+16*guard**2/delta**2)
    rows.extend([vstart[None,:],-vstart[None,:]]);rhs.extend([np.array([-1+.85*limq]),np.array([1-.10*limq])])
    limit(-(12/37)*C/guard+(35/37)*V,-1)
    limit(-C,-.29)
    limit(-float(radius)**2*H+C,float(R.l*(1+radius/rho_max)),slack=1e-5)
    limit(-float(radius)**2*H[nonflat]-C[nonflat],-float(rf),slack=1e-5)
    # The objective preserves the actual previous circumference profile as closely as allowed.
    fixed=np.r_[0:3,n-6:n]
    eq=np.eye(n)[fixed];eqv=np.array([cs[i].mid() for i in fixed])
    crows=np.vstack(rows);crhs=np.concatenate(rhs)
    phi=bs(np.linspace(0.,1.,385));oldC=phi@older
    A=np.vstack([np.c_[crows,np.zeros(len(crows))],np.c_[phi,-np.ones(len(phi))],np.c_[-phi,-np.ones(len(phi))]])
    res=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=np.r_[crhs,oldC,-oldC],A_eq=np.c_[eq,np.zeros(len(eq))],b_eq=eqv,bounds=[(.275,7.)]*n+[(0,None)],method='highs')
    if not res.success:
        print('CONSERVATIVE_ALL_ANGLE_REFERENCE_LP',res.message,flush=True)
        (out/'result.json').write_text(json.dumps(dict(linear_inner_family_feasible=False,message=res.message)))
        return
    data['radius_controls']=res.x[:-1]
    proof=rotate_proof(data,R)
    k,cs,L,z=true_target(data,data['radius_controls'],R)
    v=[5*(y-x)/(L*(k[i+6]-k[i+1])) for i,(x,y) in enumerate(zip(cs,cs[1:]))]
    w=[4*(y-x)/(L*(k[i+6]-k[i+2])) for i,(x,y) in enumerate(zip(v,v[1:]))]
    xs=[Q(i,5) for i in range(6)]
    inv=exact_inverse([[Q(int(comb(5,j)))*q**j*(1-q)**(5-j) for j in range(6)] for q in xs])
    waist=Q(-100);pole=Q(-100)
    for i in range(5,len(k)-6):
        for j in range(8):
            xx=[k[i]+(k[i+1]-k[i])*(j+u)/8 for u in xs]
            cc=[dej(k,cs,q,i) for q in xx];hh=[dej(k[2:-2],w,q,i-2) for q in xx]
            for row in inv:
                c=sum(t*u for t,u in zip(row,cc));h=sum(t*u for t,u in zip(row,hh))
                waist=max(waist,(c-radius*radius*h-R*(1+radius/rho_max)).h)
                if i<len(k)-7:pole=max(pole,(-c-radius*radius*h+rf).h)
    rep=dict(full_reference=proof,true_waist_half_plane_excess=I(waist).bounds()[1],
             polar_half_plane_excess=I(pole).bounds()[1],unchanged_outer_flat_disk_radius=float(rf),
             sup_difference_from_excluded_profile=res.fun)
    print('ALL_ANGLE_ROTATING_REFERENCE',json.dumps(rep),flush=True)
    if waist>0 or pole>0 or not all(proof[k] for k in ['certified_full_meridian','certified_full_angular','interior_strict_speed']):
        raise ArithmeticError('unverified all-angle candidate')
    target=out/'all-angular-compatible-radial-reference-with-the-same-complete-flat-component.npz'
    np.savez_compressed(target,**data)
    sys.argv=[sys.argv[0],str(target),str(out/'full-reference-tube.json')];certify_geometry()
    (out/'result.json').write_text(json.dumps(rep,indent=2))
if __name__=='__main__':main()
