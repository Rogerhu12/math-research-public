"""All physical two-jet and metric columns of an angular-periodic, radially clamped position."""
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline,BPoly
import r940_rebuild_the_failed_roof_as_a_physically_flat_star_disk_while_preserving_the_actual_complete_shoulder_boundary_and_releasing_the_turn as roof
previous=roof.previous
def tr(M):return np.swapaxes(M,-1,-2)
def normalize(a):return a/np.linalg.norm(a,axis=-1,keepdims=True)
class Definition:
    def __init__(self,filename,radial=15,angular=7):
        with np.load(filename) as f:
            self.nodes=f["radial_nodes"];self.world=BPoly.from_derivatives(self.nodes,f["position_radial_twojets"],extrapolate=False)
            self.mnodes=f["common_metric_nodes"];self.metric=BPoly(f["common_log_metric_bernstein"],self.mnodes)
            self.S=float(f["full_material_width"]);self.ri=float(f["flat_radius"]);self.flat=float(f["flat_speed"])
        self.stop=self.S-self.ri
        distinct=np.linspace(0.,self.stop,radial+1)
        self.knots=np.r_[[0.]*3,distinct,[self.stop]*3]
        nb=len(self.knots)-4;self.bs=BSpline(self.knots,np.eye(nb)[:,3:-3],3,extrapolate=False)
        nr=nb-6
        cols=[(c,k,m) for c in range(3) for k in range(nr) for m in range(angular)]
        self.coord=np.r_[[c for c,k,m in cols],1].astype(int)
        self.ridx=np.array([k for c,k,m in cols]);self.modes=np.array([2*m+(c!=1) for c,k,m in cols],float)
        self.sin=np.array([c==2 for c,k,m in cols]);self.nw=len(cols)+1
        self.nh=2*nr+1;self.nr=nr;self.n=self.nw+self.nh
        self.frequency=np.r_[self.modes,0.]
        self.extra_knots=np.unique(np.r_[distinct,self.stop*.7])
    def basis(self,s,theta):
        s=np.asarray(s);theta=np.asarray(theta);stop=self.stop
        rr=[np.nan_to_num(self.bs(s,nu=j),nan=0.) for j in range(3)]
        x=s/(.7*stop);g,g1,g2=roof.smooth(x);lift=(g,g1/(.7*stop),g2/(.7*stop)**2)
        th=theta[:,None]*self.modes[None,:]-self.sin[None,:]*(np.pi/2)
        U=[np.cos(th+j*np.pi/2)*self.modes[None,:]**j for j in range(3)]
        order=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        out=[]
        for i,j in order:
            M=np.empty((len(s),len(theta),self.nw))
            M[:,:,:-1]=rr[i][:,None,self.ridx]*U[j][None]
            M[:,:,-1]=(lift[i] if j==0 else np.zeros(len(s)))[:,None]
            out.append(M.reshape(-1,self.nw))
        D=np.zeros((len(s),2,self.nh))
        D[:,0,:self.nr]=rr[0];D[:,1,self.nr:2*self.nr]=rr[0];D[:,:,-1]=lift[0][:,None]
        return out,D
    def original(self,s,ids):
        rad=roof.derivs(self.world,s);W=previous.six(rad)[:,ids]
        h=self.metric(np.minimum(s,self.mnodes[-1]));h[s>=self.mnodes[-1]]=np.log(self.flat)
        return W,h
    def sample(self,s,ids,coeff):
        ids=np.asarray(ids);theta=2*np.pi*ids/2048
        W,h=self.original(s,ids);T=W.reshape(-1,6,3)
        B,D=self.basis(s,theta)
        for i in range(6):
            for c in range(3):
                active=np.flatnonzero(self.coord==c)
                T[:,i,c]+=B[i][:,active]@coeff[active]
        # W[:,ids] can have an angular-major memory order.
        W=T.reshape(len(s),len(ids),6,3)
        h+=D@coeff[self.nw:]
        return W,h,B,D
def shell(W,h,s,S):
    ns,nu=W.shape[:2];r=np.repeat(S-s,nu);w=W.reshape(-1,6,3)
    T=w[:,1:3].copy();T[:,1]/=r[:,None]
    N=normalize(np.cross(T[:,1],T[:,0]));G=T@tr(T);det=np.linalg.det(G)
    if np.min(det)<1e-15 or not np.all(np.isfinite(det)):raise ArithmeticError("cap tangent rank failure")
    invG=np.linalg.inv(G);dual=invG@T;L=np.linalg.inv(np.linalg.cholesky(G))
    W2=w[:,3:].copy();W2[:,1]/=r[:,None];W2[:,2]/=r[:,None]**2
    normal=np.einsum("pic,pc->pi",W2,N)
    II=normal[:,[0,1,1,2]].reshape(-1,2,2)
    k,V=np.linalg.eigh(L@II@tr(L));axis=tr(L)@V
    hh=np.repeat(h,nu,axis=0);scale=np.exp(-hh)
    eig,E=np.linalg.eigh(scale[:,:,None]*G*scale[:,None,:])
    return dict(w=w,T=T,W2=W2,N=N,G=G,dual=dual,k=k,axis=axis,log=np.log(eig),rays=scale[:,:,None]*E,r=r,h=hh,rank=np.sqrt(det))
def metric_row(model,sh,B,D,j,side,nth):
    u=sh["rays"][j,:,side];v=u@sh["T"][j]
    row=2*(u[0]*B[1][j]+u[1]*B[2][j]/sh["r"][j])*v[model.coord]/(v@v)
    target=-2*(u*np.exp(sh["h"][j]))**2@D[j//nth]
    return np.r_[row,target]
def focal_row(model,sh,B,j,side):
    u=sh["axis"][j,:,side];v=u@sh["T"][j];n=sh["N"][j];k=sh["k"][j,side];r=sh["r"][j]
    two=np.array([u[0]**2,2*u[0]*u[1],u[1]**2]);x=two@sh["W2"][j];dx=sh["dual"][j]@x
    f=two[0]*B[3][j]+two[1]*B[4][j]/r+two[2]*B[5][j]/r**2
    b0=B[1][j];b1=B[2][j]/r
    row=n[model.coord]*(f-dx[0]*b0-dx[1]*b1)-2*k*(u[0]*b0+u[1]*b1)*v[model.coord]
    return previous.R*np.sign(k)*row
def cloud(sh,W,S,s,raw_state,angle_ids,radial_stride,angular_stride,tip):
    ns,nu=W.shape[:2];zidx=angle_ids[::angular_stride];m=len(zidx)
    h=raw_state[::4][:,zidx];hard=h[:-1,:,11:14].reshape(-1,3);nh=h[:-1,:,8:11].reshape(-1,3)
    ids=np.arange(ns*nu).reshape(ns,nu)[::radial_stride,::angular_stride].ravel()
    P=np.vstack((hard,sh["w"][ids,0],[0,tip,0]));N=np.vstack((nh,sh["N"][ids],[0,-1,0]))
    idx=np.r_[np.full(len(hard),-1),ids,-2].astype(int)
    refl=np.array([1,-1,1]);waist=h[0,:,11:14].copy();waist[:,1]=0
    return (np.vstack((P,P*refl,waist)),normalize(np.vstack((N,N*refl,nh[:m]))),
        np.r_[idx,idx,np.full(m,-1)].astype(int),np.r_[np.ones(len(P)),-np.ones(len(P)),np.ones(m)])
def rolling(cloud,max_per_kind=75):
    P,N,idx,refl=cloud;bank=[[],[]];R=previous.R
    for i in range(0,len(P),96):
        X=P[i:i+96];n=N[i:i+96];d=P[None]-X[:,None]
        den=np.sum(d*d,axis=2);a=np.einsum("ijc,ic->ij",d,n);b=np.einsum("ijc,jc->ij",d,N)
        dif=np.maximum(0.,2-2*n@N.T);t=np.arange(len(X));den[t,i+t]=np.inf
        near=2*R*abs(a)/den
        opposite=R*(abs(a+b)+np.hypot(a+b,np.sqrt(np.where(np.isfinite(den),den,0)*dif)))/den
        for j,M in enumerate((near,opposite)):
            if not np.isfinite(M).all():raise ArithmeticError("a distinct material pair coincides")
            q=np.argmax(M,axis=1);bank[j].extend((float(x),int(i+a0),int(b0),bool(j)) for a0,(x,b0) in enumerate(zip(M[t,q],q)))
    return [sorted(k,reverse=True)[:max_per_kind] for k in bank]
def foot_row(model,sh,B,cloud,item):
    P,N,i0,reflect=cloud;rate,i,j,op=item;r=previous.R
    d=P[j]-P[i];dd=d@d;gi=N[i];gj=N[j]
    if op:
        raw=d@(gi+gj);delta=gi-gj;root=np.hypot(raw,np.sqrt(dd)*np.linalg.norm(delta))
        if root<1e-18:raise ArithmeticError("opposite ray derivative singular")
        k=rate/r
        vd=r*(k*np.sign(raw)*(gi+gj)-k*k*d)/root
        ni=r*(k*np.sign(raw)*d+delta)/root;nj=r*(k*np.sign(raw)*d-delta)/root
    else:
        sg=np.sign(gi@d);vd=2*r*sg*gi/dd-2*rate*d/dd;ni=2*r*sg*d/dd;nj=np.zeros(3)
    result=np.zeros(model.nw)
    for k,sx,sn in ((i,-vd,ni),(j,vd,nj)):
        node=int(i0[k])
        if node==-1:continue
        mirror=np.array([1.,reflect[k],1.]);sx=sx*mirror;sn=sn*mirror
        if node==-2:result[-1]+=sx[1];continue
        dual=sh["dual"][node]@sn;N0=sh["N"][node]
        result+=B[0][node]*sx[model.coord]-N0[model.coord]*(B[1][node]*dual[0]+B[2][node]*dual[1]/sh["r"][node])
    return result
