"""One C2 closed world through the exact Gamma20 product, both negative annuli and the existing certified caps."""
from pathlib import Path
import json,hashlib,time
from fractions import Fraction
import numpy as np
from scipy.special import betainc
from scipy.spatial.distance import cdist
import r940_build_a_new_exact_waist_with_an_arclength_smooth_curvature_transition as waist
import r940_define_a_single_piecewise_biquintic_world_cap_with_periodic_angular_jets_and_its_exact_hard_and_planar_edges as quilt
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as canonical
OUT="complete-gamma20-original-waist-negative-annuli-and-canonical-caps"
HARD_SHA="6af6ab61cd25d620019ce1f20cfea6c08b84d92ae8d7b1c26038b16ded26e28a"
order=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def dot(x,y):return np.einsum("...d,...d->...",x,y)
def norm(v):return np.linalg.norm(v,axis=-1)
def lift(x,d):return x[...,None]*d

def fourier_values(f,u,j):
    k=np.arange(len(f));a=np.unique(u,return_inverse=True);e=np.exp(1j*a[0][:,None]*k)*(1j*k)**j
    return (e@f).real[a[1]]

class Sleeve(quilt.Canonical):
    def __init__(self,ell,Q,lo,hi,curve,height):
        self.s=ell;self.jet=Q;self.n=Q.shape[1];self.h=2*np.pi/self.n
        self.low,self.high,self.curve,self.height=lo,hi,curve,height;self.S=ell[-1]
    def edge(self,u,i,j,sign):return fourier_values((self.high if sign else self.low)[:,i],u,j)
    def correction(self,u,j):
        G=self.curve(self.curve.R*u)[j]*self.curve.R**j
        if j==0:G[:,1]+=self.height
        return G-self.edge(u,0,j,0)
    def field(self,s,u):
        Y=super().field(s,u);s=np.asarray(s);u=np.asarray(u)
        lo=.08;hi=.45;z=np.clip((s-lo)/(hi-lo),0.,1.)
        W=np.array([1-z**3*(10-15*z+6*z*z),-30*z*z*(1-z)**2/(hi-lo),
                    -60*z*(1-z)*(1-2*z)/(hi-lo)**2])
        ix=s<hi
        if ix.any():
            au,inv=np.unique(u[ix],return_inverse=True)
            dg=[self.correction(au,j)[inv] for j in range(3)]
            for k,(i,j) in enumerate(order):Y[ix,k]+=W[i,ix,None]*dg[j]
        return Y
    def tensors(self,s,n):
        u=np.arange(n)*2*np.pi/n
        v=np.concatenate([self.field(np.repeat(s[i:i+6],n),np.tile(u,len(s[i:i+6]))).reshape(-1,n,6,3)
                          for i in range(0,len(s),6)])
        return v

def radial_C(s,cfg,curve):
    rate=float(Fraction(cfg["maximum_weak_meridian_curvature"]));ramp=float(Fraction(cfg["curvature_ramp_length"]))
    z=np.minimum(s,ramp);g,q=np.polynomial.legendre.leggauss(32)
    y=z[:,None]*(1+g[None,:])/2/ramp
    b=rate*ramp*(y*betainc(9,9,y)-.5*betainc(10,9,y))
    i=z/2*(np.sin(b)@q)
    ix=s>ramp
    i[ix]+=(np.cos(rate*ramp/2)-np.cos(rate*(s[ix]-ramp/2)))/rate
    return curve.R*(1+i/curve.rw)

def define():
    [cf]=list(Path("canonical").rglob(canonical.OUT+".npz"))
    with np.load(cf) as f:
        cap=quilt.Canonical(f["s"],f["jet"],f["hard"],float(f["tip"]),float(f["flat"]),float(f["S"]))
    [hf]=list(Path("actual-shoulder").rglob("actual-new-arclength-smooth-negative-collar-2048.npz"))
    if hashlib.sha256(hf.read_bytes()).hexdigest()!=HARD_SHA:raise ValueError("original shoulder changed")
    [hist]=list(Path("actual-shoulder").rglob("*2048-history.json"));hist=json.loads(hist.read_text())
    with np.load(hf) as f:
        ell=f["meridian_arclength"];a=f["complete_periodic_frame_states"]
        cp=json.loads(str(f["exact_curve_definition_json"]));cfg=json.loads(str(f["exact_negative_metric_definition_json"]))
    h=float(Fraction(cp["central_half_height"]));curve=waist.NewCircularSeatWaist(cp)
    if a.shape!=(49,2048,14) or len(hist)!=len(ell):raise ValueError("incomplete negative annulus")
    co=(np.array([z["K"] for z in hist])[:,None]+a[:,:,1]**2)/a[:,:,0]
    W=np.stack([a[:,:,11:14],a[:,:,5:8],lift(co,a[:,:,8:11])],axis=2)
    lower=np.stack([quilt.fourier(W[0,:,i]) for i in range(3)],axis=1)
    lower[:,1:]=0.;lower[0,1,1]=1.
    Q=np.empty((len(ell),256,3,3,3))
    for t in range(len(ell)):
        for i in range(3):
            for j in range(3):Q[t,:,i,j]=quilt.nodal_derivative(W[t,:,i],j)[::8]
    return Sleeve(ell,Q,lower,cap.hard,curve,h),cap,cp,cfg

def prices(W):
    T=W[:,:,[1,2]]
    G=T@T.swapaxes(-1,-2);n=np.cross(W[:,:,2],W[:,:,1]);A=norm(n);n/=A[:,:,None]
    I=np.empty_like(G);b=np.einsum("snjc,snc->snj",W[:,:,3:],n)
    I[:,:,0,0]=b[:,:,0];I[:,:,0,1]=I[:,:,1,0]=b[:,:,1];I[:,:,1,1]=b[:,:,2]
    B=np.linalg.inv(np.linalg.cholesky(G))
    k=np.linalg.eigvalsh(B@I@B.swapaxes(-1,-2));return G,n,k,A

def sampled_balls(a,n,b,m,self_feet=False):
    # All four signed constraints, using the stable positive root for the opposite-sphere inverse radius.
    vals=np.zeros(4);pair=[None]*4
    for i in range(0,len(a),56):
        sl=slice(i,i+56);d=b[None,:,:]-a[sl,None,:];D=dot(d,d);np.maximum(D,1.e-28,out=D)
        p=np.einsum("ijk,ik->ij",d,n[sl]);q=np.einsum("ijk,jk->ij",d,m)
        dn=n[sl,None,:]-m[None,:,:];bn=p+q
        rr=np.sqrt(np.maximum(bn*bn+D*dot(dn,dn),0.))
        R=(2.02*abs(p)/D,2.02*abs(q)/D,1.01*(rr+bn)/D,1.01*(rr-bn)/D)
        for j,v in enumerate(R):
            if self_feet:
                idx=np.arange(i,min(i+56,len(a)));v[np.arange(len(idx)),idx]=0.
            ix=np.unravel_index(np.argmax(v),v.shape)
            if v[ix]>vals[j]:vals[j]=v[ix];pair[j]=[int(i+ix[0]),int(ix[1])]
    return dict(ratios=vals.tolist(),indices=pair)

def grid(C,s,n):
    u=2*np.pi*np.arange(n)/n
    return np.concatenate([C.field(np.repeat(v,n),np.tile(u,len(v))).reshape(-1,n,6,3) for v in np.array_split(s,max(1,len(s)//4)) if len(v)])

def main():
    start=time.perf_counter();S,C,cp,cfg=define()
    ell=np.unique(np.r_[S.s,(S.s[1:]+S.s[:-1])/2,(3*S.s[1:]+S.s[:-1])/4,(S.s[1:]+3*S.s[:-1])/4])
    W=S.tensors(ell,512);G,N,k,A=prices(W);cc=radial_C(ell,cfg,S.curve)
    sc=np.broadcast_to(np.array([1.,0.]),G.shape[:-1]).copy();sc[:,:,1]=1/cc[:,None]
    ev=np.linalg.eigvalsh(G*sc[:,:,:,None]*sc[:,:,None,:]);diam=2*norm(W[:,:,0]).max()
    u=np.arange(2048)*2*np.pi/2048;lo=S.field(np.zeros(len(u)),u);hi=S.field(np.full(len(u),S.S),u)
    actual=C.field(np.zeros(len(u)),u)
    lower=S.curve(S.curve.R*u);expected=np.zeros_like(lo);expected[:,0]=lower[0];expected[:,0,1]+=S.height
    expected[:,1,1]=1.;expected[:,2]=S.curve.R*lower[1];expected[:,5]=S.curve.R**2*lower[2]
    report=dict(complete=False,actual_original_shoulder=48285914252,actual_canonical_disk=48304160070,
                checked_angles=512,checked_shoulder_radii=len(ell),max_relative_shoulder_gram=float(abs(ev-1).max()),
                shoulder_principal_ratios=(1.01*np.max(abs(k),axis=(0,1))).tolist(),shoulder_min_area=float(A.min()),
                shoulder_position_diameter=float(diam),actual_cylinder_to_shoulder_six_error=np.max(abs(lo-expected),axis=(0,2)).tolist(),
                actual_shoulder_to_canonical_cap_six_error=np.max(abs(hi-actual),axis=(0,2)).tolist())
    # One coarse world cloud, containing all complete circles and the central product. The exact
    # seam is included once on just one side to avoid dividing a zero chord by its small remainder.
    ix=np.arange(0,len(ell),8);a=W[ix,::8,0].reshape(-1,3);n=N[ix,::8].reshape(-1,3)
    ss=np.unique(np.r_[C.s[1::10],np.linspace(C.s[-1],C.S,8,endpoint=False)])
    cs=grid(C,ss,64);_,cn,_,_=prices(cs);b=cs[:,:,0].reshape(-1,3);m=cn.reshape(-1,3)
    zz=np.linspace(0.,S.height,9,endpoint=False);th=np.arange(64)*2*np.pi/64
    g,t,_=S.curve(S.curve.R*th);t=t/norm(t)[:,None];up=np.zeros_like(t);up[:,1]=1
    cylinder=np.repeat(g[None,:,:],len(zz),axis=0);cylinder[:,:,1]+=zz[:,None]
    c=cylinder.reshape(-1,3);v=np.tile(np.cross(t,up),(len(zz),1));mirror=np.array([1.,-1.,1.])
    report["balls"]={}
    for label,aa,nn,bb,mm,same in (("shoulder",a,n,a,n,True),("shoulder_to_cap",a,n,b,m,False),
        ("shoulder_to_waist",a,n,c,v,False),("opposite_shoulders",a,n,a*mirror,n*mirror,False),
        ("shoulder_to_opposite_cap",a,n,b*mirror,m*mirror,False),("cap_to_waist",b,m,c,v,False),
        ("cap_to_opposite_waist",b,m,c*mirror,v*mirror,False),("shoulder_to_opposite_waist",a,n,c*mirror,v*mirror,False)):
        report["balls"][label]=sampled_balls(aa,nn,bb,mm,same)
    np.savez_compressed(OUT+".npz",ell=S.s,jet=S.jet,initial_fourier=S.low,canonical_edge_fourier=S.high,
                        curve_parameters=np.asarray(json.dumps(cp,sort_keys=True)),radial_profile_parameters=np.asarray(json.dumps(cfg,sort_keys=True)))
    report.update(complete=True,seconds=time.perf_counter()-start)
    Path(OUT+".json").write_text(json.dumps(report,separators=(",",":"),allow_nan=False));print("COMPLETE NEW ORIGINAL-WAIST C2 SHOULDER AND CAP",json.dumps(report),flush=True)
if __name__=="__main__":main()
