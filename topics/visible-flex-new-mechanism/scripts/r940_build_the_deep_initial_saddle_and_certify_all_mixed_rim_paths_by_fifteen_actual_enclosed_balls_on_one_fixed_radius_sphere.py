"""A fixed-radius core, deep initial saddle, and complete mixed-boundary distance calibrations."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from flint import arb as A,ctx
import base
from base import rat,box,sq,norm,dot
I=A(1);O=A(0);R=rat(93,200);S=rat(23,25);E=rat(3,50);Q=rat(27,500)
OUT=Path('whole');OUT.mkdir(exist_ok=True)
def parms(t):return 6-17*t/3,10-rat(99,10)*t,rat(323,100)-rat(185,100)*t,-rat(112,100)+rat(60,100)*t,rat(185,100)
base.parms=parms;base.R=R
BALL=[[0,0,-152,143],[-24,72,-152,141],[24,-72,-152,141],[72,48,-140,117],[-72,-48,-140,117],[-96,24,-152,111],[96,-24,-152,111],[48,96,-140,117],[-48,-96,-140,117],[-96,48,-152,113],[96,-48,-152,113],[-96,-24,-152,107],[96,24,-152,107],[-96,-72,-140,103],[96,72,-140,103]]
BALL=[[rat(v,100) for v in row] for row in BALL]
def spin(t):return A.pi()/8+9*t/4
def rot(F,p):
    u=p.cos();s=p.sin();return [u*F[0]-s*F[1],s*F[0]+u*F[1],F[2]]
def neg(t,x,y,order=16):
    l,m,h,cz,b=parms(t);p=E*(2*x).sin();q=-E*(2*y).sin()
    a=(1-sq(m*p)).sqrt();bb=(1-sq(q/m)).sqrt();d=(1-sq(p*q)).sqrt()
    def ell(v,k):
        if not order:return v*box((1-sq(k)).sqrt(),I)
        # |f''| <= 4k^2/.8 + k^4/.8^3 < 3 for f(v)=sqrt(1-k² sin²(2v)).
        z=sum((1-sq(k*(2*v*rat(2*j+1,2*order)).sin())).sqrt() for j in range(order))*v/order
        err=3*abs(v)**3/(24*order**2)
        return z+A(0,err)
    X=[S*ell(x,m*E),S*ell(y,E/m),-h+S*E/2*(m*(1-(2*x).cos())-(1-(2*y).cos())/m)]
    N=[m*p*bb/d,a*q/(m*d),-a*bb/d];return rot(X,spin(t)),rot(N,spin(t))
def up(t,r2,u):
    c=base.cap(t,r2,sq(u.cos()))
    xx=r2.sqrt()*u.cos();yy=r2.sqrt()*u.sin()
    return [xx*c[2],yy*c[3],c[4]],[xx*c[5],yy*c[6],c[7]]
def top(t,s,v):
    l,m,h,cz,b=parms(t);w=base.cap(t,Q**2*s,v)
    if w is None:return False
    x2,y2,fx,fy,fz,nx,ny,nz,d=w
    ax=fx-R*nx;ay=fy-R*ny;az=fz-R*nz-cz
    sup=x2*nx*ax+y2*ny*ay+nz*az;nh=(x2*sq(nx)+y2*sq(ny)).nonnegative_part().sqrt()
    zm=-h+S*E*m+R;beta=zm-cz
    if not(nz>0 and beta<0 and b**2>sq(beta)):return False
    return (sup>rat(1,50) and sup-nh*(b**2-sq(beta)).sqrt()-nz*beta>rat(1,100)
              and fz-R*nz-zm>rat(1,20) and b**2-x2*sq(ax)-y2*sq(ay)-sq(az)>rat(1,50))
def terminal(t,s,v):
    # Both extremal centers exist at every t in [.99,1], and initially along the other axis.
    for t,ax in [(t/100,1),(1-t/100,0)]:
        l,m,h,cz,b=parms(t);w=base.cap(t,Q**2*s,v)
        if w is None:return False
        x2,y2,fx,fy,fz,nx,ny,nz,d=w
        sup=x2*nx*(fx-R*nx)+y2*ny*(fy-R*ny)+nz*(fz-R*nz-cz)
        if not sup-b*([nx,ny][ax])*[x2,y2][ax].nonnegative_part().sqrt()>rat(1,250):return False
        if ax==1 and not sup>rat(1,2):return False
    return True
def lower(t,x,y,star=False):
    l,m,h,cz,b=parms(t)
    if not(m>0 and m*E<1 and E/m<1):return False
    # Symmetry and a centered containing sphere remove the rotation here.
    F,N,v=base.sadd(t,x,y,16 if star else 0)
    off=[F[k]-R*N[k]-(cz if k==2 else 0) for k in range(3)]
    rad=sum(sq(z) for z in off)
    if star:return rad>sq(b) or dot(off,N)>rat(1,200)
    return sq(b)-rad>rat(1,20)
def ballsupper(a,v,_):
    x2,y2,fx,fy,fz,nx,ny,nz,d=base.cap(O,Q**2*a,v)
    x=x2.nonnegative_part().sqrt();y=y2.nonnegative_part().sqrt()
    for ox,oy,oz,rad in BALL:
        if not x2*nx*fx+y2*ny*fy+(fz-oz)*nz-abs(ox)*x*nx-abs(oy)*y*ny>rad:return False
    return True
def ballslower(u,v,_):
    x=6*u-3;y=6*v-3
    F,N=neg(O,x,y,16);z=[a-R*n for a,n in zip(F,N)]
    for ox,oy,oz,rad in BALL:
        if not sum(sq(a-b) for a,b in zip(z,(ox,oy,oz)))>sq(rad-R):return False
    return True
def split2(fun):
    stack=[(0,0,0,0)];ct=0
    while stack:
        ix,iy,level,unused=stack.pop();den=2**level
        tx=box(rat(ix,den),rat(ix+1,den));ty=box(rat(iy,den),rat(iy+1,den));ct+=1
        if fun(tx,ty,None):continue
        if level>18:raise ValueError((ix,iy,level))
        for a in [0,1]:
            for b in [0,1]:stack.append((2*ix+a,2*iy+b,level+1,0))
    return ct
def ballcheck():
    l,m,h,cz,b=parms(O)
    for ox,oy,oz,rad in BALL:
        if not (norm([ox,oy,oz-cz])+rad-R<b and oz>-h+S*E*m+R):raise ValueError('inscribed sphere placement')
    return dict(physical_balls=[[str(x) for x in ss] for ss in BALL],upper=split2(ballsupper),lower=split2(ballslower))
def mark():
    W=[rat(225,1000),rat(65,1000),rat(25,1000),rat(25,1000),rat(66,100)]
    def f(t):
        return [up(t,Q**2,A.pi()*j/8)[0] for j in (4,5,6,7)]+[neg(t,-rat(18,25),rat(3,4),96)[0]]
    a,b=f(O),f(I);M=[sum(w*g[2] for w,g in zip(W,c)) for c in (a,b)]
    cv=lambda i,j:sum(w*p[i]*q[j] for w,p,q in zip(W,a,b))
    A1,B,C,D=cv(0,0),cv(0,1),cv(1,0),cv(1,1)
    nuc=(A1**2+B**2+C**2+D**2+2*abs(A1*D-B*C)).sqrt()
    rms=(sum(w*(dot(p,p)+dot(q,q)) for w,p,q in zip(W,a,b))-sum(m**2 for m in M)-2*(nuc+abs(cv(2,2)-M[0]*M[1]))).sqrt()
    if not rms>rat(1469,1000):raise ValueError(('ten marks',rms))
    return dict(ten_mark_O3=str(rms))
def boundary(t,upper,ids):
    if upper:return [up(t,Q**2,2*A.pi()*int(j)/256)[0] for j in ids]
    ans=[]
    for j in ids:
        edge,k=divmod(int(j),64);f=rat(2*k,64)-1;u=rat(18,25);v=rat(3,4)
        x,y=[(u*f,-v),(u,v*f),(-u*f,v),(-u,-v*f)][edge];ans.append(neg(t,x,y)[0])
    return ans
def rounded(P):
    ar=[]
    for p in P:
        row=[]
        for z in p:
            a=round(float(z.mid())*100000)
            if not abs(z-rat(a,100000))<rat(1,1000):raise ValueError(('node envelope',a,z))
            row.append(a)
        ar.append(row)
    return np.array(ar,dtype=np.int64)
def sectional(P,Q,c,rad):
    vx=[q-p for p,q in zip(P,Q)];dd=norm(vx)
    rel=[o-p for o,p in zip(c,P)];u=dot(vx,rel)/dd
    if not (u>0 and u<dd):return dd
    perp=(sum(sq(x) for x in rel)-u**2).nonnegative_part().sqrt()
    gap=rad-perp
    if not gap>0:return dd
    return (u**2+gap**2).sqrt()+((dd-u)**2+gap**2).sqrt()
def paths(qtr):
    ix=np.arange(qtr*64,(qtr+1)*64);jx=np.arange(256);initial=boundary(O,True,ix);bot=boundary(O,False,jx)
    peak=np.zeros((64,256),dtype=np.int64)
    for j in range(513):
        t=rat(j,512);A=rounded(boundary(t,True,ix));B=rounded(boundary(t,False,jx))
        d=A[:,None]-B[None,:];peak=np.maximum(peak,np.sum(d*d,axis=2))
    # Initial boundary controls consume twice the arc gaps. The joint world
    # temporal Lipschitz constant is <72, and each integer point error <sqrt(3)/1000.
    inflate=72*rat(1,1024)+2*A_pi()*32*Q*(1-Q**2)/256+2*S*rat(3,4)/64+rat(35,10000)
    if not inflate<rat(14,100):raise ValueError(('coverage',inflate))
    weakest=10;min_pair=None
    for i,p in enumerate(initial):
        for j,q in enumerate(bot):
            candidates=[norm([b-a for a,b in zip(p,q)])]
            for *c,r in BALL:candidates.append(sectional(p,q,c,r))
            value=max(float(v.lower()) for v in candidates)
            # The actual certificate compares the Arb bounds directly.
            target=rat(int(peak[i,j])).sqrt()/100000+inflate
            if not any(v>target+rat(1,100) for v in candidates):raise ValueError(('unresolved mixed boundary',qtr,i,j,value,str(target)))
            gap=value-float(target.upper())
            if gap<weakest:weakest=gap;min_pair=(int(ix[i]),j)
    return dict(upper_quarter=qtr,mixed_angular_rectangles=64*256,time_cells=512,uniform_added_price=str(inflate),strict_minimum_excess_above_chords=.01,
                numerical_estimated_minimum_after_full_allowances=weakest,worst_indices=min_pair)
def A_pi():return base.A.pi()

def actual(t):
    l=float(6-17*t/3);m=10-9.9*t;h=3.23-1.85*t;cz=-1.12+.60*t;b=1.85
    rot=np.array([[np.cos(np.pi/8+2.25*t),-np.sin(np.pi/8+2.25*t)],[np.sin(np.pi/8+2.25*t),np.cos(np.pi/8+2.25*t)]])
    d,face=base.uvgrid(72,144);center=np.array([0.,0.,cz]);Rnow=.465
    rr,uu=np.meshgrid(np.linspace(0,.054,49),np.arange(384)*2*np.pi/384,indexing='ij')
    F,N=base.cap_np(rr.ravel(),uu.ravel(),l);sup=np.sum((F-Rnow*N-center)*N,axis=1)
    ratio=np.concatenate([np.max(w@((N/sup[:,None]).T),axis=1) for w in np.array_split(d,90)]);hi=1/np.maximum(ratio,1/b)
    def ht(horizontal):
        target=horizontal@rot;xy=target/.92;eye=np.eye(2)
        for k in range(10):
            p,n=base.snp(xy,m,h,eye);a=p-Rnow*n;g=a[:,:2]-target
            if np.max(np.abs(g))<2e-11:break
            jac=[]
            for v in eye:
                xp,xn=base.snp(xy+v*1e-6,m,h,eye);jac.append((xp[:,:2]-Rnow*xn[:,:2]-a[:,:2])/1e-6)
            U,V=jac;det=U[:,0]*V[:,1]-U[:,1]*V[:,0]
            xy-=np.column_stack((V[:,1]*g[:,0]-V[:,0]*g[:,1],-U[:,1]*g[:,0]+U[:,0]*g[:,1]))/det[:,None]
        p,n=base.snp(xy,m,h,eye);a=p-Rnow*n
        if np.max(np.abs(a[:,:2]-target))>1e-8:raise ValueError('saddle inverse')
        return a[:,2]
    x=center+hi[:,None]*d;mask=x[:,2]<ht(x[:,:2]);v=d[mask];a=np.zeros(len(v));b1=hi[mask].copy()
    for _ in range(35):
        u=(a+b1)/2;x=center+u[:,None]*v;above=x[:,2]>=ht(x[:,:2])
        a=np.where(above,u,a);b1=np.where(above,b1,u)
    hi[mask]=(a+b1)/2;core=center+hi[:,None]*d
    tree=cKDTree(core[face].mean(axis=1));rad=hi+Rnow
    for k in range(9):
        x=center+rad[:,None]*d
        q=[base.correspond_tri(core,face,x[p],tree) for p in np.array_split(np.arange(len(d)),40)]
        ds=np.concatenate([z[0] for z in q]);foot=np.vstack([z[1] for z in q]);nn=(x-foot)/ds[:,None]
        err=ds-Rnow
        if np.max(np.abs(err))<1e-9:break
        rad-=err/np.maximum(.1,np.sum(nn*d,axis=1))
    rr,uu=np.meshgrid(np.linspace(0,.054,65),np.arange(256)*2*np.pi/256,indexing='ij')
    P,PN=base.cap_np(rr,uu,l);a,b1=np.meshgrid(np.linspace(-.72,.72,65),np.linspace(-.75,.75,65),indexing='ij');mat=np.column_stack((a.ravel(),b1.ravel()))
    F,N=base.snp(mat,m,h,rot)
    np.savez_compressed(OUT/'fixed-radius-deep-initial-whole-sphere.npz',world=x,outward=nn,faces=face,core=core,radial_sphere_gauge=d,
           positive_xyz=P,positive_normal=PN,positive_material_r=rr,positive_material_u=uu,saddle_material_xy=mat,saddle_xyz=F,saddle_out=N,t=t)
    return dict(phase=t,world_count=len(x),face_count=len(face),radius_error=float(np.max(np.abs(err))))
def main():
    mode=sys.argv[1]
    if mode=='top':row=base.sweep(top,'top')
    elif mode=='equator':row=base.sweep(terminal,'top')
    elif mode in ('square','star'):row=base.sweep(lower,mode)
    elif mode=='marks':row=mark()
    elif mode=='balls':row=ballcheck()
    elif mode.startswith('path'):row=paths(int(mode[-1]))
    else:row=actual(float(mode))
    print(json.dumps(row,indent=2),flush=True);(OUT/('fixed-radius-'+mode+'.json')).write_text(json.dumps(row,indent=2))
if __name__=='__main__':main()
