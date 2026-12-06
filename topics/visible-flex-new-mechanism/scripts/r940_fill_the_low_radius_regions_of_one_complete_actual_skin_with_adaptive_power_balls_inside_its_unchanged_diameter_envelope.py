"""Add weighted sites at observed active means. Keep every free input ball inside the same initial hard convex envelope."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import pdist,cdist
from scipy.sparse.csgraph import dijkstra
from skimage.measure import marching_cubes
import whole,plate
R=whole.R;S=whole.S
def norm(x):return np.linalg.norm(x,axis=-1)
def dot(x,y):return np.einsum('...i,...i->...',x,y)
class PowerSkin:
    def __init__(self,A,w):
        self.A=A;self.w=w
        self.q=dot(A,A)-2*(w*w-R*R)
        b=np.sqrt(np.maximum(0.,2*(w.max()**2-w*w)))
        self.tree=cKDTree(np.column_stack((A,b)))
    def nearest(self,x):
        return self.tree.query(np.column_stack((x,np.zeros(len(x)))))[1]
    def evaluate(self,X,nit,initial=None):
        if initial is None:
            ix=self.nearest(X);a=self.A[ix].copy();val=self.q[ix].copy()
        else:a,val=[v.copy() for v in initial]
        for it in range(nit+1):
            v=2*X-a;ii=self.nearest(v);direction=self.A[ii]-a
            lift=self.q[ii]-val;gap=np.maximum(0.,dot(v,direction)-.5*lift)
            if it==nit:break
            step=np.clip(gap/np.maximum(1.e-22,dot(direction,direction)),0.,1.)
            a+=step[:,None]*direction;val+=step*lift
        effective=val-dot(a,a);F=dot(X-a,X-a)+.5*effective-R*R
        return F,gap,a,val,effective
class Guard:
    def __init__(self,seed):
        self.P=seed['hard_positions'];self.N=seed['hard_normals']
        q,v=plate.lower(96,28);self.hard=np.vstack((self.P-R*self.N,q-R*v))
        self.b=cKDTree(self.P+R*self.N);self.hardtree=cKDTree(self.hard)
        self.hull=ConvexHull(seed['true_centers'])
        self.eq=self.hull.equations
    def walls(self,x):
        d,idx=self.b.query(x);bv=self.b.data[idx]
        rel=x-np.array([0.,plate.DY,0.]);rho=np.maximum(norm(rel[:,:2]),1.e-15)
        u=rel/np.maximum(norm(rel),1.e-15)[:,None];high=rel[:,2]>0
        u[high,:2]=rel[high,:2]/rho[high,None];u[high,2]=0.
        bl=np.array([0.,plate.DY,0.])+(S+R)*u;ld=norm(x-bl);low=ld<d
        bv[low]=bl[low];d[low]=ld[low];return d,bv
    def hullrow(self,x):
        ds=[];ns=[]
        for lo in range(0,len(x),250):
            v=x[lo:lo+250]@self.eq[:,:3].T+self.eq[:,3];i=np.argmax(v,axis=1)
            ds.append(-v[np.arange(len(v)),i]);ns.append(self.eq[i,:3])
        return np.concatenate(ds),np.concatenate(ns)
    def repair(self,c,clear):
        x=c.copy()
        for _ in range(12):
            d,b=self.walls(x);dz=np.maximum(2*R+clear-d,0.)
            x+=(x-b)/np.maximum(d,1.e-10)[:,None]*dz[:,None]
            h,n=self.hullrow(x);x+=np.minimum(0.,h-.0002)[:,None]*n
        d,_=self.walls(x);h,_=self.hullrow(x)
        return x[(d>=2*R+clear*.95)&(h>=-.00001)]
    def heights(self,A,cap):
        db,_=self.walls(A);dh,_=self.hullrow(A);ds=self.hardtree.query(A)[0]
        # The earlier free sites already cleared the hard centers. Keep true hard samples exact.
        upper=np.minimum.reduce((np.sqrt(np.maximum(R*R,db*db/2-R*R)),R+np.maximum(0.,dh),
             R+.69*ds,np.full(len(A),R+cap)))
        upper[ds<1.e-7]=R
        # Largest .69-Lipschitz minorant: one metric infimum over the supplied list of upper bounds.
        prices=upper.copy()
        for k in range(0,len(A),200):
            D=cdist(A[k:k+200],A)
            prices[k:k+len(D)]=(upper[None,:]+.69*D).min(axis=1)
        gap=db*db-2*prices*prices-2*R*R
        err=np.maximum(0.,-gap[ds>1.e-7]);assert err.max(initial=0.)<.0002
        return prices,dict(power_cap=float(prices.max()-R),n_larger=int(np.sum(prices>R+.00001)),
          minimum_finite_opposite=float(gap.min()),min_free_hull_room=float(np.min(dh[ds>1.e-7]+R-prices[ds>1.e-7])))
def zero(A,w,origin,step,dims):
    skin=PowerSkin(A,w);grid=origin+step*np.indices(dims).reshape(3,-1).T
    val=np.zeros(len(grid));dg=np.zeros(len(grid))
    for j in range(0,len(grid),10000):
        x=grid[j:j+10000];F,G,a,v,_=skin.evaluate(x,30);sel=abs(F-.5*G)<.55+.5*G
        if sel.any():F[sel],G[sel],*_=skin.evaluate(x[sel],96,(a[sel],v[sel]))
        val[j:j+len(x)]=F-.5*G;dg[j:j+len(x)]=G
    X,faces,_,_=marching_cubes(val.reshape(dims),0.,spacing=(step,)*3);X=X+origin
    for _ in range(3):
        F,G,a,v,_=skin.evaluate(X,150);dif=X-a
        X-=((F-.5*G)/(2*np.maximum(1.e-10,dot(dif,dif))))[:,None]*dif
    F,G,a,v,var=skin.evaluate(X,260);rr=norm(X-a);N=(X-a)/np.maximum(1.e-15,rr)[:,None]
    return dict(X=X,faces=faces,N=N,active_mean=a,local_radius=rr,duality_gap=G,effective_variance=var,
      zero_residual=F,geometry_grid=val.reshape(dims).astype('f'),grid_gap=dg.reshape(dims).astype('f'))
def run(path,mode,out):
    src=np.load(path);guard=Guard(src);out=Path(out);out.mkdir(parents=True,exist_ok=True)
    A=src['true_centers'].copy();X=src['X'];rr=src['local_radius'];a=X-src['N']*rr[:,None]
    origin=src['origin'];step=float(src['step']);dims=src['geometry_grid'].shape;records=[]
    for stage in range(3):
        bad=np.flatnonzero(rr<1.013)
        if not len(bad):break
        # Choose at most one mean per small spatial cell, prioritizing the smallest attained normal radius.
        bad=bad[np.argsort(rr[bad])];key=np.round(a[bad]/(.085/(1+.3*stage))).astype(int)
        _,ii=np.unique(key,axis=0,return_index=True);choose=bad[ii];raw=a[choose];extra=[]
        for clear in (.018,.065,.14):
            repair=guard.repair(raw,clear)
            if len(repair):extra.append(repair)
        new=np.vstack([A,guard.hard]+extra)
        ix=np.unique(np.round(new,10),axis=0,return_index=True)[1];A=new[np.sort(ix)]
        cap=(.24,.63)[mode];w,meta=guard.heights(A,cap)
        fields=zero(A,w,origin,step,dims)
        X,rr,a=fields['X'],fields['local_radius'],fields['active_mean']
        g,top=whole.graph(X,fields['faces']);tree=cKDTree(X);P=guard.P;weak=np.argmin(P[:,2])
        dist=dijkstra(g,directed=False,indices=tree.query(P[weak])[1])
        Q=np.array([[0.,plate.DY+S,0.],[0.,plate.DY,-S]])
        contact=tree.query(Q)[1];lp=[float(dist[i]) if np.isfinite(dist[i]) else None for i in contact]
        order=np.argsort(rr)[:20];dg=fields['duality_gap']
        rec=dict(stage=stage,mode=mode,n_input=len(A),chosen=len(choose),new_proposals=sum(map(len,extra)),
           marks=meta,topology=top,radii=np.quantile(rr,[0.,.001,.01,.05,.5]).tolist(),path=lp,
           peak_gap=float(dg.max()),worst_means=a[order].tolist(),worst_surface=X[order].tolist())
        records.append(rec);fields.update(true_centers=A,weights=w,weak_path=dist,hard=guard.hard,
                                            origin=origin,step=step)
        np.savez_compressed(out/f'whole-weighted-closed-skin-{stage}.npz',**fields)
        (out/'weighted-iterations.json').write_text(json.dumps(records,separators=(',',':')))
        print('WEIGHTED_ACTIVE_SKIN',json.dumps({k:v for k,v in rec.items() if not k.startswith('worst')},
                                                separators=(',',':')),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
