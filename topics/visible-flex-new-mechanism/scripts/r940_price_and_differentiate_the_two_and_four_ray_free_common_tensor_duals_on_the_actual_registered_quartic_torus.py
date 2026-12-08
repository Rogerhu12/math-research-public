"""Free common SPD stress on the actual marked torus, using the two rays or crossing projector chords theorem."""
import itertools
import numpy as np
from scipy.optimize import linprog

def projection(v):
    x,y=np.moveaxis(v,-1,0)
    return np.stack([x*x,2*x*y,y*y],axis=-1)

def sym(g):
    return np.stack([g[...,0,0],g[...,0,1],g[...,1,1]],axis=-1)

class Chords:
    def __init__(self,m=16):
        a=np.pi*np.arange(m)/m
        self.v=np.stack([np.cos(a),np.sin(a)],axis=1)
        xy=np.stack([np.cos(2*a),np.sin(2*a)],axis=1);D=list(itertools.combinations(range(m),4))
        idx=np.array(D,dtype=int);a,b,c,d=idx.T
        x,y=xy[c]-xy[a],xy[d]-xy[b]
        w=np.linalg.solve(np.stack([x,-y],axis=-1),(xy[b]-xy[a])[...,None])[...,0]
        assert np.all((w>0)&(w<1))
        pairs=np.vstack([np.c_[a,c,b,d],np.c_[b,d,a,c]])
        weight=np.vstack([np.c_[1-w[:,0],w[:,0],1-w[:,1],w[:,1]],np.c_[1-w[:,1],w[:,1],1-w[:,0],w[:,0]]])
        self.ix=np.vstack([np.repeat(np.arange(m)[:,None],4,axis=1),pairs]);self.w=np.vstack([np.tile([1.,0.,1.,0.],(m,1)),weight])
        assert np.abs((projection(self.v[self.ix])*self.w[:,:,None]*np.array([1,1,-1,-1])[None,:,None]).sum(1)).max()<2e-14

    def evaluate(self,G,Q=None):
        # Q stays fixed along a variation and improves angular resolution.
        nt,n=G.shape[:2]
        if Q is None:Q=np.linalg.inv(np.linalg.cholesky(G.mean(0)))
        v=np.einsum('pji,kj->pki',Q,self.v)
        X=np.einsum('tpi,pdi->tpd',sym(G),projection(v));hi=np.argmax(X,axis=0);lo=np.argmin(X,axis=0)
        H=np.max(X,axis=0);L=np.min(X,axis=0);best=np.zeros(n);code=np.zeros(n,int)
        for start in range(0,n,128):
            sl=slice(start,min(start+128,n));h,l=H[sl],L[sl]
            high=h[:,self.ix[:,0]]*self.w[None,:,0]+h[:,self.ix[:,1]]*self.w[None,:,1]
            low=l[:,self.ix[:,2]]*self.w[None,:,2]+l[:,self.ix[:,3]]*self.w[None,:,3]
            ratio=high/low;key=np.argmax(ratio,axis=1);code[sl]=key;best[sl]=ratio[np.arange(len(h)),key]
        ii=self.ix[code];ranges=np.arange(n)[:,None];st=np.c_[hi[ranges,ii[:,:2]],lo[ranges,ii[:,2:]]]
        return best,st,v[ranges,ii],self.w[code],Q

def continuous_at_site(mat):
    """A finite-time true directional optimum bracket, with an explicit upper matrix."""
    m=12;theta=np.arange(m)*np.pi/m;v=np.stack([np.cos(theta),np.sin(theta)],axis=1)
    nmat=len(mat);mine=np.linalg.eigvalsh(mat)[:,0].min()
    for it in range(36):
        d=projection(v);vals=sym(mat)@d.T;upper=vals.max(0);lower=vals.min(0)
        A=np.vstack([np.c_[-d,np.zeros(len(d))],np.c_[d,-lower]])
        b=np.r_[-upper,np.zeros(len(d))]
        lp=linprog([0,0,0,1],A_ub=A,b_ub=b,bounds=[(None,None)]*3+[(1.,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        a,b0,c,R=lp.x;Y=np.array([[a,b0],[b0,c]])
        e,V=np.linalg.eigh(mat-Y);f,U=np.linalg.eigh(Y-R*mat)
        i=np.argmax(e[:,1]);j=np.argmax(f[:,1]);dh=max(0.,e[i,1]);dl=max(0.,f[j,1])
        Rhi=R+(dh+dl+1e-11)/mine
        if Rhi-R<3e-7*(1+R):break
        v=np.vstack([v,V[i,:,1],U[j,:,1]])
    # Enlarging Y by dh I gives a valid common majorant. Rhi covers its low side.
    Y+=np.eye(2)*(dh+1e-12)
    assert np.linalg.eigvalsh(Y-mat).min()>-1e-8 and np.linalg.eigvalsh(Rhi*mat-Y).min()>-1e-8
    return R,Rhi,Y,it

def common_diagnostic(G,order=16,extra=50):
    common=Chords(order);ratio,t,v,w,Q=common.evaluate(G)
    ids=np.argsort(-ratio)[:extra];low=ratio.max();high=-1.
    rows=[]
    for i in ids:
        a,b,_,n=continuous_at_site(Q[i]@G[:,i]@Q[i].T);rows.append([int(i),a,b,n]);low=max(low,a);high=max(high,b)
    return dict(all_grid_four_direction_lower=float(ratio.max()),independent_full_angle_lower=float(low),
                full_angle_upper_only_on_selected_sites=float(high),reference_sites=rows)
