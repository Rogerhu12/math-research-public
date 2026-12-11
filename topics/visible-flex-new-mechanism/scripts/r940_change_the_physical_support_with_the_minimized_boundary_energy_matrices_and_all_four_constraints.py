"""Change the physical cap by the low eigenvalues of both parity matrices with normalized waist traces."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline
from scipy.linalg import cho_factor,cho_solve
import r940_correct_the_focal_extrema_of_the_returned_four_integral_caps_and_preserve_both_true_mirror_lengths as shape
log=shape.log
free=shape.free
a=shape.a
driver=shape.driver
axes=shape.axes
Grid=shape.Grid

def quadrature(kn,m):
    u,w=np.polynomial.legendre.leggauss(m)
    r=np.diff(kn)*.5
    return (np.array(kn[:-1])[:,None]+np.outer(r,1+u)).ravel(),np.outer(r,w).ravel()

def radial(u,n):
    x=2*u-1
    Z=np.polynomial.chebyshev.chebvander(x,n-1)
    T=np.polynomial.chebyshev.chebder(np.eye(n))
    D=2*Z[:,:-1]@T
    return (u*(1-u))[:,None]*Z,(1-2*u)[:,None]*Z+(u*(1-u))[:,None]*D

class Trial:
    def __init__(self,cfg,m,n):
        u,w=quadrature(cfg["knots"],m)
        a,v=quadrature([0.,np.pi/2],n)
        self.weights=4*np.outer(w,v).ravel()
        self.grid=shape.Grid(cfg,u,a)
        self.u=u;self.a=a;self.radial=radial(u,cfg["radial_degree"])
        self.freq=2*np.arange(cfg["odd_modes"])+1
        self.cfg=cfg
    def geometry(self,t,h):
        g=self.grid;g.object(t)
        H,U,A,B,C,AA=g.base+np.stack([q@h for q in g.ops])
        self.w=np.hypot(g.vertical[2],U)
        self.rho=H+AA;self.U=U;self.C=C
        if self.rho.min()<=0:raise ValueError("concave horizontal support")
        self.M=self.weights*self.w/self.rho
        self.L=self.weights*self.rho/self.w
        self.shift=C/self.rho
    def test(self,t,h,mode,coeff=None):
        self.geometry(t,h)
        u=self.u;a=self.a;freq=self.freq
        K,S,_,jets=shape.a.s.oval(self.cfg,t,a)
        f=lambda beta:np.sin(beta+mode*np.pi/2)
        df=lambda beta:np.cos(beta+mode*np.pi/2)
        R,Ru=self.radial
        values=f(np.outer(a,freq))
        deriv=df(np.outer(a,freq))*freq
        initial_a=np.outer(1-u,df(S)*jets[0]/K).ravel()
        initial_u=-np.tile(f(S),len(u))
        Va=np.column_stack([initial_a,np.kron(R,deriv)])
        Vu=np.column_stack([initial_u,np.kron(Ru,values)])
        Vd=Vu-self.shift[:,None]*Va
        if coeff is None:
            mat=Va.T@(self.M[:,None]*Va)+Vd.T@(self.L[:,None]*Vd)
            coeff=np.r_[1.,np.linalg.solve(mat[1:,1:],-mat[1:,0])]
        fa=Va@coeff;fd=Vd@coeff
        pm=self.M*fa*fa;pl=self.L*fd*fd
        E=np.sum(pm+pl)
        dr=(pl-pm+2*self.L*fd*fa*self.shift)/self.rho
        dc=-2*self.L*fd*fa/self.rho
        du=(pm-pl)*self.U/self.w**2
        ops=self.grid.ops
        J=(ops[0].T@dr+ops[5].T@dr+ops[1].T@du+ops[4].T@dc)
        return float(E),np.asarray(J).ravel(),coeff

class Form(Trial):
    """Minimized matrix on the first normalized odd traces, one parity at a time."""
    def prepare(self,t,mode,k):
        K,S,_,jets=shape.a.s.oval(self.cfg,t,self.a)
        f=lambda x:np.sin(x+mode*np.pi/2)
        df=lambda x:np.cos(x+mode*np.pi/2)
        freq=2*np.arange(k)+1
        scale=np.sqrt(freq*np.pi)
        # A regular angle at the tip and an arclength angle at the boundary
        u=self.u
        h=(1-u)**self.cfg["transition"]
        hp=-self.cfg["transition"]*(1-u)**(self.cfg["transition"]-1)
        beta=self.a[None,:]+np.outer(h,S-self.a)
        bu=np.outer(hp,S-self.a)
        ba=1+np.outer(h,jets[0]/K-1)
        z=(1-u)/(1+(self.cfg["radial_decay"]-1)*u)
        dz=-self.cfg["radial_decay"]/(1+(self.cfg["radial_decay"]-1)*u)**2
        base=z[:,None]**freq/scale
        dbase=dz[:,None]*freq*z[:,None]**(freq-1)/scale
        arg=beta[:,:,None]*freq
        bda=df(arg)*freq
        b1=base[:,None,:]*bda*ba[:,:,None]
        b0=base[:,None,:]*bda*bu[:,:,None]+dbase[:,None,:]*f(arg)
        R,Ru=self.radial
        arg=beta[:,:,None]*self.freq
        V=f(arg)
        D=df(arg)*self.freq
        def tensor(r,q):
            return (r[:,None,:,None]*q[:,:,None,:]).reshape(beta.size,-1)
        A=np.hstack([b1.reshape(-1,k),tensor(R,D*ba[:,:,None])])
        U=np.hstack([b0.reshape(-1,k),tensor(Ru,V)+tensor(R,D*bu[:,:,None])])
        return A,U,k
    def form(self,t,h,block,grad=False):
        self.geometry(t,h)
        Va,Vu,k=block
        Vd=Vu-self.shift[:,None]*Va
        mat=Va.T@(self.M[:,None]*Va)+Vd.T@(self.L[:,None]*Vd)
        X=np.vstack([np.eye(k),cho_solve(cho_factor(mat[k:,k:],lower=True),-mat[k:,:k])])
        E=mat[:k]@X
        spec,P=np.linalg.eigh((E+E.T)/2)
        if not grad:return spec
        F=X@P
        fa=Va@F;fd=Vd@F
        pm=self.M[:,None]*fa**2;pl=self.L[:,None]*fd**2
        dr=(pl-pm+2*(self.L*self.shift)[:,None]*fd*fa)/self.rho[:,None]
        dc=-2*(self.L/self.rho)[:,None]*fd*fa
        du=(pm-pl)*(self.U/self.w**2)[:,None]
        O=self.grid.ops
        J=(O[0].T@dr+O[5].T@dr+O[1].T@du+O[4].T@dc)
        return spec,np.asarray(J).T

class Family:
    def __init__(self,cfg,grid,times,abscissas,integral,B,target,raw):
        self.cfg=cfg;self.grid=grid;self.times=times;self.integral=integral;self.B=B;self.target=target
        self.P=CubicSpline(abscissas,np.eye(len(abscissas)),axis=0)(times)
        self.raw=raw.copy();self.p=B.shape[0]
        self.n=self.N=grid.n*len(times)
        self.warm=[None]*len(times)
        self.energy=Form(cfg,cfg["radial_quadrature"],cfg["angular_quadrature"])
        self.blocks=[[self.energy.prepare(t,mode,cfg["traces"]) for mode in [0,1]] for t in times]

        freq=2*np.arange(cfg["modes"]+1)
        self.price=np.tile(cfg["stay"]*(1+freq*freq),len(raw)//len(freq))
    def evaluate(self,x,jac=False):
        e=self.price*(x-self.raw);cost=float(e@e);peak=0.
        if jac:H=np.diag(self.price*self.price);gradient=self.price*e
        for i,t in enumerate(self.times):
            b=self.P[i];p=self.p
            v=b@x.reshape(-1,p)
            h,lam,J,M,err=self.integral.correct(v,t,self.target,self.B,self.warm[i])
            self.warm[i]=lam
            z=self.grid.object(t)
            val=z.evaluate(h,jac)
            if jac:r,A=val
            else:r=val
            more=[];rows=[]
            for block in self.blocks[i]:
                result=self.energy.form(t,h,block,jac)
                if jac:eigen,G=result
                else:eigen=result
                wr=self.cfg["energy_price"]
                more.append(wr*np.minimum(eigen-self.cfg["energy_goal"],0.))
                if jac:rows.append(wr*G)
            r=np.concatenate([r,*more])
            if jac:A=sp.vstack([A,*rows],format="csr")
            peak=max(peak,float(np.max(abs(r))));cost+=float(r@r)
            if not jac:continue
            nz=np.flatnonzero(r)
            if len(nz)==0:continue
            projection=np.linalg.solve(M,J)
            mat=np.zeros((p,p));g=np.zeros(p)
            for l in range(0,len(nz),4096):
                pick=nz[l:l+4096]
                T=A[pick].toarray()
                T-=(T@self.B)@projection
                mat+=T.T@T;g+=T.T@r[pick]
            for j,c in enumerate(b):
                if c==0:continue
                I=slice(j*p,(j+1)*p)
                gradient[I]+=c*g
                for l,d in enumerate(b):
                    if d!=0:H[I,l*p:(l+1)*p]+=c*d*mat
        if jac:return cost,peak,gradient,H
        return cost,peak

def independent(cfg,x,abscissas,integral,B,target,clocks):
    y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),np.linspace(.029,.973,9)),.000002,.999997,cfg["ys"]])
    theta=np.unique(np.r_[0.,np.pi/2,(np.arange(187)+.373)*np.pi/374])
    grids=[Grid(cfg,q,theta) for q in np.array_split(y,9)]
    values=CubicSpline(abscissas,x.reshape(len(abscissas),-1),axis=0)(clocks)
    rows=[];restored=[];roots=[]
    for t,v in zip(clocks,values):
        h,lam,J,M,err=integral.correct(v,t,target,B)
        restored.append(h);roots.append(lam)
        r=[g.object(t).evaluate(h,info=True) for g in grids]
        row=dict(time=float(t),root_singular=float(np.linalg.svd(M,compute_uv=False)[-1]),
            root_residual=err.tolist(),horizontal=min(q["horizontal"] for q in r))
        for key in ["focal","nest","radius"]:row[key]=max(q[key] for q in r)
        rows.append(row)
    return rows,np.stack(restored),np.stack(roots)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    inp=Path(cfg["sources"][0]["input"])
    assert hashlib.sha256(inp.read_bytes()).hexdigest()==cfg["sources"][0]["sha"]
    data=np.load(inp,allow_pickle=False)
    X=data["X"].copy();B=data["B4"];p=B.shape[0]
    abscissas=data["physical_times"];n=len(abscissas)
    integral=axes.Four(cfg,16,72);fine=axes.Four(cfg,28,104)
    free.PhysicalGeometry=shape.joint.InwardGeometry
    target=fine.target.all(X)[0];k=fine.target.k
    assert np.max(abs(target-np.array([1.8909054672062249,2.862777424183024,2.285732426255858,2.285732426255858])))<1.e-9
    raw=X[k+1:k+1+n*p].copy();x=raw.copy()
    rows=[]
    def save(file,z,**kw):
        full=X.copy();full[k+1:k+1+n*p]=z
        temp=out/"repair.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=full,B4=B,target=target,seed=data["seed"],
                physical_times=abscissas,scalar_times=data["scalar_times"],angle_modes=data["angle_modes"],**kw)
        temp.replace(file)
        return hashlib.sha256(file.read_bytes()).hexdigest()
    def boundary_test(x,times):
        o=Form(cfg,19,131)
        values=CubicSpline(abscissas,x.reshape(n,p),axis=0)(times)
        rows=[]
        for t,v in zip(times,values):
            h=fine.correct(v,t,target,B)[0]
            rows.append(dict(time=float(t),values=[o.form(t,h,o.prepare(t,m,cfg["test_traces"])).tolist() for m in [0,1]]))
        return rows
    log("INITIAL_BOUNDARY_MATRIX",rows=boundary_test(x,np.arange(5)/4))
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        theta=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/(2*cfg["angles"]),cfg["xs"]])
        o=Family(cfg,Grid(cfg,y,theta),cfg["times"],abscissas,integral,B,target,raw)
        def checkpoint(v,iteration,cost,mu):
            sha=save(out/"shape-live.npz",v,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        if j==0:
            probe=np.random.default_rng(719).normal(size=p);probe/=np.linalg.norm(probe)
            h=fine.correct(raw[:p],0.,target,B)[0]
            q,D=o.energy.form(0.,h,o.blocks[0][1],True)
            fd_test=[]
            for step in [1.e-7,1.e-8,1.e-9]:
                fd=(o.energy.form(0.,h+step*probe,o.blocks[0][1])-o.energy.form(0.,h-step*probe,o.blocks[0][1]))/(2*step)
                fd_test.append(dict(step=step,low=float(fd[0]),analytic=float(D[0]@probe)))
            log("MINIMIZED_MATRIX_DERIVATIVE",audit=fd_test)
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        del o
        clocks=np.arange(cfg["slabs"]+1)/cfg["slabs"]
        checks,values,roots=independent(cfg,x,abscissas,fine,B,target,clocks)
        sha=save(out/f"energy-support-{j}.npz",x,restored=values,times=clocks,lambdas=roots,quad=np.array([28,104]))
        log("RETURNED_BOUNDARY_MATRIX",stage=j,rows=boundary_test(x,np.arange(9)/8))
        peak=max(checks,key=lambda q:q["focal"][0]);tmax=max(checks,key=lambda q:q["nest"][0])
        row=dict(stage=j,sha=sha,initial=checks[0],last=checks[-1],worst=peak,worst_nest=tmax,
            target=target.tolist(),max_correction=float(np.max(abs(x-raw))),
            min_root=min(q["root_singular"] for q in checks),min_horizontal=min(q["horizontal"] for q in checks),
            root_error=max(max(map(abs,q["root_residual"])) for q in checks))
        log("FOUR_PHYSICAL_GUARDS",**row);rows.append(dict(row,checks=checks))
        (out/"energy-support.json").write_text(json.dumps(rows))
        for r in checks:
            for q in [r["focal"],r["nest"]]:
                if not np.any(np.isclose(cfg["ys"],q[1],atol=.0003)):cfg["ys"].append(q[1])
                if not np.any(np.isclose(cfg["xs"],q[2],atol=.001)):cfg["xs"].append(q[2])
if __name__=="__main__":main()
