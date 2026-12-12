from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:13338]
print(prefix+r'''
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as jnp
from scipy.optimize import nnls
def evaluate_grid(x,q,t):
    grid=(x,np.array([.85]),q)
    A=higher(grid,L0,d,k)
    return A.baseline(t)[:len(x)],A.baseline(0.)[:len(x)]
def frame(F):
    J=F[...,1:3,:]
    G=J@J.swapaxes(-1,-2)
    N=np.cross(J[...,0,:],J[...,1,:]);N=N/np.linalg.norm(N,axis=-1,keepdims=True)
    B=np.einsum('...ij,...j->...i',F[...,3:6,:],N)[...,[0,1,1,2]].reshape(G.shape)
    return G,N,B
def canonical(G):
    return np.linalg.inv(np.linalg.cholesky(G))
def paired(L,R):
    return L@R@L.swapaxes(-2,-1)
def spec(M):
    return .5*(abs(M[...,0,0]+M[...,1,1])+np.hypot(M[...,0,0]-M[...,1,1],2*M[...,0,1]))

from scipy.ndimage import map_coordinates
from scipy.interpolate import make_interp_spline
def step(pts,w):
    return map_coordinates(w,[(pts/(2*np.pi))*len(w)],order=5,mode='grid-wrap')
def flows(grid,theta,w):
    z=np.zeros_like(w)
    m=len(grid)//2
    for sig in [-1,1]:
        for j in range(m+sig,len(grid) if sig>0 else -1,sig):
            i=j-sig
            h=grid[i]-grid[j]
            u=w[j]
            mid=(w[i]+u)*.5
            v=step(theta+.5*h*u,mid)
            r=step(theta+.5*h*v,mid)
            s=step(theta+h*r,w[i])
            off=h/6*(u+2*v+2*r+s)
            z[j]=off+step(theta+off,z[i])
    return z
def interp2(xs,qs,F,x,q):
    # Real scalar per component, periodic along longitude.
    A=make_interp_spline(np.r_[qs,2*np.pi],np.concatenate([F,F[:,:1]],axis=1),k=5,axis=1,bc_type="periodic")
    out=[]
    for j in (0,1,2):
        B=make_interp_spline(xs,A(q,nu=j),k=5,axis=0)
        for i in range(3-j):out.append(B(x,nu=i))
    return np.stack([out[k] for k in [0,1,3,2,4,5]],axis=-2)
def flat(x,a,b,W,xp=np):
    y=xp.minimum(1.,xp.maximum(0.,xp.minimum((x-a)/W,(b-x)/W)))
    return y**3*(10.-15.*y+6.*y*y)
def derivatives(theta,D,p):
    a,b,W,sgn,amp,h=p
    x,y=theta
    T=jnp.stack((1.,x,y,.5*x*x,x*y,.5*y*y))@D
    r=T[0];angle=T[1];U=(angle+T[2])/h;V=(angle+T[3])/h
    b0=sgn*jnp.exp(T[4])
    S=jnp.exp(T[5:7])
    taper=flat(r,a,b,W,jnp)
    root=jnp.sqrt(2.)
    # soft limiter, global bound on both phase slopes, smooth even off the probes.
    A,D=amp*taper*S/h
    guard=(1.+(root*(A+D)/(1.06*b0))**16)**(-1./16)
    A=A*guard;D=D*guard
    b=b0
    DATA=T
    s=0.
    for _ in range(11):
        F=root*A*jnp.sin(U-s);H=root*D*jnp.sin(V-s)
        p=root*A*jnp.cos(U-s);q=root*D*jnp.cos(V-s)
        s=s-(2*b*s-p-q)/(2*b-F-H)
    x=U-s;y=V-s
    p=root*A*jnp.cos(x);q=root*D*jnp.cos(y)
    F=root*A*jnp.sin(x);H=root*D*jnp.sin(y)
    w=p+q
    W=-F-H-(w*w+A*A+D*D)/(4*b)
    m=(-A*A*jnp.sin(2*x)+D*D*jnp.sin(2*y))*.25 + (A*A-D*D)/(4*b)*w
    Z=m+2*b*q-H*w-w**3/(12*b)
    TWO=-m+2*b*p-F*w-w**3/(12*b)
    N=DATA[8:11];X=DATA[11:14];Y=DATA[14:17]
    return (h*h*W+amp**2*taper**2*DATA[7])*N+h**3*(Z*X+TWO*Y)

def jet(D,P):
    x=jnp.zeros(2)
    u=derivatives(x,D,P);v=jax.jacfwd(derivatives)(x,D,P)
    w=jax.jacfwd(jax.jacfwd(derivatives))(x,D,P)
    return jnp.stack((u,v[:,0],v[:,1],w[:,0,0],w[:,0,1],w[:,1,1]))
batch=jax.jit(jax.vmap(jet,in_axes=(0,None)))
def band(t,a,b,W,n,nq,part):
    x=np.linspace(a,b,n+1)
    q=np.arange(nq)*(2*np.pi/nq)
    F,P=evaluate_grid(x,q,t)
    G,N,B=frame(F);G0=frame(P)[0]
    ax=B[...,0,0];bx=B[...,0,1];cx=B[...,1,1]
    assert (bx*bx-ax*cx>0.).all() and abs(cx).min()>0.
    slopes=np.stack([(-bx+sgn*np.sqrt(bx*bx-ax*cx))/cx for sgn in [1.,-1.]],axis=-1)
    mat=np.stack([flows(x,q,slopes[...,i]) for i in (0,1)],axis=-1)
    dq=interp2(x,q,mat,x,q)[:,:,2]+1.
    assert dq.min()>.0001
    L=np.stack((-slopes*dq,dq),axis=-1)
    U=np.linalg.inv(L)
    C=U.swapaxes(-1,-2)
    B0=paired(C,B)
    off=B0[...,0,1];sign=float(np.sign(off[0,0]))
    assert (off*sign>0).all()
    E=paired(C,G-G0)
    dx=C[...,0]
    dz=(C@F[...,1:3,2,None])[...,0]
    rate=np.diagonal(E,axis1=-1,axis2=-2)/(2*dx*dz)
    assert (dx*dz>0.).all()
    gam=max(1.e-12,float(rate.max())*1.13)
    w=flat(x,a,b,W)[:,None]**2
    H=-E+gam*(dx[...,None]*dz[...,None,:]+dz[...,None]*dx[...,None,:])-gam**2*w[...,None,None]*dx[...,None]*dx[...,None,:]
    assert np.all(np.diagonal(H,axis1=-1,axis2=-2)>0)
    f=-H[...,0,1]/(2*off)
    c=np.sqrt(np.diagonal(H,axis1=-1,axis2=-2))
    dual=L@np.linalg.inv(G)@F[...,1:3,:]
    K=np.concatenate((mat,np.log(abs(off))[...,None],np.log(c),f[...,None],N,dual[...,0,:],dual[...,1,:]),axis=-1)
    limit=float(np.max((np.sqrt(2)*c.sum(axis=-1)/abs(off))*np.sqrt(w)))
    print("BAND",part,t,gam,dq.min(),dq.max(),np.max(abs(f)),limit,np.max(c),float(np.max(abs(dual))),flush=True)
    np.savez_compressed('coupled-state.npz',a=a,b=b,W=W,K=K,part=part,t=t,gam=gam,sign=sign,limit=limit)
    del F,G,N,B,P,G0,U,C,L,dq,dual,E,H
    xs=np.sort(np.r_[a,b,a+(b-a)*(np.arange(357)+.257)/357])
    qs=2*np.pi*(np.arange(337)+.361)/337
    Z=interp2(x,q,K,xs,qs)
    R=np.zeros(Z.shape[:3]+(2,))
    R[:,:,0,0]=xs[:,None];R[:,:,0,1]=qs
    R[:,:,1,0]=1;R[:,:,2,1]=1
    Z=np.concatenate((R,Z),axis=-1)
    U,P=evaluate_grid(xs,qs,t)
    ref=frame(P)[0];M=canonical(ref)
    G,_,B=frame(U)
    base=spec(paired(M,G-ref))
    mask=(xs>=a+W)&(xs<=b-W)
    tr=flat(xs,a,b,W)
    tau=np.clip(np.minimum((xs-a)/W,(b-xs)/W),0.,1.)
    dt=30*tau**2*(1.-tau)**2/W*np.where(xs<(a+b)*.5,1.,-1.)
    J=Z.reshape((-1,6,17))
    data=[]
    for alpha in (1.,.5,.2):
        for factor in (1.08,2.,.54,.28):
            nh=max(1,int(1./(limit*factor*alpha)))
            h=1./nh
            params=np.r_[a,b,W,sign,alpha,h]
            Q=np.concatenate([np.asarray(batch(row,params)) for row in np.array_split(J,16)]).reshape(U.shape)
            V=Q.copy()
            V[:,:,1,2]-=gam*alpha**2*tr[:,None]**2
            V[:,:,3,2]-=gam*alpha**2*2*(tr*dt)[:,None]
            F=U+V
            A,_,B2=frame(F)
            goal=(1.-(alpha*tr[:,None])**2)[...,None,None]*(G-ref)
            cur=spec(paired(canonical(A),B2))
            err=spec(paired(M,A-ref))
            rem=spec(paired(M,A-ref-goal))
            assert np.isfinite(err).all()
            note=[float(v) for v in [alpha,factor,nh,base[mask].max(),err[mask].max(),base.max(),err.max(),rem.max(),cur.max(),np.max(np.linalg.norm(V[:,:,0],axis=-1)),np.max(abs(V[:,:,1:3]))]]
            data.append(note);print("CLOSED_WAVE",json.dumps(note),flush=True)
    Path("coupled-report.json").write_text(json.dumps(data)+'\n')
    print("FINISHED_COUPLED",len(data),hashlib.sha256(Path('coupled-state.npz').read_bytes()).hexdigest(),flush=True)
part=int(os.environ['SECTION'])
t=[5/256,.015225383132953851][part%2]
params=[(.306,1.461,.087,648,400),(.306,1.461,.087,1040,608),(.74,1.451,.061,760,544)][part//2]
band(t,*params,part)
''',end="")
