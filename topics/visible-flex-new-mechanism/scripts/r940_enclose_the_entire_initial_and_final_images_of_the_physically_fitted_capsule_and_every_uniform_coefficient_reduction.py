"""Arb verification of actual global diameter and same-material witness bounds after the stored physical fit."""
import json,time
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import ConvexHull
from flint import arb,ctx
from joint import source
from ambient_basis import WholeAmbientBasis
from capsule import DIST

ctx.prec=100
A=arb
zero=A(0)
one=A(1)
def dy(v):
    n,d=float(v).as_integer_ratio()
    return A(n)/d
def vector(x):return [dy(a) for a in x]
def endpoints(a,b):
    return (a+b)/2+A(0,((b-a)/2).abs_upper())
def mat(v,u):
    return sum((a*b for a,b in zip(v,u)),zero)
def dist(v):return sum((x*x for x in v),zero).nonnegative_part().sqrt()
def trig(v):
    return v.sin(),v.cos()
def bounds(v):return [float(v.lower()),float(v.upper())]
def read_params(t):
    P=A.pi();h=A(1)/10000
    r0=(h/2).cos()+A(0,h*h)
    ac=2*(r0*h+A(0,h**3)+1-(h/2).sin())/r0**2
    dc=(P+h)/r0
    ht=(h*A(1,h*h)+1-(h/2).sin())/r0
    ai=A(153)/100;li=A(654)/100;ki=A(4)/100
    base_area=ai*li+ac*ai**2;length=li-ai*ki+dc*ai
    a,L,K=(ai,li,ki) if t==0 else (one,base_area-ac,base_area+dc-ac-length)
    k=K/(L-3*h)
    return a,L,K,k,ht,h
def raw_box(part,v,w,par):
    a,L,K,k,ht,h=par
    th=(2*v-1)*k*L/2 if part==0 else part*k*L/2
    sn,co=trig(th);origin=[sn/k,2*(th/2).sin()**2/k,zero]
    ur=(2*A.pi())*w;su,cu=trig(ur)
    if part==0: along=zero;circ=a
    else: ph=A.pi()*v/2;circ=a*ph.cos();along=part*a*ph.sin()
    # The true end rolloff contributes at most 2 k h^2 to the center and 1.5 a k h to the frame.
    # The two rounded caps are within .00025 of their radius-a hemispheres in matching cap coordinates.
    extra=2*k*h**2+2*a*k*h+(A(25)/100000 if part else zero)
    error=A(0,extra.abs_upper())
    return [origin[0]+along*co-circ*cu*sn+error,origin[1]+along*sn+circ*cu*co+error,circ*su+error]
def tip(side,par):
    a,L,K,k,ht,h=par;th=side*k*L/2
    sn,co=trig(side*K/2);err=A(0,(2*k*h**2).abs_upper())
    return [th.sin()/k+side*a*ht*co+err,2*(th/2).sin()**2/k+side*a*ht*sn+err,zero]
class Mapper:
    def __init__(self,co,centers,origin):
        self.c=list(map(vector,co));self.centers=list(map(vector,centers));self.origin=vector(origin)
        self.radius=dy(3.1);self.bg=dy(.003);self.cache={}
    def value(self,x):
        # Each kernel is monotone in squared center distance; bound each endpoint separately.
        part=[zero]*3
        bg=self.c[-1]
        total=self.bg
        for ctr,coef in zip(self.centers,self.c[4:-1]):
            q=sum(((v-w)**2 for v,w in zip(x,ctr)),zero)/(self.radius**2)
            ql=q.lower();qu=q.upper()
            if ql>=1:continue
            lo=zero if qu>=1 else (-one/(1-qu)).exp()
            hi=(-one/(1-(ql if ql>0 else zero))).exp()
            f=endpoints(lo,hi)
            total+=f
            for j in range(3):part[j]+=f*(coef[j]-bg[j])
        if not total>0:return None
        return [x[j]+self.c[0][j]+sum(((x[i]-self.origin[i])*self.c[1+i][j]/4 for i in range(3)),zero)+bg[j]+part[j]/total
                for j in range(3)]
def sphere_suggestion(t,c,cc,ori):
    q,u=np.meshgrid(np.linspace(-DIST*.4999,DIST*.4999,64),np.linspace(0,2*np.pi,96,endpoint=False),indexing='ij')
    pts=np.stack([q.ravel(),u.ravel()],1)
    w=source(t,pts);obj=WholeAmbientBasis(w,cc,3.1,origin=ori,linear_scale=4.,background=.003)
    x=w[:,0]+obj.eval(c)[:,0];x=x[ConvexHull(x).vertices]
    p=(x.min(0)+x.max(0))/2
    y0=np.r_[p,np.max(np.linalg.norm(x-p,axis=1))**2+1e-8]
    f=lambda y:y[3]-np.sum((x-y[:3])**2,1);jac=lambda y:np.column_stack([2*(x-y[:3]),np.ones(len(x))])
    sol=minimize(lambda y:y[3],y0,jac=lambda y:np.array([0,0,0,1.]),method='SLSQP',
         constraints=[dict(type='ineq',fun=f,jac=jac)],options=dict(ftol=1e-10,maxiter=90))
    center=np.round(sol.x[:3],8);rad=np.linalg.norm(x-center,axis=1).max()
    return center,float(np.ceil((rad+.075)*1000)/1000)
def verify(t,map_,par,ctr,radius):
    stack=[(part,i,16,j,32) for part in (-1,0,1) for i in range(16) for j in range(32)]
    leaves=0;split=0;max_d=0.;peak=0
    while stack:
        part,i,n,j,m=stack.pop();v=A(2*i+1)/(2*n)+A(0,one/(2*n));u=A(2*j+1)/(2*m)+A(0,one/(2*m))
        y=map_.value(raw_box(part,v,u,par))
        if y is not None:
            ds=dist([x-c for x,c in zip(y,ctr)])
            if ds<radius:
                leaves+=1;max_d=max(max_d,float(ds.upper()));peak=max(peak,max(n,m));continue
        if n*m>2**29:raise ArithmeticError(('failed physical position box',part,i,n,j,m,bounds(ds) if y is not None else 'partition sum'))
        # Axial length in the tube exceeds the cap scale; circle u always spans a full revolution.
        if m*(2 if part==0 else 1)>n:stack.extend([(part,2*i,2*n,j,m),(part,2*i+1,2*n,j,m)])
        else:stack.extend([(part,i,n,2*j,2*m),(part,i,n,2*j+1,2*m)])
        split+=1
    return dict(leaves=leaves,splits=split,largest_bound=max_d,finest_index_denominator=peak)
def main():
    out=Path('result');out.mkdir(exist_ok=True);tic=time.monotonic()
    a=np.load(next(Path('prior').rglob('actual-free-initial-and-later-bending-capsule-surfaces-on-the-complete-registered-material.npz')))
    spheres=[];values=[];original=[];report=[]
    for t,i in ((0.,0),(1.,-1)):
        c=a['coefficients'][i];cc=a['centers'];origin=a['origin']
        mm=Mapper(c,cc,origin);par=read_params(t)
        center,r=sphere_suggestion(t,c,cc,origin)
        # Explicit, fixed rational check radius. The optimizer only proposed the center and radius.
        R=A(round(r*1000))/1000
        v=verify(t,mm,par,vector(center),R)
        raw=[tip(sign,par) for sign in (-1,1)]
        y=[mm.value(p) for p in raw]
        assert None not in y
        original.append([raw[1][j]-raw[0][j] for j in range(3)])
        values.append([y[1][j]-y[0][j] for j in range(3)])
        spheres.append(2*R)
        report.append(dict(t=t,cover=v,center=center.tolist(),diameter_upper=bounds(2*R),raw_poles=[list(map(bounds,p)) for p in raw],moved_poles=[list(map(bounds,p)) for p in y]))
    # Use the same initial supporting line on both endpoints of the coefficient homotopy.
    d=values[0];unit=[x/dist(d) for x in d]
    initial_lo=[mat(unit,original[0]),mat(unit,values[0])]
    final_hi=[dist(original[1]),dist(values[1])]
    initD=[A(9600765)/1000000,spheres[0]]
    finalD=[A(7584643121)/1000000000,spheres[1]]
    mat_margin=[(a-b)/2-3*du/10 for a,b,du in zip(initial_lo,final_hi,initD)]
    image_margin=[(a-d)/2 for a,d in zip(initial_lo,finalD)]
    res=dict(runtime=time.monotonic()-tic,phases=report,initial_projected_pole_chord=list(map(bounds,initial_lo)),
      final_pole_chord_upper=list(map(bounds,final_hi)),material_above_three_tenths_initial_diameter=list(map(bounds,mat_margin)),
      image_diameter_motion_lower=list(map(bounds,image_margin)),
      all_coefficient_scales_macro_certified=all(v>0 for v in mat_margin),
      all_coefficient_scales_image_motion_certified=all(v>0 for v in image_margin),
      scope='Complete images, exact stored coefficients, all intermediate uniform reductions by convexity of image diameter and of the final chord. Reach is a separate condition.')
    (out/'interval-capsule-image-and-material-witnesses.json').write_text(json.dumps(res,indent=2)+'\n')
    print('WHOLE_PHYSICAL_CAPSULE_IMAGE_CERTIFICATE',json.dumps(res),flush=True)
if __name__=='__main__':main()
