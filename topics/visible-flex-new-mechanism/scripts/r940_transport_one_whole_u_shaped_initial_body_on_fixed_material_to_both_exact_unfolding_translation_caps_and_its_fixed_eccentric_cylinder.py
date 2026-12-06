"""One ambient diffeomorphism from the same whole initial U-shaped body at every material time."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial.distance import pdist
import body
h=body.HEIGHT
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def norm(x):return np.linalg.norm(x,axis=-1)
def step(t):return t**3*(10+t*(-15+6*t))
def antistep(t):return t-t**4*(2.5+t*(-3+t))
def reference_coordinate(x,which,tail):
    cutoff,edge,rate=(3.3,body.X_SWITCH,body.K) if which==0 else (1.,body.Y_SWITCH,body.BETA)
    alpha=1. if which==0 else body.EPS/body.BETA
    def G(x):return body.planar_generator(x,edge,rate,alpha)
    radius=float(G(cutoff)[0]);xx=abs(x);t=np.clip((xx-radius)/tail,0.,1.)
    bounded=np.sign(x)*(np.minimum(xx,radius)+tail*antistep(t));bp=1-step(t)
    xi=(np.sign(x)*np.minimum(abs(bounded),cutoff+1.))
    lo=np.full(len(x),-cutoff-2);hi=-lo
    for k in range(32):
        phys=G(xi);diff=phys[0]-bounded
        lo=np.where(diff<=0,xi,lo);hi=np.where(diff>=0,xi,hi)
        new=xi-diff/phys[2]
        xi=np.where((new>=lo)&(new<=hi),new,(hi+lo)/2)
        if np.max(abs(diff))<4.e-15:break
    ge=G(xi);accuracy=float(np.max(abs(ge[0]-bounded)))
    assert accuracy<1.e-10
    return dict(xi=xi,baseline=ge,bounded=bounded,der=bp/ ge[2],edge=edge,rate=rate,axis=which,
                coordinate_error=accuracy)
def ramp(y,edge):
    t=np.clip((y-edge)/(3.20-edge),0.,1.)
    return 1-step(t),-30*t*t*(1-t)**2/(3.20-edge)
def height(s,width):
    t=np.clip((s-(1-width))/width,0.,1.);c=1/(1-width/2)
    return (np.minimum(s,1-width)+width*antistep(t))*c,(1-step(t))*c
def active(X,tail,edge):
    A=reference_coordinate(X[:,0],0,tail);B=reference_coordinate(X[:,1],1,tail)
    w,dy=ramp(X[:,1],edge);D=A['baseline'][1]+B['baseline'][1]-h
    return X,A,B,w,dy,D
def transform(state,lam,width=0.2,linear=False):
    X,A,B,w,wy,D=state
    a=body.planar_generator(A['xi'],A['edge'],A['rate'],lam)
    b=body.planar_generator(B['xi'],B['edge'],B['rate'],body.EPS/(body.BETA*lam))
    sx=A['baseline'];sy=B['baseline'];ax=A['der'];ay=B['der']
    tx=a[0]-A['bounded'];ty=b[0]-B['bounded'];v=a[1]+b[1]-sx[1]-sy[1]
    dvx=(a[3]-sx[3])*ax;dvy=(b[3]-sy[3])*ay
    z=X[:,2]-h;sign=np.sign(z);s=abs(z)/D
    if linear:phi=s;phip=np.ones_like(s)
    else:phi,phip=height(s,width)
    M=np.zeros((len(X),3,3));M[:,0,0]=1+w*(a[2]-sx[2])*ax;M[:,0,1]=wy*tx
    M[:,1,1]=1+w*(b[2]-sy[2])*ay+wy*ty
    M[:,2,0]=sign*(w*dvx*phi-w*v*phip*s/D*sx[3]*ax)
    M[:,2,1]=sign*((wy*v+w*dvy)*phi-w*v*phip*s/D*sy[3]*ay)
    M[:,2,2]=1+w*v*phip/D
    Y=X+np.c_[w*tx,w*ty,sign*w*v*phi];return Y,M
def frame(N):
    a=np.zeros_like(N);i=np.argmin(abs(N),axis=1);a[np.arange(len(N)),i]=1.
    u=np.cross(N,a);u/=norm(u)[:,None];v=np.cross(N,u)
    return np.stack((u,v),axis=-1)
def areas(X,T):
    v=X[T];return .5*norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]))
def run(path,mode,out):
    inp=np.load(path);X=inp['X'];T=inp['faces'];N=inp['N'];F=frame(N)
    tail,edge,width,linear=[(.035,1.06,.20,False),(.090,1.03,.30,False),(.04,1.10,.2,True)][mode]
    state=active(X,tail,edge);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    x,y=np.meshgrid(np.linspace(-3.29,3.29,47),np.linspace(-.997,.997,31))
    keep=(x/3.3)**128+y**128<=1.;x=x[keep];y=y[keep]
    A=body.cartesian(x,y,1.)[0];Lw=body.cartesian(x,y,1.,True)[0];g0=A[:,1:3]@A[:,1:3].transpose(0,2,1)
    Q=body.cylinder(np.linspace(-.2,.2,768),np.arange(768)*2*np.pi/768)[0][:,0]
    hard=[active(q,tail,edge) for q in (A[:,0],Lw[:,0],Q)]
    ar0=areas(X,T);receipts=[]
    for j,t in enumerate(np.linspace(0.,np.pi/2,13)):
        lam=max(.02,1.-.98*np.sin(t)**2)
        Y,M=transform(state,lam,width,linear);P=M@F;G=P.transpose(0,2,1)@P
        eig=np.linalg.eigvalsh(G);err=np.max(abs(eig-1),axis=1);det=np.linalg.det(M)
        trace=[];bending=[]
        for m in range(2):
            Ji=body.cartesian(x,y,lam,bool(m))[0];Yh,Mh=transform(hard[m],lam,width,linear)
            initial=Lw if m else A;J=initial[:,1:3]@Mh.transpose(0,2,1)
            trace.append(float(np.max(norm(Yh-Ji[:,0]))));bending.append(float(np.max(abs(J@J.transpose(0,2,1)-g0))))
        Yq,Mq=transform(hard[2],lam,width,linear)
        receipt=dict(lambda_value=lam,moment=j,global_min_sample_jacobian=float(det.min()),
            eigen_range=[float(eig.min()),float(eig.max())],gram_quantile=np.quantile(err,[.50,.90,.99,1.]).tolist(),
            hard_position_error=trace,hard_metric_error=bending,
            cylinder_position=float(norm(Yq-Q).max()),cylinder_derivative=float(abs(Mq-np.eye(3)).max()),
            area_ratio=float(areas(Y,T).sum()/ar0.sum()),real_marked_identity_upper=float(norm(Y-X).max()),
            worst_initial=X[np.argmax(err)].tolist(),worst_terminal=Y[np.argmax(err)].tolist())
        pushed_normal=np.linalg.solve(M.transpose(0,2,1),N[...,None])[...,0]
        pushed_normal/=norm(pushed_normal)[:,None]
        np.savez_compressed(out/f'complete-registered-{j:02}.npz',X=Y,G=G,normal=pushed_normal,
                            eigen=eig,ambient_jac=det,hard_upper=body.cartesian(x,y,lam)[0][:,0])
        receipts.append(receipt)
    np.savez_compressed(out/'original-material-connectivity.npz',X=X,N=N,F=F,faces=T,hard_x=x,hard_y=y)
    (out/'whole-family-gram.json').write_text(json.dumps(receipts,separators=(',',':')))
    print('REGISTERED_WHOLE_U_CORE',json.dumps(dict(mode=mode,end=receipts[-1],worst=max(q['gram_quantile'][-1] for q in receipts),min_det=min(q['global_min_sample_jacobian'] for q in receipts)),separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
