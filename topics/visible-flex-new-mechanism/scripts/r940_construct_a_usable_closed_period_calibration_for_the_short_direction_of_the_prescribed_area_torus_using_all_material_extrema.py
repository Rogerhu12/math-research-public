"""A fixed target period, real whole-lattice extrema exchange, and coercive SOCP give a usable calibration."""
from pathlib import Path
import json
import time
import numpy as np
from scipy import sparse
from scipy.ndimage import maximum_filter
import clarabel
import r940_price_closed_representatives_and_dual_period_calibrations_on_the_actual_prescribed_area_torus_before_a_common_metric_continuation as first

LSTAR=6.005
def grid(n,m,a,b):
    return np.stack(np.meshgrid((np.arange(n)+a)/n,(np.arange(m)+b)/m,indexing='ij'),axis=-1).reshape(-1,2)

def solve(metric,k):
    modes=first.cal_modes(k);n,m=119,75;p=grid(n,m,.27,.61);B=first.basis(p,modes,1);W=np.linalg.solve(metric.lower(p),B)
    check=grid(173,103,.63,.19);V=np.linalg.solve(metric.lower(check),first.basis(check,modes,1))
    E=np.arange(n*m).reshape(n,m);ids=E[::3,::3].ravel()
    nv=W.shape[-1];par=np.zeros(nv);par[-1]=LSTAR;logs=[];y=W[:,:,-1]*LSTAR;basis=W[:,:,:-1]
    for it in range(12):
        ww=basis[ids];rhs=np.zeros((len(ids),3));rhs[:,1:]=y[ids]
        mat=np.zeros((len(ids),3,nv));mat[:,0,-1]=-1;mat[:,1:,:-1]=-ww
        # All active six-dimensional spatial Fourier derivative orders are equally represented
        # in the geometric norm; the regularizer is deliberately coercive in the raw potential.
        f=np.linalg.norm(modes,axis=1);reg=np.r_[4e-4*(1+f*f)**2,4e-4*(1+f*f)**2,1e-4,1e-7]
        P=sparse.diags(reg,format='csc');q=np.zeros(nv);q[-1]=1.
        cfg=clarabel.DefaultSettings();cfg.verbose=False;cfg.max_iter=100;cfg.tol_gap_abs=1e-8
        z=clarabel.DefaultSolver(P,q,sparse.csc_matrix(mat.reshape(-1,nv)),rhs.ravel(),
                                   [clarabel.SecondOrderConeT(3) for a in ids],cfg).solve()
        if str(z.status) not in ('Solved','AlmostSolved'):break
        x=np.asarray(z.x);par=np.r_[x[:-1],LSTAR];a=np.linalg.norm(W@par,axis=1).reshape(n,m);b=float(np.linalg.norm(V@par,axis=1).max())
        logs.append([len(ids),float(x[-1]),float(a.max()),b])
        if max(a.max(),b)<LSTAR/(2*np.pi*.9493)-.00012 or a.max()<x[-1]+2e-6:break
        peaks=(a>=maximum_filter(a,size=(5,5),mode='wrap'))&(a>x[-1]+1e-5)
        largest=E.ravel()[np.argsort(a.ravel())[-90:]]
        ids=np.unique(np.r_[ids,E[peaks],largest])
    return modes,par,logs


def main():
    tic=time.monotonic();metric=first.Metric()
    old=np.load(next(Path('old-systole').rglob('actual-periodic-loops-and-dual-calibration-potentials-of-the-fixed-torus-target.npz')))
    p=grid(233,121,.313,.271);L=metric.lower(p);single=np.linalg.inv(L)
    cheap=[float(1/np.linalg.norm(single[:,:,j],axis=1).max()) for j in (0,1)]
    if cheap[1]>2*np.pi*.9493+.01:
        K=first.cal_modes(1);par=np.r_[np.zeros(2*len(K)+1),LSTAR];trial=[];emp=cheap[1]
    else:
        opts=[];trial=[]
        for k in (3,5,7):
            modes,par,rows=solve(metric,k)
            W=np.linalg.solve(L,(first.basis(p,modes,1)@par)[:,:,None])[:,:,0];emp=float(LSTAR/np.linalg.norm(W,axis=1).max())
            opts.append((emp,modes,par));trial.append([k,rows,emp]);print('ACTUAL FIXED-PERIOD CALIBRATION',k,emp,flush=True)
            if emp>2*np.pi*.9493+.002:break
        emp,K,par=max(opts,key=lambda v:v[0])
    out=dict(target_period=LSTAR,elementary=cheap,realized_short_calibration=emp,trials=trial,work_radius=.94906,seconds=time.monotonic()-tic)
    np.savez_compressed('actual-coercive-closed-period-form-and-three-gram-metric.npz',modes=K,short_form=par,polygon_clock=old['loops'][0],w=old['w'][0])
    Path('real-material-period-calibration-enrichment.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
