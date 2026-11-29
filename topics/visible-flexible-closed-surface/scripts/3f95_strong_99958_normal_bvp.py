"""Linearized isometry in the actual normal and tangent frames, followed by a genuine clamped XYZ fit."""
import argparse, importlib.util, json, os
from pathlib import Path
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):os.environ[k]="1"
import numpy as np
from scipy.sparse.linalg import LinearOperator,lsmr
from scipy.ndimage import gaussian_filter1d
S=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("native_projection",S/"native_project2.py")
N=importlib.util.module_from_spec(spec);spec.loader.exec_module(N)
P=N.P
def dot(a,b):return np.einsum("tuc,tuc->tu",a,b)
def vector(*values):return np.stack(np.broadcast_arrays(*values),axis=-1)
def smooth(x):
    y=np.clip(x,0.,1.)
    return y**3*(10+y*(-15+6*y))
class NormalSystem:
    def __init__(self,D,t,u,span,m):
        self.t,self.u,self.S,self.m,self.D=t,u,span,m,D
        self.tf=self.radial(t);self.af=self.angular(u);self.g=np.concatenate([P.chart.fixed_metric(D.ref,D.frozen,t[i:i+8]) for i in range(0,len(t),8)])
        j=D.old(t,u,P.K[1:]);V,U,A,B,C=[j[k] for k in P.K[1:]]
        self.V,self.U=V,U
        E,G=self.g[:,0,None],self.g[:,1,None];R=np.sqrt(E*G);h,i,g=dot(V,V),dot(V,U),dot(U,U)
        n=np.cross(V,U);n/=np.linalg.norm(n,axis=-1)[:,:,None];root=np.sqrt(2);self.n=n
        self.q=vector(h/E-1,root*i/R,g/G-1);z=np.zeros_like(h)
        self.k=vector(-2*dot(n,A)/E,-2*root*dot(n,B)/R,-2*dot(n,C)/G)
        self.k2=np.sum(self.k*self.k,axis=-1)[:,:,None]
        self.J=[vector(2*dot(V,A)/E,root*(dot(A,U)+dot(V,B))/R,2*dot(U,B)/G),
                vector(2*h/E,root*i/R,z),vector(z,root*h/R,2*i/G),
                vector(2*dot(V,B)/E,root*(dot(B,U)+dot(V,C))/R,2*dot(U,C)/G),
                vector(2*i/E,root*g/R,z),vector(z,root*i/R,2*g/G)]
        self.blocks=(span-1,m+1)
        self.scales=np.ones((2,*self.blocks))
        tr0,tr1=self.tf;dt=np.sqrt(np.mean(tr1*tr1,axis=0)/(np.mean(tr0*tr0,axis=0)+1e-14))
        self.scales[:]=1/np.hypot(dt[:,None],(1+3*np.arange(m+1))[None,:])
        self.scales[1,:,0]=0.
        # Window forces the normal degree of freedom to disappear at the two physical cuffs.
        z=smooth(t/.004)*smooth((D.wide[0][1]-t)/.015)
        self.gain=z[:,None,None]/(self.k2+.03**2)
    def radial(self,t):
        cap=self.D.wide[0][1]
        return [self.D.br.radial(t/cap,self.S,d)/(self.D.L*cap)**d for d in (0,1)]
    def angular(self,u):
        k=3*np.arange(self.m+1);th=u[:,None]*k
        return [(np.cos(th),-k*np.sin(th)),(np.sin(th),k*np.cos(th))]
    def fields(self,x):
        C=x.reshape(self.scales.shape)*self.scales;R,T=self.tf;val=[]
        for c,(a,b) in zip(C,self.af):
            v=R@c
            val.extend((v@a.T,(T@c)@a.T,v@b.T))
        return val
    def unscreen(self,x):
        return sum(f[:,:,None]*j for f,j in zip(self.fields(x),self.J))
    def proj(self,y):
        return y-self.k*(self.gain*np.sum(self.k*y,axis=-1)[:,:,None])
    def transpose(self,y):
        R,T=self.tf;v=[]
        js=[dot(y,j) for j in self.J]
        for j,(a,b) in enumerate(self.af):
            z,ds,du=js[3*j:3*j+3]
            v.append(R.T@(z@a+du@b)+T.T@(ds@a))
        return (np.stack(v)*self.scales).ravel()
    def solve(self,weights,iters):
        shape=self.scales.shape;w=weights[:,:,None];np0=int(np.prod(shape));ng=self.q.size
        def mv(x):return (w*self.proj(self.unscreen(x))).ravel()
        def tmv(y):return self.transpose(self.proj(w*y.reshape(self.q.shape)))
        op=LinearOperator((ng,np0),matvec=mv,rmatvec=tmv,dtype=float)
        out=lsmr(op,(-w*self.proj(self.q)).ravel(),atol=1e-9,btol=1e-9,maxiter=iters,damp=.012)
        return out[0], [int(out[1]),int(out[2]),float(out[3]),float(out[6])]
    def xyz(self,x):
        a,_,_,b,_,_=self.fields(x);v=self.q+self.unscreen(x);c=-self.gain[:,:,0]*np.sum(self.k*v,axis=-1)
        return a[:,:,None]*self.V+b[:,:,None]*self.U+c[:,:,None]*self.n
def project(D,sys,x,n):
    t,u=sys.t,sys.u;dsc=N.dsc(D.wide[1]);ds=np.array(dsc);k=ds[:,1];cp=ds[:,0];tr=np.cos(u[:,None]*k-(cp==1)*np.pi/2)*(1+(k>0))/len(u)
    z=sys.xyz(x);ang=np.empty((len(t),len(cp)))
    for c in range(3):ang[:,cp==c]=z[:,:,c]@tr[:,cp==c]
    R=D.br.radial(t/D.wide[0][1],n,0)
    # Ridge only regularizes an ill-determined near-cuff fitting coefficient.
    return np.linalg.solve(R.T@R+2.e-8*np.eye(R.shape[1]),R.T@ang)
def run(o):
    D=P.Data(o);cap=D.wide[0][1];half=np.pi/3;n=o.output_spans
    t=np.unique(np.r_[np.linspace(0,cap,2*n+1),np.linspace(0,.04,37),.005016632016632016,.08817671517671517,.3542889812889813]);u=(np.arange(o.angles)+.5)*half/o.angles
    prob=NormalSystem(D,t,u,o.spans,o.modes)
    # Ray comparison recomputes induced metric from actual Cartesian derivatives on two offset grids.
    grids=[N.Grid(D,T,U,n) for T,U in [(t,u),(np.unique(np.r_[0,cap,.005016632016632016,.3542889812889813,(np.arange(397)+.37)*cap/397]),(np.arange(193)+.23)*half/193)]]
    z=np.zeros((n-1,3*D.wide[1]+2));base=[a.observe(z)[0] for a in grids]
    coeff=[];best=None
    for pow0 in (0,3,8):
        e,f,g=np.moveaxis(prob.q,2,0);ff=abs(e+g)/2+np.hypot((e-g)/2,f/np.sqrt(2))
        w=np.sqrt(.025+(ff/ff.max())**pow0);x,out=prob.solve(w,o.iters);C=project(D,prob,x,n)
        raw=[a.observe(C)[:2] for a in grids];cs=coeff+[C]
        if len(cs)>1:
            from scipy.optimize import differential_evolution
            flat=[]
            for h in grids:
                vv=np.stack([np.stack(h.delta(c)) for c in cs])
                hh,uu=h.V,h.U
                # Correlated exact quadratic first-jet metric, cached for all rays.
                q0=N.components(hh,uu,h.g);lin=[];quad=[]
                for dv,du in vv:
                    lin.append(np.stack((2*dot(hh,dv)/h.g[:,0,None],(dot(hh,du)+dot(uu,dv))/np.sqrt(h.g.prod(axis=1))[:,None],2*dot(uu,du)/h.g[:,1,None]),axis=-1))
                for i in range(len(cs)):
                    row=[]
                    for j in range(len(cs)):
                        v,u=vv[i];y,z=vv[j]
                        row.append(np.stack((dot(v,y)/h.g[:,0,None],dot(v,z)/np.sqrt(h.g.prod(axis=1))[:,None],dot(u,z)/h.g[:,1,None]),axis=-1))
                    quad.append(row)
                flat.append((q0,np.array(lin),np.array(quad)))
            # Select likely active points first, then independently verify actual two full grids.
            active=[]
            for q0,l,q in flat:
                pp=N.spectral(q0);ix=np.argpartition(pp.ravel(),-1800)[-1800:];j,k=np.unravel_index(ix,pp.shape);active.append((q0[j,k],l[:,j,k],q[:,:,j,k]))
            def objective(y):
                return max(np.max(N.spectral((q0+np.tensordot(y,l,1)+np.einsum("i,j,ijpc->pc",y,y,q))[None])) for q0,l,q in active)
            co=differential_evolution(objective,[(-.12,.32)]*len(cs),seed=17,popsize=6,maxiter=22,polish=True,tol=1e-8).x
            cand=[(co,np.tensordot(co,cs,1))]
        else:cand=[]
        cand.extend((np.eye(1,len(cs),len(cs)-1)[0]*a,a*C) for a in (1.,.5,.25,.1,.04,.015,.005,.0015,.0005,-.0015))
        for y,dc in cand:
            peaks=[a.observe(dc)[0] for a in grids]
            if all(p<b for p,b in zip(peaks,base)) and (best is None or max(peaks)<max(best[0])):best=(peaks,dc,y.tolist())
        N.emit("normal-projected-trial",power=pow0,lanczos=out,raw=raw,base=base,best=None if best is None else [best[0],best[2]],maxXYZ=float(abs(C).max()))
        coeff.append(C)
    if best is None:return
    C=N.lift(D,n)+best[1]
    with np.load(o.overlay) as orig:tag=str(orig["effectiveMouthSHA"])
    with o.out.open("xb") as f:np.savez_compressed(f,overlapC=C,window=D.wide[0],modes=D.wide[1],seedSHA=D.ids[3],frozenSHA=D.ids[2],previousSHA=D.ids[4],effectiveMouthSHA=tag,sourceSHA=P.st.digest(Path(__file__)),previousOverlaySHA=D.ids[5])
    N.emit("actual-normal-bvp-field",sha=P.st.digest(o.out),grid_peaks=best[0],combined=best[2])
if __name__=="__main__":
    p=argparse.ArgumentParser()
    for n in ("collar","port","frozen","seed","core","overlay","native","out"):p.add_argument(n,type=Path)
    p.add_argument("--spans",type=int,default=32);p.add_argument("--modes",type=int,default=18);p.add_argument("--output-spans",type=int,default=192)
    p.add_argument("--angles",type=int,default=241);p.add_argument("--iters",type=int,default=130);run(p.parse_args())
