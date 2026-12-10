"""Two physical normalizations: inverse-radius transfer with unit waist
curvature in each component. Interior controls are real C1 potential knots.
Search only: all displayed values use the specified discrete covers."""
import numpy as np,os,pathlib,json,hashlib
from scipy.optimize import least_squares
from scipy.integrate import solve_ivp
word=int(os.environ['TRANSFER_24'])
N,mode,Dgoal,cap,weight=[(8,0,2.95,8.5,.50),(10,0,3.08,9.0,.75),
 (12,1,2.99,8.8,.35),(14,1,3.22,9.35,.65),
 (14,2,3.15,9.1,.35),(16,2,3.25,9.5,.75)][word]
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
    A[:,0]=1;B[:,0]=0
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
    amp=mag(A2)+.32*mag(M2)
    transfercost=amp[:,:,0]+.29*amp[:,:,1]
    spring=np.c_[positive(.49-g0),positive(.21-plus),positive(-.03-h[:,:,0])]
    if details:
        return dict(mismatch=match[0].tolist(),D=D.item(),CD=(D*bound(C)).item(),
         peak=bound(transfercost).item(),P2=bound(mag(A2[:,:,0])).item(),
         P4=bound(mag(A2[:,:,1])).item(),Y2=bound(mag(M2[:,:,0])).item(),
         Y4=bound(mag(M2[:,:,1])).item(),gmin=g0.min().item(),plus=plus.item(),
         h2end=h[0,-1,0].item(),h4end=h[0,-1,1].item(),h4min=h[0,:,1].min().item())
    thickness=positive(C*D-cap)
    penalty=np.c_[positive(transfercost-1.42),.38*positive(mag(A2[:,:,1])-1.95)]
    return np.c_[mu*match,2.5*positive(h[:,-1,1:2]+.018),20*spring,
        .6*thickness,.9*bound(thickness),2.3*positive(D-Dgoal),
        weight*penalty,.03*np.diff(v[:,2:],axis=1),
        .018*v[:,2:],.2*D,.04*bound(C)*D[:,0]]
def refine(v,grid,mu,limit):
    def F(w):return costs(w,*transfer(w,grid),grid[1],mu)
    def J(y):return (F(y[None,:]+1.e-20j*np.eye(len(y))).imag*1.e20).T
    res=least_squares(lambda y:F(y[None,:])[0],v,jac=J,
         bounds=(np.r_[.12,.11,np.full(N,-6.)],np.r_[2.4,4.,np.full(N,6.)]),
         max_nfev=limit,x_scale='jac',ftol=2e-9,xtol=2e-10)
    return res.x,res.nfev
def audit(v):
    V=v[None,:];x,ds,C,M=prepare(60*N)
    Q0=np.r_[v[2:],-v[1]**2]
    def rhs(t,z):
        i=min(N-1,int(t*N));u=t*N-i
        q=Q0[i]+u*u*(3-2*u)*(Q0[i+1]-Q0[i])
        return np.r_[z[3:],-j*j*q*z[:3]]
    s=solve_ivp(rhs,(0.,1.),np.r_[np.ones(3),np.zeros(3)],method='DOP853',
         t_eval=x,max_step=1/(5*N),rtol=2e-11,atol=2e-13)
    a=s.y.T
    return costs(V,(C@Q0)[None,:],a[None,:,:3],a[None,:,3:],ds,1,True)
rows=[];states={}
t=np.arange(N)/N
for ii in range(7):
    rng=np.random.default_rng(66300+160*word+ii)
    Q=(.26+.25*mode)+(.5+.18*ii)*np.cos((2+ii%2)*np.pi*t+.2*ii)
    Q+=rng.normal(0,.23,N)
    Q[-1]+=.54
    v=np.r_[.83+.08*mode,1.35+.2*ii,Q]
    for nn,mu,imax in [(4,4.,130),(6,25.,100),(9,180.,70)]:
        try:
            v,nf=refine(v,prepare(N*nn),mu,imax)
            row=dict(seed=ii,mu=mu,nf=nf,**audit(v))
            states['u%d_%d'%(ii,nn)]=v
        except (FloatingPointError,ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
            row=dict(seed=ii,mu=mu,guard=str(e))
        print('TRANSFER',json.dumps(row),flush=True);rows.append(row)
        pathlib.Path('search.json').write_text(json.dumps(rows))
        if 'guard' in row:break
    np.savez_compressed('selected.npz',**states)
for name in ['search.json','selected.npz']:
    raw=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(raw),hashlib.sha256(raw).hexdigest())
