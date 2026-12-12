from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parents[1]/"r2222/arc.py"
prefix=subprocess.check_output([sys.executable,str(base)]).decode()[:13338]
print(prefix+r'''
import jax
jax.config.update('jax_enable_x64',True)
import jax.numpy as jnp
from scipy.optimize import nnls
def chart(px,center,width,L,b,amp,h,coeff):
    z=(px-center)/width
    taper=((1-z[0]*z[0])*(1-z[1]*z[1]))**4
    U,V=L@(px-center)/h
    A,D=amp*taper
    root=jnp.sqrt(2.)
    s=0.
    for _ in range(9):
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
    T=-m+2*b*p-F*w-w**3/(12*b)
    def basis(z):
        arr=[1.,z]
        for _ in range(2,len(coeff)):arr.append(2.*z*arr[-1]-arr[-2])
        return jnp.stack(arr)
    N,X,Y=jnp.einsum('i,j,ijab->ab',basis(z[0]),basis(z[1]),coeff)
    return h*h*W*N+h**3*(Z*X+T*Y)
def differential(x,*args):
    u=chart(x,*args)
    v=jax.jacfwd(chart)(x,*args)
    w=jax.jacfwd(jax.jacfwd(chart))(x,*args)
    return jnp.stack((u,v[:,0],v[:,1],w[:,0,0],w[:,0,1],w[:,1,1]))
batch=jax.jit(jax.vmap(differential,in_axes=(0,None,None,None,None,None,None,None)))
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
def find_sites(t):
    u=np.linspace(.16,.84,6)
    x=(xk[:-1,None]+np.diff(xk)[:,None]*u).ravel()
    q=np.linspace(.018,np.pi*.5-.018,300)
    F,E=evaluate_grid(x,q,t)
    G,N,B=frame(F);R=frame(E)[0]
    P=canonical(G)
    s,H=np.linalg.eigh(paired(P,B))
    a,b=-s[...,0],s[...,1]
    ca=np.sqrt(np.maximum(b,1.e-9));cb=np.sqrt(np.maximum(a,1.e-9))
    y=np.stack([ca,cb,ca,-cb],-1).reshape(G.shape).swapaxes(-1,-2)
    y/=np.sqrt(np.maximum(a,1.e-9)+np.maximum(b,1.e-9))[...,None,None]
    U=P.swapaxes(-2,-1)@H@y
    L=np.linalg.inv(U)
    T=canonical(R)
    W=paired(T,G-R)
    c=T@L.swapaxes(-2,-1)
    m=np.einsum('...ka,...la->...akl',c,c)
    norm=np.trace(m,axis1=-1,axis2=-2)
    m/=norm[...,None,None]
    diff=m[...,0,:,:]-m[...,1,:,:]
    tau=np.maximum(0.,-np.trace(W,axis1=-1,axis2=-2))
    val=W+tau[...,None,None]*m[...,1,:,:]
    fst=np.clip(-np.sum(diff*val,axis=(-2,-1))/np.maximum(np.sum(diff*diff,axis=(-2,-1)),1.e-30),0.,tau)
    cm=np.stack((fst,tau-fst),axis=-1)/norm
    residual=val+fst[...,None,None]*diff
    delta=spec(W)-spec(residual)
    ok=(np.minimum(a,b)>.08)&(np.maximum(a,b)<2.75)
    rad=np.minimum(x-np.repeat(xk[:-1],len(u)),np.repeat(xk[1:],len(u))-x)
    ok&=rad[:,None]>.002
    cmask=cm.min(axis=-1)/np.maximum(cm.max(axis=-1),1.e-32)
    sites=[]
    for score in (delta,delta*np.sqrt(cmask)):
        i,j=np.unravel_index(np.argmax(np.where(ok,score,-1.)),score.shape)
        assert ok[i,j]
        v=U[i,j]
        e=(v.T@B[i,j]@v)[0,1]
        row=[np.array([x[i],q[j]]),np.array([min(.024,.93*rad[i]),.026]),L[i,j],float(e),np.sqrt(cm[i,j])]
        print('SITE',t,[z.tolist() if hasattr(z,'tolist') else z for z in row],s[i,j],spec(W)[i,j],spec(residual)[i,j],flush=True)
        sites.append(row)
    return sites
def physical_frame(t,pt,width,L):
    n=11
    z=np.cos(np.pi*np.arange(n)/(n-1))
    F,F0=evaluate_grid(pt[0]+width[0]*z,pt[1]+width[1]*z,t)
    G,N,B=frame(F)
    dual=L@np.linalg.inv(G)@F[...,1:3,:]
    f=np.concatenate((N[...,None,:],dual),axis=-2)
    M=np.linalg.inv(np.polynomial.chebyshev.chebvander(z,n-1))
    return np.einsum('ki,lj,ijab->klab',M,M,f)

def wave_run(t,part):
    data=[];params={}
    for n,(pt,width,L,b,slope) in enumerate(find_sites(t)):
        coeff=physical_frame(t,pt,width,L)
        params["coeff%d"%n]=coeff
        params["info%d"%n]=np.r_[pt,width,L.ravel(),b,slope]
        r=np.sort(np.r_[0.,(np.arange(158)+.713)*2/158-1.])
        q=np.sort(np.r_[0.,(np.arange(174)+.237)*2/174-1.])
        u=pt[0]+width[0]*r;v=pt[1]+width[1]*q
        points=np.stack(np.meshgrid(u,v,indexing="ij"),axis=-1)
        v0=points.reshape(-1,2)
        h0=max(1.e-5,np.sqrt(2)*np.sum(slope)/(.85*abs(b)))
        base,F0=evaluate_grid(u,v,t)
        met,N,B=frame(base)
        ref=frame(F0)[0];wh=canonical(ref)
        incoming=spec(paired(wh,met-ref))
        taper=((1-r[:,None]**2)*(1-q[None,:]**2))**4
        mid=(np.argmin(abs(r)),np.argmin(abs(q)))
        dual=L@np.linalg.inv(met)@base[...,1:3,:]
        sat=np.concatenate((N[...,None,:],dual),axis=-2)
        fitframe=np.einsum('ik,jl,klab->ijab',np.polynomial.chebyshev.chebvander(r,10),np.polynomial.chebyshev.chebvander(q,10),coeff,optimize=True)
        err=np.max(abs(sat-fitframe))
        print("FRAME_ERROR",float(err),flush=True)
        for fraction,scale in [(1.,1.),(1.,2.),(1.,4.),(.6,1.),(.35,1.),(.15,1.),(.08,1.),(.03,1.)]:
            h=max(1.e-5,h0*np.sqrt(fraction)*scale)
            amp=slope*np.sqrt(fraction)/h
            assert np.sqrt(2)*sum(amp)<.86*abs(b)
            def process(p):
                return np.asarray(batch(p,pt,width,L,b,amp,h,coeff))
            df=np.concatenate([process(p) for p in np.array_split(v0,9)]).reshape(base.shape)
            Y=base+df
            O,_,H=frame(Y)
            ideal=taper[...,None,None]**2*(L.T@np.diag(slope**2*fraction)@L)
            rem=spec(paired(wh,O-met-ideal))
            out=spec(paired(wh,O-ref))
            cur=spec(paired(canonical(O),H))
            assert np.isfinite(out).all()
            report=[float(z) for z in [fraction,scale,h,incoming[mid],out[mid],rem[mid],incoming.max(),out.max(),rem.max(),cur.max(),np.linalg.norm(df[:,:,0],axis=-1).max()]]
            print("REAL_WAVE",t,n,json.dumps(report),flush=True)
            data.append(report)
    np.savez_compressed("coupled-state.npz",t=t,**params)
    Path("coupled-report.json").write_text(json.dumps(data)+"\n")
    print("FINISHED_COUPLED",len(data),hashlib.sha256(Path("coupled-state.npz").read_bytes()).hexdigest(),flush=True)
if __name__=="__main__":
    part=int(os.environ["SECTION"])
    wave_run([5/256,.015225383132953851,.31640625,.703125,1.][part],part)
''',end="")
