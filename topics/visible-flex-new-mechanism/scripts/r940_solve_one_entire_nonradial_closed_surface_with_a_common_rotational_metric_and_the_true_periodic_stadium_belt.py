"""One actual nonradial closed embedding with one radial metric.
The literal periodic negative-curvature belt is retained, together with both
flat circular end disks. Geometry and all three Gram components are evaluated
on the same material sphere. No convergence or successful closure is presumed.
"""
import argparse,hashlib,io,json,os,time,urllib.request,urllib.error,zipfile
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.optimize import least_squares
from scipy.spatial import cKDTree,ConvexHull,distance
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


HERMITE=[Polynomial(c) for c in (
 [1,0,0,-10,15,-6],[0,1,0,-6,8,-3],[0,0,.5,-1.5,1.5,-.5],
 [0,0,0,10,-15,6],[0,0,0,-4,7,-3],[0,0,0,.5,-1,.5])]
JET=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))

def write(path,obj):
    path.write_text(json.dumps(obj,indent=2,allow_nan=False)+"\n")

def mirror(v):
    return v*np.array([1.,-1.,1.])

def load_boundary(path):
    d=np.load(path);period=float(d["angular_period"]);mean=period/(2*np.pi)
    j=d["jets"][-1].copy()
    # Input jets are (F,Fv,Fs,Fvv,Fvs,Fss). The new angle is 2*pi*s/period.
    j[:,2]*=mean;j[:,4]*=mean;j[:,5]*=mean*mean
    n=len(j);frequencies=np.fft.fftfreq(n)*n
    coeff=np.fft.fft(j,axis=0)/n
    return dict(jets=j,coeff=coeff,frequencies=frequencies,mean=mean,
                period=period,v=float(d["v"][-1]),core_jets=d["jets"].copy(),core_N=-d["N"].copy())

def sample_trace(data,u,slot,d=0):
    k=data["frequencies"]
    return np.real(np.exp(1j*np.outer(u,k))@((1j*k[:,None])**d*data["coeff"][:,slot]))

def fields(data,t,u,L,H,radius,degree,angular):
    # Each endpoint is represented by an actual closed material circle.
    outer=[]
    for slot in (0,1,3):
        outer.append(np.stack([sample_trace(data,u,slot,d) for d in range(3)]))
    er=np.stack((np.sin(u),0*u,-np.cos(u)),axis=1)
    et=np.stack((np.cos(u),0*u,np.sin(u)),axis=1)
    position=radius*er+np.array([0.,H,0.])
    inner=[np.stack((position,radius*et,-radius*er)),
           np.stack((-er,-et,er)),np.zeros((3,len(u),3))]
    traces=np.concatenate((outer,inner),axis=0)*np.array([1,L,L*L,1,L,L*L])[:,None,None,None]
    base=np.stack([sum(p.deriv(dt)(t)[:,None,None]*traces[k,du][None,:,:]
                       for k,p in enumerate(HERMITE)) for dt,du in JET],axis=2)
    bubble=64*Polynomial([0,0,0,1,-3,3,-1])
    polys=[bubble*Legendre.basis(j).convert(kind=Polynomial)(Polynomial([-1,2]))
           for j in range(degree+1)]
    modes=[(k,0) for k in range(1,angular+1,2)]
    modes += [(k,2) for k in range(1,angular+1,2)]
    modes += [(k,1) for k in range(0,angular+1,2)]
    values=[];axes=[]
    for p in polys:
        for k,axis in modes:
            def trig(d):
                if not k:return np.ones_like(u) if d==0 else np.zeros_like(u)
                return k**d*(np.sin(k*u+d*np.pi/2) if axis==0 else np.cos(k*u+d*np.pi/2))
            values.append(np.stack([p.deriv(dt)(t)[:,None]*trig(du)[None,:] for dt,du in JET],axis=2))
            axes.append(np.eye(3)[axis])
    B=np.stack(values,axis=-1).reshape(-1,6,len(values))
    P0=np.cosh(.04*data["v"]);P1=.04*np.sinh(.04*data["v"]);P2=.04**2*P0
    rr=np.array([data["mean"]*P0,L*data["mean"]*P1,L*L*data["mean"]*P2,radius,-L,0.])
    radial=sum(p(t)*rr[k] for k,p in enumerate(HERMITE))
    RB=np.stack([p(t) for p in polys],axis=1)
    return base.reshape(-1,6,3),B,np.asarray(axes),np.repeat(radial,len(u)),np.repeat(RB,len(u),axis=0)

def evaluated(base,B,axes,coef):
    return base+np.einsum("njk,k,ka->nja",B,coef,axes,optimize=True)

def geometry(j,B=None,axes=None):
    X,A,U,AA,AU,UU=np.moveaxis(j,1,0)
    cross=np.cross(A,U);area=np.linalg.norm(cross,axis=1)
    N=cross/np.maximum(area,1e-14)[:,None]
    E=np.einsum("ni,ni->n",A,A);F=np.einsum("ni,ni->n",A,U);G=np.einsum("ni,ni->n",U,U)
    gram=np.stack((np.stack((E,F),axis=1),np.stack((F,G),axis=1)),axis=1)
    hh=[np.einsum("ni,ni->n",N,p) for p in (AA,AU,UU)]
    II=np.stack((np.stack((hh[0],hh[1]),axis=1),np.stack((hh[1],hh[2]),axis=1)),axis=1)
    inv=np.linalg.inv(np.linalg.cholesky(gram+1e-13*np.eye(2)))
    k,Q=np.linalg.eigh(inv@II@inv.transpose(0,2,1))
    if B is None:return X,N,gram,k,area
    dA=B[:,1,:,None]*axes[None];dU=B[:,2,:,None]*axes[None]
    dcr=np.cross(dA,U[:,None,:])+np.cross(A[:,None,:],dU)
    darea=np.einsum("ni,nki->nk",N,dcr)
    dN=(dcr-N[:,None,:]*darea[:,:,None])/np.maximum(area,1e-14)[:,None,None]
    dX=(B[:,0,:,None]*axes[None]).transpose(0,2,1)
    dE=2*np.einsum("ni,nki->nk",A,dA)
    dF=np.einsum("ni,nki->nk",U,dA)+np.einsum("ni,nki->nk",A,dU)
    dG=2*np.einsum("ni,nki->nk",U,dU)
    dh=[np.einsum("ni,nki->nk",p,dN)+B[:,slot]*np.einsum("ni,ki->nk",N,axes)
        for p,slot in ((AA,3),(AU,4),(UU,5))]
    eigv=inv.transpose(0,2,1)@Q
    dk=np.stack([eigv[:,0,i,None]**2*(dh[0]-k[:,i,None]*dE)
        +2*eigv[:,0,i,None]*eigv[:,1,i,None]*(dh[1]-k[:,i,None]*dF)
        +eigv[:,1,i,None]**2*(dh[2]-k[:,i,None]*dG) for i in range(2)],axis=1)
    return X,N,gram,k,area,dX,dN.transpose(0,2,1),dk,darea,np.stack((dE,dF,dG),axis=1)

def retained(data,H,radius,nu,nr):
    stride=max(1,len(data["core_jets"][0])//nu)
    C=data["core_jets"][:,:,0,:][:,::stride].reshape(-1,3)
    N=data["core_N"][:,::stride].reshape(-1,3)
    angle=2*np.pi*np.arange(nu)/nu
    rr=np.linspace(0,radius,nr)
    disk=np.stack(np.broadcast_arrays(rr[:,None]*np.sin(angle)[None,:],
                                     H+np.zeros((nr,nu)),
                                     -rr[:,None]*np.cos(angle)[None,:]),axis=-1).reshape(-1,3)
    dn=np.broadcast_to(np.array([0.,1.,0.]),disk.shape)
    X=np.concatenate((C,disk));NN=np.concatenate((N,dn))
    return np.concatenate((X,mirror(X))),np.concatenate((NN,mirror(NN)))

def directions(n=98):
    z=1-2*(np.arange(n)+.5)/n
    phi=np.arange(n)*np.pi*(3-np.sqrt(5))
    rr=np.sqrt(1-z*z)
    return np.stack((rr*np.cos(phi),rr*np.sin(phi),z),axis=1)

class Objective:
    def __init__(self,base,B,axes,R0,RB,HX,HN,L,r,diameter):
        self.base,self.B,self.axes,self.R0,self.RB=base,B,axes,R0,RB
        self.HX,self.HN,self.L,self.r,self.diameter=HX,HN,L,r,diameter
        self.nshape=B.shape[-1];self.nrad=RB.shape[-1];self.dim=self.nshape+self.nrad
        self.cache=None;self.rows=[];self.calls=0;self.best=None;self.directions=directions()
    def calculate(self,z):
        if self.cache is not None and np.array_equal(z,self.cache[0]):return self.cache[1:]
        self.calls+=1
        j=evaluated(self.base,self.B,self.axes,z[:self.nshape])
        raw=geometry(j,self.B,self.axes)
        X,N,G,k,area,dX,dN,dk,da,dg=raw
        R=self.R0+self.RB@z[self.nshape:]
        safe=np.maximum(R,.04)
        E=G[:,0,0];F=G[:,0,1];GG=G[:,1,1]
        re=E/self.L**2-1;rf=np.sqrt(2)*F/(self.L*safe);rg=GG/safe**2-1
        metric=np.stack((re,rf,rg),axis=1)
        Jm=np.zeros((len(X),3,self.dim))
        Jm[:,:,:self.nshape]=dg*np.stack((np.full(len(X),1/self.L**2),np.sqrt(2)/(self.L*safe),1/safe**2),axis=1)[:,:,None]
        Jm[:,1,self.nshape:]=-rf[:,None]/safe[:,None]*self.RB*(R>.04)[:,None]
        Jm[:,2,self.nshape:]=-2*GG[:,None]/safe[:,None]**3*self.RB*(R>.04)[:,None]
        residual=[metric.ravel()];jacobian=[Jm.reshape(-1,self.dim)]
        def padded(J):
            return np.pad(J,((0,0),)*(J.ndim-1)+((0,self.nrad),))
        def hinge(v,J,weight):
            residual.append((weight*np.maximum(v,0)).reshape(-1))
            jacobian.append((weight*np.where((v>0)[...,None],J,0)).reshape(-1,self.dim))
        hinge(.08-R,np.concatenate((np.zeros((len(X),self.nshape)),-self.RB),axis=1),3.)
        hinge(np.abs(k)-(1/self.r-.008),padded(np.sign(k)[:,:,None]*dk),.18)
        Ja=padded(-da);Ja[:,self.nshape:]+=.18*self.L*self.RB*(R>.04)[:,None]
        hinge(.18*self.L*safe-area,Ja,.4)
        hinge(.02-X[:,1],padded(-dX[:,1,:]),.7)
        AX=np.concatenate((self.HX,X,mirror(X)))
        AN=np.concatenate((self.HN,N,mirror(N)))
        DX=np.concatenate((np.zeros((len(self.HX),3,self.nshape)),dX,dX*np.array([1.,-1.,1.])[None,:,None]))
        DN=np.concatenate((np.zeros((len(self.HN),3,self.nshape)),dN,dN*np.array([1.,-1.,1.])[None,:,None]))
        C={s:AX+s*self.r*AN for s in (-1,0,1)}
        DC={s:DX+s*self.r*DN for s in (-1,0,1)}
        gaps=[]
        for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2)):
            dd,ii=cKDTree(C[b]).query(C[a],workers=1)
            unit=(C[a]-C[b][ii])/np.maximum(dd,1e-14)[:,None]
            grad=-np.einsum("ni,nid->nd",unit,DC[a]-DC[b][ii])
            hinge(m*self.r-dd-2e-9,padded(grad),.65)
            gaps.append(float(np.min(dd-m*self.r)))
        projections=C[-1]@self.directions.T
        extrema=np.unique(np.r_[np.argmax(projections,axis=0),np.argmin(projections,axis=0)])
        Dmat=distance.cdist(C[-1][extrema],C[-1][extrema])
        ii,jj=np.unravel_index(np.argsort(Dmat.ravel())[-128:],Dmat.shape)
        ia,ib=extrema[ii],extrema[jj];length=Dmat[ii,jj]
        unit=(C[-1][ia]-C[-1][ib])/np.maximum(length,1e-14)[:,None]
        Jdiam=np.einsum("ni,nid->nd",unit,DC[-1][ia]-DC[-1][ib])
        hinge(length+2*self.r-self.diameter,padded(Jdiam),1.5)
        residual.append(2e-5*z);jacobian.append(2e-5*np.eye(self.dim))
        rr=np.concatenate(residual);JJ=np.concatenate(jacobian)
        eig=np.linalg.eigvalsh(np.stack((np.stack((re,rf/np.sqrt(2)),axis=1),
                                       np.stack((rf/np.sqrt(2),rg),axis=1)),axis=1))
        diag=dict(cost=float(rr@rr),metric_spectral=float(np.abs(eig).max()),
            metric_rms=float(np.sqrt(np.mean(metric*metric))),max_curvature=float(np.abs(k).max()),
            minimum_area=float(area.min()),minimum_radius=float(R.min()),
            inside_ball_diameter_estimate=float(length.max()+2*self.r),ball_gaps=gaps,
            free_points=len(X),whole_points=len(AX))
        if self.best is None or diag["cost"]<self.best[0]:
            self.best=(diag["cost"],z.copy(),diag);self.rows.append(dict(call=self.calls,**diag))
            if len(self.rows)%8==1:print("RADIAL_CLOSED_CAP_STEP",json.dumps(self.rows[-1]),flush=True)
        self.cache=(z.copy(),rr,JJ,diag,j,R)
        return self.cache[1:]
    def fun(self,z):return self.calculate(z)[0]
    def jac(self,z):return self.calculate(z)[1]

def full_check(j,R,data,H,rad,L,r):
    X,N,G,k,area=geometry(j);HX,HN=retained(data,H,rad,512,49)
    AX=np.concatenate((HX,X,mirror(X)));AN=np.concatenate((HN,N,mirror(N)))
    C={s:AX+s*r*AN for s in (-1,0,1)}
    gaps=[float(cKDTree(C[b]).query(C[a],workers=1)[0].min()-m*r)
          for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2))]
    verts=C[-1][ConvexHull(C[-1]).vertices];diam=0.
    for q in range(0,len(verts),256):
        diam=max(diam,float(distance.cdist(verts[q:q+256],verts).max()))
    W=G.copy();W[:,0,0]/=L*L;W[:,0,1]/=L*R;W[:,1,0]/=L*R;W[:,1,1]/=R*R
    err=float(np.abs(np.linalg.eigvalsh(W)-1).max())
    return dict(metric_spectral=err,max_curvature=float(np.abs(k).max()),minimum_area=float(area.min()),
        minimum_radius=float(R.min()),ball_gaps=gaps,inside_ball_diameter=diam+2*r,
        free_points=len(X),whole_points=len(AX)),N,G

def main(config,out):
    cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True);start=time.perf_counter()
    restore(cfg["parent"],out/"literal-parent")
    data=load_boundary(out/"literal-parent"/cfg["parent"]["members"][0])
    rows=[]
    for number,seed in enumerate(cfg["caps"]):
        L,H,rad=seed["length"],seed["height"],seed["flat_radius"]
        degree,angular=cfg["radial_degree"],cfg["angular_degree"]
        t=np.linspace(0,1,cfg["work_radial"]);u=2*np.pi*np.arange(cfg["work_angular"])/cfg["work_angular"]
        base,B,axes,R0,RB=fields(data,t,u,L,H,rad,degree,angular)
        HX,HN=retained(data,H,rad,128,9)
        obj=Objective(base,B,axes,R0,RB,HX,HN,L,cfg["normal_radius"],cfg["diameter_limit"])
        z=np.zeros(obj.dim)
        obj.calculate(z)
        direction=np.sin(np.arange(obj.dim)+.713);direction/=np.linalg.norm(direction)
        eps=1e-7
        analytic=obj.jac(z)[:3*len(base)]@direction
        numerical=(obj.fun(z+eps*direction)[:3*len(base)]-obj.fun(z-eps*direction)[:3*len(base)])/(2*eps)
        derr=float(np.max(np.abs(analytic-numerical)/(1+np.abs(analytic)+np.abs(numerical))))
        if derr>1e-5:raise ArithmeticError(("actual metric derivative",derr))
        print("RADIAL_CLOSED_CAP_INITIAL",number,json.dumps(obj.calculate(z)[2]),"derivative",derr,flush=True)
        answer=least_squares(obj.fun,z,jac=obj.jac,method="trf",tr_solver="lsmr",
            bounds=(-4.,4.),max_nfev=cfg["max_evaluations"],ftol=2e-9,xtol=2e-9,gtol=2e-9,
            tr_options={"maxiter":100},verbose=0)
        best=obj.best[1];work=obj.calculate(best)[2]
        tf=np.linspace(0,1,cfg["check_radial"]);uf=2*np.pi*np.arange(cfg["check_angular"])/cfg["check_angular"]
        bf,BB,aa,rr,RR=fields(data,tf,uf,L,H,rad,degree,angular)
        actual=evaluated(bf,BB,aa,best[:obj.nshape]);target=rr+RR@best[obj.nshape:]
        check,normal,gram=full_check(actual,target,data,H,rad,L,cfg["normal_radius"])
        np.savez_compressed(out/f"entire-radial-cap-{number}.npz",t=tf,u=uf,
            jets=actual.reshape(len(tf),len(uf),6,3),normal=normal.reshape(len(tf),len(uf),3),
            gram=gram.reshape(len(tf),len(uf),2,2),fixed_radial_target=target.reshape(len(tf),len(uf))[:,0],
            spatial_coefficients=best[:obj.nshape],radial_coefficients=best[obj.nshape:],
            radial_degree=degree,angular_degree=angular,material_length=L,height=H,flat_radius=rad)
        write(out/f"entire-radial-cap-{number}-history.json",obj.rows)
        row=dict(index=number,input=seed,working=work,independent_complete=check,
                 actual_metric_direction_error=derr,solver_status=int(answer.status),calls=obj.calls)
        rows.append(row);write(out/"summary-so-far.json",rows)
        print("ACTUAL_ENTIRE_RADIAL_CAP",json.dumps(row),flush=True)
    final=dict(results=rows,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        scope="New whole closed physical reference with one common angularly invariant target candidate. Neither successful metric closure, continuum reach, a fixed-input refinement sequence nor the eventual stationary asymmetric cap is assumed.")
    write(out/"summary.json",final);print("ENTIRE_RADIAL_CLOSED_CAP_RESULT",json.dumps(final),flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(a.config,a.out)
