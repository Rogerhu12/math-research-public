"""Restore actual six-jets, change to a harmonic material clock, and seek one radial metric.

This is a genuinely new nonlinear system on one retained initial shape:
log(eikonal norm), radial Gauss curvature, an everywhere positive Jacobi
profile with exact endpoint jets, actual curvature and two-moving-ball rows.
No old physical point, harmonic PDE, or old minimax problem is recomputed.
"""
from pathlib import Path
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from intrinsic_parent import Problem as Parent,forms,actual_variations

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):return None

def restore(spec,destination):
    api="https://api.github.com/repos/Rogerhu12/math-research-public/actions/artifacts/"+str(spec["id"])+"/zip"
    request=urllib.request.Request(api,headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],
        "Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"})
    opener=urllib.request.build_opener(NoRedirect)
    for attempt in range(7):
        try:
            try:
                with opener.open(request,timeout=90) as response:raw=response.read()
            except urllib.error.HTTPError as e:
                if e.code not in (301,302,303,307,308):raise
                url=e.headers["Location"]
                if not url.startswith("https://"):raise ValueError("non-HTTPS artifact redirect")
                with urllib.request.urlopen(urllib.request.Request(url),timeout=120) as response:raw=response.read()
            digest=hashlib.sha256(raw).hexdigest()
            if digest!=spec["sha256"]:raise ArithmeticError(("wrong immutable archive",spec["id"],digest))
            archive=zipfile.ZipFile(io.BytesIO(raw));destination.mkdir(parents=True,exist_ok=True);receipt=[]
            for member in spec["members"]:
                names=[name for name in archive.namelist() if name.rsplit("/",1)[-1]==member]
                if len(names)!=1:raise ArithmeticError(("ambiguous retained member",member,names))
                data=archive.read(names[0]);(destination/member).write_bytes(data)
                receipt.append(dict(name=member,bytes=len(data),sha256=hashlib.sha256(data).hexdigest()))
            print("RESTORED_EXACT_FIELDS",json.dumps(dict(id=spec["id"],zip_sha256=digest,members=receipt)),flush=True)
            return receipt
        except (urllib.error.URLError,TimeoutError) as e:
            if attempt==6:raise
            print("RESTORE_RETRY",attempt+1,type(e).__name__,flush=True);time.sleep(min(60,5*2**attempt))

def azimuth(u,m,d=0):
    u=np.asarray(u);j=np.arange(1,m+1);arg=u[:,None]*j+d*np.pi/2
    return np.column_stack((np.ones(len(u)) if d==0 else np.zeros(len(u)),j**d*np.cos(arg),j**d*np.sin(arg)))

class Harmonic:
    def __init__(self,archive):
        self.knots=np.array(archive["radial_knots"]);self.m=int(archive["angular"])
        self.nr=len(self.knots)-4;self.coefficient=np.array(archive["primal_coefficients"][:,0]).reshape(self.nr,2*self.m+1)
        self.radial=BSpline(self.knots,np.eye(self.nr),3)
    def __call__(self,x,u):
        fields=np.stack([-np.einsum("na,ab,nb->n",self.radial(x,i),self.coefficient,azimuth(u,self.m,j))
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
        fields[:,0]+=1
        return fields

def radial(t,nr,power,derivatives=2):
    degree=5
    knots=np.r_[np.zeros(degree+1),np.linspace(0,1,nr-degree+1)[1:-1],np.ones(degree+1)]
    spline=BSpline(knots,np.eye(nr),degree)
    envelope=(Poly([0.,1.])*Poly([1.,-1.]))**power*(4.**power)
    from math import comb
    return [sum(comb(d,k)*envelope.deriv(k)(t)[:,None]*spline(t,nu=d-k) for k in range(d+1))
            for d in range(derivatives+1)]

def transported_basis(h,u,nr,m,power):
    rr=radial(h[:,0],nr,power,2);a=[azimuth(u,m,d) for d in range(3)]
    cross=lambda r,v:(r[:,:,None]*v[:,None,:]).reshape(len(u),-1)
    f=cross(rr[0],a[0]);ft=cross(rr[1],a[0]);fu=cross(rr[0],a[1])
    ftt=cross(rr[2],a[0]);ftu=cross(rr[1],a[1]);fuu=cross(rr[0],a[2])
    x,y,xx,xy,yy=[h[:,i,None] for i in (1,2,3,4,5)]
    return np.stack((f,ft*x,ft*y+fu,ftt*x*x+ft*xx,ftt*x*y+ft*xy+ftu*x,
                     ftt*y*y+ft*yy+2*ftu*y+fuu))

def endpoint_polynomial(values):
    # Values are H(0), H_t(0), H_tt(0), H(1), H_t(1), H_tt(1).
    c=np.zeros(6);c[:3]=[values[0],values[1],values[2]/2]
    rhs=np.array([values[3]-sum(c[:3]),values[4]-c[1]-2*c[2],values[5]-2*c[2]])
    c[3:]=np.linalg.solve(np.array([[1.,1.,1.],[3.,4.,5.],[6.,12.,20.]]),rhs)
    return Poly(c)

class Problem(Parent):
    def __init__(self,c,cfg,harmonic):
        super().__init__(c,cfg);self.harmonic=harmonic
        q=c["rho"];self.f0=q*(1+q*q);self.fp0=(1+3*q*q)/(1+q*q);self.a=c["hole"]
        A=self.fp0/self.f0;B=1/self.a;K0=-4/(1+q*q)**4
        self.hp=[endpoint_polynomial([np.log(self.f0),0.,0.,np.log(self.a),0.,0.]),
                 endpoint_polynomial([0.,A,0.,0.,B,0.]),
                 endpoint_polynomial([0.,0.,-K0-A*A,0.,0.,-B*B])]
    def retained_layout(self,tag,x,u,j,derivatives=False):
        h=self.harmonic(x,u);BP=transported_basis(h,u,self.nr,self.m,3)
        BS=transported_basis(h,u,self.nr,self.m,1)
        result=dict(tag=tag,x=x,u=u,j=j,h=h,B=BP,BS=BS)
        if derivatives:
            dj=np.zeros((len(x),6,3,self.np))
            for a in range(3):dj[:,:,a,a::3]=BP.transpose(1,0,2)
            result["dj"]=dj
        return result
    def sigma(self,lay,z):
        h,B=lay["h"],lay["BS"];L=self.L0+z[self.np+self.ns]
        coeff=z[self.np:self.np+self.ns];s=L*h[:,0]+B[0]@coeff
        ds=L*h[:,1:3]+np.einsum("dnb,b->nd",B[1:3],coeff)
        return s,ds,L
    def profile(self,t,L,z,jac=False):
        base=[sum(L**k*self.hp[k].deriv(d)(t) for k in range(3)) for d in range(4)]
        rb=radial(t,self.nk,3,3);coeff=z[-self.nk:]
        H=[base[d]+rb[d]@coeff for d in range(4)]
        J=np.exp(H[0]);K=-(H[2]+H[1]*H[1])/L**2
        if not jac:return J,K
        HL=[self.hp[1].deriv(d)(t)+2*L*self.hp[2].deriv(d)(t) for d in (1,2)]
        Kt=-(H[3]+2*H[1]*H[2])/L**2
        KL=-(HL[1]+2*H[1]*HL[0])/L**2+2*(H[2]+H[1]*H[1])/L**3
        Kc=-(rb[2]+2*H[1][:,None]*rb[1])/L**2
        return J,K,Kt,KL,Kc
    def state(self,lay,z,jac=False):
        j=lay["j"]+np.einsum("dnb,ba->nda",lay["B"],z[:self.np].reshape(self.nb,3))
        a=forms(j);s,sg,L=self.sigma(lay,z)
        if L<=.2:raise ArithmeticError("distance length too small")
        t=s/L
        if t.min()<-1e-8 or t.max()>1+1e-8:raise ArithmeticError("distance leaves boundary interval")
        v=np.einsum("nij,nj->ni",a["inv"],sg);e=np.einsum("ni,ni->n",sg,v)
        if e.min()<=0:raise ArithmeticError("distance critical point")
        Jrad,K,*extra=self.profile(t,L,z,jac)
        e1=.5*np.log(e);e2=(a["K"]-K)/4
        residual=np.r_[e1,e2]
        _,Ktst=self.profile(np.linspace(0,1,401),L,z)
        JJ,_=self.profile(np.linspace(0,1,401),L,z)
        info=dict(tag=lay["tag"],objective=float(abs(residual).max()),eikonal_log=float(abs(e1).max()),
            eikonal_raw=float(abs(e-1).max()),eikonal_norm_range=[float(np.sqrt(e).min()),float(np.sqrt(e).max())],
            radial_curvature_error=float(abs(e2).max()),curvature=float(abs(a["kap"]).max()),minimum_area=float(a["area"].min()),
            distance_x_minimum=float(sg[:,0].min()),gradient_flow_x_minimum=float(v[:,0].min()),
            normalized_distance_range=[float(t.min()),float(t.max())],L=float(L),
            positive_J_range=[float(JJ.min()),float(JJ.max())],radial_K_range=[float(Ktst.min()),float(Ktst.max())],
            exact_endpoint_J=[self.f0,self.a],exact_endpoint_J_s=[self.fp0,1.])
        if not jac:return residual,info,j,a,None,None
        dg,dK,dk=actual_variations(j,lay["dj"],a)
        A=np.zeros((len(j),self.n));A[:,:self.np]=-np.einsum("ni,nijv,nj->nv",v,dg,v)/(2*e[:,None])
        A[:,self.np:self.np+self.ns]=np.einsum("ni,inb->nb",v,lay["BS"][1:3])/e[:,None]
        A[:,self.np+self.ns]=np.einsum("ni,ni->n",v,lay["h"][:,1:3])/e
        Kt,KL,Kc=extra;C=np.zeros_like(A);C[:,:self.np]=dK
        C[:,self.np:self.np+self.ns]=-Kt[:,None]*lay["BS"][0]/L
        C[:,self.np+self.ns]=-(KL+Kt*(lay["h"][:,0]/L-s/L**2))
        C[:,-self.nk:]=-Kc;C/=4.
        return residual,info,j,a,np.r_[A,C],dk

def json_write(path,value):
    path.write_text(json.dumps(value,allow_nan=False,indent=2)+"\n")

def ball_rows(problem,lay,j,a,limit):
    r=problem.c["target_reach"];P=j[:,0];N=a["N"];n=len(P)
    dT=lay["dj"][:,1:3].transpose(0,2,1,3)
    q=np.einsum("na,naiv->niv",N,dT)
    dN=-np.einsum("nai,nij,njv->nav",a["T"],a["inv"],q)
    C={s:P+s*r*N for s in (-1,0,1)}
    dC={s:lay["dj"][:,0]+s*r*dN for s in (-1,0,1)}
    trees={s:cKDTree(C[s]) for s in (-1,0,1)}
    rows=[];gaps=[];records=[];metadata=[]
    def take(kind,aa,bb,f,ids,js,target,dist):
        gap=dist-f*r;choose=np.flatnonzero(gap<.004)
        if len(choose)>limit:choose=choose[np.argsort(gap[choose])[:limit]]
        if not len(choose):return
        ii=ids[choose];jj=js[choose];Q=target[choose]
        D=C[aa][ii]-Q;length=np.linalg.norm(D,axis=1);unit=D/length[:,None]
        derivative=dC[aa][ii].copy()
        if kind==0:derivative-=dC[bb][jj]
        A=np.einsum("na,nav->nv",unit,derivative)
        rows.append(A);gaps.append(length-f*r)
        records.append(dict(i=ii,j=jj,kind=np.full(len(ii),kind),aa=np.full(len(ii),aa),
                            bb=np.full(len(ii),bb),factor=np.full(len(ii),f),target=Q))
        metadata.append(dict(kind=kind,order=[aa,bb,f],rows=len(ii),minimum=float((length-f*r).min())))
    for aa,bb,f in problem.orders:
        distance,indices=trees[bb].query(C[aa],k=min(64,n))
        ii=np.broadcast_to(np.arange(n)[:,None],indices.shape)
        separation=np.linalg.norm(P[ii]-P[indices],axis=2)
        allowed=separation>.002
        masked=np.where(allowed,distance,np.inf)
        # Two closest distinct physical feet per source. Local diagonal limits are
        # constrained independently by both actual principal-curvature rows.
        chosen=np.argsort(masked,axis=1)[:,:2]
        ii2=np.repeat(np.arange(n),2);jj2=np.take_along_axis(indices,chosen,axis=1).ravel()
        dd=np.take_along_axis(masked,chosen,axis=1).ravel();valid=np.isfinite(dd)
        take(0,aa,bb,f,ii2[valid],jj2[valid],C[bb][jj2[valid]],dd[valid])
        dh,jh=problem.ht[bb].query(C[aa])
        HX,HN=problem.hard;HT=HX+bb*r*HN
        take(1,aa,bb,f,np.arange(n),jh,HT[jh],dh)
        table=problem.tables[bb];rho=np.linalg.norm(C[aa][:,:2],axis=1)
        targets=[];dists=[];targets_ids=[]
        for lo in range(0,n,256):
            hi=min(lo+256,n);rr=rho[lo:hi,None]
            footrho=np.clip(rr,table[None,:,0],table[None,:,1])
            dist2=(rr-footrho)**2+(C[aa][lo:hi,2,None]-table[None,:,2])**2
            at=dist2.argmin(axis=1);fr=footrho[np.arange(hi-lo),at]
            target=np.zeros((hi-lo,3))
            target[:,:2]=C[aa][lo:hi,:2]*(fr/np.maximum(rho[lo:hi],1e-100))[:,None]
            target[:,2]=table[at,2];targets.append(target)
            dists.append(np.sqrt(dist2[np.arange(hi-lo),at]));targets_ids.append(at)
        take(2,aa,bb,f,np.arange(n),np.concatenate(targets_ids),np.concatenate(targets),np.concatenate(dists))
    rec={k:np.concatenate([a[k] for a in records]) for k in records[0]} if records else {}
    return np.concatenate(rows),np.concatenate(gaps),rec,metadata

def fixed_ball_values(j,a,records,r):
    i=records["i"];jindex=records["j"];aa=records["aa"];bb=records["bb"]
    source=j[i,0]+aa[:,None]*r*a["N"][i];target=records["target"].copy()
    selfrows=records["kind"]==0;at=jindex[selfrows]
    target[selfrows]=j[at,0]+bb[selfrows,None]*r*a["N"][at]
    return np.linalg.norm(source-target,axis=1)-records["factor"]*r

def inspect_new_radii(src,out):
    reports=[]
    for R in (.51,.52,.53):
        tag="new-R-"+str(R).replace(".","p")
        with np.load(src/(tag+".npz")) as z:
            labels=z["labels"];K=z["curvature"];J=z["actual"]
            parts=[]
            for part in range(1,6):
                ids=np.flatnonzero(labels[:,0]==part);flat=np.abs(K[ids]);ij=np.unravel_index(flat.argmax(),flat.shape);at=int(ids[ij[0]])
                parts.append(dict(piece=part,curvature=float(flat[ij]),signed=float(K[at,ij[1]]),
                                  label=labels[at].tolist(),position=J[0,at].tolist(),index=at))
            reports.append(dict(R=R,parts=parts))
    json_write(out/"restored-new-radius-responsible-pieces.json",reports)
    print("ZERO_NEW_POINT_RADIUS_LOCALIZATION",json.dumps(reports),flush=True)

def main(config,out):
    started=time.perf_counter();out.mkdir(parents=True,exist_ok=True);cfg=json.loads(config.read_text())
    receipts=[]
    for key in ("root","harmonic","radii"):
        receipts.append(dict(kind=key,members=restore(cfg["parents"][key],out/("restored-"+key))))
    json_write(out/"restore-receipts.json",receipts)
    inspect_new_radii(out/"restored-radii",out)
    with np.load(out/"restored-root"/"initial-actual-inputs.npz") as a:
        wx,wu,wj=[a[k].copy() for k in ("work_x","work_u","work_j")]
        hx,hu,hj=[a[k].copy() for k in ("held_x","held_u","held_j")]
    with np.load(out/"restored-root"/"complete-new-final-state.npz") as a:
        if np.max(abs(a["parameters"][:-cfg["curvature_columns"]]))!=0:raise ArithmeticError("parent shape was not the retained zero update")
        breaks=a["material_breaks"].copy();deltas=a["chosen_seam_widths"].copy();tails=a["chosen_seam_tails"].copy()
        length0=float(a["distance_coefficients"][-1,-1])
    from scipy.interpolate import PPoly
    with np.load(out/"restored-root"/"complete-new-final-state.npz") as a:
        pp=PPoly(a["distance_coefficients"],a["distance_nodes"]);length0=float(pp(breaks[-1])-pp(0.))
    with np.load(out/"restored-harmonic"/"independent-true-lobe-harmonic-material-fields.npz") as a:
        harmonic=Harmonic(a);fx,fu=np.meshgrid(a["x"],a["u"],indexing="ij");fx=fx.ravel();fu=fu.ravel()
        fj=a["actual_six"].copy();stored_sigma=a["sigma_jets"].reshape(-1,6).copy()
    c=json.loads(Path("core.json").read_text());problem=Problem(c,cfg,harmonic);problem.L0=length0
    if np.max(abs(problem.w.X-breaks))>2e-14 or np.max(abs(problem.w.delta-deltas))>2e-14 or np.max(abs(problem.w.tail-tails))>2e-14:
        raise ArithmeticError("retained physical parent dimensions changed")
    sigma_check=float(abs(harmonic(fx,fu)-stored_sigma).max())
    if sigma_check>2e-10:raise ArithmeticError(("arbitrary-point harmonic coefficient reconstruction",sigma_check))
    work=problem.retained_layout("old-work-and-held-now-active",np.r_[wx,hx],np.r_[wu,hu],np.r_[wj,hj],True)
    held=problem.retained_layout("saved-independent-harmonic-layout",fx,fu,fj,False)
    # Hard points and the static meridian formula are deterministic restored
    # constraints; record them once so subsequent work never reconstructs them.
    np.savez_compressed(out/"restored-fixed-hard-and-static-constraints.npz",hard_X=problem.hard[0],hard_N=problem.hard[1],
                         **{"static_"+str(k):v for k,v in problem.tables.items()})
    z=np.zeros(problem.n);history=[]
    r,info,j,a,J,dk=problem.state(work,z,True)
    rr,ih,jh,ah,_,_=problem.state(held,z);g0=problem.geometry_gate(jh,ah)
    A_ball,gap,rec,ball_meta=ball_rows(problem,work,j,a,cfg["ball_rows_per_order"])
    initial=dict(work=info,held=ih,geometry=g0,finite_ball_rows=ball_meta,harmonic_reconstruction_error=sigma_check,
                 original_material_coordinate="x,u; no beta or CDF relabeling",new_free_surface_evaluations=problem.total_evaluations)
    json_write(out/"new-system-initial.json",initial);print("HARMONIC_POSITIVE_J_INITIAL",json.dumps(initial),flush=True)
    rng=np.random.default_rng(940612);direction=rng.normal(size=problem.n)
    direction[:problem.np]*=.0003;direction[problem.np:problem.np+problem.ns]*=.0007
    direction[problem.np+problem.ns]*=.0007;direction[-problem.nk:]*=.001
    eps=2e-5
    rp,_,jp,ap,_,_=problem.state(work,z+eps*direction)
    rm,_,jm,am,_,_=problem.state(work,z-eps*direction)
    fd=(rp-rm)/(2*eps);ad=J@direction
    fd_error=float(np.max(abs(fd-ad)/(1+abs(fd)+abs(ad))))
    bfd=(fixed_ball_values(jp,ap,rec,c["target_reach"])-fixed_ball_values(jm,am,rec,c["target_reach"]))/(2*eps)
    bad=A_ball@direction[:problem.np];ball_error=float(np.max(abs(bfd-bad)/(1+abs(bfd)+abs(bad))))
    np.savez_compressed(out/"new-system-directional-derivative.npz",direction=direction,fd=fd,analytic=ad,
                         ball_fd=bfd,ball_analytic=bad)
    json_write(out/"new-system-directional-derivative.json",dict(system_error=fd_error,ball_error=ball_error,step=eps))
    print("HARMONIC_POSITIVE_J_DERIVATIVE",json.dumps(dict(system=fd_error,balls=ball_error)),flush=True)
    if max(fd_error,ball_error)>2e-6:raise ArithmeticError("new actual differential failed")
    curvature_limit=cfg["curvature_limit"]
    if max(info["curvature"],ih["curvature"])>=curvature_limit:raise ArithmeticError("no declared initial curvature headroom")
    diameter_limit=c["diameter_limit"];ball_floor=min(-1e-9,min(g0["lower_gaps"]+g0["upper_gaps"]+g0["self_gaps"])-1e-9)
    for it in range(cfg["steps"]):
        if it:
            r,info,j,a,J,dk=problem.state(work,z,True)
            A_ball,gap,rec,ball_meta=ball_rows(problem,work,j,a,cfg["ball_rows_per_order"])
        count=len(r);A=np.r_[np.c_[J,-np.ones(count)],np.c_[-J,-np.ones(count)]];rhs=np.r_[-r,r]
        cur=np.zeros((2*len(j),problem.n));cur[:,:problem.np]=dk.reshape(2*len(j),problem.np)
        kval=a["kap"].ravel()
        more=np.r_[cur,-cur];more_rhs=np.r_[curvature_limit-kval,curvature_limit+kval]
        ball=np.zeros((len(gap),problem.n));ball[:,:problem.np]=-A_ball
        more=np.r_[more,ball];more_rhs=np.r_[more_rhs,gap-ball_floor]
        # Positive normal distance parameter; this constraint is exactly linear.
        sx=problem.sigma(work,z)[1][:,0];srow=np.zeros((len(j),problem.n))
        srow[:,problem.np:problem.np+problem.ns]=-work["BS"][1]
        srow[:,problem.np+problem.ns]=-work["h"][:,1]
        more=np.r_[more,srow];more_rhs=np.r_[more_rhs,sx-1e-8]
        scale=np.maximum(np.max(abs(more),axis=1),1e-7)
        more/=scale[:,None];more_rhs/=scale
        A=np.r_[A,np.c_[more,np.zeros(len(more))]];rhs=np.r_[rhs,more_rhs]
        bounds=[(-.004,.004)]*problem.np+[(-.04,.04)]*problem.ns+[(-.08,.08)]+[(-.08,.08)]*problem.nk+[(0,None)]
        tick=time.perf_counter()
        lp=linprog(np.r_[np.zeros(problem.n),1.],A_ub=A,b_ub=rhs,bounds=bounds,method="highs",
                   options={"primal_feasibility_tolerance":1e-9,"dual_feasibility_tolerance":1e-9})
        lp_seconds=time.perf_counter()-tick
        row=dict(iteration=it,success=bool(lp.success),status=int(lp.status),message=lp.message,
                 rows=len(A),predicted=float(lp.fun) if lp.success else None,lp_seconds=lp_seconds)
        if lp.success:
            row["actual_max_linear_excess"]=float(np.max(A@lp.x-rhs))
            row["dual_stationarity"]=float(np.linalg.norm(np.r_[np.zeros(problem.n),1.]+A.T@(-lp.ineqlin.marginals)
                        -lp.lower.marginals-lp.upper.marginals,ord=np.inf))
        json_write(out/f"new-step-{it:02d}-linear.json",row)
        np.savez_compressed(out/f"new-step-{it:02d}-linear-system.npz",parameters=z,residual=r,jacobian=J,
            inequalities=A,rhs=rhs,solution=lp.x if lp.success else np.zeros(problem.n+1),
            **{"ball_"+k:v for k,v in rec.items()})
        print("HARMONIC_POSITIVE_J_LINEAR",json.dumps(row),flush=True)
        if not lp.success:break
        direction=lp.x[:-1];trials=[];accepted=False
        current=max(info["objective"],ih["objective"])
        for half in range(cfg["maximum_halvings"]+1):
            amplitude=2.**(-half);zz=z+amplitude*direction
            try:
                rn,ni,jn,an,_,_=problem.state(work,zz);rhn,nhi,jhn,ahn,_,_=problem.state(held,zz)
                geometry=problem.geometry_gate(jhn,ahn)
                take=max(ni["objective"],nhi["objective"])<current-1e-9
                take=take and max(ni["curvature"],nhi["curvature"])<=curvature_limit+1e-9
                take=take and min(geometry["lower_gaps"]+geometry["upper_gaps"]+geometry["self_gaps"])>=ball_floor
                take=take and geometry["diameter_upper_finite"]<=diameter_limit
                take=take and min(ni["distance_x_minimum"],nhi["distance_x_minimum"])>0
                trial=dict(amplitude=amplitude,work=ni,held=nhi,geometry=geometry,accepted=bool(take))
                np.savez_compressed(out/f"new-step-{it:02d}-trial-{half:02d}.npz",parameters=zz,work_actual=jn,held_actual=jhn)
                if take:
                    z=zz;ih=nhi;accepted=True;history.append(dict(iteration=it,**trial))
            except (ArithmeticError,ValueError,FloatingPointError,np.linalg.LinAlgError) as error:
                trial=dict(amplitude=amplitude,error=str(error),accepted=False)
            trials.append(trial)
            if accepted:break
        json_write(out/f"new-step-{it:02d}-trials.json",trials);json_write(out/"accepted-history.json",history)
        print("HARMONIC_POSITIVE_J_STEP",json.dumps(dict(iteration=it,accepted=accepted,last=trials[-1])),flush=True)
        if not accepted:break
    rr,info,j,a,_,_=problem.state(work,z);rh,ih,jh,ah,_,_=problem.state(held,z)
    np.savez_compressed(out/"complete-harmonic-positive-j-state.npz",parameters=z,work_x=work["x"],work_u=work["u"],
        work_seed=work["j"],held_x=held["x"],held_u=held["u"],held_seed=held["j"],work_actual=j,held_actual=jh,
        work_harmonic=work["h"],held_harmonic=held["h"],work_residual=rr,held_residual=rh,
        harmonic_knots=harmonic.knots,harmonic_coefficients=harmonic.coefficient,L0=problem.L0,
        profile_polynomials=np.stack([p.coef for p in problem.hp]),material_breaks=breaks,seam_widths=deltas,seam_tails=tails)
    summary=dict(scope="new initial radial metric equations; neither exact isometry nor fixed-g refinement",
                 work=info,held=ih,geometry=problem.geometry_gate(jh,ah),accepted_steps=len(history),
                 new_free_surface_queries=problem.total_evaluations,system_derivative_error=fd_error,ball_derivative_error=ball_error,
                 seconds=time.perf_counter()-started,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    json_write(out/"summary.json",summary);print("HARMONIC_POSITIVE_J_RESULT",json.dumps(summary),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--config",type=Path,required=True);parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args();main(args.config,args.out)
