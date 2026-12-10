"""Recover one archived spatial mouth and fit a complete positive-cap radial differential on free normal foliations."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline,BSpline
from scipy.integrate import cumulative_simpson
from scipy.linalg import null_space
from scipy.special import betainc
from r940_develop_nonplanar_beta_waists_with_exact_protected_circular_arcs_and_central_gluing import curve,index,exposure,seven

p2=2*np.pi
def dot(a,b):return np.sum(a*b,axis=-1)
def integ(f,s):return cumulative_simpson(f,x=s,axis=0,initial=0)
def endfit(f,s):return integ(f,s)[-1]
def step(x):return betainc(6,6,np.clip(x,0,1))
def stepd(x):
    y=np.clip(x,0,1)
    return 2772*y**5*(1-y)**5
def per(x,v):
    return CubicSpline(np.r_[x,x[0]+p2],np.concatenate([v,v[:1]]),axis=0,bc_type='periodic')
def fftd(x):
    n=x.shape[1];m=np.fft.fftfreq(n)*n
    return np.fft.ifft(np.fft.fft(x,axis=1)*(1j*m).reshape([1,n]+[1]*(x.ndim-2)),axis=1).real

def recovered(z,seed,source):
    n=len(z['k']);ini,dat=curve(seed);res=ini(n)[0]
    x=z['X'];nn=z['N'];c=z['J']/p2*n*z['du'];y=z['omega'];T=z['T'];V=z['V']
    rad=float(c);u=np.arange(n)*p2/n
    nu=np.unwrap(np.arctan2(nn[:,1],nn[:,0]));nu-=nu[0]
    if np.min(np.diff(nu))<=0:raise ValueError('azimuth folds on the given terminal normal circle')
    q=float(z['Jp']/p2*n*z['du']);up=per(nu,u-nu);pb=per(nu,1-nn[:,2]);shear=per(nu,z['m']/z['k'])
    obs=dict(member=hashlib.sha256(source.read_bytes()).hexdigest(),seed=seed,**dat,radius=rad,slope=q,
        winding=index(z['k']+1j*z['m']),exposure=exposure(z,.296),pole=seven(z,rad),
        negative_y=float(y[x[:,1]>.001,1].min()),positive_y=float(y[x[:,1]>.001,1].max()),
        diameter=float(2*np.linalg.norm(x,axis=1).max()),
        weighted_flow=float(dot((x-.296*nn)*[1,1,.025],nn).min()),compatibility=float(np.linalg.norm(fftd(x[None,:,:])[0]-rad*T,axis=1).max()),
        initial_focal=float(.296*np.max(.5*(abs(res[:,0]+(res[:,1]**2-seed['radial'][0]**2)/res[:,0])+np.hypot(res[:,0]-(res[:,1]**2-seed['radial'][0]**2)/res[:,0],2*res[:,1])))))
    return obs,(up,pb,shear,per(u,x),per(u,T),per(u,V),per(u,nn),per(u,z['m']**2/z['k']),np.arctan2(nn[0,1],nn[0,0]))

def work(s,z,obs,inp,par,keep=False):
    ns=len(s);m=par['angles'];D,L,rp=par['layer'],par['meridian'],par['pole_radius']
    u=np.arange(m)*p2/m
    up,pb,sh,Xb,Tb,Vb,Nb,kn,psi=inp
    v=np.arange(2048)*p2/2048
    A=float(pb.integrate(0,p2)/p2);rad=obs['radius']
    t=A*s*s*(3-2*s);ts=6*A*s*(1-s);h=1-t
    a0t=.08
    b1=step((s-(1-D))/D);b1s=stepd((s-(1-D))/D)/D
    b2=step((s-a0t)/.13)*(1-step((s-(1-D)) /D))
    b2s=(stepd((s-a0t)/.13)/.13*(1-b1)-step((s-a0t)/.13)*b1s)
    b3=(s-1)*b1;b3s=b1+(s-1)*b1s
    bs=np.c_[b1,b2,b3];ds=np.c_[b1s,b2s,b3s];ib=integ(bs*ts[:,None],s)
    pf=pb.antiderivative()(v)-pb.antiderivative()(0)-A*v
    pf-=pf.mean()
    f1=up(v);f3=L/rad*sh(v)
    f2=(pf-ib[-1,0]*f1-ib[-1,2]*f3)/ib[-1,1]
    fi=per(v,np.array([f1,f2,f3]).T)
    V0=np.broadcast_to(u,(ns,m)).copy()
    # Bracket every material longitude using a strictly increasing actual lift.
    floor=float(np.min(1+bs@fi(v,1).T))
    if floor<.025:return dict(par=par,failed='longitude',minimum=floor),None
    for i in range(ns):
        uv=v+fi(v)@bs[i]
        w=np.mod(u-uv[0],p2)+uv[0]
        V0[i]=np.interp(w,np.r_[uv,uv[0]+p2],np.r_[v,p2])+(u-w)
    for _ in range(4):
        ev=fi(V0)
        V0-=(V0+np.einsum('suk,sk->su',ev,bs)-u)/(1+np.einsum('suk,sk->su',fi(V0,1),bs))
    mix=lambda a,b:np.einsum('suk,sk->su',a,b)
    fv=fi(V0);fd=fi(V0,1);fdd=fi(V0,2)
    uv=1+mix(fd,bs);us=mix(fv,ds);pp=t[:,None]+mix(fd,ib);pv=mix(fdd,ib)
    if pp[1:].min()<=0 or pp.max()>=2:return dict(par=par,failed='normal domain'),None
    sv=1-pp;rr=np.sqrt(np.maximum(0,pp*(2-pp)))
    az=V0+psi;ca=np.cos(az);sa=np.sin(az);zz=np.zeros_like(ca)
    N=np.stack([rr*ca,rr*sa,sv],axis=-1)
    B=np.stack([-sa,ca,zz],axis=-1);M=np.cross(N,B)
    # Alpha has connection h du with zero radial component. The pole row is evaluated by limits.
    alpha=h[:,None]*u+(t[:,None]-1)*V0+mix(fv,ib)
    E=np.stack([np.cos(alpha)[:,:,None]*B+np.sin(alpha)[:,:,None]*M,
                -np.sin(alpha)[:,:,None]*B+np.cos(alpha)[:,:,None]*M],axis=-1)
    nu=(rr/uv)[:,:,None]*B-(pv/np.maximum(rr,1e-10)/uv)[:,:,None]*M
    nsv=-(ts[:,None]*uv/np.maximum(rr,1e-10))[:,:,None]*M
    nd=nsv-us[:,:,None]*nu
    nd[0]=-np.sqrt(6*A)*M[0];nu[0]=0
    nt=np.einsum('suca,suc->sua',E,nd);nu=np.einsum('suca,suc->sua',E,nu)
    # Regular spherical central patch. Its coordinate derivative is smooth at s=0.
    central=np.mean(nt,axis=1)*rp
    cut=step((s-.065)/.095)
    knots=np.r_[np.zeros(4),np.linspace(0,1,10)[1:-1],np.ones(4)]
    bank=BSpline.design_matrix(s,knots,3).toarray()*cut[:,None];bbase=(1-cut)[:,None]*central
    count=bank.shape[1];nvar=count*2
    basis=np.zeros((ns,2,nvar))
    basis[:,0,:count]=bank;basis[:,1,count:]=bank
    J=np.array([[0.,-1.],[1.,0.]])
    abase=integ(h[:,None]*(bbase@J.T),s)
    abasis=integ(h[:,None,None]*np.einsum('ab,sbj->saj',J,basis),s)
    # Linear end conditions retain both angular and radial columns and zero purely tangential second radial derivative.
    send=np.r_[abase[-1],bbase[-1],0.,0.]
    target=np.r_[np.mean(np.einsum('uca,uc->ua',E[-1],rad*Tb(u)),axis=0),np.mean(np.einsum('uca,uc->ua',E[-1],-L*Vb(u)),axis=0),0.,0.]
    db=BSpline(knots,np.eye(count),3)(1,1)
    endmatrix=np.vstack([abasis[-1],basis[-1],np.r_[db,np.zeros(count)],np.r_[np.zeros(count),db]])
    initial=np.linalg.lstsq(endmatrix,target-send,rcond=None)[0]
    ker=null_space(endmatrix)
    # Signed normal component of the exterior derivative. Control all angular values simultaneously.
    qmat=np.einsum('sua,saj->suj',nt,abasis)-np.einsum('sua,saj->suj',nu,basis)
    q0=np.einsum('sua,sa->su',nt,abase)-np.einsum('sua,sa->su',nu,bbase)
    M0=qmat.reshape(-1,nvar);q0=q0.ravel()
    slope=BSpline(knots,np.eye(count),3)(s,2)
    reg=np.zeros((2*ns,nvar));reg[:ns,:count]=slope;reg[ns:,count:]=slope
    MM=np.vstack([M0,.0008*reg]);qq=np.r_[q0,np.zeros(2*ns)]
    yy=np.linalg.lstsq(MM@ker,-qq-MM@initial,rcond=1e-11)[0];coef=initial+ker@yy
    aa=abase+np.einsum('saj,j->sa',abasis,coef);bb=bbase+np.einsum('saj,j->sa',basis,coef)
    normal_def=(q0+M0@coef).reshape(ns,m)
    FV=np.einsum('suca,sa->suc',E,bb)
    # Use the true incoming world position. Correct the two small rim-frame interpolation discrepancies before integrating.
    v1=-L*Vb(u)-FV[-1]
    v2=-(L*L*kn(u))[:,None]*Nb(u)+dot(nd[-1],FV[-1])[:,None]*N[-1]
    FV=FV+b1[:,None,None]*v1[None,:,:]+b3[:,None,None]*v2[None,:,:]
    raw=integ(FV,s);X=Xb(u)[None,:,:]+raw-raw[-1]
    scatter=X[0]-X[0].mean(axis=0)
    polecut=1-step((s-.07)/.65)
    X-=polecut[:,None,None]*scatter[None,:,:]
    Xs=FV+ (stepd((s-.07)/.65)/.65)[:,None,None]*scatter
    Xu=fftd(X)
    # The exact polar anchor is spherical on s<.065. Use regular rows for numerical Gram and shape.
    E11=dot(Xs,Xs);E12=dot(Xs,Xu);E22=dot(Xu,Xu)
    det=E11*E22-E12**2
    h1=E11.mean(axis=1);h2=E12.mean(axis=1);h3=E22.mean(axis=1)
    dh=h1*h3-h2*h2;valid=s>.012
    tr=(E11*h3[:,None]-2*E12*h2[:,None]+E22*h1[:,None])/np.maximum(dh[:,None],1e-25)
    dd=det/np.maximum(dh[:,None],1e-25)
    w=np.sqrt(np.maximum(0,tr*tr/4-dd));err=np.maximum(abs(tr/2+w-1),abs(tr/2-w-1))
    nx=np.cross(Xs,Xu);nx/=np.maximum(np.linalg.norm(nx,axis=2),1e-20)[:,:,None]
    s11=-dot(CubicSpline(s,Xs)(s,1),nx);s12=-dot(fftd(Xs),nx);s22=-dot(fftd(Xu),nx)
    denom=np.maximum(det,1e-50)
    tcur=(s11*E22-2*s12*E12+s22*E11)/denom
    cur=.5*abs(tcur)+np.sqrt(np.maximum(0,.25*tcur*tcur-(s11*s22-s12*s12)/denom))
    nr=np.linalg.norm(X,axis=2);of=(X-.296*nx)*[1,1,.025]
    out=dict(par=par,longitude_floor=floor,cap_diameter_upper_sample=float(2*nr.max()),
             focal=float(.296*cur[valid].max()),support=float(dot(of,nx)[valid].min()),actual_G_peak=float(err[valid].max()),actual_G_rms=float(np.sqrt((err[valid]**2).mean())),
             cap_normal_cosine=float(dot(nx,N)[valid].min()),ray_defect=float(abs(normal_def).max()),physical_pole_scatter_before_correction=float(np.linalg.norm(scatter,axis=1).max()),target_end_error=float(abs(endmatrix@coef+send-target).max()),
             rim_velocity_correction=float(np.linalg.norm(v1,axis=1).max()),rim_second_correction=float(np.linalg.norm(v2,axis=1).max()))
    return out,dict(s=s,u=u,X=X,Xs=Xs,Xu=Xu,N=nx,normal_area_registration=N,radial_characteristic_a=aa,radial_characteristic_b=bb,coefficients=coef) if keep else None

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    src=next(Path(sys.argv[3]).rglob(cfg['member']));z=np.load(src);seed=json.loads(str(z['fixed_seed']))
    obs,inp=recovered(z,seed,src);print(json.dumps({'recovered':obs}),flush=True)
    prices=[]
    for par in cfg['designs']:
        q,_=work(np.linspace(0,1,97),z,obs,inp,par)
        prices.append(q)
    def score(x):
        if 'failed' in x:return 1e6
        return x['actual_G_peak']+3*max(0,x['focal']-1)+4*max(0,.01-x['support'])+3*max(0,x['cap_diameter_upper_sample']-obs['material_witness']/.3)
    best=min(prices,key=score)
    if 'failed' in best:
        print(json.dumps({'no_feasible_normal_grid':prices}),flush=True);return
    par=dict(best['par'],angles=384)
    b,f=work(np.linspace(0,1,241),z,obs,inp,par,True)
    file=out/'one-whole-world-positive-cap-at-the-actual-spatial-beta-mouth.npz'
    np.savez_compressed(file,**f);b['member']=hashlib.sha256(file.read_bytes()).hexdigest()
    (out/'complete-physical-fields-and-prices.json').write_text(json.dumps(dict(original=obs,prices=prices,final=b)))
    print(json.dumps(dict(best=best,final=b)),flush=True)
if __name__=='__main__':main()
