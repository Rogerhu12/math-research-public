"""Compute scale-normalized scalar Laplace spectra of the actual torus and differentiate smooth spectral clusters in physical space."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import eigh
import geometry as E

CUTOFF=np.array([5.,10.,16.])
class SpectralGrid:
    def __init__(self,n,m):
        self.n,self.m=n,m
        self.x=np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1).reshape(-1,2)
        self.small=E.Basis(self.x,E.NU,E.NV,1)
        self.parent=E.Basis(self.x,81,73,1)
    def shape(self,base,delta):
        return self.parent.jets(base)[:,1:3]+self.small.jets(delta)[:,1:3]
    def load(self,P):
        return (self.small.b[1].T@P[:,0]+self.small.b[2].T@P[:,1]).ravel()

def traces(T,grid,b,need=True):
    n,m=grid.n,grid.m;areaN=n*m
    if min(n,m)<=4*b+1:raise ValueError('quadrature alias for the finite frequency differences')
    G=T@T.swapaxes(-1,-2);A=np.sqrt(np.linalg.det(G));inv=np.linalg.inv(G);C=A[:,None,None]*inv
    def coeff(field):return np.fft.fft2(field.reshape((n,m)+field.shape[1:]),axes=(0,1))/areaN
    k=np.stack(np.meshgrid(np.arange(-b,b+1),np.arange(-b,b+1),indexing='ij'),-1).reshape(-1,2)
    diff=k[:,None,:]-k[None,:,:]
    f=coeff(C)[diff[...,0]%n,diff[...,1]%m];k2=2*np.pi*k
    K=np.einsum('ai,abij,bj->ab',k2,f,k2,optimize=True)
    M=coeff(A)[diff[...,0]%n,diff[...,1]%m]
    sym=lambda a:(a+a.T.conj())*.5
    ev,V=eigh(sym(K),sym(M),subset_by_index=[0,min(len(k)-1,39)],driver='gvx',check_finite=True)
    if abs(ev[0])>1e-9 or ev[1]<=0:raise ArithmeticError('constant and first positive mode')
    ev=ev[1:];V=V[:,1:];area=float(A.mean());s=ev*area/(4*np.pi)
    if s[-1]<=CUTOFF.max()+.01:raise ArithmeticError('omitted Ritz eigenvalues may contribute to the trace')
    q=np.maximum(1-s[:,None]/CUTOFF[None,:],0.)
    trace=(q**4).sum(axis=0);vals=np.log(trace);der=-4*q**3/(CUTOFF[None,:]*trace[None,:])
    out=dict(area=area,lambda_first=ev[:14].tolist(),scaled=s[:14].tolist(),log_traces=vals.tolist(),next_scaled=float(s[-1]))
    if not need:return out,None
    def spatial(c):
        a=np.zeros((n,m,c.shape[1]),dtype=complex)
        a[k[:,0]%n,k[:,1]%m,:]=c
        return (np.fft.ifft2(a,axes=(0,1))*areaN).reshape(areaN,-1)
    active=np.flatnonzero(q.max(axis=1)>0);lam=ev[active];columns=V[:,active];der=der[active]
    psi=spatial(columns);D=np.stack([spatial(1j*k2[:,a,None]*columns) for a in range(2)],axis=1)
    contra=np.einsum('pij,pja->pia',inv,D)
    en=np.einsum('pia,pia->pa',D.conj(),contra).real
    stress=(en-lam[None,:]*abs(psi)**2)[:,None,None,:]*inv[:,:,:,None]*.5
    stress-=np.einsum('pia,pja->pija',contra.conj(),contra).real
    # delta(lambda*A) = A*delta(lambda) + lambda*delta(area); the zero mode has been omitted.
    stress=area*stress+.5*inv[:,:,:,None]*lam[None,None,None,:]
    stress=A[:,None,None,None]*stress/(4*np.pi)
    weighted=np.einsum('pija,ah->phij',stress,der,optimize=True)
    forces=(2/areaN)*np.einsum('phij,pjd->phid',weighted,T,optimize=True)
    rows=np.stack([grid.load(forces[:,i]) for i in range(len(CUTOFF))])
    return out,rows

def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    import physical_periods as phys
    E.NU,E.NV,E.NK=16,20,13;E.NCTRL=320;E.NW,E.NR=960,640;E.K=1600;E.NTOTAL=21760;E.Raw=phys.BudgetRaw
    saved=np.load(src/'refined-spatiotemporal-complete-torus.npz')
    C=saved['controls'];h=saved['common_controls']
    old=np.fromfile(src/'world-time-spline-sites.bin','<f8').reshape(65,81,73,3)
    def fields(t):return E.knot_time(old,t),(E.hats(t)@C)[:E.NW].reshape(E.NU,E.NV,3)
    t=np.linspace(0,1,13);coarse=SpectralGrid(71,77);data=[];loads=[]
    for i,v in enumerate(t):
        base,delta=fields(v);T=coarse.shape(base,delta);y,load=traces(T,coarse,6)
        data.append(y);loads.append(load)
    val=np.array([r['log_traces'] for r in data]);hi=val.argmax(0);lo=val.argmin(0)
    critical=sorted(set(hi.tolist()+lo.tolist()+[0,6,12]));fine=[]
    for n,m,b in [(111,117,9),(151,157,12)]:
        grid=SpectralGrid(n,m);res={}
        for i in critical:
            res[str(i)]=traces(grid.shape(*fields(t[i])),grid,b,False)[0]
        fine.append(dict(n=n,m=m,b=b,values=res))
    rng=np.random.default_rng(68813);tests=[];ref=5
    base,delta=fields(t[ref]);T=coarse.shape(base,delta)
    for a in range(2):
        d=rng.normal(size=delta.shape);d/=np.linalg.norm(d)
        pred=loads[ref]@d.ravel();errors=[]
        for step in (1e-4,1e-5):
            values=[np.array(traces(coarse.shape(base,delta+sg*step*d),coarse,6,False)[0]['log_traces']) for sg in (-1,1)]
            errors.append(float(np.max(abs((values[1]-values[0])/(2*step)-pred))))
        if min(errors)>2e-6:raise ArithmeticError(f'world trace derivative {errors}')
        tests.append(errors)
    # Jointly attainable first-order cancellation among all three spectral ranges.
    J=[]
    for j in range(val.shape[1]):
        a,b=hi[j],lo[j]
        J.append((E.hats(t[a])[:,None]*loads[a][j]-E.hats(t[b])[:,None]*loads[b][j]).ravel())
    J=np.array(J);span=val.ptp(0) if int(np.__version__.split('.')[0])<2 else np.ptp(val,axis=0)
    gram=J@J.T;d=(-J.T@np.linalg.solve(gram+1e-9*np.trace(gram)*np.eye(3),span)).reshape(E.NK,E.NU,E.NV,3)
    d*=min(1.,.01/max(1e-14,np.max(abs(d))))
    # Preserve the computed spectrum and derivative even if a later held-world evaluation fails.
    provisional=dict(cutoff=CUTOFF.tolist(),coarse=data,higher=fine,derivative=tests,span=span.tolist())
    (out/'computed-cluster-derivatives-before-full-world-trials.json').write_text(json.dumps(provisional))
    test=[];world=E.World(src)
    verification=(np.linspace(0,1,25),E.grid(33,41,.313),E.grid(83,91,.291),E.grid(47,55,.273))
    parent=phys.BudgetBatch(world,C,h,*verification)
    for a in (.25,.5,1.):
        v=[]
        for i,tt in enumerate(t):
            base,delta=fields(tt);delta=delta+a*np.einsum('k,kijd->ijd',E.hats(tt),d)
            v.append(traces(coarse.shape(base,delta),coarse,6,False)[0]['log_traces'])
        cc=C.copy();cc[:,:E.NW]+=a*d.reshape(E.NK,E.NW)
        physical=phys.BudgetBatch(world,cc,h,*verification);st=physical.info
        gate=(st['log']<=parent.info['log'] and st['rms']<=parent.info['rms'] and st['focal']<.9996 and
              st['ball']>=-1e-8 and st['D1']-physical.cap>.077 and min(st['macro_cap'])>.301 and
              np.all(physical.band<=parent.band+3e-6))
        actual=np.ptp(v,axis=0)
        test.append(dict(step=a,actual_ranges=actual.tolist(),geometry_and_full_log=st,
                         all_gates=bool(gate and np.all(actual<span))))
    report=dict(cutoff=CUTOFF.tolist(),coarse=data,hi=hi.tolist(),lo=lo.tolist(),higher=fine,derivative=tests,
                physical_rank_singular=np.linalg.svd(J,compute_uv=False).tolist(),nominal_ranges=span.tolist(),
                directional=J@d.ravel(),actual_world_trials=test)
    report['directional']=report['directional'].tolist()
    report['unchanged_parent']=parent.info
    (out/'whole-physical-laplace-spectrum-and-real-shape-trials.json').write_text(json.dumps(report,indent=1))
    np.savez_compressed(out/'three-low-spectrum-physical-control-loads.npz',times=t,jacobian=np.stack(loads),trial=d)
    print('actual physical torus scale-normalized scalar spectra',dict(ranges=report['nominal_ranges'],higher=[{k:v['log_traces'] for k,v in a['values'].items()} for a in fine],fd=tests,trial=test),flush=True)
if __name__=='__main__':main()
