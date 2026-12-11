"""One full material Fourier tensor and a cubic in time for all additional physical coefficients."""
import numpy as np
import sys,json,hashlib,time
from pathlib import Path
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from scipy.interpolate import BSpline,CubicSpline
from scipy.spatial import cKDTree
import r940_transport_the_actual_correction_fields_with_the_spline_knots_and_solve_six_fixed_tensor_times as sh
from r940_transport_the_actual_correction_fields_with_the_spline_knots_and_solve_six_fixed_tensor_times import gram,Whole,peak,log,norm,hits,weighted

def target(cfg,y,idx):
    a=idx*2*np.pi/cfg['nodes']
    ang=2*np.arange(1,cfg["modes"]+1)[:,None]*a
    A=np.vstack((np.ones(len(a)),np.cos(ang),np.sin(ang))).T
    k=cfg["radial"]
    R=BSpline(np.r_[[0.]*5,k,[1.]*5],np.eye(len(k)+4)[:,3:-3],5)(y)
    return sp.kron(sp.csr_matrix(R),sp.csr_matrix(A),format="csr")

def inspect(cfg,times,x,sample,coeff):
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
        H=(target(cfg,ys,idx)@coeff.reshape(3,-1).T)*np.array([1.,1/np.sqrt(2.),1.])+np.array([1.,0.,1.])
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



class Block:
    def __init__(self,cfg,y,idx):
        self.cfg=cfg;self.y=y;self.idx=idx
        self.U=[Whole(cfg,t,y,idx,True) for t in cfg['clocks']]
        self.times=np.linspace(0,1,4)
        self.P=CubicSpline(self.times,np.eye(4),axis=0)(cfg['clocks'])
        self.T=sp.kron(sp.eye(3),target(cfg,y,idx),format='csr')
        self.k=self.T.shape[1];self.d=self.U[0].total
        self.n=self.U[0].n
        self.N=len(self.U)*self.n
    def initial(self):
        X=np.zeros((4,self.d))
        X[:,:3]=[(1-t)*sh.seeds[0,:3]+t*sh.seeds[-1,:3] for t in self.times]
        return np.r_[np.zeros(self.k),X.ravel()]
    def evaluate(self,x,jac=False):
        cfg=self.cfg;k=self.k;n=self.n;d=self.d
        b=self.T@x[:k];X=x[k:].reshape(4,d)
        aa,bb,cc=b.reshape(3,n)
        if ((1+aa)*(1+cc)-.5*bb**2).min()<.52 or min(aa)<-.4:raise ValueError("comparison tensor")
        cost=0.;worst=0.
        if jac:
            H=np.zeros((len(x),len(x)));g=np.zeros(len(x))
        def gate(C,q,b):
            z=q.reshape(3,n)
            m=np.arctan2(np.sqrt(2)*z[1],z[0]-z[2])*.5
            vals=[cfg['price']*q,cfg['anchor']*b]
            if jac:rows=[cfg['price']*C,sp.hstack([cfg['anchor']*self.T,sp.csr_matrix((3*n,d))],format="csr")]
            for sign in [1,-1]:
                u,v=np.cos(m),np.sin(m)
                if sign<0:u,v=-v,u
                a=[u*u,np.sqrt(2)*u*v,v*v]
                e=sign*sum(s*p for s,p in zip(z,a))
                w=(e-cfg["goal"])/cfg['sharp']
                vals.append(cfg['high']*cfg['sharp']*np.logaddexp(w,0.))
                if jac:
                    c=sign*cfg['high']*np.exp(-np.logaddexp(-w,0.))
                    rows.append(sum(weighted(C[i*n:(i+1)*n],c*h) for i,h in enumerate(a)))
            return vals,rows if jac else None
        for p,o in zip(self.P,self.U):
            raw=o.physical(p@X,jac)
            if jac:
                f,A=raw
                C=sp.hstack([-self.T,A[:3*n]],format="csr")
            else:f=raw;C=None
            q=f[:3*n]-b
            worst=max(worst,float(np.max(abs(q))))
            vals,rows=gate(C,q,b)
            f=np.concatenate(vals+[f[3*n:]])
            cost+=float(f@f)
            if not jac:continue
            rows.append(sp.hstack([sp.csr_matrix((len(raw[0])-3*n,k)),A[3*n:]],format='csr'))
            J=sp.vstack(rows,format="csr");J.eliminate_zeros()
            G=J.T@f;M=(J.T@J).toarray()
            H[:k,:k]+=M[:k,:k];g[:k]+=G[:k]
            for i,a in enumerate(p):
                I=slice(k+i*d,k+(i+1)*d)
                g[I]+=a*G[k:]
                H[:k,I]+=a*M[:k,k:]
                for j,c in enumerate(p[:i+1]):
                    if a*c:H[I,k+j*d:k+(j+1)*d]+=a*c*M[k:,k:]
        if jac:
            H[k:,:k]=H[:k,k:].T
            return cost,worst,g,H
        return cost,worst

def implicit_normal(A,f,J,M,B,k,chunk=4096):
    """Square the actual corrected rows before accumulation, including both global targets."""
    p=B.shape[0];d=A.shape[1]+1
    L=np.asarray(A[:,k:k+p]@B)
    response=np.linalg.solve(M,J)
    targets=np.linalg.solve(M,np.eye(2))
    changed=np.r_[0,k,np.arange(k+1,k+1+p)]
    original=np.r_[np.arange(1,k),np.arange(k+p,A.shape[1])]
    retained=original+(original>=k)
    U=A[:,original].tocsr()
    H=np.zeros((d,d));gradient=np.zeros(d)
    H[np.ix_(retained,retained)]=(U.T@U).toarray()
    gradient[retained]=np.asarray(U.T@f).ravel()
    CGram=np.zeros((p+2,p+2));cross=np.zeros((p+2,len(retained)))
    cg=np.zeros(p+2)
    for start in range(0,len(f),chunk):
        stop=min(start+chunk,len(f));Li=L[start:stop]
        C=np.empty((stop-start,p+2))
        C[:,0]=A[start:stop,0].toarray().ravel()+Li@targets[:,0]
        C[:,1]=Li@targets[:,1]
        C[:,2:]=A[start:stop,k:k+p].toarray()-Li@response
        CGram+=C.T@C
        cross+=np.asarray(U[start:stop].T@C).T
        cg+=C.T@f[start:stop]
    H[np.ix_(changed,changed)]=CGram
    H[np.ix_(changed,retained)]=cross
    H[np.ix_(retained,changed)]=cross.T
    gradient[changed]=cg
    return H,gradient

def augmented_map(T,k,target_index):
    """Insert the mean-curvature target beside the common profile coordinates."""
    row=sp.csr_matrix(([1.],([0],[target_index])),shape=(1,T.shape[1]))
    return sp.vstack([T[:k],row,T[k:]],format="csr")

def transport_normal(H,gradient,E):
    left=np.asarray(E.T@H)
    return np.asarray(E.T@left.T),np.asarray(E.T@gradient).ravel()

def solve(o,x):
    cfg=o.cfg;mu=cfg["mu"];start=time.monotonic()
    for j in range(cfg["steps"]):
        c,w,g,H=o.evaluate(x,True)
        diag=np.maximum(np.diag(H),o.N*1.e-6)
        scaling=np.sqrt(diag)
        matrix=(H/scaling[:,None])/scaling[None,:]
        matrix=np.tril(matrix)+np.tril(matrix,-1).T
        rhs=-g/scaling
        ix=np.diag_indices_from(matrix)
        if j==0:
            v=np.random.default_rng(8).normal(size=len(x));v/=np.linalg.norm(v);h=1.e-6
            fd=(o.evaluate(x+h*v)[0]-o.evaluate(x-h*v)[0])/(2*h)
            log("CUBIC_START",cost=c,peak=w,fd=fd,computed=float(2*g@v),n=o.N,d=len(x))
        ok=False
        for trial in range(14):
            damped=matrix.copy();damped[ix]+=mu
            try:
                z=cho_solve(cho_factor(damped,lower=True,check_finite=False),rhs,check_finite=False)
            except np.linalg.LinAlgError:
                log("NORMAL_DAMPING",iteration=j,trial=trial,mu=float(mu))
                mu=max(8*mu,1.e-8)
                continue
            d=z/scaling
            pred=d@(mu*diag*d-g)
            for i in range(12):
                step=.5**i
                try:cost,peak=o.evaluate(x+step*d)
                except (ValueError,FloatingPointError,np.linalg.LinAlgError):continue
                if np.isfinite(cost) and cost<c:
                    rel=(c-cost)/max(pred,1.e-20)
                    mu=np.clip(mu*(.47 if rel>.7 else 1.2 if rel>.23 else 3.7),1.e-9,1.e8)
                    x=x+step*d;ok=True
                    if hasattr(o,"checkpoint"):o.checkpoint(x,j+1,float(cost),float(mu))
                    break
            if ok:break
            mu*=8
        if not ok:
            log("NORMAL_STATIONARY",iteration=j,cost=float(c),peak=float(w),mu=float(mu))
            break
        if j%5==0 or j==cfg["steps"]-1:
            log("CUBIC_STEP",j=j,cost=cost,peak=peak,mu=float(mu),seconds=time.monotonic()-start)
    return x

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());dest=Path(sys.argv[2]);dest.mkdir(exist_ok=True)
    f=Path(cfg['sources'][0]['input'])
    assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sources'][0]['sha']
    sh.seeds=np.load(f,allow_pickle=False)['X']
    x=None;rows=[]
    for j,st in enumerate(cfg['schedule']):
        cfg.update(st)
        y=hits(np.array(cfg['knots']),cfg['off'])
        y=np.unique(np.r_[y,cfg["ys"]])
        n=cfg["nodes"];a=n//2*cfg['offset']/cfg["angles"]
        idx=np.unique(np.r_[0,n//4,np.rint((n//2*np.arange(cfg["angles"])/cfg["angles"]+a)%(n//2)),np.rint(np.array(cfg["xs"])*n/8)]).astype(int)
        obj=Block(cfg,y,idx)
        if x is None:x=obj.initial()
        x=solve(obj,x)
        M=x[:obj.k];X=x[obj.k:].reshape(4,-1);times=obj.times
        del obj
        f=dest/f"harmonics-{j}.npz"
        np.savez_compressed(f,X=X,M=M,times=times,seed=sh.seeds)
        # The four control times represent a cubic. Only dyadic clocks are
        # sampled in the material evaluators, including all odd sixteenths.
        clocks=np.arange(9)/8
        V,b=inspect(cfg,clocks,CubicSpline(times,X,axis=0)(clocks),16,M)
        row=dict(stage=j,sha=hashlib.sha256(f.read_bytes()).hexdigest(),det=b,checks=V)
        rows.append(row);log("CUBIC_FAMILY",**row)
        (dest/"checks.json").write_text(json.dumps(rows))
        for key in ["spec","focus"]:
            for _,y,p in sorted([w[key] for w in V],reverse=True)[:4]:
                cfg["ys"].append(y);cfg["xs"].append(p)
if __name__=='__main__':main()
