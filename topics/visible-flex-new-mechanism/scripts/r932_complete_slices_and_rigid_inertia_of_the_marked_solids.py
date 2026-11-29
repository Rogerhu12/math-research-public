"""R932 exact horizontal slices, two-sided rolling and volume-moment separation of the full endpoint solids."""
from fractions import Fraction as Q
from r912_displaced_circular_meridian_and_folded_sheet import DRIFT,atq
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,hull

A=Q(18,25);C=Q(11,20);R=Q(21,200);D0=A+R
MAX_ETA=Q(1,50);MIN_ETA=Q(1,200)
MAX_B=Q(1,250);MIN_B=Q(1,1000)
CAP_RADIUS=Q(23,200);CAP_CENTER=Q(3,20);CAP_HEIGHT=Q(1,125)
REFERENCE_REACH=Q(9,100)
SEPARATION=Q(5,10**11)


def f(x):
    for lo,hi,poly,_,_ in DRIFT:
        lo,hi=Q(lo),Q(hi)
        if lo<=x<=hi:
            return atq(poly,(x-lo)/(hi-lo))
    raise ValueError('unregistered meridian position')


def valid_parameters(eta,bp,bm):
    if not MIN_ETA<=eta<=MAX_ETA or not MIN_B<=bp<=MAX_B or not bp/2<=bm<=3*bp/4:
        raise ValueError('different R932 input parameter domain')


def slice_table(eta,n=24):
    bands=[(C,C,A+eta,Q(3,10))]
    for i in range(n):
        low,high=f(Q(i,n)),f(Q(i+1,n))
        if not 0<=low<=high<=1:
            raise ArithmeticError('the positive drift clock has changed')
        bands.append((C*(1-high),C*(1-low),A+eta+(Q(1,10)-eta)*high,
                      Q(3,10)+Q(19,25)*Q(i+1,n)))
    bands.append((Q(0),Q(0),Q(41,50),Q(107,100)))
    return bands


def actual_slices(eta, preserve=None):
    bands=slice_table(eta);bounds=[]
    for i,(l,r,a,z) in enumerate(bands):
        for j,(m,s,b,h) in enumerate(bands):
            horizontal=max(r-m,s-l)+a+b
            bounds.append((horizontal**2+(z+h)**2,i,j))
    squared,i,j=max(bounds)
    threshold=Q(2697,1000)**2
    result=dict(bands=bands,squared_bounds=bounds,max_squared=squared,max_pair=[i,j],
                threshold_squared=threshold,ordered_strict_margins=[(threshold-value,i,j) for value,i,j in bounds])
    if preserve is not None:
        preserve(result)
    if squared>=threshold:
        raise ArithmeticError('reference two-slice diameter upper bound exceeded')
    return result


def reference(eta,bp,bm,preserve=None):
    eta,bp,bm=map(Q,(eta,bp,bm));valid_parameters(eta,bp,bm)
    bands=actual_slices(eta,preserve)
    m=Q(128,31)*(Q(65,100)+eta)/(Q(4,5)*Q(19,20))**2
    curvature_radius_base=A-Q(433,100)*eta
    rb=min(R,1/m-R)
    # R922 ambient map: true support of the negative and positive branch has length <=1.09.
    bend_displacement=Q(14,10)*bp
    r=(1-Q(246,10000))**2/((1+Q(246,10000))/rb+Q(237,1000))
    D=Q(2697,1000)+2*R+2*bend_displacement
    # Static bumps are confined to radius .265 at |z|<=1.185.
    shell_norm=Q(139348,100000)+eta+R+bend_displacement
    cap_norm=Q(1216,1000)
    grip=Q(61,100)
    sep=Q(101,100)-R-eta/4-bend_displacement
    side_gap=Q(17,100)+Q(65,200)-eta-bend_displacement-Q(265,1000)
    if (curvature_radius_base<=Q(63,100) or r<=Q(94,1000) or
        side_gap<=2*Q(94,1000) or Q(47,40)-Q(785,1000)-bend_displacement<=2*Q(94,1000) or
        Q(265,1000)**2+Q(1186,1000)**2>=cap_norm**2 or shell_norm+cap_norm>=D or
        D>=Q(2919,1000) or sep<Q(894,1000) or grip<=D/5 or sep<=3*D/10):
        raise ArithmeticError('full R932 source geometry margin not certified')
    return dict(eta=eta,b_plus=bp,b_minus=bm,base_radius_lower=curvature_radius_base,
                meridian_curvature_upper=m,reference_normal_radius=r,diameter_upper=D,
                opposing_waist_lower=sep,raised_cap_to_upper_side_lower=side_gap,
                grip=grip,shell_norm_upper=max(shell_norm,cap_norm),slice_bounds=bands)


def moments(eta,bp,bm,preserve=None):
    rec=reference(eta,bp,bm,preserve);b=rec['b_plus'];eta=rec['eta']
    pi0,pi1=PI.lo,PI.hi
    unbent=Q(36,100)*pi0*(C*(D0-eta)**2-(D0+eta-C)*4*D0*eta)
    # All base+parallel slices lie in the same cylinder with this horizontal center.
    maxrad=C/2+Q(82,100)+eta+R
    maxx=maxrad+C/2
    area=pi1*maxrad**2
    volume=2*Q(47,40)*area
    band=Q(8,10)*area
    w1=Q(15,8)/Q(4,10)
    dx=Q(14,10)*b*b/2
    dz=Q(14,10)*b
    # jac-1 is small outside the two height cutoff bands, even if the entire cap remains bent.
    base_j=b*b/2
    band_j=base_j+(1+base_j)*w1*dz+w1*dx*b
    loss=maxx*((volume-band)*base_j+band*band_j)+volume*dx*(1+band_j)
    mx=unbent-loss
    relief_vol=2*pi0*CAP_HEIGHT*CAP_RADIUS**2/5
    micro=4*pi1*Q(2,1000)**2*Q(1,10**15)
    my_upper=Q(2)*16
    dot=mx*(CAP_CENTER*relief_vol-micro)-my_upper*micro
    vmax=volume*(1+band_j)+2*pi1*CAP_HEIGHT*CAP_RADIUS**2+micro
    if not (unbent>Q(381,1000) and loss<Q(16,100) and mx>Q(22,100) and vmax<16 and dot>0):
        raise ArithmeticError('whole component moment lacks the registered sign')
    inertia=4*dot/vmax
    # A normal tube of radius r/2 gives area(S)<=4 Vol(B(shellnorm+r/2))/r.
    r=REFERENCE_REACH;E=Q(1,10000)
    ar=4*(4*pi1/3)*(rec['shell_norm_upper']+r/2)**3/r
    thin=2*(1+E/r)**2*ar
    union_d=rec['diameter_upper']+2*E
    rigid_gap=inertia/(union_d**2*thin)
    if not (inertia>Q(1,10**6) and ar<730 and thin<1470 and rigid_gap>SEPARATION):
        raise ArithmeticError('all-isometry moment bound missed the declared threshold')
    return dict(reference=rec,unbent_mx=unbent,bend_mx_debit=loss,unmarked_mx_lower=mx,
                absolute_unmarked_my_upper=my_upper,added_cap_volume_lower=relief_vol,
                added_cap_horizontal_x_moment_lower=CAP_CENTER*relief_vol-micro,
                added_cap_horizontal_y_moment_absolute_upper=micro,total_volume_upper=vmax,
                endpoint_centered_inertia_difference_lower=inertia,area_upper=ar,
                thin_tube_volume_per_width_upper=thin,rigid_endpoint_hausdorff_lower=min(E,rigid_gap),
                exact_global_common_metric_established=False)
