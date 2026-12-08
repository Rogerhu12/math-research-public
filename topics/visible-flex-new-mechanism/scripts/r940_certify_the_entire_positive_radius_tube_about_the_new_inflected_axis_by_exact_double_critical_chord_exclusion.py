"""Directed centerline curvature, diameter and complete short double-critical chords.
The concluding reach statement concerns a closed tube, not the earlier finite collar."""
import json
import math
from fractions import Fraction
from flint import arb,ctx
import numpy as np
ctx.prec=110
GRID=4096
Q=100000


def q(n,d=1):return arb(n)/d


class J:
    def __init__(self,a,b=0,c=0):
        self.a=arb(a);self.b=arb(b);self.c=arb(c)
    def __add__(self,y):
        if not isinstance(y,J):y=J(y)
        return J(self.a+y.a,self.b+y.b,self.c+y.c)
    __radd__=__add__
    def __neg__(self):return J(-self.a,-self.b,-self.c)
    def __sub__(self,y):return self+-y
    def __rsub__(self,y):return -self+y
    def __mul__(self,y):
        if not isinstance(y,J):y=J(y)
        return J(self.a*y.a,self.b*y.a+self.a*y.b,self.c*y.a+2*self.b*y.b+self.a*y.c)
    __rmul__=__mul__
    def sqrt(self):
        a=self.a.sqrt(); b=self.b/(2*a)
        return J(a,b,(self.c-2*b*b)/(2*a))
    def inv(self):
        a=1/self.a;b=-self.b*a*a
        return J(a,b,2*self.b*self.b*a*a*a-self.c*a*a)
    def sin(self):
        sn,cs=self.a.sin(),self.a.cos()
        return J(sn,cs*self.b,cs*self.c-sn*self.b*self.b)
    def cos(self):
        sn,cs=self.a.sin(),self.a.cos()
        return J(cs,-sn*self.b,-sn*self.c-cs*self.b*self.b)


def frame(t):
    t=J(t,1); ct=t.cos();st=t.sin();c=(2*t).cos();s=(2*t).sin();x=1+c
    b=J(q(4,5));d=J(q(3,20));h=J(q(9,50));rho=J(q(44,25))
    rad=4+x+d*x*x;p=1+2*d*x
    A=24*d-5-17*d*x
    z1=2*b*((1+h)*c+h*(2*c*c-1)); z2=-4*b*(1+h+4*h*c)
    br=2*st*(rad*z2+4*z1*p)
    bt=2*ct*(z1*A+2*(1-c)*p*z2)
    bz=2*ct*(8*(1-c)*p*p-rad*A)
    inv=(br*br+bt*bt+bz*bz).sqrt().inv()
    radial=rad+rho*br*inv; tangential=rho*bt*inv
    return [radial*ct-tangential*st,radial*st+tangential*ct,b*s*(1+h*x)+rho*bz*inv]


def dot(a,b):return sum(x*y for x,y in zip(a,b))


def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def price(a,b):
    # Endpoints are fractions of one turn, and every box is closed.
    lo=q(a.numerator,a.denominator);hi=q(b.numerator,b.denominator)
    t=((lo+hi)/2+arb(0,(hi-lo)/2))*2*arb.pi()
    P=frame(t);V=[z.b for z in P];A=[z.c for z in P];vv=dot(V,V)
    va=cross(V,A); cr=dot(va,va)
    ok=vv>1 and vv<144 and 49*cr<4*vv**3
    return bool(ok),float(vv.upper()),(float(((cr/(vv**3)).sqrt()).upper()) if vv>1 and cr>0 else None)


def snap(vals):
    out=[]
    for v in vals:
        z=round(float(v.mid())*Q)
        if not abs(v*Q-z)<1:raise ArithmeticError('unverified rounding')
        out.append(z)
    return out


def main():
    leaves=0;depth=0;vmax=0;kmax=0;unresolved=[]
    stack=[(Fraction(i,256),Fraction(i+1,256),0) for i in range(256)]
    while stack:
        a,b,h=stack.pop();ok,V,K=price(a,b)
        if ok:
            leaves+=1;depth=max(depth,h);vmax=max(vmax,V)
            if K is not None:kmax=max(kmax,K)
        elif h<16:
            x=(a+b)/2;stack.extend(((a,x,h+1),(x,b,h+1)))
        else:unresolved.append((str(a),str(b)))
    P=[];T=[]
    for j in range(GRID):
        xyz=frame(q(2*j+1,GRID)*arb.pi())
        v=[z.b for z in xyz]; norm=dot(v,v).sqrt()
        P.append(snap([z.a for z in xyz]));T.append(snap([v0/norm for v0 in v]))
    P=np.array(P,dtype=np.int64);T=np.array(T,dtype=np.int64)
    # The rounding ball is <=2/Q, the parameter half width is pi/GRID.
    E=math.ceil(Fraction(12*355*Q,113*GRID))+2
    ET=math.ceil(Fraction(2*12*355*Q,7*113*GRID))+2
    R=349000; boundD=1366000
    maxsq=0; counts=[0,0,0,0];missing=[]
    for i in range(GRID):
        d=P-P[i];ds=np.einsum('ij,ij->i',d,d);maxsq=max(maxsq,int(ds.max()))
        sep=abs(np.arange(GRID)-i);sep=np.minimum(sep,GRID-sep)
        near=sep<=GRID//8
        far=ds>=(2*R+2*E)**2
        # A true double-perpendicular chord must be perpendicular at both ends.
        # Integer Euclidean arithmetics use the 1-norm only as a safe upper bound.
        err=2*E*(Q+2)+(np.sum(abs(d),axis=1)+2*E)*ET
        safeP=abs(d@T[i])>err
        safeQ=abs(np.einsum('ij,ij->i',d,T))>err
        counts[0]+=int(near.sum());counts[1]+=int((~near&far).sum())
        counts[2]+=int((~near&~far&safeP).sum())
        counts[3]+=int((~near&~far&~safeP&safeQ).sum())
        bad=np.flatnonzero(~near&~far&~safeP&~safeQ)
        if len(bad):missing.extend((i,int(j)) for j in bad[:3] if len(missing)<40)
    # Near pairs have a connecting axis arc of length <=12*2pi*(1/8+1/GRID)<pi/(2/7).
    if not Fraction(24)*(Fraction(1,8)+Fraction(1,GRID))<Fraction(7,2):raise ArithmeticError('local arc length')
    result=dict(curvature_leaves=leaves,depth=depth,unresolved=unresolved,
                max_verified_speed_squared=vmax,max_verified_curvature=kmax,
                grid=GRID,Q=Q,integer_position_error=E,tangent_error=ET,
                covered_pairs=counts,total=GRID**2,uncovered=missing,diameter_test=maxsq<=(boundD-2*E)**2,
                actual_diameter_upper=(math.isqrt(maxsq)+1+2*E)/Q,
                axis_radius=3.49,area_tube_radius=1.76,
                passed=(not unresolved and not missing and maxsq<=(boundD-2*E)**2))
    with open('directed-complete-true-axis-and-tube.json','w') as f:json.dump(result,f)
    print('RESULT '+json.dumps(result))


if __name__=='__main__':main()
