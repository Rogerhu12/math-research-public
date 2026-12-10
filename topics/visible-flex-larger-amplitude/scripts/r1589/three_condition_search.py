"""Change the full radial potential to tune both regular lines and the
resonant quadratic moment on the same physical input. No parent fitting."""
import numpy as np,os,pathlib,json,hashlib,io,zipfile
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
word=int(os.environ['TRIPLE_CONTROL'])
receipts=[[16400022306,11675,"b730df33d74a69e8453ff04cbb47d0ecacde1798e3b6da160c375abfbf965d60"],[16400112203,12047,"54988aea019a426ba94dc4bdfb7d680101322ae44babd9ebf29aa8047f096f2a"],[16400502191,12325,"839046a10a1c8b042a032a1fb9ba3e936c8951e2f9e5e48a4639bbdedabfff53"],[16400930399,12883,"90c54cacf4152ce04e8c4a81ec28ec0f5f197eb6f68b0ccd8eae9675ae7d16a0"],[16400062203,12830,"96e52e60ce5f08c6b3e54d825296dc5a11dee2c2993b5c64d38cf3165cb513a4"],[16400102336,13275,"ed9323c2ae0bf36468683bfb86cbe0f44c350456648a559cce1440871588cfae"]]
aid,sz,sha=receipts[word]
data=pathlib.Path('control.zip').read_bytes()
assert len(data)==sz and hashlib.sha256(data).hexdigest()==sha
with zipfile.ZipFile(io.BytesIO(data)) as z:
    key,=[k for k in z.namelist() if k.split('/')[-1]=='proof.json']
    rec=json.loads(z.read(key))
assert rec['record']['root']
v0=np.array(rec['center'])/1.e13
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
    spring=np.c_[positive(.38-g0),positive(.08-plus),positive(-.03-h[:,:,0])]
    H=A[:,:,1];Hp=B[:,:,1];U=A[:,:,2]
    f=Q*U*(d*H-.25*g*Hp)*(g*Hp-d*H)
    moment=-4*ds*np.sum(f[:,:-1]+f[:,1:],axis=1,keepdims=True)
    moment-=b**3*H[:,-1:]**2*U[:,-1:]*(1.5*plus**2-.1*minus**2)
    if details:
        return dict(moment=moment.item(),mismatch=match[0].tolist(),D=D.item(),CD=(D*bound(C)).item(),
         peak=bound(transfercost).item(),P2=bound(mag(A2[:,:,0])).item(),
         P4=bound(mag(A2[:,:,1])).item(),Y2=bound(mag(M2[:,:,0])).item(),
         Y4=bound(mag(M2[:,:,1])).item(),gmin=g0.min().item(),plus=plus.item(),
         h2end=h[0,-1,0].item(),h4end=h[0,-1,1].item(),h4min=h[0,:,1].min().item())
    thickness=positive(C*D-cap)
    penalty=np.c_[positive(transfercost-1.62),.38*positive(mag(A2[:,:,1])-1.95)]
    return np.c_[mu*match,mu*7*moment,2.5*positive(h[:,-1,1:2]+.025),20*spring,
        .6*thickness,.9*bound(thickness),2.3*positive(D-Dgoal),
        weight*penalty,.005*np.diff(v[:,2:],axis=1),
        .004*v[:,2:],.035*D,.01*bound(C)*D[:,0]]
def refine(v,grid,mu,limit):
    def F(w):return costs(w,*transfer(w,grid),grid[1],mu)
    def J(y):return (F(y[None,:]+1.e-20j*np.eye(len(y))).imag*1.e20).T
    res=least_squares(lambda y:F(y[None,:])[0],v,jac=J,
         bounds=(np.r_[.12,.11,np.full(N,-16.)],np.r_[3.2,6.,np.full(N,16.)]),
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
for ii in range(5):
    Dgoal,cap,weight=[(3.25,9.3,.13),(3.6,9.45,.03),(4.4,9.65,.07),
      (5.,9.75,.018),(6.,9.8,.001)][ii]
    N=max(len(v0)-2,12)+2*ii
    Q=np.interp(np.arange(N)/N,np.linspace(0,1,len(v0)-1),np.r_[v0[2:],-v0[1]**2])
    if ii:
        x=np.arange(N)/N
        Q+=.1*ii*np.cos(np.pi*(1+ii)*x)*np.sin(np.pi*x)
    v=np.r_[v0[:2],Q]
    for nn,mu,imax in [(3,6.,140),(5,35.,130),(8,200.,100),(12,1500.,60)]:
        try:
            v,nf=refine(v,prepare(N*nn),mu,imax)
            row=dict(seed=ii,mu=mu,nf=nf,**audit(v))
            states['u%d_%d'%(ii,nn)]=v
        except (ValueError,np.linalg.LinAlgError,ArithmeticError) as e:
            row=dict(seed=ii,mu=mu,guard=str(e))
        print('THREE',json.dumps(row),flush=True);rows.append(row)
        pathlib.Path('three.json').write_text(json.dumps(rows))
        if 'guard' in row:break
    np.savez_compressed('three.npz',**states)
for name in ['three.json','three.npz']:
    raw=pathlib.Path(name).read_bytes()
    print('DIGEST',name,len(raw),hashlib.sha256(raw).hexdigest())
