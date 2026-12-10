"""Directed positions and Gauss normals of the actual post-window quintic torus at named material vertices."""
from fractions import Fraction
from functools import lru_cache
import numpy as np
from flint import arb


def exact(x):
    if isinstance(x,arb):return x
    if isinstance(x,(int,np.integer)):return arb(int(x))
    f=x if isinstance(x,Fraction) else Fraction(float(x))
    return arb(f.numerator)/f.denominator


def positive(x):
    if x<=0:return arb(0)
    if x>=0:return x
    return arb(0).union(x.upper())


def time_weight(knots,t,smooth):
    j=int(np.clip(np.searchsorted(knots,float(t),side='right')-1,0,len(knots)-2))
    v=Fraction(float(t));a=Fraction(float(knots[j]));b=Fraction(float(knots[j+1]))
    if not a<=v<=b or b<=a:raise ArithmeticError('clock does not bracket the exact material time')
    u=(v-a)/(b-a)
    return j,(u*u*(3-2*u) if smooth else u)


def weights(z,n):
    x=n*z;k=int(np.floor(float(x.mid())))
    if not abs(x-k)<2:raise ArithmeticError('undecided periodic support neighborhood')
    cells=[]
    for c in range(k-2,k+2):
        lo=max(arb(0),(x-c).lower());hi=min(arb(1),(x-c).upper())
        if hi<lo:continue
        h=lo.union(hi);old={c:arb(1)};lower=None
        for degree in range(1,6):
            if degree==5:lower=old
            old={j:((h+c-j)*old.get(j,arb(0))+(j+degree+1-c-h)*old.get(j+1,arb(0)))/degree
                 for j in range(c-degree,c+1)}
        cell={}
        for j,v in old.items():
            key=(j+3)%n;pv,pd=cell.get(key,(arb(0),arb(0)))
            cell[key]=pv+v,pd+n*(lower.get(j,arb(0))-lower.get(j+1,arb(0)))
        cells.append(cell)
    if not cells:raise ArithmeticError('no periodic cardinal interval')
    result={}
    for j in set().union(*(set(c) for c in cells)):
        pieces=[c.get(j,(arb(0),arb(0))) for c in cells];b,d=pieces[0]
        for w,y in pieces[1:]:b=b.union(w);d=d.union(y)
        result[j]=b,d
    return result


class Coefficients:
    def __init__(self,knots,ticks,den,time,smooth):
        j,h=time_weight(knots,time,smooth)
        self.h=h.numerator;self.s=h.denominator;self.den=int(den)*self.s
        self.a=ticks[j];self.b=ticks[j+1];self.shape=self.a.shape
        if min(self.shape[:2])<1 or self.den<=0:raise ArithmeticError('invalid physical spline table')

    @lru_cache(None)
    def get(self,i,j,k):
        a=self.a[i,j,k];b=self.b[i,j,k]
        if a!=int(a) or b!=int(b):raise ArithmeticError('nonintegral spatial control in an integer table')
        return arb(int(a)*(self.s-self.h)+int(b)*self.h)/self.den

    def evaluate(self,z,channels,derivatives=False):
        u=weights(z[0],self.shape[0]);v=weights(z[1],self.shape[1])
        out=[[arb(0),arb(0),arb(0)] for _ in channels]
        for i,(a,ax) in u.items():
            for j,(b,by) in v.items():
                for k,row in zip(channels,out):
                    s=self.get(i,j,k);row[0]+=a*b*s
                    if derivatives:row[1]+=ax*b*s;row[2]+=a*by*s
        return out


def cross(a,b):
    return [a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3)]


def dot(a,b):return sum((u*v for u,v in zip(a,b)),arb(0))


class Evaluator:
    def __init__(self,world,t):
        self.time=t;g=world.g;ts=world.ts;self.K=Coefficients(ts,world.K,world_den(),t,True)
        locks=g['locks'];self.anchors=[]
        for k,p in zip(locks.labels,locks.q):
            i,j=divmod(int(k),29)
            self.anchors.append([exact(p[0]).union(arb(i)/25),exact(p[1]).union(arb(j)/29)])
        if not self.anchors:raise ArithmeticError('no registered anchors')
        sep=[]
        for i,p in enumerate(self.anchors):
            for q in self.anchors[:i]:
                dist=[x-y for x,y in zip(p,q)]
                sep.append(min((sum(((v-k)**2 for v,k in zip(dist,(a,b))),arb(0))).sqrt().lower()
                               for a in (-1,0,1) for b in (-1,0,1)))
        bound=exact(.028).union(arb(7)/250);ratio=exact(.44).union(arb(11)/25)
        if len(self.anchors)>1:
            cap=min(bound.lower(),(ratio*min(sep)).lower())
            # A two-sided enclosure for the minimum distance needs an upper bound too.
            hs=[]
            for i,p in enumerate(self.anchors):
                for q in self.anchors[:i]:
                    d=[x-y for x,y in zip(p,q)]
                    hs.append(min(sum(((v-k)**2 for v,k in zip(d,(a,b))),arb(0)).sqrt().upper()
                                  for a in (-1,0,1) for b in (-1,0,1)))
            cap=cap.union(min(bound.upper(),(ratio*min(hs)).upper()))
        else:cap=bound
        self.radius=exact(locks.radius).union(cap)
        if not self.radius>0 or (sep and not 2*self.radius<min(sep)):raise ArithmeticError('material anchor disks not disjoint')
        strength=1-min(exact(t),1-exact(t))/(exact(.1).union(arb(1)/10));self.strength=positive(strength)
        cd=int(g['chart_den'])
        self.extra=[Coefficients(ts,c,cd,t,True) for c in reversed(world.layers)]+[Coefficients(k,c,cd,t,False) for k,c in g['extra']]
        self.anchorvals=[[[C.evaluate(p,[k])[0][0] for p in self.anchors] for k in range(2)] for C in self.extra]
        D=g['chart'];old=g['c']
        self.shears=[Coefficients(D['nodes'],c,int(D['denominator']),t,True) for c in D['layers']]
        self.shears.append(Coefficients(old['time'],old['chart'][g['ix']],int(old['chart_denominator']),t,True))
        f=g['f'];i,h=time_weight(f['shift_time'],t,True)
        self.shift=[(1-exact(h))*exact(x)+exact(h)*exact(y) for x,y in zip(f['registered_shift'][i],f['registered_shift'][i+1])]
        M=g['maps'];i,h=time_weight(M['knots'],t,False);den=int(M['denominator'])
        self.b=[((1-exact(h))*int(x)+exact(h)*int(y))/den for x,y in zip(M['centers'][i],M['centers'][i+1])]

    def anchor_mask(self,z,k,C,level):
        add=arb(0);der=arb(0);r2=self.radius**2
        if self.strength==0:return add,der
        for j,p in enumerate(self.anchors):
            d=[x-y for x,y in zip(z,p)];d=[v-int(np.rint(float(v.mid()))) for v in d]
            if any(abs(v).lower()>self.radius.upper() and abs(v).upper()<(1-self.radius).lower() for v in d):continue
            if any(not abs(v)<arb(1)/2 for v in d):raise ArithmeticError('ambiguous periodic material contact')
            w=positive(1-dot(d,d)/r2);v=self.anchorvals[level][k][j]
            add-=self.strength*w**3*v;der+=6*self.strength*w**2*d[k]*v/r2
        return add,der

    def query(self,q):
        z=list(map(exact,q));orientation=arb(1)
        for l,C in enumerate(self.extra+self.shears):
            for k in range(2):
                f,du,dv=C.evaluate(z,[k],True)[0]
                d=du if k==0 else dv
                if l<len(self.extra):
                    a,e=self.anchor_mask(z,k,C,l);f+=a;d+=e
                if not 1+d>0:raise ArithmeticError('positive ordered material shear not enclosed')
                orientation*=(1+d);z[k]+=f
        z=[v+b for v,b in zip(z,self.shift)]
        Y=self.K.evaluate(z,list(range(3)),True);X,U,V=map(list,zip(*Y))
        b=self.b;d=dot(X,X);b2=dot(b,b);w=1-2*dot(X,b)+b2*d
        if not w>0:raise ArithmeticError('world conformal pole not excluded')
        F=[(x-d*y)/w for x,y in zip(X,b)]
        def tangent(v):
            a=2*dot(X,v);dw=-2*dot(v,b)+b2*a
            return [(x-a*y-dw*z)/w for x,y,z in zip(v,b,F)]
        n=cross(tangent(U),tangent(V));norm=dot(n,n).sqrt()
        if not norm>0:raise ArithmeticError('raw physical immersion not enclosed')
        return F+[x/norm for x in n]


def world_den():
    from selected_embedded_reference import DEN
    return DEN
