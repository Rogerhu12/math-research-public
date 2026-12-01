"""A physical two-ended meridian BVP between the moving collar and the registered D2 equatorial cut."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import BSpline, PchipInterpolator
from scipy.linalg import solve
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation


def library(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


W=library('3f95_strong_waist_moving_collar_complete_positions')
D2_ID='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e'
HERMITE=W.F.HERMITE.T


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Donors:
    def __init__(self,folder,physical,upper,time):
        d=json.loads((folder/'manifest.json').read_text())
        if d['coefficient']!=D2_ID or d['shape']!=[217,3,3,41] or any(sha(folder/f)!=d[k] for f,k in [('knots.bin','knots'),('physical.bin','rows')]):
            raise ValueError('inconsistent registered physical outer inlet')
        self.physical=W.load_family(physical);self.reference=self.physical.original
        self.row=np.fromfile(folder/'physical.bin',dtype='<f8').reshape(d['shape'])[-1]
        self.cut=float(np.fromfile(folder/'knots.bin',dtype='<f8')[-1])
        self.upper=upper;self.time=time
        self.inner=self.physical.state(time*np.pi/3).sleeves[0]
        self.rb=float(self.inner.radii[-1]);self.leftmetric=W.R.WaistMetric()
        self.rightchart=0 if upper else 5
        self.native_sign=-1 if upper else 1
        self.placed=np.zeros(6)
        grid=np.linspace(self.rb,1.12,1025)
        E,G,_,left_K=self.leftmetric.parts(grid)
        ls=cumulative_simpson(E,x=grid,initial=0)
        v=np.unique(np.r_[np.linspace(0,self.cut,4097),.045])
        x=1-v if upper else v
        target,gamma,kg=self.reference.geometry(self.rightchart,x,np.array([.163]))
        sp=np.sqrt(target[:,0,0,0])
        rs=ls[-1]+cumulative_simpson(sp,x=v,initial=0)
        # One actual target evaluated on both charts, with the native corner included.
        self.ss=np.r_[ls,rs[1:]];self.ff=np.r_[G,np.sqrt(target[1:,0,1,1])]
        self.length=float(rs[-1]);self.fv=PchipInterpolator(self.ss,self.ff)
        self.right_speed=float(sp[-1]);self.right_speed_v=self.native_sign*float(gamma[-1,0,0,0])*sp[-1]
        self.left_speed=float(E[0])
        self.left_speed_r=float(self.leftmetric.E.deriv()((self.rb-W.R0)/self.leftmetric.length)/(2*E[0]*self.leftmetric.length))
        self.chart_split=ls[-1]/self.length
        self.Kg=PchipInterpolator(self.ss,np.r_[left_K,kg[1:,0]])
        cond=np.r_[left_K,kg[1:,0]]>1e-10
        bounds=np.flatnonzero(np.diff(np.r_[False,cond,False].astype(int))).reshape(-1,2)
        a,b=self.traces(np.linspace(.031,2*np.pi+.031,41,endpoint=False))
        def orientation(data):
            n=np.cross(data[1,0],data[0,1]);n/=np.linalg.norm(n,axis=1)[:,None]
            # In a positive Gaussian curvature zone every normal section has the same sign.
            q=np.sum(n*data[0,2],axis=1);return 1 if np.median(q)>0 else -1
        self.end_signs=[orientation(a),orientation(b)]
        self.positive_components=[(float(self.ss[i]),float(self.ss[j-1]),self.end_signs[0 if m==0 else 1])
                                  for m,(i,j) in enumerate(bounds)]
    def orientation(self,s):
        distances=np.asarray([np.maximum(np.maximum(a-s,s-b),0.) for a,b,_ in self.positive_components])
        sign=np.asarray([q for _,_,q in self.positive_components])[distances.argmin(axis=0)]
        return sign


    def traces(self,u):
        ang=self.inner.angles(u);(g,e,a),four=ang;l=self.rb-W.R0
        left=np.empty((3,3,len(u),3))
        for j in range(3):
            vals=[g[j]+l*e[j]+.5*l*l*a[j],e[j]+l*a[j],a[j]]
            for i in range(3):vals[i]=vals[i]+(four[j]@self.inner.co[-1,i]).real
            left[0,j]=vals[0]
            left[1,j]=vals[1]/self.left_speed
            left[2,j]=vals[2]/self.left_speed**2-vals[1]*self.left_speed_r/self.left_speed**3
        left[...,2]*=-1 if self.upper else 1
        left[0,0,:,2]+=(1 if self.upper else -1)*self.physical.m.h
        k=np.arange(41);h=self.time*np.pi/2;phase=(u[:,None]-h)*k
        sigma=np.where(k%2,1.,-1.) if self.upper else np.ones(41)
        right=np.empty_like(left)
        for j in range(3):
            C=np.cos(phase+j*np.pi/2)*k**j*sigma
            S=np.sin(phase+j*np.pi/2)*k**j*sigma
            for i in range(3):
                x=C@self.row[0,i];y=S@self.row[1,i];z=C@self.row[2,i]
                right[i,j]=np.stack((np.cos(h)*x-np.sin(h)*y,np.sin(h)*x+np.cos(h)*y,z),axis=-1)
        right[2]=right[2]/self.right_speed**2-right[1]*self.right_speed_v/self.right_speed**3
        right[1]/=self.right_speed
        return left,right

    @staticmethod
    def moved(left,pose):
        M=Rotation.from_rotvec(pose[:3]).as_matrix()
        b=left@M.T
        b[0,0]+=pose[3:]
        return b

    def chord_test(self,left,right,x):
        left=self.moved(left,x);d=right[0,0]-left[0,0];length=np.linalg.norm(d,axis=-1)
        T0=left[1,0]/np.linalg.norm(left[1,0],axis=-1)[:,None]
        T1=right[1,0]/np.linalg.norm(right[1,0],axis=-1)[:,None]
        e=d/length[:,None]
        aa=np.arccos(np.clip(np.sum(e*T0,axis=-1),-1,1))
        bb=np.arccos(np.clip(np.sum(e*T1,axis=-1),-1,1))
        cap=2.615;L=self.length
        # Integral of cos(max(0,a-Ks,b-K(L-s))) on [0,L].
        join=np.clip((aa-bb+cap*L)/(2*cap),0.,L)
        def side(a,w):
            t=np.minimum(w,a/cap)
            return (np.sin(a)-np.sin(a-cap*t))/cap+w-t
        support=side(aa,join)+side(bb,L-join)
        return length/L-1.,(length-support)/L,np.arccos(np.clip(np.sum(T0*T1,axis=-1),-1,1))/(cap*L)-1

    def place(self):
        left,right=self.traces(np.arange(257)*2*np.pi/257)
        def fun(x):
            a,b,c=self.chord_test(left,right,x)
            return np.r_[np.maximum(a,0)*3,np.maximum(b,0),np.maximum(c,0),.0002*x]
        original=[float(v.max()) for v in self.chord_test(left,right,np.zeros(6))]
        poses=[least_squares(fun,[0,0,t,0,0,0],bounds=([-.6,-.6,-1.6,-.4,-.4,-.45],[.6,.6,1.6,.4,.4,.45]),max_nfev=180) for t in (-.5,0,.5)]
        self.placed=min(poses,key=lambda q:np.linalg.norm(q.fun)).x
        return original,[float(v.max()) for v in self.chord_test(left,right,self.placed)]

    def baseline(self,s,u):
        left,right=self.traces(u);left=self.moved(left,self.placed)
        tab=np.concatenate((left,right),axis=0);L=self.length
        x=s/L;out=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            poly=np.polynomial.polynomial.polyder(HERMITE,m=i,axis=0)
            vals=np.polynomial.polynomial.polyval(x,poly)*L**(np.tile([0,1,2],2)[:,None]-i)
            out.append(np.einsum('kr,kuv->ruv',vals,tab[:,j]))
        return np.asarray(out)


class Grid:
    def __init__(self,d,s,u,count,m):
        L=d.length;nr=len(s);nu=len(u);self.nr=nr;self.nu=nu
        knots=np.r_[np.zeros(5),np.linspace(0,L,count+1),np.full(5,L)]
        spl=BSpline(knots,np.eye(count+5)[:,3:-3],5)
        r=[spl(s,j) for j in range(3)]
        k=np.arange(1,m+1)
        ang=[np.column_stack((np.ones(nu) if j==0 else np.zeros(nu),
             np.cos(u[:,None]*k+j*np.pi/2)*k**j,np.sin(u[:,None]*k+j*np.pi/2)*k**j)) for j in range(3)]
        self.A=[np.einsum('ri,uj->ruij',r[a],ang[b]).reshape(nr*nu,-1) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
        self.base=d.baseline(s,u).reshape(6,nr*nu,3)
        self.f=np.repeat(d.fv(s),nu)
        self.k=k
        self.kg=np.repeat(d.Kg(s),nu)
        self.sign=np.repeat(d.orientation(s),nu)

    def values(self,C,full=False):
        z=self.base+np.stack([a@C for a in self.A])
        _,V,U,A,B,D=z
        J=np.stack((V,U),axis=1);I=J@J.swapaxes(-1,-2)
        N=np.cross(V,U);area=np.linalg.norm(N,axis=1)
        N/=np.maximum(1e-16,area[:,None])
        if area.min()<1e-8:raise ValueError('two-ended trial lost immersed tangent rank')
        flat=np.stack((I[:,0,0]-1,np.sqrt(2)*I[:,0,1]/self.f,I[:,1,1]/self.f**2-1),axis=1)
        II=np.stack((np.sum(N*A,1),np.sum(N*B,1),np.sum(N*B,1),np.sum(N*D,1)),axis=1).reshape(-1,2,2)
        inv=np.linalg.inv(np.linalg.cholesky(I));eig,Y=np.linalg.eigh(inv@II@inv.swapaxes(1,2))
        spec=(abs(flat[:,0]+flat[:,2])+np.hypot(flat[:,0]-flat[:,2],np.sqrt(2)*flat[:,1]))/2
        out=dict(gram=float(spec.max()),rms=float(np.linalg.norm(flat)/np.sqrt(len(flat))),
                 curvature=float(abs(eig).max()),min_area=float(area.min()),max_curvature_location=list(map(int,np.unravel_index(np.argmax(abs(eig).max(axis=1)),(self.nr,self.nu)))))
        positive=self.kg>1e-10
        signed=np.where(self.sign>0,eig[:,0],-eig[:,1])
        out['oriented_minimum_positive_K']=float(np.min(signed[positive]))
        out['positive_K_cone_debt']=float(np.max(np.maximum(0.,self.kg[positive]/2.615-signed[positive])))
        if full:return out,(z,N,flat,eig,inv.swapaxes(1,2)@Y,spec,I)
        return out

    def direction(self,C,kweight):
        _,(z,N,flat,eig,Q,spec,I)=self.values(C,True)
        _,V,U,A,B,D=z;_,ds,du,dss,dsu,duu=self.A
        wt=np.sqrt(.2+3*(spec/(1e-12+spec.max()))**4)
        RHS=[];H=np.zeros((C.size,C.size));g=np.zeros(C.size)
        def add(block,rhs,w):
            M=(w[:,None,None]*block).reshape(len(w),-1);target=w*rhs
            H[:]+=M.T@M;g[:]+=M.T@target
        def mul(a,v):return a[:,:,None]*v[:,None,:]
        add(mul(2*ds,V),-flat[:,0],wt)
        add(mul(ds,U)+mul(du,V),-flat[:,1]*self.f/np.sqrt(2),wt*np.sqrt(2)/self.f)
        add(mul(2*du,U),-flat[:,2]*self.f**2,wt/self.f**2)
        for j in (0,1):
          cur=eig[:,j]
          floor=self.kg/2.615
          low=(self.kg>1e-10)&((self.sign>0) if j==0 else (self.sign<0))&(self.sign*cur<floor+.00001)
          for idx,target in ((np.where(abs(cur)>2.48)[0],np.clip(cur,-2.48,2.48)),
                             (np.where(low)[0],self.sign*(floor+.00001))):
            if not len(idx):continue
            c=cur[idx];a=Q[idx,0,j];b=Q[idx,1,j]
            v=a[:,None]*V[idx]+b[:,None]*U[idx]
            acc=a[:,None]**2*A[idx]+2*(a*b)[:,None]*B[idx]+b[:,None]**2*D[idx]
            xy=(np.stack((V[idx],U[idx]),axis=1)@acc[...,None])[...,0]
            co=(np.linalg.inv(I[idx])@xy[...,None])[...,0]
            top=a[:,None]**2*dss[idx]+2*(a*b)[:,None]*dsu[idx]+b[:,None]**2*duu[idx]-co[:,:1]*ds[idx]-co[:,1:]*du[idx]
            block=mul(top,N[idx])-2*mul(a[:,None]*ds[idx]+b[:,None]*du[idx],c[:,None]*v)
            add(block,target[idx]-c,np.ones(len(c))*kweight)
        # Physical second-derivative regularizer, isotropic within the target frame.
        h=dss.T@dss+(dsu/self.f[:,None]).T@(2*dsu/self.f[:,None])+(duu/self.f[:,None]**2).T@(duu/self.f[:,None]**2)
        H+=np.kron(h,np.eye(3))*2e-7
        H.flat[::H.shape[0]+1]+=2e-10*len(wt)
        delta=solve(H,g,assume_a='pos').reshape(C.shape)
        return delta


def run(args):
    d=Donors(args.outer,args.collar,args.side=='upper',args.fraction)
    initial,placed=d.place()
    print(json.dumps(dict(stage='two-donor-arclength-screen',collar_archive=sha(args.collar),
        inner_family=d.physical.physical,metric=d.reference.metric_id,outer=D2_ID,upper=d.upper,time=d.time,
        arclength=d.length,cut=d.cut,oriented_components=d.positive_components,rigid_pose=d.placed.tolist(),original=[*initial],placed=placed,
        constraints=['chord/L-1','speed-turn support excess/L','end-tangents distance/(2.615 L)-1'])),flush=True)
    L=d.length
    def axes(n,k,off):
        return np.unique(np.r_[0.,L,d.chart_split*L,L*(np.arange(n)+off)/n]),2*np.pi*(np.arange(k)+off)/k
    train=Grid(d,*axes(args.rad,args.angular,.313),args.spans,args.modes)
    test=Grid(d,*axes(args.rad+12,args.angular+25,.739),args.spans,args.modes)
    C=np.zeros((train.A[0].shape[1],3))
    def report(c):return [p.values(c) for p in (train,test)]
    def objective(reports):
        return max(max(a['gram'],.21*max(0,a['curvature']-2.58),.21*a['positive_K_cone_debt']) for a in reports)
    records=report(C);print(json.dumps(dict(stage='two-ended-quintic',grids=records)),flush=True)
    for it in range(args.steps):
        best=None;merit=objective(records)
        for kw in (.08,.22,.6):
            direction=train.direction(C,kw)
            for alpha in (1.,.6,.32,.16,.08,.04,.015):
                trial=C+alpha*direction
                obs=report(trial);price=objective(obs)
                if price<merit:
                    best=(trial,obs,kw,alpha);merit=price
        if best is None:break
        C,records,kw,alpha=best
        print(json.dumps(dict(stage='accepted-joint-two-ended-position',step=it+1,scale=alpha,curvature_weight=kw,grids=records)),flush=True)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(args.out,C=C,pose=d.placed,side=args.side,fraction=args.fraction,spans=args.spans,
                        modes=args.modes,outer=D2_ID,inner=sha(args.collar),source=sha(__file__))
    checked=Grid(d,*axes(args.rad+21,args.angular+44,.474),args.spans,args.modes).values(C)
    print(json.dumps(dict(stage='independent-two-ended-position',archive=sha(args.out),physical_jets=checked)),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('collar',type=Path);p.add_argument('outer',type=Path);p.add_argument('out',type=Path)
    p.add_argument('--side',choices=['upper','lower'],required=True);p.add_argument('--fraction',type=float,required=True)
    p.add_argument('--spans',type=int,default=10);p.add_argument('--modes',type=int,default=7)
    p.add_argument('--rad',type=int,default=27);p.add_argument('--angular',type=int,default=61)
    p.add_argument('--steps',type=int,default=5)
    run(p.parse_args())
