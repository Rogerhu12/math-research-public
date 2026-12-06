"""Actual complete initial bridges from the new mixed-curvature translation disk.

The entire analytic donor and mirrored receiver are included with paired normals.
This is a new physical closure search; no shared-metric completion is claimed.
"""
import argparse,hashlib,importlib.util,json,time
from pathlib import Path
import numpy as np
from numpy.polynomial import Polynomial,Legendre
from scipy.spatial import cKDTree,ConvexHull,distance
from scipy.optimize import least_squares
REFLECTION_HEIGHT=-1.015
RADIUS=1.0
DIAMETER_LIMIT=9.90
FIELD=None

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
def donor_data(count):
    u=2*np.pi*np.arange(count)/count
    jets,n=FIELD.rim_chart(np.ones_like(u),u,1.)
    speed=np.linalg.norm(jets[:,1],axis=-1)
    traces=np.stack((jets[:,0],jets[:,1]/speed[:,None],
                     jets[:,3]/speed[:,None]**2))
    coeff=np.fft.fft(traces,axis=1)/count
    return dict(coeff=coeff,frequencies=np.fft.fftfreq(count)*count,count=count)

def end_data(data,u,phase):
    k=data["frequencies"]
    e=np.exp(1j*np.outer(u,k))
    upper=np.stack([np.stack([np.real(e@((1j*k[:,None])**d*data["coeff"][j]))
                              for d in (0,1,2)]) for j in (0,1,2)])
    lower_jets,_=FIELD.cylinder(-.20+np.zeros_like(u),u)
    X,Es,Eu,Ess,Esu,Euu=np.moveaxis(lower_jets,1,0)
    lower=np.stack((np.stack((X,Eu,Euu)),np.stack((Es,Esu,0*Es)),
                    np.stack((Ess,0*Es,0*Es))))
    return upper,lower
def bridge_basis(data,t,u,phase,L,degree=4,harmonics=5):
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
    if point:y[...,2]+=2*REFLECTION_HEIGHT
    return y
def hard(data,full=False):
    ns,nu=(161,768) if full else (25,128)
    si=np.unique(np.r_[np.linspace(0,1,ns),.98,.99,.995,1.])
    ui=2*np.pi*np.arange(nu)/nu
    jets,N=FIELD.rim_chart(si[:,None],ui[None,:],1.)
    X=jets[...,0,:].reshape(-1,3);N=N.reshape(-1,3)
    cu=2*np.pi*np.arange(nu)/nu
    cz=np.linspace(-.20,0.,41 if full else 9)
    cj,cn=FIELD.cylinder(cz[:,None],cu[None,:])
    X=np.concatenate((X,cj[...,0,:].reshape(-1,3)))
    N=np.concatenate((N,cn.reshape(-1,3)))
    return np.concatenate((X,mirror(X,True))),np.concatenate((N,mirror(N)))
class Objective:
    def __init__(self,base,basis,hardX,hardN,L,r=RADIUS):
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
        hinge(np.abs(k)-0.995,np.sign(k)[...,None]*dk,.32)
        hinge(.16*self.L-area,-da,.6)
        center=X-self.r*N-np.array([0,0,REFLECTION_HEIGHT])
        norm=np.linalg.norm(center,axis=-1);Dc=dX-self.r*dN
        hinge(REFLECTION_HEIGHT-X[:,2],-dX[:,2],2.0)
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
        hinge(far_distance-(DIAMETER_LIMIT-2*self.r),ddiam,2.0)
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
            if self.calls%8==1:print("NEW_TRANSLATION_BRIDGE_STEP",json.dumps(self.rows[-1]),flush=True)
        self.cache=(z.copy(),residual,jac,diag,j)
        return self.cache[1:]
    def fun(self,z):return self.calculate(z)[0]
    def jac(self,z):return self.calculate(z)[1]
def scalar_diagnostics(j,hardX,hardN,r=RADIUS):
    X,N,G,k,area=geom(j)
    AX=np.concatenate((hardX,X,mirror(X,True)));AN=np.concatenate((hardN,N,mirror(N)))
    C={s:AX+s*r*AN for s in (-1,0,1)}
    gaps=[float(cKDTree(C[b]).query(C[a],workers=1)[0].min()-m*r)
          for a,b,m in ((-1,0,1),(1,0,1),(-1,1,2))]
    center=C[-1]-np.array([0,0,REFLECTION_HEIGHT])
    vertices=C[-1][ConvexHull(C[-1]).vertices]
    diameter=0.
    for begin in range(0,len(vertices),256):
        diameter=max(diameter,float(distance.cdist(vertices[begin:begin+256],vertices).max()))
    return dict(curvature=float(np.max(abs(k))),minimum_area=float(np.min(area)),signed_gaps=gaps,
        inside_ball_diameter=diameter+2*r,inside_ball_circumball_diameter=float(2*np.linalg.norm(center,axis=-1).max()+2*r),
        minimum_upper_height=float(X[:,2].min()),free_points=len(X),whole_points=len(AX)),X,N,G
def main(config,out):
    global FIELD
    start=time.perf_counter();cfg=json.loads(config.read_text());out.mkdir(parents=True,exist_ok=True)
    path=Path(cfg["field_source"])
    actual=hashlib.sha1(b"blob "+str(len(path.read_bytes())).encode()+bytes([0])+path.read_bytes()).hexdigest()
    if actual!=cfg["field_blob"]:raise ArithmeticError(("field source changed",actual))
    spec=importlib.util.spec_from_file_location("literal_donor_field",path)
    FIELD=importlib.util.module_from_spec(spec);spec.loader.exec_module(FIELD)
    data=donor_data(cfg["endpoint_fourier_count"])
    HX,HN=hard(data);FX,FN=hard(data,True);results=[]
    # Independent direct values keep the spectral endpoint approximation visible.
    up=2*np.pi*(np.arange(769)+.371)/769
    direct,_=FIELD.rim_chart(np.ones_like(up),up,1.)
    approx,_=end_data(data,up,0.)
    endpoint=dict(position=float(np.max(abs(approx[0,0]-direct[:,0]))),
                  first_angular=float(np.max(abs(approx[0,1]-direct[:,2]))),
                  second_angular=float(np.max(abs(approx[0,2]-direct[:,5]))))
    print("NEW_TRANSLATION_ENDPOINT_DISCREPANCY",json.dumps(endpoint),flush=True)
    for index,item in enumerate(cfg["new_bridges"]):
        L=item["material_length"];t=np.linspace(0,1,33);u=2*np.pi*np.arange(128)/128
        base,B,trig=bridge_basis(data,t,u,0.,L)
        z=np.zeros((B.shape[-1],3))
        z[0,2]=item["top_rounding"];z[2,2]=-item["top_rounding"]
        z[0,1]=item["side_shift"];z[2,1]=item["side_rounding"]
        obj=Objective(base,B,HX,HN,L)
        before=obj.calculate(z.ravel())[2]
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
            err=np.abs(numerical-analytic)/(1+np.abs(numerical)+np.abs(analytic))
            errors[key]=float(np.max(err[mask]))
        derivative_error=max(errors.values())
        if derivative_error>3e-5:raise ArithmeticError(("new physical derivative",errors))
        print("NEW_TRANSLATION_BRIDGE_DIFFERENTIAL",index,json.dumps(errors),json.dumps(before),flush=True)
        result=least_squares(obj.fun,z.ravel(),jac=obj.jac,bounds=(-5,5),method="trf",tr_solver="lsmr",
            max_nfev=cfg["max_evaluations"],ftol=2e-8,xtol=2e-8,gtol=2e-8,verbose=0)
        zz=obj.best[1];working=obj.calculate(zz)[2]
        uf=2*np.pi*np.arange(768)/768;tf=np.linspace(0,1,129)
        bb,BC,_=bridge_basis(data,tf,uf,0.,L)
        actual=bb+np.einsum("njk,ka->nja",BC,zz.reshape(-1,3))
        check,X,N,G=scalar_diagnostics(actual,FX,FN)
        np.savez_compressed(out/f"new-complete-translation-bridge-{index}.npz",
            t=tf,u=uf,six=actual.reshape(len(tf),len(uf),6,3),
            normal=N.reshape(len(tf),len(uf),3),metric=G.reshape(len(tf),len(uf),2,2),
            coefficients=zz.reshape(-1,3),material_length=L,hard_position=FX,hard_normal=FN)
        write(out/f"new-translation-bridge-{index}-history.json",obj.rows)
        rec=dict(index=index,parameters=item,working=working,independent_full_geometry=check,
            analytic_direction_error=derivative_error,objective_calls=obj.calls,solver_status=int(result.status))
        results.append(rec);write(out/"summary-so-far.json",results)
        print("ACTUAL_COMPLETE_TRANSLATION_BRIDGE",json.dumps(rec),flush=True)
    answer=dict(results=results,endpoint_spectral_error=endpoint,seconds=time.perf_counter()-start,
        source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        donor_source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        scope="New initial physical closures of the actual mixed-curvature translation donor. All complete hard pieces and paired outward normals are included. The spectral endpoint discrepancy, continuous geometry, whole time family and shared metric remain unproved.")
    write(out/"summary.json",answer);print("COMPLETE_TRANSLATION_BRIDGE_RESULT",json.dumps(answer),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--config",type=Path,required=True);p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();main(a.config,a.out)
