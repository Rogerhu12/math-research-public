"""Fit a fixed target carrying an entire explicit rotational comparison cap."""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.special import comb
from r940_fit_one_curvature_compatible_rotational_metric_and_two_certifiably_invertible_shears_on_the_real_elliptic_sphere import (
    Ellipse, Developed, ShoulderEnd, RadialTarget, bfun, evaluate, fit_initial, physical
)
from r940_screen_the_true_two_ended_gauss_codazzi_flux_and_freeze_a_matched_area_bounded_curvature_target_on_the_elliptic_sphere import (
    I, true_target, dej, exact_inverse
)
from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import fixed_target

def exact_perimeter():
    a=Q(73,20);b=Q(3,5);c=Q(26,25);m=1-(b/a)**2
    scale=1<<180
    def down(n):return n.numerator*scale//n.denominator
    def up(n):return -((-n.numerator*scale)//n.denominator)
    lo=down(m/4);hi=up(m/4);L=lo;H=hi
    for n in range(1,1550):
        factor=m*(2*n-1)*(2*n+1)/(4*(n+1)**2)
        lo=lo*factor.numerator//factor.denominator
        hi=-((-hi*factor.numerator)//factor.denominator)
        L+=lo;H+=hi
    tail=Q(hi,scale)*m/(1-m)
    return I(c+a*(1-Q(H,scale)-tail),c+a*(1-Q(L,scale)))

def rotate_proof(d,R):
    from math import comb as binom
    k,cs,L,_=true_target(d,d['radius_controls'],R)
    r=Q(19,20)
    v=[5*(w-u)/((k[i+6]-k[i+1])*L) for i,(u,w) in enumerate(zip(cs,cs[1:]))]
    h=[4*(w-u)/((k[i+6]-k[i+2])*L) for i,(u,w) in enumerate(zip(v,v[1:]))]
    nodes=[Q(i,5) for i in range(6)]
    inv=exact_inverse([[Q(binom(5,j))*x**j*(1-x)**(5-j) for j in range(6)] for x in nodes])
    def coeff(y):return [sum(a*b for a,b in zip(row,y)) for row in inv]
    def product(a,b):
        return [sum(Q(binom(5,i)*binom(5,j-i),binom(10,j))*a[i]*b[j-i] for i in range(max(0,j-5),min(j,5)+1)) for j in range(11)]
    worst=Q(-100);ang=Q(100);positive=True
    for i in range(5,len(k)-6):
        if i==len(k)-8:
            # Exact evaluation of the only nontrivial clamped polynomial before the open flat span.
            vstart=dej(k[1:-1],v,k[i],i-1)
            delta=L*(k[i+1]-k[i])
            q=1+vstart
            if q.l<=0 or ((1+16*r*r/(delta*delta))*q).h>=2:
                raise ArithmeticError('last nonflat span curvature factor')
        for j in range(5):
            a=k[i]+(k[i+1]-k[i])*j/5;b=a+(k[i+1]-k[i])/5
            xx=[a+(b-a)*q for q in nodes]
            C=coeff([dej(k,cs,q,i) for q in xx])
            V=coeff([dej(k[1:-1],v,q,i-1) for q in xx])
            H=coeff([dej(k[2:-2],h,q,i-2) for q in xx])
            slack=[y+r*r*z-1 for y,z in zip(product(V,V),product(H,H))]
            if i<len(k)-8:
                worst=max(worst,max(q.h for q in slack))
            else:
                worst=max(worst,Q(0))
            ang=min(ang,min((Q(12,37)*C0/r-Q(35,37)*V0-1).l for C0,V0 in zip(C,V)))
            if i<len(k)-8:
                positive &= all(q.l>=-1 and q.h<1 for q in V) and any(q.l>-1 for q in V)
    return dict(curve_soc_excess=float(worst),certified_full_meridian=worst<=0,
                angular_half_plane_margin=float(ang),certified_full_angular=ang>=0,
                interior_strict_speed=bool(positive),true_R=R.bounds(),L=float(L))

def selection(cfg,wd,old,sd,summary,out):
    E=Ellipse(sd['shape']);S=ShoulderEnd(E,Developed(sd['meridian_arclength'],sd['angle'],sd['position_radial_jet']))
    P=wd['base_coefficients'];x=wd['physical_coefficients'];cc=int(wd['radial_count']);mm=int(wd['modes'])
    s=np.unique(np.r_[np.linspace(0,1,93),np.arange(cc+5)/(cc+4)])
    u=np.linspace(0,np.pi/2,65)
    train=physical(E,S,P,x,cc,mm,s,u)
    t,_=fixed_target(old,E);t.b=bfun(t.kt,5)
    d=dict(old);d['flat_final_span']=1
    R=exact_perimeter()
    _,_,_,z=true_target(d,d['radius_controls'],R)
    # Numerically pin the dependent endpoint values at the genuine mathematical junction.
    from scipy.optimize import brentq
    from scipy.special import hyp2f1
    z=brentq(lambda q:q*hyp2f1(.25,.5,1.25,-.12**2*q**4/6)-.08,.08,.081)
    J=(1+.12**2*z**4/6)**.5
    nb=len(old['radius_controls']);idx=np.r_[0:3,nb-6:nb]
    t.eq=np.vstack([t.b(0),t.b(0,nu=1)/t.L,t.b(0,nu=2)/t.L**2,np.eye(nb)[-6:]])
    flatv=[.30+t.L*(1-np.mean(t.kt[i+1:i+6])) for i in range(nb-6,nb)]
    t.eqv=np.r_[E.R*J,E.R*.12**2*z**3/3,E.R*.12**2*z*z*J,flatv]
    hor=np.linspace(0,1,6);mat=np.array([[comb(5,j)*q**j*(1-q)**(5-j) for j in range(6)] for q in hor])
    block=[[],[],[]]
    knots=np.unique(t.kt)
    for a,b in zip(knots[:-1],knots[1:]):
        for sub in range(3):
            foot=a+(b-a)*(sub+hor)/3
            for n in range(3):
                by=np.linalg.solve(mat,t.b(foot,nu=n))/t.L**n
                block[n].extend(by)
    C,V,H=map(np.array,block);r=.95
    polys=[];caps=[]
    def put(a,limit,slack=3.e-6):
        adjustable=np.max(abs(a[:,3:-6]),axis=1)>1e-10
        polys.append(a);caps.append(np.full(len(a),limit)-slack*adjustable)
    # The last nonflat polynomial meets the linear polar annulus to order four.
    # Its v=-1+q h^4 and v_l=-4q h^3/delta permit an exact linear bound on q.
    # An inscribed polygon around (-1,0) on this last span would instead impose
    # |v_l| <= const*(1+v), prohibiting every nontrivial finite-distance join.
    regular=np.arange(len(C))<len(C)-2*3*6
    for theta in (np.arange(104)+.5)*2*np.pi/104:
        put(np.cos(theta)*V[regular]+np.sin(theta)*.975*H[regular],np.cos(np.pi/104))
    delta=t.L*(knots[-2]-knots[-3]);vstart=t.b(knots[-3],nu=1)/t.L
    limq=2/(1+16*.975**2/delta**2)
    polys.extend([vstart[None,:],-vstart[None,:]])
    caps.extend([np.array([-1+.85*limq]),np.array([1-.18*limq])])
    put(-(12/37)*C/.975+(35/37)*V,-1)
    put(-C,-.29)
    # The original independent necessary tests are retained.
    put(-r*r*H+C,r+E.R)
    put(-r*r*H-C,-.30)
    t.ineq=np.vstack(polys);t.cap=np.concatenate(caps)
    area=2*np.pi*t.L*np.array([(t.kt[i+6]-t.kt[i])/6 for i in range(nb)])
    limits=[]
    for sign in (1,-1):
        opt=linprog(sign*area,A_ub=t.ineq,b_ub=t.cap,A_eq=t.eq,b_eq=t.eqv,bounds=(.275,7.),method='highs')
        if not opt.success:raise ValueError('whole generating-curve LP: '+opt.message)
        limits.append(float(opt.x@area))
    wanted=summary['selected_physical_area']
    physical_area=np.clip(wanted,limits[0]+1.e-4,limits[1]-1.e-4)
    t.eq=np.vstack([t.eq,area]);t.eqv=np.r_[t.eqv,physical_area]
    p=old['shear_controls'];km=old['material_knots']
    c,ep=fit_initial(t,*train,km,p)
    d['radius_controls']=c
    proof=rotate_proof(d,R);report=dict(directed_real_rotating_cap=proof,area_interval=limits,selected_area=float(physical_area),original_requested_area=wanted,
            initial_full_three_gram=float(ep),fixed_flat_final_span=[float(knots[-2]),1.],angular_and_meridian_focal_radius=.95)
    print('WHOLE_GENERATING_CURVE_REFERENCE',json.dumps(report),flush=True)
    (out/'exact-rotating-reference-report.json').write_text(json.dumps(report,indent=2))
    np.savez_compressed(out/'frozen-radial-target-with-a-whole-rotating-reference-cap.npz',**d)
    return proof

def main():
    cfg,wd,old,sd,summary,out=sys.argv[1:7]
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    proof=selection(json.loads(Path(cfg).read_text()),np.load(wd),np.load(old),np.load(sd),json.loads(Path(summary).read_text()),out)
    if not all(proof[k] for k in ['certified_full_meridian','certified_full_angular','interior_strict_speed']):
        print('The new target needs sharper whole-curve verification before it is frozen.',flush=True)
        return
    from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import main as move
    R=proof['true_R'];file=out/'perimeter.txt';file.write_text(' '.join(repr(q) for q in R))
    sys.argv=[sys.argv[0],cfg,sd,wd,str(out/'frozen-radial-target-with-a-whole-rotating-reference-cap.npz'),str(out/'new-physical-world'),str(file)]
    move()

if __name__=='__main__':
    main()
