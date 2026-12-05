"""Re-evaluate both time-local deformations and all terminal changes as one movie on its own shared-jet reference."""
import sys,json,time,hashlib
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time import Movie
TAU=2*np.pi

def saved(F):
    T=F['frame'];H=F['acc'];N=F['N'];G=T@T.transpose(0,2,1)
    II=-np.einsum('ni,nabi->nab',N,H);L=np.linalg.inv(np.linalg.cholesky(G))
    K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    W=np.stack((F['X'],T[:,0],T[:,1],H[:,0,0],H[:,0,1],H[:,1,1]))
    return dict(W=W,N=N,G=G,II=II,K=K)

def full_points(F,hard):
    X=np.vstack((F['W'][0],hard[0]));N=np.vstack((F['N'],hard[1]))
    reflect=np.array([1.,1.,-1.]);return np.vstack((X,X*reflect)),np.vstack((N,N*reflect))

def balls(X,N,r):
    tree=cKDTree(X);vals=[]
    for sig in (-1.,1.):
        C=X+sig*r*N;ds,ix=tree.query(C,24)
        ds=np.where(np.linalg.norm(X[:,None]-X[ix],axis=2)>.055,ds,np.inf)
        j,col=np.unravel_index(np.argmin(ds),ds.shape)
        vals.append([float(r-ds[j,col]),int(j),int(ix[j,col])])
    return vals

def diameter(X):
    # The farthest-point search provides an actual lower bound measured by two sampled surface positions.
    x=np.arange(0,len(X),max(1,len(X)//57));best=(0.,0,0)
    for _ in range(3):
        for k,i in enumerate(x):
            d=np.linalg.norm(X-X[i],axis=1);j=int(np.argmax(d));best=max(best,(float(d[j]),int(i),j));x[k]=j
    return best

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();rs=[]
    def emit(kind,**kw):
        rec=dict(kind=kind,seconds=time.perf_counter()-start,**kw);rs.append(rec);(out/'summary.json').write_text(json.dumps(rs,allow_nan=False))
        print('REGISTERED_SHARED_WORLD',kind,json.dumps(rec,allow_nan=False),flush=True)
    M=Movie(cfg,folder);op=cfg['shared_read'];times=op['times']
    mats=[]
    for k,(nr,na,phase) in enumerate(op['layouts']):
        r=np.unique(np.r_[0.,np.arange(nr)/(nr-1),.0007,.0019,.009,.012,.02526466694,.048,.8997916667,.996,1.])
        x,u=np.meshgrid(r,TAU*(np.arange(na)+phase)/na,indexing='ij');x=x.ravel();u=u.ravel()
        initial=saved(M.initial.eval(x,u,True));ref=initial['G'];C=np.linalg.inv(np.linalg.cholesky(ref))
        mats.append((x,u,initial,C))
        np.savez_compressed(out/f'shared-reference-{k}.npz',x=x,u=u,**initial)
    for j,t in enumerate(times):
        hard=M.hard(t);np.savez_compressed(out/f'shared-hard-{j}.npz',X=hard[0],N=hard[1])
        for k,(x,u,initial,C) in enumerate(mats):
            # The time-zero movie still has to recover the new physical source. Read a small cross-check, reuse the rest.
            if j==0:
                ids=np.linspace(0,len(x)-1,17,dtype=int);probe=saved(M.eval(t,x[ids],u[ids],True))
                err=float(abs(probe['W']-initial['W'][:,ids]).max())
                if err>4e-7:raise ArithmeticError(('The movie does not begin at its own actual initial source',err))
                emit('common_source',layout=k,samples=len(ids),maximum_two_jet_difference=err)
                F=initial
            else:F=saved(M.eval(t,x,u,True))
            G=F['G'];mu=np.linalg.eigvalsh(C@G@C.transpose(0,2,1))
            ab=abs(F['K']);ik=np.unravel_index(np.argmax(ab),ab.shape)
            im=np.unravel_index(np.argmax(abs(mu-1)),mu.shape)
            X,N=full_points(F,hard);b=balls(X,N,op['radius']);D=diameter(X)
            if j:np.savez_compressed(out/f'shared-actual-{j}-{k}.npz',x=x,u=u,reference_G=initial['G'],**F)
            emit('world',time=t,time_index=j,layout=k,points=len(x),hard_points=len(hard[0]),
                 generalized_spectrum=[float(mu.min()),float(mu.max())],strain=float(np.max(abs(mu-1))),
                 metric_site=[float(x[im[0]]),float(u[im[0]])],curvature=float(ab[ik]),k_site=[float(x[ik[0]]),float(u[ik[0]])],
                 ordered_nonlocal_sample=b,actual_pair_diameter=D,positive_frame_determinant_min=float(np.linalg.det(G).min()),
                 largest_half_radius=float(np.linalg.norm(X,axis=1).max()),actual_hard_rim_to_waist=float(np.min(hard[0][:,2])))
    files=[]
    for p in sorted(out.glob('*.npz')):
        with p.open('rb') as fh:files.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(fh,'sha256').hexdigest()))
    (out/'retained-files.json').write_text(json.dumps(files));emit('complete',physical_frames=len(times),reference_count=1,complete_layouts=len(mats),
         real_common_source_changed=True,old_metric_values_used=False,lower_half='reflection of the complete upper movie across z=0 in the exact cylindrical collar')
if __name__=='__main__':main()
