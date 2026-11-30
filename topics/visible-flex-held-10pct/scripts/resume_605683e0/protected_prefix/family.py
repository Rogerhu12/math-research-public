"""Complete shared-C2 field and exact protected-cylinder phase evaluator.

The mathematical map is the R147 tensor plus its entire material curve,
the rational Cartesian cap, reflected half and fixed straight cylinder.
Floating evaluations and meshes do not replace continuous certificates.
Intermediate fields only permit static unmarked export.
"""
import argparse, hashlib, json, math, sys, time
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as cheb
SCRIPTS=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(SCRIPTS),str(SCRIPTS/"resume_605683e0/q20")]
from smallcut_c2_representative import SharedJetQuintic
from material_phase import FinitePhaseCurve
from regular_cap_factory import FIXED_R052_W030 as DISK
from regular_tensor_cap import polynomials
from regular_tensor_certificate import convert

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

class Prefix:
    def __init__(self,path):
        with np.load(path,allow_pickle=False) as z:self.data={k:z[k] for k in z.files}
        z=self.data
        self.rep=SharedJetQuintic(z["knots"],z["jets"])
        self.amplitude=SharedJetQuintic(z["knots"],z["alpha_jets"])
        self.odd=z["odd"];self.even=z["even"];self.no=len(self.odd);self.iz=2*self.no
        self.P=z["core_projection"];self.E0=float(z["chart_E0"])
        self.warp=float(z["chart_warp"]);self.end=float(z["knots"][-1])
        self.arc=bool(z["phase_exact_arc"]);self.k=float(z["phase_curvature"]);self.S=float(z["phase_halfwidth"])
        saved=z["phase_jets"].copy()
        class SavedPhase:
            def _phase_fields(self,u):
                if len(u)!=saved.shape[1]:raise ValueError("Different saved material partition")
                return dict(phi=saved[0].copy(),kappa=saved[1].copy(),kappa_u=saved[2].copy())
        self.curve=FinitePhaseCurve(SavedPhase(),int(z["phase_count"]),self.arc,self.k,self.S)
        self.O=np.array([0.,self.curve.Y-1/self.k,0.])
        if z["alpha_jets"][0,0,0]!=1 or np.any(z["alpha_jets"][1:,0,0]!=0):
            raise ValueError("A complete inlet two-jet is required")
        if np.any(z["alpha_jets"][...,-1]!=0):raise ValueError("The material correction must vanish to second order at the cap")
        if abs(self.warp)>=1:raise ValueError("Noninvertible material chart")
        self.rate=float(z["radius_jets"][1,0,-1]);self.acc=float(z["radius_jets"][2,0,-1])
    def chart(self,s):
        s=np.atleast_1d(np.asarray(s,float));t=np.clip(4*s/self.end-3,0,1);scale=4/self.end
        return (self.warp*(1-t**3*(10-15*t+6*t*t)),
                -30*self.warp*t*t*(1-t)**2*scale,
                -60*self.warp*t*(1-t)*(1-2*t)*scale**2)
    def inverse(self,s,u):
        e,ep,epp=self.chart(s);u=np.atleast_1d(u)
        psi=np.broadcast_to(u,(len(e),len(u))).copy()
        for _ in range(12):psi-=(psi-e[:,None]*np.sin(2*psi)/2-u[None,:])/(1-e[:,None]*np.cos(2*psi))
        if np.max(abs(psi-e[:,None]*np.sin(2*psi)/2-u[None,:]))>2e-13:
            raise ArithmeticError("Material inverse evaluation failed")
        return psi,e,ep,epp
    def values(self,s,u,twojet=False):
        s=np.atleast_1d(np.asarray(s,float));u=np.remainder(np.atleast_1d(np.asarray(u,float)),2*np.pi)
        psi,e,ep,epp=self.inverse(s,u)
        co=np.cos(psi[...,None]*self.odd);si=np.sin(psi[...,None]*self.odd)
        ce=np.cos(psi[...,None]*self.even);se=np.sin(psi[...,None]*self.even)
        def finite(c,d=0):
            bx,by,bz=((co,si,ce),(-si,co,-se),(-co,-si,-ce))[d]
            x=np.einsum("si,sui->su",c[:self.no].T,bx*self.odd**d)
            y=np.einsum("si,sui->su",c[self.no:self.iz].T,by*self.odd**d)
            z=np.einsum("si,sui->su",c[self.iz+1:].T,bz*self.even**d)
            if d==0:z+=c[self.iz,:,None]
            return np.stack((x,y,z),axis=-1)
        u0=psi-self.E0*np.sin(2*psi)/2
        core=self.curve.evaluate(u0.ravel())
        C=[core[name].reshape(psi.shape+(3,)) for name in ("F","Ft","Ftt")]
        pp=np.broadcast_to(self.P[:,None],(len(self.P),len(s)))
        rem=[C[0]-finite(pp)]
        aa=[self.amplitude(s,j)[0][:,None,None] for j in range(3)]
        x=finite(self.rep(s))+aa[0]*rem[0]
        if not twojet:return x
        v0=1-self.E0*np.cos(2*psi);v1=2*self.E0*np.sin(2*psi)
        rem+=[C[1]*v0[...,None]-finite(pp,1),C[2]*v0[...,None]**2+C[1]*v1[...,None]-finite(pp,2)]
        xs=finite(self.rep(s,1))+aa[1]*rem[0];xss=finite(self.rep(s,2))+aa[2]*rem[0]
        xp=finite(self.rep(s),1)+aa[0]*rem[1];xpp=finite(self.rep(s),2)+aa[0]*rem[2]
        xsp=finite(self.rep(s,1),1)+aa[1]*rem[1]
        rho=1-e[:,None]*np.cos(2*psi);rp=2*e[:,None]*np.sin(2*psi)
        us=-ep[:,None]*np.sin(2*psi)/2;uss=-epp[:,None]*np.sin(2*psi)/2
        usp=-ep[:,None]*np.cos(2*psi);ps=-us/rho
        pss=-(uss+2*usp*ps+rp*ps*ps)/rho;pu=1/rho;puu=-rp/rho**3;psu=-(usp+rp*ps)/rho**2
        fs=xs+xp*ps[...,None];fu=xp*pu[...,None]
        fss=xss+2*xsp*ps[...,None]+xpp*ps[...,None]**2+xp*pss[...,None]
        fuu=xpp*pu[...,None]**2+xp*puu[...,None]
        fsu=xsp*pu[...,None]+xpp*(ps*pu)[...,None]+xp*psu[...,None]
        return x,fs,fss,fu,fuu,fsu

class Cap:
    def __init__(self,tensor,field,basis):
        self.polys,self.definition=polynomials(tensor,field,basis,radius=DISK.radius,slope=DISK.slope,metric_sha=DISK.sha256)
        self.degree=max(map(len,self.polys.values()))-1;self.parts=[];self.rounding=0.
        for axis in range(3):
            tags=[tag for tag,row in sorted(self.polys.items()) if tag[0]==axis and any(row)]
            modes=np.asarray([tag[1] for tag in tags]);coeff=[]
            for tag in tags:
                mid,rad=convert(self.polys[tag],tag[1],axis,"position",self.degree,radius=DISK.radius)
                self.rounding+=float(np.sum(rad));coeff.append(mid)
            coeff=np.asarray(coeff).T
            self.parts.append((modes,coeff,cheb.chebder(coeff,1,scl=2/DISK.radius,axis=0),
                               cheb.chebder(coeff,2,scl=2/DISK.radius,axis=0)))
        self.pole=np.array([0.,0.,float(self.polys[2,0][0])])
    def values(self,r,u,twojet=False):
        r=np.atleast_1d(np.asarray(r,float));u=np.atleast_1d(np.asarray(u,float))
        if np.any(r<0) or np.any(r>DISK.radius):raise ValueError("Outside the polar disk")
        fields=[np.zeros((len(r),len(u),3)) for _ in range(6 if twojet else 1)]
        for axis,(ms,c,cr,crr) in enumerate(self.parts):
            angle=ms[:,None]*u[None,:];t=np.sin(angle) if axis==1 else np.cos(angle)
            dt=ms[:,None]*(np.cos(angle) if axis==1 else -np.sin(angle));dtt=-ms[:,None]**2*t
            a=cheb.chebval(2*r/DISK.radius-1,c).T;fields[0][...,axis]=a@t
            if twojet:
                b=cheb.chebval(2*r/DISK.radius-1,cr).T;d=cheb.chebval(2*r/DISK.radius-1,crr).T
                fields[1][...,axis]=b@t;fields[2][...,axis]=d@t
                fields[3][...,axis]=a@dt;fields[4][...,axis]=a@dtt;fields[5][...,axis]=b@dt
        fields[0][r==0]=self.pole
        return tuple(fields) if twojet else fields[0]

def transform(x,angle,origin):
    c,s=math.cos(angle),math.sin(angle);y=np.array(x,copy=True)
    y[...,0]=c*(x[...,0]-origin[0])-s*(x[...,1]-origin[1])+origin[0]
    y[...,1]=s*(x[...,0]-origin[0])+c*(x[...,1]-origin[1])+origin[1]
    return y

def write_ply(path,vertices,faces):
    header=("ply\nformat binary_little_endian 1.0\ncomment Exact map in R147/R138 source; floating evaluation\n"
            f"element vertex {len(vertices)}\nproperty double x\nproperty double y\nproperty double z\n"
            f"element face {len(faces)}\nproperty list uchar uint vertex_indices\nend_header\n")
    rows=np.empty(len(faces),dtype=np.dtype([("count","u1"),("index","<u4",(3,))]))
    rows["count"]=3;rows["index"]=faces
    with Path(path).open("wb") as f:
        f.write(header.encode());f.write(np.asarray(vertices,dtype="<f8").tobytes());f.write(rows.tobytes())
    if Path(path).stat().st_size>=5_000_000:raise ValueError("Each time mesh must be smaller than 5 MB")

def mesh(prefix,cap,alpha,ns,nr,na,nc,column,omega,held_width,marker):
    u=2*np.pi*np.arange(na)/na
    if marker:
        uc=np.pi/2+omega/2
        # Resolve the fixed nonzero marker in the actual output mesh.
        u=np.sort(np.unique(np.r_[u,uc+np.array([-.005,-.0025,0.,.0025,.005])]))
        na=len(u)
    moving=u-alpha
    upper=prefix.values(np.linspace(0,prefix.end,ns+1),moving)
    disk=cap.values(np.linspace(0,DISK.radius,nr+1),moving)
    upper[...,2]+=column/2;disk[...,2]+=column/2
    lower_disk=disk.copy();lower_disk[...,2]*=-1
    lower_prefix=upper.copy();lower_prefix[...,2]*=-1
    curve=prefix.curve.evaluate(np.remainder(moving,2*np.pi))["F"]
    zs=np.linspace(-column/2,column/2,nc+1)[1:]
    cylinder=np.broadcast_to(curve,(nc,na,3)).copy();cylinder[:,:,2]=zs[:,None]
    rings=np.concatenate((lower_disk[1:],lower_prefix[-2::-1],cylinder,upper[1:],disk[-2:0:-1]),axis=0)
    vertices=np.concatenate((lower_disk[0,:1],rings.reshape(-1,3),disk[0,:1]))
    vertices=transform(vertices,prefix.k*alpha,prefix.O)
    held_ids=np.array([],dtype=np.int64)
    if marker:
        zz=np.linspace(-column/2,column/2,nc+1)
        ids=1+(nr+ns-1+np.arange(nc+1))[:,None]*na+np.arange(na)[None,:]
        du=np.remainder(u-(np.pi/2+omega/2)+np.pi,2*np.pi)-np.pi
        keep=abs(du)<=held_width/2
        # On the exact circle, T_alpha Gamma(u-alpha)=Gamma(u).
        # Evaluate this identity directly to keep held vertices bitwise fixed.
        fixed=np.broadcast_to(prefix.curve.evaluate(u)["F"],(nc+1,na,3)).copy()
        fixed[:,:,2]=zz[:,None]
        rr=(du[None,:]**2+zz[:,None]**2)/(.005**2)
        eta=1e-9*np.maximum(1-rr,0)**4
        phi=np.pi/2+prefix.k*(u-np.pi/2)
        normal=np.column_stack((np.cos(phi),np.sin(phi),np.zeros_like(phi)))
        fixed+=eta[...,None]*normal[None,:,:]
        vertices[ids[:,keep]]=fixed[:,keep]
        held_ids=ids[:,keep].ravel()
    count=len(rings);j=np.arange(na,dtype=np.uint32);jn=(j+1)%na
    blocks=[np.column_stack((np.zeros(na,dtype=np.uint32),1+jn,1+j))]
    for i in range(count-1):
        a=1+i*na+j;b=1+i*na+jn;c=1+(i+1)*na+j;d=1+(i+1)*na+jn
        blocks.extend((np.column_stack((a,b,c)),np.column_stack((b,d,c))))
    blocks.append(np.column_stack((1+(count-1)*na+j,1+(count-1)*na+jn,
                                  np.full(na,len(vertices)-1,dtype=np.uint32))))
    return vertices,np.concatenate(blocks).astype(np.uint32),held_ids

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("tensor","capstate","basis","out"):p.add_argument("--"+name,type=Path,required=True)
    for name in ("tensor","capstate","basis"):p.add_argument("--expected-"+name,required=True)
    p.add_argument("--static",action="store_true");p.add_argument("--times",default="0,.25,.5,.75,1")
    p.add_argument("--omega",type=float,default=.9485);p.add_argument("--held-width",type=float,default=.7015)
    p.add_argument("--column",type=float,default=.02)
    p.add_argument("--prefix-rings",type=int,default=256);p.add_argument("--cap-rings",type=int,default=96)
    p.add_argument("--angles",type=int,default=128);p.add_argument("--column-rings",type=int,default=8)
    a=p.parse_args();start=time.monotonic()
    for name in ("tensor","capstate","basis"):
        if digest(getattr(a,name))!=getattr(a,"expected_"+name):raise ValueError("Different actual input "+name)
    prefix=Prefix(a.tensor);cap=Cap(a.tensor,a.capstate,a.basis)
    if not a.static and not prefix.arc:raise ValueError("No exact circular window in this intermediate field")
    if not a.static and not (0<a.omega and 0<a.held_width and a.omega+a.held_width<2*prefix.S):
        raise ValueError("The fixed material window leaves the actual circular arc")
    times=[0.] if a.static else [float(t) for t in a.times.split(",")]
    if any(t<0 or t>1 for t in times):raise ValueError("Time domain is the fixed interval [0,1]")
    if a.column<=.01:raise ValueError("The marker support requires the stated fixed cylinder")
    a.out.mkdir(exist_ok=True,parents=True);u=2*np.pi*np.arange(2048)/2048
    upper=prefix.values([prefix.end],u,True);disk=cap.values([DISK.radius],u,True)
    rate=prefix.rate;acc=prefix.acc
    target=(disk[0],rate*disk[1],rate**2*disk[2]+acc*disk[1],disk[3],disk[4],rate*disk[5])
    mismatch=[float(np.linalg.norm(x-y,axis=-1).max()) for x,y in zip(upper,target)]
    center=prefix.values([0.],u,True);gamma=prefix.curve.evaluate(u)["F"]
    center_errors=[float(np.linalg.norm(center[0][0]-gamma,axis=-1).max()),
                   float(np.linalg.norm(center[1][0]-np.array([0.,0.,1.]),axis=-1).max()),
                   float(np.linalg.norm(center[2][0],axis=-1).max())]
    outputs=[];held_reference=None;held_error=0.
    for i,t in enumerate(times):
        vertices,faces,held=mesh(prefix,cap,t*a.omega,a.prefix_rings,a.cap_rings,a.angles,a.column_rings,
                                 a.column,a.omega,a.held_width,not a.static)
        if len(held):
            if held_reference is None:held_reference=vertices[held].copy()
            held_error=max(held_error,float(np.linalg.norm(vertices[held]-held_reference,axis=1).max()))
        path=a.out/("closed-static.ply" if a.static else f"held-family-{i:03d}.ply")
        write_ply(path,vertices,faces)
        outputs.append(dict(time=t,alpha=t*a.omega,file=path.name,bytes=path.stat().st_size,
                            sha256=digest(path),vertices=len(vertices),triangles=len(faces),held_vertices=len(held),
                            maximum_radius_sample=float(np.linalg.norm(vertices,axis=1).max())))
    result=dict(scope="Actual unmarked static closed map" if a.static else "R138 protected phase and fixed marker family",
        tensor_sha256=digest(a.tensor),cap_state_sha256=digest(a.capstate),basis_sha256=digest(a.basis),
        mathematical_definition="R147 shared jets and exact phase integral; rational Cartesian cap; reflected half; R111 fixed cylinder; R138 phase and fixed material normal graph",
        exact_cap_twojet=cap.definition,exact_circular_arc=prefix.arc,marker_applied=not a.static,
        continuous_bounds_in_separate_certificates=True,completion_claim="none: evaluation and mesh output only",
        maximum_sample_held_displacement=held_error,
        same_fixed_parameters_for_all_times=True,omega=a.omega,held_material_width=a.held_width,column_length=a.column,
        marker_height=0. if a.static else 1e-9,marker_material_radius=.005,
        evaluation_seam_twojet_errors=mismatch,evaluation_center_twojet_errors=center_errors,
        cap_chebyshev_coefficient_enclosure_sum=cap.rounding,outputs=outputs,seconds=time.monotonic()-start)
    (a.out/"evaluation.json").write_text(json.dumps(result,indent=2)+"\n");print(json.dumps(result),flush=True)
if __name__=="__main__":main()
