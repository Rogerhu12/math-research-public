"""March only the deviation from the truly shifted nonrotational first surface; integrate the relative orthonormal frame."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r939_develop_a_nonrotational_negative_curvature_collar_from_the_actual_initial_metric_and_the_phase_shifted_lower_spindle_rim as old


def source(G,B):
    dot=lambda p,q:np.einsum('ni,ni->n',p,q)
    return np.column_stack((dot(G[:,0,1],B[:,:,1])-dot(G[:,1,1],B[:,0]),
                            dot(G[:,0,0],B[:,:,1])-dot(G[:,0,1],B[:,0])))


def form(target,donor,D):
    a=donor[:,1,1]+D[:,0];d=donor[:,0,1]+D[:,1]
    if a.min()<=1e-8:raise FloatingPointError('noncharacteristic lower principal minor lost')
    B=donor.copy();B[:,1,1]=a;B[:,1,0]=B[:,0,1]=d;B[:,0,0]=(np.linalg.det(target)+d*d)/a
    return B


def change(target,donor,G,T,D,du):
    b=form(target,donor,D);v=(abs(b[:,0,1])+np.sqrt(np.maximum(0.,-np.linalg.det(target))))/b[:,1,1]
    flux=(b-donor)[:,0,::-1]
    edge=(flux+np.roll(flux,-1,axis=0))/2+np.maximum(v,np.roll(v,-1))[:,None]*(np.roll(D,-1,axis=0)-D)/2
    return (edge-np.roll(edge,1,axis=0))/du+source(G,b)-source(T,donor),b,float(np.max(v))


def reduced(g,b,gamma):
    p=np.sqrt(g[:,1,1]);a=g[:,0,1]/p;l=np.sqrt(np.linalg.det(g))/p
    omega=np.column_stack((-(b[:,0,0]-a*b[:,0,1]/p)/l,b[:,0,1]/p,l*gamma[:,0,1,0]/p))
    return p,a,l,omega


def develop(grid,x,num):
    n=grid['X'].shape[1];phase=n*num//64
    if n*num%64:raise ValueError('phase off the material grid')
    def shift(v):return np.roll(v,-phase,axis=0)
    def ref(j,f):
        return {k:(1-f)*t[j]+f*t[j+1] for k,t in grid.items()}
    def orth(Z):
        T=Z['T'];e=T[:,1]/np.linalg.norm(T[:,1],axis=1)[:,None]
        N=np.cross(T[:,1],T[:,0]);N/=np.linalg.norm(N,axis=1)[:,None]
        return np.stack((e,np.cross(N,e),N),axis=2)
    def station(z,D):
        b=form(z['b'],shift(z['b']),D);p,a,l,om=reduced(z['g'],b,z['Gamma'])
        donor=reduced(shift(z['g']),shift(z['b']),shift(z['Gamma']))
        E=shift(orth(z))
        world=np.einsum('nij,nj->ni',E,om-donor[3])
        tang=E[:,:,0]*a[:,None]+E[:,:,1]*l[:,None]
        return b,E,world,tang,p
    du=2*np.pi/n;z={k:t[0] for k,t in grid.items()}
    E=shift(orth(z));oth=orth(z);R=np.tile(np.eye(3),(n,1,1))
    P=(E@oth.transpose(0,2,1)@z['T'].transpose(0,2,1)).transpose(0,2,1)
    J=P@shift(z['T']).transpose(0,2,1)@np.linalg.inv(shift(z['g']))
    b=shift(z['b']);diff=J@b@J.transpose(0,2,1)-b;D=np.column_stack((diff[:,1,1],diff[:,0,1]))
    dx=np.zeros((n,3));base=np.eye(3)
    arrays=[];why='end of actual sampled negative strip'
    for j in range(len(x)):
        z={k:t[j] for k,t in grid.items()}
        try:
            b,E,world,tang,p=station(z,D);Z=R@E
            radial=np.einsum('nij,nj->ni',R,tang)
            uv_error=old.ring_derivative(dx)+(shift(z['T'][:,1])-Z[:,:,0]*p[:,None])
            material=np.stack((radial,Z[:,:,0]*p[:,None]+uv_error),axis=1)
            X=shift(z['X'])+dx
            arrays.append(np.concatenate((X,radial,material[:,1],Z[:,:,2],b.reshape(n,4),uv_error,D,dx),axis=1))
            if j==len(x)-1:break
            width=x[j+1]-x[j];used=0.;step=0
            while used<1.-1e-13:
                now=ref(j,used);f,_,v0=change(now['b'],shift(now['b']),now['Gamma'],shift(now['Gamma']),D,du)
                ds=min(width*(1-used),width/3,.22*du/max(v0,1e-9));ok=False
                for retry in range(14):
                    mid=ref(j,used+ds/(2*width));dm=D+ds*f/2
                    try:
                        v,bm,vm=change(mid['b'],shift(mid['b']),mid['Gamma'],shift(mid['Gamma']),dm,du)
                        if vm*ds/du<.37 and np.max(abs(bm))<1500 and np.isfinite(v).all():
                            form(mid['b'],shift(mid['b']),D+ds*v);ok=True;break
                    except FloatingPointError:pass
                    ds*=.5
                if not ok or step>600:raise FloatingPointError('adaptive steps approach a characteristic numerical state')
                _,Em,omega,tm,_=station(mid,dm)
                half=R@old.spin(ds*omega/2)
                dx+=ds*(np.einsum('nij,nj->ni',half,tm)-shift(mid['T'][:,0]))
                R=R@old.spin(ds*omega);D+=ds*v
                used+=ds/width;step+=1
        except FloatingPointError as e:why=str(e);break
    return np.asarray(arrays),why


def analyze(arr,grid,x,num):
    n=grid['X'].shape[1];k=len(arr);phase=n*num//64
    T=arr[:,:,3:9].reshape(k,n,2,3);G=T@T.transpose(0,1,3,2);ref=grid['g'][:k]
    L=np.linalg.inv(np.linalg.cholesky(ref));mu=np.linalg.eigvalsh(L@G@L.transpose(0,1,3,2))
    detail=dict(stations=k,extent=float(x[k-1]),angular_tangent_error=float(np.linalg.norm(arr[:,:,16:19],axis=2).max()),
                full_spectrum=float(abs(mu-1).max()),last_spectrum=float(abs(mu[-1]-1).max()),min_a=float(arr[:,:,15].min()))
    if k<3:return detail,None
    # Reconstruct all three material Hessians from the actual relative position and radial velocity.
    q=lambda a:np.roll(a[:k],-phase,axis=1)
    du=np.array([old.ring_derivative(v) for v in arr[:,:,21:24]])
    ds=T[:,:,0]-q(grid['T'][:,:,0])
    refacc=q(grid['acc'])
    ss=refacc[:,:,0,0]+np.gradient(ds,x[:k],axis=0,edge_order=2)
    su=refacc[:,:,0,1]+np.array([old.ring_derivative(v) for v in ds])
    uu=refacc[:,:,1,1]+np.array([old.ring_derivative(v) for v in du])
    trueN=np.cross(T[:,:,1],T[:,:,0]);trueN/=np.linalg.norm(trueN,axis=2)[:,:,None]
    II=-np.einsum('rsijc,rsc->rsij',np.stack((ss,su,su,uu),axis=2).reshape(k,n,2,2,3),trueN)
    Li=np.linalg.inv(np.linalg.cholesky(G));curv=np.linalg.eigvalsh(Li@II@Li.transpose(0,1,3,2))
    detail.update(reconstructed_curvature=float(abs(curv).max()),second_form_consistency=float(abs(II-arr[:,:,12:16].reshape(k,n,2,2)).max()))
    return detail,np.stack((arr[:,:,:3],T[:,:,0],T[:,:,1],ss,su,uu))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);rows=[];start=time.perf_counter()
    def emit(kind,**kw):
        r=dict(kind=kind,**kw);rows.append(r);(out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False))
        print('REGISTERED_SHIFTED_CAUCHY',kind,json.dumps(kw)[:1500],flush=True)
    paths={}
    for n in (128,256):
        with np.load(folder/f'actual-fixed-reference-cauchy-{n}.npz') as f:x=f['x'];u=f['u'];W=f['W']
        oldfields=old.tensor(W);A=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
        oldfields['acc']=A;grid={k:v.reshape(len(x),n,*v.shape[1:]) for k,v in oldfields.items()}
        end=int(np.flatnonzero(np.max(grid['K'],axis=1)>=-1e-5)[0]);x=x[:end]
        grid={k:v[:end] for k,v in grid.items()}
        for num in cfg['phase_numerators']:
            arr,why=develop(grid,x,num);rec,jets=analyze(arr,grid,x,num)
            name=out/f'shifted-physical-cauchy-{n}-{num}.npz';xx=x[:len(arr)]
            np.savez_compressed(name,x=xx,u=u,development=arr,W=jets if jets is not None else np.array([]))
            paths[n,num]=(xx,arr);emit('development',angles=n,phase=num,status=why,**rec)
    for num in cfg['phase_numerators']:
        a,A=paths[128,num];b,B=paths[256,num];j=int(np.searchsorted(a,b[-1],side='right')-1)
        i=int(np.clip(np.searchsorted(b,a[j],side='right')-1,0,len(b)-1));w=0. if i+1==len(b) else (a[j]-b[i])/(b[i+1]-b[i])
        fine=B[i,::2]+w*(B[min(i+1,len(b)-1),::2]-B[i,::2])
        err=np.max(abs(A[j]-fine),axis=0)
        emit('grid_comparison',phase=num,x=float(a[j]),position=float(err[:3].max()),radial=float(err[3:6].max()),angular=float(err[6:9].max()),second=float(err[12:16].max()))
    files=[]
    for f in sorted(out.glob('*.npz')):
        with f.open('rb') as h:files.append(dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.file_digest(h,'sha256').hexdigest()))
    emit('complete',new_initial_points=0,seconds=time.perf_counter()-start,files=files)
if __name__=='__main__':main()
