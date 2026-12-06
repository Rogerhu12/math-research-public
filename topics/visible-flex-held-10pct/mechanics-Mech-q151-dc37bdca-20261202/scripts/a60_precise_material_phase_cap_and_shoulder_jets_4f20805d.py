"""Decimal evaluation of the original flat cap marker and the constant-warp shoulder."""
from decimal import Decimal as D
import math

PI_DIGITS='3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067982148086513282306647'
ORD=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def exact(x):
    return D.from_float(float(x))


def sincos(x):
    pi=+D(PI_DIGITS)
    x=x%(2*pi)
    if x>pi:x-=2*pi
    if x< -pi:x+=2*pi
    sg=D(1)
    if x>pi/2:x=pi-x;sg=-sg
    if x< -pi/2:x=-pi-x;sg=-sg
    x2=-x*x
    st,ct=x,D(1)
    s,c=st,ct
    for k in range(1,150):
        st*=x2/D((2*k)*(2*k+1))
        ct*=x2/D((2*k-1)*(2*k))
        ss,cc=s+st,c+ct
        if (ss,cc)==(s,c):break
        s,c=ss,cc
    return s,sg*c


def sc_multiple(x,n):
    s,c=sincos(x)
    a,b=D(0),D(1)
    out=[(a,b)]
    for _ in range(n):
        a,b=a*c+b*s,b*c-a*s
        out.append((a,b))
    return out


def rotate(v,angle):
    s,c=sincos(angle)
    return (c*v[0]-s*v[1],s*v[0]+c*v[1],v[2])


def add(*vs):
    return tuple(sum(x) for x in zip(*vs,strict=True))


def scale(v,t):
    return tuple(z*t for z in v)


def spin(v):
    return (-v[1],v[0],D(0))


def subtract(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def marker(q,u,side,inner):
    radius,d=inner/16,inner/3
    s,c=sincos(u)
    x,y=q*c,q*s
    zero=D(0)
    values=[zero]*6
    centers=((1,d,zero),(2,zero,d),(3,-d,zero)) if side==1 else ((4,zero,zero),)
    for j,cx,cy in centers:
        xx,yy=(x-cx)/radius,(y-cy)/radius
        t2=xx*xx+yy*yy
        if not 0<t2<1:continue
        t=t2.sqrt()
        p=2+D(j)/5
        a=t**p
        ap=p*a/t
        app=(p-1)*ap/t
        b=1-t2
        f=a*b**4
        fp=ap*b**4-8*a*t*b**3
        fpp=app*b**4-16*ap*t*b**3+a*(-8*b**3+48*t2*b*b)
        er,et=(xx*c+yy*s)/t,(-xx*s+yy*c)/t
        h=fpp-fp/t
        jet=(radius*radius*f,radius*fp*er,radius*fp*q*et,h*er*er+fp/t,
             h*q*er*et+radius*fp*et,q*q*(h*et*et+fp/t)-radius*fp*q*er)
        for i,v in enumerate(jet):values[i]+=D(side)*v/131072
    return tuple((zero,zero,v) for v in values)


def cap_functions(geo,q,side,inner,outer,polys):
    # The flat part and constant z-pole are invariant under the original rotations.
    if q<=inner:
        return lambda u:marker(q,u,side,inner)
    if q<outer:raise ValueError('Ordinary cap probe is in the cutoff transition')
    rows=[]
    radius=exact(geo.R)
    for axis in range(3):
        tags=sorted(tag for tag in polys if tag[0]==axis and any(polys[tag]))
        modes=[int(tag[1]) for tag in tags]
        vals=[]
        for order in range(3):
            coeff=[]
            for tag in tags:
                row=polys[tag]
                ans=D(0)
                for power in range(len(row)-1,order-1,-1):
                    value=row[power]
                    if tag==(2,0) and power==0:value=0
                    coeff_value=D(int(value.numerator))/D(int(value.denominator))
                    ans=ans*(q/radius)+coeff_value*(math.factorial(power)//math.factorial(power-order))
                coeff.append(ans/radius**order)
            vals.append(coeff)
        rows.append((modes,vals))
    def at(u):
        table=sc_multiple(u,max(m for modes,_ in rows for m in modes))
        out=[]
        for k,j in ORD:
            vector=[]
            for axis,(modes,coeff) in enumerate(rows):
                value=D(0)
                for m,f in zip(modes,coeff[k],strict=True):
                    si,co=table[m]
                    trig=(si,co,-si) if axis==1 else (co,-si,-co)
                    value+=f*(m**j)*trig[j]
                vector.append(value if axis<2 else side*value)
            out.append(rotate(vector,-u))
        return tuple(out)
    return at


def shoulder_function(geo,q,side):
    if not exact(geo.data['lift_width'])<q<3*exact(geo.L)/4:
        raise ValueError('Shoulder test must lie strictly in the original constant-warp, no-lift interval')
    import numpy as np
    knot=geo.data['knots']
    segment=int(np.searchsorted(knot,float(q),side='right')-1)
    # SharedJetQuintic stores function/first/second derivative at each original knot.
    raw=geo.rep.jets
    qa,qb=exact(knot[segment]),exact(knot[segment+1])
    span=qb-qa
    t=(q-qa)/span
    rows=[]
    for j in range(raw.shape[1]):
        y0,d0,dd0=(exact(raw[n,j,segment]) for n in range(3))
        y1,d1,dd1=(exact(raw[n,j,segment+1]) for n in range(3))
        a=y0
        b=d0*span
        c=dd0*span**2/2
        v=y1-a-b-c
        w=d1*span-b-2*c
        z=dd1*span**2-2*c
        coeff=(a,b,c,10*v-4*w+z/2,7*w-15*v-z,6*v-3*w+z/2)
        row=[]
        for order in range(3):
            y=D(0)
            for power in range(5,order-1,-1):
                y=y*t+coeff[power]*D(math.factorial(power)//math.factorial(power-order))
            row.append(y/span**order)
        rows.append(row)
    original=np.stack([geo.rep(np.array([float(q)]),k)[:,0] for k in range(3)],axis=1)
    interp=np.asarray([[float(v) for v in r] for r in rows])
    if not np.allclose(interp,original,rtol=2e-10,atol=5e-9):
        raise ValueError('Different source shoulder quintic or coefficient layout')
    odd=list(map(int,geo.data['odd']))
    even=list(map(int,geo.data['even']))
    e=exact(geo.data['chart_warp'])
    def at(u):
        psi=u
        for _ in range(18):
            si,co=sincos(2*psi)
            new=psi-(psi-e*si/2-u)/(1-e*co)
            if new==psi:break
            psi=new
        si,co=sincos(2*psi)
        den=1-e*co
        pu=1/den
        puu=-2*e*si*pu*pu/den
        table=sc_multiple(psi,max(odd+even))
        def angular(k,j):
            out=[]
            n=len(odd)
            for axis,(modes,cs) in enumerate(((odd,rows[:n]),(odd,rows[n:2*n]),(even,rows[2*n+1:]))):
                value=rows[2*n][k] if axis==2 and j==0 else D(0)
                for m,r in zip(modes,cs,strict=True):
                    ss,cc=table[m]
                    v=(ss,cc,-ss) if axis==1 else (cc,-ss,-cc)
                    value+=r[k]*(m**j)*v[j]
                out.append(value if axis<2 else side*value)
            return tuple(out)
        f,g,du,h,qu,uu=(angular(k,j) for k,j in ORD)
        jets=(f,g,scale(du,pu),h,scale(qu,pu),add(scale(uu,pu*pu),scale(du,puu)))
        return tuple(rotate(v,-u) for v in jets)
    return at


def interpolation_weights(delta,n):
    # The original Fourier source keeps the real part on the signed negative Nyquist bin.
    table=sc_multiple(delta,n//2)
    root=table[-1]
    half=n//2
    return ((1+2*sum(c for s,c in table[1:half])+root[1])/n,
            (-2*sum(k*table[k][0] for k in range(1,half))-half*root[0])/n,
            (-2*sum(k*k*table[k][1] for k in range(1,half))-half*half*root[1])/n)


def interpolated(nodes,weights,k,order):
    return tuple(sum(w[order]*values[k][j] for w,values in zip(weights,nodes,strict=True)) for j in range(3))


def phase_difference(nodes,weights,exact_target):
    old=tuple(interpolated(nodes,weights,j,0) for j in range(6))
    du=interpolated(nodes,weights,0,1)
    qu=interpolated(nodes,weights,1,1)
    uu=interpolated(nodes,weights,0,2)
    consistent=(old[0],old[1],add(du,spin(old[0])),old[3],add(qu,spin(old[1])),
                add(uu,scale(spin(du),2),spin(spin(old[0]))))
    return old,consistent,exact_target
