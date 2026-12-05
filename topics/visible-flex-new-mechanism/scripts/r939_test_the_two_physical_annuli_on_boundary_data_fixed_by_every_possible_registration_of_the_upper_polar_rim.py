"""Restrict actual saved boundary energies to traces unaffected by an arbitrary upper-rim registration."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.linalg import eigh

def ratio(L,U):
    vals,v=eigh(L,U);return float(vals[-1]),v[:,-1]

def compare(U,L,U0,L0,cols):
    I=np.ix_(cols,cols);r,v=ratio(L[I],U0[I]);s,w=ratio(L0[I],U[I])
    return dict(both=max(r,s),forward=r,reverse=s,forward_witness=v,reverse_witness=w)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    rows=[];begin=time.perf_counter()
    def emit(k,data):
        rows.append(dict(kind=k,**data));dump=lambda x:x.tolist() if isinstance(x,np.ndarray) else float(x)
        f=out/'summary.tmp';f.write_text(json.dumps(dict(rows=rows),default=dump,allow_nan=False));f.replace(out/'summary.json')
        print('FREE_UPPER_RIM',k,json.dumps(data,default=dump,allow_nan=False),flush=True)
    for level in cfg['levels']:
        with np.load(folder/f'new-direct-energy-{level}-0.npz') as d:
            U0=d['U'];L0=d['L'];P0=d['base_pressure']
        n=len(P0)//2
        for i in range(1,5):
            with np.load(folder/f'new-direct-energy-{level}-{i}.npz') as d:
                U=d['U'];L=d['L'];P=d['base_pressure']
            if not np.array_equal(P,P0) or P.shape[1]!=9:raise ValueError('Boundary definition changed')
            lower=np.array([0,1,2,3,4]);upper=np.array([0,5,6,7,8])
            for cols,index in ((lower,1),(upper,0),(np.array([0]),1)):
                fixed=P[index*n:(index+1)*n,cols]
                if np.any(fixed!=fixed[:1]):raise ArithmeticError('Unregistered boundary trace is not constant')
            A=compare(U,L,U0,L0,lower);B=compare(U,L,U0,L0,upper);only=compare(U,L,U0,L0,[0])
            mat=[];single=[]
            # A shifted analytic trigonometric nodal vector lies in the original trace span.
            # The original published nodes are binary64 so record the actual residual of the projection.
            for k in range(n):
                Pv=np.r_[P[:n],np.roll(P[n:],k,axis=0)]
                Q=np.linalg.lstsq(P,Pv,rcond=None)[0]
                residual=float(abs(P@Q-Pv).max())
                v=compare(Q.T@U@Q,Q.T@L@Q,U0,L0,np.arange(9))
                single.append([k,v['both'],residual]);mat.append(Q)
            single=np.asarray(single);best=int(np.argmin(single[:,1]))
            emit('actual_boundary_restrictions',dict(level=level,time=i/4,upper_free=A,lower_free=B,both_free_constant=only,
                 sampled_best_upper_shift=single[best],unshifted=single[0],maximum_shifted_trace_residual=single[:,2].max(),
                 fixed_metric_epsilon_if_directed=max(0.,(A['both']**2-1)/(A['both']**2+1)),
                 free_metric_epsilon_if_directed=max(0.,(A['both']-1)/(A['both']+1))))
            path=out/f'phase-free-boundary-{level}-{i}.npz'
            np.savez_compressed(path,U=U,L=L,U0=U0,L0=L0,base=P,upper_free_cols=lower,lower_free_cols=upper,
                upper_free_forward=A['forward_witness'],upper_free_reverse=A['reverse_witness'],all_upper_shifts=single,
                nodal_projections=np.asarray(mat))
    emit('complete',dict(seconds=time.perf_counter()-begin,geometry_reads=0,quadrature_integrals=0,pde_solves=0,
        files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
