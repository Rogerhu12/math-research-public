"""Place true initial curvature waves at both characteristic feet of the same terminal angle."""
from pathlib import Path
from math import comb
import hashlib
import json
import sys
import numpy as np
from scipy.interpolate import BSpline, make_interp_spline
import r940_carry_seat_preserving_curvature_changes_through_a_fixed_width_saddle_before_pricing_the_actual_final_phase as band

TAU=2*np.pi

def smooth_foot_maps(par,cfg):
    n=2048
    u=TAU*np.arange(n)/n
    sp,X,T,V,N,s,P,meta=band.seed(n,64,par,dict(cfg,fraction=0))
    Y=np.c_[sp,sp*0,sp*0+1,sp*0,sp*0]
    d=cfg['d']
    signs=np.array([1.,-1.])
    def f(v,y):
        rho,p,a=y[:,:3].T
        du=band.diff(y[:,[0,1,3,4]])
        h=p*p-d*d*rho*rho
        beta=d*np.tanh(d*v)
        return np.c_[-du[:,1]/a+beta*rho*(1-h),-d*d*du[:,0]/a-beta*p*(1+h),beta*a*h,
                     -d*signs*(1+du[:,2:])/a[:,None]]
    steps=int(np.ceil(cfg['pedestal']*n*d/(.50*TAU)))
    h=cfg['pedestal']/steps
    for j in range(steps):
        t=j*h
        a=f(t,Y);b=f(t+h/2,Y+h*a/2);c=f(t+h/2,Y+h*b/2);e=f(t+h,Y+h*c)
        Y+=h*(a+2*b+2*c+e)/6
    maps=[]
    feet=[]
    for dy in Y[:,3:].T:
        foot=np.r_[u+dy,dy[0]+TAU]
        if np.min(np.diff(foot))<=0: raise ValueError('the incoming foot lost orientation')
        off=np.r_[-dy,-dy[0]]
        maps.append(make_interp_spline(foot,off,k=7,bc_type='periodic'))
        feet.append(foot[:-1])
    return u,sp,Y[:,:3],maps,np.stack(feet,axis=1)

def allocation(u,sp,rs,feet,cfg):
    # z_i=1 uses the plus characteristic, z_i=0 uses the minus characteristic.
    k=cfg['allocation_bins']
    edge=np.floor((feet%TAU)*k/TAU).astype(int)%k
    safety=cfg['r']+.004
    reserve=np.maximum(0,np.interp(feet%TAU,u,sp,period=TAU)-safety)
    for i in range(2):
        f=feet[:,i]
        cut=np.abs((f-np.pi/2+np.pi)%TAU-np.pi)<.205+TAU/k
        for m in range(4):
            cut|=np.abs((f-m*np.pi/2+np.pi)%TAU-np.pi)<TAU/k
        reserve[cut,i]=0
    wt=reserve.prod(axis=1)/np.maximum(.20,rs[:,0])**3
    W=np.zeros((k,k));np.add.at(W,(edge[:,0],edge[:,1]),wt)
    np.fill_diagonal(W,0)
    best=(-1,None)
    rng=np.random.default_rng(10421)
    for run in range(24):
        z=rng.integers(0,2,k)
        for j in range(8*k):
            gain=(1-2*z)*(W@(1-z)-W.T@z)
            ix=int(np.argmax(gain))
            if gain[ix]<=1e-11:break
            z[ix]=1-z[ix]
        val=float(z@W@(1-z))
        if val>best[0]:best=val,z.copy()
    return best

class Phased:
    def __init__(self,par,cfg,mode,delta):
        u,sp,rs,self.maps,ft=smooth_foot_maps(par,cfg)
        self.score,self.slots=allocation(u,sp,rs,ft,cfg)
        self.mode=mode
        self.delta=delta
    def __call__(self,n,nu,par,cfg):
        rad,X,T,V,N,arc,P,meta=band.seed(n,nu,par,dict(cfg,fraction=0))
        u=TAU*np.arange(n)/n
        K=cfg['knots'];dw=TAU/K
        B=BSpline.basis_element(np.arange(9.),extrapolate=False)
        ii=np.floor(u/dw).astype(int);ss=u/dw-ii
        pert=np.zeros((4,n))
        for side,spl in enumerate(self.maps):
            phase=u+spl(u);dp=1+spl(u,nu=1);d2=spl(u,nu=2);d3=spl(u,nu=3)
            co=np.zeros(K)
            for i in range(K):
                x=i*dw;dist=(u-x+np.pi)%TAU-np.pi
                mr=abs(dist)<=4*dw+TAU/n
                if any(abs((x-m*np.pi/2+np.pi)%TAU-np.pi)<=4*dw+1e-12 for m in range(4)):continue
                if abs((x-np.pi/2+np.pi)%TAU-np.pi)<=.205+4*dw+1e-12:continue
                sel=self.slots[int(np.floor((x%TAU)*len(self.slots)/TAU))%len(self.slots)]
                share=.5 if self.mode=='equal' else (sel if side==0 else 1-sel)
                co[i]=share*cfg['fraction']*max(0,rad[mr].min()-cfg['r']-.004)/max(dp[mr])**3
            C=np.zeros((4,n))
            for o in range(-3,5):
                for j in range(4):C[j]+=co[(ii+o)%K]*np.nan_to_num(B(ss-o+4,nu=j))/dw**j
            sn=np.sin(nu*phase+side*self.delta);cs=np.cos(nu*phase+side*self.delta)
            c,cp,cpp,cppp=C
            pert[0]+=c*sn/nu**3
            pert[1]+=cp*sn/nu**3+c*dp*cs/nu**2
            pert[2]+=cpp*sn/nu**3+(2*cp*dp+c*d2)*cs/nu**2-c*dp**2*sn/nu
            pert[3]+=cppp*sn/nu**3+(3*cpp*dp+3*cp*d2+c*d3)*cs/nu**2-3*(cp*dp**2+c*dp*d2)*sn/nu-c*dp**3*cs
        G,F,H,D=pert
        rho=rad+F+D
        meta=dict(minrho=float(rho.min()),maxrho=float(rho.max()),allocation=self.mode,
                  score=self.score,relative_phase=self.delta,
                  four_mark_delta=float(np.max(abs(pert[:,::n//4]))),
                  protected=float(np.max(abs(pert[:,abs(u-np.pi/2)<.205]))))
        return rho,X+F[:,None]*N+H[:,None]*T,T,V,N,arc+G+H,P,meta

def all_supports(state,J,j,r,H):
    rho,p=state[:,:2].T;X,T,V,N=np.split(state[:,4:],4,axis=1)
    w=(J/rho)[:,None]*(V-p[:,None]*T)-j*N
    y=J*T;t=y-np.cross(w,X);F=np.c_[w,t];dF=band.diff(F)
    M=np.pi/len(X)*(F.T@dF-dF.T@F)
    W=np.array([-M[1,2],M[0,2],-M[0,1]])
    S=np.trace(M[:3,3:])/2;A=-M[3,4]
    ell=H*W+M[2,3:]-np.array([0.,0.,S])
    B=X-r*N
    return dict(S=float(S),A=float(A),worst_rim=float(H*S-A-np.max(X@ell)),
                worst_ball=float(H*S-A-np.max(B@ell)-r*np.linalg.norm(ell)),
                least_ball_S=float(S-np.max(B@W)-r*np.linalg.norm(W))), (w,y,X,N,ell,H*S-A)

def pole_scan(xyz,r,Rmax,heights):
    w,y,X,N,ell,base=xyz;ans=None
    if min(w[:,2])<=.02:return dict(positive_axial_weight=False)
    for H in heights:
        if min(H-X[:,2]-r*(1-N[:,2]))<0:continue
        E=X[:,:2]+(np.c_[-y[:,1],y[:,0]]-(X[:,2]-H)[:,None]*w[:,:2])/w[:,2,None]
        ex,ey=E.T;qx=np.roll(ex,-1);qy=np.roll(ey,-1);dx=qx-ex
        bounds=np.sum(N*X,axis=1)-N[:,2]*H-r*(1-N[:,2])
        rad=np.sqrt(max(0,Rmax*Rmax-H*H));kpos=N[:,1]>1e-9;kneg=N[:,1]<-1e-9
        for xx in np.linspace(-rad,rad,1025)[1:-1]:
            b=bounds-N[:,0]*xx;cir=np.sqrt(rad*rad-xx*xx)
            if np.any((abs(N[:,1])<=1e-9)&(b<0)):continue
            lo=max(-cir,max(b[kneg]/N[kneg,1],default=-cir))
            hi=min(cir,min(b[kpos]/N[kpos,1],default=cir))
            mask=((ex<xx)&(xx<=qx))|((qx<xx)&(xx<=ex))
            if not mask.any() or lo>=hi:continue
            yy=ey[mask]+(xx-ex[mask])*(qy[mask]-ey[mask])/dx[mask]
            order=np.argsort(yy)
            deg=np.cumsum(np.sign(dx[mask][order]))[:-1]
            a=np.maximum(lo,yy[order][:-1]);b=np.minimum(hi,yy[order][1:])
            ids=np.flatnonzero(a+1e-7<b)
            for ix in ids:
                pt=np.array([xx,(a[ix]+b[ix])/2,H]);key=(int(deg[ix]),min(float(b[ix]-a[ix]),.005))
                if ans is None or key>ans[0]:ans=(key,dict(degree=key[0],vertical_slice_width=float(b[ix]-a[ix]),P=pt.tolist(),
                                                           own_area_room=float(base-pt@ell)))
    return dict(positive_axial_weight=True,selected=None if ans is None else ans[1])

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
    f=next(Path(sys.argv[3]).rglob(cfg['source']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    par=json.loads(str(np.load(f)['fixed_seed']))
    rr=[];best=None
    for mode,nu,delta in cfg['trials']:
        source=Phased(par,cfg,mode,delta)
        n=2**int(np.ceil(np.log2(max(2048,nu*cfg['points_per_wave']))))
        rows,states=band.run(n,nu,par,cfg,seed_builder=source)
        for row,st in zip(rows,states):
            adds,xyz=all_supports(st['state'],st['J']*st['period']/TAU,st['Jp']*st['period']/TAU,cfg['r'],cfg['H'])
            row['supports']=adds;row['trial']=[mode,nu,delta];rr.append(row)
            score=band.rank(row)+max(0,-adds['worst_ball'])+max(0,-adds['least_ball_S'])
            if best is None or score<best[0]:best=score,(mode,nu,delta),row['phase']
    if best is None:raise ValueError('no complete ending circle')
    score,(mode,nu,delta),phase=best
    source=Phased(par,cfg,mode,delta)
    n=2**int(np.ceil(np.log2(max(4096,nu*cfg['independent_points_per_wave']))))
    rows,ss=band.run(n,nu,par,cfg,[phase],seed_builder=source)
    row=rows[0];st=ss[0];sc=st['period']/TAU
    adds,xyz=all_supports(st['state'],st['J']*sc,st['Jp']*sc,cfg['r'],cfg['H'])
    poles=pole_scan(xyz,cfg['r'],cfg['H'],[.45,.65,.85,1.05,1.25,1.4])
    ff=out/'a-whole-finite-negative-band-from-two-matched-incoming-physical-curvature-waves.npz'
    np.savez_compressed(ff,**st,allocation=source.slots,waist_definition=json.dumps(par))
    sha=hashlib.sha256(ff.read_bytes()).hexdigest()
    (out/'all-true-inputs-margins-and-polar-regions.json').write_text(json.dumps(dict(rows=rr,fine=row,all_support=adds,poles=poles,member=sha)))
    print(json.dumps(dict(rows=[[v['trial'],v['phase'],v['supports']['worst_ball'],v['end']['translated_room'],v['peak'][0]] for v in rr],fine=row,
                    all_support=adds,poles=poles,member=sha)),flush=True)
if __name__=='__main__':main()
