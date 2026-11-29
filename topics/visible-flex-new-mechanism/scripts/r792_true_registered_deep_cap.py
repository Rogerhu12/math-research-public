"""Whole radial/angular bounds on the one physical arclength-registered cap, including both shell clearances."""
from r734_true_dyadic_tail import I,ONE,ZERO,B,L0,monotone_trans
from r772_paid_true_ray import into_interval,RATIOS
from r785_continuous_cap_and_bridge_bounds import geometric,as_bound
from r785_true_cap_surface_and_six_jet import tops
from r785_saved_bridge_rows import LEFT,native_address
from fractions import Fraction
from math import factorial
import numpy as np


def registration_bound(lo,hi,w,wp,Z,dev,mixed,origin):
    pos,er,et,err,ert,ett=dev
    hr=ert+et/lo;hrr=mixed/lo+2*hr/lo;hp=hi*ett;z=2*et+et**2
    if z.hi>=I('.25').lo:return dict(available=False,reason='Whole-sector speed remainder too wide',squared_speed_loss=z.bounds())
    zr=2*(1+et)*hr;zrr=2*(hr**2+(1+et)*hrr);zp=2*(et*(1+hp)+hp)
    d=z/(1-z);l=1-d;u=1+d;qr=zr/(1-z)**2;qrr=zrr/(1-z)**2+2*zr**2/(1-z)**3;qp=zp/(1-z)**2
    h=1/l;dh=d/l;h1=qr/l**2;h2=2*qr**2/l**3+qrr/l**2
    jd=2*d/l;jl=l/u;jr=qr*h+u*h1;jrr=qrr*h+2*qr*h1+u*h2;jp=qp*h
    beta=7*jr/jl;betap=(jr+beta*jp)/jl;betar=(7*jrr+beta*jr)/jl
    A=hi+Z+2*origin+pos;m=1+w*w/2
    gp=hi*(1+et);grp=1+hi*ert;gpp=hi+hi**2*ett
    e0=h*pos+dh*(hi+Z+2*origin)
    ea=dh*m+h*er+h1*A+beta*h*gp
    d1=(dh+jd)/jl;d2=(dh+jd*(2+jd))/jl**2
    eb=d1+h*et/jl
    eaa=h*err+dh*wp+2*h1*(m+er)+h2*A+2*beta*(h*grp+h1*gp)+beta**2*h*gpp+(betar+beta*betap)*h*gp
    eab=d1/lo+h*ert/jl+(h1*gp+h*(betap*gp+beta*gpp))/(lo*jl)
    ebb=d2/lo+h*ett/jl**2+h*jp*gp/(lo**2*jl**3)
    out=geometric(lo,w,wp,[e0,ea,eb,eaa,eab,ebb])
    out.update(sqrt_squared_speed_loss=z.bounds(),angular_speed_lower=l.bounds(),covers_exact_sqrt_and_all_partial_sums=True)
    return out


def seam_discrepancy(donor,shell,side,amplitudes,data):
    """Actual native three-jet minus its one literal finest-grid endpoint, in the original shell frame."""
    rho=RATIOS[side];a=LEFT;r=rho*(Fraction(11,50)-side*a);q=into_interval
    ix=np.flatnonzero(data['r']==float(r))
    if len(ix)!=1:raise ValueError('No unique literal attachment circle.')
    c=data['raw'][:,ix[0]];n=c.shape[1]
    g=[[[ZERO for _ in range(3)] for _ in range(n)] for _ in range(3)]
    g[0][1][0]=g[0][2][1]=q(r);g[1][1][0]=g[1][2][1]=ONE
    z=2*q(rho)*q(a)**4;g[0][0][2]=I(z.hi.copy_negate(),z.hi)
    # H=1/2 at both true dyadic edges. w=x^4/2 and physical w_r=−2s x^3/rho there.
    g[1][0][2]=q(a)**4/2;g[2][0][2]=-2*side*q(a)**3/q(rho)
    for j in (2,3):
        label,key=native_address(side,j,r);row=donor.load(key)
        if row['key']!=label:raise ValueError('Wrong original seam trace.')
        weight=I(*amplitudes[str((side,j))])
        for d,(lo,hi) in enumerate(row['value'][0]):g[d][2*j-1][2]=weight*I(str(lo),str(hi))
    if side==-1:
        t=I(float(shell.x[0]))
        if t.norm()>1:raise ValueError('Original rigid frame exceeds the series chart.')
        co=sum(((-1)**m*t**(2*m)/factorial(2*m) for m in range(10)),ZERO)
        si=sum(((-1)**m*t**(2*m+1)/factorial(2*m+1) for m in range(10)),ZERO)
        eco=(I(t.norm())**20/factorial(20)).hi;esi=(I(t.norm())**21/factorial(21)).hi
        co+=I(eco.copy_negate(),eco);si+=I(esi.copy_negate(),esi)
        for row in g:
            for a0 in row:
                x,z=a0[0],a0[2];a0[0],a0[2]=co*x+si*z,-si*x+co*z
        for j,v in enumerate(shell.center):g[0][0][j]+=I(float(v))
    diff=[]
    for d in range(3):
        vals=[sum((I((I(float(cx))-gx).norm()) for cx,gx in zip(c[d,k],g[d][k])),ZERO) for k in range(n)]
        diff.append([sum((v*((i+1)//2)**k for i,v in enumerate(vals)),ZERO) for k in range(3)])
    # Correct precisely the literal-minus-exact attachment jet over the final half collar.
    h=q(rho*a)/2;err=[[ZERO]*3 for _ in range(3)]
    for k in range(3):
        v,w,u=(d[k] for d in diff);e=v+h*w+h*h*u/2;ep=w+h*u
        err[0][k]=e;err[1][k]=I(15)*e/(8*h)+ep;err[2][k]=6*e/h**2+I(15)*ep/(4*h)+u
    return dict(radius=str(r),half_width=h.bounds(),trace_differences=[[z.bounds() for z in row] for row in diff],
                whole_correction=[[z.bounds() for z in row] for row in err])


def register_sector(port,old,raw,origin,seam_trace):
    if not old.get('available') or not raw.get('available'):
        return dict(available=False,reason='Original true cap or whole-middle enclosure unavailable',raw_available=raw.get('available'))
    side=port['side'];K=port['K'];L=I(*port['cell_L']);M=I(*port['actual_absolute_weighted_ball'])
    rho=into_interval(RATIOS[side]);lo=rho*(B-L0);hi=rho*(B+L0);W=ONE/32
    J=(1-L0/B)**(-K*K);cp=J*(K*K*L0/lo+32/rho);cu=cp+K*K*J*L0/lo
    ct=cp+2*K*K*J*L0/lo;cs=K*(cp+J*L0/lo)
    A=cu*ct+64*cp*ct+2*cs**2/lo+64/lo*(2*hi*cp**2+4*K*K*J**2/lo)
    lam=1+(10*L0+15*B*monotone_trans(1024/L**2,'ln')/4)/rho
    f=J*M*L**10;p=cp*M*L**9;pr0=lam*cu*M*L**7;pr=pr0+64*A*lam*M*M*L**11/W
    w=8*L**3;wp=8*lam*L;h=rho*L;S=1+K+I(K*K)/2;P=S*p;Pr=S*pr;Fp=S*K*f
    a=2*w*P+P*P;g=a+2*(Fp/lo)**2
    if a.hi>=1 or g.hi>=1:return dict(available=False,reason='Original angular depolarization denominator')
    sqrt=lambda x:monotone_trans(x,'sqrt')
    da=a/(1+sqrt(1-a));B0=2*Fp*(wp+Pr+64*lam*L**4*P)/(lo*(1-a)*sqrt(1-g))
    acc=(w*Pr+P*wp+P*Pr)/sqrt(1-a)+(1+da)*B0
    ap=I(5)/2*monotone_trans(h*B0,'exp')*acc+K*pr
    linear=[f,p,K*f/lo,pr0,K*p/lo,K*K*f/lo**2]
    dev=[as_bound(z) for z in old['deviation_from_axis_in_F_Fr_Fphi_over_r_Frr_Frphi_over_r_Fphiphi_over_r2']]
    deep=registration_bound(lo,hi,w,wp,h*w,dev,ap,origin)
    blend=[as_bound(z) for z in raw['inner_blend']['deviation']];width=h/2
    mix=tops(ap,K*pr0)+I(15)/(4*width)*hi*(dev[4]+linear[4])+6/width**2*hi*(dev[2]+linear[2])
    seam=registration_bound(lo,hi,w,wp,h*w,blend,mix,origin)
    length=L0/4
    if L.hi>(length/2).lo:return dict(available=False,reason='Overlap between the two distinct positive-collar splices.')
    wm=8*length**3;log=monotone_trans(1024/length**2,'ln')
    wpm=wm*(10/length+15*B*log/(4*length**2))/rho
    mdev=[as_bound(z) for z in raw['middle_to_first_measured_radius']['deviation']]
    err=[[as_bound(v) for v in row] for row in seam_trace['whole_correction']]
    correction=(err[0][0],err[1][0],err[0][1]/lo,err[2][0],err[1][1]/lo,err[0][2]/lo**2)
    mid=registration_bound(lo,hi,wm,wpm,rho*length*wm,[a+b for a,b in zip(mdev,correction)],3*mdev[3]+err[2][1],origin)
    return dict(available=all(x['available'] for x in (deep,seam,mid)),deep=deep,cap_splice=seam,
      whole_true_ray_collar=mid,ordinary_hermite_endpoint_correction=seam_trace,all_angles_and_radial_levels=True,radial_phase_rate_zero_by_reflection=True)


def worldwide(side,theta,C,box):
    if not box.get('available'):return dict(available=False,side=side,reason='True registered cap sector unclosed')
    pieces=[box[k] for k in ('deep','cap_splice','whole_true_ray_collar')]
    k=tops(*(as_bound(v['curvature']) for v in pieces));eta=tops(*(as_bound(v['eta']) for v in pieces))
    pos=tops(*(as_bound(v['deviation'][0]) for v in pieces));nu=tops(*(as_bound(v['relative_normal']) for v in pieces))
    rho=into_interval(RATIOS[side]);L=into_interval(LEFT);rad=rho*(B+L) if side==-1 else B
    c=[I(float(v)) for v in (C if side==-1 else (0.,0.,0.))]
    tilt=I(abs(float(theta))) if side==-1 else ZERO;z=8*rho*L**4+pos
    rr=monotone_trans(c[0]**2+c[1]**2,'sqrt')+rad+z;hh=tilt*rad+z;low=c[2]-hh;high=c[2]+hh
    normal=1-I(abs(float(theta)))-8*L**3-nu;lam=I('.845')/I('.29')
    cylinder=I('.285')-I('.00001')-rr-I('.06')
    wall=I('.285')+I('.02')+I('.04')*lam-(rr+lam*(-low-I('.045'))+I('.06')*monotone_trans(1+lam**2,'sqrt'))
    return dict(available=True,side=side,max_radius_upper=str(rr.hi),minimum_z_lower=str(low.lo),maximum_z_upper=str(high.hi),
      normalized_metric_operator_upper=str(eta.hi),principal_curvature_upper=str(k.hi),
      full_deep_physical_pass=bool((3*k).hi<100 and min(normal.lo,cylinder.lo,wall.lo)>0),both_plane_normal_lower=str(normal.lo),
      actual_cylinder_tube_margin_lower=str(cylinder.lo),actual_slant_wall_tube_margin_lower=str(wall.lo))
