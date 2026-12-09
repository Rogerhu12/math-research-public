"""A closed disk from the complete negative shoulder. All material derivatives come from one position."""
import hashlib,itertools,json,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BPoly,CubicSpline
from scipy.optimize import minimize_scalar

OUT="complete-positive-and-flat-pole-cap-of-the-broader-arclength-shoulder"
FILE="actual-new-arclength-smooth-negative-collar-2048.npz"
SHA="6af6ab61cd25d620019ce1f20cfea6c08b84d92ae8d7b1c26038b16ded26e28a"
R=1.01
def load_front():
    [path]=list(Path("actual-shoulder").rglob(FILE))
    if hashlib.sha256(path.read_bytes()).hexdigest()!=SHA:raise ValueError("incorrect frozen shoulder")
    with np.load(path) as f:
        return f["actual_last_position_six"],f["complete_periodic_frame_states"],f["meridian_arclength"]
def step(t):
    v=np.clip(t,0,1)
    return v**3*(10+v*(-15+6*v))
def step_int(t):
    v=np.clip(t,0,1)
    return v**4*(2.5+v*(-3+v))+np.maximum(t-1,0)
def unit(v):return v/np.linalg.norm(v,axis=-1,keepdims=True)
def angular(v,k,axis=-2):
    n=v.shape[axis];freq=(1j*np.arange(n//2+1))**k
    if k%2==1:freq[-1]=0
    shape=[1]*v.ndim;shape[axis]=len(freq)
    return np.fft.irfft(np.fft.rfft(v,axis=axis)*freq.reshape(shape),n=n,axis=axis)

class Disk:
    def __init__(self,front,N,settings):
        self.F=front[:,0];self.V=front[:,2];self.N=N
        self.n0=np.sum(front[:,5]*N,axis=1)
        rho,b0,b1,lp,ri,lift,anisotropy=settings
        self.settings=settings;self.b0=b0;self.b1=b1;self.lp=lp;self.ri=ri
        angle=2*np.pi*np.arange(len(front))/len(front)
        self.e=np.column_stack((np.cos(angle),np.zeros(len(angle)),np.sin(angle)))
        self.curv=1/(rho*(1+anisotropy*np.cos(2*angle)))
        self.end=np.arctan2(self.V[:,1],-N[:,1])
        if np.min(self.end)<=.1:raise ValueError("horizontal terminal tangent does not face the interior")
        self.length=self.end/(self.curv*(1-(b0+b1)/2)+self.n0*b0/2)
        # A fixed material collar width, the same at every angle. Both ends have dp/ds=1.
        self.A=1.65;self.total=self.A+lp+ri;self.nodes,self.weights=leggauss(14)
        E,D,Z=self.bend(np.array([self.A]))
        E=E[0];D=D[0];self.tip=float(np.mean(E[:,1])+lift)
        top=self.ri*self.e;top[:,1]=self.tip
        zero=np.zeros_like(E)
        self.roof=BPoly.from_derivatives([0.,lp],[[E,D,zero],[top,-self.e,zero]])
    def profile(self,u):
        w0=u-self.b0*step_int(u/self.b0)
        w1=self.b1*step_int((u-1+self.b1)/self.b1)
        angle=self.length*(self.n0*w0+self.curv*(u-w0-w1))
        curvature=self.n0*(1-step(u/self.b0))+self.curv*(step(u/self.b0)-step((u-1+self.b1)/self.b1))
        return angle,curvature
    def bend(self,s):
        t=(s/self.A)[:,None];L=self.length;A=self.A
        p=A*t+(L-A)*step(t)
        speed=1+(L-A)/A*(30*t**2*(1-t)**2)
        acc=(L-A)/A**2*60*t*(1-t)*(1-2*t)
        u=np.clip(p/L,0,1);C=np.zeros_like(u);S=C.copy()
        for lo,hi in ((0,self.b0),(self.b0,1-self.b1),(1-self.b1,1.)):
            width=np.maximum(0.,np.minimum(hi,u)-lo)
            if not np.any(width):continue
            for node,weight in zip(self.nodes,self.weights,strict=True):
                phase,_=self.profile(lo+width*(1+node)/2)
                C+=width*weight*np.cos(phase)/2;S+=width*weight*np.sin(phase)/2
        ang,k=self.profile(u)
        Tang=np.cos(ang)[:,:,None]*self.V+np.sin(ang)[:,:,None]*self.N
        Nor=-np.sin(ang)[:,:,None]*self.V+np.cos(ang)[:,:,None]*self.N
        X=self.F+(L*C)[:,:,None]*self.V+(L*S)[:,:,None]*self.N
        return X,speed[:,:,None]*Tang,(speed**2*k)[:,:,None]*Nor+acc[:,:,None]*Tang
    def radial(self,s):
        s=np.asarray(s);data=np.empty((len(s),3,len(self.F),3))
        m=s<=self.A
        if np.any(m):data[m]=np.stack(self.bend(s[m]),axis=1)
        inner=s>=self.A+self.lp;mid=~(m|inner)
        if np.any(mid):
            for d in range(3):data[mid,d]=self.roof(s[mid]-self.A,nu=d)
        if np.any(inner):
            r=self.total-s[inner];data[inner,0]=r[:,None,None]*self.e;data[inner,0,:,1]=self.tip
            data[inner,1]=-self.e;data[inner,2]=0
        return data
    def depths(self,number):
        return np.unique(np.r_[np.linspace(0,self.A,number+1),np.linspace(self.A,self.A+self.lp,number+1),self.total-self.ri/2])
def six(rad):
    X,Fs,Fss=rad[:,0],rad[:,1],rad[:,2]
    return np.stack((X,Fs,angular(X,1),Fss,angular(Fs,1),angular(X,2)),axis=2)
def geom(W,r):
    T=W[:,:,1:3].copy();T[:,:,1]/=r[:,None,None]
    n=np.cross(T[:,:,1],T[:,:,0]);areas=np.linalg.norm(n,axis=2);n=n/np.maximum(areas[:,:,None],1e-30)
    G=T@np.swapaxes(T,-1,-2);det=np.linalg.det(G)
    if np.min(det)<=1e-14:return None
    L=np.linalg.inv(np.linalg.cholesky(G))
    b=np.einsum("splc,spc->spl",W[:,:,3:],n)
    raw=np.stack((b[:,:,0],b[:,:,1]/r[:,None],b[:,:,1]/r[:,None],b[:,:,2]/r[:,None]**2),axis=-1).reshape(G.shape)
    k=np.linalg.eigvalsh(L@raw@np.swapaxes(L,-1,-2))
    return G,n,k,areas
def optimize_ring(g):
    def extrem(x,full=False):
        a=np.exp(-x)*g[:,0,0];b=np.exp(x)*g[:,1,1];c=g[:,0,1]
        disc=np.hypot(a-b,2*c);top=(a+b+disc)/2
        bot=np.linalg.det(g)/top
        lo=max(1e-25,float(bot.min()));hi=float(top.max())
        return ((np.log(hi/lo))/2,(np.log(hi)+np.log(lo))/2) if full else np.log(hi/lo)
    a=minimize_scalar(extrem,bounds=(-7.,7.),method="bounded",options={"xatol":3e-9}).x
    cost,scale=extrem(a,True);return [(scale+a)/2,(scale-a)/2,cost]
def target(s,total,values):
    # Actual smooth positive comparison with a Euclidean polar neighborhood.
    C=3.563707776334819;Cp=3.502386102505648/20*np.sin(.6*1.1)
    Cpp=3.502386102505648/20*np.cos(.6*1.1)*.6
    y=values[:,:2].copy();y[0]=[0,np.log(C/total)];y[-1]=[0,0]
    first=np.array([0.,Cp/C+1/total]);second=np.array([0.,Cpp/C-(Cp/C)**2+1/total**2])
    natural=CubicSpline(s,y,bc_type=((1,first),(1,np.zeros(2))))
    y1=natural(s,1);y2=natural(s,2);y1[0]=first;y2[0]=second;y1[-1]=y2[-1]=0
    return BPoly.from_derivatives(s,np.stack((y,y1,y2),axis=1))
def stats(d,s,W,fit=False):
    payload=geom(W,d.total-s)
    if payload is None:return None
    G,n,k,a=payload
    ratio=np.log(np.maximum(1e-20,G[:,:,0,0].max(1)/G[:,:,0,0].min(1)))
    ratio=np.maximum(ratio,np.log(G[:,:,1,1].max(1)/G[:,:,1,1].min(1)))
    X=W[:,:,0];focal=float(R*np.max(abs(k)));D=2*float(np.linalg.norm(X,axis=-1).max())
    # Orientation of the top at the flat pole is toward -world y. Interior folds are monitored independently.
    km=k[...,0]*k[...,1]
    rec=dict(focal=focal,diameter=max(D,2*abs(d.tip)),rank_lower=float(a.min()),unavoidable_diagonal_half_log=float(ratio.max()/2),
      negative_K=float(km.min()),positive_K=float(km.max()),pole_height=d.tip)
    if fit:
        vs=np.asarray([optimize_ring(g) for g in G]);met=target(s,d.total,vs)
        rec["best_free_ring_half_log"]=float(vs[:,2].max())
        rec["maximum_normalized_offdiagonal"]=float(np.max(abs(G[:,:,0,1])/np.sqrt(G[:,:,0,0]*G[:,:,1,1])))
        return rec,met
    return rec
def all_normal_pairs(P,N):
    # Evaluate the whole ordered sample; diagonal coincident material labels are removed when the mesh is assembled.
    mx=np.zeros(2);who=[None,None]
    for i in range(0,len(P),128):
        X=P[i:i+128];n=N[i:i+128]
        D=P[None]-X[:,None];dd=np.einsum("ijk,ijk->ij",D,D)
        dn=np.einsum("ijk,ik->ij",D,n);dq=np.einsum("ijk,jk->ij",D,N)
        normdiff=np.maximum(0,2-2*n@N.T)
        dd[np.arange(len(X)),np.arange(i,i+len(X))]=np.inf
        with np.errstate(invalid="ignore",divide="ignore"):
            near=2*R*abs(dn)/dd
            # hypot avoids subtracting close vectors. The diagonal is explicitly excluded.
            far=R*(abs(dn+dq)+np.hypot(dn+dq,np.sqrt(np.where(np.isfinite(dd),dd,0)*normdiff)))/dd
        for a,v in enumerate((near,far)):
            if not np.isfinite(v).all():raise ArithmeticError("distinct material sites coincide")
            t=int(np.argmax(v));j,h=np.unravel_index(t,v.shape)
            if v[j,h]>mx[a]:mx[a]=v[j,h];who[a]=[i+int(j),int(h)]
    return mx.tolist(),who
def folded_samples(d,s,W,state,nang):
    stride=len(d.F)//nang
    # Exclude the shared final negative ring, keep it once as the first cap ring.
    S=state[::4,::len(state[0])//nang]
    upper=S[:-1,:,11:14].reshape(-1,3);nu=S[:-1,:,8:11].reshape(-1,3)
    G,n,k,a=geom(W,d.total-s)
    X=W[:,::stride,0].reshape(-1,3);n=n[:,::stride].reshape(-1,3)
    top=np.vstack((upper,X,[0,d.tip,0]));N=unit(np.vstack((nu,n,[0,-1,0])))
    refl=np.array([1,-1,1])
    seam=state[0,::len(state[0])//nang,11:14].copy();seam[:,1]=0.
    return np.vstack((top,top*refl,seam)),np.vstack((N,N*refl,unit(state[0,::len(state[0])//nang,8:11])))
def main():
    start=time.perf_counter();F,S,ell=load_front()
    if F.shape!=(2048,6,3) or S.shape!=(49,2048,14):raise ValueError("unexpected hard position registration")
    # Each parameter is a new spatial cap. The negative shoulder is never integrated again.
    records=[]
    for args in itertools.product((1.03,1.12,1.23),(.085,),(.09,),(1.3,2.2,3.1),(.38,.65),(-.15,.08,.28),(-.055,.045)):
        disk=Disk(F[::16],S[-1,::16,8:11],args);s=disk.depths(18);W=six(disk.radial(s))
        st=stats(disk,s,W)
        if st is None:continue
        # Prefer a feasible support and focal radius while retaining a physically regular polar map.
        score=20*max(0.,st["focal"]-.99)+6*max(0.,st["diameter"]-10.1)+.06*st["unavoidable_diagonal_half_log"]
        records.append(dict(settings=args,coarse=st,score=score))
    if not records:raise ArithmeticError("every complete flat-pole candidate lost rank")
    records.sort(key=lambda v:v["score"])
    best=None;finalists=[]
    for row in records[:8]:
        d=Disk(F[::4],S[-1,::4,8:11],row["settings"]);s=d.depths(35);W=six(d.radial(s));pr=stats(d,s,W,True)
        if pr is None:continue
        numerical,met=pr;sball=d.depths(15);wb=six(d.radial(sball));P,N=folded_samples(d,sball,wb,S,64)
        rates,which=all_normal_pairs(P,N)
        cost=20*max(0.,max(*rates,numerical["focal"])-.99)+6*max(0.,numerical["diameter"]-10.1)+.10*numerical["best_free_ring_half_log"]
        item=dict(settings=row["settings"],actual_prices=numerical,ordinary_opposite=rates,foot_indices=which,sample_count=len(P),score=cost)
        finalists.append(item)
        if best is None or cost<best[0]:best=(cost,item)
    if best is None:raise ArithmeticError("fine rank lost at every coarse finalist")
    args=best[1]["settings"];d=Disk(F,S[-1,:,8:11],args);s=d.depths(65);s=np.unique(np.r_[s,d.total])
    # Each ring stores position and its first two radial derivatives. Angle derivatives are
    # the full periodic Fourier derivatives of that same function including its Nyquist mode.
    rad=d.radial(s);surface=BPoly.from_derivatives(s,rad,extrapolate=False)
    table=s[:-1];data=six(np.stack([surface(table,nu=i) for i in range(3)],axis=1));report,metric=stats(d,table,data,True)
    mids=(s[:-1]+s[1:])/2;held=six(np.stack([surface(mids,nu=i) for i in range(3)],axis=1))
    metric_end=table[-1];par=metric(np.minimum(mids,metric_end));par[mids>metric_end]=0
    G,n,k,a=geom(held,d.total-mids);D=np.exp(-par);M=D[:,None,:,None]*G*D[:,None,None,:]
    logs=np.log(np.linalg.eigvalsh(M))
    order=[0,2,1,5,4,3];edge=np.max(abs(data[0]-F[:,order]),axis=(0,2))
    allstat=dict(complete=True,source_run=48285914252,source_sha256=SHA,negative_collar_reintegrated=False,
        settings=args,coarse_candidates=len(records),finalists=finalists,full_angle_knots_prices=report,
        independent_midpoint_comparison_peak=float(np.max(abs(logs))),midpoint_focal=float(R*np.max(abs(k))),
        midpoint_minimum_normalized_area=float(a.min()),retained_edge_six_absolute_error=edge.tolist(),
        radial_width=d.total,flat_pole_radius=d.ri,negative_boundary_radius=1.01,
        surface_control_shape=list(rad.shape),comparison_note="A positive radial metric with both angular shears measured. Midpoint values are independently evaluated from the defining world position.",
        wall_seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",radial_nodes=s,position_radial_twojets=rad,
        common_metric_nodes=metric.x,common_log_metric_bernstein=metric.c,
        material_angle=np.arange(2048)*2*np.pi/2048,pole_height=d.tip,full_material_width=d.total,seed_settings=args)
    Path(OUT+".json").write_text(json.dumps(allstat,separators=(",",":"),allow_nan=False))
    print("COMPLETE NEW SHOULDER CLOSES TO A REGULAR FLAT POLE",json.dumps(allstat,allow_nan=False),flush=True)
if __name__=="__main__":main()
