"""Optimize registered angular two-ended rods inside all of their true six-dimensional pose kernels."""
import hashlib
import io
import json
import sys
import time
import zipfile
from pathlib import Path
import numpy as np
from geometry_jacobian import CompleteGeometryResidual
from metric_jacobian import CommonMetricResidual
import darboux as d
import rods
import seed
import parent
from scipy.spatial.transform import Rotation

L=9.6
AA,BB=parent.A,parent.B
G1=.5-np.sqrt(3)/6
G2=.5+np.sqrt(3)/6
EARLY=.5+np.sqrt(3)/3
LATE=1-EARLY
def restore():
    raw=Path('bounded.zip').read_bytes()
    assert len(raw)==5123162 and hashlib.sha256(raw).hexdigest()=='8de8eb95e43ac82195a7878a010e95eb730fe36c9effd079de8caffa908f6066'
    with zipfile.ZipFile(io.BytesIO(raw)) as ar:
        k=next(z for z in ar.namelist() if z.endswith('two-ended-true-bounded-world-9.60.npz'))
        f=np.load(io.BytesIO(ar.read(k)));return f['controls'],f['u']
def trs(a):return np.swapaxes(a,-1,-2)
def apply(a,b):return (a@b[...,None])[...,0]
class CF:
    def __init__(self,u,n):
        self.u=u;self.n=n;self.ds=L/n;self.s=np.linspace(0.,L,n+1)
        self.r0=rods.Bspl(self.s/L)
        self.r1=rods.Bspl((np.arange(n)+G1)/n);self.r2=rods.Bspl((np.arange(n)+G2)/n)
        self.G0,self.Q,self.R=d.rotation_frame(u,0.)
        self.D=d.theta_matrix(len(u),1);self.D2=d.theta_matrix(len(u),2)
        self.guide=np.broadcast_to(AA+(BB-AA)*self.s[:,None]/L,(n+1,len(u)))
        self.w=np.ones(n+1)/n;self.w[[0,-1]]*=.5
        self.J,self.J1,self.J2=seed.transition(self.s,.12*L,.9*L)
        self.P=(self.s-L)*self.J;self.P1=self.J+(self.s-L)*self.J1;self.P2=2*self.J1+(self.s-L)*self.J2
        self.hard=[parent.hard_sites(38,8,p) for p in (0.,1.21,seed.end)]
    def forward(self,x):
        q0,p0=d.controls(np.einsum('sr,urc->suc',self.r0,x,optimize=True))
        q1,p1=d.controls(np.einsum('sr,urc->suc',self.r1,x,optimize=True))
        q2,p2=d.controls(np.einsum('sr,urc->suc',self.r2,x,optimize=True))
        e1,v1=d.increment(EARLY*q1+LATE*q2,self.ds/2)
        e2,v2=d.increment(LATE*q1+EARLY*q2,self.ds/2)
        e=e1@e2
        G=[self.G0]
        for ei in e:G.append(G[-1]@ei)
        G=np.stack(G);dm=[(v1[j]@e2,e1@v2[j]) for j in range(2)]
        da=np.stack([EARLY*i+LATE*j for i,j in dm],axis=-1)
        db=np.stack([LATE*i+EARLY*j for i,j in dm],axis=-1)
        return G,e,da,db,q0,p0,p1,p2
    def ends(self,x,J=True,st=None):
        if st is None:st=self.forward(x)
        G,e,da,db,_,_,p1,p2=st
        xf=G[-1];R=xf[:,:3,:3];v=Rotation.from_matrix(trs(self.R)@R).as_rotvec()
        res=np.c_[xf[:,:3,3]-self.Q,v]
        if not J:return res
        tail=np.broadcast_to(np.eye(4),xf.shape).copy()
        first=np.zeros((self.n,len(x),6,2));second=np.empty_like(first);JL=rods.log_jac(v)
        for i in range(self.n-1,-1,-1):
            for s,target in [(da,first),(db,second)]:
                for k in range(2):
                    dd=G[i]@s[i,...,k]@tail
                    target[i,:,:3,k]=dd[:,:3,3]
                    target[i,:,3:,k]=apply(JL,rods.vee(trs(R)@dd[:,:3,:3]))
            tail=e[i]@tail
        def chain(load,P,rad):
            v=np.einsum('sujk,sukl->sujl',load,P,optimize=True)
            return np.einsum('sujk,sr->ujrk',v,rad,optimize=True).reshape(len(x),6,-1)
        return res,chain(first,p1,self.r1)+chain(second,p2,self.r2)
    def correct(self,x,limit=10):
        x=x.copy()
        for k in range(limit):
            res,J=self.ends(x)
            if d.norm(res).max()<4e-10:break
            JJ=J@trs(J)+3e-12*np.eye(6)
            step=-apply(trs(J),np.linalg.solve(JJ,res[...,None])[...,0]).reshape(x.shape)
            cap=np.minimum(1,1.5/np.maximum(d.norm(step).max(1),1e-30))
            x+=cap[:,None,None]*step
        return x,d.norm(self.ends(x,False)).max()
    def objective(self,x,weights,detail=False):
        st=self.forward(x);G,e,da,db,q0,p0,p1,p2=st
        X=G[...,:3,3];T=G[...,:3,0];U=G[...,:3,1];N=G[...,:3,2]
        dp=self.Q-X[-1];dt=self.R[...,0]-T[-1]
        def lift(x,a,b):return x+a[:,None,None]*dp+b[:,None,None]*dt
        Xc=lift(X,self.J,self.P);Tc=lift(T,self.J1,self.P1);Sc=lift(q0[...,0,None]*N,self.J2,self.P2)
        D,DD=self.D,self.D2
        Du=lambda y:d.angular_derivative(D,y)
        W=np.stack([Xc,Tc,Du(Xc),Sc,Du(Tc),d.angular_derivative(DD,Xc)],-2)
        g=CommonMetricResidual(W,average_axis=1,weights=self.w)
        wf,wang,wm,wg,focal=weights
        cost=wm*g.value();l=wm*g.gradient()
        geom=[]
        for j,(h,hn) in enumerate(self.hard):
            a=CompleteGeometryResidual(W,self.guide,h,hn,radius=1.,diameter_limit=10. if j==0 else None,outward_sign=1,
                    weights=dict(focal=focal,pencil=.24,rank=.4,ordinary=3.,opposite=4.,diameter=3.))
            f=wg/len(self.hard);cost+=f*a.value();l+=f*a.vjp(a.residual())[0];geom.append(a.records)
        un=W[...,2,:];P=d.dot(un,U).mean(1);err=un-P[:,None,None]*U
        rc=wf*self.w[:,None]/(self.guide**2*len(x));le=rc[...,None]*err
        cost+=.5*np.sum(rc*d.dot(err,err));l[...,2,:]+=le
        # Encourage smooth physical angular rings while retaining a real cost for every position and both normal-ball signs.
        ang=W[...,5,:]+Xc-Xc.mean(1)[:,None]
        rc=wang*self.w[:,None]/(self.guide**2*len(x));la=rc[...,None]*ang
        cost+=.5*np.sum(rc*d.dot(ang,ang));l[...,5,:]+=la;l[...,0,:]+=la-la.mean(1)[:,None]
        lX=l[...,0,:]+d.angular_derivative(D.T,l[...,2,:])+d.angular_derivative(DD.T,l[...,5,:])
        lT=l[...,1,:]+d.angular_derivative(D.T,l[...,4,:]);lS=l[...,3,:]
        def reduce(a,b,c):return np.einsum('i,ijc->jc',a,lX)+np.einsum('i,ijc->jc',b,lT)+np.einsum('i,ijc->jc',c,lS)
        lG=np.zeros_like(G);lG[...,:3,3]=lX;lG[...,:3,0]=lT;lG[...,:3,2]=q0[...,0,None]*lS;lG[...,:3,1]=-P[:,None,None]*le
        lG[-1,:,:3,3]-=reduce(self.J,self.J1,self.J2);lG[-1,:,:3,0]-=reduce(self.P,self.P1,self.P2)
        ls0=np.zeros_like(q0);ls0[...,0]=d.dot(lS,N)
        ls1=np.empty_like(q0[:-1]);ls2=np.empty_like(ls1)
        for i in range(self.n-1,-1,-1):
            led=trs(G[i])@lG[i+1]
            ls1[i]=np.einsum('uij,uijk->uk',led,da[i]);ls2[i]=np.einsum('uij,uijk->uk',led,db[i])
            lG[i]+=lG[i+1]@trs(e[i])
        def back(r,pp,z):return np.einsum('sr,suci,suc->uri',r,pp,z,optimize=True)
        grad=back(self.r0,p0,ls0)+back(self.r1,p1,ls1)+back(self.r2,p2,ls2)
        if not detail:return float(cost),grad
        ks=np.linalg.eigvalsh(g.B)
        raw=d.norm(self.ends(x,False,st)).max()
        rr=dict(cost=float(cost),gram=float(abs(ks).max()),gram_rms=float(np.mean(ks**2)**.5),fermi=float((d.norm(err)/self.guide).max()),
            raw_pose=float(raw),max_raw_bend_twist=float(d.norm(q0).max()),actual_k=float(geom[0]['max_abs_k']),actual_min_rank=float(geom[0]['minimum_actual_gram_eigenvalue']),
            ordinary=max(max(k['ordinary_-1'],k['ordinary_1']) for k in geom),opposite=max(max(k['opposite_-1'],k['opposite_1']) for k in geom),
            point_D=geom[0]['point_D'],inside_D=geom[0]['inside_ball_D'])
        return rr,W,G,q0
def norms(q):return np.sqrt(np.sum(q*q))
def null(J,g):
    rr=g.reshape(len(g),-1);s=J@trs(J)+1e-11*np.eye(6)
    val=rr-apply(trs(J),np.linalg.solve(s,apply(J,rr)[...,None])[...,0])
    return val.reshape(g.shape)
def smoother(g,threshold):
    k=np.fft.fftfreq(len(g),1/len(g))
    return np.fft.ifft(np.fft.fft(g,axis=0)/(1+(abs(k)/threshold)**4)[:,None,None],axis=0).real
def main(out):
    out.mkdir(parents=True,exist_ok=True);tic=time.perf_counter()
    seed.sine,seed.cosine=352/377,135/377
    x,u=restore();model=CF(u,49)
    x,res=model.correct(x,18)
    assert res<.002,res
    probe=np.random.default_rng(4219).normal(size=x.shape);probe/=norms(probe)
    ww=(1.,.006,.15,.035,0.)
    vv,gg=model.objective(x,ww)
    fd=[]
    for h in [3e-6,8e-7]:
        dd=(model.objective(x+h*probe,ww)[0]-model.objective(x-h*probe,ww)[0])/(2*h)
        fd.append([h,dd,np.sum(gg*probe)])
    assert min(abs(a-b)/max(1,abs(a),abs(b)) for _,a,b in fd)<.0007,fd
    hist=[];hold=CF(u,98)
    def checkpoint(stage,weights):
        t,W,G,q=model.objective(x,weights,True)
        hp=hold.ends(x,False);hh,Wh,Gh,qh=hold.objective(x,weights,True)
        row=dict(stage=stage,train=t,held=hh,held_unmodified_pose=float(d.norm(hp).max()))
        np.savez_compressed(out/('angle-coupled-true-bounded-port-%d.npz'%stage),u=u,s=hold.s,controls=x,six=Wh,rigid_rim_six=Wh[[0,-1]],
            frame=Gh,sampled_curvature_twist=qh,held_endpoint=hp)
        print('ENDPOINT_KERNEL_ACTUAL_FULL_WORLD',json.dumps(row),flush=True);return row
    checks=[checkpoint(0,ww)]
    for stage,(weights,limit,tau) in enumerate([((1.,.006,.15,.035,0.),18,7),((1.2,.003,.45,.12,0.),20,10),((1.2,.001,1.,.4,.000005),20,14)],1):
        for i in range(limit):
            value,grad=model.objective(x,weights);res,J=model.ends(x)
            ng=null(J,grad)
            # Positive Fourier Sobolev preconditioner sandwiched between actual endpoint projections.
            v=-null(J,smoother(ng,tau))
            scale=max(d.norm(v).max(),1e-16);v*=min(30.,.7/scale)
            directional=np.sum(v*grad);accept=None
            for alpha in (1.,.5,.22,.09,.035,.012):
                trial,err=model.correct(x+alpha*v,7)
                if err>.000008:continue
                val,_=model.objective(trial,weights)
                if val<=value+min(-1e-10,1e-4*alpha*directional):
                    x=trial;accept=alpha;break
            hist.append(dict(stage=stage,i=i,alpha=accept,value=value,directional=float(directional),endpoint=float(d.norm(res).max())))
            if accept is None:break
        checks.append(checkpoint(stage,weights))
    # Reconstruct the very same periodic control function at entirely new angles, with exact angular
    # derivatives of the ordered exponential. This separately tests sampling of the nonlinear world field.
    uq=(np.arange(151)+.31)*2*np.pi/151
    cx=rods.interpolate(u,x,uq);ind=rods.Rods(L,0.,uq,194)
    actual,WX,GX,qX,resx=rods.physical(ind,cx,True)
    np.savez_compressed(out/'independent-exact-angular-derivatives-of-the-final-physical-field.npz',s=ind.s,u=uq,controls=cx,six=WX,raw_pose=GX,raw_n_m=qX,raw_end=resx)
    result=dict(seconds=time.perf_counter()-tic,checks=checks,steps=hist,fd=fd,coefficient_shape=x.shape,independent_angular=actual)
    (out/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
    print('FULL_END_CONSTRAINED_ANGLE_COUPLING',json.dumps(result))
if __name__=='__main__':main(Path(sys.argv[1]))
