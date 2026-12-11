"""The fixed material tensor at three geodesic times, and six more entire physical fields in a shifted spline basis."""
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
import numpy as np
import sys,json,hashlib
from pathlib import Path
import r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval as cap
from r940_continuous_time_polar_controls_and_two_spectral_hinges_on_the_moving_analytic_oval import norm,mul,log,weighted,W,proj,solve,hits,Grid,Rim
from scipy.spatial import cKDTree
seeds=None
cache={}

def basis_at(x,n,sgn):
    wrap=(x>=4.).astype(int);x=x%4.
    p=BSpline.basis_element(np.arange(-3.,4.),extrapolate=False)
    out=[]
    for d in range(3):
        A=np.zeros((len(x),n))
        for j in range(-2,n+3):
            A[:,j%n]+=(n/4)**d*sgn**(j//n)*np.nan_to_num(p(x*(n/4)-j,d))
        out.append(sp.csr_matrix(A*(sgn**wrap)[:,None]))
    return out

class Whole(Grid):
    def __init__(self,cfg,t,y,idx,jac):
        n=cfg["nodes"];L=cfg["scale"]
        if t not in cache:cache[t]=Rim(cfg,t)
        r=self.rim=cache[t]
        self.n=len(y)*len(idx);self.jac=jac;self.t=t;self.y=y;self.ix=idx
        self.cfg=dict(cfg,metric=1.,excess=0.,initial=t==0.)
        # idx marks the *same* material longitude in each placement.
        shifted=(idx+round(t*n/4))%n
        if abs(t*n/4-round(t*n/4))>1.e-10:raise ValueError("off the actual label grid")
        loc=shifted%(n//2)
        folded=np.minimum(loc,n//2-loc)
        base=Grid(r,cfg,y,folded,False)
        q=(1-t)*seeds[0]+t*seeds[-1]
        q[3:base.nu]=seeds[0,3:base.nu]
        Y,J,D=base.jets(q)
        f=np.where(shifted>=n//2,-1.,1.)
        g=np.where(loc>n//4,-1.,1.)
        flips=np.tile(np.c_[f*g,f,np.ones(len(f))],(len(y),1))
        rev=np.tile(g,len(y))[:,None]
        self.P=base.P.copy()
        for i,order in enumerate([0,1,0,2,1,0]):
            sign=flips*(rev if order==1 else 1.)
            Y[i]*=sign
            self.P[i]*=sign[:,:,None]
        self.pole=q[:3]
        self.Q=Y-self.P@self.pole
        self.nu=3;self.k=0
        self.B=np.zeros((len(y),0))
        self.BB=sp.csr_matrix((self.n,0))
        self.J0=J[::len(idx)];self.D0=D[::len(idx)]
        R=np.array(cfg["radial"])
        basis=BSpline(np.r_[[0.]*5,R,[1.]*5],np.eye(len(R)+4)[:,3:-3],5)
        B=[sp.csr_matrix(basis(y,j)) for j in range(3)]
        self.ops=[];self.sizes=[]
        angles=idx*(8./n)+2*t
        for ell in range(3):
            A=basis_at(angles,cfg["full"],-1. if ell<2 else 1.)
            ops=[]
            for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
                H=sp.kron(B[j],A[i],format="csr")
                if ell==2:
                    # Release mixed quadratic data at the pole as well.
                    p=-.5*L**2*(-1)**j*cap.parent.piece(1-y,2,j)
                    h=(2*W)**i*np.sin(2*W*angles+i*np.pi/2)
                    H=sp.hstack([H,sp.csr_matrix(np.outer(p,h).reshape(-1,1))],format="csr")
                ops.append(H)
            self.ops.append(ops);self.sizes.append(ops[0].shape[1])
        self.total=3+sum(self.sizes)
    def physical(self,x,jac):
        u=super().evaluate(x,jac)
        X,E,F=self.jets(x)[0][:3]
        V=np.cross(E,F);w=proj(V,V)
        N=V/np.sqrt(w[:,None])
        R=self.cfg['R']
        if jac:
            dx=np.cross(F,V)/w[:,None];dy=np.cross(V,E)/w[:,None]
            rows=[u[1]]
        vals=[u[0] if jac else u]
        # The mirror height criterion, and at time zero the support radius.
        for h in (R,-R):
            L=X+h*N;g=-L[:,2]
            vals.append(self.cfg['height']*np.maximum(0.,g))
            if jac:
                A=self.assemble({0:np.tile([0.,0.,-1.],(self.n,1)),1:mul(h*dx[:,2],N),2:mul(h*dy[:,2],N)},None,None)
                rows.append(weighted(A,self.cfg['height']*(g>0)))
        if self.t==0:
            m=norm(X)-self.cfg['cap_diam']/2
            vals.append(self.cfg['span_price']*np.maximum(0.,m))
            if jac:rows.append(weighted(self.assemble({0:X/norm(X)[:,None]},None,None),self.cfg['span_price']*(m>0)))
        if not jac:return np.concatenate(vals)
        S=sp.vstack(rows,format='csr');S.eliminate_zeros()
        return np.concatenate(vals),S

def gram(o,x):
    Y,J,D=o.jets(x);X,Xu,Xv=Y[:3]
    A=Xu/J[:,None];B=Xv/D[:,None]
    return np.stack([proj(A,A),proj(A,B),proj(B,B)],axis=-1)
def peak(h,t):
    p,q,r=h.T;a,b,c=t.T
    g=a*c-b*b
    v=(p*c+r*a-2*b*q)/(2*g)
    return abs(v)+np.sqrt(np.maximum(0.,v*v-(p*r-q*q)/g))

def inspect(cfg,times,x,sample):
    all_times=np.unique(np.r_[times,np.arange(sample+1)/sample])
    fields=CubicSpline(times,x,axis=0)(all_times)
    y=hits(np.array(cfg["knots"]),[.039,.163,.381,.587,.824,.942])
    y=np.unique(np.r_[y,.00001,.00015,.0008,.994,.998,.99995])
    n=cfg["nodes"]
    result=[dict(spec=[0.],focus=[0.],radius=0.,area=100.,mirror=0.,signed_height=1.) for t in all_times]
    minimum=100.
    for batch,ys in enumerate(np.array_split(y,13)):
        idx=np.unique(np.r_[0,n//4,(batch*3+1)%12:n//2:12]).astype(int)
        G=[]
        for j,(t,a) in enumerate(zip(all_times,fields)):
            g=Whole(cfg,float(t),ys,idx,False)
            W0=gram(g,a);G.append(W0)
            info=g.evaluate(a,info=True)
            X,N=g.evaluate(a,points=True)
            r=result[j]
            r['area']=min(info['area'],r['area'])
            if r['focus'][0]<info['focal'][0]:r['focus']=info['focal'][:3]
            r['radius']=max(r['radius'],float(norm(X).max()),float(a[0]))
            r['signed_height']=min(r['signed_height'],float(X[:,2].min()))
            r['mirror']=max(r['mirror'],float(np.max(cfg["R"]*abs(N[:,2])/np.maximum(1.e-18,X[:,2]))))
        G=np.stack(G)
        H=G[np.searchsorted(all_times,[0.,.5,1.])].mean(axis=0)
        det=H[:,0]*H[:,2]-H[:,1]**2
        minimum=min(minimum,float(det.min()))
        for i,A in enumerate(G):
            p=peak(A-H,H)
            a=int(np.argmax(p));iy,ix=divmod(a,len(idx))
            if p[a]>result[i]['spec'][0]:result[i]['spec']=[float(p[a]),float(ys[iy]),float(idx[ix]*8/n)]
    for j,(t,a) in enumerate(zip(all_times,fields)):
        y=np.unique(np.r_[np.linspace(.0001,.9996,50),.001,.005,.015,.97,.99,.99999])
        g=Whole(cfg,float(t),y,np.arange(n//2,step=28).astype(int),False)
        X,N=g.evaluate(a,points=True)
        near=[]
        for h in [-cfg['R'],cfg['R']]:
            p=X+h*N;q=X-h*N
            dist=cKDTree(np.vstack([q,q*[-1,-1,1]])).query(p)[0]
            near.append(float(dist.min()))
        result[j].update(time=float(t),pole=a[:3].tolist(),opposed=near)
    return result,minimum


def aligned(X,cfg):
    Z=X.copy()
    m=cfg["full"]
    for i,t in enumerate([0.,.5,1.]):
        shift=m*t*.5
        assert abs(shift-round(shift))<1.e-13
        ind=np.arange(m)-round(shift)
        Q=X[i,3:-1].reshape(3,-1,m)
        A=Q[:,:,ind%m].copy()
        A[:2]*=(np.where(ind<0,-1.,1.))[None,None,:]
        Z[i,3:-1]=A.ravel()
        Z[i,1]-=X[i,-1]*np.sin(np.pi*t)
        Z[i,2]+=X[i,-1]*np.sin(np.pi*t)
        Z[i,-1]=X[i,-1]*np.cos(np.pi*t)
    return Z

def white(g):
    a,b,c=g.T
    d=1/np.sqrt(a*c-b*b)
    return 1/np.sqrt(a),-b*d/np.sqrt(a),np.sqrt(a)*d

class Against:
    def __init__(self,cfg,t,y,idx,ref):
        self.obj=Whole(cfg,t,y,idx,True)
        self.cfg=cfg;self.G=ref;self.n=self.obj.n
        a,b,c=white(ref);z=0.*a
        self.matrix=[[a*a,z,z],[np.sqrt(2)*a*b,a*c,z],[b*b,np.sqrt(2)*b*c,c*c]]
        self.anchor=np.stack([ref[:,0]-1,np.sqrt(2)*ref[:,1],ref[:,2]-1])
    def evaluate(self,x,jac=False,info=False):
        if info:return self.obj.evaluate(x,info=True)
        raw=self.obj.physical(x,jac)
        n=self.n;k=3*n
        f=(raw[0] if jac else raw)[:k].reshape(3,n)-self.anchor
        H=np.stack([sum(u*v for u,v in zip(row,f)) for row in self.matrix])
        r=H*self.cfg["price"]
        out=[r.ravel(),(raw[0] if jac else raw)[k:]]
        if jac:
            J=raw[1];P=sp.bmat([[sp.diags(u) for u in row] for row in self.matrix],format="csr")
            A=P@J[:k];mat=[A*self.cfg["price"],J[k:]]
        q=.5*np.arctan2(np.sqrt(2)*H[1],H[0]-H[2])
        for sign in [1,-1]:
            a,b=np.cos(q),np.sin(q)
            if sign<0:a,b=-b,a
            D=[a*a,np.sqrt(2)*a*b,b*b]
            d=sign*sum(u*v for u,v in zip(D,H))
            w=(d-self.cfg["goal"])/.002
            out.append(.002*self.cfg["high"]*np.logaddexp(w,0.))
            if jac:
                G=sign*self.cfg["high"]*np.exp(-np.logaddexp(-w,0.))
                mat.append(sum(weighted(A[i*n:(i+1)*n],G*D[i]) for i in range(3)))
        if jac:
            M=sp.vstack(mat,format='csr');M.eliminate_zeros()
            return np.concatenate(out),M
        return np.concatenate(out)

def main():
    global seeds
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    v=np.load(f,allow_pickle=False)
    seeds=v['seed']
    Z=aligned(v["X"],cfg)
    times=np.arange(9)/8
    X=CubicSpline([0.,.5,1.],Z,axis=0)(times)
    n=cfg["nodes"]
    rows=[]
    for j,st in enumerate(cfg['schedule']):
        cfg.update(st)
        y=hits(np.array(cfg['radial']),cfg['off'])
        y=np.unique(np.r_[y,cfg["ys"]])
        a=n//2*cfg['offset']/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+a)%(n//2)),np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        ref=np.mean([gram(Whole(cfg,t,y,idx,False),x) for t,x in zip([0.,.5,1.],Z)],axis=0)
        if cfg['steps']:
            for ell in [2,6,1,3,5,7]:
                obj=Against(cfg,float(times[ell]),y,idx,ref)
                X[ell]=solve(obj,X[ell],cfg)
                del obj
        path=dest/f"frames-{j}.npz"
        np.savez_compressed(path,X=X,seed=seeds,times=times,radial=cfg['radial'],full=cfg['full'])
        V,b=inspect(cfg,times,X,16)
        row=dict(stage=j,sha=hashlib.sha256(path.read_bytes()).hexdigest(),det=b,checks=V)
        rows.append(row);log("FIXED_FAMILY",**row)
        (dest/"held.json").write_text(json.dumps(rows))
        for key in ["spec","focus"]:
            for _,x,p in sorted([w[key] for w in V],reverse=True)[:4]:
                cfg["ys"].append(x);cfg["xs"].append(p)
if __name__=='__main__':main()
