"""Place an independently clocked positive CMC receiving disk against the saved real donor."""
import json
import math
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import differential_evolution, minimize
from scipy.spatial.transform import Rotation
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
R=.375
CUTS=[.45,.60,.75,.90]
C0=-1.05
c0=.35
def physical(smax,n,nrad):
    u=np.arange(n)*2*np.pi/n
    m0=c0*np.sin(2*u);n0=C0-c0*np.cos(2*u)
    T=np.stack([np.cos(u),np.sin(u),0*u],axis=1)
    E=np.stack([-np.sin(u),np.cos(u),0*u],axis=1)
    N=np.stack([0*u,0*u,0*u+1],axis=1)
    seed=np.stack([0*T,T,E,N],axis=1)
    ep=1e-6;K0=C0*C0-c0*c0
    st=seed.copy()
    st[:,0]=ep*T+.5*ep**2*n0[:,None]*N
    st[:,1]=T+ep*n0[:,None]*N
    st[:,2]=E+ep*m0[:,None]*N
    st[:,3]=N-ep*(n0[:,None]*T+m0[:,None]*E)
    p=ep*(1-K0*ep*ep/6)
    ini=np.r_[p,1-K0*ep**2/2,c0*(1+K0*ep**2/2),st.ravel()]
    def rhs(s,z):
        P,V,c=z[:3];x,t,e,n=np.moveaxis(z[3:].reshape(nang,4,3),1,0)
        m=c*np.sin(2*u);b=C0-c*np.cos(2*u)
        return np.r_[V,-P*(C0*C0-c*c),2*c*(1-V)/P,
            np.stack([t,b[:,None]*n,m[:,None]*n,-b[:,None]*t-m[:,None]*e],axis=1).ravel()]
    nang=n
    ss=np.linspace(0,smax,nrad)
    sol=solve_ivp(rhs,(ep,smax),ini,method="DOP853",t_eval=ss[1:],rtol=1e-11,atol=1e-13)
    if not sol.success:raise ArithmeticError(sol.message)
    z=np.r_[np.r_[0.,1.,c0,seed.ravel()][None],sol.y.T]
    P,V,c=z[:,:3].T
    X,T,E,N=np.moveaxis(z[:,3:].reshape(nrad,n,4,3),2,0)
    nu=C0-c[:,None]*np.cos(2*u)
    kk=C0+c[:,None]*np.cos(2*u);mm=c[:,None]*np.sin(2*u)
    J=np.stack((X,T,P[:,None,None]*E,nu[:,:,None]*N,V[:,None,None]*E+(P[:,None]*mm)[:,:,None]*N,
        -(P*V)[:,None,None]*T+(P[:,None]**2*kk)[:,:,None]*N),axis=2)
    return dict(s=ss,P=P,Ps=V,c=c,six=J,outward=N,u=u,shape=np.stack((nu,mm,kk),axis=-1))
def view(x,n,rs,us):
    return x[::rs,::us].reshape(-1,3),n[::rs,::us].reshape(-1,3)
def price(U,N,X,M,pose):
    Q=Rotation.from_rotvec(pose[:3]).as_matrix()
    x=X@Q.T+pose[3:];m=M@Q.T
    # Every row/column represents actual points and outward normal directions.
    dg=cdist(U,x,metric="sqeuclidean")
    dN=np.sum(U*N,axis=1)[:,None]-N@x.T
    dM=U@m.T-np.sum(x*m,axis=1)
    nm=N@m.T
    # ||D+i r N - j r M||^2 for all physical donor/receiver centers
    def sq(i,j):return dg+2*R*(i*dN-j*dM)+R*R*(i*i+j*j-2*i*j*nm)
    def root(v):return math.sqrt(max(0,float(v)))
    signed=min(root(sq(i,j).min())-R*(abs(i)+abs(j)) for i,j in [(1,0),(-1,0),(0,1),(0,-1),(-1,1),(1,-1)])
    tangent=root(np.maximum.reduce([sq(i,j) for i in (-1,1) for j in (-1,1)]).min())-4*R
    diam=root(sq(-1,-1).max())+2*R
    bare=root(dg.min())-2*R
    return np.array([3.75-diam,signed,tangent,bare])
def self_report(raw):
    x=raw['six'][:,:,0];N=raw['outward']
    X=x[::2,::2].reshape(-1,3);M=N[::2,::2].reshape(-1,3)
    def margin(i,j):
        d,_=cKDTree(X+j*R*M).query(X+i*R*M)
        return float(d.min()-R*(abs(i)+abs(j)))
    ins=X-R*M
    D=max(cdist(ins[k:k+128],ins).max() for k in range(0,len(ins),128))+2*R
    z=x[::8,::8];u=range(z.shape[1]);high=-10.;di=[]
    for i in range(z.shape[0]):
        for j in range(i,z.shape[0]):
            for inc in range(1 if i==j else 0,z.shape[1]//2+1):
                d=np.linalg.norm(z[i]-np.roll(z[j],inc,axis=0),axis=1)
                high=max(high,2*R*np.sin(min(np.pi/2,d.max()/(2*R)))-d.min())
    return dict(inward_diam=float(D),ball_min=min(margin(i,j) for i,j in [(1,0),(-1,0),(0,1),(0,-1),(1,-1),(-1,1)]),
        worst_intrinsic_orbit=float(high),min_K=float(np.min(C0*C0-raw['c']**2)),max_principal=float(abs(C0)+raw['c'].max()))
def chunks_price(U,N,X,M,pose):
    mm=np.full(4,100.)
    for i in range(0,len(U),128):
        mm=np.minimum(mm,price(U[i:i+128],N[i:i+128],X,M,pose))
    return mm
def main(inp,out,index):
    idx=int(index);rad=CUTS[idx]
    d=np.load(next(Path(inp).rglob("actual-positive-side-receiver-disk.npz")))
    upper=d['six'][:,:,0];normal=-d['normal']
    raw=physical(rad,256,49)
    low=physical(rad,128,25)
    comparison=np.max(abs(raw['six'][::2,::2]-low['six']))
    U,N=view(upper,normal,16,16);X,M=view(raw['six'][:,:,0],raw['outward'],12,16)
    sU,sN=view(upper,normal,8,8);sX,sM=view(raw['six'][:,:,0],raw['outward'],8,8)
    def objective(v):return -min(price(U,N,X,M,v))
    bounds=[(-math.pi,math.pi)]*3+[(0.,2.2),(0.,2.3),(-1.8,1.8)]
    opts=[]
    seed=np.array([0.,0.,0.,0.,1.8,-.2])
    opts.append((seed,objective(seed)))
    for rng in [114+idx,714+idx]:
        sol=differential_evolution(objective,bounds,popsize=7,maxiter=68,seed=rng,polish=False,tol=.001)
        opts.append((sol.x,sol.fun))
    for start0 in [np.array([0.,0.,0.,0.,1.8,-.2]),min(opts,key=lambda a:a[1])[0]]:
        result=minimize(objective,start0,method="Nelder-Mead",options={"maxiter":850,"xatol":1e-5,"fatol":1e-6})
        opts.append((result.x,result.fun))
    fine=[]
    for v,_ in sorted(opts,key=lambda a:a[1])[:2]:
        ans=minimize(lambda a:-min(price(sU,sN,sX,sM,a)),v,method="Nelder-Mead",
                     options={"maxiter":320,"xatol":2e-5,"fatol":1e-5})
        fine.append((ans.x,float(ans.fun)))
    v=min(fine,key=lambda a:a[1])[0]
    # A much finer true pair mesh than the fit; same pose for every pair.
    cU,cN=view(upper,normal,2,4);cX,cM=view(raw['six'][:,:,0],raw['outward'],2,4)
    final=chunks_price(cU,cN,cX,cM,v)
    Q=Rotation.from_rotvec(v[:3]).as_matrix()
    q=raw['six']@Q.T;q[:,:,0]+=v[3:]
    local=self_report(raw)
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/"new-positive-receiver-whole-disk.npz",**raw,world_six=q,world_outward=raw['outward']@Q.T,
                       pose=v,rotation=Q,center=v[3:],normal_radius=R)
    result=dict(s=rad,material_radius=float(raw['P'][-1]),relative_donor_origin=v[3:].tolist(),Q=Q.tolist(),pose=v.tolist(),
                ordered_gates=['3.75 minus inward cross diameter','six signed cross','two-tangent support','bare minus .75'],
                held=final.tolist(),self_report=local,independent_world_six=float(comparison))
    (out/"two-real-positive-disks.json").write_text(json.dumps(result,indent=2)+"\n")
    print("TWO_POSITIVE_TRUE",json.dumps(result),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
