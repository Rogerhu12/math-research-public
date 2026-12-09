"""Arb verification of the actual polynomial disk and Gaussian curvature of the free native radial target."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from flint import arb,ctx
import r940_move_the_actual_complete_killing_cap_with_a_regular_cartesian_material_disk_and_independent_clamped_radial_metric_coefficients as physical
ctx.prec=160
OUT="all-material-jacobian-and-two-radial-function-target-curvature"
def fr(x):return F(float(x))
def ar(q):
    q=F(q)
    return arb(q.numerator)/q.denominator
def span(a,b):return ar((a+b)/2)+arb(0,ar((b-a)/2))
def hull(v):
    a=v[0]
    for b in v[1:]:a=a.union(b)
    return a
def plus(a,b):return [(a[i] if i<len(a) else F(0))+(b[i] if i<len(b) else F(0)) for i in range(max(len(a),len(b)))]
def times(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def scale(a,c):return [c*x for x in a]
def derivative(a):return [i*a[i] for i in range(1,len(a))] or [F(0)]
def ev(a,t):
    b=arb(0)
    for c in a[::-1]:b=b*t+c
    return b
def outward(x,upper):
    y=float(x.upper() if upper else x.lower())
    for k in range(32):
        accept=x<ar(fr(y)) if upper else x>ar(fr(y))
        if accept:return y
        y=float(np.nextafter(y,np.inf if upper else -np.inf))
    raise ArithmeticError("no directed binary64 witness")

class Piecewise:
    def __init__(self,knots,coeff):
        t=list(map(fr,knots));c=list(map(fr,coeff));self.pieces=[]
        if len(t)!=len(c)+4:raise ArithmeticError("incorrect cubic coefficients")
        for k,(a,b) in enumerate(zip(t[:-1],t[1:])):
            if a==b:continue
            h=b-a;v=[[F(i==k)] for i in range(len(t)-1)]
            for d in (1,2,3):
                w=[]
                for i in range(len(t)-d-1):
                    A=[F(0)];B=A
                    if t[i+d]!=t[i]:A=times(v[i],[(a-t[i])/(t[i+d]-t[i]),h/(t[i+d]-t[i])])
                    if t[i+d+1]!=t[i+1]:B=times(v[i+1],[(t[i+d+1]-a)/(t[i+d+1]-t[i+1]),-h/(t[i+d+1]-t[i+1])])
                    w.append(plus(A,B))
                v=w
            p=[F(0)]
            for ci,vi in zip(c,v):p=plus(p,scale(vi,ci))
            d=scale(derivative(p),1/h);dd=scale(derivative(d),1/h)
            self.pieces.append((ar(a),ar(b),ar(h),tuple(tuple(ar(x) for x in row) for row in (p,d,dd))))
    def at(self,t):
        vals=[]
        for l,h,w,p in self.pieces:
            if t>h or t<l:continue
            y=(t-l)/w
            vals.append([ev(v,y) for v in p])
        if not vals:raise ArithmeticError("no spline span")
        return [hull(list(q)) for q in zip(*vals)]

class Target:
    def __init__(self,data,rad):
        ca=data["target"];nb=(len(ca)+1)//2;knots=data["radial_unit_interval_knots"]
        self.A=Piecewise(knots,np.r_[ca[:nb],0.,0.,0.]);self.B=Piecewise(knots,np.r_[ca[0],ca[nb:],0.,0.,0.])
        self.H=Piecewise(rad.b.t,np.r_[data["previous_radial"],0.,0.,0.])
        q=list(map(fr,data["polar_gauge"]))
        self.eta=[list(map(ar,q)),list(map(ar,derivative(q))),list(map(ar,derivative(derivative(q))))]
        self.c=ar(fr(rad.c));self.h1=ar(fr(rad.h1));self.h2=ar(fr(rad.h2))
    def at(self,z):
        eta,et,ett=[ev(p,z-1) for p in self.eta]
        exp=(2*eta).exp();w=1+2*z*et;wp=2*(et+z*ett);v=z*exp
        if not w>0:return w,None
        vp=exp*w;vpp=exp*(2*et*w+wp);sh,shp,shpp=self.H.at(v)
        h=2*self.c.log()+self.h1*(v-1)+self.h2*(v-1)**2/2+sh
        hp=self.h1+self.h2*(v-1)+shp;hpp=self.h2+shpp
        A,Ap,_=self.A.at(z);B,Bp,Bpp=self.B.at(z)
        aa=h+2*eta+2*w.log()+A
        bp=hp*vp+2*et+Bp;ap=hp*vp+2*et+2*wp/w+Ap;bpp=hpp*vp**2+hp*vpp+2*ett+Bpp
        return w,-(-aa).exp()*(3*bp-ap+z*((bp-ap)*bp+2*bpp))

def chart_coefficients(data):
    coef={};labels=data["poly_labels"];ix=[i for i,(axis,*_) in enumerate(labels) if int(axis)!=1]
    if len(ix)!=len(data["material"]):raise ArithmeticError("all material contributions required")
    for i,x in zip(ix,data["material"]):
        ax,m,k,n=labels[i]
        coef.setdefault((int(ax)//2,int(m)),[arb(0) for n in range(4)])[int(k)]=ar(fr(x)/fr(n))
    return coef

def determinant(coeff,x,y):
    z=x*x+y*y;t=2*z-1;w=(1-z)**3;dw=-3*(1-z)**2
    T=(arb(1),t,2*t*t-1,4*t**3-3*t);Td=(arb(0),arb(2),8*t,24*t*t-6)
    re=[arb(1)];im=[arb(0)]
    for m in range(1,8):
        a,b=re[-1],im[-1];re.append(x*a-y*b);im.append(x*b+y*a)
    J=[[arb(1),arb(0)],[arb(0),arb(1)]]
    for (axis,m),coef in coeff.items():
        h=sum(a*b for a,b in zip(coef,T));p=w*h;d=w*sum(a*b for a,b in zip(coef,Td))+dw*h
        if axis==0:val,dx,dy=re[m],m*re[m-1],-m*im[m-1]
        else:val,dx,dy=im[m],m*im[m-1],m*re[m-1]
        J[axis][0]+=p*dx+2*x*d*val;J[axis][1]+=p*dy+2*y*d*val
    return J[0][0]*J[1][1]-J[0][1]*J[1][0]

def main():
    [f]=list(Path("current").rglob(physical.OUT+".npz"));_,_,r=physical.old.load_world()
    with np.load(f) as z:T=Target(z,r);Q=chart_coefficients(z)
    zero,one=F(0),F(1);todo=[(zero,one,zero,one,0)];leaves=0;outside=0;left=0;jlo=1000
    while todo:
        a,b,c,d,h=todo.pop()
        if a*a+c*c>1:outside+=1;continue
        det=determinant(Q,span(a,b),span(c,d))
        if det>ar(F(1,20)):leaves+=1;jlo=min(jlo,outward(det,False));continue
        if h>=24:left+=1;continue
        if h%2==0:
            m=(a+b)/2;todo.extend(((a,m,c,d,h+1),(m,b,c,d,h+1)))
        else:
            m=(c+d)/2;todo.extend(((a,b,c,m,h+1),(a,b,m,d,h+1)))
    print("ENTIRE EXACT CARTESIAN DISK POSITIVE",leaves,outside,left,jlo,flush=True)
    todo=[(zero,one,0)];good=0;leftk=0;klo=1000;khi=-1000;wlo=1000
    while todo:
        a,b,h=todo.pop();w,K=T.at(span(a,b))
        if K is not None and w>ar(F(1,16)) and abs(K)<ar(F(98,100))*ar(F(100,101))**2:
            good+=1;klo=min(klo,outward(K,False));khi=max(khi,outward(K,True));wlo=min(wlo,outward(w,False));continue
        if h>=26:leftk+=1;continue
        m=(a+b)/2;todo.extend(((a,m,h+1),(m,b,h+1)))
    report=dict(actual=48334128394,complete=left==0 and leftk==0,chart_quadrant_leaves=leaves,discarded_outside=outside,
        remaining_chart=left,det_lower=jlo,metric_radial_leaves=good,remaining_metric=leftk,radial_w_lower=wlo,
        K_lower=klo,K_upper=khi,metric_bound="abs(K)<(98/100)*(100/101)^2",chart_bound="det>1/20",
        radial_seam_data_replayed_as_dyadic=[float(r.c),float(r.h1),float(r.h2)])
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":")))
    print("GLOBAL MATERIAL AND FREE ROTATIONAL METRIC CERTIFICATE",json.dumps(report),flush=True)
if __name__=="__main__":main()
