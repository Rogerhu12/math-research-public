"""Develop both sides of the same spatial waist at common negative Gaussian curvature and evaluate the actual exit traces."""
from pathlib import Path
from types import SimpleNamespace
import hashlib,json,sys
import numpy as np
from scipy.integrate import solve_ivp
from r940_construct_a_spatial_tilted_single_waist_with_constant_geodesic_curvature_and_one_pole_passing_three_boundary_degrees import Source,test,TAU,smooth5
from r940_carry_seat_preserving_curvature_changes_through_a_fixed_width_saddle_before_pricing_the_actual_final_phase import rhs,diff
def geom(src,side,B,L,tot,cfg):
    R=src.rb+src.M;beta0=np.arcsin(side*src.beta*R)
    B0=-cfg['K0']*R/np.cos(beta0);w=cfg['birth'];tp=tot-L
    def alpha1(v):return (B0+(B-B0)*smooth5(v/w)[0])*(1-smooth5((v-L)/tp)[0])
    def field(v,g):
        al,j,s=g;a1=alpha1(v);c=np.cos(al)
        return [a1,np.sin(al)/R,np.sqrt(max(0.,a1/max(1e-10,R*j*c)))]
    z=solve_ivp(field,(0,tot),[beta0,1,0],dense_output=True,rtol=4e-12,atol=5e-14,max_step=.005)
    if not z.success:raise ValueError(z.message)
    def get(v):
        beta,J,travel=z.sol(v);jp=np.sin(beta)/R;K=-alpha1(v)*np.cos(beta)/(R*J)
        return J,jp,K,beta,travel
    return get
def state(src,side,n,cfg):
    u=TAU*np.arange(n)/n
    R=src.at(side*u,cfg['K0']);mirror=np.array([1,side,side])
    X=R['X']*mirror;T=R['T']*side*mirror;V=R['V']*side*mirror;N=R['N']*mirror
    rho=1/R['k'];p=R['m']*rho;sp=np.ones(n)*src.C
    return np.c_[rho,p,src.C*R['k'],0*u,X,T,V,N],sp
def measure(state,src,J,jp,K,v,side):
    rho,p,a=state[:,:3].T;X,T,V,N=np.split(state[:,4:],4,axis=1);ds=src.C+diff(state[:,3])
    if np.min(ds)<=0:return None
    D=diff(X);Z=V-p[:,None]*T;dz=rhs(v,state,J,jp,K)
    shift=-p/J;shift_u=-diff(p)/J;shift_v=-dz[:,1]/J+p*jp/J**2
    Fs=D/ds[:,None];Fv=Z-shift[:,None]*Fs
    Fss=(diff(D)-diff(ds)[:,None]*Fs)/ds[:,None]**2
    Fsv=(diff(Z)-shift_u[:,None]*Fs)/ds[:,None]-shift[:,None]*Fss
    Zvv=dz[:,10:13]-dz[:,1,None]*T-p[:,None]*dz[:,7:10]
    Fvv=Zvv-shift_v[:,None]*Fs-2*shift[:,None]*Fsv-shift[:,None]**2*Fss
    xarc=Fs/J;Np=np.cross(xarc,Fv);qr=np.linalg.norm(Np,axis=1);Np/=qr[:,None]
    def dot(a,b):return np.sum(a*b,axis=1)
    E=dot(xarc,xarc);G=dot(Fv,Fv);F=dot(xarc,Fv);det=E*G-F*F
    gram=(np.sqrt((E-G)**2+4*F*F)+abs(E+G-2))/2
    k=-dot(Fss,Np)/J**2;m=-dot(Fsv,Np)/J;nn=-dot(Fvv,Np)
    k0=1/rho;m0=p/rho;n0=(m0*m0+K)/k0
    trace=(G*k+E*nn-2*F*m)/det;disc=np.maximum(0.,trace*trace-4*(k*nn-m*m)/det)
    foc=src.r*(abs(trace)+np.sqrt(disc))/2
    nom=src.r*(abs(k0+n0)+np.sqrt((k0-n0)**2+4*m0*m0))/2
    centers=X-src.r*Np
    pole=np.array([0.,0.,side*(2.25-src.r)])
    return dict(antipodal_ball_diameter=float(2*(src.r+np.linalg.norm(centers[:,:2],axis=1).max())),
                north_pole_ball_diameter=float(2*src.r+np.linalg.norm(centers-pole,axis=1).max()),
                gram=float(np.max(gram)),nominal_focal=float(np.max(nom)),actual_focal=float(np.max(foc)),
                min_ds=float(np.min(ds)),shape_frame_residual=float(max(np.max(abs(k-k0)),np.max(abs(m-m0)),np.max(abs(nn-n0)))),
                X_angle_frame=float(np.max(np.linalg.norm(xarc-T,axis=1))),peak_radius=float(np.linalg.norm(X,axis=1).max()),
                min_vertical=float(X[:,2].min()),max_vertical=float(X[:,2].max()))
def one(src,side,B,L,cfg,n):
    Z,sp=state(src,side,n,cfg);tot=L+cfg['taper'];g=geom(src,side,B,L,tot,cfg)
    def f(t,z):
        J,j,K,_,_=g(t);return rhs(t,z,J,j,K)
    v=0.;history=[]
    for goal in np.linspace(0,tot,cfg['levels']+1):
        while v<goal-5e-15:
            _,_,K,_,_=g(v);dt=min(goal-v,.45*TAU/n*min(Z[:,2])/max(.4,np.sqrt(abs(K))))
            if dt<=1e-8 or np.max(abs(Z[:,:3]))>1e5:return dict(lost='positive-frame domain',v=v),None
            a=f(v,Z);b=f(v+dt/2,Z+dt*a/2);c=f(v+dt/2,Z+dt*b/2);d=f(v+dt,Z+dt*c)
            Z+=dt*(a+2*b+2*c+d)/6;v+=dt
            if not np.isfinite(Z).all() or Z[:,0].min()<.15:return dict(lost='nonfinite or low radius',v=v),None
        J,j,K,al,travel=g(v);pr=measure(Z,src,J,j,K,v,side)
        if pr is None:return dict(lost='crossed material labels',v=v),None
        history.append(pr)
    X,T,V,N=np.split(Z[:,4:],4,axis=1);rho,p,a=Z[:,:3].T;k=1/rho;m=p/rho
    rr=dict(theta=np.arange(n)*TAU/n,X=X,T=T,V=V,N=N,k=k,m=m,n=(m*m+K)/k,a=a)
    mod=SimpleNamespace(C=src.C*J,q=src.C*j,r=src.r)
    heights=cfg['north'] if side>0 else cfg['south']
    prices=[test(mod,rr,H) for H in heights]
    return dict(side=side,B=B,L=tot,beta=al,travel=travel,C=mod.C,q=mod.q,core_angle=.27,
                max_focal=max(s['actual_focal'] for s in history),ball_diameter=max(max(s['antipodal_ball_diameter'],s['north_pole_ball_diameter']) for s in history),max_gram=max(s['gram'] for s in history),
                height_range=[min(s['min_vertical'] for s in history),max(s['max_vertical'] for s in history)],
                poles=prices,history=history),dict(state=Z,initial_arclength=np.arange(n)*TAU/n*src.C,
                initial_speed=sp,period=src.C*TAU,J=J,Jp=j,side=side,K=K,actual_C=mod.C,actual_q=mod.q)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    src=Source();result={}
    for side in (1,-1):
        rows=[];best=None
        for B,L in cfg['trials']:
            rr,st=one(src,side,B,L,cfg,cfg['work']);rows.append(rr)
            if st is None:continue
            mx=max(min(p['rotation']['winding']/2,p['translation']['winding']/3,p['conjugate']['winding']/2) for p in rr['poles'])
            ok=max(min(p['min_ball_height_room'],p['least_ball_S']) for p in rr['poles'])
            key=(min(0,1-rr['max_focal'],.8845/.3-rr['ball_diameter']),min(0,rr['travel']-.27),mx,min(0,ok),ok)
            if best is None or key>best[0]:best=key,B,L
        take=None
        if best is not None:
            _,B,L=best;rr,st=one(src,side,B,L,cfg,cfg['independent'])
            if st is not None:
                f=out/('true-saddle-extended-spatial-waist-%s.npz'%('north' if side>0 else 'south'))
                np.savez_compressed(f,**st);rr['member']=hashlib.sha256(f.read_bytes()).hexdigest()
            take=rr
        result[side]=dict(trials=rows,independent=take)
        print(json.dumps(dict(side=side,independent=take,completed=len(rows))),flush=True)
    (out/'all-true-cauchy-extensions-on-both-sides-of-the-common-spatial-waist.json').write_text(json.dumps(result))
if __name__=='__main__':main()
