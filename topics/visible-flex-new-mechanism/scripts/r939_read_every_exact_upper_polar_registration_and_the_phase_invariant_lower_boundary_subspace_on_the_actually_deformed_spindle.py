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
        rows.append(dict(kind=kind,**kw));(out/'summary.json').write_text(json.dumps(dict(rows=rows),allow_nan=False));print('REGISTERED_UPPER_RIM_PHASE',kind,json.dumps(kw)[:2900],flush=True)
    for lev in ['coarse','fine']:
        with np.load(folder/f'bounded-reference-{lev}-mesh-0.npz') as z:
            U0,L0=z['upper'],z['lower']
        with np.load(folder/f'matched-strain-spindle-{lev}-16.npz') as z:P=z['hard_trace']
        na=P.shape[0]//2;rank=P.shape[1]
        if rank!=9 or na%64:raise ValueError('Expected both genuine marked Fourier boundary rings')
        A,B=P[:na],P[na:];C=B-B.mean(axis=0)[None,:]
        uu,ss,vh=np.linalg.svd(C,full_matrices=False);Z=vh[np.sum(ss>1e-11):].T
        if Z.shape!=(9,5) or abs(C@Z).max()>2e-12:raise ArithmeticError('Upper-constant subspace wrong')
        for name in cfg['models']:
            with np.load(folder/name.format(lev)) as z:U,L=z['upper'],z['lower']
            O=np.eye(rank);todo=[];rates=[];eigen=[];coeff=[];errors=[]
            # Keep the material lower rim fixed. The extra upper registration u_old=u+delta
            # pulls fixed material traces back to old coordinates by the inverse angle shift.
            for j in range(64):
                H=np.vstack((A,np.roll(B,j*(na//64),axis=0)))
                R=np.linalg.lstsq(P,H,rcond=None)[0];errors.append(float(np.max(abs(P@R-H))))
                rec,v=restricted(U,L,U0,L0,R,O);rates.append(rec);eigen.append(v);coeff.append(R)
            if max(errors)>3e-12:raise ArithmeticError('A registered upper rotation did not preserve the exact trace space')
            low,v=restricted(U,L,U0,L0,np.eye(rank),Z)
            values=np.asarray(rates);best=int(np.argmin(values[:,:2].max(axis=1)))
            name0=name.format(lev).removesuffix('.npz')
            np.savez_compressed(out/f'upper-rim-spectral-response-{name0}.npz',rates=values,coefficients=coeff,maximizing_vectors=eigen,constant_upper_subspace=Z,constant_upper_vectors=v,constant_upper_rates=low,true_initial_upper=U0,true_initial_lower=L0,true_moving_upper=U,true_moving_lower=L)
            emit('read',layout=lev,model=name0,best_shift=best if best<=32 else best-64,best=rates[best],zero=rates[0],all_upper_registrations_lower_only=low,max_traces_error=max(errors),next_sorted=np.argsort(values[:,:2].max(axis=1))[:6].tolist())
    emit('complete',new_surface_points=0,new_PDE=0,seconds=time.perf_counter()-t0)
if __name__=='__main__':main()
