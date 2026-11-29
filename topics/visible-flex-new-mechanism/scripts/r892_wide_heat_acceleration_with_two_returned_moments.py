"""A spatial R892 follow-up. Close a widened heat acceleration by its two exact moments."""
from fractions import Fraction as Q
from functools import lru_cache
from bisect import bisect_right
from math import comb
import numpy as np
from scipy.optimize import brentq
import r892_physical_heat_support_and_whole_cap_shape as cap
from r892_closed_heat_cap_tube_and_all_path_bounds import tube as previous_tube

LABEL=('wide_heat_acceleration',0,0,0)
SPATIAL=cap.SPATIAL|{LABEL[0]}
W=Q.from_float(cap.WIDTH)
ONSET=Q.from_float(cap.original.ONSET)
G=Q.from_float(cap.original.G_END)
STOP=Q(43,100)
J1=(Q(1,100),Q(33,100))
J2=(Q(34,100),STOP)
EDGE=Q(1,100)
HEAT_LAST=Q(11,5000)
KNOTS=tuple(sorted({Q(0),W,3*W,ONSET,Q(1,500),HEAT_LAST,
                     *(x for a,b in (J1,J2) for x in (a,a+EDGE,b-EDGE,b))}))
S5=(0,0,0,10,-15,6)


def add(*rows):
    return [sum(Q(r[k]) for r in rows if k<len(r)) for k in range(max(map(len,rows)))]


def scale(row,v):
    return [Q(v)*a for a in row]


def mul(a,b):
    out=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out


def ramp(a,b,start,stop):
    if b<=start:return [Q(0)]
    if a>=stop:return [Q(1)]
    if not start<=a<b<=stop:raise ValueError('cell does not split ramp')
    z=[(a-start)/(stop-start),(b-a)/(stop-start)]
    result=[Q(0)]
    for coef in reversed(S5):result=add([coef],mul(z,result))
    return result


def one_minus(p):
    return add([1],scale(p,-1))


def plateau(a,b,ends):
    x,y=ends
    return mul(ramp(a,b,x,x+EDGE),one_minus(ramp(a,b,y-EDGE,y)))


def mass(row,a,b):
    h=b-a
    m=h*sum(v/(k+1) for k,v in enumerate(row))
    moment=a*m+h*h*sum(v/(k+2) for k,v in enumerate(row))
    return m,moment


def primitive(row,left,h):
    return [left]+[h*v/(k+1) for k,v in enumerate(row)]


@lru_cache(maxsize=1)
def tables():
    primaries=[];mom=np.full((3,2),Q(0),dtype=object)
    for a,b in zip(KNOTS[:-1],KNOTS[1:],strict=True):
        heat=scale(mul(mul(ramp(a,b,0,ONSET),ramp(a,b,W,3*W)),
                       one_minus(ramp(a,b,Q(1,500),HEAT_LAST))),Q(2)/G)
        parts=[heat,plateau(a,b,J1),plateau(a,b,J2)]
        primaries.append(parts)
        for i,row in enumerate(parts):
            x,y=mass(row,a,b);mom[i,0]+=x;mom[i,1]+=y
    m,b1,b2=mom[:,0];mu0,mu1,mu2=mom[:,1]/mom[:,0]
    u1=-m*(mu2-mu0)/(mu2-mu1)
    u2=m*(mu1-mu0)/(mu2-mu1)
    if not (mu0<mu1<mu2 and -m<u2<m and G>Q(1935,10000)):
        raise ArithmeticError('unexpected protected cap constants')
    value=speed=Q(0);allrows=[]
    for a,b,rows in zip(KNOTS[:-1],KNOTS[1:],primaries,strict=True):
        accel=add(rows[0],scale(rows[1],u1/b1),scale(rows[2],u2/b2))
        vel=primitive(accel,speed,b-a);pos=primitive(vel,value,b-a)
        speed=sum(vel);value=sum(pos)
        allrows.append((pos,vel,accel))
    if value or speed or sum(allrows[-1][2]):raise ArithmeticError('two original hard traces not restored')
    return tuple(allrows),(m,mu0,u1,u2,b1,b2)


def exact_jet(row,x,h,order):
    # The exact rational polynomial is the continuous reference, on both
    # sides of every joint. Only its observed values/derivatives are rounded.
    out=Q(0)
    for k in range(len(row)-1,order-1,-1):out=out*x+comb(k,order)*row[k]
    return float(out/h**order)


@lru_cache(maxsize=32768)
def scalar_coefficients(v,j,all_orders):
    x=Q.from_float(v)
    if not Q(0)<x<STOP:return (0.,)*6
    i=bisect_right(KNOTS,x)-1
    a,b=KNOTS[i:i+2]
    row=tables()[0][i][j]
    degree=max(5,len(row)-1) if all_orders else 5
    return tuple(exact_jet(row,(x-a)/(b-a),b-a,k) for k in range(degree+1))


def component(t,j):
    raw=cap.data(t)
    base=np.asarray(raw.real)
    vals,idx=np.unique(base,return_inverse=True)
    isjet=isinstance(t,cap.original.Jet)
    complex_input=np.iscomplexobj(raw)
    rows=[scalar_coefficients(float(v),j,complex_input) for v in vals]
    if not isjet and not complex_input:
        return np.array([r[0] for r in rows])[idx].reshape(base.shape)
    terms=max(map(len,rows))
    coeff=np.zeros((terms,len(rows)))
    for i,row in enumerate(rows):coeff[:len(row),i]=row
    arr=[v[idx].reshape(base.shape) for v in coeff]
    if complex_input:
        shift=raw-base
        # Translate the entire finite local polynomial before creating the
        # six rectangular Taylor coefficients at its complex centre.
        moved=[]
        for k in range(6):
            piece=0.
            for n in range(terms-1,k-1,-1):piece=piece*shift+comb(n,k)*arr[n]
            moved.append(piece)
        arr=moved
    return t.series(*arr[:6]) if isjet else arr[0]


def label_set(radial,angular,design):
    return cap.label_set(radial,angular,design)+[LABEL]


def raw_nodes(old):
    levels=sorted(set(KNOTS)|{(a+b)/2 for a,b in zip(KNOTS[:-1],KNOTS[1:],strict=True)})
    cuts=[brentq(lambda u:cap.base_clock(u)[0]-float(t),0,1,xtol=5e-16) for t in levels]
    return np.unique(np.r_[cap.raw_nodes(old),cuts])


class Shape(cap.Shape):
    def __init__(self,labs,q):
        super().__init__(labs,q)
        self.wide={tuple(k):v for k,v in zip(labs,q,strict=True)}.get(LABEL,0.)

    def seed(self,t,tu,tuu,y,yu,yuu,theta):
        old=super().seed(t,tu,tuu,y,yu,yuu,theta)
        if self.wide==0:return old
        A,A1,LA,R,R1,R2=cap.hard(theta)
        C,C1,LC=cap.RATE*R-A,cap.RATE*R1-A1,cap.RATE*(R+R2)-LA
        f,p,h=(component(t,k) for k in range(3))
        col=(f*C,f*C1,f*LC,p*tu*C,p*tu*C1,(h*tu**2+p*tuu)*C)
        return [v+self.wide*d for v,d in zip(old,col,strict=True)]


def tube(labs,q,basis):
    out=previous_tube(labs,q,basis)
    m,mu0,u1,u2,b1,b2=tables()[1]
    gamma=Q.from_float(float({tuple(k):v for k,v in zip(labs,q,strict=True)}.get(LABEL,0.)))
    s=min(Q(1),max(Q(0),gamma))
    # -.412 < C < .06. C is the coefficient of the widened acceleration.
    A=Q(412,1000);P=Q(6,100)
    mx=max(Q(2)/G,-u1/b1,u2/b2)
    old=list(map(Q,out['exact_support_bounds']))
    wide=[A*STOP*m/2,A*m,A*mx,Q(11,4)*STOP*m/2]
    absolute=[b+abs(gamma)*w for b,w in zip(old,wide,strict=True)]
    # In the early transfer the baseline plus s*C*f''*cut is a convex
    # mixture of A_old*f'' and R*f''/4. Their common upper bound is 5.17.
    # The returned-moment pulses may increase the baseline curvature.
    signed=old[2]+s*max(A*(-u1)/b1,P*u2/b2)+abs(gamma-s)*wide[2]
    costs=list(absolute);costs[2]=signed
    limits=list(map(Q,out['limits']))
    passed=[v<l for v,l in zip(costs,limits,strict=True)]
    sep=Q(689,1000)-costs[0]-Q(105,1000)*costs[1]
    horizontal=max(Q(0),2*sep-Q(777,1000));route=horizontal**2+Q(545,1000)**2
    out.update(exact_support_bounds=list(map(str,absolute)),signed_geometry_costs=list(map(str,costs)),
               hessian_upper_for_base=str(Q(517,100)+signed),wide_acceleration=str(gamma),
               signed_pulse_data=list(map(str,(m,mu0,u1,u2,b1,b2))),
               passed_by_component=passed,strict=all(passed),
               separator_support_about_moving_center=str(sep),minimum_horizontal_variation=str(horizontal),
               every_route_squared_lower=str(route),
               all_paths_longer_than_far_chord_if_regular=route>Q(out['far_chord_squared_upper']))
    return out
