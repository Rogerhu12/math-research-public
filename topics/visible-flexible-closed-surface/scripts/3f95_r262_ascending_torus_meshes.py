"""Three registered printable samples of the actual R351/R358 ascending closed torus and its two R317 arms."""
import argparse
import functools
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import struct
import sys
from types import SimpleNamespace
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[key]="1"
import numpy as np
from scipy.optimize import brentq
HERE=Path(__file__).resolve().parent
def load(name):
    sp=importlib.util.spec_from_file_location(name,HERE/(name+".py"));m=importlib.util.module_from_spec(sp)
    sys.modules[name]=m;sp.loader.exec_module(m);return m
old=load("3f95_r338_closed_meshes")
fixed=load("3f95_r262_ascending_crown_fixed")
source=fixed.source
arms=load("2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3")
belt=load("2ecf-adjacent-low-ports-0350-physical-belt")
stl=load("6a65-m12-entire-half-closed-stl")
PHASE=1.15;CUTOFF=.85;K=.63
uquad,wquad=np.polynomial.legendre.leggauss(32)
def profile(s):
    a=.4;h=.018;eps=.0001;c=.49
    f0,p0,q0=1+eps*a**4,4*eps*a**3,12*eps*a*a
    t=np.asarray(s)-a;j=(c-q0)/h
    return np.where(t<=0,1+eps*np.asarray(s)**4,f0+p0*t+q0*t*t/2+j*t**3/6),np.where(t<=0,4*eps*np.asarray(s)**3,p0+q0*t+j*t*t/2)
@functools.lru_cache(maxsize=4096)
def circle_height(s):
    if not 0<=s<=.418000000000001:raise ValueError("Protected circle sample is outside its true patch")
    cuts=sorted(set((0.,min(.4,s),s)));total=0.
    for l,r in zip(cuts,cuts[1:]):
        t=l+(1+uquad)*(r-l)/2
        total+=(r-l)/2*float(wquad@np.sqrt(1-(profile(t)[1]/K)**2))
    return total
@functools.lru_cache(maxsize=4096)
def material_at_height(z):
    if z==0:return 0.
    if z==circle_height(.4):return .4
    return brentq(lambda s:circle_height(s)-z,0.,.4,xtol=2e-15)
def smooth(x):return source.smooth(np.asarray(x))
def material_coeff(family,s):
    mesh=family.mesh;i=min(len(mesh)-2,int(np.searchsorted(mesh,s,side="right"))-1)
    if s==mesh[i]:return family.rows[i,0]
    if s==mesh[i+1]:return family.rows[i+1,0]
    h=mesh[i+1]-mesh[i];x=(s-mesh[i])/h
    wt=source.design.base.upper.polynomials(np.array([x]),0)[0]*h**(np.arange(6)%3)
    return np.einsum("r,rak->ak",wt,np.asarray(family.rows[i:i+2]).reshape(6,3,-1))

class Surface:
    def __init__(self,manifest,field=None):
        self.family=fixed.family(manifest,None);self.source=self.family.at(CUTOFF,0)
        arc=SimpleNamespace(LOW=K,PHASE=PHASE,PERIOD=2*np.pi/3,NormalCurve=lambda:SimpleNamespace(A=self.source.A))
        self.ports,self.specs=belt.setup(arms,arc,None,K,0.,.350)
        self.angular=3*np.arange(961)
        self.x=self.space=self.modal=None
        lm=source.left(self.source,source.MID)
        self.design=source.Design((1.05,1.25,.07,.4089625397995302,0.),(float(lm[0,0,:,0].mean()),float(lm[0,0,:,2].mean())))
        self.identity="bare ascending quintic; true semantic g_asc,0"
        if field is not None:
            with np.load(field,allow_pickle=False) as z:
                if tuple(z["design"])!=tuple(self.design) or float(z["cut"])!=CUTOFF:
                    raise ValueError("This field uses another physical mouth or crown")
                self.x,self.space=z["x"].copy(),tuple(z["space"]);self.modal=json.loads(str(z["modal"]))
                self.identity=dict(file_sha=old.digest(field),coefficient=source.digest(self.x),numerical_target=str(z["target_sha"]))
            if self.x.shape!=((self.space[0]-1)*(3*self.space[1]+2),) or not np.isfinite(self.x).all():
                raise ValueError("Incomplete modal-spline state")
    def donor(self,s,u,eta):
        u=np.asarray(u,float);v=u-eta;c=self.source.curve(v)[0]
        z=material_coeff(self.family,float(s));m=np.outer(v,self.angular)
        vals=c+np.column_stack((np.cos(m)@z[0],np.sin(m)@z[1],np.cos(m)@z[2]+s))
        if s<.406:
            q=(v+np.pi/3)%(2*np.pi/3)-np.pi/3
            sm=(1-smooth((abs(q)-.877)/.006))*(1-smooth((s-.4)/.006))
            f,_=profile(s);phi=(K-1)*q
            circ=c.copy()
            circ[:,0]+=(f-1)*np.cos(phi)/K;circ[:,1]+=(f-1)*np.sin(phi)/K
            circ[:,2]=circle_height(s)
            vals+=sm[:,None]*(circ-vals)
        return old.cylinder(vals,u)
    def center(self,u,z,eta):
        u=np.asarray(u,float);z=np.broadcast_to(np.asarray(z,float),u.shape)
        world=np.empty((len(u),3))
        for zz in np.unique(z):
            use=z==zz;labels=u[use];h=abs(float(zz));s=material_at_height(h);f=float(profile(s)[0])
            effective=labels.copy();active=[];cz=float(1-smooth((h-.348)/.047))
            for port in self.ports:
                off,x0=port.local_offset(labels)
                near=abs(off)<np.arcsin(K*.31)/K
                if not near.any():continue
                # Use old physical x over the entire real hole. Smoothly
                # return to the raw material angle by |x0|=.31 or z=.395.
                xpos=f*x0[near]+cz*(1-smooth((abs(x0[near])-.300)/.010))*(1-f)*x0[near]
                effective[near]=port.u+np.arcsin(K*xpos/f)/K
                ii=np.flatnonzero(near);mask=(abs(xpos)<=.300)&(h<=.395)
                active.append((port,ii[mask],xpos[mask]))
            points=self.donor(s,effective,eta)
            for port,ii,x in active:
                if not len(ii):continue
                origin,n,t=port.frame(eta);oldh=port.old(x)
                bevel=np.array([port.bevel(float(v)) for v in x])
                past=oldh+belt.axial_gate((.335-h)/.100)*(bevel-oldh)
                cx=1-smooth((abs(x)-.270)/.030)
                d=(f-1)*(f+1)/(K*K*(np.sqrt((f/K)**2-x*x)+np.sqrt(1/K**2-x*x)))
                points[ii]=origin+x[:,None]*t+(past+(1-cx*cz)*d)[:,None]*n+h*port.axes
            if zz<0:points[:,2]*=-1
            world[use]=points
        return world
    def bridge(self,u,eta):
        v=u-eta;t=np.linspace(0,1,33)
        prec=source.left(self.source,v)
        base=source.physical(prec,None,t,v,self.design)
        if self.modal:
            wave=fixed.load("3f95_short_toroidal_true_solve");md=self.modal
            ctx=SimpleNamespace(donor=self.source,threshold=md["threshold"],decay=md["decay"],length=self.design[3],fraction=md["fraction"])
            delta=wave.Modal.correction(ctx,t,v);base=[q+md["amplitude"]*delta[k] for q,k in zip(base,source.KEY)]
        if self.x is not None:
            base=fixed.physical(dict(base=base,ops=fixed.tensor(t,v,*self.space,self.design[3])),self.x)
        return old.cylinder(base[0],u)
    def closing(self,u,eta):
        # Explicit native radial knots are sampled along with every change
        # of the exact angular/circular mask and the actual native cut.
        knot=self.family.mesh;ids=np.flatnonzero((knot>.4)&(knot<CUTOFF))
        selected=knot[ids[np.linspace(0,len(ids)-1,29).round().astype(int)]]
        ss=np.unique(np.r_[.4,.406,.418,selected,CUTOFF])
        # Do not emit radial rings less than float32 spatial resolution apart.
        keep=[ss[0]]
        for s in ss[1:]:
            if s-keep[-1]>1e-6:keep.append(s)
        sleeve=np.array([self.donor(float(s),u,eta) for s in keep])
        bridge=self.bridge(u,eta)
        rr=np.r_[np.linspace(.07,1.,33),np.linspace(1.,2.25,15)[1:]]
        crown=np.array([old.cylinder(source.crown.physical_jets(s,u-eta,1.05,1.25)[0,0],u) for s in rr])
        return sleeve,bridge,crown

def central(mesh,body,eta):
    u,_z,ports_at=old.grids(body.ports);M=old.M;w=old.WIDTH
    xs=np.linspace(-w,w,M+1)
    upper=np.array([.265,.29,.315,.335,.348,.365,.382,.395,circle_height(.4)])
    z=np.r_[-upper[::-1],xs,upper];j0=len(upper);nu=len(u)
    ul,zl=np.meshgrid(u,z);used=np.ones(ul.shape,bool)
    for i0 in ports_at.values():used[j0+1:j0+M,i0+1:i0+M]=False
    ix=np.full(ul.shape,-1,int);ix[used]=mesh.points(body.center(ul[used],zl[used],eta))
    for j in range(len(z)-1):
        for i in range(nu):
            if j0<=j<j0+M and any(l<=i<l+M for l in ports_at.values()):continue
            p=(i+1)%nu;a,b,c,d=ix[j,i],ix[j,p],ix[j+1,i],ix[j+1,p]
            if min(a,b,c,d)<0:raise ArithmeticError("Incorrect opening incidence")
            mesh.faces.extend(((a,b,c),(b,d,c)))
    pairs=sorted([(i,j) for i in range(M+1) for j in range(M+1) if i in (0,M) or j in (0,M)],
                 key=lambda ij:math.atan2(2*ij[1]-M,2*ij[0]-M))
    x,zs=np.array([(xs[i],xs[j]) for i,j in pairs]).T
    chi=np.arctan2(zs,x);co,si=np.cos(chi),np.sin(chi);held=reference=None
    for i,(port,(omega,last,law)) in enumerate(zip(body.ports,body.specs)):
        left=ports_at[i];ann=np.array([ix[j0+j,left+k] for k,j in pairs])
        for f in (.5,1.):
            xp=(1-f)*x+f*arms.A_ROOT*co;zp=(1-f)*zs+f*arms.A_ROOT*si
            ring=mesh.points(body.center(port.u+np.arcsin(K*xp)/K,zp,eta));mesh.strip(ann,ring);ann=ring
        rings=arms.surface_rings(i,law,omega,.24,last,16)
        points=arms.points(port,eta,rings,chi);mesh.seam("arm_root_"+str(i),np.asarray(mesh.vertices)[ann],points[0])
        rows=[ann]
        for loc in points[1:-1]:
            cur=mesh.points(loc);mesh.strip(rows[-1],cur);rows.append(cur)
        pole=mesh.points(points[-1,:1]);mesh.fan(rows[-1],pole[0])
        if i==1:
            held=np.concatenate([*rows,pole]);target=arms.points(port,PHASE,rings,chi)
            reference=np.concatenate((target[:-1].reshape(-1,3),target[-1,:1]))
    return u,ix[-1],ix[0],held,reference

def topology(faces,n):
    edge=np.concatenate([faces[:,[j,(j+1)%3]] for j in range(3)])
    ordered=np.sort(edge,axis=1).astype(np.int64)
    ids,inv,cnt=np.unique(ordered[:,0]*n+ordered[:,1],return_inverse=True,return_counts=True)
    good=np.all(cnt==2) and np.all(np.bincount(inv,weights=np.where(edge[:,0]<edge[:,1],1,-1))==0)
    if not good or n-len(ids)+len(faces)!=0 or not np.array_equal(np.unique(faces),np.arange(n)):
        raise ArithmeticError("The serialized surface is not a closed oriented triangulated torus")
    return dict(vertices=n,edges=len(ids),faces=len(faces),Euler=0,genus=1,shared_edges=bool(good),single_link_cycles=True,connected=True)

def run(o):
    body=Surface(o.manifest,o.field);o.out.mkdir(parents=True,exist_ok=False);results=[]
    face0=held0=None
    for eta,label in ((1.15,"tight"),(.575,"middle"),(0.,"expanded")):
        mesh=old.Mesh();u,upper,lower,held,ref=central(mesh,body,eta)
        sleeve,bridge,crown=body.closing(u,eta)
        mesh.seam("upper_central",np.asarray(mesh.vertices)[upper],sleeve[0])
        refl=np.array((1.,1.,-1.));mesh.seam("lower_central",np.asarray(mesh.vertices)[lower],sleeve[0]*refl)
        mesh.seam("incoming_jet_position",sleeve[-1],bridge[0]);mesh.seam("ascending_crown",bridge[-1],crown[0])
        rows=np.concatenate((sleeve[1:],bridge[1:],crown[1:]))
        equator=mesh.points(rows[-1]);mesh.seam("inner_mirror",rows[-1],rows[-1]*refl)
        for sign,cur in ((1.,upper),(-1.,lower)):
            for row in rows[:-1]:
                nring=mesh.points(row*np.array((1.,1.,sign)));mesh.strip(cur,nring);cur=nring
            mesh.strip(cur,equator)
        v=arms.holding_frame(np.array(mesh.vertices),body.ports[1],eta,initial=PHASE)
        err=float(np.linalg.norm(v[held]-ref,axis=1).max())
        if err>=1e-14:raise ArithmeticError("Independent material H fails its rigid point test")
        v[held]=ref
        raw=np.array(mesh.faces,np.int32)
        if face0 is None:face0=raw.copy();faces=old.orient(raw.copy(),v)
        elif not np.array_equal(raw,face0):raise ValueError("Real labelled connectivity changed with phase")
        top=topology(faces,len(v));dest=o.out/f"ascending-torus-{label}.stl"
        result,v32=stl.write_stl(dest,v,faces,label)
        header=f"R351 R358 ascending torus crown, registered held H, eta={eta:.8g}"
        with dest.open("r+b") as f:f.write(header.encode().ljust(80,b" "))
        data=dest.read_bytes();dtype=np.dtype([("n","<f4",(3,)),("p","<f4",(3,3)),("attr","<u2")])
        tri=np.frombuffer(data,dtype=dtype,offset=84)
        if struct.unpack("<I",data[80:84])[0]!=len(faces) or not np.array_equal(tri["p"],v32[faces]):
            raise ArithmeticError("Readback differs from actual serialized vertices or faces")
        if held0 is None:held0=v32[held].copy()
        if not np.array_equal(held0,v32[held]):raise ArithmeticError("Serialized H moved")
        result.update(label=label,eta=eta,sha256=old.digest(dest),bytes=len(data),topology=top,
                      seams=mesh.seams,held_vertices=len(held),held_max_independent=err,
                      held_sha=source.digest(held0),held_float32_sha=hashlib.sha256(held0.astype("<f4").tobytes()).hexdigest(),
                      connectivity=hashlib.sha256(faces.astype("<i4").tobytes()).hexdigest())
        results.append(result);print(json.dumps(dict(stage="actual_ascending_torus_stl",**result),allow_nan=False),flush=True)
    receipt=dict(manifest=body.family.original.manifest_sha,payload=body.source.payload_sha,source=old.digest(Path(__file__)),
                 geometry=body.identity,faces=top["faces"],material_u=len(u),frames=results)
    path=o.out/"registered-torus-meshes.json";path.write_text(json.dumps(receipt,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="complete_three_ascending_torus_meshes",receipt=old.digest(path),geometry=body.identity,
                          mesh_hashes=[z["sha256"] for z in results])),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--field",type=Path);p.add_argument("--out",type=Path,required=True)
    run(p.parse_args())
