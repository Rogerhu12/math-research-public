"""Registered spatial Pythagorean-hodograph shoulders with actual positive arclength.

All scalar controls may be R859 rectangular material/shape jets. Vectors are
three scalar components. The input arclength runs from zero to the actual L.
"""
from math import comb
import numpy as np
from r859_material_two_jets_with_variations import Jet, lift, dot, bernstein, positive_inverse


def add(a,b):
    return tuple(x+y for x,y in zip(a,b,strict=True))


def sub(a,b):
    return tuple(x-y for x,y in zip(a,b,strict=True))


def mul(k,a):
    return tuple(k*x for x in a)


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def unit(a):
    return mul(1/dot(a,a).sqrt(),a)


def numeric(c):
    return [lift(z).value for z in c]


def primitive(coeff):
    n=len(coeff);out=[Jet(0.)]
    for value in coeff:out.append(out[-1]+value/n)
    return out


def elevate(poly):
    n=len(poly)
    return [poly[0]]+[(i*poly[i-1]+(n-i)*poly[i])/n for i in range(1,n)]+[poly[-1]]


def product(a,b):
    n=len(a)-1;m=len(b)-1
    return [sum((comb(n,j)*comb(m,i-j)/comb(n+m,i))*a[j]*b[i-j]
                for j in range(max(0,i-m),min(n,i)+1)) for i in range(n+m+1)]


def psum(*parts):
    return [sum(row,Jet(0.)) for row in zip(*parts,strict=True)]


class PH:
    """Polynomial speed and Cartesian primitive of a single quaternion hodograph."""
    def __init__(self,base,real,imag,length):
        self.length=lift(length)
        nn=psum(*(product(v,v) for v in imag))
        aa=product(real,real)
        vs=psum(*[[q*x for x in u] for q,u in zip(base,imag,strict=True)])
        cx=[[imag[(i+1)%3][j]*base[(i+2)%3]-imag[(i+2)%3][j]*base[(i+1)%3]
             for j in range(len(real))] for i in range(3)]
        self.speed=psum(aa,nn)
        self.arc=primitive(self.speed)
        total=self.arc[-1]
        if np.any(total.value<=0):raise ValueError('nonpositive polynomial arc mass')
        self.factor=self.length/total
        self.position=[]
        for i in range(3):
            avec=product(real,cx[i]);vvec=product(imag[i],vs)
            co=[(a-b)*base[i]+2*(u+v) for a,b,u,v in zip(aa,nn,avec,vvec,strict=True)]
            self.position.append(primitive(co))
        self.offset=tuple(self.factor*c[-1] for c in self.position)
        self.scalar_arc=numeric(self.arc)

    def at(self,arc):
        target=arc/self.factor
        t,receipt=positive_inverse(target,0.,1.,lambda w:bernstein(self.arc,w),
                    lambda w:bernstein(self.speed,w),scalar_primitive=lambda w:bernstein(self.scalar_arc,w))
        return tuple(self.factor*bernstein(c,t) for c in self.position),receipt


class Straight:
    def __init__(self,velocity,length):
        self.v=velocity;self.length=length;self.offset=mul(length,velocity)

    def at(self,arc):
        return mul(arc,self.v),dict(residual=0.,bracket=0.)


def turn(a,b,length,bow):
    # q=(1-h)1+h q_ab + (0,64*t^3*(1-t)^3*bow); its scalar part is strictly positive.
    cosine=dot(a,b);den=(2*(1+cosine)).sqrt()
    qr=(1+cosine)/den;qv=mul(1/den,cross(a,b))
    h=elevate([0.,0.,0.,1.,1.,1.])
    real=[1+v*(qr-1) for v in h]
    imag=[[v*w for w in h] for v in qv]
    for i in range(3):imag[i][3]=imag[i][3]+3.2*bow[i]
    return PH(a,real,imag,length)


def curvature_arc(a,c,length,reverse=False):
    # At t=0 the angular derivative is 2*k*C; total mass is 1+k^2|C|^2/495.
    vec=cross(a,c);g=dot(vec,vec)/495
    k,_=positive_inverse(length,0.,np.asarray(lift(length).value)/2,
             lambda x:2*x*(1+g*x*x),lambda x:2+6*g*x*x,
             scalar_primitive=lambda x:2*x*(1+g.value*x*x))
    w=mul(-k if reverse else k,vec)
    b=[0.,.2,0.,0.,0.,0.]
    if reverse:b=b[::-1]
    return PH(a,[1.]*6,[[v*x for x in b] for v in w],length)


def minimum(v):
    return float(np.min(lift(v).value))


def maximum(v):
    return float(np.max(lift(v).value))


class Shoulder:
    """Use original increasing-s end data. Every dwell/turn length belongs to this same adjusted world."""
    def __init__(self,left,right,length,angular_tangent,*,turn_fractions=None,bows=None):
        pos,a,ac=left;end,b,bc=right;self.pos=tuple(map(lift,pos));self.end=tuple(map(lift,end))
        self.length=lift(length)
        a0=tuple(map(lift,a));b0=tuple(map(lift,b));a=unit(a0);b=unit(b0)
        ac0=tuple(map(lift,ac));bc0=tuple(map(lift,bc))
        ac=sub(ac0,mul(dot(a,ac0),a));bc=sub(bc0,mul(dot(b,bc0),b))
        H=unit(angular_tangent);diff=sub(self.end,self.pos);distance=dot(diff,diff).sqrt()
        r=distance/self.length;d=mul(1/distance,diff)
        if minimum(r)<=0 or maximum(r)>=1:raise ValueError('endpoint separation outside the meridional length')
        n=unit(sub(H,mul(dot(d,H),d)));m=cross(d,n)
        z=(3*r-1)/2;h=(1-z*z).sqrt()
        basis=(n,add(mul(-.5,n),mul(np.sqrt(3.)/2,m)),add(mul(-.5,n),mul(-np.sqrt(3.)/2,m)))
        direction=[d]+[add(mul(z,d),mul(h,v)) for v in basis]
        if turn_fractions is None:fractions=[(1-r)/160]*10
        else:fractions=list(map(lift,turn_fractions))
        if len(fractions)!=10 or any(minimum(v)<=0 for v in fractions):
            raise ValueError('ten strictly positive transition lengths required')
        rest=self.length*(1-sum(fractions,Jet(0.)))
        if minimum(rest)<=0:raise ValueError('no length left for constrained dwells')
        if bows is None:bows=[(0.,0.,0.)]*8
        if len(bows)!=8 or any(len(v)!=3 for v in bows):raise ValueError('eight physical quaternion controls required')
        leng=[self.length*v for v in fractions]
        dirs=[a,H,*direction,d,H,b]
        arcs=[curvature_arc(a,ac,leng[0])]
        for i,w in enumerate(bows):arcs.append(turn(dirs[i],dirs[i+1],leng[i+1],w))
        arcs.append(curvature_arc(b,bc,leng[-1],True))
        net=tuple(sum((t.offset[i] for t in arcs),Jet(0.)) for i in range(3))
        need=mul(1/rest,sub(diff,net))
        u0=(dot(need,d)-z)/(1-z)
        weights=[u0]+[(1-u0)/3+2*dot(need,v)/(3*h) for v in basis]
        if min(map(minimum,weights))<=0:raise ValueError('a required dwell is nonpositive for this actual shape')
        self.segments=arcs[:3]
        for j,v in enumerate(direction):self.segments.extend((Straight(v,rest*weights[j]),arcs[3+j]))
        self.segments.extend(arcs[7:])
        self.edges=[Jet(0.)];self.starts=[self.pos]
        for seg in self.segments:
            self.edges.append(self.edges[-1]+seg.length)
            self.starts.append(add(self.starts[-1],seg.offset))
        self.record=dict(maximum_endpoint_error=max(maximum(abs(z.value)) for z in sub(self.end,self.starts[-1])),
              maximum_total_length_error=maximum(abs((self.edges[-1]-self.length).value)),
              minimum_dwell_fraction=min(map(minimum,weights)),
              minimum_transition_fraction=min(map(minimum,fractions)),maximum_chord_ratio=maximum(r),
              endpoint_velocity_squared_debits=[maximum(abs((dot(v,v)-1).value)) for v in (a0,b0)],
              endpoint_acceleration_projection_debits=[maximum(abs(dot(v,c).value)) for v,c in ((a,ac0),(b,bc0))])

    def at(self,arc):
        s=lift(arc)
        if np.any(s.value<0) or np.any(s.value>self.length.value):
            raise ValueError('requested a point outside the true shoulder')
        out=self.pos;maxerr=0.;bracket=0.
        for i,seg in enumerate(self.segments):
            left,right=self.edges[i:i+2];active=(s.value>=left.value)&(s.value<right.value)
            if i==len(self.segments)-1:active=(s.value>=left.value)|(s.value==self.length.value)
            if not np.any(active):continue
            local=s-left
            local=local.where(active,0.)
            scalar=np.clip(local.value,0.,seg.length.value)
            if i==len(self.segments)-1:scalar=np.where(s.value==self.length.value,seg.length.value,scalar)
            local=Jet(coefficients={**local.c,(0,0,0):scalar})
            offset,rec=seg.at(local)
            candidate=add(self.starts[i],offset)
            out=tuple(v.where(active,z) for v,z in zip(candidate,out,strict=True))
            maxerr=max(maxerr,rec['residual']);bracket=max(bracket,rec['bracket'])
        return out,dict(**self.record,maximum_inverse_residual=maxerr,maximum_inverse_bracket=bracket)
