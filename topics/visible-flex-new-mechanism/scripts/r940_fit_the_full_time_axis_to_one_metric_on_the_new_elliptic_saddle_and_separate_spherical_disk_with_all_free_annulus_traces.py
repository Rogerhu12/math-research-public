"""Optimize the full time-dependent Cartesian annulus, including its initial metric."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import eigvalsh
import disks
from common import CurrentMeanCommonGram,actual_gram
from tensor import TensorBasis
from capsule import CapsuleGeometry
D=4.82;rho=.1*D+.001
T=np.linspace(0,1,6)
def mus(ts):return 10**(1-2*np.array(ts))
def frames(W):
    M=actual_gram(W).mean(axis=0);ev,V=np.linalg.eigh(M);Q=(V/np.sqrt(np.maximum(ev,1e-8))[...,None,:])@V.swapaxes(-1,-2)
    H=np.stack([Q[...,0,0]**2,2*Q[...,0,0]*Q[...,0,1],Q[...,0,1]**2,
                Q[...,0,0]*Q[...,1,0],Q[...,0,0]*Q[...,1,1]+Q[...,0,1]*Q[...,1,0],Q[...,0,1]*Q[...,1,1],
                Q[...,1,0]**2,2*Q[...,1,0]*Q[...,1,1],Q[...,1,1]**2],-1).reshape(Q.shape[:-2]+(3,3))
    return Q,H
def transform(W,Q,H,transpose=False):
    if transpose:Q=Q.swapaxes(-1,-2);H=H.swapaxes(-1,-2)
    out=W.copy();out[...,1:3,:]=Q@W[...,1:3,:];out[...,3:,:]=H@W[...,3:,:];return out
def rim_arc(ang):
    aa=np.linspace(0,2*np.pi,6145)
    drift=np.linalg.norm(disks.lower(1,aa,10)[...,2,:],axis=-1)
    C=cumulative_trapezoid(drift,aa,initial=0);H=np.interp(ang,aa,C)
    dist=np.abs(H-C[len(C)//2])
    return np.minimum(dist,C[-1]-dist)+2.18*disks.DELTA
def grid(ny,na):
    return np.linspace(0,1,ny),np.arange(na)*2*np.pi/na
def basestates(y,ang,ts,bulge):
    return np.array([disks.annulus(y,ang,m,bulge) for m in mus(ts)])
class Physical:
    def __init__(self,y,a,weights,bulge,spans=14,modes=6):
        self.y=y;self.a=a;self.w=weights;self.base=basestates(y,a,T,bulge)
        self.Q,self.H=frames(self.base)
        self.basis=TensorBasis(y,a,1.,spans,modes)
        self.mean=CurrentMeanCommonGram(0)
        self.cap=[];self.path=0
        for W in self.base:
            V=transform(W,self.Q,self.H).reshape(-1,6,3)
            N=disks.unit(np.cross(V[:,1],V[:,2]))
            self.cap.append(CapsuleGeometry(V,N,rank_floor=.025,support_floor=0.,half_length=1.e-8))
        self.arc=rim_arc(a)
        self.hard_chord=max(np.linalg.norm(disks.primary(mu)-disks.Q) for mu in mus(np.linspace(0,1,301)))
        self.wp=np.r_[.5*(y[1]-y[0]),.5*(y[2:]-y[:-2]),.5*(y[-1]-y[-2])]
    def evaluate(self,flat):
        coef=flat.reshape((len(T),)+self.basis.shape)
        W=self.base+np.array([self.basis.eval(c) for c in coef])
        J,load=self.mean.value_and_loads(W)
        raw=np.linalg.norm(W[:,:,:,1],axis=-1)
        deficit=np.maximum(0,self.hard_chord-self.arc-np.einsum('y,tyu->tu',self.wp,raw))
        J+=.5*self.w[3]*np.mean(deficit**2)
        load[:,:,:,1]+=-self.w[3]/deficit.size*deficit[:,None,:,None]*self.wp[None,:,None,None]*W[:,:,:,1]/np.maximum(raw[...,None],1e-12)
        for t,A in enumerate(W):
            V=transform(A,self.Q,self.H).reshape(-1,6,3);n=len(V);V[:,0]-=disks.O
            lin=self.cap[t].linearize(V,D)
            e,q=np.linalg.eigh(lin.matrices);e=np.minimum(e,0);nm=n*len(T)
            ww=np.array([self.w[0],self.w[0],.2])[None,:,None]
            J+=.5*np.sum(ww*e**2)/nm
            mat=((q*(ww*e/nm)[...,None,:])@q.swapaxes(-1,-2))
            sc=np.zeros_like(lin.scalars);v=np.maximum(lin.scalars[:,2],0)
            J+=.5*self.w[1]*np.sum(v*v)/nm;sc[:,2]=self.w[1]*v/nm
            dW,_=lin.vjp(mat,sc)
            if t==0:
                V[:,0]+=disks.O-disks.M
                ld=self.cap[t].linearize(V,D);sl=np.zeros_like(ld.scalars);vv=np.maximum(ld.scalars[:,:2],0)
                J+=.5*self.w[2]*np.sum(vv**2)/n;sl[:,:2]=self.w[2]*vv/n
                dx,_=ld.vjp(np.zeros_like(ld.matrices),sl);dW+=dx
            load[t]+=transform(dW.reshape(A.shape),self.Q,self.H,True)
        return float(J),np.array([self.basis.transpose(v) for v in load]).ravel()
def eigmetric(G,G0):
    s,q=np.linalg.eigh(G0);Q=(q/np.sqrt(np.maximum(s,1e-14))[...,None,:])@q.swapaxes(-1,-2)
    return np.linalg.eigvalsh(Q@G@Q)
def shape(W):
    T=W[...,1:3,:];N=disks.unit(np.cross(T[...,0,:],T[...,1,:]));G=T@T.swapaxes(-1,-2);h=(W[...,3:,:]*N[...,None,:]).sum(-1)
    H=np.stack([h[...,0],h[...,1],h[...,1],h[...,2]],-1).reshape(G.shape)
    d,V=np.linalg.eigh(G);U=(V/np.sqrt(np.maximum(d,1e-18))[...,None,:])@V.swapaxes(-1,-2)
    return G,N,np.linalg.eigvalsh(U@H@U)
def audit(coef,bulge,ny=81,nang=96):
    y,ang=grid(ny,nang);ts=np.linspace(0,1,11);bp=TensorBasis(y,ang,1.,14,6)
    W=basestates(y,ang,ts,bulge)
    cs=CubicSpline(T,coef,axis=0)(ts);W+=np.array([bp.eval(c) for c in cs])
    G=actual_gram(W);target=G[::2].mean(0);e=eigmetric(G,target)
    worst=0
    for i in range(len(ts)):
        for j in range(i):
            ratios=eigmetric(G[i],G[j]);worst=max(worst,np.max(np.abs(np.log(np.maximum(ratios,1.e-30)))))
    arc=rim_arc(ang);lengths=arc+np.trapezoid(np.linalg.norm(W[...,1,:],axis=-1),y,axis=1)
    stats=[];meshes=[];edge=0
    for i,mu in enumerate(mus(ts)):
        x,n,tri=disks.physical_mesh(y,ang,mu,W[i]);xc=cKDTree(x);ei=x-rho*n;eo=x+rho*n
        vals=[float(np.min(xc.query(cs)[0])-rho) for cs in [ei,eo]]
        ei_tree=cKDTree(ei);cross=float(np.min(ei_tree.query(eo)[0])-2*rho)
        hull=ConvexHull(x);vx=x[hull.vertices]
        diam=max(float(np.max(distance.cdist(b,vx))) for b in np.array_split(vx,max(1,len(vx)//150)))
        S,N,k=shape(W[i]);rr,aa=np.meshgrid(np.linspace(.05,1,16),ang,indexing='ij')
        hard=[shape(disks.lower(rr,aa,mu))[2],shape(disks.upper(rr,aa))[2]]
        edge0=disks.rescale_radial(disks.lower(1,ang,mu),.90)
        edge1=disks.rescale_radial(disks.upper(1,ang),-2.)
        edge=max(edge,float(np.max(abs(W[i,0]-edge0))),float(np.max(abs(W[i,-1]-edge1))))
        stats.append(dict(time=float(ts[i]),mu=float(mu),principal_abs=float(max(np.max(abs(k)),*(np.max(abs(p)) for p in hard))),
                          sampled_D=diam,minimum_raw_gram_eigen=float(np.linalg.eigvalsh(S).min()),smallest_support=float(((x-disks.O)*n).sum(1).min()),
                          inner_ball=vals[0],outer_ball=vals[1],opposite_centers=cross,minimum_explicit_P_Q_path=float(lengths[i].min()),
                          chord=float(np.linalg.norm(disks.primary(mu)-disks.Q))))
        if i in (0,2,5,8,10):meshes.append((i,x,n,tri,W[i]))
    return dict(max_common_relative=float(np.max(abs(e-1))),full_pair_max_abs_log=float(worst),relative_rms=float(np.sqrt(np.mean((e-1)**2))),
                maximum_six_trace_error=edge,material_mark_endpoint_lower=float(abs(stats[-1]['chord']-stats[0]['chord'])/2),phases=stats),meshes
def main(case):
    out=Path('result');out.mkdir(exist_ok=True)
    y,a=grid(31,40);bulge=[.80,1.12][case];w=[.12,.24,1.2,1.5]
    P=Physical(y,a,w,bulge)
    coef=np.zeros((len(T),)+P.basis.shape);first,_=audit(coef,bulge,41,64)
    J,g=P.evaluate(coef.ravel());rng=np.random.default_rng(421);d=rng.normal(size=coef.shape);d/=np.linalg.norm(d)
    eps=1e-6;fd=(P.evaluate(eps*d.ravel())[0]-P.evaluate(-eps*d.ravel())[0])/(2*eps);ad=g@d.ravel()
    check=abs(fd-ad)/max(1.,abs(ad),abs(fd))
    if check>2e-5:raise RuntimeError(('true all-phase derivative mismatch',fd,ad,check))
    result=minimize(P.evaluate,coef.ravel(),jac=True,method='L-BFGS-B',options={'maxiter':70,'maxls':22,'maxcor':12,'ftol':1.e-14,'gtol':1.e-11})
    coef=result.x.reshape(coef.shape);new,meshes=audit(coef,bulge)
    summary=dict(case=case,bulge=bulge,objective_start=J,objective_end=float(result.fun),iterations=int(result.nit),function_calls=int(result.nfev),
                 directional_check=dict(fd=float(fd),adjoint=float(ad),relative_error=float(check)),before=first,after=new)
    print('new_two_disk_full_time_annulus',case,'J',J,result.fun,'steps',result.nit,'held_g',first['max_common_relative'],new['max_common_relative'],'held_all_pair_log',new['full_pair_max_abs_log'],'curvature',max(t['principal_abs'] for t in new['phases']),'D0',new['phases'][0]['sampled_D'],'hard_six',new['maximum_six_trace_error'],'primary_macro',new['material_mark_endpoint_lower'],flush=True)
    (out/'all_actual_common_metric_and_physical_outcomes.json').write_text(json.dumps(summary,indent=1)+'\n')
    np.savez_compressed(out/'six_fitted_times_and_complete_free_coefficients.npz',times=T,coefficients=coef)
    for i,x,n,tri,W in meshes:np.savez_compressed(out/f'whole-new-saddle-sphere-{i}.npz',x=x,N=n,tri=tri,soft_six=W)
if __name__=='__main__':main(int(sys.argv[1]))
