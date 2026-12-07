"""Independent Dirichlet modes of the physical positive caps on the joined sphere.

The input is the previously verified material stereographic disk of radius .64.
We solve on the larger disk of radius .8. Active extensions use material radius
and attach at the original radius 1.38 to the same whole physical reference.
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import lstsq
from scipy.special import eval_jacobi
from numpy.polynomial.legendre import leggauss, legvander, Legendre

cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
data=Path(sys.argv[3])
spec=importlib.util.spec_from_file_location("physical_cap",cfg["kernel"])
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
mul=mod._product
unary=mod._unary
R=11.
disk=.80
aspect=.51

def const(v):
    y=np.zeros(np.shape(v)+(6,));y[...,0]=v
    return y

def scalar(x):
    return const(np.asarray(x,dtype=float))

def reciprocal(x):
    t=1/x[...,0]
    return unary(x,t,-t*t,2*t**3)

def sine(x):
    a=x[...,0];return unary(x,np.sin(a),np.cos(a),-np.sin(a))

def cosine(x):
    a=x[...,0];return unary(x,np.cos(a),-np.sin(a),-np.cos(a))

def one(x):
    return const(np.ones(x.shape[:-1]))

def coords(x,z):
    return one(x)+ (mul(x,x)+mul(z,z))/(4*R*R)

def sphere_angles(x,z):
    den=coords(x,z)
    a=mul(z,reciprocal(R*den));t=a[...,0];s=np.sqrt(1-t*t)
    lat=unary(a,np.arcsin(t),1/s,t/s**3)
    at=mul(x,reciprocal(R*(2*one(x)-den)));t=at[...,0];b=1+t*t
    th=unary(at,np.arctan(t),1/b,-2*t/b**2)
    return lat,th

def reference_height(x,z):
    x=scalar(x);z=scalar(z);x[...,1]=1.;z[...,2]=1.
    la,th=sphere_angles(x,z)
    return aspect*R*(mul(cosine(la),cosine(th/aspect))-one(la))

def modes(order):
    return [(m,j) for m in range(0,order+1,2) for j in range((order-m)//2+1)]

def basis(x,z,indices):
    """Cartesian two-jets of even Zernike modes, with zero or prescribed trace."""
    x=np.array(x,copy=False)/disk;z=np.array(z,copy=False)/disk
    w=x+1j*z;t=x*x+z*z;u=2*t-1
    res=np.empty((len(x),6,len(indices)))
    for i,(m,j) in enumerate(indices):
        c=w**m
        c1=m*w**max(0,m-1)
        c2=m*(m-1)*w**max(0,m-2)
        H=np.stack([c.real,c1.real,-c1.imag,c2.real,-c2.imag,-c2.real],axis=1)
        if j>=0:
            p=eval_jacobi(j,1,m,u)
            dp=(j+m+2)*eval_jacobi(j-1,2,m+1,u) if j>0 else 0.
            ddp=(j+m+2)*(j+m+3)*eval_jacobi(j-2,3,m+2,u) if j>1 else 0.
            v=(1-t)*p;d=(1-t)*dp-p;dd=(1-t)*ddp-2*dp
            Q=np.stack([v,2*x*d,2*z*d,2*d+4*x*x*dd,4*x*z*dd,2*d+4*z*z*dd],axis=1)
            H=mul(H,Q)
        H[:,1:3]/=disk;H[:,3:]/=disk**2;res[:,:,i]=H
    return res

def chart(x,z):
    den=1+(x*x+z*z)/(4*R*R)
    return 1/den**2,-x/(2*R*R*den),-z/(2*R*R*den)

def cov(jet,lx,lz):
    return (jet[...,3]-lx*jet[...,1]+lz*jet[...,2],jet[...,4]-lz*jet[...,1]-lx*jet[...,2],
            jet[...,5]+lx*jet[...,1]-lz*jet[...,2])

def equation(f,X,Z,B=None):
    g,lx,lz=chart(X,Z);a,b,c=cov(f,lx,lz)
    residual=a*c-b*b-(g*g-g*(f[:,1]**2+f[:,2]**2))/R**2
    if B is None:return residual
    a1,b1,c1=cov(B.transpose(0,2,1),lx[:,None],lz[:,None])
    J=c[:,None]*a1+a[:,None]*c1-2*b[:,None]*b1
    J+=(2*g/R**2)[:,None]*(f[:,1,None]*B[:,1]+f[:,2,None]*B[:,2])
    return residual,J

def samples(nr,na,shift=.5):
    v,ww=leggauss(nr);r=disk*np.sqrt((v+1)/2)
    u=(np.arange(na)+shift)*np.pi/(2*na)
    return (r[:,None]*np.cos(u)).ravel(),(r[:,None]*np.sin(u)).ravel(),np.repeat(np.sqrt(ww),na)

class Graph:
    def __init__(self,order,amplitudes):
        self.indices=modes(order);self.a=np.asarray(amplitudes)
        x,z,w=samples(order+5,order+4)
        B=basis(x,z,self.indices)
        f0=reference_height(x,z)+basis(x,z,[(4,-1),(6,-1)])@self.a
        self.coef=np.zeros(len(self.indices))
        self.history=[]
        for step in range(12):
            f=f0+B@self.coef
            r,J=equation(f,x,z,B)
            norm=float(np.linalg.norm(w*r));self.history.append(norm)
            if norm<5e-14:break
            A=J*w[:,None];sc=np.linalg.norm(A,axis=0)
            d=lstsq(A/sc,-r*w,lapack_driver="gelsy")[0]/sc
            scale=1.
            for it in range(15):
                fn=f+B@(scale*d);g,lx,lz=chart(x,z);aa,ab,bb=cov(fn,lx,lz)
                if np.all(aa<0) and np.all(aa*bb>ab**2) and np.linalg.norm(w*equation(fn,x,z))<norm*(1-1e-12):break
                scale*=.5
            else:break
            self.coef+=scale*d
        self.all=[(4,-1),(6,-1)]+self.indices
        self.weights=np.r_[self.a,self.coef]
    def jet(self,x,z):
        return reference_height(x,z)+basis(x,z,self.all)@self.weights
    def report(self,order):
        x,z,_=samples(2*order+7,2*order+3,.23)
        x=np.r_[x,0.,disk*np.cos(np.linspace(0,np.pi/2,503))]
        z=np.r_[z,0.,disk*np.sin(np.linspace(0,np.pi/2,503))]
        f=self.jet(x,z);g,lx,lz=chart(x,z);a,b,c=cov(f,lx,lz)
        eig=np.sqrt((a-c)**2+4*b*b)
        return dict(order=order,pde_error=float(abs(equation(f,x,z)).max()),largest_height_eigenvalue=float(((a+c+eig)/2).max()),
                    min_vertical_normal=float(np.sqrt(1-(f[:,1]**2+f[:,2]**2)/g).min()),iterations=self.history)
    def connection(self,x,z):
        f=self.jet(x,z);g,lx,lz=chart(x,z)
        fx,fz=f[:,1],f[:,2];xx,xz,zz=f[:,3],f[:,4],f[:,5]
        A=np.sqrt(g-fx*fx);B=-fx*fz/A;C=np.sqrt(g-fz*fz-B*B)
        Ax=(g*lx-fx*xx)/A;Az=(g*lz-fx*xz)/A
        Bx=-(xx*fz+fx*xz+B*Ax)/A;Bz=-(xz*fz+fx*zz+B*Az)/A
        Cx=(g*lx-fz*xz-B*Bx)/C;Cz=(g*lz-fz*zz-B*Bz)/C
        gx=(Bx-Az)/C;gz=(Cx+B*gx)/A
        return np.stack([A,B,C,Ax,Az,Bx,Bz,Cx,Cz,gx,gz],axis=1),f
    def develop(self,x,z,n):
        # Integrate the flat spin connection on radial material paths, then
        # integrate the actual coframe along the very same paths.
        xx=np.r_[-1,Legendre.basis(n-1).deriv().roots(),1.]
        nodes=(xx+1)/2;V=legvander(xx,n-1)
        M=np.stack([Legendre.basis(i).integ()(xx)-Legendre.basis(i).integ()(-1) for i in range(n)],axis=1)/2
        P=np.linalg.solve(V.T,M.T).T
        result=[]
        for first in range(0,len(x),42):
            X=x[first:first+42];Z=z[first:first+42]
            arr,h=self.connection((X[:,None]*nodes).ravel(),(Z[:,None]*nodes).ravel())
            A,B,C,Ax,Az,Bx,Bz,Cx,Cz,gx,gz=arr.reshape(len(X),n,11).transpose(2,0,1)
            ga=(gx*X[:,None]+gz*Z[:,None])@P.T
            e=np.stack([np.cos(ga),np.sin(ga)],axis=-1)
            v=np.stack([-np.sin(ga),np.cos(ga)],axis=-1)
            radial=(A*X[:,None]+B*Z[:,None])[:,:,None]*e+(C*Z[:,None])[:,:,None]*v
            U=np.einsum("n,bnj->bj",P[-1],radial)
            e=e[:,-1];v=v[:,-1]
            sc=lambda t:t[:,-1,None]
            Ua=sc(A)*e;Ub=sc(B)*e+sc(C)*v
            Uaa=sc(Ax)*e+sc(A*gx)*v
            Uab=sc(Az)*e+sc(A*gz)*v
            Ubb=sc(Bz-C*gz)*e+sc(Cz+B*gz)*v
            U=np.stack([U,Ua,Ub,Uaa,Uab,Ubb],axis=1)
            H=h.reshape(len(X),n,6)[:,-1]
            result.append(np.stack([U[:,:,0],H,U[:,:,1]],axis=-1))
        return np.concatenate(result)

def original(x,z):
    xx=scalar(x);zz=scalar(z);xx[:,1]=1.;zz[:,2]=1.
    l,p=sphere_angles(xx,zz)
    raw=dict(all_station_count=len(x),spindle_station_ids=np.arange(len(x)),material_latitude_six=l,material_longitude_six=p,
             true_rho_cutoff_six=one(xx),physical_y_reflection_sign=np.ones(len(x)),spindle_R=R,reference_aspect=aspect,reference_height_shift=0.)
    obj=mod.ReleasedSpindleCaps(raw)
    return obj.reference

def compose(F,X,Z):
    V=np.empty_like(F);V[:,0]=F[:,0]
    for a in [1,2]:
        V[:,a]=F[:,1]*X[:,a,None]+F[:,2]*Z[:,a,None]
    for a,b,j in [(1,1,3),(1,2,4),(2,2,5)]:
        V[:,j]=F[:,1]*X[:,j,None]+F[:,2]*Z[:,j,None]+F[:,3]*(X[:,a]*X[:,b])[:,None]+F[:,5]*(Z[:,a]*Z[:,b])[:,None]
        V[:,j]+=F[:,4]*(X[:,a]*Z[:,b]+X[:,b]*Z[:,a])[:,None]
    return V

def material_map(L,TH):
    ca=cosine(L);d=2*R*reciprocal(one(L)+mul(ca,cosine(TH)))
    X=mul(d,mul(ca,sine(TH)));Z=mul(d,sine(L))
    rr=mul(X,X)+mul(Z,Z)
    ii=rr[:,0]>.66**2
    sm=rr[ii];a=sm[:,0];r=unary(sm,np.sqrt(a),.5/np.sqrt(a),-.25/(a*np.sqrt(a)))
    v=np.clip((r[:,0]-.66)/.22,0.,1.)
    q=.66+.22*(v-2.5*v**4+3*v**5-v**6)
    d=1-(10*v**3-15*v**4+6*v**5);dd=-30*v*v*(1-v)**2/.22
    scale=one(rr);scale[ii]=mul(unary(r,q,d,dd),reciprocal(r))
    return mul(X,scale),mul(Z,scale)

def geometry(W,N0):
    a,b=W[:,1],W[:,2];nn=np.cross(a,b);nn/=np.linalg.norm(nn,axis=1)[:,None]
    nn*=np.sign(np.einsum("ni,ni->n",nn,N0))[:,None]
    G=W[:,1:3]@W[:,1:3].swapaxes(1,2);L=np.linalg.inv(np.linalg.cholesky(G))
    B=np.einsum("nki,ni->nk",W[:,3:],nn)[:,[0,1,1,2]].reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@B@L.swapaxes(1,2));x=W[:,0];c=x-.944*nn
    p=np.zeros_like(c);p[:,1]=np.clip(c[:,1],-3.16,3.16)
    return np.array([abs(k).max(),2*np.linalg.norm(x,axis=1).max(),2*np.linalg.norm(c,axis=1).max()+1.888,-np.einsum("ni,ni->n",c-p,nn).min()])

def audit(G):
    ii=np.arange(1,12);x=.46*np.cos(ii*.72);z=.44*np.sin(ii*.48)
    e=.00027
    f=lambda dx,dz:G.develop(x+dx,z+dz,17)[:,0]
    W=G.develop(x,z,20)
    st=np.array([-2,-1,1,2]);ww=np.array([1,-8,8,-1])/(12*e)
    wt=np.array([-1,16,16,-1])/(12*e*e)
    xx=np.stack([f(j*e,0) for j in st]);zz=np.stack([f(0,j*e) for j in st])
    D=[f(0,0),np.einsum("n,nci->ci",ww,xx),np.einsum("n,nci->ci",ww,zz),
       np.einsum("n,nci->ci",wt,xx)-30*W[:,0]/(12*e*e),0,
       np.einsum("n,nci->ci",wt,zz)-30*W[:,0]/(12*e*e)]
    D[4]=sum(ww[i]*ww[j]*f(a*e,b*e) for i,a in enumerate(st) for j,b in enumerate(st))
    return np.max(np.linalg.norm(W-np.stack(D,axis=1),axis=-1),axis=0)

cache=np.load(next(data.rglob("original-planar-spindle-cap-coordinates-and-true-cutoff-two-jets.npz")))
ids=cache["spindle_station_ids"];taper=cache["true_rho_cutoff_six"];mirror=cache["physical_y_reflection_sign"]
X,Z=material_map(cache["material_latitude_six"],cache["material_longitude_six"])
xy=np.stack([X[:,0],Z[:,0]],axis=1)
rounded=np.round(abs(xy),14);uni,indices,inv=np.unique(rounded,axis=0,return_index=True,return_inverse=True)
pr=abs(xy[indices]);xx,zz=pr.T
S=np.where(xy>=0,1.,-1.);sg=np.stack([S[:,0],np.ones(len(S)),S[:,1]],axis=1)
sj=np.stack([np.ones(len(S)),S[:,0],S[:,1],np.ones(len(S)),S[:,0]*S[:,1],np.ones(len(S))],axis=1)
reference=original(xx,zz)
world=np.load(next(data.rglob("complete-height-matched-closed-racetrack-hard-saddles-and-positive-spindle-caps.npz")))
whole=np.concatenate([world["world_six_global_rows"].reshape(-1,6,3),world["pole_six"]])
N=np.vstack([world["world_normal"].reshape(-1,3),[0,-1,0],[0,1,0]])
filt=np.ones(len(whole),bool);filt[ids]=False;unchanged=geometry(whole[filt],N[filt])
hard=cache["true_polar_material_radius"]<.64+1e-12
W0=whole[ids];G0=W0[hard,1:3]@W0[hard,1:3].swapaxes(1,2);gL=np.linalg.inv(np.linalg.cholesky(G0))
actual_report=[]
for case,amp in enumerate(cfg["amplitudes"]):
    stages=[];previous=None;held=None
    for order in cfg["orders"]:
        G=Graph(order,amp);stage=G.report(order)
        hx,hz,_=samples(18,15,.23)
        pred=G.jet(hx,hz)
        stage["six_height_refinement"]=None if previous is None else np.max(abs(pred-previous),axis=0).tolist()
        previous=pred
        np.savez_compressed(out/f"cap-Dirichlet-coefficients-case{case}-degree{order}.npz",
             order=order,amplitude=amp,indices=np.asarray(G.indices),coefficient=G.coef,history=G.history)
        stages.append(stage)
        print("elliptic physical solve",case,json.dumps(stage),flush=True)
    held=audit(G)
    W=G.develop(xx,zz,17);W[:,0,1]-=G.jet(np.array([0.]),np.array([0.]))[0,0]
    D=W-reference
    D=sg[:,None,:]*sj[:,:,None]*D[inv]
    D=compose(D,X,Z)
    for j in range(3):D[:,:,j]=mul(D[:,:,j],taper)
    D[:,:,1]*=mirror[:,None]
    F=W0+D
    g=F[hard,1:3]@F[hard,1:3].swapaxes(1,2)
    rel=np.max(abs(np.linalg.eigvalsh(gL@g@gL.swapaxes(1,2))-1))
    phys=np.maximum(unchanged,geometry(F,N[ids]))
    outname=f"positive-spindle-two-higher-boundary-modes-true-physical-cap-{case}.npz"
    np.savez_compressed(out/outname,spindle_station_ids=ids,physical_delta_six=D,amplitudes=amp,
            indices=np.asarray(G.all),coefficient=G.weights)
    full=dict(amplitudes=amp,active=len(ids),representatives=len(xx),coordinate_rounding=float(np.max(abs(abs(xy)-pr[inv]))),
              largest_displacement=float(np.linalg.norm(D[:,0],axis=1).max()),hard_relative_gram=float(rel),
              whole_geometry=phys.tolist(),spatial_independent_difference=held.tolist(),stages=stages)
    actual_report.append(full)
    (out/"true-free-positive-cap-Darboux-Dirichlet-and-world-development.json").write_text(json.dumps(actual_report,indent=2)+"\n")
    print("complete new physical cap",json.dumps({k:v for k,v in full.items() if k!="stages"}),flush=True)
