"""Directed R934 annular target and both end-to-end necessary reach inequalities."""
from fractions import Fraction as Q
from math import comb
from r932_enclose_the_extended_actual_ports_and_cartesian_shell import source
from r932_enclose_the_actual_r925_cartesian_six_on_a_material_cell import (
    I, PI, T, END, DELAY, DRIFT, hull, interval, one, zero, wave)

# Points x=0,y=.80 on the two reflected, unbent meridians have z=+/-47/40.
RMIN = Q(141,2000)
LEFT, RIGHT = Q(7,100), Q(77,100)


def dot(a,b):
    return sum((v*w for v,w in zip(a,b,strict=True)),zero)


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def norm2(a):
    return sum((v.sq() for v in a),zero)


def scale(c,v):
    return [c*x for x in v]


def unit(v):
    n=norm2(v).sqrt()
    if n.lo<=0:raise ArithmeticError('direction or normal unresolved')
    return [x/n for x in v]


def exact_angular_rule(frozen):
    points=[(Q(p),Q(w)) for p,w in frozen['angular_rule']]
    if not points or any(w<=0 or not 0<=p<1 for p,w in points) or sum(w for _,w in points)!=1:
        raise ValueError('angular rule must have positive exact normalized weights')
    return points


def physical(frozen,patch,lo,hi,p0,p1):
    return source(patch,(lo,hi,p0,p1),frozen['labels'],[Q(v) for v in frozen['coefficients']],frozen['port'])


def breaks():
    nodes={Q(0),T*DELAY,T*Q(15,100),T*Q(8,10),LEFT,RIGHT,T,END}
    nodes.update(T*(DELAY+(1-DELAY)*Q(a)) for row in DRIFT for a in row[:2])
    return sorted(nodes)


def extra_speed(lo,hi,frozen):
    # A nonnegative interior speed with integral exactly meridian_excess.
    if hi<=LEFT or lo>=RIGHT:return zero
    if lo<LEFT or hi>RIGHT:raise ArithmeticError('subdivide at compact-support boundary')
    x=(hull(lo,hi)-LEFT)/(RIGHT-LEFT)
    amount=Q(frozen['meridian_excess'])
    if amount<0:raise ValueError('negative length supplement')
    z=x*(1-x)
    return amount*140*z.sq()*z/(RIGHT-LEFT)


def target(frozen,patch,lo,hi):
    E=B=C=m_floor=zero
    for angle,w in exact_angular_rule(frozen):
        _,u,v,*_=physical(frozen,patch,lo,hi,angle,angle)
        a,c=norm2(u),norm2(v)
        if c.lo<=0:raise ArithmeticError('angular norm unresolved')
        E+=w*a;B+=w*dot(u,v);C+=w*c
        # min_s sum_i w_i |u_i+s v_i|^2 >= sum_i w_i min_s |u_i+s v_i|^2.
        m_floor+=w*norm2(cross(u,v))/c
    raw=E-B.sq()/C
    lower=max(Q(0),m_floor.lo,raw.lo)
    if lower<=0 or lower>raw.hi:raise ArithmeticError('target positivity unresolved')
    m=hull(lower,raw.hi).sqrt()
    h=extra_speed(lo,hi,frozen)
    return E+2*m*h+h.sq(),B,C,m+h


def path_cell(frozen,patch,lo,hi,p):
    p=Q(p);E,B,C,m=target(frozen,patch,lo,hi)
    den=one-interval(p*p)/C
    if den.lo<=0:raise ArithmeticError('positive radial speed unresolved')
    rate=m/den.sqrt()
    return dict(length=(hi-lo)*rate,turn=(hi-lo)*(p*rate-B)/(2*PI*C),
                meridian=(hi-lo)*m,C=C,metric=[E,B,C])


def pack(x):
    return [str(x.lo),str(x.hi)]


def unpack(x):
    return hull(*map(Q,x))


def radial_integrals(frozen,p,segments):
    # The caller supplies its complete paid leaves. Gaps, overlaps, joins and mixed inputs are rejected.
    xs=sorted(segments,key=lambda x:Q(x['lo']))
    if not xs:raise ValueError('empty path')
    at=Q(0);length=turn=meridian=zero;cuts=breaks()
    for row in xs:
        lo,hi=Q(row['lo']),Q(row['hi'])
        if row['target']!=frozen or Q(row['momentum'])!=p or at!=lo or not lo<hi:
            raise ValueError('different material, momentum or interval')
        if any(lo<node<hi for node in cuts) or row['patch']!=('bridge' if hi<=T else 'return'):
            raise ValueError('unregistered radial cell')
        at=hi;length+=unpack(row['length']);turn+=unpack(row['turn']);meridian+=unpack(row['meridian'])
    if at!=END:raise ValueError('incomplete port-to-port path')
    return length,turn,meridian


def end(frozen,side,a,p):
    patch='bridge' if side==0 else 'return';t=Q(0) if side==0 else END
    X,u,v,*_=physical(frozen,patch,t,t,a.lo,a.hi)
    _,B,C,m=target(frozen,patch,t,t)
    D=C.sqrt();rad=one-interval(p*p)/C
    if rad.lo<=0:raise ArithmeticError('terminal momentum unresolved')
    w=[rad.sqrt()*(x-B*y/C)/m+p*y/C for x,y in zip(u,v,strict=True)]
    return X,w,unit(cross(u,v))


def acos_lower(cosine):
    # Unit-vector angle, radians. A comparison with an uncertain trig box never certifies a side.
    bound=max(Q(-1),min(Q(1),cosine.hi));lo=Q(0);hi=Q(1,2)
    for _ in range(70):
        t=(lo+hi)/2;c,_=wave(t,t,1)
        if c.lo>=bound:lo=t
        elif c.hi<bound:hi=t
        else:break
    return (2*PI*lo).lo


def plane_lower(z):
    y=min(Q(1),max(Q(0),z.lo,-z.hi))
    return y+y**3/6+3*y**5/40


def turning_bound(L,a,b,r,panels):
    if not isinstance(panels,int) or panels<1 or r<=0 or L.lo<=0:raise ValueError('bad bound inputs')
    if L.lo>=r*(a+b):
        # Uses lower angles; sin only needs a directed upper bound. Clamp at the trivial length.
        def debt(x):
            t=interval(x)/(2*PI)
            sine=wave(t.lo,t.hi,1)[1]
            return max(Q(0),x-sine.hi)
        return L.hi-r*(debt(a)+debt(b))
    upper=Q(0)
    for j in range(panels):
        u,v=Q(j,panels),Q(j+1,panels)
        angle=max(Q(0),a-L.hi*v/r,b-L.hi*(1-u)/r)
        t=interval(angle)/(2*PI)
        upper+=min(Q(1),wave(t.lo,t.hi,1)[0].hi)/panels
    return (L*upper).hi


def witness(frozen,p,start,length,delta_turn,direction,eta=Q(1,10**6),panels=64):
    p=Q(p);start=interval(Q(start));eta=Q(eta)
    if not 0<=eta<1:raise ValueError('relative tolerance')
    A,U,N=end(frozen,0,start,p);B,V,M=end(frozen,1,start+delta_turn,p)
    e=unit([interval(Q(x)) for x in direction])
    span=dot(e,[y-x for x,y in zip(A,B,strict=True)]).lo
    a,b=acos_lower(dot(e,U)),acos_lower(dot(e,V))
    c,d=plane_lower(dot(e,N)),plane_lower(dot(e,M))
    change=acos_lower(dot(U,V))
    je=turning_bound(length,a,b,RMIN,panels)
    # At eta>0 the true minimizer can use any chart on the closed sphere.
    upper=(1+interval(eta)).sqrt()*length
    jn=turning_bound(interval(upper.hi),c,d,RMIN,panels)
    return dict(start_turn=pack(start),end_turn=pack(start+delta_turn),momentum=str(p),
                length=pack(length),diameter_lower='47/20',reach_lower=str(RMIN),direction=list(map(str,direction)),
                support_lower=str(span),exact_tangent_angles_lower=[str(a),str(b)],plane_angles_lower=[str(c),str(d)],
                exact_support_upper=str(je),finite_support_upper=str(jn),turning_angle_lower=str(change),
                exact_strict_rejection=span>je or change>length.hi/RMIN,
                finite_tolerance=str(eta),finite_strict_rejection=span>jn)
