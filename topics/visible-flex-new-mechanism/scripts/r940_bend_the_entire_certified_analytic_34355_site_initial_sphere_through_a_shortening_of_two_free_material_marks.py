"""An injective world bend on the selected analytic 34355-site sphere with free witness positions."""
import hashlib
import io
import json
from pathlib import Path
import time
import zipfile
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree,distance
from entropy import EntropyWells,reference_six
from address import Jet

def read_archive():
    raw=Path('reference.zip').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='4ba5f775a7143b334185c8fe250adc5510c6e6793b770d49ec2ebe8b0b0d880f'
    z=zipfile.ZipFile(io.BytesIO(raw))
    key=next(n for n in z.namelist() if n.endswith('fixed-relative-34355-whole-world-and-short-phase-material.npz'))
    return np.load(io.BytesIO(z.read(key)),allow_pickle=False)

def shape(W):
    T=W[:,1:3]
    G=T@T.swapaxes(-1,-2)
    n=np.cross(T[:,0],T[:,1]);a=np.linalg.norm(n,axis=1);n/=a[:,None]
    b=np.einsum('ni,nki->nk',n,W[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
    e,v=np.linalg.eigh(G)
    inv=(v/np.sqrt(np.maximum(e,1e-50))[:,None,:])@v.swapaxes(-1,-2)
    return G,n,np.linalg.eigvalsh(inv@b@inv)

def rotation_frame(mark,angle):
    edge=mark[1]-mark[0];L=np.linalg.norm(edge);e=edge/L
    a=np.eye(3)[np.argmin(np.abs(e))]
    p=a-np.dot(e,a)*e;p/=np.linalg.norm(p)
    v=np.cos(angle)*p+np.sin(angle)*np.cross(e,p)
    return np.array([e,v,np.cross(e,v)]),L

def bend(W,center,frame,k,gamma):
    if k==0:
        return W.copy()
    x=(W[:,0]-center)@frame.T
    s,v,b=x.T
    a=k*s;sn=np.sin(a);cs=np.cos(a);z=gamma*k*v;th=np.tanh(z)
    rad=(1+th/gamma)/k;rp=1-th*th;rpp=-2*gamma*k*th*rp
    X=np.stack([rad*sn,rad*cs-1/k,b],axis=-1)@frame+center
    J=np.zeros((len(x),3,3));H=np.zeros((len(x),3,3,3))
    J[:,0,0]=k*rad*cs;J[:,0,1]=rp*sn
    J[:,1,0]=-k*rad*sn;J[:,1,1]=rp*cs;J[:,2,2]=1.
    H[:,0,0,0]=-k*k*rad*sn;H[:,1,0,0]=-k*k*rad*cs
    H[:,0,0,1]=k*rp*cs;H[:,0,1,0]=H[:,0,0,1]
    H[:,1,0,1]=-k*rp*sn;H[:,1,1,0]=H[:,1,0,1]
    H[:,0,1,1]=rpp*sn;H[:,1,1,1]=rpp*cs
    old=W[:,1:]@frame.T
    new=np.einsum('nij,nkj->nki',J,old)
    for i,j,kout in ((0,0,2),(0,1,3),(1,1,4)):
        new[:,kout]+=np.einsum('nijk,nj,nk->ni',H,old[:,i],old[:,j])
    return np.concatenate([X[:,None],new@frame],axis=1)

def diag(W,r,diam=False):
    G,N,K=shape(W);E=np.linalg.eigvalsh(G)
    X=W[:,0];Y=X-r*N;tree=cKDTree(X)
    ordinary=min(tree.query(Y)[0].min(),tree.query(X+r*N)[0].min())
    opp=cKDTree(Y).query(X+r*N)[0].min()
    out=dict(g=float(abs(E-1).max()),sum_strain=float(np.mean((E-1)**2)),k=float(abs(K).max()),
             signed_k=[float(K.min()),float(K.max())],min_singular=float(np.sqrt(E.min())),
             ball=float(ordinary),opposed=float(opp))
    if diam:
        out['diam']=float(distance.pdist(X).max())
        out['insideD']=float(distance.pdist(Y).max())+2*r
    return out

def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    old=read_archive();A=old['centers']
    Xseed=old['input_material_positions']
    eps=2**-27
    E=EntropyWells(A,.5,.5,eps,mean_tolerance=3e-11,max_iterations=110)
    # Only warm starts are taken from the old relative level.
    warm=old['all_reference_six'][:,0]-.5*old['reference_gradient']
    X,f,history=E.project(Xseed,warm_mean=warm,steps=12,value_tolerance=4e-11)
    W,N=reference_six(X,f['gradient'],f['hessian'])
    assert np.min(np.linalg.norm(f['gradient'],axis=1))>.86
    mm=[len(X)-2,len(X)-1];m=X[mm];C=m.mean(axis=0)
    L=np.linalg.norm(m[1]-m[0]);goal=1.27
    kmax=brentq(lambda k:L*np.sinc(k*L/(2*np.pi))-goal,.1,2*np.pi/L)
    assert kmax*4.346153<2*np.pi
    ids=old['coarse_ids'];test=np.unique(np.r_[ids[::3],mm])
    trials=[]
    for gamma in [1.,1.15,1.45,1.85,2.35]:
        for j in range(32):
            ang=j*2*np.pi/32;frame,_=rotation_frame(m,ang)
            rows=[diag(bend(W[test],C,frame,kmax*h,gamma),.435) for h in (.45,.75,1)]
            g=max(x['g'] for x in rows)
            k=max(x['k'] for x in rows)
            ball=min(x['opposed'] for x in rows)
            # Prioritize physical focal cost and true signed collisions while retaining material strain.
            score=np.log(max(k*.435,1))+.50*np.log(1+g)+1.4*max(0,1-ball/.87)
            trials.append(dict(gamma=gamma,angle=ang,score=float(score),rows=rows))
    trials.sort(key=lambda a:a['score'])
    picked=trials[0];frame,_=rotation_frame(m,picked['angle'])
    times=np.linspace(0,.30,7)
    V=np.stack([bend(W,C,frame,kmax*t/.30,picked['gamma']) for t in times])
    G=[];Nout=[];K=[]
    for w in V:
        g,nn,kk=shape(w);G.append(g);Nout.append(nn);K.append(kk)
    G=np.array(G);Nout=np.array(Nout);K=np.array(K)
    mean=G.mean(axis=0);e,v=np.linalg.eigh(mean)
    inv=(v/np.sqrt(e)[:,None,:])@v.swapaxes(-1,-2)
    mean_error=np.max(np.abs(np.linalg.eigvalsh(inv[None]@G@inv[None])-1),axis=(1,2))
    reports=[diag(w[old['independent_ids']],.435,True) for w in V]
    ver=dict(initial=diag(W[old['independent_ids']],.435,True),eps=eps,sites=len(A),points=len(W),
        max_level=float(np.max(abs(f['value']))),minimum_gradient=float(np.linalg.norm(f['gradient'],axis=1).min()),
        max_mean_residual=float(max(f['mean_residual'])),statuses={str(s):f['status'].count(s) for s in set(f['status'])},
        covariance_radius=float(abs(f['hessian']).max()),maximum_truncation_log=float(max(f['omitted_log_bound'])),
        relocation_from_old_reference=np.linalg.norm(m-old['original_track'][0],axis=1).tolist(),projection=history)
    np.savez_compressed(out/'selected-analytic-34355-body-and-unconstrained-seven-time-world-field.npz',centers=A,
        epsilon=eps,R=.5,U=.5,all_reference_six=W,all_reference_normal=N,reference_gradient=f['gradient'],reference_hessian=f['hessian'],
        reference_mean=f['mean'],coarse_ids=old['coarse_ids'],independent_ids=old['independent_ids'],
        marks=mm,source_material_ids=old['original_material_ids'],source_surface_indices=old['material_source_indices'],
        times=times,frame=frame,kappa=kmax,gamma=picked['gamma'],center=C,W=V,G=G,N=Nout,K=K,mean_reference=mean)
    chord=np.linalg.norm(V[:,mm[1],0]-V[:,mm[0],0],axis=1)
    summ=dict(runtime=time.monotonic()-tic,reference=ver,all_trials=trials,chosen=picked,held=reports,
        relative_to_common_mean=mean_error.tolist(),pair_chord=chord.tolist(),macro=((chord[0]-chord)/2).tolist(),
        angle_range_bound=float(kmax*4.346153),material_target='terminal chord only; neither terminal point, either normal, nor a donor subregion is clamped')
    (out/'summary.json').write_text(json.dumps(summ,indent=2)+'\n')
    print('ACTUAL_CERTIFIED_ANALYTIC_34355_SEVEN_TIME_RETURN',json.dumps({k:summ[k] for k in summ if k!='all_trials'}),flush=True)

if __name__=='__main__':
    main()
