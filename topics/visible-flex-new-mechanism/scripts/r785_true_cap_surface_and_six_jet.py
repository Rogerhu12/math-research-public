"""Exact integral surface of the certified projected height on every collar beyond its actual accepted cut."""
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans
from r785_true_all_angle_darboux_force import top,force_terms


def tops(*x):return top(*x)


def develop(port):
    if not port.get('accepted'):return dict(available=False,reason='Projected cap not yet certified.')
    s,K=port['side'],port['K'];L=I(*port['cell_L']);M=I(*port['actual_absolute_weighted_ball'])
    z=force_terms(s,K,L,M);rho,W,J,ell=z['rho'],z['W'],z['J'],z['ell'];lo=z['lo'];wid=rho*L
    f=J*M*L**10;p=z['cp']*M*L**9;pr=ell*z['cu']*M*L**7+64*z['A']*ell*M*M*L**11/W
    ww=8*L**3;wp=8*ell*L
    # Weighted Wiener algebra sum(1+|j|+j^2/2)|x_j|. Differentiated f,p,pr retain only K modes.
    S=1+K+I(K*K)/2;P=S*p;Pr=S*pr;Fp=S*K*f
    a=2*ww*P+P*P;g=a+2*(Fp/lo)**2
    if max(a.hi,g.hi)>=1:return dict(available=False,reason='An actual analytic square-root or reciprocal is singular.',
                                       speed_loss=a.bounds(),normal_loss=g.bounds())
    sqrt=lambda t:monotone_trans(t,'sqrt')
    da=a/(1+sqrt(1-a))
    Bvel=2*Fp*(wp+Pr+64*ell*L**4*P)/(lo*(1-a)*sqrt(1-g))
    dangle=wid*Bvel;ex=monotone_trans(dangle,'exp')
    # Using dangle*exp(dangle) avoids losing a tiny positive difference to the exponential's absolute rounding.
    speed=I(5)/2*(dangle*ex+ex*da)
    accel=I(5)/2*ex*((ww*Pr+P*wp+P*Pr)/sqrt(1-a)+(1+da)*Bvel)
    dev=[wid*speed+f,speed+p,(wid*speed+K*f)/lo,accel+pr,
         (speed+K*p)/lo,(2*wid*speed+K*K*f)/lo**2]
    return dict(available=True,side=s,n=port['n'],physical_external_frame='same true rigid cap',
        true_radial_width=wid.bounds(),actual_angle_development_bound=dangle.bounds(),height=f.bounds(),
        physical_radial_development_velocity_error=speed.bounds(),physical_radial_development_acceleration=accel.bounds(),
        deviation_from_axis_in_F_Fr_Fphi_over_r_Frr_Frphi_over_r_Fphiphi_over_r2=[q.bounds() for q in dev],
        true_cap_all_six_C2_traces=True,unprojected_Darboux_remainder=port['full_undiscarded_darboux_operator_upper'],
        all_angular_isometry=None)
