"""Re-use complete boundary form brackets to compare every exact upper-rim polygon shift of the same physical annulus."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

def restricted(U,L,U0,L0,R,P):
    upper=P.T@R.T@U@R@P;lower=P.T@R.T@L@R@P
    e,v=eigh(lower,P.T@U0@P);f,w=eigh(P.T@L0@P,upper)
    lam=max(e[-1],f[-1]);bound0=(lam**2-1)/(lam**2+1);boundboth=(lam-1)/(lam+1)
    return [float(e[-1]),float(f[-1]),float(bound0),float(boundboth)],np.stack((P@v[:,-1],P@w[:,-1]))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);rows=[];t0=time.perf_counter()
    def emit(kind,**kw):
        rows.append(dict(kind=kind,**kw));(out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False))
        print('REGISTERED_BOTH_HARD_PHASES',kind,json.dumps(kw)[:3300],flush=True)
    with np.load(folder/'actual-fixed-reference-cauchy-256.npz') as z:
        x,u,W=z['x'],z['u'],z['W'];X=W[0].reshape(len(x),len(u),3)[0]
    if abs(x[0])>1e-14 or len(u)!=256 or abs(u-np.arange(256)*2*np.pi/256).max()>2e-13:raise ValueError('The saved material zero circle is not the uniformly marked true lower section')
    Xc=X-X.mean(axis=0);G=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=2)
    gap=np.empty((64,2));pairs=[];old_samples=cfg['old_lower_shift'];D0=cfg['initial_diameter_upper']
    for j in range(64):
        idx=(np.arange(256)+4*(old_samples+j))%256;Y=Xc[idx]
        dif=abs(G-G[np.ix_(idx,idx)]);a,b=np.unravel_index(dif.argmax(),dif.shape)
        sv=np.linalg.svd(Xc.T@Y,compute_uv=False)
        gap[j]=[dif[a,b]/2,float(np.sqrt(max(0.,(np.sum(Xc*Xc)+np.sum(Y*Y)-2*sv.sum())/len(Y))))]
        pairs.append([int(a),int(b),int(idx[a]),int(idx[b])])
    marked=gap.max(axis=1)>.30*D0+cfg['extra_gap']
    np.savez_compressed(out/'true-lower-hard-ring-phases-and-material-displacements.npz',positions=X,angles=u,marked=marked,lower_bounds=gap,chord_indices=pairs)
    emit('displacement',original=gap[0].tolist(),n_phases_passing=int(marked.sum()),threshold=.30*D0+cfg['extra_gap'],max_bounds=gap.max(axis=0).tolist())
    for lev in ['coarse','fine']:
        with np.load(folder/f'bounded-reference-{lev}-mesh-0.npz') as z:U0,L0=z['upper'],z['lower']
        with np.load(folder/f'matched-strain-spindle-{lev}-16.npz') as z:P=z['hard_trace']
        with np.load(folder/f'area-conditional-terminal-energy-{lev}.npz') as z:U,L=z['upper'],z['lower']
        with np.load(folder/f'upper-rim-spectral-response-area-conditional-terminal-energy-{lev}.npz') as z:
            oldrow=z['rates'];oldvec=z['maximizing_vectors'];oldcoeff=z['coefficients'];oldZ=z['constant_upper_subspace'];oldlow=z['constant_upper_rates']
        na=P.shape[0]//2;A,B=np.split(P,2);finv=np.linalg.pinv(P);R1=[];R2=[]
        for j in range(64):
            R1.append(finv@np.vstack((np.roll(A,(na//64)*j,axis=0),B*0)))
            R2.append(finv@np.vstack((A*0,np.roll(B,(na//64)*j,axis=0))))
        allrates=np.empty((64,64,4));allrates[0]=oldrow;EV=np.empty((64,64,2,9));EV[0]=oldvec;lower=np.empty((64,4));lower[0]=oldlow
        maximum=0.
        for j in range(1,64):
            R=R1[j]+R2[0]
            lower[j],_=restricted(U,L,U0,L0,R,oldZ)
            for k in range(64):
                R=R1[j]+R2[k];target=np.vstack((np.roll(A,j*na//64,axis=0),np.roll(B,k*na//64,axis=0)))
                maximum=max(maximum,float(np.max(abs(P@R-target))))
                allrates[j,k],EV[j,k]=restricted(U,L,U0,L0,R,np.eye(9))
        if maximum>3e-12:raise ArithmeticError('A shifted hard trace left the saved nine-dimensional span')
        np.savez_compressed(out/f'both-true-rim-phases-{lev}.npz',rates=allrates,eigenvectors=EV,lower_only=lower,first_coeff=R1,second_coeff=R2,original_hard_trace=P,marked=marked)
        def report(j,k):
            return dict(lower_step=int(j),upper_step=int(k),total_lower=int((j+old_samples)%64),rates=allrates[j,k].tolist(),lower_only=lower[j].tolist(),material_bounds=gap[j].tolist(),witness=pairs[j])
        v=allrates[:,:,:2].max(axis=2);flat=np.unravel_index(np.argmin(v),v.shape)
        legal=np.argwhere(marked[:,None]+np.zeros((1,64),dtype=bool))
        best=None if not len(legal) else report(*legal[np.argmin(v[legal[:,0],legal[:,1]])])
        emit('layout',level=lev,unrestricted=report(*flat),among_marked=best,number_new=63*64,trace_linear_error=maximum)
    emit('complete',seconds=time.perf_counter()-t0,new_true_surface_points=0,new_pde=0)
if __name__=='__main__':main()
