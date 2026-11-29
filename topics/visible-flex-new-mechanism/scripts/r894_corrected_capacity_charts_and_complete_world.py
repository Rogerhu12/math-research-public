"""Whole-cap finite capacity chart, a hard two-jet correction, and fixed-label world recovery."""
from math import comb,factorial
import numpy as np
from r891_separator_fixed_material_world_and_paths import solve_two
from r894_physical_capacity_and_current_angular_density import ORD,energy_and_curl
from r892_three_component_latitude_metric import gram,average,score

def ramp(x):
    z=np.clip(x,0.,1.);a=(x>0)&(x<1)
    return z**3*(10-15*z+6*z*z),np.where(a,30*z*z*(1-z)**2,0.),np.where(a,60*z*(1-z)*(1-2*z),0.)

def cutoff(v,width):
    a,ad,add=ramp((v-width)/width);b,bd,bdd=ramp((1-width-v)/width)
    return a*b,(ad*b-a*bd)/width,(add*b-2*ad*bd+a*bdd)/width**2

def poly_controls(sp,cells,c):
    out=[]
    coeff=c.reshape(sp.nr,sp.na,2)
    for a,b in zip(cells[:-1],cells[1:],strict=True):
        h=b-a
        T=[np.tensordot(sp.b(a,nu=j),coeff,axes=(0,0))*h**j/factorial(j) for j in range(6)]
        out.append(np.stack([sum(T[j]*comb(i,j)/comb(5,j) for j in range(i+1)) for i in range(6)]))
    return out

def full_box(sp,controls,lo,hi,mid,half):
    h=hi-lo
    def value(ctrl,der):
        V=ctrl[:,0,:].copy() if der==0 else np.zeros_like(ctrl[:,0,:]);err=np.zeros_like(V)
        for k in range(1,sp.band+1):
            shift=k*mid+der*np.pi/2
            a=k**der*ctrl[:,2*k-1,:];b=k**der*ctrl[:,2*k,:]
            V+=a*np.cos(shift)+b*np.sin(shift)
            err+=np.minimum(2.,k*half)*np.hypot(a,b)
        return ((V-err).min(axis=0),(V+err).max(axis=0))
    return value(controls,0),value(5*np.diff(controls,axis=0)/h,0),value(controls,1)

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def factor(c,a):return (min(c*a[0],c*a[1]),max(c*a[0],c*a[1]))
def mul(a,b):
    v=[x*y for x in a for y in b]
    return min(v),max(v)
def sub(a,b):return add(a,factor(-1,b))
def split(a,i):return a[0][i],a[1][i]

def charts_bound(sp,sol,width,angles,subrad,blends,raw=False):
    # The finite Fourier-spline controls have a precise real interpretation;
    # this floating evaluation does not certify conversion or roundoff.
    base=np.unique(np.r_[sp.breaks,width,2*width,1-2*width,1-width])
    cells=np.unique(np.concatenate([np.linspace(a,b,subrad+1) for a,b in zip(base[:-1],base[1:],strict=True)]))
    cc=poly_controls(sp,cells,sol['c'])
    delta=float(sp.parts(1.,0.,sol['c'],[(0,0)])[0][1])
    floors=np.full(len(blends),np.inf)
    for z,(lo,hi,C) in enumerate(zip(cells[:-1],cells[1:],cc,strict=True)):
        if not raw and (hi<=width or lo>=1-width):continue
        chi=(float(min(cutoff(lo,width)[0],cutoff(hi,width)[0])),float(max(cutoff(lo,width)[0],cutoff(hi,width)[0])))
        dc=(0.,1.875/width) if lo<2*width else (-1.875/width,0.) if hi>1-2*width else (0.,0.)
        if raw:
            chi=(1.,1.);dc=(0.,0.);delta=0.
        for j in range(angles):
            val,rv,av=full_box(sp,C,lo,hi,2*np.pi*(j+.5)/angles,np.pi/angles)
            x,sy=split(val,0),split(val,1);X=add((lo,hi),x)
            x1,y1=split(rv,0),split(rv,1);x2,y2=split(av,0),split(av,1)
            xl,xh=X
            turn=(float(ramp(xl)[0]),float(ramp(xh)[0]))
            derivative=(min(float(ramp(xl)[1]),float(ramp(xh)[1])),
                        1.875 if xl<=.5<=xh else max(float(ramp(xl)[1]),float(ramp(xh)[1])))
            e=sub(sy,factor(delta,turn));u1=add(mul(dc,x),mul(chi,x1));u2=mul(chi,x2)
            v1=add(mul(dc,e),mul(chi,sub(y1,factor(delta,mul(derivative,add((1.,1.),x1))))))
            v2=mul(chi,sub(y2,factor(delta,mul(derivative,x2))))
            for n,t in enumerate(blends):
                det=sub(mul(add((1.,1.),factor(t,u1)),add((1.,1.),factor(t,v2))),factor(t*t,mul(u2,v1)))
                floors[n]=min(floors[n],det[0],1.)
    return dict(blends=blends,determinant_lower=floors,radial_cells=cells,angular_cells=angles,
                actual_relative_twist=delta,conversion_and_roundoff_certified=False)

class Chart:
    def __init__(self,sp,sol,width,blend):
        self.sp=sp;self.c=sol['c'];self.B=sol['B'];self.width=width;self.blend=blend
        self.delta=float(sp.parts(1.,0.,self.c,[(0,0)])[0][1])
    def parts(self,v,a):
        h=self.sp.parts(v,a,self.c)
        x=h[0][...,0];b,bd,bdd=ramp(x)
        r=np.array(h)
        # The arrays below are independent from the capacity representation.
        r[0,...,0]-=v;r[0,...,1]-=a+self.delta*b
        r[1,...,0]-=1.;r[2,...,1]-=1.
        for i in [1,2,3,4,5]:r[i,...,1]-=self.delta*bd*h[i][...,0]
        for k,i,j in [(3,1,1),(4,1,2),(5,2,2)]:
            r[k,...,1]-=self.delta*bdd*h[i][...,0]*h[j][...,0]
        w,wd,wdd=[self.blend*np.asarray(z)[...,None] for z in cutoff(v,self.width)]
        g=[w*r[0]+np.stack((v,a),axis=-1),
           w*r[1]+wd*r[0]+[1.,0.],w*r[2]+[0.,1.],
           w*r[3]+2*wd*r[1]+wdd*r[0],w*r[4]+wd*r[2],w*r[5]]
        return g

class Unrepaired:
    def __init__(self,sp,sol):
        self.sp=sp;self.c=sol['c'];self.B=sol['B']
    def parts(self,u,phi):return self.sp.parts(u,phi,self.c)
    
def preimage(chart,u,phi):
    v=u.copy();a=phi.copy();target=np.stack((u,phi),axis=-1)
    for _ in range(35):
        g=chart.parts(v,a);res=g[0]-target;err=np.max(abs(res),axis=-1);mask=err>1.e-13
        if not mask.any():return v,a,g,float(err.max())
        step=solve_two(g[1],g[2],res)
        for k in range(16):
            if not mask.any():break
            indices=np.where(mask);scale=2.**-k
            vv=np.clip(v[indices]-scale*step[indices][...,0],0.,1.)
            aa=a[indices]-scale*step[indices][...,1]
            zz=np.max(abs(chart.parts(vv,aa)[0]-target[indices]),axis=-1)
            ok=zz<err[indices]
            chosen=tuple(t[ok] for t in indices)
            v[chosen]=vv[ok];a[chosen]=aa[ok];mask[chosen]=False
        if mask.any():raise ValueError('finite capacity chart inversion stalled')
    raise ValueError('finite capacity chart inverse residual failed')

def actual(book,world,params,chart,u,phi):
    u,phi=np.broadcast_arrays(u,phi)
    v,a,c,err=preimage(chart,u,phi)
    f=world.read(book,params,v,a)['six']
    ez=np.zeros(v.shape);r=solve_two(c[1],c[2],np.stack((1+ez,ez),axis=-1))
    s=solve_two(c[1],c[2],np.stack((ez,1+ez),axis=-1))
    def diff(z):return f[...,1,:]*z[...,0,None]+f[...,2,:]*z[...,1,None]
    def quad(z,x,y):
        return (z[0]*(x[...,0]*y[...,0])[...,None]+
                z[1]*(x[...,0]*y[...,1]+x[...,1]*y[...,0])[...,None]+
                z[2]*(x[...,1]*y[...,1])[...,None])
    def second(x,y):
        move=solve_two(c[1],c[2],-quad(c[3:],x,y))
        return diff(move)+quad([f[...,k,:] for k in (3,4,5)],x,y)
    m=np.stack((f[...,0,:],diff(r),diff(s),second(r,r),second(r,s),second(s,s)),axis=-2)
    observed=energy_and_curl(f,chart.sp.parts(v,a,chart.c),chart.B)
    return dict(six=m,raw_material_u=v,raw_material_phi=a,inversion_error=err,
                unrepaired_capacity=observed,X=chart.sp.parts(v,a,chart.c,[(0,0)])[0])
