"""A free periodic scalar acts on the saved target metric. All 48 world shapes remain factual."""
import json
import time
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r940_repair_a_frozen_torus_metric_by_its_true_conformal_laplacian_and_every_returned_physical_gram_component as old

R=.948
KMAX=1/R**2
SAFE=.94*KMAX


def jet_at(knots,xy,fields):
    # Tangent and second derivatives use the very same normalized degree-five function.
    basis=old.BSpline.basis_element(np.arange(7.),extrapolate=False)
    def part(x,n):
        v=x*n;j=np.floor(v).astype(int)[:,None]+np.arange(-2,4);a=v[:,None]-j+3
        return j%n,[np.nan_to_num(basis(a,nu=d),nan=0.)*n**d for d in range(3)]
    ia,a=part(xy[:,0],knots[0]);ib,b=part(xy[:,1],knots[1])
    ids=(ia[:,:,None]*knots[1]+ib[:,None,:]).reshape(len(xy),36)
    def prod(v,w):return (v[:,:,None]*w[:,None,:]).reshape(len(xy),36)
    B0=prod(a[0],b[0])
    L=sum(t.reshape(-1,1)*v for t,v in zip(fields,
        [prod(a[2],b[0]),2*prod(a[1],b[1]),prod(a[0],b[2]),prod(a[1],b[0]),prod(a[0],b[1])]))
    rows=np.repeat(np.arange(len(xy)),36);sz=(len(xy),np.prod(knots))
    return [sparse.coo_matrix((v.ravel(),(rows,ids.ravel())),shape=sz).tocsr() for v in (B0,L)]


class Grid:
    def __init__(self,c,shape,shift):
        n,m=shape
        self.shape=tuple(shape);self.shift=tuple(shift)
        a,b=np.meshgrid((np.arange(n)+shift[0])/n,(np.arange(m)+shift[1])/m,indexing='ij')
        self.x=np.stack([a,b],axis=-1).reshape(-1,2)
        self.G=old.geometry(c,n,m,shift);self.K=self.G['K'].ravel()
        self.area=self.G['area'].ravel()
        self.fields=[self.G[k].ravel() for k in ('g11','g12','g22','drift1','drift2')]
        self.rows=set()
    def matrix(self,knots,idx):
        return jet_at(knots,self.x[idx], [v[idx] for v in self.fields])
    def values(self,c):
        shape=c.shape
        p,L=old.data(self.G,shape,c[None],self.shift)
        p=p.ravel();d=self.K-L.ravel();k=d*np.exp(-2*p)
        return p,d,k
    def add(self,ids):
        self.rows.update(int(i) for i in ids)
    def extreme(self,resid,c,quota):
        n,m=self.shape
        bad=resid>2.e-6
        if not bad.any():return 0
        # One worst violation per material control cell before adding remaining peaks.
        ix=np.flatnonzero(bad);order=ix[np.argsort(resid[ix])[::-1]]
        tiles=((self.x[order]*c).astype(int)%c)
        labels=tiles[:,0]*c[1]+tiles[:,1]
        _,ii=np.unique(labels,return_index=True)
        picked=order[np.sort(ii)[:quota]]
        previous=len(self.rows);self.add(picked)
        return len(self.rows)-previous


def solve(c,W,shape,initial=None):
    start=time.monotonic();ng,mg=shape;N=ng*mg
    sites=Grid(c,(96,32),(0.,0.));vals=old.world_spectrum(W,sites.G)
    lo=vals.min(axis=(0,3)).ravel();hi=vals.max(axis=(0,3)).ravel()
    target_area=np.sqrt(np.min(np.mean(np.linalg.norm(np.cross(W[:,:,:,1,:],W[:,:,:,2,:]),axis=-1),axis=(1,2)))*
        np.max(np.mean(np.linalg.norm(np.cross(W[:,:,:,1,:],W[:,:,:,2,:]),axis=-1),axis=(1,2))))
    U,L=sites.matrix(shape,np.arange(len(lo)))
    B=lambda X,y:sparse.hstack([X,np.asarray(y).reshape(-1,1)],format='csr')
    fixed=[B(-2*U,-np.ones(len(lo))),B(2*U,-np.ones(len(lo)))]
    bounds=[-hi,lo]
    # Electronic source target area is free; the working gauge follows the returned shapes.
    area=sites.area;u0=.5*np.log(target_area/np.mean(area));area=area/area.sum()
    ar=sparse.csr_matrix((area@U)[None])
    fixed.extend((B(ar,[0.]),B(-ar,[0.])));bounds.extend((np.array([u0+.0015]),np.array([-u0+.0015])))
    # The budget is linear in u on a fixed measurable reference region.
    a=sites.area*(sites.K>0)/len(lo)
    arow=sparse.csr_matrix((a@L)[None])
    fixed.append(B(arow,[0.]));bounds.append(np.array([a@sites.K-4*np.pi-.35]))
    # Constrain the control net itself to keep the scalar gauge small everywhere.
    fixed += [B(sparse.eye(N),np.zeros(N)),B(-sparse.eye(N),np.zeros(N))]
    bounds += [np.full(N,.12),np.full(N,.12)]
    base=Grid(c,(ng,mg),(0.,0.));base.add(range(ng*mg))
    ex=[base,Grid(c,(2*ng+5,2*mg+3),(.29,.71)),Grid(c,(3*ng+7,3*mg+5),(.83,.17))]
    for d in ex[1:]:
        # Start from extrema of the true parent field, including subcell peaks.
        order=np.argsort(abs(d.K));d.add(order[-max(160,N//12):])
    if initial is not None:
        # Fee-free warm exchange: import actual worst material regions, never a new world sample.
        for gg in ex:
            _,v,k=gg.values(initial)
            gg.add(np.argsort(abs(k))[-250:])
    I=sparse.eye(N,format='csc')
    i1=np.arange(ng*mg).reshape(ng,mg)
    def diff(axis):
        j=np.roll(i1,-1,axis=axis).ravel();k=np.roll(i1,1,axis=axis).ravel()
        return sparse.coo_matrix((np.tile([1.,-2.,1.],N),
            (np.repeat(np.arange(N),3),np.stack([k,i1.ravel(),j],axis=1).ravel())),shape=(N,N)).tocsc()
    Dx,Dy=diff(0),diff(1)
    # Strict convexity picks a bounded, spatially smooth member of the minimax face.
    P=sparse.block_diag([(.10*I+11*(Dx.T@Dx+Dy.T@Dy))/N,sparse.csr_matrix([[1.e-7]])],format='csc')
    q=np.r_[np.zeros(N),1.]
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=80
    opt.tol_gap_abs=3.e-8;opt.tol_gap_rel=3.e-8;opt.tol_feas=2.e-9
    hist=[];best=None;best_merit=np.inf
    for it in range(13):
        blocks=list(fixed);b=list(bounds)
        for g in ex:
            ind=np.array(sorted(g.rows));u,lap=g.matrix(shape,ind)
            for sg in (1.,-1.):
                block=(-sg*lap-2*SAFE*u).tocsr();val=SAFE-sg*g.K[ind]
                scales=np.maximum(np.asarray(abs(block).max(axis=1).toarray()).ravel(),1.)
                blocks.append(B(sparse.diags(1/scales)@block,np.zeros(len(ind))))
                b.append(val/scales)
        M=sparse.vstack(blocks,format='csc');rhs=np.concatenate(b)
        solver=clarabel.DefaultSolver(P,q,M,rhs,[clarabel.NonnegativeConeT(len(rhs))],opt)
        z=solver.solve();entry=dict(index=it,status=str(z.status),vars=N+1,rows=len(rhs),iterations=int(z.iterations))
        if str(z.status) not in ('Solved','AlmostSolved'):
            hist.append(entry);break
        v=np.array(z.x[:-1]).reshape(shape)
        spec=vals-2*(U@v.ravel()).reshape(1,96,32,1)
        stats=[];num=0
        for g in ex:
            u,k,res=g.values(v)
            excess=abs(k)-SAFE*(1+2*u)
            extra=g.extreme(excess,np.array(shape),max(350,N//5)) if g is not base else 0;num+=extra
            stats.append(dict(shape=g.shape,added=extra,linear_excess=float(excess.max()),
                max_k=float(abs(res).max()),total_positive=float(np.mean(g.area*np.maximum(k,0)))))
        entry.update(raw_log=float(z.x[-1]),log=float(abs(spec).max()),rms=float(np.sqrt(np.mean(spec**2))),
            relative=float(abs(np.expm1(spec)).max()),remaining_max=max(d['linear_excess'] for d in stats),grids=stats)
        hist.append(entry)
        score=entry['log']+max(0.,entry['remaining_max'])
        if score<best_merit:
            best=v.copy();best_merit=score
            np.savez_compressed('full-free-curvature-target-checkpoint.npz',base=c,controls=best,knots=shape)
        print('EXCHANGE',shape,it,str(z.status),entry['log'],num,entry['remaining_max'],flush=True)
        if not num:break
    if best is None:return None,dict(knots=shape,history=hist)
    val=vals-2*(U@best.ravel()).reshape(1,96,32,1)
    audit=[]
    for n,m,shift in ((397,199,(.716,.603)),(557,283,(.287,.389))):
        g=Grid(c,(n,m),shift);u,d,k=g.values(best)
        audit.append(dict(shape=g.shape,min_K=float(k.min()),max_K=float(k.max()),positive=float(np.mean(g.area*np.maximum(d,0))),
            negative=float(np.mean(g.area*np.maximum(-d,0))),area=float(np.mean(g.area*np.exp(2*u))),max_u=float(np.max(np.abs(u)))))
    out=dict(knots=shape,history=hist,held=audit,fixed_worlds=48,relative=float(abs(np.expm1(val)).max()),log=float(abs(val).max()),
             rms=float(np.sqrt(np.mean(val**2))),old_log=float(abs(vals).max()),old_relative=float(abs(np.expm1(vals)).max()),seconds=time.monotonic()-start)
    return best,out


def main():
    path=next(Path('saved-frozen').rglob('complete-torus-directional-contraction-with-both-initial-and-terminal-shapes-free.npz'))
    inp=np.load(path);c=inp['common_log_cholesky'];W=inp['six']
    prev=np.load(next(Path('saved-scalar').rglob('conformal-scalar-and-complete-frozen-base-on-the-actual-six-exchange-torus.npz')))['controls']
    results=[]
    for shape in ((85,45),(129,67)):
        v,ans=solve(c,W,shape,prev);results.append(ans)
        Path('full-free-curvature-target-and-physical-tensor.json').write_text(json.dumps(results))
        if v is not None:
            prev=v;np.savez_compressed('full-free-conformal-target-for-all-actual-six-exchange-worlds.npz',base=c,controls=v,knots=shape)
            if all(max(abs(s['min_K']),abs(s['max_K']))<KMAX and s['positive']>4*np.pi for s in ans['held']):break
    print('RESULT '+json.dumps(dict(history=results),separators=(',',':')),flush=True)
if __name__=='__main__':main()
