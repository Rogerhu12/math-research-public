"""A true free asymmetric bridge from a retained positive-exit disk to its equator.

The six physical derivatives of each new annulus are evaluated analytically.
This is a physical feasibility search, not a common-metric existence theorem.
All hard positions and their paired native normals are restored, not integrated.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.optimize import least_squares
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


def write(p,x):p.write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def crossmat(v):
    z=np.zeros(v.shape[:-1]+(3,3))
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        z[...,i,j]=-v[...,k];z[...,j,i]=v[...,k]
    return z
def rot(v,t):
    c,s=np.cos(t),np.sin(t)
    return np.stack((c*v[...,0]-s*v[...,1],s*v[...,0]+c*v[...,1],v[...,2]),axis=-1)
def angular_sample(y,u,phase,derivative=0):
    # y[angle,world coordinate], at genuinely matching retained material labels.
    count=len(y);k=np.fft.fftfreq(count)*count
    return np.real(np.exp(1j*np.outer(u+phase,k))@((1j*k[:,None])**derivative*np.fft.fft(y,axis=0)/count))
def end_data(data,u,phase):
    last=int(data["selected_circles"][3])
    upper=np.stack([np.stack([rot(angular_sample(data["six"][last,j],u,phase,d),-phase)
                    for d in (0,1,2)]) for j in (0,1,3)])
    # The upper native cross orientation is retained at the clockwise equator.
    # Use the compatible material phase v=-(u+phase), then remove world yaw.
    a=.55;h=-.8214752+.30
    v=-(u+phase);c,s=np.cos(v),np.sin(v)
    X=rot(np.stack((a*c,1.70+a*s,np.full_like(u,h)),axis=-1),-phase)
    N=rot(np.stack((-c,-s,np.zeros_like(u)),axis=-1),-phase)
    Es=np.zeros_like(X);Es[:,2]=-1
    n=0.  # exact straight cylindrical receiver, with an already paid length .30
    lower=np.stack((
       np.stack((X,rot(np.stack((a*s,-a*c,np.zeros_like(u)),axis=-1),-phase),
                     rot(np.stack((-a*c,-a*s,np.zeros_like(u)),axis=-1),-phase))),
       np.stack((Es,0*Es,0*Es)),
       np.stack((n*N,n*rot(np.stack((-s,c,np.zeros_like(u)),axis=-1),-phase),-n*N))))
    return upper,lower
def bridge_basis(data,t,u,phase,L,degree=3,harmonics=4):
    # Endpoint jets are in physical s; the new material variable t has ds/dt=L.
    A,B=end_data(data,u,phase)
    hp=[Polynomial(c) for c in (
        [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
        [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5])]
    traces=np.concatenate((A,B),axis=0)*np.array([1,L,L*L,1,L,L*L])[:,None,None,None]
    jets=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    base=np.stack([sum(p.deriv(dt)(t)[:,None,None]*traces[k,du][None,:,:]
                       for k,p in enumerate(hp)) for dt,du in jets],axis=2)
    bump=64*Polynomial([0,0,0,1,-3,3,-1])
    polynomials=[bump*Legendre.basis(j).convert(kind=Polynomial)(Polynomial([-1,2]))
                 for j in range(degree+1)]
    trig=[(0,0)]+[(k,kind) for k in range(1,harmonics+1) for kind in (0,1)]
    def f(k,kind,d):
        if k==0:return np.ones_like(u) if d==0 else np.zeros_like(u)
        return k**d*(np.cos(k*u+d*np.pi/2) if kind==0 else np.sin(k*u+d*np.pi/2))
    basis=np.stack([np.stack([p.deriv(dt)(t)[:,None]*f(k,kind,du)[None,:]
                     for dt,du in jets],axis=2) for p in polynomials for k,kind in trig],axis=-1)
    return base.reshape(-1,6,3),basis.reshape(-1,6,len(polynomials)*len(trig)),trig
def geom(j,B=None):
    X,A,U,AA,AU,UU=np.moveaxis(j,1,0)
    cr=np.cross(A,U);area=np.linalg.norm(cr,axis=-1)
    native=cr/np.maximum(area,1e-12)[:,None];N=-native
    G=np.stack((np.stack((np.sum(A*A,axis=-1),np.sum(A*U,axis=-1)),axis=-1),
                np.stack((np.sum(A*U,axis=-1),np.sum(U*U,axis=-1)),axis=-1)),axis=1)
    h=np.stack((np.stack((np.sum(N*AA,axis=-1),np.sum(N*AU,axis=-1)),axis=-1),
                np.stack((np.sum(N*AU,axis=-1),np.sum(N*UU,axis=-1)),axis=-1)),axis=1)
    chol=np.linalg.cholesky(G+1e-12*np.eye(2))
    inv=np.linalg.inv(chol)
    q=inv@h@np.swapaxes(inv,-1,-2)
    k,V=np.linalg.eigh(q)
    v=np.swapaxes(inv,-1,-2)@V
    if B is None:return X,N,G,k,area
    count,K=B.shape[0],B.shape[-1];dim=3*K
    dX=(B[:,0,None,:,None]*np.eye(3)[None,:,None,:]).reshape(count,3,dim)
    dcr=-crossmat(U)[:,:,None,:]*B[:,1,None,:,None]+crossmat(A)[:,:,None,:]*B[:,2,None,:,None]
    proj=np.eye(3)[None,:,:]-native[:,:,None]*native[:,None,:]
    dN=-np.einsum("nij,njka->nika",proj,dcr)/np.maximum(area,1e-12)[:,None,None,None]
    dN=dN.reshape(count,3,dim)
    dE=(2*A[:,None,:]*B[:,1,:,None]).reshape(count,dim)
    dF=(U[:,None,:]*B[:,1,:,None]+A[:,None,:]*B[:,2,:,None]).reshape(count,dim)
    dG=(2*U[:,None,:]*B[:,2,:,None]).reshape(count,dim)
    db=[]
    for pos,which in ((AA,3),(AU,4),(UU,5)):
        db.append(np.einsum("ni,nid->nd",pos,dN)+(N[:,None,:]*B[:,which,:,None]).reshape(count,dim))
    dk=np.stack([v[:,0,i,None]**2*(db[0]-k[:,i,None]*dE)+
        2*v[:,0,i,None]*v[:,1,i,None]*(db[1]-k[:,i,None]*dF)+
        v[:,1,i,None]**2*(db[2]-k[:,i,None]*dG) for i in range(2)],axis=1)
    da=np.einsum("ni,nikj->nkj",native,dcr).reshape(count,dim)
    return X,N,G,k,area,dX,dN,dk,da
def mirror(v,point=False):
    y=v.copy();y[...,2]*=-1
    if point:y[...,2]-=2*.8214752
    return y
def hard(data,full=False):
    last=int(data["selected_circles"][3])
    si=np.arange(last+1) if full else np.unique(np.r_[np.linspace(0,last,27).astype(int),last])
    ui=np.arange(len(data["u"])) if full else np.arange(0,len(data["u"]),4)
    X=data["six"][si,0][:,ui].reshape(-1,3)
    N=-data["frame"][si][...,2][:,ui].reshape(-1,3)
    cu=2*np.pi*np.arange(192 if full else 48)/(192 if full else 48)
    cz=np.linspace(0,.30,41 if full else 9)
    CX=np.stack(np.broadcast_arrays(.55*np.cos(cu)[None,:],
                    1.70+.55*np.sin(cu)[None,:],-.8214752+cz[:,None]),axis=-1).reshape(-1,3)
    CN=np.stack(np.broadcast_arrays(np.cos(cu)[None,:]+0*cz[:,None],
                    np.sin(cu)[None,:]+0*cz[:,None],0*cu[None,:]+0*cz[:,None]),axis=-1).reshape(-1,3)
    X=np.concatenate((X,CX));N=np.concatenate((N,CN))
    return np.concatenate((X,mirror(X,True))),np.concatenate((N,mirror(N)))
class Objective:
    def __init__(self,base,basis,hardX,hardN,L,r=.410):
        self.base,self.B,self.hardX,self.hardN,self.L,self.r=base,basis,hardX,hardN,L,r
        self.cache=None;self.calls=0;self.best=None;self.rows=[]
    def calculate(self,z):
        if self.cache is not None and np.array_equal(z,self.cache[0]):return self.cache[1:]
        self.calls+=1;K=self.B.shape[-1];ndim=3*K
        j=self.base+np.einsum("njk,ka->nja",self.B,z.reshape(K,3))
        X,N,G,k,area,dX,dN,dk,da=geom(j,self.B)
        pieces=[];derivs=[];diag={}
        def hinge(value,gradient,weight):
            bad=value>0
            pieces.append(weight*np.maximum(0,value).reshape(-1))
            derivs.append(weight*np.where(bad[...,None],gradient,0).reshape(-1,ndim))
        hinge(np.abs(k)-2.432,np.sign(k)[...,None]*dk,.32)
        hinge(.16*self.L-area,-da,.6)
        center=X-self.r*N-np.array([0,0,-.8214752])
        norm=np.linalg.norm(center,axis=-1);Dc=dX-self.r*dN
        hinge(-.8214752-X[:,2],-dX[:,2],2.0)
        AX=np.concatenate((self.hardX,X,mirror(X,True)))
        AN=np.concatenate((self.hardN,N,mirror(N)))
        DX=np.concatenate((np.zeros((len(self.hardX),3,ndim)),dX,dX*np.array([1,1,-1])[None,:,None]))
        DN=np.concatenate((np.zeros((len(self.hardN),3,ndim)),dN,dN*np.array([1,1,-1])[None,:,None]))
        C={s:AX+s*self.r*AN for s in (-1,0,1)}
        DC={s:DX+s*self.r*DN for s in (-1,0,1)}
        # Price the actual diameter, not an unnecessarily centered containing ball.
        # Every farthest point lies on this finite convex hull.
        hull=ConvexHull(C[-1]).vertices
        far=np.empty(len(AX),dtype=int);far_distance=np.empty(len(AX))
        for begin in range(0,len(AX),256):
            ds=distance.cdist(C[-1][begin:begin+256],C[-1][hull])
            which=np.argmax(ds,axis=1);far[begin:begin+len(ds)]=hull[which]
            far_distance[begin:begin+len(ds)]=ds[np.arange(len(ds)),which]
        unit=(C[-1]-C[-1][far])/np.maximum(far_distance,1e-12)[:,None]
        ddiam=np.einsum("ni,nid->nd",unit,DC[-1]-DC[-1][far])
        hinge(far_distance-8*self.r,ddiam,2.0)
        mins=[]
        for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2)):
            dd,ii=cKDTree(C[b]).query(C[a],workers=1)
            v=C[a]-C[b][ii];unit=v/np.maximum(dd,1e-12)[:,None]
            gradient=-np.einsum("ni,nid->nd",unit,DC[a]-DC[b][ii])
            hinge(m*self.r-dd-2e-9,gradient,1.4)
            mins.append(float(np.min(dd-m*self.r)))
        residual=np.concatenate(pieces);jac=np.concatenate(derivs)
        diag=dict(cost=float(residual@residual),curvature=float(np.max(abs(k))),minimum_area=float(np.min(area)),
            inside_ball_radius_max=float(np.max(norm)),inside_ball_diameter=float(far_distance.max()+2*self.r),minimum_height=float(np.min(X[:,2])),signed_gaps=mins,
            free_points=len(X),all_physical_points=len(AX))
        if self.best is None or diag["cost"]<self.best[0]:
            self.best=(diag["cost"],z.copy(),diag);self.rows.append(dict(call=self.calls,**diag))
            if self.calls%8==1:print("NEW_BRIDGE_PHYSICAL_STEP",json.dumps(self.rows[-1]),flush=True)
        self.cache=(z.copy(),residual,jac,diag,j)
        return self.cache[1:]
    def fun(self,z):return self.calculate(z)[0]
    def jac(self,z):return self.calculate(z)[1]
def scalar_diagnostics(j,hardX,hardN,r=.410):
    X,N,G,k,area=geom(j)
    AX=np.concatenate((hardX,X,mirror(X,True)));AN=np.concatenate((hardN,N,mirror(N)))
    C={s:AX+s*r*AN for s in (-1,0,1)}
    gaps=[float(cKDTree(C[b]).query(C[a],workers=1)[0].min()-m*r)
          for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2))]
    center=C[-1]-np.array([0,0,-.8214752])
    vertices=C[-1][ConvexHull(C[-1]).vertices]
    diameter=0.
    for begin in range(0,len(vertices),256):
        diameter=max(diameter,float(distance.cdist(vertices[begin:begin+256],vertices).max()))
    return dict(curvature=float(np.max(abs(k))),minimum_area=float(np.min(area)),signed_gaps=gaps,
        inside_ball_diameter=diameter+2*r,inside_ball_circumball_diameter=float(2*np.linalg.norm(center,axis=-1).max()+2*r),
        minimum_upper_height=float(X[:,2].min()),free_points=len(X),whole_points=len(AX)),X,N,G
def main(config,out):
    start=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    write(out/"restore-receipt.json",restore(cfg["parent"],out/"retained"))
    with np.load(out/"retained"/"d025-c040-disk-and-jets.npz") as f:data=dict(f)
    HX,HN=hard(data);FX,FN=hard(data,True);results=[]
    for index,item in enumerate(cfg["new_bridges"]):
        L=item["material_length"];t=np.linspace(0,1,25);u=2*np.pi*np.arange(64)/64
        base,B,trig=bridge_basis(data,t,u,0.,L)
        z=np.zeros((B.shape[-1],3));z[2,2]=item["fold_sign"]*.8
        z[0,1]=.25;z[0,2]=.12
        obj=Objective(base,B,HX,HN,L)
        before=obj.calculate(z.ravel())[2]
        # Analytic differential is checked in one genuinely new physical direction.
        direction=np.sin(np.arange(z.size)+.37);direction/=np.linalg.norm(direction)
        eps=2e-7
        initial=base+np.einsum("njk,ka->nja",B,z)
        raw=geom(initial,B)
        delta=np.einsum("njk,ka->nja",B,direction.reshape(-1,3))
        low,high=geom(initial-eps*delta),geom(initial+eps*delta)
        mask=(raw[4]>.03*L)&(np.abs(raw[3][:,1]-raw[3][:,0])>.03)
        errors={}
        for key,slot,dslot in (("position",0,5),("normal",1,6),("curvature",3,7),("area",4,8)):
            numerical=(high[slot]-low[slot])/(2*eps)
            analytic=raw[dslot]@direction
            e=np.abs(numerical-analytic)/(1+np.abs(numerical)+np.abs(analytic))
            errors[key]=float(np.max(e[mask]))
        derivative_error=max(errors.values())
        if derivative_error>3e-5:raise ArithmeticError(("new smooth physical derivative",errors))
        print("NEW_BRIDGE_DIFFERENTIAL",index,json.dumps(errors),json.dumps(before),flush=True)
        result=least_squares(obj.fun,z.ravel(),jac=obj.jac,bounds=(-3,3),method="trf",tr_solver="lsmr",
            max_nfev=cfg["max_evaluations"],ftol=2e-8,xtol=2e-8,gtol=2e-8,verbose=0)
        zz=obj.best[1];working=obj.calculate(zz)[2]
        uf=2*np.pi*np.arange(192)/192;tf=np.linspace(0,1,81)
        bb,BC,_=bridge_basis(data,tf,uf,0.,L)
        actual=bb+np.einsum("njk,ka->nja",BC,zz.reshape(-1,3))
        check,X,N,G=scalar_diagnostics(actual,FX,FN)
        np.savez_compressed(out/f"new-complete-bridge-{index}.npz",t=tf,u=uf,six=actual.reshape(len(tf),len(uf),6,3),
            normal=N.reshape(len(tf),len(uf),3),metric=G.reshape(len(tf),len(uf),2,2),coefficients=zz.reshape(-1,3),
            material_length=L,hard_position=FX,hard_normal=FN)
        write(out/f"new-bridge-{index}-actual-history.json",obj.rows)
        rec=dict(index=index,parameters=item,working=working,independent_full_geometry=check,
            analytic_direction_error=derivative_error,objective_calls=obj.calls,solver_status=int(result.status))
        results.append(rec);write(out/"summary-so-far.json",results)
        print("ACTUAL_COMPLETE_ASYMMETRIC_BRIDGE",json.dumps(rec),flush=True)
    answer=dict(results=results,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="Actual initial physical annuli with six derivatives, their full reflected copies, and the whole retained hard disks. Their spectral endpoint discrepancy and continuous geometry still need certification. No shared metric, time family or completed solution is claimed.")
    write(out/"summary.json",answer);print("ASYMMETRIC_BRIDGE_FULL_RESULT",json.dumps(answer),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(a.config,a.out)
