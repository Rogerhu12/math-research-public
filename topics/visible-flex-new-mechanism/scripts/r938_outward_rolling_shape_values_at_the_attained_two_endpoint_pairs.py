"""Outward point boxes at the archived translating-shell labels.

The companion uses the exact translating turn and its true tangent. Its two endpoint
coefficient rows are taken verbatim from the retained seventeen-row Cartesian field.
Lengths and widths below are the printed rational model constants. A face label
and each Cartesian coefficient are interpreted as their exact binary64 values.
"""
from fractions import Fraction
from functools import lru_cache
import math
from mpmath import iv

iv.dps=45
I=iv.mpf
Q=Fraction
def rational(q):
    q=Q(q)
    return I(q.numerator)/I(q.denominator)
def binary(x):
    return rational(Q.from_float(float(x)))
def dec(x):
    return rational(Q(str(x)))
def hull(*xs):
    return I([min(v.a for v in xs),max(v.b for v in xs)])
def bound(x,l,h):
    return I([max(l.a,min(h.a,x.a)),max(l.b,min(h.b,x.b))])
def pos(x):
    return I([max(I(0),x.a),max(I(0),x.b)])
def smooth(x):
    t=bound(x,I(0),I(1))
    return t**3*(10+t*(-15+6*t))
def S_int(x):
    t=bound(x,I(0),I(1))
    return t**4*(dec(2.5)+t*(-3+t))+pos(x-1)
L=I(1); W=dec(.02); R=dec(.07); H=dec(.14); E=dec(.008)
sig=rational(Q(1,2**30)); pi=iv.pi; edge=(pi*H+E)/2
scale=(dec(.57),dec(.09),R)
def angle(u):
    if u.b < -edge.b:return I(0)
    if u.a > edge.b:return pi
    t=(u+edge)/E;s=(u-edge+E)/E
    return bound(E*(S_int(t)-S_int(s))/H,I(0),pi)
def dangle(u):
    return (smooth((u+edge)/E)-smooth((u-edge+E)/E))/H
def hinge(x):
    if x.b<=0:return I(0)
    if x.a>=sig.b:return x*x-sig*x+2*sig**2/7
    t=bound(x/sig,I(0),I(1));v=sig**2*t**5*(1-t+2*t*t/7)
    return hull(v,I(0),pos(x)**2) if x.b>sig.a else v
def hinge_derivative(x):
    if x.b<=0:return I(0)
    if x.a>=sig.b:return 2*x-sig
    t=bound(x/sig,I(0),I(1))
    v=sig*t**4*(5-6*t+2*t*t)
    return hull(v,I(0),2*pos(x)) if x.b>sig.a else v
def root(f,lo,hi):
    lo,hi=Q(lo),Q(hi)
    if not f(rational(lo)).b<0 or not f(rational(hi)).a>0:
        raise ArithmeticError('root lacks strict endpoint signs')
    for i in range(78):
        m=(lo+hi)/2
        v=f(rational(m))
        if v.b<0:lo=m
        elif v.a>0:hi=m
        else:
            l=(lo+m)/2;r=(m+hi)/2
            lv=f(rational(l));rv=f(rational(r))
            if lv.b<0:lo=l
            if rv.a>0:hi=r
            if not lv.b<0 and not rv.a>0:break
    return hull(rational(lo),rational(hi))
def dot(x,y):
    return sum((a*b for a,b in zip(x,y,strict=True)),I(0))
def norm(x):
    return iv.sqrt(sum((a**2 for a in x),I(0)))
def diff(x,y):return [a-b for a,b in zip(x,y,strict=True)]
def unit(x):
    s=norm(x)
    if not s.a>0:raise ArithmeticError('unbounded material frame')
    return [v/s for v in x]
@lru_cache(maxsize=None)
def material(label):
    axis,side,*uv=label
    other=[i for i in range(3) if i!=axis]
    ray=[I(0)]*3;ray[axis]=scale[axis]*side
    for i,v in zip(other,uv):ray[i]=scale[i]*binary(v)
    def residual(z):
        u,y,h=[z*x for x in ray]
        return h*h+hinge(abs(u)-L/2)+hinge(abs(y)-W)-R*R
    z=root(residual,0,2)
    P=[z*x for x in ray];u,y,h=P
    grad=[(1 if x.a>=0 else -1)*hinge_derivative(abs(x)-c) for x,c in ((u,L/2),(y,W))]+[2*h]
    den=dot(ray,grad)
    if not den.a>0:raise ArithmeticError('nonregular material radial graph')
    frame=[]
    for i in other:
        dz=-z*grad[i]*scale[i]/den
        d=[dz*d for d in ray];d[i]+=z*scale[i];frame.append(d)
    e=unit(frame[0]);b=dot(e,frame[1]);v=unit([d-b*a for d,a in zip(frame[1],e)])
    return P,e,v
def inverse(P,d,c):
    u,y,h=P
    if d.a==0 and d.b==0:return u
    return root(lambda s:s+c*h*angle(s)-(u+c*h*angle(u)-d),-2,2)
def tr(a):
    return iv.cos(a),-iv.sin(a)
def nv(a):
    return iv.sin(a),iv.cos(a)

class Primitive:
    def __init__(self,n):
        self.n=n
        # The anchor is at -1/2. At -1 the center has x=-1/2.
        self.prefix=[(-I(1)/2,I(0))]
        for j in range(n):
            a=-I(1)+I(2*j)/n;b=-I(1)+I(2*(j+1))/n
            # Angle is monotone, including on each open ramp and both tails.
            arc=hull(angle(a),angle(b));vx,vz=tr(arc)
            x,z=self.prefix[-1];self.prefix.append((x+vx*(b-a),z+vz*(b-a)))
    def value(self,u):
        j=min(self.n-1,max(0,int(math.floor((float(u.a)+1)*self.n/2))))
        a=-I(1)+I(2*j)/self.n
        if not (-1<=u.a and u.b<=1):raise ArithmeticError('center integral range')
        aa=hull(angle(a),angle(u.a),angle(u.b))
        vx,vz=tr(aa)
        x,z=self.prefix[j]
        return x+(u-a)*vx,z+(u-a)*vz
    def position(self,P,d,c):
        _,y,h=P;s=inverse(P,d,c)
        a=angle(s);X,Z=self.value(s);nx,nz=nv(a)
        return [X+d+h*nx,y,Z+h*nz],s

def bell(P,C,widths):
    return iv.exp(-sum((((a-b)/w)**2 for a,b,w in zip(P,C,widths,strict=True)),I(0)))
def w3(*x):return [dec(v) for v in x]
def c3(x,y,z):return [dec(x),dec(y),dec(z)]
def tips():
    d=sig/2+iv.sqrt(R**2-sig**2/28)
    return [(-L/2,I(0),-R),(L/2,I(0),-R),(-L/2,W+d,I(0)),(dec(.27),W+d,I(0))]
def prod(xs):
    a=I(1)
    for x in xs:a*=x
    return a
def tmask(P,w,count):
    return prod(1-bell(P,c,w) for c in tips()[:count])
def card(vals,first,second):
    a,b=first;c,d=second;det=a*d-c*b
    if not (det.a>0 or det.b<0):raise ArithmeticError('singular cardinal interval')
    q,r=vals
    return [(q*d-r*c)/det,(-q*b+r*a)/det]
def arc_phase(y,h):
    d=sig/2
    rc=iv.sqrt(R**2-sig**2/28)
    hh=iv.sqrt(R**2-hinge(sig))
    arc=rc*iv.atan2(hh,d)
    speed=rc/hh
    alpha=sig*rc*d/hh**3
    beta=sig**2*(rc/hh**3+3*rc*d*d/hh**5)
    # Exact integral of the quintic Hermite speed on its unit interval.
    ctrl=[I(1)]*3+[speed-2*alpha/5+beta/20,speed-alpha/5,speed]
    if not all(x.a>0 and x.b<2 for x in ctrl):raise ArithmeticError('unproved small arc bounds')
    cap=arc+sig*sum(ctrl)/6;k=cap+W;per=4*k
    t=abs(y)-W
    if t.b<=0:
        p=k-y if h.a>=0 else 3*k+y
    else:
        if not t.a>=0:raise ArithmeticError('selected transverse label straddles a seam')
        if t.a>=sig.b:xx=rc*iv.atan2(abs(h),t-d)
        elif t.b<=sig.a:xx=hull(arc,arc+2*sig)
        else:raise ArithmeticError('selected label straddles the tiny arc seam')
        right=y.a>0;up=h.a>=0
        offset=(I(0) if right else 2*k) if up else (per if right else 2*k)
        p=offset+(xx if right==up else -xx)
    return 2*pi*p/per

def all_columns(data,label,primitive):
    P,e,v=material(label);u,y,h=P
    X,s=primitive.position(P,dec(.27),dec(.5));m=tmask(P,w3(.062,.047,.047),4)
    levels=[(x,k,j,.104,.050,.045) for x in (-.50,-.28,-.18,-.045,.09,.235,.36,.475)
            for k in (-.07,0.,.07) for j in (-.060,0.,.060)]
    weights=[bell(P,c3(x,k,j),[dec(wx)*iv.sqrt(2),dec(wy)*iv.sqrt(2),dec(wz)*iv.sqrt(2)])
            for x,k,j,wx,wy,wz in levels]
    for x in (-edge,-edge+dec(.27),edge,edge+dec(.27)):
        for k in (-.073,.073):
            for j in (-.040,.040):
                weights.append(bell(P,[x,dec(k),dec(j)],[dec(w)*iv.sqrt(2) for w in (.047,.035,.048)]))
    total=sum(weights);b=[m*w/total for w in weights]
    raw,_=primitive.position(P,dec(.27),I(0));exact,_=primitive.position(P,dec(.27),I(1))
    delta=diff(exact,raw);a=angle(s);k=dangle(s)
    ds=h*(angle(u)-a)/(1+h*k/2)
    vx,vz=tr(a)
    ev=[delta[0],delta[2],vx*(1+h*k)*ds,vz*(1+h*k)*ds]
    for f in (I(1),h/R,y/(W+R),iv.exp(-((u+edge-dec(.135))/dec(.18))**2),
              iv.exp(-((u-edge-dec(.135))/dec(.18))**2)):
        b.extend(m*f*z for z in ev)
    if abs(u).a>=dec(.498).b:b.extend([I(0)]*48)
    elif abs(u).b<dec(.498).a:
        amp=smooth((u+dec(.498))/dec(.098))*smooth((dec(.498)-u)/dec(.098))
        zeta=arc_phase(y,h)
        for c in (-.36,-.19,-.035,.115,.25,.395):
            factor=m*amp*iv.exp(-((u-dec(c))/dec(.116))**2)
            for j in (1,2,3,4):
                b.extend((factor*iv.sin(j*zeta),factor*(1-iv.cos(j*zeta))))
    else:raise ArithmeticError('material straddles a side-mask edge')
    for loc in data['original_centers']:
        center=material(tuple(loc))[0]
        a,b0,c=[x/w for x,w in zip(diff(P,center),w3(.046,.041,.041))]
        g=m*iv.exp(-a*a-b0*b0-c*c);b.extend(g*z for z in (a,b0,c))
    mask=tmask(P,w3(.075,.06,.06),2)
    for d in (-1,1):
        win=mask*smooth((d*u-dec(.18))/dec(.27))
        b.extend(win*z for z in (I(1),(u-d*dec(.43))/dec(.20),y/dec(.10),h/dec(.10)))
    for loc in data['new_centers']:
        p=material(tuple(loc))[0]
        a,s,c=[x/w for x,w in zip(diff(P,p),w3(.081,.064,.064))]
        g=mask*iv.exp(-a*a-s*s-c*c)
        b.extend(g*z for z in (I(1),a,s,c,a*a,a*s,a*c,s*s,s*c,c*c))
    # The two donor cardinal pairs use their archived canonical decimal face labels.
    labels=data['reference_grids'][0]['mobile_material_pair']+data['reference_grids'][0]['two_mobile_image_labels']
    def vals(p):
        mask=tmask(p,w3(.069,.047,.047),2)
        return [mask*bell(p,z,w3(.185,.11,.115)) for z in tips()[2:]]
    ends=[material(tuple(z))[0] for z in labels]
    b+=card(vals(P),vals(ends[2]),vals(ends[3]))
    for loc in data['peak_centers']:
        p=material(tuple(loc))[0]
        a,s,c=[x/w for x,w in zip(diff(P,p),w3(.075,.047,.047))]
        g=iv.exp(-a*a-s*s-c*c)
        b.extend(g*z for z in (a,s,c,a*a,a*s,a*c,s*s,s*c,c*c))
    def low(p):return [bell(p,z,w3(.20,.12,.12)) for z in tips()[:2]]
    b+=card(low(P),low(ends[0]),low(ends[1]))
    radius=dec(data['local_cartesian_radius'])
    for loc in data['local_cartesian_centers']:
        p,e,v=material(tuple(loc));D=diff(P,p);x=dot(D,e)/radius;y0=dot(D,v)/radius
        w=pos(1-dot(D,D)/radius**2)**4
        b.extend(w*z for z in (I(1),x,y0,x*x/2,x*y0,y0*y0/2))
    return b,X

def point_pair_data(donor,panels):
    primitive=Primitive(panels);data={}
    q=donor['node_coefficients'];n=len(donor['time_nodes'])
    if any(x for row in q[0] for x in row):raise ArithmeticError('initial displacement not zero')
    coeff=[[binary(v) for v in vec] for vec in q[n-1]]
    def points(label):
        label=tuple(label)
        if label not in data:
            P=material(label)[0]
            old,_=primitive.position(P,I(0),I(0))
            basis,new=all_columns(donor,label,primitive)
            if len(basis)!=len(coeff):raise ArithmeticError('archived coefficient order or size')
            new=[x+sum((b*v[j] for b,v in zip(basis,coeff)),I(0)) for j,x in enumerate(new)]
            data[label]=(old,new)
        return data[label]
    result=[];mat_best=0;image_best=0
    def lower(v):
        n=math.floor(float(v.a)*10**7)-1
        if not rational(Q(n,10**7))<=v.a:raise ArithmeticError('reported lower bound rounded inward')
        return int(n)
    def upper(v):
        n=math.ceil(float(v.b)*10**7)+1
        if not rational(Q(n,10**7))>=v.b:raise ArithmeticError('reported upper bound rounded inward')
        return int(n)
    for category in ('selected','independent'):
        row=donor[category][-1]
        for kind,labels in [('material',row['current_strongest_chord_change']['labels']),('image',row['diameter'])]:
            A,B=map(points,labels)
            d0=norm(diff(A[0],B[0]));d1=norm(diff(A[1],B[1]))
            mat=lower(abs(d1-d0)/2);image=lower((d1-dec(.600))/2)
            mat_best=max(mat,mat_best);image_best=max(image,image_best)
            result.append(dict(grid=category,kind=kind,labels=labels,old_bounded_1e7=[lower(d0),upper(d0)],
                new_bounded_1e7=[lower(d1),upper(d1)],material_lower_1e7=mat,
                image_lower_1e7=image,positions_1e7=[[[[lower(c),upper(c)] for c in point] for point in pair] for pair in (A,B)]))
    return dict(records=result,unique_points=len(data),material_lower_1e7=mat_best,image_lower_1e7=image_best,
        verified_material_vs_complete_initial_diameter=mat_best>=1800000,
        verified_image_separation=image_best>0,complete_initial_diameter_strict_upper='3/5',
        complete_metric_or_reach=False)
