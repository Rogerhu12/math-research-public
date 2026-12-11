"""Change the physical cap by the low eigenvalues of both parity matrices with normalized waist traces."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
from scipy import sparse as sp
from scipy.interpolate import CubicSpline,BSpline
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

class Form:
    """Conforming zero-trace tensor product splines in physical normal angle."""
    def __init__(self,cfg,m,n):
        self.cfg=cfg
        self.radial_knots=np.array(cfg["knots"])
        self.angular_knots=np.linspace(0.,np.pi/2,n+1)
        self.u,w=quadrature(self.radial_knots,m)
        self.a,v=quadrature(self.angular_knots,m)
        self.weights=4*np.outer(w,v).ravel()
        self.grid=shape.Grid(cfg,self.u,self.a)
        def pair(kn,u,sl):
            T=BSpline(np.r_[[kn[0]]*5,kn,[kn[-1]]*5],np.eye(len(kn)+4)[:,sl],5)
            return [sp.csr_matrix(T(u,j)) for j in (0,1)]
        R,Ru=pair(self.radial_knots,self.u,slice(1,-1))
        self.homogeneous=[]
        for sl in [slice(1,None),slice(None,-1)]:
            V,D=pair(self.angular_knots,self.a,sl)
            self.homogeneous.append((sp.kron(R,D,format="csr"),sp.kron(Ru,V,format="csr")))
    def geometry(self,t,h):
        g=self.grid;g.object(t)
        H,U,A,B,C,AA=g.base+np.stack([q@h for q in g.ops])
        self.w=np.hypot(g.vertical[2],U)
        self.rho=H+AA;self.U=U;self.C=C
        if self.rho.min()<=0:raise ValueError("concave horizontal support")
        self.M=self.weights*self.w/self.rho
        self.L=self.weights*self.rho/self.w
        self.shift=C/self.rho
    def prepare(self,t,mode,k):
        K,S,_,jets=shape.a.s.oval(self.cfg,t,self.a)
        freq=2*np.arange(k)+1
        scale=np.sqrt(freq*np.pi)
        b0=np.sin(np.outer(S,freq)+mode*np.pi/2)/scale
        b1=np.cos(np.outer(S,freq)+mode*np.pi/2)*freq/scale*jets[0][:,None]/K
        u=self.u;lam=self.cfg["height"]*np.pi/(2*K)
        z=(1-u)/(1+(lam-1)*u)
        dz=-lam/(1+(lam-1)*u)**2
        base=z[:,None]**freq
        dbase=dz[:,None]*freq*z[:,None]**(freq-1)
        A=(base[:,None,:]*b1[None,:,:]).reshape(-1,k)
        U=(dbase[:,None,:]*b0[None,:,:]).reshape(-1,k)
        return A,U,mode
    def form(self,t,h,block,grad=False,matrix=False):
        self.geometry(t,h)
        va,vu,mode=block
        vd=vu-self.shift[:,None]*va
        A,U=self.homogeneous[mode]
        D=U-A.multiply(self.shift[:,None])
        M=A.T@A.multiply(self.M[:,None])+D.T@D.multiply(self.L[:,None])
        rhs=A.T@(self.M[:,None]*va)+D.T@(self.L[:,None]*vd)
        Z=sp.linalg.splu(M.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.).solve(-rhs)
        fa=va+A@Z;fd=vd+D@Z
        E=fa.T@(self.M[:,None]*fa)+fd.T@(self.L[:,None]*fd)
        E=(E+E.T)/2
        if matrix:return E
        spec,P=np.linalg.eigh(E)
        if not grad:return spec
        fa=fa@P;fd=fd@P
        pm=self.M[:,None]*fa**2;pl=self.L[:,None]*fd**2
        dr=(pl-pm+2*(self.L*self.shift)[:,None]*fd*fa)/self.rho[:,None]
        dc=-2*(self.L/self.rho)[:,None]*fd*fa
        du=(pm-pl)*(self.U/self.w**2)[:,None]
        O=self.grid.ops
        J=(O[0].T@dr+O[5].T@dr+O[1].T@du+O[4].T@dc)
        return spec,np.asarray(J).T

def stokes_window(forms,times):
    # Coefficients are ordered by physical sine and then physical cosine.
    k=len(forms[0][0])
    J=np.block([[np.zeros((k,k)),-np.eye(k)],[np.eye(k),np.zeros((k,k))]])
    C=[]
    for pair,t in zip(forms,times):
        phi=(2*np.arange(k)+1)*(np.pi/2*t)
        c=np.diag(np.cos(phi));s=np.diag(np.sin(phi))
        R=np.block([[c,-s],[s,c]])
        # Physical coefficients y have marked coefficients R y.
        E=R@sp.block_diag(pair).toarray()@R.T
        C.append(np.linalg.cholesky(E))
    out=[]
    for i,t in enumerate(times):
        for j,u in enumerate(times):
            W=np.linalg.solve(C[i],J)@np.linalg.inv(C[j].T)
            P,d,Q=np.linalg.svd(W)
            value=d[0]**2
            out.append(dict(times=[float(t),float(u)],error=float((value-1)/(value+1)),
                sigma=float(d[0]),left=np.linalg.solve(C[i].T,P[:,0]).tolist(),
                right=np.linalg.solve(C[j].T,Q[0]).tolist()))
    return max(out,key=lambda z:z["error"])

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
        o=Form(cfg,cfg["fine_order"],cfg["fine_panels"])
        values=CubicSpline(abscissas,x.reshape(n,p),axis=0)(times)
        rows=[];mat=[]
        for t,v in zip(times,values):
            h=fine.correct(v,t,target,B)[0]
            mat.append([o.form(t,h,o.prepare(t,m,cfg["test_traces"]),matrix=True) for m in [0,1]])
            rows.append(dict(time=float(t),values=[np.linalg.eigvalsh(E).tolist() for E in mat[-1]]))
        log("TWO_CLOCK_STOKES",**stokes_window(mat,times))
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
