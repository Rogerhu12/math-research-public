"""A new actual elbow curvature distribution, coupled central length, physical root area, capacity and polar paths."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq,least_squares,minimize
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.spatial import cKDTree
import r938_uniformize_the_entire_compact_elbow_sphere_at_each_time_with_polar_harmonic_tails_and_a_global_material_tensor as h

src=h.src;R=src.P['R'];A=src.A;TH=src.TH;L=src.L;D0=src.D
OldCircular=src.Circular


def delta(drop):
    return drop*(R-2*A+drop)/(R*(A-drop))


class Redistributed(OldCircular):
    def arm_area(self,ext,drop):
        r=A-drop*self.f;rx=-drop*self.fp;b=self.bx
        hrow=L+ext*self.dep+delta(drop)*R*(b-TH*self.dep)
        hv=hrow[:,None]-(r*b)[:,None]*self.cu
        return self.weights@(r*(np.hypot(hv,rx[:,None])@self.du))
    def set_values(self,ext,drop):
        self.E=ext;self.D=drop
        self.shift=(self.target-2*self.arm_area(ext,drop))/(2*np.pi*(A-drop))-D0
    def radius_drop(self,ext):
        if abs(ext-self.E)>1e-10:raise ValueError('mismatched saved world')
        return self.D
    def metric(self,rows,s,u,phase,ext,drop):
        x,f,fx,_,ang,k,b,db=rows
        r=A-drop*f;v=u-np.where(s<0,phase,0.)
        p=1+ext*b+delta(drop)*R*(k-TH*b)
        y=np.minimum(1,2*np.abs(s)/D0);_,dy,_=src.el.smoother(y)
        p+=self.shift*dy/D0
        return (p-r*k*np.cos(v))**2+(drop*fx)**2,r*r
    def true_jets(self,s,u,t,ext,drop,tag):
        Y,T,U,TT,TU,UU=super().true_jets(s,u,t,ext,drop,tag)
        s,u=np.broadcast_arrays(s,u);s=s.ravel();sg=np.where(s<0,-1.,1.)
        x,_,_,_,beta,k,b,bp=self.sections(s)
        phase=np.where(s<0,np.pi*t,0.);er=np.column_stack([np.cos(phase),np.sin(phase),0*s])
        ez=sg[:,None]*src.el.Z_AXIS
        tang=np.sin(beta)[:,None]*er+np.cos(beta)[:,None]*ez
        norm=np.cos(beta)[:,None]*er-np.sin(beta)[:,None]*ez
        v=np.clip(np.minimum(x,1-x)/src.ref.EPS,0,1)
        kp=TH*np.where(x<.5,1,-1)*30*v*v*(1-v)**2/(src.ref.EPS*(1-src.ref.EPS)*L**2)
        q=delta(drop)*R;dep=src.ref.center_shift(x)
        Y+=q*((1-np.cos(beta)-TH*dep[:,0])[:,None]*er+(np.sin(beta)-TH*dep[:,1])[:,None]*ez)
        T+=(sg*q*(k-TH*b))[:,None]*tang
        TT+=q*((kp-TH*bp)[:,None]*tang+((k-TH*b)*k)[:,None]*norm)
        y=2*np.abs(s)/D0;f,df,ddf=src.el.smoother(y)
        Y[:,2]+=.5*self.shift*sg*f
        T[:,2]+=self.shift*df/D0
        TT[:,2]+=2*self.shift*sg*ddf/D0**2
        return Y,T,U,TT,TU,UU


class Capacities:
    def __init__(self,body,nr,m,nq,nu):
        self.body=body;lo=-src.CUT;hi=src.CUT
        b=h.source_breaks()*A
        u=np.linspace(lo,hi,nr+1)
        nodes=np.sort(np.r_[u,b[(b>lo+1e-11)&(b<hi-1e-11)]])
        nodes=nodes[np.r_[True,np.diff(nodes)>1.e-11]];kn=np.r_[[lo]*3,nodes,[hi]*3]
        bf=BSpline(kn,np.eye(len(kn)-4),3)
        x,ws=h.gauss(nodes,nq);v=np.arange(nu)*2*np.pi/nu
        S,V=np.meshgrid(x,v,indexing='ij');self.x=S.ravel();self.u=V.ravel()
        self.rows=body.sections(self.x);self.wt=np.repeat(ws,nu)*2*np.pi/nu
        N,Np=bf(x),bf(x,1);ang=h.material_angle(v,m);da=h.material_angle(v,m,1)
        self.Ax=(Np[:,None,:,None]*ang[None,:,None,:]).reshape(len(self.x),-1)
        self.Au=(N[:,None,:,None]*da[None,:,None,:]).reshape(len(self.x),-1)
        size=N.shape[1];mask=np.tile(np.arange(size)[:,None],(1,2*m+1)).ravel()
        self.pidx=np.where((mask>0)&(mask<size-1))[0]
        self.qidx=np.arange(1,len(mask))
    def solve(self,t,ext,drop,dual=False):
        E,G=self.body.metric(self.rows,self.x,self.u,np.pi*t,ext,drop);p=np.sqrt(G/E);q=1/p
        wt=self.wt;X=self.Ax;U=self.Au
        mat=X.T@((wt*p)[:,None]*X)+U.T@((wt*q)[:,None]*U)
        if dual:
            idx=self.qidx;rhs=-U[:,idx].T@(wt*q);f0=np.sum(wt*q)
        else:
            idx=self.pidx;rhs=-X[:,idx].T@(wt*p)/(2*src.CUT);f0=np.sum(wt*p)/(2*src.CUT)**2
        K=mat[np.ix_(idx,idx)];sc=1/np.sqrt(np.diag(K))
        z=sc*solve(sc[:,None]*K*sc,sc*rhs,assume_a='pos')
        energy=f0-rhs@z
        return energy/(2*np.pi) if dual else 2*np.pi/energy


class Paths:
    def __init__(self,c,n,q):
        a=src.ref.Paths(n,q);self.B=a.B;self.Bp=a.Bp;self.nodes=a.nodes;self.s=a.s;self.w=a.d;self.c=c;self.rows=c.sections(a.s)
    def read(self,t,ext,drop):
        x,f,fx,_,ang,k,b,bp=self.rows
        add=delta(drop)*R*(k-TH*b);y=2*np.abs(self.s)/D0;_,df,_=src.el.smoother(y)
        speed=1+ext*b+add+self.c.shift*df/D0
        r=A-drop*f;rs=-drop*fx
        def fun(z):
            v=self.B@z-np.where(self.s<0,np.pi*t,0.);vp=self.Bp@z;ax=speed-r*k*np.cos(v)
            vv=np.sqrt(ax*ax+rs*rs+(r*vp)**2)
            return self.w@vv,self.B.T@(self.w*ax*r*k*np.sin(v)/vv)+self.Bp.T@(self.w*r*r*vp/vv)
        z=.5*np.pi*t*(1-np.tanh(self.nodes/(.26*src.CUT)))
        sol=minimize(fun,z,jac=True,method='L-BFGS-B',options={'maxiter':190,'ftol':3e-13,'gtol':1e-9})
        return float(sol.fun+2*(src.RAD-src.CUT))


def geometric(body,t,ext,drop,ns,nu,rtest=None,offset=0.):
    s=np.unique(np.r_[np.linspace(-src.RAD,src.RAD,ns+2)[1:-1],A*h.source_breaks(),0])
    v=(np.arange(nu)+.019+offset)*2*np.pi/nu
    S,V=np.meshgrid(s,v,indexing='ij');X,T,U,TT,TU,UU=body.true_jets(S,V,t,ext,drop,'symmetric')
    n=np.cross(T,U);n/=np.linalg.norm(n,axis=1)[:,None]
    dot=lambda x,y:np.einsum('ni,ni->n',x,y)
    I=np.stack([dot(T,T),dot(T,U),dot(U,U)],axis=1);II=np.stack([dot(TT,n),dot(TU,n),dot(UU,n)],axis=1)
    lo,hi=src.el.profiles.eigen(II,I);K=lo*hi
    P=body.true_jets(np.array([-src.RAD,src.RAD]),np.zeros(2),t,ext,drop,'symmetric')[0]
    diam=None
    if t==0:
        extra=abs(delta(drop))*R*(1/R+TH*2.1875/(src.ref.WIDTH*L))+1.875*abs(body.shift)/D0
        diam=src.compact_bound(body,ext,drop,8001)[0]+extra*src.RAD/8000
    if rtest is None:rtest=diam/10 if diam else .72
    tree=cKDTree(X);ball=[]
    for sign in [-1,1]:
        di,ix=tree.query(X+sign*rtest*n,k=2)
        ball.append(float(rtest-np.min(np.where(ix[:,0]==np.arange(len(X)),di[:,1],di[:,0]))))
    return dict(rolling_radius=rtest,balls=ball,max_k=float(max(np.abs(lo).max(),np.abs(hi).max())),min_K=float(K.min()),max_K=float(K.max()),
        polar_chord=float(np.linalg.norm(P[0]-P[1])),height_shift=float(body.shift),center=diam,
        old_inner_rectangle_K=(-1/((A-drop)*(R*(1+delta(drop))-(A-drop)))))


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2]);b=Redistributed(.08,.97)
    cp=Capacities(b,*cfg['capacity']);fine=Capacities(b,*cfg['fine_capacity'])
    path=Paths(b,*cfg['path']);pp=Paths(b,*cfg['fine_path']);b.set_values(0,0)
    target=[cp.solve(1,0,0),path.read(1,0,0)]
    summary=dict(target=target);raw={}
    for tag in ['changed','coupled']:
        fields=[];controls=[];rtest=None
        for i,t in enumerate(cfg['times']):
            ext=h.CONTROLS[i]
            def area_eq(d):return 2*b.arm_area(ext,d)+2*np.pi*D0*(A-d)-b.target
            drop=brentq(area_eq,0,.35) if ext else 0.
            def residual(z):
                ee,dd=z;b.set_values(ee,dd)
                C=cp.solve(t,ee,dd);M=path.read(t,ee,dd)
                return [(C-target[0])/target[0],(M-target[1])/target[1],4*max(0,abs(b.shift)-.29),4*max(0,delta(dd)*R*TH-ee)]
            if tag=='coupled' and t<1:
                sol=least_squares(residual,[max(ext,1e-8),max(drop,1e-8)],bounds=([0,0],[.95,.32]),max_nfev=cfg['max_nfev'],
                    xtol=5e-8,ftol=2e-10,gtol=5e-9,diff_step=2e-5)
                ext,drop=sol.x
            b.set_values(ext,drop);n=geometric(b,t,ext,drop,*cfg['geometry'],rtest)
            if t==0:rtest=.1*n['center']
            finegeom=geometric(b,t,ext,drop,*cfg['fine_geometry'],rtest,.27)
            n.update(independent_rolling_balls=finegeom['balls'],independent_max_k=finegeom['max_k'],independent_min_K=finegeom['min_K'])
            n.update(t=t,extent=float(ext),drop=float(drop),capacity_work=cp.solve(t,ext,drop),cap_lower=fine.solve(t,ext,drop),
                cap_upper=fine.solve(t,ext,drop,True),path_work=path.read(t,ext,drop),path_held=pp.read(t,ext,drop),
                area_residual=2*b.arm_area(ext,drop)+2*np.pi*(D0+b.shift)*(A-drop)-b.target)
            fields.append(n);controls.append([ext,drop]);print('TRUE_REDISTRIBUTED_ELBOW',tag,json.dumps(n),flush=True)
        summary[tag]=fields;raw[tag]=np.array(controls)
        (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    # Distinct new shapes need new whole polar charts; both hold their computed controls fixed between the two reads.
    saved=h.CONTROLS.copy()
    for tag,ctrl in raw.items():
        h.CONTROLS=ctrl[:,0]
        charts=[]
        try:
            for (ee,dd),t in zip(ctrl,cfg['times']):
                body=Redistributed(.08,.97);body.set_values(ee,dd)
                src.Circular=lambda first,last:body
                f=h.Sphere(t,cfg['basis']);charts.append(f)
            for j,(nx,nu) in enumerate(cfg['held']):
                W,U=np.meshgrid(np.r_[np.linspace(-h.XC-3,h.XC+3,nx),h.source_breaks(),-h.XC-8,h.XC+8],
                    (np.arange(nu)+.19*j)*2*np.pi/nu,indexing='ij')
                z=np.zeros((len(charts),6));rows,err=h.read_grid(charts,z,'base',W.ravel(),U.ravel())
                summary[tag+'_metric_'+str(j)]=dict(error=max(r['error'] for r in rows),inverse=err,
                    chart_min=min(f.det for f in charts),anisotropy=max(r['local_anisotropy'] for r in rows))
            for i,f in enumerate(charts):
                np.savez_compressed(out/(tag+'_polar_'+str(i)+'.npz'),coeff=f.coeff,knots=f.spline.t,mean=f.mean,scale=f.scale,drop=f.drop,ext=f.ext,height=f.body.shift)
        finally:src.Circular=OldCircular;h.CONTROLS=saved
    print('REDISTRIBUTED_ELBOW_METRICS',json.dumps({k:v for k,v in summary.items() if '_metric_' in k}),flush=True)
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

if __name__=='__main__':main()
