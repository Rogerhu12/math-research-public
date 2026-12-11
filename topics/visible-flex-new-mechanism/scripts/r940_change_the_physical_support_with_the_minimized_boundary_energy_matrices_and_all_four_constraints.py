"""Harmonic interior moments with physical adjoints, flux bounds and four independent geometry constraints."""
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
        kn=np.array(cfg["knots"])
        refine=cfg.get("refine",1)
        self.radial_knots=np.r_[(kn[:-1,None]+np.outer(np.diff(kn),np.arange(refine)/refine)).ravel(),1.]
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

from scipy.special import eval_jacobi

def zernike(x,y,degree):
    # Even angular numbers, real parity. Zero angular number comes first.
    z=x+1j*y;q=x*x+y*y
    rows=[];dx=[];dy=[];indices=[]
    for m in range(0,degree+1,2):
        real=(z**m).real
        dz=m*z**(m-1) if m else 0*z
        for j in range(1 if m==0 else 0,(degree-m)//2+1):
            n=m+2*j
            scale=np.sqrt((1+(m!=0))*(1+n))
            p=scale*eval_jacobi(j,0,m,2*q-1)
            dp=scale*(j+m+1)*eval_jacobi(j-1,1,m+1,2*q-1) if j else 0*q
            rows.append(p*real)
            dx.append(p*dz.real+2*x*dp*real)
            dy.append(-p*dz.imag+2*y*dp*real)
            indices.append([m,n])
    return np.array(rows).T,np.array(dx).T,np.array(dy).T,indices

class PhysicalMoments(Form):
    def __init__(self,cfg,m,n):
        super().__init__(cfg,m,n)
        def value(kn,x,sl):
            T=BSpline(np.r_[[kn[0]]*5,kn,[kn[-1]]*5],np.eye(len(kn)+4)[:,sl],5)
            return sp.csr_matrix(T(x))
        R=value(self.radial_knots,self.u,slice(1,-1))
        self.val=[sp.kron(R,value(self.angular_knots,self.a,sl),format="csr")
                  for sl in [slice(1,None),slice(None,-1)]]
    def blocks(self,t,k):
        K,S,_,_=shape.a.s.oval(self.cfg,t,self.a)
        l=self.cfg["height"]*np.pi/(2*K)
        r=(1-self.u)/(1+(l-1)*self.u)
        return [(*self.prepare(t,mode,k),np.outer(r,np.sin(S+mode*np.pi/2)).ravel())
                for mode in [0,1]]
    def polar(self,block):
        va,vu,mode,base=block
        vd=vu-self.shift[:,None]*va
        A,U=self.homogeneous[mode]
        D=U-A.multiply(self.shift[:,None])
        mass=A.T@A.multiply(self.M[:,None])+D.T@D.multiply(self.L[:,None])
        rhs=A.T@(self.M[:,None]*va)+D.T@(self.L[:,None]*vd)
        chol=sp.linalg.splu(mass.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.)
        Z=chol.solve(-rhs)
        fa=va+A@Z;fd=vd+D@Z
        E=fa.T@(self.M[:,None]*fa)+fd.T@(self.L[:,None]*fd)
        E=(E+E.T)/2
        value=base+np.sqrt(np.pi)*(self.val[mode]@Z[:,0])
        return dict(mode=mode,fa=fa,fd=fd,E=E,Y=value,V=self.val[mode],A=A,D=D,chol=chol)
    def dform(self,fa,fd,ga,gd):
        m=self.M[:,None];l=self.L[:,None]
        cr=l*(fd*ga+gd*fa)
        diff=l*fd*gd-m*fa*ga
        return ((diff+cr*self.shift[:,None])/self.rho[:,None],
                -cr/self.rho[:,None],-diff*(self.U/self.w**2)[:,None])
    def pull(self,r,c,u):
        op=self.grid.ops
        return np.asarray(op[0].T@r+op[5].T@r+op[4].T@c+op[1].T@u).T
    def observe(self,t,h,blocks,degree,grad=False,info=False):
        self.geometry(t,h)
        sy,cx=[self.polar(b) for b in blocks]
        x,y=cx["Y"],sy["Y"]
        area=self.weights*self.w*self.rho
        frac=area/np.sum(area)
        V,Gx,Gy,indices=zernike(x,y,degree)
        obs=frac@V
        count=len(sy["E"])
        i,j=np.triu_indices(count)
        scale=np.where(i==j,1.,np.sqrt(2.))
        def tri(a):return scale*a[i,j]
        energy=np.r_[tri(sy["E"]-np.eye(count)),tri(cx["E"]-np.eye(count))]
        dx=np.sqrt(np.pi)*cx["fd"][:,0];dy=np.sqrt(np.pi)*sy["fd"][:,0]
        ax=np.sqrt(np.pi)*cx["fa"][:,0];ay=np.sqrt(np.pi)*sy["fa"][:,0]
        # Orientation is (angle, inward). Derivatives in the orthonormal frame.
        jac=(ax*dy-ay*dx)/(self.w*self.rho)
        if info:
            aa=(ax*ax+ay*ay)/self.rho**2
            bb=(dx*dx+dy*dy)/self.w**2
            ab=(ax*dx+ay*dy)/(self.rho*self.w)
            disc=np.hypot(.5*(aa-bb),ab)
            logratio=np.arcsinh(disc/np.maximum(jac,1.e-25))
            return dict(time=float(t),indices=indices,obs=obs.tolist(),
                eigen=[np.linalg.eigvalsh(o["E"]).tolist() for o in [sy,cx]],
                energy=float((sy["E"][0,0]+cx["E"][0,0])/2-1),
                min_jac=float(jac.min()),max_r=float(np.hypot(x,y).max()),
                log_ratio=float(logratio.max()),area=float(np.sum(area)))
        if not grad:return energy,obs
        T=frac[:,None]*(V-obs[None,:])
        dr=T/self.rho[:,None];du=T*(self.U/self.w**2)[:,None];dc=np.zeros_like(dr)
        forms=[]
        for o,dy0 in [(sy,Gy),(cx,Gx)]:
            B=o["chol"].solve(o["V"].T@(frac[:,None]*dy0))
            D=self.dform(np.sqrt(np.pi)*o["fa"][:,0:1],np.sqrt(np.pi)*o["fd"][:,0:1],o["A"]@B,o["D"]@B)
            dr-=D[0];dc-=D[1];du-=D[2]
            D=self.dform(o["fa"][:,i],o["fd"][:,i],o["fa"][:,j],o["fd"][:,j])
            forms.append(scale[:,None]*self.pull(*D))
        return energy,obs,np.vstack(forms),self.pull(dr,dc,du)

def upper_primitive(order,kn,rows):
    # Integration from each GL node to the upper endpoint, then over all
    # remaining radial cells. The solved fields are kept on their Gauss grid.
    x,w=np.polynomial.legendre.leggauss(order)
    Z=np.polynomial.legendre.legvander(x,order-1)
    prim=np.polynomial.legendre.legint(np.eye(order),axis=0)
    B=(np.ones((order,order+1))-np.polynomial.legendre.legvander(x,order))@prim@np.linalg.inv(Z)
    h=.5*np.diff(kn)
    Y=rows.reshape(len(h),order,-1)
    allcells=np.einsum("ijk,j,i->ik",Y,w,h)
    more=np.cumsum(allcells[::-1],axis=0)[::-1]-allcells
    result=np.einsum("ij,ljk,l->lik",B,Y,h)+more[:,None,:]
    return result.reshape(rows.shape)

def flux_report(o,t,h,order):
    # Reconstruct the full adjoints for the unnormalized moment integral Re z^2.
    o.geometry(t,h)
    forms=[o.polar(b) for b in o.blocks(t,1)]
    W=o.w*o.rho
    raw=W*o.weights
    L=o.rho/o.w;M=1/L
    def primitive(f):return upper_primitive(order,o.radial_knots,f)
    C2=4*np.sum((o.weights*((o.w**2+o.C**2)/W)*primitive(W)).reshape(len(o.u),-1),axis=0)
    _,weights=quadrature(o.angular_knots,order)
    C2=C2/(16*weights)
    def spline(kn,u,sl):
        P=BSpline(np.r_[[kn[0]]*5,kn,[kn[-1]]*5],np.eye(len(kn)+4)[:,sl],5)
        return [sp.csr_matrix(P(u,j)) for j in (0,1)]
    R,Ru=spline(o.radial_knots,o.u,slice(None,-1))
    report=[];err=[];moment=[];corr=[];energy=[]
    for i,d in enumerate(forms):
        Y=d["Y"];sign=-1 if i==0 else 1
        g=sign*2*Y;moment.append(float(raw@(g*Y)/2))
        qa=np.sqrt(np.pi)*d["fa"][:,0]
        qd=np.sqrt(np.pi)*d["fd"][:,0]
        energy.append(float(o.M@(qa**2)+o.L@(qd**2)))
        adj=d["chol"].solve(d["V"].T@(raw*g))
        ba=d["A"]@adj;bd=d["D"]@adj
        corr.append(float(o.M@(qa*ba)+o.L@(qd*bd)))
        # Opposite scalar parity across both mirrors, free boundary value.
        V,Va=spline(o.angular_knots,o.a,slice(None,-1) if i==0 else slice(1,None))
        A=sp.kron(R,Va,format="csr")
        D=sp.kron(Ru,V,format="csr")-A.multiply(o.shift[:,None])
        op=A.T@A.multiply(o.M[:,None])+D.T@D.multiply(o.L[:,None])
        q=primitive(W*g)
        r=np.column_stack([L*qd,L*bd-q])
        s=np.column_stack([M*qa,M*ba-o.shift*q])
        rhs=A.T@(o.M[:,None]*r)-D.T@(o.L[:,None]*s)
        sol=sp.linalg.splu(op.tocsc(),permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0.).solve(rhs)
        defect=o.M@((r-A@sol)**2)+o.L@((s+D@sol)**2)
        err.append(defect)
    r,b=np.sqrt(np.sum(err,axis=0));C=np.sqrt(np.max(C2))
    return dict(time=float(t),physical=float(sum(moment)),correction=float(sum(corr)),
                marked=float(np.cos(t*np.pi)*(sum(moment)-sum(corr))),area=float(np.sum(raw)),
                energy=float(sum(energy)),C=float(C),r=float(r),b=float(b),
                quadratic=float(b*r+C*C*r*r))

def flux_pair(u,v):
    rhs=max(abs(u["marked"]-v["marked"])-u["quadratic"]-v["quadratic"],0.)
    def upper(e):
        return 2*e/(1-e)*v["area"]+4*e/np.sqrt(1-e*e)*np.sqrt(u["area"]*v["energy"])*u["C"]
    p=0.;q=.95
    for i in range(60):
        m=.5*(p+q)
        if upper(m)<rhs:p=m
        else:q=m
    return dict(times=[u["time"],v["time"]],observed=float(rhs),one_ppm=float(upper(.000001)),estimate=float(p))

# Independent area, mean integral and one common physical mirror length.
TIES=np.eye(3)[[0,1,2,2]]
def tied(target,x):
    return target+TIES@x[-3:]

class Family:
    def __init__(self,cfg,grid,times,abscissas,integral,B,target,raw):
        self.cfg=cfg;self.grid=grid;self.times=times;self.integral=integral;self.B=B;self.target=target
        self.P=CubicSpline(abscissas,np.eye(len(abscissas)),axis=0)(times)
        self.raw=np.r_[raw,np.zeros(3)];self.p=B.shape[0]
        self.n=self.N=grid.n*len(times)
        self.warm=[None]*len(times)
        self.energy=PhysicalMoments(cfg,cfg["radial_quadrature"],cfg["angular_quadrature"])
        self.blocks=[self.energy.blocks(t,cfg["traces"]) for t in times]
        freq=2*np.arange(cfg["modes"]+1)
        self.price=np.tile(cfg["stay"]*(1+freq*freq),len(raw)//len(freq))
        self.price=np.r_[self.price,np.array(cfg["scalar_price"])]
        half=cfg["degree"]//2
        self.mw=np.array([cfg["low_price"].get(str(m)+","+str(n),1.)
            for m in range(2,2*half+1,2) for n in range(m,2*half+1,2)])
        i,j=np.triu_indices(cfg["traces"])
        self.ew=np.tile(np.where((i==0)&(j==0),cfg["principal_price"],np.where(i==0,cfg["coupled_price"],1.)),2)
    def evaluate(self,x,jac=False):
        p=self.p;cfg=self.cfg
        e=self.price*(x-self.raw);cost=float(e@e);peak=0.
        if jac:H=np.diag(self.price*self.price);gradient=self.price*e
        radial=[];radjac=[]
        physical=[];physjac=[]
        temporal=self.price[:p]/self.cfg["stay"]*self.cfg["time_price"]
        count=cfg["degree"]//2
        for i,t in enumerate(self.times):
            b=self.P[i]
            v=b@x[:-3].reshape(-1,p)
            h,lam,J,M,err=self.integral.correct(v,t,tied(self.target,x),self.B,self.warm[i])
            self.warm[i]=lam
            physical.append(temporal*h)
            z=self.grid.object(t)
            val=z.evaluate(h,jac)
            if jac:r,A=val
            else:r=val
            B=self.energy.observe(t,h,self.blocks[i],cfg["degree"],jac)
            en,obs=B[:2];we=cfg["energy_price"];wa=cfg["moment_price"];wr=cfg["radial_price"]
            radial.append(wr*obs[:count])
            we=we*self.ew;wa=wa*self.mw
            r=np.concatenate([r,we*en,wa*obs[count:]])
            peak=max(peak,float(np.max(abs(r))));cost+=float(r@r)
            if not jac:continue
            A=sp.vstack([A,we[:,None]*B[2],wa[:,None]*B[3][count:]],format="csr")
            projection=np.linalg.solve(M,J)
            U=self.B@np.linalg.solve(M,TIES)
            C=temporal[:,None]*(np.eye(p)-self.B@projection)
            physjac.append(np.hstack([q*C for q in b]+[temporal[:,None]*U]))
            Y=B[3][:count]
            V=wr*(Y-(Y@self.B)@projection)
            radjac.append(np.hstack([c*V for c in b]+[wr*(Y@U)]))
            nz=np.flatnonzero(abs(r)>1.e-12)
            mat=np.zeros((p+3,p+3));g=np.zeros(p+3)
            for l in range(0,len(nz),4096):
                pick=nz[l:l+4096]
                T=A[pick].toarray()
                T=np.hstack([T-(T@self.B)@projection,T@U])
                mat+=T.T@T;g+=T.T@r[pick]
            for j,c in enumerate(b):
                if c==0:continue
                I=slice(j*p,(j+1)*p)
                gradient[I]+=c*g[:p]
                H[I,-3:]+=c*mat[:p,-3:];H[-3:,I]+=c*mat[-3:,:p]
                for l,d in enumerate(b):
                    if d!=0:H[I,l*p:(l+1)*p]+=c*d*mat[:p,:p]
            gradient[-3:]+=g[-3:];H[-3:,-3:]+=mat[-3:,-3:]
        rr=(np.stack(physical)-np.mean(physical,axis=0)).ravel()
        cost+=float(rr@rr);peak=max(peak,float(np.max(abs(rr))))
        if jac:
            G=np.vstack(np.stack(physjac)-np.mean(physjac,axis=0))
            H+=G.T@G;gradient+=G.T@rr
        residual=np.vstack(radial)-np.mean(radial,axis=0)
        cost+=float(np.sum(residual**2));peak=max(peak,float(np.max(abs(residual))))
        if jac:
            T=np.vstack(np.stack(radjac)-np.mean(radjac,axis=0))
            H+=T.T@T;gradient+=T.T@residual.ravel()
            return cost,peak,gradient,H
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
    assert np.max(abs(target-data["target"]))<1.e-8
    raw=X[k+1:k+1+n*p].copy();x=np.r_[raw.copy(),np.zeros(3)]
    rows=[]
    def save(file,z,**kw):
        full=X.copy();full[k+1:k+1+n*p]=z[:-3]
        temp=out/"repair.tmp"
        with temp.open("wb") as handle:
            np.savez_compressed(handle,X=full,B4=B,target=tied(target,z),first_target=target,three=z[-3:],seed=data["seed"],
                physical_times=abscissas,scalar_times=data["scalar_times"],angle_modes=data["angle_modes"],**kw)
        temp.replace(file)
        return hashlib.sha256(file.read_bytes()).hexdigest()
    def test(x,times,m,n,tag):
        o=PhysicalMoments(dict(cfg,refine=cfg["repeat_refine"] if tag.endswith("refined") else 2),m,n)
        controls=CubicSpline(abscissas,x[:-3].reshape(len(abscissas),p),axis=0)(times)
        rows=[];dual=[]
        for t,v in zip(times,controls):
            h=fine.correct(v,t,tied(target,x),B)[0]
            row=o.observe(t,h,o.blocks(t,cfg["test_traces"]),cfg["test_degree"],info=True)
            rows.append(row)
            if t in (0.,.5,1.):dual.append(flux_report(o,t,h,m))
        log("MOMENT_FLUX",sample=tag,panels=n,order=m,dual=dual,
            pairs=[flux_pair(u,v) for u in dual for v in dual if u["time"]!=v["time"]])
        idx=rows[0]["indices"]
        Z=np.array([r["obs"] for r in rows])
        radial=cfg["test_degree"]//2
        diff=Z.copy()
        diff[:,:radial]-=Z[:,:radial].mean(axis=0)[None,:]
        loc=np.unravel_index(np.argmax(abs(diff)),diff.shape)
        k=idx.index([2,2]);m2=Z[:,k]/np.sqrt(6)*np.exp(-1j*np.pi*np.array(times))
        diameter=np.max(abs(m2[:,None]-m2[None,:]))
        log("HARMONIC_AREA_CHECK",sample=tag,order=m,panels=n,
            max_angular=float(np.max(abs(diff[:,radial:]))),max_radial=float(np.max(abs(diff[:,:radial]))),
            peak=[float(times[loc[0]]),idx[loc[1]]],marked_second_diameter=float(diameter),rows=rows)
        return rows
    first=test(x,np.arange(5)/4,cfg["fine_order"],cfg["fine_panels"],"input")
    test(x,np.array([0.,.5,1.]),cfg["repeat_order"],cfg["repeat_panels"],"input_refined")
    for j,stage in enumerate(cfg["schedule"]):
        cfg.update(stage)
        y=np.unique(np.r_[a.s.hits(np.array(cfg["knots"]),cfg["off"]),cfg["ys"]])
        theta=np.unique(np.r_[0.,np.pi/2,(np.arange(cfg["angles"])+cfg["shift"])*np.pi/(2*cfg["angles"]),cfg["xs"]])
        o=Family(cfg,Grid(cfg,y,theta),cfg["times"],abscissas,integral,B,target,raw)
        def checkpoint(v,iteration,cost,mu):
            sha=save(out/"moment-live.npz",v,stage=j,iteration=iteration,cost=cost,mu=mu)
            log("PHYSICAL_CHECKPOINT",stage=j,iteration=iteration,cost=cost,mu=mu,sha=sha)
        if j==0:
            probe=np.random.default_rng(1237).normal(size=p);probe/=np.linalg.norm(probe)
            h=fine.correct(raw[:p],0.,target,B)[0]
            def obs(u,b=False):return o.energy.observe(0.,u,o.blocks[0],cfg["degree"],b)
            q=obs(h,True)
            exact=np.vstack(q[2:])@probe
            rows=[]
            for eps in [3.e-7,1.e-7,1.e-8,1.e-9]:
                fd=(np.concatenate(obs(h+eps*probe))-np.concatenate(obs(h-eps*probe)))/(2*eps)
                rows.append(dict(step=eps,all=float(np.linalg.norm(fd-exact)/np.linalg.norm(exact)),
                    area=float(np.linalg.norm((fd-exact)[len(q[0]):])/np.linalg.norm(exact[len(q[0]):]))))
            log("HARMONIC_ADJOINT",rows=rows)
            if min(a["area"] for a in rows)>.0001:raise ValueError("physical moment adjoint")
        if j==0:
            check=o.evaluate(x,True)
            v=np.zeros_like(x);v[-3:]=[.45,.38,-.71]
            predicted=float(2*check[2]@v)
            full=[]
            for eps in [3.e-6,3.e-7,3.e-8]:
                fd=(o.evaluate(x+eps*v)[0]-o.evaluate(x-eps*v)[0])/(2*eps)
                full.append([float(fd),float(abs(fd-predicted)/max(abs(predicted),1.))])
            log("COMMON_MOTION_ADJOINT",prediction=predicted,errors=full)
            if min(a[1] for a in full)>.0003:raise ValueError("common-scale derivative")
        o.checkpoint=checkpoint
        checkpoint(x,0,float(o.evaluate(x)[0]),cfg["mu"])
        x=driver.clock.solve(o,x)
        o.evaluate(x)
        gamma=np.linalg.lstsq(o.P,np.stack(o.warm),rcond=None)[0]
        x=np.r_[(x[:-3].reshape(n,p)+gamma@B.T).ravel(),x[-3:]]
        log("MOMENT_REPRESENTATIVE",initial=float(np.max(abs(np.stack(o.warm)))),
            remaining=float(np.max(abs(np.stack(o.warm)-o.P@gamma))))
        del o
        clocks=np.arange(cfg["slabs"]+1)/cfg["slabs"]
        checks,values,roots=independent(cfg,x[:-3],abscissas,fine,B,tied(target,x),clocks)
        sha=save(out/f"moment-support-{j}.npz",x,restored=values,times=clocks,lambdas=roots,quad=np.array([28,104]))
        peak=max(checks,key=lambda q:q["focal"][0]);tmax=max(checks,key=lambda q:q["nest"][0])
        row=dict(stage=j,sha=sha,initial=checks[0],last=checks[-1],worst=peak,worst_nest=tmax,
            target=tied(target,x).tolist(),max_correction=float(np.max(abs(x[:-3]-raw))),
            min_root=min(q["root_singular"] for q in checks),min_horizontal=min(q["horizontal"] for q in checks),
            root_error=max(max(map(abs,q["root_residual"])) for q in checks))
        log("FOUR_PHYSICAL_GUARDS",**row)
        observations=test(x,np.arange(9)/8,cfg["fine_order"],cfg["fine_panels"],f"stage-{j}")
        if j+1==len(cfg["schedule"]):
            test(x,np.array([0.,.5,1.]),cfg["repeat_order"],cfg["repeat_panels"],"output_refined")
        rows.append(dict(row,checks=checks,observations=observations))
        (out/"area-moment.json").write_text(json.dumps(rows))
        for r in checks:
            for q in [r["focal"],r["nest"]]:
                if not np.any(np.isclose(cfg["ys"],q[1],atol=.0003)):cfg["ys"].append(q[1])
                if not np.any(np.isclose(cfg["xs"],q[2],atol=.001)):cfg["xs"].append(q[2])
if __name__=="__main__":main()
