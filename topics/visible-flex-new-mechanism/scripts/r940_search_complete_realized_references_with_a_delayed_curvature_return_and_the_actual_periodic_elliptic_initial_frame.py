"""Choose complete radial targets using the actual full angular development after a negative return."""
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

from r940_develop_the_fourth_fixed_radial_metric_forward_from_its_actual_saved_elliptic_shoulder_over_the_full_angular_circle import continuation

def family(data, wide_angular_until=0.):
    older=data['radius_controls'];R=exact_perimeter();k,cs,L,z=true_target(data,older,R)
    radius=Q(19,20);rho_max=Q(26,25)+Q(73,20)**2/Q(3,5)
    rf=Q(3,10)+L*(1-k[-7]);a=np.array(k,dtype=float);bs=bfun(a,5);ell=float(L);n=len(older)
    nodes=np.arange(6)/5
    sample=np.array([[comb(5,j)*x**j*(1-x)**(5-j) for j in range(6)] for x in nodes])
    basis=[[],[],[]];tag=[];subend=[];substart=[]
    for i in range(5,len(k)-6):
        for j in range(4):
            u=a[i]+(a[i+1]-a[i])*(j+nodes)/4
            for order in range(3):basis[order].extend(np.linalg.solve(sample,bs(u,nu=order))/ell**order)
            tag.extend([i]*6);subend.extend([u[-1]]*6);substart.extend([u[0]]*6)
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
    inside=np.array(subend)<=wide_angular_until
    if np.any(inside):limit(-C[inside],-guard)
    limit((-(12/37)*C/guard+(35/37)*V)[~inside],-1)
    limit(-C,-.29)
    limit(-float(radius)**2*H+C,float(R.l*(1+radius/rho_max)),slack=1e-5)
    limit(-float(radius)**2*H[nonflat]-C[nonflat],-float(rf),slack=1e-5)
    eqfixed=np.r_[0:3,n-6:n]
    eqv=np.array([cs[i].mid() for i in eqfixed])
    return dict(C=C,H=H,left=np.array(substart),right=np.array(subend),rows=rows,rhs=rhs,bs=bs,
                older=older,n=n,eqfixed=eqfixed,eqv=eqv)

def pick(setup,stop,magnitude):
    C,H,left,right=(setup[k] for k in ('C','H','left','right'))
    # Impose an actual negative Gaussian curvature over whole polynomial subcells.
    # The first subcell preserves the exact old shoulder curvature and is constrained only by sign.
    mask=right<=stop+1e-10
    plateau=mask&(left>=.025-1e-10)
    rows=setup['rows']+[-H[mask],magnitude*C[plateau]-H[plateau]]
    rhs=setup['rhs']+[np.zeros(mask.sum()),np.zeros(plateau.sum())]
    n=setup['n'];eq=np.eye(n)[setup['eqfixed']];eqv=setup['eqv']
    bs=setup['bs'];older=setup['older']
    crows=np.vstack(rows);crhs=np.concatenate(rhs)
    phi=bs(np.linspace(0,1,385));oldC=phi@older
    A=np.vstack([np.c_[crows,np.zeros(len(crows))],np.c_[phi,-np.ones(len(phi))],np.c_[-phi,-np.ones(len(phi))]])
    return linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=np.r_[crhs,oldC,-oldC],A_eq=np.c_[eq,np.zeros(len(eq))],b_eq=eqv,
                   bounds=[(.275,7.)]*n+[(0,None)],method='highs')

def prove(data,R,round_verifier=rotate_proof):
    radius=Q(19,20);rho_max=Q(26,25)+Q(73,20)**2/Q(3,5)
    k,cs,L,z=true_target(data,data['radius_controls'],R)
    rf=Q(3,10)+L*(1-k[-7])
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
    proof=round_verifier(data,R)
    if waist>0 or pole>0 or not all(proof[k] for k in ['certified_full_meridian','certified_full_angular','interior_strict_speed']):
        raise ArithmeticError('one of the exact whole-reference constraints failed')
    return dict(waist=I(waist).bounds()[1],polar=I(pole).bounds()[1],round=proof)

def main():
    old=dict(np.load(sys.argv[1]));sd=np.load(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    params=family(old);R=exact_perimeter();results=[];best=None
    for stop in (.025,.05,.075,.10,.125,.15,.175,.20):
        for magnitude in ((.011,.028) if stop>=.075 else (.011,)):
            fit=pick(params,stop,magnitude)
            row=dict(prescribed_interval=stop,interior_negative_magnitude=magnitude,feasible=bool(fit.success))
            if fit.success:
                d=old.copy();d['radius_controls']=fit.x[:-1]
                shot,history,states,th=continuation(sd,d,128)
                row.update(profile_change=fit.fun,shot=shot)
                if best is None or shot['reached_free_coordinate']>best[0]:best=(shot['reached_free_coordinate'],d,row.copy())
            results.append(row)
            print('DELAYED_COMPLETE_ELLIPTIC_REFERENCE',json.dumps(row),flush=True)
    if best is not None:
        _,d,row=best
        row['profiles_proof']=prove(d,R)
        for n in (256,512):
            shot,history,states,th=continuation(sd,d,n);row['development_'+str(n)]=shot
            np.savez_compressed(out/('new-cauchy-development-%s.npz'%n),checkpoints=history,periodic_states=states,material_angle=th)
        path=out/'complete-new-reference-selected-with-its-true-periodic-entrance.npz';np.savez_compressed(path,**d)
        sys.argv=[sys.argv[0],str(path),str(out/'whole-reference-support-and-diameter.json')];certify_geometry()
        print('BEST_COMPLETE_PROFILE_WITH_ITS_TRUE_FRAME',json.dumps(row),flush=True)
        (out/'actual-selected-reference.json').write_text(json.dumps(row,indent=2))
    (out/'full-bank-results.json').write_text(json.dumps(results,indent=2))
if __name__=='__main__':main()
