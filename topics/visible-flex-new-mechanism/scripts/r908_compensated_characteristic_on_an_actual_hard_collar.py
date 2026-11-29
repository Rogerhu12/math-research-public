"""Validate one nonzero characteristic interface on the exact hard-collar continuation in R908."""
from fractions import Fraction as Q
from r907_true_material_on_two_complete_collars import I, DEN, val, union, endpoints

LEFT, RIGHT = Q(531,1000), Q(532,1000)
MARK, TRIM = Q(1063,2000), Q(2659,5000)
WIDTH = Q(1,8000)
MAX_AMPLITUDE = Q(1,2**24)
CUTS = tuple(sorted({LEFT, RIGHT, MARK-WIDTH/2, MARK, MARK+WIDTH/2,
                     TRIM-WIDTH/2, TRIM+WIDTH/2}))
UNIT = union(0,1)
P_RANGE = union(Q(999999,1000000),Q(1000001,1000000))
MASS = WIDTH**2*Q(128,315)
MIN_SENSITIVITY = Q(11,10)*MASS
MAX_SENSITIVITY = Q(6,5)*MASS


def shape(y,center,odd):
    """Position and y-derivative of WIDTH times the C^3 compact polynomial."""
    lo,hi=endpoints(y)
    a,b=center-WIDTH/2,center+WIDTH/2
    if hi<=a or lo>=b:
        return val(0),val(0)
    x=((y-a)/WIDTH).meet(UNIT)
    core=(4*x*(1-x)).meet(UNIT)
    bump=core.sq().sq()
    derivative=16*core.sq()*core*(1-2*x)
    if odd:
        value=WIDTH*(x-Q(1,2))*bump
        slope=bump+(x-Q(1,2))*derivative
    else:
        value=WIDTH*bump
        slope=derivative
    if lo<a or hi>b:
        value=union(value,0);slope=union(slope,0)
    return value,slope


def controls(y,beta):
    pos,rate=shape(y,MARK,True)
    other,op=shape(y,TRIM,False)
    return (pos+beta*other).meet(union(-WIDTH,WIDTH)),(rate+beta*op).meet(union(-16,16))


def data(y,beta,epsilon):
    h,h1=controls(y,beta)
    x=y+epsilon*h
    q=1+epsilon*h1
    d=1+x.sq()+y.sq()
    u=2*(x+y)/d
    uy=2*y/d
    uprime=2*(1+q)/d-4*(x+y)*(x*q+y)/d.sq()
    return h,h1,x,q,d,u,uy,uprime


def normalized_rhs(y,z,beta,epsilon):
    h,h1,x,q,d,u,uy,uprime=data(y,beta,epsilon)
    p=(z+u*h).meet(union(Q(-23,1000),Q(23,1000)))
    return u*z+(u.sq()-uprime)*h+epsilon*(uy*p*(p+h1)+u*p*h1+epsilon*uy*p.sq()*h1)


def relay(epsilon,beta,subdivisions):
    """Directed enclosure of (P-1)/epsilon at the right endpoint, continued through epsilon zero."""
    if abs(epsilon)>MAX_AMPLITUDE or not -1<=beta<=1 or type(subdivisions)!=int or subdivisions<1:
        raise ValueError('outside the certified normalized shooting diagram')
    z=val(0)
    for a,b in zip(CUTS,CUTS[1:]):
        step=(b-a)/subdivisions
        for j in range(subdivisions):
            y=union(a+j*step,a+(j+1)*step)
            tube=z+union(-step/25,step/25)
            rhs=normalized_rhs(y,tube,val(beta),epsilon)
            z=z+step*rhs.meet(union(Q(-1,25),Q(1,25)))
    return z


def source_receipt():
    """Uniform margins for the scalar comparison, valid for the whole admitted function family."""
    y=union(LEFT,RIGHT)
    x=union(LEFT-WIDTH*MAX_AMPLITUDE,RIGHT+WIDTH*MAX_AMPLITUDE)
    q=union(1-16*MAX_AMPLITUDE,1+16*MAX_AMPLITUDE)
    d=1+x.sq()+y.sq()
    pp=P_RANGE
    a=2*(x+pp*y)/d
    uy=2*y/d
    fp=uy*(pp*q-1)+a*q
    curvature=8*(x+pp*y).sq()/d.sq()-2*(1+pp.sq())/d
    # The exponential of a positive t<1 is <=1/(1-t).
    first=curvature.lo/Q(DEN);last=curvature.hi/Q(DEN)/(1-(RIGHT-LEFT)*fp.hi/Q(DEN))
    if not fp.lo>0 or not first>Q(11,10) or not last<Q(6,5):
        raise ArithmeticError('endpoint sensitivity comparison lost')
    u=2*(x+y)/d
    up=2*(1+q)/d-4*(x+y)*(x*q+y)/d.sq()
    def absolute(box):
        l,r=endpoints(box);return max(abs(l),abs(r))
    umax=absolute(u);bound=Q(23,1000)
    # While |p|<=.023, |p'|<1.4(16+.023+16 epsilon .023).
    raw=(RIGHT-LEFT)*Q(7,5)*(16+bound+16*MAX_AMPLITUDE*bound)
    zmax=bound+umax*WIDTH
    dz=umax*zmax+(umax**2+absolute(up))*WIDTH+MAX_AMPLITUDE*(absolute(uy)*bound*(bound+16)+umax*bound*16+MAX_AMPLITUDE*absolute(uy)*bound**2*16)
    if not (raw<bound and bound*MAX_AMPLITUDE<Q(1,1000000) and a.hi<Q(7,5)*DEN and dz<Q(1,25)):
        raise ArithmeticError('scalar continuation or directed derivative bound lost')
    return dict(actual_interval=list(map(str,(LEFT,RIGHT))),shape_half_width=str(WIDTH/2),
                sensitivity_density_range=list(map(str,(first,last))),
                normalized_compensator_derivative=list(map(str,(MIN_SENSITIVITY,MAX_SENSITIVITY))),
                opposite_endpoint_margin=str((Q(11,10)-Q(3,5))*MASS),
                complete_normalized_abs_zprime=str(dz),hard_collared_material='exact Enneper')


def compensate(book,identity,epsilon,levels,iterations):
    epsilon=Q(epsilon)
    if abs(epsilon)>MAX_AMPLITUDE or not levels or iterations<1:
        raise ValueError('invalid seam control or shooting table')
    receipt=book.unit('R908_uniform_shooting_weight_and_true_boundary_data',[identity,'polynomial-seam-1'],source_receipt)
    low,high=Q(-1),Q(1);rows=[]
    for n in levels:
        for _ in range(iterations):
            test=(low+high)/2
            raw=book.unit('R908_normalized_finite_characteristic_endpoint',
                          [identity,str(epsilon),str(test),n],lambda:relay(epsilon,test,n).pack())
            l,r=endpoints(I(*map(int,raw)))
            if l>0:
                interval=(test-r/MIN_SENSITIVITY,test-l/MAX_SENSITIVITY)
            elif r<0:
                interval=(test-r/MAX_SENSITIVITY,test-l/MIN_SENSITIVITY)
            else:
                interval=(test-r/MIN_SENSITIVITY,test-l/MIN_SENSITIVITY)
            a,b=max(low,interval[0]),min(high,interval[1])
            if a>b:raise ArithmeticError('incompatible directed endpoint or comparison')
            rows.append(dict(trial=str(test),panels_per_segment=n,value=raw,accepted=list(map(str,(a,b)))))
            if (a,b)==(low,high):break
            low,high=a,b
    p=P_RANGE;d=val(1+2*MARK**2)
    witness=-(2*(1+p)/((p+1+epsilon)*d.sq()))*epsilon
    return dict(epsilon=str(epsilon),compensator=list(map(str,(low,high))),
                true_normal_curvature_at_fixed_diagonal=witness.pack(),all_trials=rows,uniform=receipt,
                exact_compensated_seam_exists=True,full_physical_four_chart_radius_verified_here=False)
