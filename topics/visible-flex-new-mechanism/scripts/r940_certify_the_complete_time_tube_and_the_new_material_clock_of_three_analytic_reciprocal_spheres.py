"""Enclose every angular and time point of the degree-six radial movie and both marked motions."""
import json,sys,itertools
from pathlib import Path
from fractions import Fraction
import numpy as np
from flint import arb,ctx
from r940_select_roll_material_marks_under_the_certified_continuous_steiner_control_boxes import signed_enclosure


def q(v):return arb(str(v))
def dy(v):
    n,d=float(v).as_integer_ratio()
    return arb(n)/d
def vec(v):return list(map(dy,v))
def dot(v,w):return sum(a*b for a,b in zip(v,w))
def unit(v):
    d=dot(v,v).sqrt();assert d>0
    return [a/d for a in v]
def norm(v):return dot(v,v).sqrt()
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]


def legendre(l,x):
    a=arb(1);da=arb(0);dda=arb(0)
    if l==0:return a,da,dda
    b=x;db=arb(1);ddb=arb(0)
    for n in range(1,l):
        k=2*n+1
        c=(k*x*b-n*a)/(n+1);dc=(k*(b+x*db)-n*da)/(n+1);ddc=(k*(2*db+x*ddb)-n*dda)/(n+1)
        a,da,dda,b,db,ddb=b,db,ddb,c,dc,ddc
    return b,db,ddb


def frame(p,k):
    e=[arb(int(i==k))-p[k]*p[i] for i in range(3)]
    E=unit(e);return E,cross(p,E)


class ThreeWorlds:
    def __init__(self,data,degree):
        self.degree=degree
        self.axes=[vec(u) for u in data[0]['axes']]
        assert all(np.array_equal(x['axes'],data[0]['axes']) for x in data)
        self.weights=[[dy(k) for k in w] for w in zip(*(x['coeff'] for x in data))]
        self.ell=[l for l in range(degree+1) for _ in range(2*l+1)]
        self.centers=[vec(x['center']) for x in data]
    def eval(self,p,k):
        E,F=frame(p,k);out=[[arb(0) for _ in range(6)] for _ in range(3)]
        for c,l,weights in zip(self.axes,self.ell,self.weights):
            z=dot(c,p);vv,v1,v2=legendre(l,z);d,e=dot(E,c),dot(F,c);base=vv-z*v1
            terms=(vv,v1*d,v1*e,base+v2*d*d,v2*d*e,base+v2*e*e)
            for w,st in zip(weights,out):
                for i,val in enumerate(terms):st[i]+=w*val
        return out
    def pos(self,j,p):
        k=min(range(3),key=lambda i:float(abs(p[i]).mid()))
        u=self.eval(p,k)[j][0]
        assert u>0
        return [c+v/u for c,v in zip(self.centers[j],p)]


def track(pts):
    # Check the normalized linear paths for all ten labels plus their stationary saddle.
    lo=arb(10);segs=0
    for a,b in zip(pts,pts[1:]):
        todo=[(Fraction(0),Fraction(1),0)]
        while todo:
            left,right,depth=todo.pop();t=(arb(left.numerator)/left.denominator).union(arb(right.numerator)/right.denominator)
            W=[[x+(y-x)*t for x,y in zip(v,w)] for v,w in zip(a,b)]
            good=True;mn=arb(2)
            for v in W:
                if sum(x**2 for x in v).lower()<=0:good=False;break
            if good:
                U=[unit(v) for v in W]
                for i,pi in enumerate(U):
                    for pj in U[:i]:
                        # Sum squared differences with known nonnegative lower bound.
                        dis=sum(max(arb(0),abs(x-y).lower())**2 for x,y in zip(pi,pj))
                        if not dis>q('1e-9'):good=False;break
                        mn=min(mn,dis.sqrt().lower())
                    if not good:break
            if good:segs+=1;lo=min(mn,lo);continue
            if depth>=24:raise ArithmeticError('angular path collision not separated')
            mid=(left+right)/2;todo.extend(((left,mid,depth+1),(mid,right,depth+1)))
    return lo,segs


def main():
    ctx.prec=160;cfg=json.loads(Path(sys.argv[1]).read_text());parent=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    deg=cfg['degree'];m=cfg['division'];r=q(cfg['tube'])
    data=[np.load(next(parent.rglob(f'analytic-reciprocal-sphere-{deg}-{i}.npz'))) for i in range(3)]
    world=ThreeWorlds(data,deg);lo=[arb(100)]*3;hi=[arb(-100)]*3;A=[arb(0)]*3;W=[arb(0)]*3
    ia=range(m);num=0
    for axis,sgn in itertools.product(range(3),(-1,1)):
        for ix,iy in itertools.product(ia,ia):
            raw=[arb(0)]*3;raw[axis]=arb(sgn*m);raw[(axis+1)%3]=arb(2*ix+1-m);raw[(axis+2)%3]=arb(2*iy+1-m)
            p=unit(raw);a=world.eval(p,(axis+1)%3)
            for j,(u,g,h,s,t,v) in enumerate(a):
                w=(u*u+g*g+h*h).sqrt();k=(abs(s+v)+((s-v)**2+4*t*t).sqrt())/2
                lo[j]=min(lo[j],u.lower());hi[j]=max(hi[j],u.upper());A[j]=max(A[j],k.upper());W[j]=max(W[j],w.upper())
            num+=1
    den=1-arb(deg**2)/m**2
    lower=[((u+v)/2-(v-u)/(2*den)).lower() for u,v in zip(lo,hi)]
    curve=[(r*x/den).upper() for x in A];sup=[(r*x/den).upper() for x in W]
    assert min(lower)>0 and max(curve+sup)<1
    saddle=unit(vec(data[0]['saddle']));ki=min(range(3),key=lambda i:float(abs(saddle[i]).mid()))
    ss=world.eval(saddle,ki);assert max(x[3].upper() for x in ss)<0 and min(x[5].lower() for x in ss)>0
    pts=[[unit(vec(v)) for v in b['marks']]+[saddle] for b in data]
    angular,segments=track(pts)
    X=[[world.pos(j,p) for p in pts[j][:-1]] for j in (0,2)]
    signs=[];k=0
    for sg,weights in zip((1,-1),cfg['measures']):
        n=len(weights);signs.append(signed_enclosure(X[0][k:k+n],X[1][k:k+n],weights,sg));k+=n
    D0=2/lower[0];width=[world.pos(2,unit(vec(p)))[1] for p in data[2]['width']]
    D1=width[0]-width[1]
    assert D0<10*r and D1>D0 and min(signs)>q('.3')*D0
    rep=dict(samples=num,degree=deg,net_den=str(den),U_lower=list(map(str,lower)),radius=str(r),curvature_budget=list(map(str,curve)),
             support_budget=list(map(str,sup)),initial_diameter_upper=str(D0),terminal_width_lower=str(D1),
             hausdorff_gap=str((D1-D0)/2),signed=list(map(str,signs)),required=str(q('.3')*D0),
             path_separation_lower=str(angular),angular_intervals=segments,negative_upper=str(max(row[3].upper() for row in ss)),
             positive_lower=str(min(row[5].lower() for row in ss)))
    print('CERTIFIED WHOLE ANALYTIC RECIPROCAL MOVIE',json.dumps(rep),flush=True)
    (out/'complete-material-clock-tube-and-marked-motion.json').write_text(json.dumps(rep,indent=2))


if __name__=='__main__':main()
