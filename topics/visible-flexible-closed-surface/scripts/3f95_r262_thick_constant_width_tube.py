"""Closed constant-width spine tubes with a fixed thick cross-section and a held inner patch."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb,pi
from pathlib import Path
import struct
import numpy as np

A=F(1,3);D=F(8,3);AMPLITUDE=F(7,50);L=F(1,32);H=F(1,16)
DEN=(1-L)**4-(1-H)**4

def poly(q):
    return [F(comb(4,i))*(-q)**(4-i) for i in range(5)]

def basis(l):
    return [(a-b)/DEN for a,b in zip(poly(L) if l>=L else [F(0)]*5,
                                        poly(H) if l>=H else [F(0)]*5,strict=True)]

def evaluate(p,x):
    return sum(z*x**i for i,z in enumerate(p))

def spectrum(p):
    # f + (d/dtheta)^2 f = f - x f_x + (1-x^2) f_xx.
    return [(1-i*i)*p[i]+((i+2)*(i+1)*p[i+2] if i+2<len(p) else 0)
            for i in range(len(p))]

def bezier(p,l,r):
    a=[sum(c*comb(i,j)*l**(i-j)*(r-l)**j for i,c in enumerate(p) if i>=j)
       for j in range(5)]
    return [sum(F(comb(i,j),comb(4,j))*a[j] for j in range(i+1)) for i in range(5)]

def certificate():
    boxes=[]
    for lo,hi in ((F(0),L),(L,H),(H,F(1))):
        p=spectrum(basis(lo))
        for j in range(64):
            l=lo+(hi-lo)*j/64;r=lo+(hi-lo)*(j+1)/64
            boxes.extend(bezier(p,l,r))
    m=max(map(abs,boxes))
    min_radius=1-AMPLITUDE*m
    if not min_radius>2*A:raise ArithmeticError('The planar reach did not separate the two tubes')
    rigid=AMPLITUDE*(F(1,2)-evaluate(basis(H),F(1,2)))/F(3,2)
    # Common material arclength, any fixed tensor, the inner meridian point with theta=0 at t=1.
    here=1+AMPLITUDE*evaluate(spectrum(basis(H)),F(1))
    e0=(1-A)**2;e1=(1-A/here)**2
    if not 0<e1<e0:raise ArithmeticError('Unexpected actual inner parallel velocity')
    incompat=(e0-e1)/(e0+e1)
    assert A/D==F(1,8) and AMPLITUDE/D==F(21,400) and rigid/D>F(13,1000)
    assert 3*A**2>(D/5)**2 and incompat>F(23,100)
    quantities=dict(spine_radius_lower=min_radius,maximum_absolute_radius_change_per_unit=m,
                    whole_diameter=D,whole_reach=A,reach_over_D=A/D,held_lower=AMPLITUDE,
                    held_over_D=AMPLITUDE/D,held_patch_diameter_squared_lower=3*A**2,
                    euclidean_quotient_lower=rigid,euclidean_quotient_over_D=rigid/D,
                    exact_inner_spine_radius=here,initial_material_E=e0,final_material_E=e1,
                    original_metric_error_lower=(e0-e1)/e0,any_common_metric_error_lower=incompat)
    return {k:dict(exact=str(v),approx=float(v)) for k,v in quantities.items()}

def curve_functions(theta):
    x=np.cos(theta);z=np.abs(x);sgn=np.sign(x);d=float(DEN)
    a=np.maximum(z-float(L),0.);b=np.maximum(z-float(H),0.)
    f=sgn*(a**4-b**4)/d
    fx=4*(a**3-b**3)/d
    fxx=sgn*12*(a*a-b*b)/d
    return f,-np.sin(theta)*fx,f-x*fx+(1-x*x)*fxx

class Tube:
    """Use the same material arclength with its origin on the static patch in each frame."""
    def __init__(self):
        self.th0=pi/2;self.end=5*pi/2
        self.knots=np.unique([self.th0,self.end,*(t for p in (float(L),float(H),-float(L),-float(H))
                      for b in (np.arccos(p),-np.arccos(p)) for k in (0,1,2)
                      if self.th0<(t:=b+2*k*pi)<self.end)])
        self.data=[]
        for l,r in zip(self.knots,self.knots[1:]):
            x=np.cos((l+r)/2);a=abs(x);p=basis(H if a>=float(H) else L if a>=float(L) else F(0))
            if x<0:p=[v*((-1)**(i+1)) for i,v in enumerate(p)]
            self.data.append(np.array(list(map(float,p))))
        self.prefix=[0.]
        for i,(l,r) in enumerate(zip(self.knots,self.knots[1:])):
            self.prefix.append(self.prefix[-1]+self.integral(self.data[i],r)-self.integral(self.data[i],l))
        if abs(self.prefix[-1])>2e-12:raise ArithmeticError('The antiperiodic spine length changed')

    @staticmethod
    def integral(p,theta):
        c=np.cos(theta);s=np.sin(theta)
        prim=[theta,s]
        for k in range(2,5):prim.append(s*c**(k-1)/k+(k-1)*prim[k-2]/k)
        return sum(v*q for v,q in zip(p,prim))

    def arclength(self,theta,t):
        i=min(len(self.data)-1,max(0,int(np.searchsorted(self.knots,theta,side='right'))-1))
        return theta-self.th0+t*float(AMPLITUDE)*(self.prefix[i]+self.integral(self.data[i],theta)
               -self.integral(self.data[i],self.knots[i])+curve_functions(theta)[1])

    def rings(self,u,v,t):
        from scipy.optimize import brentq
        u=np.asarray(u,float);v=np.asarray(v,float)
        if not 0<=t<=1:raise ValueError('Phase outside its fixed interval')
        th=np.array([self.th0 if q%(2*pi)==0 else brentq(lambda z:self.arclength(z,t)-q%(2*pi),
                         self.th0,self.end,xtol=6e-15,rtol=9e-16) for q in u])
        n=np.stack([np.cos(th),np.sin(th)],axis=-1);tan=np.stack([-np.sin(th),np.cos(th)],axis=-1)
        f,fp,rk=curve_functions(th);h=1+t*float(AMPLITUDE)*f
        spine=h[:,None]*n+(t*float(AMPLITUDE)*fp)[:,None]*tan
        pos=np.empty((len(th),len(v),3))
        pos[:,:,:2]=spine[:,None,:]+float(A)*np.cos(v)[None,:,None]*n[:,None,:]
        pos[:,:,2]=float(A)*np.sin(v)
        speed=1+float(A)*np.cos(v)[None,:]/(1+t*float(AMPLITUDE)*rk[:,None])
        return pos,speed*speed

def mesh(path,points):
    n,m,_=points.shape;i,j=np.indices((n,m))
    v=(i*m+j).ravel();east=(((i+1)%n)*m+j).ravel();north=(i*m+(j+1)%m).ravel()
    diag=(((i+1)%n)*m+(j+1)%m).ravel()
    tris=np.concatenate([np.stack((v,east,diag),axis=1),np.stack((v,diag,north),axis=1)])
    edges=np.sort(np.concatenate([tris[:,[0,1]],tris[:,[1,2]],tris[:,[2,0]]]),axis=1)
    unique,count=np.unique(edges,axis=0,return_counts=True)
    if count.min()!=2 or count.max()!=2 or n*m-len(unique)+len(tris)!=0:raise ArithmeticError('The display torus does not close')
    vv=points.reshape(-1,3).astype('<f4')
    if len(np.unique(vv,axis=0))!=len(vv):raise ArithmeticError('Quantization merged vertices')
    q=vv[tris];normal=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
    nn=np.linalg.norm(normal,axis=1)
    if nn.min()<=0:raise ArithmeticError('Degenerate face')
    dtype=np.dtype([('normal','<3f4'),('points','<9f4'),('attr','<u2')]);rec=np.zeros(len(q),dtype)
    rec['normal']=normal/nn[:,None];rec['points']=q.reshape(-1,9)
    with path.open('xb') as f:f.write(b'Thick constant-width tube\0'.ljust(80,b'\0'));f.write(struct.pack('<I',len(q)));f.write(rec.tobytes())
    return dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest(),bytes=path.stat().st_size,
                vertices=len(vv),faces=len(q),edges=len(unique),euler=0)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--meshes',type=Path);o=p.parse_args()
    result=certificate()
    print(json.dumps({'exact_certificate':result,'radial_polynomial_rows':192,'source':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}))
    if o.meshes:
        o.meshes.mkdir(exist_ok=True,parents=True);surface=Tube()
        # Sample a held material neighborhood, including both arc endpoints, on every mesh.
        u=np.unique(np.r_[2*pi*np.arange(192)/192,1/64,2*pi-1/64]);v=2*pi*np.arange(96)/96
        mask=(np.minimum(u,2*pi-u)<=1/64+1e-15)[:,None]&((v>=2*pi/3-1e-14)&(v<=4*pi/3+1e-14))[None,:]
        reference=surface.rings(u,v,0.)[0]
        for k,t in enumerate((0.,.5,1.)):
            points,metric=surface.rings(u,v,t)
            held=float(np.max(np.linalg.norm((points-reference)[mask],axis=-1)))
            if held>2e-13:raise ArithmeticError('A sampled held material point moved')
            report=mesh(o.meshes/f'thick-spine-{k}.stl',points)
            print(json.dumps(dict(t=t,held_material_max=held,**report)))
