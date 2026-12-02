"""Validate all angular Galerkin radii, derivative-loss budgets and unprojected tails from the signed corrected M48 rim to the first macro support."""
import argparse,json,math
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from radial_exact_periodic_collar import qr,ex,en,out
from radial_paid_return import read,sha,put,word

def main(a):
    cert=read(a.collar);rr=read(a.ring/'final.json');sm=read(a.shoulder/'dirichlet-001/summary.json')
    assert sha(a.collar)=='894bddeb832cf01338545c3ef770646b0252fce9cdb4993d8c978b0c64caae09'
    assert sha(a.shoulder/'dirichlet-001/summary.json')==cert['summary'] and sha(a.shoulder/'angular-joint.json')==cert['finite_shoulder_joint']
    f=a.ring/rr['field'];g=a.ring/rr['geometry'];assert sha(f)==cert['annulus'] and sha(g)==cert['geometry']
    gm=read(g);assert rr['metric']==cert['metric']==sm['annular_metric']
    with np.load(f) as z:
        R=qr(z['R']);W=qr(z['W']);H=list(map(qr,z['Hphysical']));assert word(z['Hphysical'])==word(sm['imposed_height'])
    m=len(H);assert m==48
    n=list(range(2,2*m+1,2));sigma=Q(3,40);T=Q(7,200);wall=Q(2,25);wt=Q(3,5);vstrip=Q(17,10);gamma=Q(1,200)
    rin=Q(57,200);assert max(Q(u[2]) for u in gm['macro_affine']['windows'])==rin
    assert rin*(1+T+T*T/2)>R and rin>Q(11,10**6) # log(R/rin)<T
    E=1+W*W;A=Q(15,8)*(2*T)**2;dE=2*T*W*W*A
    ai=[-k*h/(R*W) for k,h in zip(n,H,strict=True)]
    pi=[qr(z)/W for z in sm['physical_slope']];pbar=pi[0];pi=pi[1:]
    S0=cert['endpoint_scale'];du=Q(int(cert['slope_holonomy_bracket']['upper']['upper']),int(S0))/W
    assert 0<du<Q(1,10**8)
    alpha=[k*a for k,a in zip(n,ai,strict=True)];beta=[-k*p for k,p in zip(n,pi,strict=True)]
    btheta=[k*b for k,b in zip(n,beta,strict=True)]
    weight=[ex(k*sigma) for k in n]
    def norm(y):return sum(w*abs(z) for w,z in zip(weight,y,strict=True))
    # Each error variable obeys wt*||delta alpha|| + ||delta beta|| + |delta p_mean| <= wall.
    # The inverse derivative on each nonconstant even frequency has norm <= 1/2.
    ell=1+pbar-du-norm([p+E*a for p,a in zip(pi,alpha,strict=True)])-wall*max(1,Q(1,2),E/wt)-dE*norm(alpha)
    assert ell>0
    az=norm(alpha)+wall/wt;bz=norm(beta)+wall
    ma=norm(ai)+wall/(2*wt);mp=abs(pbar)+du+norm(pi)+wall
    B=norm([v-u for v,u in zip(beta,ai,strict=True)])+wall*max(1,1/(2*wt))
    base_diff=norm([v-u for v,u in zip(btheta,alpha,strict=True)]);ath=norm([k*z for k,z in zip(n,alpha,strict=True)])
    C=2*mp+mp*mp+(1+mp)*az+W*W*ma*ma;V=(E*B*B+A*C)/ell
    ps_b=2*E*B/ell;ps_a=(A*(1+mp)+E*V)/ell
    speed=max(ps_a/wt,wt+ps_b)
    rem_a=base_diff+wall/wt+A*az
    rem_b=ps_b*(base_diff+wall/wt)+(A*((2+2*mp+az)*bz+2*W*W*ma*az)+V*bz)/ell+ps_a*ath
    rate=wt*rem_a+rem_b+V
    band=sigma-vstrip*T;small=band-2*gamma
    assert speed<vstrip and T*rate<wall and small>0
    D=1-W*W*(ma*ma+(1+mp)**2);turn=1/E-W*W*(1+mp)*az/(1-W*W*ma*ma)
    assert D>Q(99,100) and turn>Q(98,100)
    SM=1+mp+E*az;NM=E*B*B+A*C;DR=SM*V+NM
    min_vertical=Q(995,1000);assert D>min_vertical**2
    # In an orthonormal g-frame the shape form is the covariant height Hessian divided by the vertical normal component.
    curvature=W/(rin*min_vertical)*max(V+A*(1+mp)+B,B+SM)
    assert curvature<Q(54,100)
    # A common norm for differences of two states. Reserve two analytic gaps for differentiated truncation errors.
    la=1/(2*wt);lp=Q(1);lal=1/wt;lbe=Q(1);lB=max(lbe,la);lS=max(1,Q(1,2),E/wt);linv=lS/ell**2
    lC=(2+2*mp+az)*lp+(1+mp)*lal+2*W*W*ma*la
    lF=(2*E*B*lB+A*lC)/ell+NM*linv
    lca=(A*lp+E*lF)/ell+(A*(1+mp)+E*V)*linv
    lcb=2*E*lB/ell+2*E*B*linv
    K0=(A*(2+2*mp+az)+V)*bz+2*A*W*W*ma*az
    l0=(A*(2*lp+lal)+lF)*bz+(A*(2+2*mp+az)+V)*lbe+2*A*W*W*(ma*lal+az*la)
    ll=lcb*az+ps_b*lal+l0/ell+K0*linv
    lipschitz=1+A+lF+ll+(lca*az+lcb*bz)/(2*gamma)
    # exp(t) <= (1-t/n)^(-n) with dyadic outward rounding, then integrate a constant inhomogeneity.
    earg=T*lipschitz;dim=4096;assert earg<dim
    rate_bound=(1-earg/dim)**(-dim)
    logpower=rate_bound.numerator.bit_length()-rate_bound.denominator.bit_length()+1
    assert rate_bound<2**logpower
    cauchy_factor=T*2**logpower*(DR/ell)*(1+1/gamma)
    # The recurrence for projected inversion and its full defect use true circle moments, no sampled alias.
    report=dict(source=sha(Path(__file__)),R206=sha(a.collar),field=sha(f),metric=rr['metric'],shoulder_summary=cert['summary'],
                exact_R=en(R),inner_radius=en(rin),exact_W=en(W),geometric_radial_width=en(R-rin),log_width_upper=en(T),
                initial_angle_band=en(sigma),error_wall=en(wall),alpha_weight=en(wt),loss_speed=en(vstrip),true_A_upper=en(A),true_E_variation=en(dE),
                reciprocal_margin=en(ell),norm_a=en(ma),norm_p=en(mp),norm_alpha=en(az),norm_beta=en(bz),norm_beta_minus_a=en(B),
                norm_beta0_theta_minus_alpha0=en(base_diff),norm_alpha0_theta=en(ath),finite_velocity_norm=en(V),alpha_principal=en(ps_a),
                beta_principal=en(ps_b),required_strip_speed=en(speed),lower_order_rate=en(rate),whole_time_increment=en(T*rate),
                final_angle_band=en(band),proof_gap=en(gamma),convergence_angle_band=en(small),real_D_lower=en(D),turning_numerator_lower=en(turn),
                full_residual_weighted_upper=en(DR),tail_velocity_factor=en(DR/ell),tail_differentiated_factor=en(DR/(ell*gamma)),
                vertical_normal_lower=en(min_vertical),all_principal_curvatures_upper=en(curvature),difference_Lipschitz=en(lipschitz),Gronwall_power_of_two=logpower,angular_Cauchy_factor=en(cauchy_factor),
                endpoint_scale=str(10**30))
    put(a.out,report)
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('collar','shoulder','ring','out'):p.add_argument('--'+name,type=Path,required=True)
    main(p.parse_args())
