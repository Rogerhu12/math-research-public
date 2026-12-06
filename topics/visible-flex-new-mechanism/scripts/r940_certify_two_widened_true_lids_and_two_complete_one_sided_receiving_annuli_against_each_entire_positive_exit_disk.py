"""Interval arrays for the newly changed outer footprint, complete cone and all hard signed pairs."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb,ctx
ctx.prec=110
down=lambda x:np.nextafter(x,-np.inf)
up=lambda x:np.nextafter(x,np.inf)
class I:
    __array_priority__=1000
    def __init__(self,a,b=None):
        self.l=np.asarray(a,dtype=float);self.h=self.l if b is None else np.asarray(b,dtype=float)
    def __add__(self,y):
        y=ival(y);return I(down(self.l+y.l),up(self.h+y.h))
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,y):return self+-ival(y)
    def __rsub__(self,y):return ival(y)+(-self)
    def __mul__(self,y):
        y=ival(y);a=self.l*y.l;b=self.l*y.h;c=self.h*y.l;d=self.h*y.h
        return I(down(np.minimum(np.minimum(a,b),np.minimum(c,d))),up(np.maximum(np.maximum(a,b),np.maximum(c,d))))
    __rmul__=__mul__
    def abs(self):return I(np.maximum(0,np.maximum(self.l,-self.h)),np.maximum(-self.l,self.h))
    def max(self,y):
        y=ival(y);return I(np.maximum(self.l,y.l),np.maximum(self.h,y.h))
    def min(self,y):
        y=ival(y);return I(np.minimum(self.l,y.l),np.minimum(self.h,y.h))
    def sqrt(self):return I(down(np.sqrt(np.maximum(0,self.l))),up(np.sqrt(np.maximum(0,self.h))))
    def sq(self):
        z=self.abs();return I(down(z.l*z.l),up(z.h*z.h))
def ival(x):return x if isinstance(x,I) else I(x)
def q(x):return I(down(float(x)),up(float(x)))
def ar(x):return I(down(float(x.lower())),up(float(x.upper())))
def norm(*v):return sum(ival(z).sq() for z in v).sqrt()
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def sub(v,w):return [x-y for x,y in zip(v,w)]
def sz(k,S):
    # All input integers are exactly representable. Division by the positive exact scale is rounded outward.
    a=np.asarray(k,dtype=float)/S
    return I(down(a),up(a))
CASES=[(2.5151701053012676,4.615744093951264,2.0060486146134133,.56,22,5.59,.086,.459,1.09,.06),
       (2.5198036025709607,4.6029509614521595,2.006083777284908,.42,32,5.486,.243,-.621,1.096,.0042)]
PAIRS=((-1,0,1),(1,0,1),(0,-1,1),(0,1,1),(-1,1,2),(1,-1,2))
def geometry(k):
    L,H,a,c,ang,h,y,z,rad,beta=CASES[k]
    L,H,a,c,h,y,z,rad=map(q,[L,H,a,c,h,y,z,rad])
    ang=arb.pi()*ang/180;b=arb(str(beta));s,t=ar(ang.sin()),ar(ang.cos())
    e=[I(0),t,s];f=[I(-1),I(0),I(0)];g=[I(0),-s,t]
    ce=[h*ee+y*ff+z*gg for ee,ff,gg in zip(e,f,g)]
    return L,H,a,c,h,rad,ar(b.sin()),ar(b.cos()),e,f,g,ce
def lower_ring(k):
    L,H,a,c,h,rad,sn,cs,e,f,g,ce=geometry(k);ell=a+q(.004)
    scale=q(.0001);G=q(1.002);T=q(.0003);side=q(.001);margin=q(.01)
    lo=np.full(8,np.inf)
    for j in range(1024):
        t=(arb(j)/1024).union(arb(j+1)/1024)*2*arb.pi()
        uu=[ar(t.cos())*p+ar(t.sin())*z for p,z in zip(f,g)]
        p=[[o+(rad+i*cs)*u+i*sn*ee for o,u,ee in zip(ce,uu,e)] for i in (-1,0,1)]
        vals=[]
        for i,v,n in PAIRS:
            x,y,z=p[i+1];dx=norm(x,(-y).max(0).max(y-c))-ell-scale
            dz=(z+G).max(0).max(-G-T-side-z)
            vals.append(norm(dx.max(0),dz)-(G+v+2*T)-n-margin)
        x,y,z=p[0];xy=norm(x,y).max(norm(x,y-c))+ell+scale
        dz=(z+G).abs().max((z+G+T+side).abs())
        vals.append(10-norm(xy,dz)-(G-1+2*T)-2-margin)
        vals.append((rad-margin*sn.abs()).sq()-1-sn.sq())
        lo=np.minimum(lo,[float(t.l) for t in vals])
    return lo
def run(path,k,out):
    L,H,a,c,h,rad,sn,cs,e,f,g,ce=geometry(k)
    ell=a+q(.004);G=q(1.002);T=q(.0003);side=q(.001);delta=q(.0001);margin=q(.01)
    with np.load(path) as data:
        S=int(data['support_scale']);i0=data['polar_index'];N=int(data['angular_quadrant_count'])
        K=int(data['cut_count'][k]);V=data['scaled_local_xyz_n'][:,:K];raderr=data['scaled_radius_errors'][:,:K]
        pr=sz(data['price_radius'][:K],S);p=ar(arb.pi()/(4*N))*pr
    ex=L*(sz(raderr[:,:,0],S)+p);en=sz(raderr[:,:,1],S)+q(2.415662)*p
    ph=[(arb(int(j))+arb(1)/2)*arb.pi()/(2*N) for j in i0]
    co=I(np.array([ar(x.cos()).l for x in ph])[:,None],np.array([ar(x.cos()).h for x in ph])[:,None])
    si=I(np.array([ar(x.sin()).l for x in ph])[:,None],np.array([ar(x.sin()).h for x in ph])[:,None])
    xs,ys,z,nx,ny,nz=[sz(V[:,:,j],S) for j in range(6)]
    X=[L*(co*xs-si*ys),L*(si*xs+co*ys),H-L*z]
    nn=[-(co*nx-si*ny),-(si*nx+co*ny),nz];low=np.full(15,np.inf)
    missing=np.zeros(15,int)
    for xsign,ysign in [(1,1),(-1,1),(1,-1),(-1,-1)]:
        P=[];rho=[];zz=[]
        for i in (-1,0,1):
            v=[xsign*(X[0]+i*nn[0]),ysign*(X[1]+i*nn[1]),X[2]+i*nn[2]]
            P.append(v);rho.append(norm(v[0],v[1]));zz.append(v[2])
        vals=[]
        # Every non-bottom lower signed point has rho>=a and z<=j. The lower bottom is a true plane.
        for i,j,n in PAIRS:
            top=norm((a-rho[i+1]).max(0),(zz[i+1]-j).max(0))
            bot=(zz[i+1]+2*G+side+j).max(0)
            vals.append(top.min(bot)-n-ex-abs(i)*en)
        x,y,z=P[0];length=norm(x,y).max(norm(x,y-c))+ell+delta+G-1+T
        vals.append(10-norm(length,(z+1).abs().max((z+2*(G+T)+side-1).abs()))-2-ex-en)
        for i,j,n in PAIRS:
            d=sub(P[j+1],ce)
            v=norm(dot(d,e)-i*sn,norm(dot(d,f),dot(d,g))-rad-i*cs)
            vals.append(v-n-ex-abs(j)*en-margin)
        d=sub(P[0],ce)
        vals.append(10-norm(dot(d,e)+sn,norm(dot(d,f),dot(d,g))+rad-cs)-2-ex-en-margin)
        vals.append(norm((a-rho[1]).max(0),zz[1].max(0)).min((zz[1]+2*G+side).max(0))-2-ex)
        low=np.minimum(low,[np.min(t.l) for t in vals]);missing+=np.array([np.sum(t.l<=0) for t in vals])
    lid=lower_ring(k) if i0[0]==0 else None
    out.mkdir(exist_ok=True,parents=True)
    report=dict(k=k,slab=int(i0[0]),signed_lower=low.tolist(),unresolved_cells=missing.tolist(),
      lower_cone_radius_spectrum=lid.tolist() if lid is not None else None,count=int(4*V.shape[0]*V.shape[1]))
    (out/'new-wider-hard-and-cone.json').write_text(json.dumps(report,separators=(',',':')))
    print('WIDE_LID_REAL_CONE',json.dumps(report,separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
