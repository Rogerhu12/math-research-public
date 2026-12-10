"""Spatial waist initial designs for the full nonlinear quarter-reflected disk.
The odd meridional 2 response prices shear and alternating heights, not a
planar axis difference. Inputs for the subsequent finite boundary problem."""
import numpy as np,os,pathlib,json,hashlib
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
word=int(os.environ['SPATIAL_COST'])
N,mode,Dgoal,cap,weight=[(8,0,2.85,9.2,.31),(9,1,3.10,9.5,.46),
 (10,2,3.00,9.4,.60),(12,0,3.20,9.65,.25),
 (13,1,3.14,9.5,.54),(15,2,3.3,9.6,.25)][word]
j=np.array([1,2,4])
def positive(x):return np.where(x.real>0,x,0)
def mag(x):return np.where(x.real<0,-x,x)
def bound(x):return np.max(x,axis=-1)
def choose(t):
    i=np.minimum(np.floor(t*N).astype(int),N-1)
    a=N*t-i;a=a*a*(3-2*a)
    X=np.eye(N+1)
    return (1-a[...,None])*X[i]+a[...,None]*X[i+1]
def prepare(P):
    ds=1/P
    x=np.arange(P+1)/P
    return x,ds,choose(x),choose(x[:-1]+ds*.5)
def transfer(v,data):
    L,b=v[:,:1],v[:,1:2]
    knots=np.column_stack((v[:,2:],-b*b))
    x,ds,C,M=data
    Q=knots@C.T
    P=(knots@M.T)[:,:,None]*j**2
    # Entire constant-potential propagator, Taylor through order 14.
    z=-ds**2*P
    c=1+z*(1/2+z*(1/24+z*(1/720+z*(1/40320+z*(1/3628800+z*(1/479001600+z/87178291200))))))
    s=ds*(1+z*(1/6+z*(1/120+z*(1/5040+z*(1/362880+z*(1/39916800+z*(1/6227020800+z/1307674368000)))))))
    B=np.empty((len(v),len(x),3),dtype=v.dtype);A=np.empty_like(B)
    A[:,0]=1;B[:,0]=0;A[:,0,1]=0;B[:,0,1]=2
    for i in range(len(x)-1):
        A[:,i+1]=c[:,i]*A[:,i]+s[:,i]*B[:,i]
        B[:,i+1]=c[:,i]*B[:,i]-s[:,i]*P[:,i]*A[:,i]
    return Q,A,B
def floor(x,z):return np.where(x.real>z,x,z)
def costs(v,Q,A,B,ds,mu,details=False):
    L,b=v[:,:1],v[:,1:2]
    g0=A[:,:,0];g=floor(g0,.26);d=B[:,:,0]
    match=B[:,-1,1:]/j[1:]+b*A[:,-1,1:]
    h=A[:,:,1:];hp=B[:,:,1:]/j[1:]
    V=np.sqrt(1+(d/L)**2)
    P=h*V[:,:,None]**2;Y=hp*(V*g/L)[:,:,None]
    ch=g/V;la=-Q*(g/(L*V))**2
    K=ch*mag(la)
    dl=L*ds/g**2
    z=np.c_[np.zeros(len(v)),np.cumsum(.5*(dl[:,1:]+dl[:,:-1]),1)]
    r2=1/g**2+z**2
    w=np.linspace(1,0,39)[None,:]
    plus=g[:,-1:]+d[:,-1:]/b;minus=g[:,-1:]-d[:,-1:]/b
    G=(floor(plus,.05)+minus*w*w)/2
    U=(floor(plus,.05)-minus*w*w)/2
    Ve=np.sqrt(w*w+(b*U/L)**2)
    Ze=z[:,-1:]+L*(1-w*w)/(2*b*g[:,-1:]*G)
    R2=(w/G)**2+Ze**2
    chE=G/Ve;KE=chE*(b*G/(L*Ve))**2
    # Lambda=b^2 g^2/(L^2 V^2) in the infinite chart.
    Pe=A[:,-1:,1:]*(Ve[:,:,None]**2)*w[:,:,None]**(j[1:]-2)
    Ye=-A[:,-1:,1:]*(b*G*Ve/L)[:,:,None]*w[:,:,None]**(j[1:]-2)
    D=2*np.sqrt(bound(np.c_[r2,R2]))[:,None]
    C=np.c_[ch,K,chE,KE]
    A2=np.concatenate((P,Pe),axis=1)
    M2=np.concatenate((Y,Ye),axis=1)
    amp=(mag(A2)+.25*mag(M2))*L[:,:,None]
    transfercost=amp[:,:,0]
    spring=np.c_[positive(.49-g0),positive(.21-plus),positive(-.03-h[:,:,0])]
    if details:
        return dict(mismatch=match[0].tolist(),D=D.item(),CD=(D*bound(C)).item(),
         peak=bound(transfercost).item(),P2=bound(mag(A2[:,:,0])).item(),
         P4=bound(mag(A2[:,:,1])).item(),Y2=bound(mag(M2[:,:,0])).item(),
         Y4=bound(mag(M2[:,:,1])).item(),gmin=g0.min().item(),plus=plus.item(),
         h2end=h[0,-1,0].item(),h4end=h[0,-1,1].item(),h4min=h[0,:,1].min().item())
    thickness=positive(C*D-cap)
    # Required linear shear for a full material displacement is .6D.
    # Prefer poles with small relative response and a margin on n.
    load=transfercost*(.60*D)
    penalty=np.c_[positive(load-.95),positive(-1.9+mag(M2[:,:,0])*L)]
    targets=match[:,:1] if mode!=2 else match
    return np.c_[mu*targets,24*spring,
        .5*thickness,1.3*bound(thickness),3.2*positive(D-Dgoal),
        weight*penalty,.014*np.diff(v[:,2:],axis=1),.011*v[:,2:],
        .12*D,.055*bound(C)*D[:,0],.15*bound(load)]
def refine(v,grid,mu,limit):
    def F(w):return costs(w,*transfer(w,grid),grid[1],mu)
    def J(y):return (F(y[None,:]+1.e-20j*np.eye(len(y))).imag*1.e20).T
    res=least_squares(lambda y:F(y[None,:])[0],v,jac=J,
         bounds=(np.r_[.12,.11,np.full(N,-12.)],np.r_[2.4,4.,np.full(N,14.)]),
         max_nfev=limit,x_scale='jac',ftol=2e-9,xtol=2e-10)
    return res.x,res.nfev
def audit(v):
    V=v[None,:];x,ds,C,M=prepare(60*N)
    Q0=np.r_[v[2:],-v[1]**2]
    def rhs(t,z):
        i=min(N-1,int(t*N));u=t*N-i
        q=Q0[i]+u*u*(3-2*u)*(Q0[i+1]-Q0[i])
        return np.r_[z[3:],-j*j*q*z[:3]]
    s=solve_ivp(rhs,(0.,1.),[1.,0.,1.,0.,2.,0.],method='DOP853',
         t_eval=x,max_step=1/(5*N),rtol=2e-11,atol=2e-13)
    a=s.y.T
    return costs(V,(C@Q0)[None,:],a[None,:,:3],a[None,:,3:],ds,1,True)
rows=[];states={}
t=np.arange(N)/N
for ii in range(5):
    rng=np.random.default_rng(471530+31*word+ii)
    Q=-.9+(.42+ii*.20)*np.cos((2+ii%2)*np.pi*t+.1*ii)
    Q+=(2.7+ii*.65)*np.exp(-((t-.53-.04*ii)/(.17+.02*ii))**2)
    Q+=rng.normal(0,.25,N)
    v=np.r_[.63+.13*mode,1.85+.19*ii,Q]
    for nn,mu,imax in [(5,9.,120),(7,55.,100),(11,430.,76)]:
        try:
            v,nf=refine(v,prepare(N*nn),mu,imax)
            row=dict(seed=ii,mu=mu,nf=nf,**audit(v))
            states['u%d_%d'%(ii,nn)]=v
        except (FloatingPointError,ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            row=dict(seed=ii,mu=mu,guard=str(e))
        print('ODD',json.dumps(row),flush=True);rows.append(row)
        pathlib.Path('search.json').write_text(json.dumps(rows))
        if 'guard' in row:break
    np.savez_compressed('selected.npz',**states)
for name in ['search.json','selected.npz']:
    raw=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(raw),hashlib.sha256(raw).hexdigest())
