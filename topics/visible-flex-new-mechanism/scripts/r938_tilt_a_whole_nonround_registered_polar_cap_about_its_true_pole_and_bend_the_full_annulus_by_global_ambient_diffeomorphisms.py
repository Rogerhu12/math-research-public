"""Two ambient diffeomorphisms change the cap orientation and the complete intervening spatial surface."""
import numpy as np
from scipy.spatial.distance import cdist
from scipy.stats import qmc
from fractions import Fraction as Q
from flint import arb
import r938_transport_only_the_true_marked_polar_donor_difference_and_fit_the_radial_conformal_factor_of_the_resulting_annulus as patch
import r938_place_the_entire_earlier_wide_cap_using_both_rim_normals_material_phase_and_actual_meridian_path_capacity as registered
a=registered.a

def scalar(x,f,fp,fpp):
    v=[f,fp*x[1],fp*x[2]]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):v.append(fp*x[k]+fpp*x[i]*x[j])
    return np.stack(v)

def product(g,X):
    a=g[...,None]
    return np.stack((a[0]*X[0],a[1]*X[0]+a[0]*X[1],a[2]*X[0]+a[0]*X[2],
        a[3]*X[0]+2*a[1]*X[1]+a[0]*X[3],a[4]*X[0]+a[1]*X[2]+a[2]*X[1]+a[0]*X[4],
        a[5]*X[0]+2*a[2]*X[2]+a[0]*X[5]))

def rotation(c):
    angle=float(np.linalg.norm(c[:2]));axis=np.array([c[0],c[1],0.])/max(angle,1e-300)
    return angle,axis

def rotate(X,c,f=1.):
    angle,n=rotation(c);s=np.sin(angle*f);cc=np.cos(angle*f)
    return X*cc[...,None]+np.cross(n,X)*s[...,None]+np.sum(X*n,axis=-1)[...,None]*n*(1-cc)[...,None]

class Transform:
    def __init__(self,cap,pose,shift,c,options):
        self.c=np.asarray(c);S,H,cut,h,_,_=cap
        co,si=np.cos(pose[0]),np.sin(pose[0]);sx,sy,sz=shift
        self.pole=np.array([co*sx-si*sy+pose[1],si*sx+co*sy+pose[2],H+sz+pose[3]])
        self.target=self.pole+self.c[2:5]
        self.z0,self.z1=options['z_gate']
        self.lo=S*cut+options['collar_buffer'];self.hi=self.target[2]-options['shoulder_guard']
        self.height_floor=1+min(0.,self.c[4])*1.875/(self.z1-self.z0)
        self.scale_floor=min(1.,1+self.c[7])
        # Every meridian of the complete cap has arclength S*cut.
        cap_height_floor=self.pole[2]-S*h+S*h*np.cos(cut)*np.cos(cut/h)
        if min(self.height_floor,self.scale_floor,self.hi-self.lo,cap_height_floor-self.z1,self.z0-options['shoulder_guard'])<=0:
            raise ArithmeticError('The proposed ambient map loses an open hard neighborhood or its positive height map')

    def hard(self,X,N):
        return self.target+rotate(X-self.pole,self.c),rotate(N,self.c)

    def field(self,W):
        c=self.c;Z=W[...,2]
        f,fp,fpp=patch.transition(Z[0],self.z0,self.z1)
        h=scalar(Z,f,fp,fpp);m=scalar(Z,4*f*(1-f),4*fp*(1-2*f),4*(fpp*(1-2*f)-2*fp**2))
        U=W.copy();U[0]-=self.pole;U[...,2]=0
        mid=np.array([c[5],c[6],0.]);B=c[7]*U;B[0]+=mid
        Y=W+h[...,None]*c[2:5]+product(m,B)
        V=Y.copy();V[0]-=self.target
        r=np.linalg.norm(V[0],axis=-1);den=np.maximum(r,1e-12)
        r1=np.sum(V[0]*V[1],axis=-1)/den;r2=np.sum(V[0]*V[2],axis=-1)/den
        radius=[r,r1,r2]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            radius.append((np.sum(V[i]*V[j]+V[0]*V[k],axis=-1)-radius[i]*radius[j])/den)
        radius=np.stack(radius)
        z,d,dd=patch.transition(r,self.lo,self.hi);weight=scalar(radius,1-z,-d,-dd)
        angle,n=rotation(c);D=angle*weight
        R=np.stack([rotate(row,c,weight[0]) for row in V])
        S=np.cross(n,R)
        out=[R[0]+self.target,R[1]+S[0]*D[1,...,None],R[2]+S[0]*D[2,...,None]]
        for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
            out.append(R[k]+S[i]*D[j,...,None]+S[j]*D[i,...,None]+S[0]*D[k,...,None]+np.cross(n,S[0])*(D[i]*D[j])[...,None])
        return np.stack(out)

def envelope(lower,orig,cap,pose,shift,c,phase,M):
    # Feed a pre-rotated/pivoted upper rim to the unchanged directed comparison.
    old=list(map(lambda v:a(float(v)),pose[:4]));wc,wv=old[0].cos(),old[0].sin()
    def yaw(v):return [wc*v[0]-wv*v[1],wv*v[0]+wc*v[1],v[2]]
    pivot=[b+d for b,d in zip(yaw([a(float(x)) for x in shift]),old[1:])]
    pivot[2]+=a(float(cap[1]))
    target=[b+a(float(d)) for b,d in zip(pivot,c[2:5])]
    om=[a(float(c[0])),a(float(c[1])),arb(0)];theta=(om[0]**2+om[1]**2).sqrt()
    if not theta>0:raise ValueError('A fresh tilted cap requires nonzero tilt')
    n=[x/theta for x in om];co,si=theta.cos(),theta.sin()
    def turn(x):
        dp=registered.gate.dot(n,x);cr=registered.gate.cross(n,x)
        return [v*co+t*si+u*dp*(1-co) for v,t,u in zip(x,cr,n)]
    moved=[]
    for X,N in orig:
        X=yaw([v+a(float(d)) for v,d in zip(X,shift)])
        r=[v+d-p for v,d,p in zip(X,old[1:],pivot)]
        moved.append(([v+p for v,p in zip(turn(r),target)],turn(yaw(N))))
    return registered.registered_envelope(lower,moved,cap,[0.]*4,[0.]*3,phase,1.,M)

def span(W,r):
    xx=W[0]
    ds=cdist(xx[0],xx[-1]);haus=float(max(ds.min(axis=0).max(),ds.min(axis=1).max()))
    # A proposed route may choose any angular node at each intermediate ring.
    ids=np.rint(np.linspace(0,len(xx)-1,8)).astype(int);u=np.zeros(len(xx[0]))
    for i,j in zip(ids,ids[1:]):
        d=cdist(xx[i],xx[j]);valid=d<2*r
        ar=np.where(valid,2*r*np.arcsin(np.clip(d/(2*r),0,1)),1e6)
        u=(u[:,None]+ar).min(axis=0)
    return haus,float(u.min())

def samples(o):
    b=np.asarray(o['box']);tr=qmc.Sobol(len(b),scramble=True,seed=o['seed']).random_base2(o['power'])
    return b[:,0]+tr*(b[:,1]-b[:,0])
