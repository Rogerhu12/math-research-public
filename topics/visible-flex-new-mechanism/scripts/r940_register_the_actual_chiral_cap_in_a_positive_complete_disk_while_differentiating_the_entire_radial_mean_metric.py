"""Positive complete material registration of the actual returned chiral cap.

The image and protected position two-jet are unchanged. Each already accepted
material layer is restored exactly before adding a new separately positive map. The comparison is the
complete radial mean of all three pulled-back Gram entries, differentiated
including its own variation. This is a construction variable, not a frozen-g
time-family certificate. The clamped material basis and global Lipschitz bound
follow the actual 8ebd1ea9 sphere-map implementation, with a different physical
surface, radial coordinate and complete variable comparison-metric derivative.
"""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import r940_recover_the_whole_spectral_chiral_cap_by_pole_regular_cartesian_minimax as parent

TAU=2*np.pi

class Material:
    def __init__(self,n,m):
        self.n=n;self.m=m
        self.mod=np.repeat(2*np.arange(m+1),2)[1:]
        self.sine=np.arange(len(self.mod))%2==0;self.sine[0]=False
        self.kn=np.r_[[0.]*5,np.linspace(0,1,n+1),[1.]*5]
        self.r=BSpline(self.kn,np.eye(len(self.kn)-6),5)
        self.nr=len(self.kn)-12;self.nk=self.nr*len(self.mod);self.nc=2*self.nk

    def fields(self,x,u):
        a=self.r(x)[:,3:-3];ap=self.r(x,1)[:,3:-3]
        e=np.exp(1j*np.outer(u,self.mod))*np.where(self.sine,-1j,1)
        full=lambda a,w:(a[:,:,None]*w[:,None,:]).reshape(len(x),-1)
        return full(a,e.real),full(ap,e.real),full(a,(1j*self.mod*e).real)

    def jets(self,x,u):
        a=[self.r(x,k)[:,3:-3] for k in range(3)]
        e=np.exp(1j*np.outer(u,self.mod))*np.where(self.sine,-1j,1)
        angular=(e.real,(1j*self.mod*e).real,(-self.mod**2*e).real)
        full=lambda p,q:(p[:,:,None]*q[:,None,:]).reshape(len(x),-1)
        return tuple(full(a[i],angular[j]) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)))

    def lip(self,z):
        C=np.pad(z.reshape(2,self.nr,len(self.mod)),((0,0),(3,3),(0,0)))
        dx=5*np.diff(C,axis=1)/(self.kn[6:-1]-self.kn[1:-6])[None,:,None]
        bound=(np.abs(dx).sum(axis=2).max(axis=1)+TAU*(np.abs(C)*self.mod[None,None,:]).sum(axis=2).max(axis=1)).max()
        return float(np.nextafter(float(bound)*(1+1e-11)+1e-13,np.inf))

    def certified_lip(self,z):
        from decimal import Decimal,localcontext,ROUND_CEILING
        C=np.pad(z.reshape(2,self.nr,len(self.mod)),((0,0),(3,3),(0,0)))
        with localcontext() as ctx:
            ctx.prec=90;ctx.rounding=ROUND_CEILING
            D=Decimal.from_float;K=[D(float(t)) for t in self.kn];tau=D(float(TAU));five=Decimal(5)
            bounds=[]
            for component in C:
                co=[[D(float(v)) for v in row] for row in component];dx=[];du=[]
                for i in range(len(co)-1):
                    den=ctx.next_minus(ctx.subtract(K[i+6],K[i+1]))
                    row=Decimal(0)
                    for a,b in zip(co[i],co[i+1]):
                        diff=max(ctx.subtract(a,b),ctx.subtract(b,a))
                        row=ctx.add(row,ctx.divide(ctx.multiply(five,diff),den))
                    dx.append(row)
                for row in co:
                    val=Decimal(0)
                    for a,m in zip(row,self.mod):val=ctx.add(val,ctx.multiply(abs(a),Decimal(int(m))))
                    du.append(ctx.multiply(tau,val))
                bounds.append(ctx.add(max(dx),max(du)))
            result=max(bounds)
            if result>=Decimal(1):raise ArithmeticError(("the exact coefficient contraction bound failed",str(result)))
            return str(result)

class ActualWorld:
    def __init__(self,seed,directions,z):
        self.seed=seed;self.d=directions;self.z=z
        self.b=seed.b;self.width=1-self.b
        self.ids=[np.flatnonzero(directions.axes==a) for a in range(3)]

    def jets(self,x,u):
        x=np.asarray(x);u=np.asarray(u)
        if np.any(x<0) or np.any(x>=1):raise ArithmeticError("material left the protected polar chart")
        y=self.b+self.width*x;t=np.arccos(y);pieces=[]
        for start in range(0,len(x),384):
            sl=slice(start,start+384);F=self.seed.jets(t[sl],u[sl])
            B=self.d.basis(t[sl],u[sl])
            for a,ids in enumerate(self.ids):F[:,:,a]+=B[:,:,ids]@self.z[ids]
            pieces.append(F)
        F=np.concatenate(pieces,axis=1)
        sn=np.sin(t);tx=-self.width/sn;txx=-self.width**2*y/sn**3
        return np.stack((F[0],F[1]*tx[:,None],F[2],
            F[3]*tx[:,None]**2+F[1]*txx[:,None],F[4]*tx[:,None],F[5]))


class RegisteredWorld:
    """An actual prior positive map is part of the next literal position field."""
    def __init__(self,world,material,coefficients):
        self.world=world;self.m=material;self.c=np.asarray(coefficients)
        self.z=world.z

    def jets(self,x,u):
        pieces=[];k=self.m.nk;da=self.c[:k];db=self.c[k:]
        for start in range(0,len(x),768):
            xx=np.asarray(x[start:start+768]);uu=np.asarray(u[start:start+768])
            B,D,E,DD,DE,EE=self.m.jets(xx,uu)
            X=xx+B@da;U=uu+TAU*(B@db)
            Xx=1+D@da;Xu=E@da;Ux=TAU*(D@db);Uu=1+TAU*(E@db)
            Xxx=DD@da;Xxu=DE@da;Xuu=EE@da
            Uxx=TAU*(DD@db);Uxu=TAU*(DE@db);Uuu=TAU*(EE@db)
            F=self.world.jets(X,U);a,b,c,d,e=F[1:]
            scale=lambda q,v:q*v[:,None]
            out=np.stack((F[0],
                scale(a,Xx)+scale(b,Ux),scale(a,Xu)+scale(b,Uu),
                scale(c,Xx**2)+2*scale(d,Xx*Ux)+scale(e,Ux**2)+scale(a,Xxx)+scale(b,Uxx),
                scale(c,Xx*Xu)+scale(d,Xx*Uu+Xu*Ux)+scale(e,Ux*Uu)+scale(a,Xxu)+scale(b,Uxu),
                scale(c,Xu**2)+2*scale(d,Xu*Uu)+scale(e,Uu**2)+scale(a,Xuu)+scale(b,Uuu)))
            pieces.append(out)
        return np.concatenate(pieces,axis=1)

class Grid:
    def __init__(self,world,material,shape,offset):
        nr,nu=shape;self.world=world;self.m=material
        self.radial=np.r_[0.,(np.arange(nr)+offset[0])/nr,1-1.e-6]
        self.angular=TAU*(np.arange(nu)+offset[1])/nu
        self.x=np.repeat(self.radial,nu);self.u=np.tile(self.angular,len(self.radial))
        self.shape=(len(self.radial),nu);self.B,self.D,self.E=material.fields(self.x,self.u)
        F=world.jets(self.x,self.u)
        mean=lambda q:np.repeat(q.reshape(self.shape).mean(axis=1),nu)
        self.sc=np.sqrt(np.column_stack((mean(np.sum(F[1]**2,axis=1)),mean(np.sum(F[2]**2,axis=1)))))
        if not np.isfinite(self.sc).all() or np.min(self.sc)<=0:raise ArithmeticError("invalid true polar normalization")

    def state(self,z):
        k=self.m.nk;da=z[:k];db=z[k:]
        X=self.x+self.B@da;U=self.u+TAU*(self.B@db)
        Xx=1+self.D@da;Xu=self.E@da;Ux=TAU*(self.D@db);Uu=1+TAU*(self.E@db)
        F=self.world.jets(X,U)
        A=(F[1]*Xx[:,None]+F[2]*Ux[:,None])/self.sc[:,0,None]
        B=(F[1]*Xu[:,None]+F[2]*Uu[:,None])/self.sc[:,1,None]
        Q=np.stack((A,B),axis=2);G=Q.swapaxes(1,2)@Q
        H=G.reshape(*self.shape,2,2).mean(axis=1)
        W=np.repeat(np.linalg.inv(np.linalg.cholesky(H)),self.shape[1],axis=0)
        lam,V=np.linalg.eigh(W@G@W.swapaxes(1,2));vectors=W.swapaxes(1,2)@V
        vals=np.stack((1-lam[:,0],lam[:,1]-1))
        j=int(np.max(vals,axis=0).argmax())
        meta={"peak":float(vals.max()),"rms":float(np.sqrt(np.mean((lam-1)**2))),
              "spectrum":[float(lam.min()),float(lam.max())],
              "worst_material_x_u":[float(self.x[j]),float(self.u[j])],
              "comparison_positive":float(np.linalg.eigvalsh(H).min()),"points":len(self.x)}
        return vals,meta,(F,A,B,Xx,Xu,Ux,Uu,lam,vectors)

    def rows(self,state):
        F,A,B,Xx,Xu,Ux,Uu,lam,V=state;nu=self.shape[1]
        dot=lambda a,b:np.einsum("ij,ij->i",a,b)
        for start in range(0,len(self.x),nu):
            sl=slice(start,start+nu);Phi=self.B[sl];D=self.D[sl];E=self.E[sl]
            fy,fu,fyy,fyu,fuu=F[1:,sl]
            k=self.m.nk;dG=[]
            for target,other,axis in ((A,A,0),(A,B,1),(B,B,2)):
                aa=target[sl];bb=other[sl]
                if axis==0:
                    rowa=2*(dot(aa,fyy*Xx[sl,None]+fyu*Ux[sl,None])[:,None]*Phi+dot(aa,fy)[:,None]*D)/self.sc[sl,0,None]
                    rowb=2*TAU*(dot(aa,fyu*Xx[sl,None]+fuu*Ux[sl,None])[:,None]*Phi+dot(aa,fu)[:,None]*D)/self.sc[sl,0,None]
                elif axis==2:
                    rowa=2*(dot(aa,fyy*Xu[sl,None]+fyu*Uu[sl,None])[:,None]*Phi+dot(aa,fy)[:,None]*E)/self.sc[sl,1,None]
                    rowb=2*TAU*(dot(aa,fyu*Xu[sl,None]+fuu*Uu[sl,None])[:,None]*Phi+dot(aa,fu)[:,None]*E)/self.sc[sl,1,None]
                else:
                    rowa=(dot(bb,fyy*Xx[sl,None]+fyu*Ux[sl,None])[:,None]*Phi+dot(bb,fy)[:,None]*D)/self.sc[sl,0,None]
                    rowa+=(dot(aa,fyy*Xu[sl,None]+fyu*Uu[sl,None])[:,None]*Phi+dot(aa,fy)[:,None]*E)/self.sc[sl,1,None]
                    rowb=TAU*(dot(bb,fyu*Xx[sl,None]+fuu*Ux[sl,None])[:,None]*Phi+dot(bb,fu)[:,None]*D)/self.sc[sl,0,None]
                    rowb+=TAU*(dot(aa,fyu*Xu[sl,None]+fuu*Uu[sl,None])[:,None]*Phi+dot(aa,fu)[:,None]*E)/self.sc[sl,1,None]
                dG.append(np.column_stack((rowa,rowb)))
            a,b,c=dG;am,bm,cm=[q.mean(axis=0) for q in dG];result=[]
            for channel,sign in ((0,-1.),(1,1.)):
                p=V[sl,0,channel,None];q=V[sl,1,channel,None];lv=lam[sl,channel,None]
                result.append(sign*(p*p*(a-lv*am)+2*p*q*(b-lv*bm)+q*q*(c-lv*cm)))
            yield sl,np.stack(result)

    def price(self,z,der=False):
        vals,meta,data=self.state(z)
        if not der:return meta
        n=self.m.nc;H=np.zeros((n,n));q=np.zeros(n);active=[]
        for sl,J in self.rows(data):
            for rows,e in zip(J,vals[:,sl]):
                H+=rows.T@rows;q+=rows.T@e
                hot=np.argsort(e)[-min(12,len(e)):]
                active.extend((float(e[j]),rows[j].copy()) for j in hot)
        N=vals.size
        return meta,H/N,q/N,sorted(active,key=lambda a:-a[0])[:1200]

def direction(H,q,active,trust):
    import clarabel
    n=len(q);V=np.vstack([j for _,j in active]);e=np.array([v for v,_ in active])
    s=trust/np.maximum(1,np.sqrt(np.diag(H)));D=sparse.diags(s)
    Q=D@sparse.csc_matrix(H)@D+5.e-5*sparse.eye(n)
    h=sparse.block_diag((Q,sparse.csc_matrix((1,1))),format="csc")
    c=np.r_[q*s,.8];E=sparse.eye(n,format="csc")
    M=sparse.vstack((sparse.hstack((sparse.csc_matrix(V)@D,-np.ones((len(e),1)))),
        sparse.hstack((E,np.zeros((n,1)))),sparse.hstack((-E,np.zeros((n,1))))),format="csc")
    opts=clarabel.DefaultSettings();opts.verbose=False
    sol=clarabel.DefaultSolver(h,c,M,np.r_[-e,np.ones(2*n)],[clarabel.NonnegativeConeT(len(e)+2*n)],opts).solve()
    if str(sol.status) not in ("Solved","AlmostSolved"):return None,{"status":str(sol.status)}
    return s*np.asarray(sol.x[:-1]),{"status":str(sol.status),"predicted":float(sol.x[-1])}

def derivative_gate(world,m):
    grid=Grid(world,m,(9,47),(.419,.237));z=np.zeros(m.nc)
    v=np.cos(.371*np.arange(m.nc)+.219);v*=.05/np.linalg.norm(v)
    h=2.e-5;value,meta,data=grid.state(z)
    expected=np.empty_like(value)
    for sl,J in grid.rows(data):expected[:,sl]=J@v
    plus=grid.state(z+h*v)[0];minus=grid.state(z-h*v)[0]
    error=float(np.max(abs((plus-minus)/(2*h)-expected))/(1+np.max(abs(expected))))
    if error>2.e-5:raise ArithmeticError(("complete variable-mean material derivative",error))
    ret={"full_two_eigenvalue_and_mean_metric_relative_fd_error":error,
         "protected_basis_max":float(max(abs(q[:47]).max() for q in (grid.B,grid.D,grid.E))),
         "scope":"actual physical surface, complete angular comparison mean derivative"}
    print("ACTUAL_MATERIAL_MEAN_METRIC_GATE "+json.dumps(ret),flush=True);return ret

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);started=time.perf_counter()
    names=[cfg["new_core_member_name"],"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",cfg["physical_parent_member_name"]]
    paths=[next(root.rglob(name)) for name in names]
    digests=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
    if digests!=[cfg["new_core_member_sha"],cfg["parent_member"],cfg["physical_parent_member"]]:raise ArithmeticError(("actual world identity",digests))
    if cfg["new_frequency"]!=7:raise ArithmeticError("the original body frequency is frozen at seven")
    meta=dict(np.load(paths[0]));meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.]);meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,np.load(paths[1]),cfg);saved=np.load(paths[2])
    dirs=parent.Directions(seed.b,int(saved["radial_basis"]),int(saved["frequency"]),int(saved["degree"]))
    world=ActualWorld(seed,dirs,saved["physical_coefficients"])
    m=Material(*cfg["material_basis"]);oldlayers=[];oldcert=[];material_parent=None
    if cfg.get("inherited_map_member"):
        f=next(root.rglob(cfg["inherited_map_member"]));material_parent=hashlib.sha256(f.read_bytes()).hexdigest()
        if material_parent!=cfg["inherited_map_sha256"]:raise ArithmeticError("wrong actual material parent")
        data=np.load(f,allow_pickle=False)
        if str(data["actual_physical_parent"])!=cfg["physical_parent_member"]:raise ArithmeticError("another physical image")
        if not np.array_equal(data["physical_coefficients"],world.z):raise ArithmeticError("physical coefficients changed in the saved map")
        if not np.array_equal(data["material_basis"],np.asarray(cfg["material_basis"])):raise ArithmeticError("different inherited material basis")
        layers=data["composed_material_layers"] if "composed_material_layers" in data else data["material_coefficients"][None,:]
        if layers.ndim!=2 or layers.shape[1]!=m.nc:raise ArithmeticError("invalid actual composed material field")
        for layer in layers:
            oldlayers.append(layer.copy());oldcert.append(m.certified_lip(layer))
            world=RegisteredWorld(world,m,layer)
        print("ACTUAL_RESTORED_POSITIVE_LAYERS "+json.dumps({"member":material_parent,"layers":len(oldlayers),"certified_layer_bounds":oldcert}),flush=True)
    z=np.zeros(m.nc);gate=derivative_gate(world,m)
    work=Grid(world,m,cfg["material_work"],(.317,.719))
    guard=Grid(world,m,cfg["material_guard"],(.783,.193))
    previous=[work.price(z),guard.price(z)];initial=previous
    if material_parent:
        error=max(abs(v["peak"]-e) for v,e in zip(previous,cfg["inherited_work_guard_peaks"]))
        if error>5.e-8:raise ArithmeticError(("same actual composed-start price mismatch",error))
    identity={"actual_members":dict(zip(names,digests)),"material_basis":cfg["material_basis"],
              "comparison":"complete radial mean of pulled-back full Gram; not a frozen time-family metric",
              "scope":"same actual image and protected seam two-jet; no new tube certificate",
              "inherited_material_parent":material_parent,"inherited_positive_layers":len(oldlayers),"inherited_layer_bounds":oldcert}
    print("ACTUAL_MATERIAL_START "+json.dumps({"identity":identity,"prices":initial}),flush=True)
    accepted=[];trials=[];trust=cfg["material_trust"]
    def save(name,coeff):
        p=out/(name+".npz")
        np.savez_compressed(p,material_coefficients=coeff,material_basis=cfg["material_basis"],
            composed_material_layers=np.vstack([*oldlayers,coeff]),
            state_role="new-layer-direction" if "direction" in name else "actual-composed-map",
            physical_coefficients=world.z,radial_basis=dirs.n,frequency=dirs.frequency,degree=dirs.degree,
            actual_physical_parent=cfg["physical_parent_member"],core=digests[0],original=digests[1])
        return {"name":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size}
    save("actual-material-start",z)
    for step in range(cfg["material_steps"]):
        obj=work if step<8 else guard
        met,H,q,active=obj.price(z,True);dz,pred=direction(H,q,active,trust)
        if dz is None:trials.append({"step":step,**pred});break
        proposal=save("actual-material-direction-%03d"%step,dz);ok=False
        for half in range(11):
            a=2.**-half;candidate=z+a*dz;lip=m.lip(candidate)
            row={"step":step,"half":half,"fraction":a,"lip_bound":lip,"proposal":pred,"direction":proposal}
            if lip<cfg["material_lip_ceiling"]:
                prices=[work.price(candidate),guard.price(candidate)];row["prices"]=prices
                ok=all(p["peak"]<old["peak"]-max(1.e-9,2.e-7*old["peak"]) for p,old in zip(prices,previous))
            row["accepted"]=bool(ok);trials.append(row)
            if ok:
                z=candidate;previous=prices;row["state"]=save("actual-material-accepted-%03d"%step,z)
                accepted.append(row);trust=min(.016,1.2*trust)
                print("ACTUAL_MATERIAL_ACCEPT "+json.dumps(row),flush=True);break
        if not ok:trust*=.35
        save("actual-material-checkpoint",z)
        (out/"actual-material-progress.json").write_text(json.dumps({"identity":identity,"accepted":accepted,"trials":trials},indent=2)+"\n")
        if not ok and trust<5.e-5:break
    del work,guard
    independent=Grid(world,m,cfg["material_independent"],(.491,.827)).price(z)
    refined=Grid(world,m,cfg["material_refined"],(.213,.389)).price(z)
    final=save("actual-final-positive-material-chiral-cap",z)
    report={"identity":identity,"gate":gate,"initial":initial,"final":previous,
            "independent":independent,"refined":refined,"new_layer_lip_bound":m.lip(z),
            "certified_layer_lip_upper_decimals":[*oldcert,m.certified_lip(z)],
            "composed_layers":len(oldlayers)+1,
            "accepted":len(accepted),"final_member":final,"history":accepted,"trials":trials,
            "wall_seconds":time.perf_counter()-started,
            "diffeomorphism":"composition of separately certified positive C2 disks, all with the protected second jet fixed; no single displacement-Lip assertion for the composition",
            "scope":"finite complete Gram repricing of the unchanged actual image; variable radial H, not common g or a tube proof"}
    (out/"actual-material-report.json").write_text(json.dumps(report,indent=2)+"\n")
    print("ACTUAL_MATERIAL_FINAL "+json.dumps({k:v for k,v in report.items() if k not in ("history","trials")}),flush=True)

if __name__=="__main__":main()
