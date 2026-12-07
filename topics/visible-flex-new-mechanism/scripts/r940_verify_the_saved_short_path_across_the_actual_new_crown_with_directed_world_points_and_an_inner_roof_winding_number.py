"""Directed proof for one retained 71-edge route; no graph or PDE is solved again."""
import json
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import numpy as np
from flint import arb,ctx,fmpq
ctx.prec=140
def q(x):
    t=F(x);return arb(fmpq(t.numerator,t.denominator))
def nominal(x):return float(x.mid())
def bnd(a,b):return a.union(b)
def length2(x):return sum(v*v for v in x)
def nonnegative_root(a):
    lo=a.lower();hi=a.upper()
    if hi<=0:return arb(0)
    return (lo.sqrt() if lo>0 else arb(0)).union(hi.sqrt())
def add(a,b):return [x+y for x,y in zip(a,b)]
def scale(q0,a):return [q0*x for x in a]
def neg(a):return [-x for x in a]
def diff(a,b):return add(a,neg(b))
def unit(a):return scale(1/length2(a).sqrt(),a)
def M(a):return [-a[0],a[1]]
E=F(47,20);CUT=E+F(7,100);END=E+F(3,125);L=F(31,10);LC=CUT+END;LH=2*LC+L;H=F(51,5)
R=q(F(499,500));S=q(F(3991,1000));CZ=q(F(7803,2500));rr=q(F(9979996,10000000))
eps=q(F(2,10**18));K=q(F(99,100));P=(K*q(E)).tanh();ee=F(9,1000)
def clip(d,which):
    if which==0:return d
    if which==3:return q(E)
    t=(d-q(E))*50
    v=2*t if which==1 else 2*t-1
    z=v**3*(1-v/2)
    c=t-q(F(3,4))*z if which==1 else q(F(1,8))-(t-q(F(1,2)))/2+z/4
    return q(E)+c/50

def native(absx,lam):
    # absx is exact rational. Integrate the short C2 transition with directed
    # rectangle enclosures. The long inner and outer primitives are exact.
    vv=K*q(min(absx,E));beta=(1-lam**2).sqrt();sh=vv.sinh()
    a=(beta*(beta*sh).asinh()+lam*(lam*sh/(1+(beta*sh)**2).sqrt()).atan())/K
    z=lam*vv.cosh().log()/K
    cuts=(E,E+F(1,100),E+F(1,50))
    def tangent(d,which):
        v=lam*(K*clip(d,which)).tanh()
        return [(1-v**2).sqrt(),v]
    for idx,(left,right) in enumerate(zip(cuts,cuts[1:]),1):
        dx=min(absx,right)-left
        if dx<=0:continue
        for j in range(32):
            lo=left+dx*j/32;hi=left+dx*(j+1)/32
            dxz=tangent(bnd(q(lo),q(hi)),idx)
            a+=q(dx/32)*dxz[0];z+=q(dx/32)*dxz[1]
    i=0 if absx<=cuts[0] else (1 if absx<=cuts[1] else (2 if absx<=cuts[2] else 3))
    tt=tangent(q(absx),i)
    if absx>cuts[-1]:
        da=q(absx-cuts[-1]);a+=da*tt[0];z+=da*tt[1]
    return a,z,tt[0],tt[1]

def Sclock(t,i):
    if i==1:return (t-q(ee/2))/q(1-ee)
    x=t/q(ee) if i==0 else (1-t)/q(ee)
    v=q(ee)*x**4*(q(F(5,2))-3*x+x**2)/q(1-ee)
    return v if i==0 else 1-v

class Turn:
    def __init__(self,a,b):
        self.a=a;self.d=b-a;self.length=q(F(128,125))*abs(self.d)/q(1-ee)
    def field(self,t):
        cuts=(F(0),ee,1-ee,F(1));d=[arb(0),arb(0)]
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            hi=min(b,t)
            if hi<=a:continue
            if i==1:
                p=self.a+self.d*Sclock(q(a),i);j=self.a+self.d*Sclock(q(hi),i)
                sc=self.length*q(1-ee)/self.d
                d=add(d,[sc*(j.sin()-p.sin()),sc*(p.cos()-j.cos())])
            else:
                for v in range(48):
                    lo=a+(hi-a)*v/48;up=a+(hi-a)*(v+1)/48
                    # The true angle clock increases on each ramp.
                    v0=Sclock(q(lo),i);v1=Sclock(q(up),i)
                    w=self.a+self.d*bnd(v0,v1)
                    d=add(d,scale(self.length*q(up-lo),[w.cos(),w.sin()]))
        i=0 if t<=ee else (1 if t<=1-ee else 2)
        w=self.a+self.d*Sclock(q(t),i)
        return d,[w.cos(),w.sin()]

class Longitude:
    def __init__(self,l):
        self.lam=q(l);self.h=self.lam*P;self.c=(1-self.h**2).sqrt()
        ac,zc,*_=native(CUT,self.lam);ae,ze,*_=native(END,self.lam)
        self.eta=self.c*ac+self.h*zc+q(L/2)
        d=self.eta+self.c*ae-self.h*ze;z=self.h*ae+self.c*ze
        phi=2*self.h.asin();rel=phi/(2*P.asin());psi=q(F(21,50))*rel;b=q(F(7,20))*rel
        turns=[Turn(a,c) for a,c in ((phi,psi),(psi,arb.pi()+b),(arb.pi()+b,arb.pi()))]
        ev=[t.field(F(1)) for t in turns]
        spare=q(H)-sum(t.length for t in turns)
        D=(spare*b.cos()-d-sum(x[0][0] for x in ev))/(b.cos()+psi.cos())
        self.segments=[];x=[d,z]
        for i,t in enumerate(turns):
            self.segments.append((t.length,t,x));x=add(x,ev[i][0])
            if i<2:
                dline=(D,spare-D)[i];tv=ev[i][1]
                self.segments.append((dline,tv,x));x=add(x,scale(dline,tv))
        self.lengths=[q(LC),q(L),q(LC)]+[v[0] for v in self.segments]+[v[0] for v in self.segments[::-1]]
        self.starts=np.r_[0.,np.cumsum([nominal(i) for i in self.lengths])]
    def hard(self,s,mirror):
        a,z,ap,zp=native(abs(s),self.lam)
        if s<0:a=-a;zp=-zp
        x=[self.c*a+self.h*z-self.eta,-self.h*a+self.c*z]
        t=[self.c*ap+self.h*zp,-self.h*ap+self.c*zp]
        return (M(x),neg(M(t))) if mirror else (x,t)
    def loc(self,j,u):
        if j in (0,2):
            return self.hard(LC*(u if j==0 else 1-u)-END,j==2)
        if j==1:
            x,_=self.hard(CUT,False)
            return [x[0]+q(L*u),x[1]],[q(1),q(0)]
        j-=3;mirror=j>=5
        if mirror:j=9-j;u=1-u
        le,tr,x=self.segments[j]
        if isinstance(tr,Turn):step,t=tr.field(u)
        else:t=tr;step=scale(le*q(u),t)
        X=add(x,step)
        return (M(X),neg(M(t))) if mirror else (X,t)
    def nearest_label(self,l):
        j=int(np.clip(np.searchsorted(self.starts,l,side='right')-1,0,len(self.lengths)-1))
        u=(l-self.starts[j])/(self.starts[j+1]-self.starts[j])
        return j,F(round(np.clip(u,0,1)*10**8),10**8)

def inner(C,T):return add(C,scale(R,[-T[1],T[0]]))
def roof(p):
    z=p[1]-CZ;y=(S**2-p[0]**2-z**2).sqrt()
    if not y>0:raise ArithmeticError('roof must have a regular positive square root')
    return [p[0],y,p[1]],[p[0]/S,y/S,z/S]

def boundary_cert(obj,points):
    # Certified homotopy to a rational polygon. The speed of the inner curve
    # is bounded by 1+.998 on every piece. Each arc lies in its midpoint ball.
    vertices=[];midballs=[]
    for j,le in enumerate(obj.lengths):
        n=int(np.ceil(float(le.upper())/.030))+1
        for k in range(n):
            x,t=obj.loc(j,F(k,n));y,v=obj.loc(j,F(2*k+1,2*n))
            p=inner(x,t);c=inner(y,v)
            regular=[F(round(nominal(a)*10**8),10**8) for a in p]
            er=sum(abs(a-q(b)).upper() for a,b in zip(p,regular))
            if not er<q(F(1,2000)):raise ArithmeticError(('wide rational boundary vertex',j,k,str(er),[str(a) for a in p],[str(a) for a in regular]))
            vertices.append(regular);midballs.append((c,(1+R)*le/q(2*n)+q(F(1,2000))))
    minimum=None;minimum_w=999
    for arr in points:
        p=[q(x) for x in arr]
        current=min((length2(diff(p,c)).sqrt()-rad).lower() for c,rad in midballs)
        if not current>0:raise ArithmeticError(('roof near homotopy',arr,str(current)))
        minimum=current if minimum is None or current<minimum else minimum
        # Exact winding of a rational polygon using the positive 1-axis ray.
        wind=0
        for a,b in zip(vertices,vertices[1:]+vertices[:1]):
            cross=(b[0]-a[0])*(arr[1]-a[1])-(b[1]-a[1])*(arr[0]-a[0])
            if a[1]<=arr[1]<b[1] and cross>0:wind+=1
            if b[1]<=arr[1]<a[1] and cross<0:wind-=1
        if abs(wind)!=1:raise ArithmeticError(('exterior spherical material point',wind))
        minimum_w=min(minimum_w,abs(wind))
    return len(vertices),str(minimum),minimum_w

def main():
    z=np.load('retained.npz');pieces=z['0-2_part'];p1=z['0-2_p1'];p2=z['0-2_p2']
    obj=Longitude(F(261125,262144));term=Longitude(F(1,50));points=[];labels=[];roofxy=[]
    for i,(section,l,v) in enumerate(zip(pieces,p1,p2)):
        if section=='roof':
            coords=[F(float(l)),F(float(v))];roofxy.append(coords);p,n=roof([q(k) for k in coords])
            X=add(p,scale(R,n));labels.append([section,*map(str,coords)])
        elif section=='mark':
            # Real first and last material marks: native x=-E and its mirror.
            c,t=obj.hard(-E,i==len(pieces)-1);X=[c[0],q(0),c[1]]
            labels.append([section,str(-E),str(i==len(pieces)-1)])
        else:
            j,u=obj.nearest_label(l);c,t=obj.loc(j,u);p=inner(c,t);P0,n1=roof(p)
            if section=='wall':
                y=q(F(float(v)))
                if not (y>=0 and y<P0[1]):raise ArithmeticError(('wall endpoint',i,str(y),str(P0[1])))
                X=[c[0],y,c[1]];labels.append([section,int(j),str(u),str(F(float(v)))])
            elif section=='fan':
                n0=[t[1],q(0),-t[0]];cc=sum(a*b for a,b in zip(n0,n1));phi=cc.acos()
                # Choose an exact fraction of the true fan angle; the stored
                # finite angle is used solely to choose this rational station.
                fraction=F(round(np.clip(float(v)/nominal(phi),0,1)*10**8),10**8)
                tt=phi*q(fraction);V=scale(1/phi.sin(),diff(n1,scale(cc,n0)))
                X=add(P0,scale(R,add(scale(tt.cos(),n0),scale(tt.sin(),V))))
                labels.append([section,int(j),str(u),str(fraction)])
            else:raise ValueError(section)
        if not all(a.is_finite() for a in X):raise ArithmeticError(('nonfinite point',i))
        points.append(X)
    vert,clear,winding=boundary_cert(obj,roofxy)
    bounds=[];maximum=q(0)
    for a,b in zip(points,points[1:]):
        chord=length2(diff(a,b)).sqrt()+2*eps
        if not chord<2*rr:raise ArithmeticError(('outside reach comparison',str(chord)))
        bounds.append(2*rr*(chord/(2*rr)).asin())
        if chord.upper()>maximum:maximum=chord.upper()
    total=sum(bounds);x1,_=term.hard(-E,False);x2,_=term.hard(-E,True)
    lower=length2(diff(x1,x2)).sqrt()
    xi=(q(F(999999,1000001))).sqrt()
    if not (total<q(F(123,10)) and lower>q(F(1263,100)) and total/xi<lower):raise ArithmeticError(('conclusion',str(total),str(lower)))
    report=dict(path_upper=str(total.upper()),terminal_lower=str(lower.lower()),common_ppm_path_upper=str((total/xi).upper()),
        gap=str((lower-total/xi).lower()),max_chord=str(maximum),points=len(points),roof_points=len(roofxy),polygon_vertices=vert,
        roof_homotopy_clearance=clear,winding=winding,source='retained 652-longitude Dijkstra graph; verification only')
    out=Path('out');out.mkdir(exist_ok=True)
    (out/'directed-crown-actual-path.json').write_text(json.dumps(dict(report=report,labels=labels,xyz=[[str(x) for x in p] for p in points],
        BLW=[str(v) for v in bounds]),indent=2))
    print('DIRECTED_ACTUAL_CROWN_SHORT_PATH',json.dumps(report),flush=True)
if __name__=='__main__':main()
