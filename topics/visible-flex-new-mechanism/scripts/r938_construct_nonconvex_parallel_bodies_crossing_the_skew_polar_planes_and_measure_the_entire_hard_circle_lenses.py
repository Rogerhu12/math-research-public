"""Two finite hard disks on each nonconvex parallel body. Direct field, two jets and continuous hard circle distances."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.special import betainc
from scipy.spatial import cKDTree
from scipy.interpolate import BPoly
from numpy.polynomial import Polynomial

H=1.435; A=1.003; B=1.006; ROOT=np.sqrt(2.); RHO=.47; RAD=1.848
O=np.array([-.95,0.,0.]); I=np.eye(3); ETA_P=.024; ETA_B=.002; DELTA=.025
NORTH=np.array([1.,0.,1.])/ROOT; SOUTH=np.array([1.,0.,-1.])/ROOT
EZ=np.array([0.,0.,1.]); EY=np.array([0.,1.,0.]); TWO=2*np.pi
smooth=Polynomial([0.,0.,0.,0.,35.,-84.,70.,-20.])
first=smooth.integ();second=first.integ()

def dot(a,b):
    return np.einsum('...i,...i->...',a,b)

def dent(t):
    """An initially flat quadratic, joined with nonnegative Hessian bounded by one."""
    q=np.clip(t/DELTA,0.,1.);ex=np.maximum(t-DELTA,0.)
    h=smooth(q);g=DELTA*first(q)+ex
    f=DELTA**2*second(q)+DELTA*first(1.)*ex+ex**2/2
    return f,g,h

def plane(X,n,side,k,level):
    Y=X-(side*H*EZ-RHO*n)
    v=dot(Y,n);T=Y-v[...,None]*n;q=np.linalg.norm(T,axis=-1)
    f,g,h=dent(q-B)
    S=v-k*f
    if not level:return S
    d=T/np.maximum(q,1e-20)[...,None]
    grad=n-k*g[...,None]*d
    if level==1:return S,grad
    dd=d[...,None]*d[...,None,:]
    Hess=-k*(h[...,None,None]*dd+(g/np.maximum(q,1e-20))[...,None,None]*(I-n[:,None]*n[None,:]-dd))
    return S,grad,Hess

def combine(F,G,eta,level):
    a=F[0] if level else F;b=G[0] if level else G
    s=(a-b)/eta
    x=np.clip((s+1)/2,0.,1.)
    c=betainc(5,5,x)
    inc=(s+1)*c-betainc(6,5,x)
    v=np.where(s>=1,a,np.where(s<=-1,b,b+eta*inc))
    if not level:return v
    diff=F[1]-G[1];grad=G[1]+c[...,None]*diff
    if level==1:return v,grad
    pdf=(315/256)*np.maximum(0.,1-np.clip(s,-1,1)**2)**4/eta
    return v,grad,G[2]+c[...,None,None]*(F[2]-G[2])+pdf[...,None,None]*diff[...,None]*diff[...,None,:]

def field(X,k,level):
    Y=X-O
    v=(dot(Y,Y)-RAD**2)/(2*RAD)
    sphere=(v,Y/RAD,I/RAD)[:level+1] if level else v
    return combine(sphere,combine(plane(X,NORTH,1,k,level),plane(X,SOUTH,-1,k,level),ETA_P,level),ETA_B,level)

def bundle(d,k):
    lo=np.zeros(d.shape[:-1]);hi=np.full_like(lo,RAD+.00001)
    for _ in range(45):
        m=(lo+hi)/2;inside=field(O+m[...,None]*d,k,0)<0
        lo=np.where(inside,m,lo);hi=np.where(inside,hi,m)
    Q=O+((lo+hi)/2)[...,None]*d
    residual,V,G=field(Q,k,2);g=np.linalg.norm(V,axis=-1);N=V/g[...,None];nx=np.broadcast_to(EZ,N.shape).copy()
    nx[np.abs(N[...,2])>.8]=EY
    E=np.cross(nx,N);E/=np.linalg.norm(E,axis=-1,keepdims=True)
    E=np.stack((E,np.cross(N,E)),axis=-1)
    shape=np.swapaxes(E,-1,-2)@G@E/g[...,None,None]
    curv=np.linalg.eigvalsh(shape);curv=curv/(1+RHO*curv)
    P=Q+RHO*N
    return P,N,curv,np.array([np.abs(residual).max(),g.min(),dot(V,d).min()])

def hard(X,n,side):
    Y=X-side*H*EZ
    normal=dot(Y,n);tangent=Y-normal[...,None]*n
    r=np.linalg.norm(tangent,axis=-1)
    nearest=side*H*EZ+A*tangent/np.maximum(1e-20,r)[...,None]
    return np.hypot(normal,r-A),nearest

def directions(n,alpha,offset):
    th=(np.arange(n)+offset)*TWO/n
    ph=np.unique(np.r_[np.linspace(-np.pi/2,np.pi/2,alpha),np.radians(np.array([-.9,-.55,-.32,-.15,-.06,-.02,0,.02,.06,.15,.32,.55,.9]))])
    a,t=np.meshgrid(ph,th,indexing='ij')
    return np.column_stack(((np.cos(a)*np.cos(t)).ravel(),(np.cos(a)*np.sin(t)).ravel(),np.sin(a).ravel()))

def read(cfg,out):
    start=time.perf_counter_ns();doc=dict(status='entered',cases=[],artifacts=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start;tmp=out/'pending.json';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def file(name,**data):
        path=out/name;np.savez_compressed(path,**data);raw=path.read_bytes()
        doc['artifacts'].append(dict(name=name,sha256=hashlib.sha256(raw).hexdigest(),bytes=len(raw)))
    try:
        save()
        for k in cfg['curvatures']:
            case=dict(k=k,grids=[]);doc['cases'].append(case)
            for i,(n,alpha,shift) in enumerate(cfg['layouts']):
                dr=directions(n,alpha,shift)
                packs=[bundle(x,k) for x in np.array_split(dr,max(1,len(dr)//3000))]
                X,N,S=[np.concatenate([t[j] for t in packs]) for j in range(3)]
                diag=np.array([t[3] for t in packs])
                dl,pl=hard(X,NORTH,1);drim,pr=hard(X,SOUTH,-1)
                combined=np.maximum(dl,drim);j=int(combined.argmin())
                halfshift=2*H*EZ-pl-(-2*H*EZ-pr)
                r=.4636;inlens=(combined<2*r)
                def upper(d):
                    return 2*r*np.arcsin(np.clip(d/(2*r),0,1))
                total=upper(dl)+upper(drim)
                deficit=np.linalg.norm(halfshift,axis=-1)/np.sqrt(1.000001/.999999)-total
                tree=cKDTree(X)
                intr=[float(np.maximum(0,r-tree.query(X+s*r*N)[0]).max()) for s in (-1,1)]
                support=[float((X[:,0]+s*X[:,2]-H).max()/ROOT) for s in (-1,1)]
                # Each entry compares the two *continuous* marked circles to one actual point.
                # Only points satisfying both short-chord limits furnish the two-arcsin bound.
                front=bundle(np.array([[1.,0.,0.]]),k)[0][0];diam=[]
                for batch in np.array_split(N[::max(1,len(X)//300)],10):
                    proj=X@batch.T;diam.extend(np.ptp(proj,axis=0).tolist())
                row=dict(n=n,angles=alpha,points=len(X),gradient_min=float(diag[:,1].min()),radial_root_slope_min=float(diag[:,2].min()),
                    isolevel_residual_max=float(diag[:,0].max()),maximum_abs_curvature=float(abs(S).max()),minimum_gauss=float(np.prod(S,axis=-1).min()),
                    positive_plane_excess=support,diameter_lower=float(max(diam)),diameter_upper_ball=2*(RAD+RHO),
                    ordered_intrusions_at_r=intr,r=r,front_point=front.tolist(),closest_to_both=combined[j].item(),
                    closest_world_point=X[j].tolist(),minimum_margin_to_every_two_circle_lens=float(combined[j]-2*r),
                    simultaneous_short_centers=int(inlens.sum()),strongest_pair_deficit=float(deficit[inlens].max()) if inlens.any() else None)
                case['grids'].append(row);save();print('SKEW_PLANE_CROSSING',json.dumps(dict(k=k,**row)),flush=True)
                if i==len(cfg['layouts'])-1:
                    file(f'whole-nonconvex-skew-caps-k-{str(k).replace(".","p")}.npz',core_direction=dr,world_X=X,world_N=N,principal=S,
                         cap_distances=np.column_stack((dl,drim)),k=k,parameters=[H,A,B,RHO,RAD,ETA_P,ETA_B,DELTA],origin=O)
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise

if __name__=='__main__':read(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
