"""Solve the scalar Darboux residual and integrate a planar coframe for actual R407 position trials."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.sparse.linalg import splu

HERE=Path(__file__).resolve().parent
def load(name):
    p=importlib.util.spec_from_file_location(name,HERE/(name+'.py'))
    m=importlib.util.module_from_spec(p);p.loader.exec_module(m)
    return m

SEED=load('3f95_strong_unequal_packet_seed')
MARGIN=HERE/'3f95_strong_unequal_packet_cooriented_curvature_margin.cjs'
KEYS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


def dot(a,b):return np.sum(a*b,axis=-1)


class Metric:
    def __init__(self,phases):
        totals=None
        for count,j in enumerate(phases,1):
            _,v,u,a,b,c=j
            rows=np.stack([dot(v,v),dot(v,u),dot(u,u),dot(a,c)-dot(b,b),
                           dot(a,v),dot(a,u),dot(b,v),dot(b,u),dot(c,v),dot(c,u)])
            if totals is None:totals=rows
            else:totals+=rows
        e,f,g,d,av,au,bv,bu,cv,cu=totals/count
        self.e,self.f,self.g=e,f,g
        self.det=e*g-f*f
        self.lower=np.array([[av,au],[bv,bu],[cv,cu]])
        self.inv=np.array([[g,-f],[-f,e]])/self.det
        self.gamma=np.einsum('ijn,kjn->kin',self.inv,self.lower)
        self.kdet=d-av*self.gamma[2,0]-au*self.gamma[2,1]+bv*self.gamma[1,0]+bu*self.gamma[1,1]


def darboux(metric,z):
    _,zx,zy,zxx,zxy,zyy=z.T
    grad=np.stack([zx,zy])
    a,b,c=np.stack([zxx,zxy,zyy])-np.einsum('kin,in->kn',metric.gamma,grad)
    up=np.einsum('ijn,jn->in',metric.inv,grad)
    return a*c-b*b-metric.kdet*(1-np.sum(up*grad,axis=0)),(a,b,c,up)


def coframe(metric,z):
    _,zx,zy,zxx,zxy,zyy=z.T
    av,au=metric.lower[0];bv,bu=metric.lower[1]
    r=np.sqrt(metric.e-zx*zx)
    u=(metric.f-zx*zy)/r
    v=np.sqrt(metric.g-zy*zy-u*u)
    rx=(av-zx*zxx)/r
    ry=(bv-zx*zxy)/r
    ux=(au+bv-zxx*zy-zx*zxy-rx*u)/r
    vx=(bu-zy*zxy-u*ux)/v
    ax=(ux-ry)/v
    ay=(vx+u*ax)/r
    return r,u,v,ax,ay


def single_metric_check(j):
    g=Metric([j]);z=j[:,:,2].T
    ma=darboux(g,z)[0]
    r,u,v,tx,ty=coframe(g,z)
    dx=j[1,:,:2];R=dot(dx,dx)
    def angle(d):return (dx[:,0]*d[:,1]-dx[:,1]*d[:,0])/R
    err=max(abs(tx-angle(j[3])).max(),abs(ty-angle(j[4])).max())
    if err>5e-10 or abs(ma).max()>4e-10:raise ArithmeticError(('Darboux/Coframe fixture',err,abs(ma).max()))
    return [float(abs(ma).max()),float(err)]


def basis(knots,points,d):
    n=len(knots)-6
    k=BSpline(knots,np.eye(n),5)(points,nu=d)
    k[abs(k)<1e-24]=0.
    return sparse.csr_matrix(k)


def scaled_solve(A,b,ridge=1e-10):
    col=np.sqrt(np.asarray(A.power(2).sum(axis=0)).ravel())
    scale=1/np.maximum(col,col.max()*1e-14)
    op=(A@sparse.diags(scale)).tocsc()
    factor=splu((op.T@op+ridge*sparse.eye(op.shape[1],format='csc')).tocsc())
    y=factor.solve(np.asarray(op.T@b))
    return scale[:,None]*y if y.ndim==2 else scale*y


class Space:
    def __init__(self,n):
        w=.0097
        bx=np.unique(np.r_[np.linspace(-.420,.420,2*n+1),-.111,.111])
        by=np.unique(np.r_[np.linspace(-4*w,4*w,4*n+1),w*np.arange(-4,5),.00465,.00505])
        # Multiplicity three retains C2 across the edges of the held rectangle.
        def knots(b,special):
            t=[b[0]]*6
            for v in b[1:-1]:t.extend([v]*(3 if v in special else 1))
            return np.array(t+[b[-1]]*6)
        bx=np.unique(np.round(bx,14));by=np.unique(np.round(by,14))
        self.xk,self.yk=knots(bx,(-.111,.111)),knots(by,(.00465,.00505))
        self.bx,self.by=bx,by
        nx,ny=len(self.xk)-6,len(self.yk)-6
        good=np.zeros((nx,ny),bool);good[3:-3,3:-3]=True
        held=((self.xk[:nx]<.111)&(self.xk[6:]>-.111))[:,None]&((self.yk[:ny]<.00505)&(self.yk[6:]>.00465))[None,:]
        self.ids=np.where((good&~held).ravel())[0]

    def mesh(self,s,shifted):
        def grid(rows,k):
            frac=np.array([.12,.39,.73,.95]) if shifted else np.array([.19,.55,.84])
            x=(rows[:-1,None]+np.diff(rows)[:,None]*frac).ravel()
            return np.unique(np.r_[x,k])
        x=grid(self.bx,[0.,-.171118,.111,.1682,.252,.358865])
        ed=s.WIDTH*np.concatenate([j+np.array([.00357,.00714,.238,.476,.5,.524,.762,.98969,.99286,.99643]) for j in range(-4,4)])
        y=grid(self.by,np.r_[ed,s.H_CENTER,-.00278744,.009594,.0096])
        return x,y

    def matrices(self,x,y):
        ix=[basis(self.xk,x,d) for d in range(3)];iy=[basis(self.yk,y,d) for d in range(3)]
        return [sparse.kron(ix[a],iy[b],format='csr')[:,self.ids] for a,b in KEYS]


def parent(x,y,t):
    code=("const fs=require('fs'),b=require(process.argv[1]),q=JSON.parse(fs.readFileSync(process.argv[2]));"
          "const p=b.create(5)(q.t,q.y,4,5);const f=fs.openSync(process.argv[3],'w');"
          "for(const x of q.x){const a=new Float64Array(p.sample(x).flat(2));fs.writeSync(f,Buffer.from(a.buffer));}fs.closeSync(f);")
    with tempfile.TemporaryDirectory(prefix='dar-xy-') as tmp:
        inp=Path(tmp)/'q.json';out=Path(tmp)/'jets.bin'
        inp.write_text(json.dumps(dict(x=x.tolist(),y=y.tolist(),t=float(t))))
        subprocess.run(['node','-e',code,str(MARGIN),str(inp),str(out)],check=True)
        a=np.fromfile(out,dtype='<f8')
    return np.moveaxis(a.reshape(-1,6,3),1,0)


class Grid:
    def __init__(self,s,space,shifted):
        self.x,self.y=space.mesh(s,shifted)
        self.m=space.matrices(self.x,self.y)
        self.g=Metric((np.asarray(j).reshape(6,-1,3) for j in s.iter_phases(self.x,self.y,s.FROZEN_PHASES,12)))
        self.n=self.m[0].shape[1]

    def position(self,j,c):
        return np.asarray([v+a@c for v,a in zip(j,self.m)])

    def view(self,j,c):
        p=self.position(j,c);_,V,U,A,B,C=p;g=self.g
        e,f,G=dot(V,V),dot(V,U),dot(U,U)
        k=g.f/g.e;d=g.g-k*g.f
        de,df,dg=e-g.e,f-g.f,G-g.g
        h=de/g.e;o=(df-k*de)/np.sqrt(g.e*d);z=(dg-2*k*df+k*k*de)/d
        spec=.5*(abs(h+z)+np.hypot(h-z,2*o))
        N=np.cross(V,U);sa=np.linalg.norm(N,axis=1);N/=sa[:,None]
        l,b,n=dot(A,N),dot(B,N),dot(C,N);H=(l*G-2*b*f+n*e)/(2*sa*sa)
        K=abs(H)+np.sqrt(np.maximum(0,H*H-(l*n-b*b)/(sa*sa)))
        resid=darboux(g,p[:,:,2].T)[0]
        i=np.unravel_index(spec.argmax(),(len(self.x),len(self.y)))
        return dict(gram=float(spec.max()),K=float(K.max()),MA_rms=float(np.sqrt(np.mean(resid**2))),MA_max=float(abs(resid).max()),
                    gram_site=[self.x[i[0]],self.y[i[1]]],EFG=[float(abs(v).max()) for v in (de,df,dg)])


def combine(rows,weights):
    return sum(q.multiply(w[:,None]) for q,w in zip(rows,weights)).tocsr()


def height_step(grid,j,c):
    m=grid.m;g=grid.g;z=grid.position(j,c)[:,:,2].T
    r,(a,b,d,up)=darboux(g,z)
    q=np.array([d,-2*b,a])
    grad=2*g.kdet*up-np.einsum('kn,kin->in',q,g.gamma)
    J=combine(m[1:],list(grad)+list(q))
    reg=[.015*m[3],.008*m[4],.0015*m[5],.12*m[1],.12*m[2]]
    rhs=np.r_[-r,np.zeros(len(r)*len(reg))]
    return scaled_solve(sparse.vstack([J]+reg,format='csr'),rhs)


def reconstruct(grid,j,c):
    p=grid.position(j,c);z=p[:,:,2].T;r,u,v,tx,ty=coframe(grid.g,z)
    vx=p[1,:,:2];norm=dot(vx,vx)
    def derivative(a):return (vx[:,0]*a[:,1]-vx[:,1]*a[:,0])/norm
    angle=np.arctan2(vx[:,1],vx[:,0])
    m=grid.m
    # The fitted angle and the new coordinates are clamped on the entire rim
    # and on the held rectangle. A nonzero curvature of g-dZ^2 leaves a measured
    # least-squares coframe defect instead of an assumed integrable plane field.
    A=sparse.vstack([m[1],m[2]],format='csr')
    dc=scaled_solve(A,np.r_[tx-derivative(p[3]),ty-derivative(p[4])])
    angle+=m[0]@dc
    t=np.stack((np.cos(angle),np.sin(angle)),axis=1);rot=np.stack((-t[:,1],t[:,0]),axis=1)
    e1=r[:,None]*t;e2=u[:,None]*t+v[:,None]*rot
    xy=scaled_solve(A,np.vstack((e1-p[1,:,:2],e2-p[2,:,:2])))
    return xy


def main(n,steps):
    s=SEED.build();space=Space(n);train,hold=[Grid(s,space,v) for v in (False,True)]
    print(json.dumps(dict(stage='Darboux_actual_spaces',dof=len(space.ids),training=[len(train.x),len(train.y)],
                          independent=[len(hold.x),len(hold.y)])),flush=True)
    times=np.array([0.,.37*np.pi,np.pi])
    accepted=[]
    for t in times:
        j=parent(train.x,train.y,t);jh=parent(hold.x,hold.y,t)
        c=np.zeros((len(space.ids),3));start=[train.view(j,c),hold.view(jh,c)]
        print(json.dumps(dict(stage='Darboux_parent',t=t,views=start,single_actual_metric_check=single_metric_check(j))),flush=True)
        old=start
        for step in range(steps):
            dz=height_step(train,j,c)
            trials=[]
            for fac in (0.,.015625,.0625,.25,1.):
                a=c.copy();a[:,2]+=fac*dz
                xy=reconstruct(train,j,a)
                for scl in (.125,.5,1.):
                    v=a.copy();v[:,:2]+=scl*xy
                    row=train.view(j,v)
                    trials.append((row['gram'],row['K'],fac,scl,v,row))
            best=min(trials,key=lambda z:z[0])
            useful=[z for z in trials if z[0]<old[0]['gram']-2e-13 and z[1]<9.033]
            print(json.dumps(dict(stage='Darboux_proposals',t=t,iteration=step,count=len(trials),
                        MA_direction=float(np.linalg.norm(dz)),best_train=best[-1],best_size=list(best[2:4]),qualified=len(useful))),flush=True)
            if not useful:break
            _,_,fac,scl,c,row=min(useful,key=lambda z:z[0]);ind=hold.view(jh,c);old=[row,ind]
            print(json.dumps(dict(stage='Darboux_endpoint_position',t=t,iteration=step,size=[fac,scl],views=old,
                                sha=hashlib.sha256(c.astype('<f8').tobytes()).hexdigest(),controls=c.tolist())),flush=True)

        accepted.append(c.copy())
    for t in np.linspace(0,np.pi,9):
        k=min(np.searchsorted(times,t,side='right')-1,len(times)-2)
        z=(t-times[k])/(times[k+1]-times[k])
        smooth=z*z*z*(10+z*(-15+6*z))
        c=(1-smooth)*accepted[k]+smooth*accepted[k+1]
        jh=parent(hold.x,hold.y,t)
        print(json.dumps(dict(stage='Darboux_complete_time_interpolant',t=float(t),
                    original=hold.view(jh,np.zeros_like(c)),actual=hold.view(jh,c))),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=7);p.add_argument('--steps',type=int,default=2)
    a=p.parse_args();main(a.n,a.steps)
