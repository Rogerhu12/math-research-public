"""Calibrate a marked intrinsic distance on the initial physical annulus; the later reflected hard labels are prescribed."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy import sparse
import r939_close_the_five_physical_bridge_areas_in_two_actual_curvature_budgets_and_register_the_accepted_surfaces_by_full_positive_area_coordinates as prior
old=prior.old;model=prior.prior;PER=2*np.pi

class Basis:
    def __init__(self,rad,modes):
        self.rad=np.array(rad);self.modes=modes;knots=np.r_[np.zeros(6),rad,np.ones(6)]
        self.b=BSpline(knots,np.eye(len(knots)-6),5)
    def table(self,x,u,der=0):
        m=2*np.arange(self.modes);cs=np.cos(u[:,None]*m);si=np.sin(u[:,None]*m)
        value=(self.b(x)[:,:,None]*cs[:,None,:]).reshape(len(x),-1)
        if not der:return value
        dx=(self.b(x,nu=1)[:,:,None]*cs[:,None,:]).reshape(len(x),-1)
        du=(self.b(x)[:,:,None]*(-m*si)[:,None,:]).reshape(len(x),-1)
        return value,np.stack((dx,du),axis=1)

def metric(body,x,u):
    frames=[]
    for k in range(0,len(x),1100):frames.append(body.eval(x[k:k+1100],u[k:k+1100])['frame'])
    F=np.concatenate(frames);return F@F.transpose(0,2,1)

def grid(nr,nu,phase):
    # The initial two reflections reduce the full annular scalar to one closed quadrant.
    corner=np.r_[0,.0002,.00055,.001,.0021,.0035,.005,.007,.009,.011,.014,.019,.026,.041,.065,.10]
    x=np.unique(np.r_[corner,1-corner,(np.arange(nr)+phase)/nr])
    u=np.unique(np.r_[0.,np.pi/2,(np.arange(nu)+phase)*np.pi/(2*nu)])
    x,u=np.meshgrid(x,u,indexing='ij');return x.ravel(),u.ravel()

def solution(B,data,src,dest,depth):
    x,u,I=data
    rhs=B.table(np.array([1.]),np.array([dest]))[0]-B.table(np.array([0.]),np.array([src]))[0]
    _,J=B.table(x,u,1);T=np.linalg.solve(np.linalg.cholesky(I),J)
    mats=[];tol=[];dirs=PER*np.arange(12)/12
    for a in dirs:
        M=np.cos(a)*T[:,0]+np.sin(a)*T[:,1];mats.append(sparse.csr_matrix(M));tol.append(np.ones(len(M)))
    b0=B.table(np.array([0.]),np.array([src]));sig=[]
    for it in range(depth):
        sol=linprog(-rhs,A_ub=sparse.vstack(mats,format='csr'),b_ub=np.concatenate(tol),A_eq=b0,b_eq=[0.],
                    bounds=[(-18.,18.)]*len(rhs),method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        val=np.einsum('nij,j->ni',T,sol.x);size=np.linalg.norm(val,axis=1)
        sig.append(dict(upper_work_program=-sol.fun,work_lipschitz=size.max(),violations=int(np.sum(size>1.000015))))
        ids=np.flatnonzero(size>1.000015)
        if not len(ids):break
        Q=np.einsum('ni,nij->nj',val[ids]/size[ids,None],T[ids]);mats.append(sparse.csr_matrix(Q));tol.append(np.ones(len(Q)))
    return sol.x,rhs@sol.x,sig

def measure(B,c,data):
    x,u,I=data;norms=[];inv=np.linalg.inv(np.linalg.cholesky(I))
    for k in range(0,len(x),1300):
        a=slice(k,k+1300);_,J=B.table(x[a],u[a],1);d=(J@c)
        norms.append(np.linalg.norm(np.einsum('nij,nj->ni',inv[a],d),axis=1))
    L=np.concatenate(norms);j=L.argmax();return L,dict(max=float(L[j]),site=[x[j],u[j]],q99=np.quantile(L,.99))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    o=cfg['mirror_calibration'];op=dict(cfg['outer'],**cfg['transport']);started=time.perf_counter();book={'rows':[]}
    def emit(k,row):
        book['rows'].append(dict(kind=k,**row));raw=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(raw);(out/'summary.tmp').replace(out/'summary.json')
        print('MIRROR_CALIBRATION',k,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    w,body,_,_=model.restore(folder,0,cfg,op)
    with np.load(folder/'area-equation-0.npz') as m:w.delta=m['shape']
    cost=old.compare.mirrors(w,24);upper=float(cost[0]['length']);emit('paths',dict(mirrors=cost,difference=cost[1]['length']-upper))
    data=[]
    for name,gr in enumerate(o['layouts']):
        x,u=grid(*gr);I=metric(body,x,u);data.append((x,u,I))
        np.savez_compressed(out/f'initial-annular-metric-{name}.npz',x=x,u=u,I=I)
    for i,mode in enumerate(o['basis']):
        B=Basis(mode[0],mode[1]);fine=data[1];oldrows=[]
        for it in range(o['spatial_exchanges']):
            if not oldrows:work=data[0]
            else:
                idx=np.unique(np.concatenate(oldrows))
                work=tuple(np.concatenate((q,p[idx])) for q,p in zip(data[0],data[1]))
            c,gap,hist=solution(B,work,np.pi/2,np.pi/2,o['direction_exchanges'])
            diagnostics=[];cloud=None
            for l,d in enumerate(data):
                norms,meta=measure(B,c,d);meta.update(layout=l,trace_difference=gap,distance_if_global=gap/meta['max'])
                diagnostics.append(meta)
                if l==1:cloud=norms
            mx=max(g['max'] for g in diagnostics);lower=gap/mx;ratio=lower/upper
            eps=(ratio**2-1)/(ratio**2+1)
            cutoff=gap/(upper*np.sqrt((1+1e-6)/(1-1e-6)))
            emitted=dict(basis=i,exchange=it,trace_difference=gap,checked_max=mx,actual_upper_path=upper,ratio_if_global=ratio,
                      epsilon_if_global=eps,permitted_global_lipschitz_for_one_ppm=cutoff,work=hist,diagnostics=diagnostics)
            emit('calibrated_distance',emitted)
            np.savez_compressed(out/f'weak-potential-{i}-{it}.npz',rad=B.rad,modes=B.modes,c=c,source_angle=np.pi/2,
                                destination_angle=np.pi/2,trace_difference=gap,held_norm=cloud,work_x=work[0],work_u=work[1])
            priority=np.argsort(-cloud);keys=set();ids=[]
            for j in priority:
                key0=(round(fine[0][j]*180),round(fine[1][j]*105))
                if key0 in keys:continue
                keys.add(key0);ids.append(j)
                if len(ids)>=o['new_sites']:break
            oldrows.append(np.asarray(ids))
    emit('complete',dict(seconds=time.perf_counter()-started,files=[dict(name=p.name,bytes=p.stat().st_size,
           sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':main()
