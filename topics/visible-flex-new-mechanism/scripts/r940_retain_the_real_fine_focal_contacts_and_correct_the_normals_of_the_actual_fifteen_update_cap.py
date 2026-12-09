"""Pointwise and dense exact-jet focal exchange on the returned fixed-curvature-target cap."""
import numpy as np
from scipy import sparse
import clarabel
import r940_control_both_full_gram_eigenvalues_of_the_reclocked_cap_by_exact_finite_world_tangent_cones as base
cap=base.cap
between=base.registered.shapes.between


def quarter(u):
    u=np.asarray(u)%np.pi
    return np.minimum(u,np.pi-u)


class ContactWorld(base.World):
    def __init__(self,p,old_centers,contacts):
        super().__init__(p,old_centers)
        self.parent_columns=self.nw
        for s,u in contacts:
            if min(s,p.D-s)<.02:continue
            rad=min(.32,.82*s,.82*(p.D-s))
            for mode in (2,3):
                for c in range(3):
                    if (u<1e-7 and c==2) or (abs(u-np.pi/2)<1e-7 and c==0):continue
                    self.extra.append((s,u,rad,.245,mode,c))
        self.coord=np.r_[self.d.coord,[int(f[-1]) for f in self.extra]].astype(int)
        self.frequency=np.r_[self.d.frequency,[1/f[3] for f in self.extra]]
        self.nw=len(self.coord);self.groups=[np.where(self.coord==j)[0] for j in range(3)]


class Sites(base.Bank):
    def __init__(self,p,world,metric,ptr,s,u):
        self.p=p;self.world=world;self.s=self.ss=np.asarray(s);self.u=self.uu=quarter(u)
        self.nu=1;self.shape=(len(s),1);self.r=p.total-self.ss
        self.L=metric.frame(self.ss,self.uu);self.K=metric.curvature(self.ss,self.uu)
        self.rolling=False;self.tip=float(p.physical(np.array([p.total]),4)[0][0,0,0,1])
        self.saved_h=np.zeros((len(s),2));ws=[];bs=[[] for j in range(6)]
        for k in range(0,len(s),64):
            q=slice(k,k+64);v=ptr.fields(self.ss[q],self.uu[q]);ws.append(ptr.value(v,p.x)[0])
            extra=[between.packets(self.ss[q],self.uu[q],feat) for feat in world.extra]
            for j in range(6):bs[j].append(np.column_stack([v[2][j],*[a[j] for a in extra]]))
        self.W=np.concatenate(ws);self.B=[np.concatenate(b) for b in bs]


class Dense:
    def __init__(self,p,world,H,s,nu):
        self.p=p;self.s=s;self.nu=nu;self.u=np.arange(nu//4+1)*2*np.pi/nu;self.world=world
        self.ss=np.repeat(s,len(self.u));self.uu=np.tile(self.u,len(s));self.L=H.frame(self.ss,self.uu)
        self.W0=np.empty((len(self.ss),6,3))
        self.B=[np.empty((6,len(self.ss),len(g))) for g in world.groups]
        for k in range(0,len(s),6):
            sl=slice(k,k+6);i=k*len(self.u);j=i+len(s[sl])*len(self.u)
            W=p.physical(s[sl],nu)[0][:,:len(self.u)]
            self.W0[i:j]=W.reshape(-1,6,3)
            bs=world.basis(s[sl],self.u)
            for c,ids in enumerate(world.groups):
                for b in range(6):self.B[c][b,i:j]=bs[b][:,ids]

    def value(self,x):
        W=self.W0.copy()
        for c,ids in enumerate(self.world.groups):
            for b in range(6):W[:,b,c]+=self.B[c][b]@x[ids]
        return W

    def metrics(self,W):
        sh=cap.shell(W.reshape(len(self.s),len(self.u),6,3),np.zeros((len(self.s),2)),self.s,self.p.total)
        E,l=base.physical_spectrum(sh,self.L)
        v=np.c_[1.01*abs(sh["k"]),-l[:,0],l[:,1]]
        mx=v.max(axis=0)
        stats=dict(focal=float(max(mx[:2])),log=float(max(mx[2:])),rms=float(np.sqrt(np.mean(l*l))),
             diameter=float(2*np.linalg.norm(W[:,0],axis=1).max()))
        return v,stats


def focus(dense,values,budget=12):
    s=[];u=[];side=[]
    for k in range(4):
        r=base.separated(dense.ss,dense.uu,values[:,k],budget,.16,.15)
        s+=dense.ss[r].tolist();u+=dense.uu[r].tolist();side+=[k]*len(r)
    return np.array(s),np.array(u),np.asarray(side)


def refine(p,world,H,ptr,s,u,k,x,rounds=3):
    for i in range(rounds):
        ds=.009*(.5**i);du=.009*(.5**i)
        ss=np.stack([np.clip(s+a*ds,0,p.D) for a in (-1,0,1) for b in (-1,0,1)])
        uu=np.stack([quarter(u+b*du) for a in (-1,0,1) for b in (-1,0,1)])
        b=Sites(p,world,H,ptr,ss.ravel(),uu.ravel())
        q=b.calc(x,False)
        vv=np.c_[1.01*abs(q["sh"]["k"]),-q["log"][:,0],q["log"][:,1]].reshape(9,len(s),4)
        ix=np.arange(len(s));sel=np.argmax(vv[:,ix,k],axis=0);s=ss[sel,ix];u=uu[sel,ix]
    return s,u


def phase_one(banks,data,world,trust,geometry,metric_peak):
    n=world.nw;rows=[];bounds=[];Gcost=[];res=[]
    def add(v,k,val):
        t=np.zeros(n+2);t[:n]=v;t[n+k]=-1.;rows.append(t);bounds.append(-val)
    for b,st in zip(banks,data):
        sh=st["sh"]
        for k in range(2):
            val=1.01*abs(sh["k"][:,k])
            for i in base.separated(b.ss,b.uu,val,53,.075,.085):
                add(cap.focal_row(world,sh,b.B,i,k),0,val[i])
            val=(2*k-1)*st["log"][:,k]
            for i in base.separated(b.ss,b.uu,val,40,.13,.13):
                T=st["E"][i];D=b.physical_col(i)
                eig,axis=np.linalg.eigh(T@T.T)
                a=axis[:,k];row=2*np.einsum("c,ck->k",a@T,np.einsum("i,ick->ck",a,D))/eig[k]
                add((2*k-1)*row,1,val[i]);Gcost.append(row);res.append(st["log"][i,k])
        if st["pairs"]:
            for fam in st["pairs"]:
                for itm in fam[:24]:add(b.sphere_row(st,itm),0,itm[0])
        dist=2*np.linalg.norm(sh["w"][:,0],axis=1)
        for i in base.separated(b.ss,b.uu,dist,9,.13,.15):
            xx=sh["w"][i,0];f=2*xx/max(1e-12,np.linalg.norm(xx))
            rows.append(np.r_[f[world.coord]*b.B[0][i],0.,0.]);bounds.append(10.09-dist[i])
    lim=trust/(1+(world.frequency/9)**2)
    lo=np.r_[-lim,.985,0.];hi=np.r_[lim,max(.998,geometry+2e-6),min(.285,metric_peak+.030)]
    A=sparse.vstack([sparse.csr_matrix(np.asarray(rows)),sparse.eye(n+2),-sparse.eye(n+2)],format="csc")
    rhs=np.r_[bounds,hi,-lo]
    R=np.array(Gcost);f=.06/len(R);Q=np.diag(.45*(1+(world.frequency/7)**4))+f*R.T@R
    P=sparse.block_diag((Q,np.eye(2)*1e-7),format="csc")
    q=np.r_[f*R.T@np.asarray(res),1.,.075]
    opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_iter=90;opts.time_limit=105
    sol=clarabel.DefaultSolver(sparse.triu(P,format="csc"),q,A,rhs,[clarabel.NonnegativeConeT(len(rhs))],opts).solve()
    if sol.x is None:return None,dict(status=str(sol.status))
    z=np.array(sol.x);err=float(np.max(A@z-rhs))
    if err>2e-6:return None,dict(status=str(sol.status),model_violation=err)
    return z[:n],dict(status=str(sol.status),predicted=z[-2:].tolist(),physical_directions=n,linear_violation=err)
