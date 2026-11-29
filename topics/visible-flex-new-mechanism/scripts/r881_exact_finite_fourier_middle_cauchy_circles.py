"""Exact finite Fourier Cauchy circles on the paid R877 material. Public Actions only."""
from fractions import Fraction as F
from r871_enneper_interval_equations import DEN, I, val, union
from r874_certified_first_parabolic_circle import raw

T=F(3,4)
D_H=T*(1+T*T)
L=F(3,20)
ZERO=F(0)


def fixed_cut(design):
    R,U,A=map(raw,design["starting_radius_and_derivatives"])
    m=F(-3,4)
    def speed(t):
        return U+(m-U)*t*t*(3-2*t)+A*(L*t*(1-t)**2)
    def bracket(side):
        a,b=F(34,100),F(2,5)
        if speed(a).lo<=DEN or speed(b).hi>=DEN:
            raise ArithmeticError("the known strict U=1 bracket was lost")
        for _ in range(80):
            t=(a+b)/2
            if (speed(t).lo if side=="lower" else speed(t).hi)>DEN:a=t
            else:b=t
        return a if side=="lower" else b
    a,b=bracket("lower"),bracket("upper")
    x=union(a,b)
    d=R+L*(U*x+(m-U)*x*x*x*(1-x/2)+L*A*x*x*(F(1,2)-2*x/3+x*x/4))
    ac=(m-U)*(6*x*(1-x)/L)+A*(1-x)*(1-3*x)
    return {"normalized_left_parameter":x.pack(),"s":(F(7,25)+L*x).pack(),
            "D":d.pack(),"A":ac.pack(),"B":(-d*ac).pack(),"U":val(1).pack()}


def add(a,b):
    r=dict(a)
    for k,(x,y) in b.items():
        u,v=r.get(k,(0,0))
        r[k]=(u+x,v+y)
    return r


def scale(a,f):
    return {k:(f*x,f*y) for k,(x,y) in a.items()}


def mul(a,b):
    r={}
    for i,(x,y) in a.items():
        for j,(v,w) in b.items():
            u,z=r.get(i+j,(0,0))
            r[i+j]=(u+x*v-y*w,z+x*w+y*v)
    return r


def harmonic(k,sine=False):
    if sine:return {k:(0,-F(1,2)), -k:(0,F(1,2))}
    return {k:(F(1,2),0),-k:(F(1,2),0)} if k else {0:(F(1),0)}


def hard_series():
    rf=1+T*T
    c1,c2,c3=[harmonic(i) for i in (1,2,3)]
    s1,s2,s3=[harmonic(i,True) for i in (1,2,3)]
    P=[scale(add(c1,scale(c3,-T*T)),1/rf),
       scale(add(s1,scale(s3,T*T)),1/rf),scale(c2,2*T/rf)]
    tangent=[scale(add(scale(s1,-1),scale(s3,T*T)),1/rf),
             scale(add(c1,scale(c3,T*T)),1/rf),scale(s2,-2*T/rf)]
    normal=[scale(c1,-2*T/rf),scale(s1,2*T/rf),scale(harmonic(0),(1-T*T)/rf)]
    return P,tangent,normal


def operation(a,order):
    if order==-1:
        if 0 in a and any(val(w).lo or val(w).hi for w in a[0]):
            raise ArithmeticError("a nonzero constant has no periodic primitive")
        return {k:(y/F(k),-x/F(k)) for k,(x,y) in a.items() if k}
    out=a
    for _ in range(order):
        out={k:(-k*y,k*x) for k,(x,y) in out.items()}
    return out


def explicit_series(cut,tag):
    d=raw(cut["D"])
    m,lam,phase,cz=tag
    if abs(m)<=3:raise ValueError("mode overlaps a hard-frame mean")
    w=(D_H/d if lam=="same_hard_low_modes" else val(F(lam)))
    if w.lo<=0 or w.hi>=DEN:raise ValueError("positive tangent amplitudes required")
    delta=(1-w.sq()).sqrt()
    k=int(phase)
    if not 0<=k<16:raise ValueError("sixteen cyclic phase shifts are supported")
    half=val(F(1,2)).sqrt()
    c8=((1+half)/2).sqrt();s8=((1-half)/2).sqrt()
    first=[(val(1),val(0)),(c8,s8),(half,half),(s8,c8)]
    c,s=first[k%4]
    for _ in range(k//4):c,s=-s,c
    co=add(scale(harmonic(m),c),scale(harmonic(m,True),-s))
    si=add(scale(harmonic(m),s),scale(harmonic(m,True),c))
    p,t,n=hard_series()
    tangent=[add(scale(ti,w),scale(add(mul(co,pi),mul(si,ni)),delta))
             for pi,ti,ni in zip(p,t,n,strict=True)]
    pos=[scale(operation(row,-1),d) for row in tangent]
    pos[2]=add(pos[2],scale(harmonic(0),F(cz)))
    hard=[scale(operation(row,-1),D_H) for row in t]
    return {"S":tangent,"S1":[operation(z,1) for z in tangent],
            "S2":[operation(z,2) for z in tangent],"G":pos,
            "hard_relative":[add(a,scale(b,-1)) for a,b in zip(pos,hard,strict=True)]}


def real_series(series):
    # Real Laurent polynomials. Correlated errors of conjugate coefficients need no subtraction.
    out=[]
    for row in series:
        v={}
        if 0 in row:v[0]=(val(row[0][0]),val(0))
        for k,(a,b) in row.items():
            if k>0:v[k]=(2*val(a),-2*val(b))
        out.append(v)
    return out


def trig_box(quadrant,a,b,nmax):
    """Rational circle, u=tan((phi-quadrant*pi/2)/2) in [a,b]."""
    mid=(a+b)/2
    z=(val((1-mid*mid)/(1+mid*mid)),val(2*mid/(1+mid*mid)))
    for _ in range(quadrant):z=(-z[1],z[0])
    x,y=val(1),val(0)
    ret={0:(x,y)};unit=union(-1,1)
    for k in range(1,nmax+1):
        x,y=x*z[0]-y*z[1],x*z[1]+y*z[0]
        pad=union(-k*(b-a),k*(b-a))
        ret[k]=((x+pad).meet(unit),(y+pad).meet(unit))
    return ret


def evaluate(series,trig):
    return [sum((a*trig[k][0]+b*trig[k][1] for k,(a,b) in row.items()),val(0)) for row in series]


def dot(a,b):
    return sum((x*y for x,y in zip(a,b,strict=True)),val(0))


def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def n2(x):
    return sum((v.sq() for v in x),val(0))


def cauchy(cut,field):
    S,S1,S2,G,gap=(field[k] for k in ("S","S1","S2","G","hard_relative"))
    kk=n2(S1)
    out={"point":G,"hard_displacement":gap,"k2":kk}
    if kk.lo<=DEN:return out
    d,ac,B=(raw(cut[k]) for k in ("D","A","B"))
    c=(kk-1).sqrt()
    k=kk.sqrt()
    q=(dot(S1,S2)/c-dot(cross(S,S1),S2))/kk
    a=(q.sq()+B)/c
    n=[w/k for w in S1];b=cross(S,n)
    P=[(-v+c*w)/k for v,w in zip(n,b,strict=True)]
    N=[(c*v+w)/k for v,w in zip(n,b,strict=True)]
    radius=(a+c+((a-c).sq()+4*q.sq()).sqrt())/(2*d)
    out.update(c=c,q=q,a=a,N=N,P=P,kappa=radius,
               six=[G,P,[d*z for z in S],[a*z/d for z in N],
                    [v+q*w for v,w in zip(S,N,strict=True)],
                    [d*(-v+c*w) for v,w in zip(P,N,strict=True)]])
    return out


def canonical_hard_point(r,cs):
    """Exact core disk position and unit normal in a polar interval."""
    c,s=cs[1];c2,s2=cs[2];c3,s3=cs[3]
    r=val(r);rr=r.sq();cube=r*rr
    pos=[r*c-cube*c3/3,r*s+cube*s3/3,rr*c2]
    normal=[-2*r*c/(1+rr),2*r*s/(1+rr),(1-rr)/(1+rr)]
    return pos,normal


def normal_residual(p,n,q,tau):
    v=[x-y for x,y in zip(q,p,strict=True)]
    h=dot(v,n)
    size=n2(v)
    return size-2*tau*h,size+2*tau*h
