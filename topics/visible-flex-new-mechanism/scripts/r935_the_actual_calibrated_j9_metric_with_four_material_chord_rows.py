"""Correct Gauss first on the returned positive J9 metric and fit physical weak and marked rows.

The spatial samples use the restored old continuous-time generator and the *new* fixed
metric's true LC connection. Every update is a product of nilpotent determinant-one
shears. The material witnesses below are developed on four fixed equatorial arcs.
"""
import argparse
import hashlib
import json
from pathlib import Path
import time
import traceback
from math import comb

import numpy as np
from scipy.fft import dct
from scipy.linalg import expm,expm_frechet
from scipy.optimize import least_squares

import r935_global_rational_Gauss_chart_and_full_time_Codazzi_operator as ch
from r935_positive_common_metric_recovery_by_one_global_elliptic_operator import Scalars,AMB


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def mov(a,b):
    return np.einsum("...ij,...j->...i",a,b,optimize=False)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def outer(a,b):
    return a[..., :,None]*b[...,None,:]


def sym(A):
    return (A+ch.adj(A))/2


def bval(C,t):
    d=len(C)-1
    return sum(comb(d,j)*t**j*(1-t)**(d-j)*v for j,v in enumerate(C))


def smooth(x):
    a=np.clip(x,0.,1.)
    return a*a*a*(10+a*(-15+6*a))


def parts(x,phi):
    z=np.tanh(x)[:,None];r=(1/np.cosh(x))[:,None]
    cs=np.cos(phi)[None,:];sn=np.sin(phi)[None,:]
    pack=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),axis=-1)
    n=pack(r*cs,r*sn,z)
    ex=pack(-z*cs,-z*sn,r);ep=pack(-sn,cs,0*z)
    return n,np.stack((ex,ep),axis=-1)


def normalized_derivative(w,x):
    d0=ch.hp.dx(w,x);d1=ch.hp.dq(w)
    co=np.cosh(x).reshape((-1,)+(1,)*(w.ndim-1))
    return d0*co,d1*co


def restore(cfg,files):
    for key,p in files.items():
        if digest(p)!=cfg["frozen_sha256"][key]:
            raise ValueError("Frozen scientific field differs: "+key)
    meta=json.loads(files["positive_summary"].read_bytes())
    row=next(v for v in meta["levels"] if v["harmonic_degree"]==9)
    if [row["native_controls_and_harmonics"]["sha256"],row["frozen_curvature_fields"]["sha256"]]!=[
        digest(files["inverse"]),digest(files["curvature"])] or row["whole_material_positivity"]["ambient_and_tangent_min_lower_exact"]!="1/2":
        raise ValueError("Expected the actual certified J9 inverse and its own LC")
    prior=json.loads(files["antecedent"].read_bytes())
    row0=next(z for z in prior["degrees"] if z["time_degree"]==3)
    if prior["reference"]["sha256"]!=digest(files["reference"]) or row0["global_chart_snapshot"]["sha256"]!=digest(files["snapshot"]):
        raise ValueError("Affine reference or time chart from a different actual material")
    def read(p):
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    ref=read(files["reference"]);snap=read(files["snapshot"]);seen=read(files["inverse"]);curv=read(files["curvature"])
    if not (np.array_equal(ref["x"],snap["target_x"]) and np.array_equal(ref["phi"],snap["target_phi"])
            and int(seen["J"])==9 and str(seen["material_snapshot_sha256"])==digest(files["snapshot"])):
        raise ValueError("Incompatible angular or meridian labeling")
    return ref,snap,seen,curv


class World:
    def __init__(self,ref,snap,inv,lc):
        x,p=ref["x"],ref["phi"]
        self.x=x;self.p=p;self.Q=ref["Q"];self.B=ref["B"]
        self.F=np.moveaxis(ref["frames"],0,-1)
        self.J0=np.linalg.det(self.F)
        self.n,self.round=parts(x,p)
        f=Scalars(x,p,9).apply(inv["coefficients"])[0]
        ambient=np.eye(3)+np.einsum("xpk,kij->xpij",f,AMB)
        self.G=ch.adj(self.Q)@ambient@self.Q
        self.g=np.linalg.inv(self.G)
        self.K=lc["LC_minus_background"];self.Kg=lc["LC_gaussian_curvature"]
        M=ch.adj(self.Q)@snap["ambient_generator_values"]@self.Q
        self.M=ch.trace_free(M)
        self.i0=int(np.argmin(abs(x)))
        self.Bs,self.cal=self.calibrate()
        self.U=self.nilpotents()
        self.z,self.modekeys=self.modes()
        self.A,self.testkeys=self.tests()
        self.nvar=6*self.z.shape[-1]*2

    def calibrate(self):
        B=self.B;G=self.G;g=self.g;Kg=self.Kg
        w=ch.pair(B,B);h=ch.det2(B);K0=Kg/ch.det2(G);d=K0-h
        disc=w*w+4*h*d
        notes=dict(incoming_max_Gauss_density=float(np.max(abs(d))),min_reference_B_squared=float(np.min(w)),
                   min_cofactor_discriminant=float(disc.min()),K_range=[float(Kg.min()),float(Kg.max())])
        if np.min(w)>1.e-10 and np.min(disc)>1.e-10:
            lam=2*d/(w+np.sqrt(disc))
            result=B+ch.times(lam,ch.times(ch.tr(B),np.eye(2))-B)
            notes.update(method="near-reference cofactor",max_cofactor_step=float(np.max(abs(lam))))
        else:
            # A fixed actual positive-K patch contains the zeros of a global
            # tangent direction. Its positivity is checked on the held grid.
            select=np.unravel_index(np.argmax(Kg),Kg.shape)
            axis=self.n[select]
            local=np.eye(3)[np.argmin(abs(axis))]
            local=local-(local@axis)*axis
            local=local/np.linalg.norm(local)
            q=1-np.sum(self.n*axis,axis=-1)
            for rad in (.24,.16,.10,.07,.045,.025):
                cover=q<1-np.cos(rad)
                if np.min(Kg[cover])>0 and np.count_nonzero(cover)>=3:break
            else:raise ArithmeticError("No resolved actual positive region for the bounded global calibration")
            a0,a1=1-np.cos(rad*.45),1-np.cos(rad)
            chi=smooth((q-a0)/(a1-a0))
            V=q[...,None]*local+np.sum(self.n*local,axis=-1)[...,None]*(axis-self.n)
            old=mov(self.F,mov(ch.adj(self.round),V))
            size=dot(old,mov(g,old))
            unit=np.divide(old,np.sqrt(np.maximum(size,1e-32))[...,None])
            flat=mov(g,unit)
            delta=.3
            # Evaluate the cancelling branch stably on either sign of K.
            z=np.hypot(Kg,delta*delta)
            a2=np.where(Kg>=0,delta**4/(2*np.maximum(z+Kg,1e-250)),(z-Kg)/2)
            hfull=np.where(Kg>=0,(z+Kg)/2,delta**4/(2*np.maximum(z-Kg,1e-250)))
            H=np.sqrt(np.where(chi==1,hfull,Kg+chi*chi*a2))
            result=ch.times(H,g)+ch.times(chi*np.sqrt(a2),2*outer(flat,flat)-g)
            notes.update(method="positive-cap shear frame",axis=axis.tolist(),angular_radius=rad,delta=delta,
                         selected_grid_K_min=float(np.min(Kg[cover])),whole_positive_patch_certified=False)
        err=abs(ch.det2(result)-K0)
        if np.max(err)>2e-8*(1+np.max(abs(K0))):
            raise ArithmeticError("The frozen new metric's finite Gauss calibration failed")
        notes["held_postcalibration_det_difference"]=float(np.max(err))
        return result,notes

    def nilpotents(self):
        ambient=np.array([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[0,1,1],[1,0,1]])
        U=[]
        for ej in ambient:
            a=mov(ch.adj(self.round),ej)
            J=np.stack((-a[...,1],a[...,0]),axis=-1)
            U.append(self.F@outer(a,J)@np.linalg.inv(self.F))
        return np.stack(U,axis=2)

    def modes(self):
        u=self.x[:,None];phi=self.p[None,:]
        # A smooth rounded cutoff makes every new direction and test compact
        # inside the actual material chart; the original outer time seed is kept.
        cut=smooth((6.5-abs(u))/.75)
        ring=smooth((abs(u)-2.6)/1.2)*cut
        allp=np.ones_like(phi)
        vals=[cut*allp,ring*allp,cut*np.cos(2*phi),cut*np.sin(2*phi),
              ring*np.cos(3*phi),ring*np.sin(3*phi),ring*np.cos(13*phi),ring*np.sin(13*phi)]
        return np.stack(vals,axis=-1),["cut","ring","cut_cos2","cut_sin2","ring_cos3","ring_sin3","ring_cos13","ring_sin13"]

    def tests(self):
        fields=[];names=[]
        ix=self.F[..., :,0];iy=self.F[..., :,1];Q=self.Q
        Kx=np.einsum("...lij,...i->...lj",self.K,ix);Kp=np.einsum("...lij,...i->...lj",self.K,iy)
        def one(f,key):
            for j in range(3):
                v=f[...,None]*Q[...,j,:]
                dx,dp=normalized_derivative(mov(Q,v),self.x)
                vx=mov(ch.adj(Q),dx)+mov(Kx,v)
                vp=mov(ch.adj(Q),dp)+mov(Kp,v)
                fields.append(sym(outer(ix,vp)-outer(iy,vx)))
                names.append(key+"_"+str(j))
        for j,name in enumerate(self.modekeys):
            one(self.z[...,j],name)
        # Independent sign across the two physical rings and higher transfer modes.
        ring=self.z[...,1];p=self.p[None,:];north=np.tanh(self.x)[:,None]
        for k in (1,6,16,26):
            one(ring*np.cos(k*p),"held_cos"+str(k));one(ring*np.sin(k*p),"held_sin"+str(k))
        one(north*ring,"two_rings")
        return np.stack(fields),names


class Batch:
    def __init__(self,W,ii,jj):
        self.W=W
        self.ii=np.asarray(ii,int);self.jj=np.asarray(jj,int)
        pick=lambda arr:arr[self.ii,self.jj]
        self.B=pick(W.Bs);self.z=pick(W.z);self.U=pick(W.U)
        self.M=W.M[:,self.ii,self.jj]
        self.G=pick(W.G);self.Kg=pick(W.Kg)
    def at(self,t,alpha,jac=False,numerator=False):
        m=bval(self.M,t);q=ch.det2(m)/4
        den=1+q
        if np.min(den)<.1:
            raise ArithmeticError("The restored physical Cayley sheet approached its pole")
        E=ch.times(1-q,np.eye(2))+m
        if not numerator:E=ch.times(1/den,E)
        b=ch.adj(E)@self.B@E
        coeff=alpha.reshape(6,len(self.W.modekeys),2)
        timevals=np.array([1.,2*t-1])
        factors=np.eye(2)+ch.times(self.z@(coeff@timevals).T,self.U)
        pre=[np.broadcast_to(np.eye(2),b.shape)]
        for j in range(6):pre.append(pre[-1]@factors[:,j])
        P=pre[-1]
        value=ch.adj(P)@b@P
        if not jac:return value,den
        suffix=np.broadcast_to(np.eye(2),b.shape)
        db=[None]*6
        for j in reversed(range(6)):
            dp=pre[j]@self.U[:,j]@suffix
            db[j]=2*sym(ch.adj(dp)@b@P)
            suffix=factors[:,j]@suffix
        return value,den,np.stack(db,axis=1)


class Weak:
    def __init__(self,W,istep,jstep):
        x=W.x;p=W.p
        ii=np.unique(np.r_[0,np.arange(0,len(x),istep),len(x)-1])
        jj=np.arange(0,len(p),jstep)
        if len(p)%jstep:raise ValueError("Nonperiodic longitude decimation")
        X,Y=np.meshgrid(ii,jj,indexing="ij")
        self.b=Batch(W,X.ravel(),Y.ravel())
        A=W.A[:,self.b.ii,self.b.jj]
        dx=np.gradient(x[ii]);dx[0]/=2;dx[-1]/=2
        weights=(dx/np.cosh(x[ii])**2)[:,None]*np.ones((1,len(jj)))*(2*np.pi/len(jj))
        self.A=A*weights.ravel()[None,:,None,None]
        norms=np.sqrt(np.sum(A*A*weights.ravel()[None,:,None,None],axis=(1,2,3)))
        self.norm=np.maximum(norms,1e-4)
        self.A/=self.norm[:,None,None,None]
    def read(self,t,alpha,jac=False):
        state=self.b.at(t,alpha,jac);b=state[0]
        values=np.einsum("knij,nij->k",self.A,b,optimize=True)
        if not jac:return values
        vb=np.einsum("knij,ncij->kcn",self.A,state[2],optimize=True)
        j=np.einsum("kcn,nm,h->kcmh",vb,self.b.z,[1.,2*t-1],optimize=True)
        return values,j.reshape(len(values),-1)

class Developing:
    def __init__(self,W):
        self.W=W
        self.qscale=1/np.cosh(W.x)[:,None,None]
        vx,vp=(W.F[..., :,j]*self.qscale for j in (0,1))
        e1=vx/np.sqrt(dot(vx,mov(W.g,vx)))[...,None]
        q=vp-e1*dot(e1,mov(W.g,vp))[...,None]
        e2=q/np.sqrt(dot(q,mov(W.g,q)))[...,None]
        self.e=e1,e2
        self.v=vx,vp
        self.alg=[]
        e=mov(W.Q,e1)
        for v,ed in zip((vx,vp),(ch.hp.dx(e,W.x),ch.hp.dq(e)),strict=True):
            cov=mov(ch.adj(W.Q),ed)+np.einsum("...lij,...i,...j->...l",W.K,v,e1)
            om=dot(e2,mov(W.g,cov))
            gen=np.zeros(om.shape+(4,4))
            gen[...,1,0]=om;gen[...,0,1]=-om
            gen[...,0,3]=dot(e1,mov(W.g,v));gen[...,1,3]=dot(e2,mov(W.g,v))
            self.alg.append(gen)
        self.eqi=W.i0
        self.eq=Batch(W,np.full(len(W.p),W.i0),np.arange(len(W.p)))
        self.marks=np.arange(8)*len(W.p)//8
        if len(W.p)%8:raise ValueError("The equatorial grid must contain all fixed material marks")

    @staticmethod
    def second(a,h1,h2):
        a[...,2,0]=h1;a[...,0,2]=-h1
        a[...,2,1]=h2;a[...,1,2]=-h2
        return a

    def generators(self,form):
        return [self.second(a.copy(),dot(self.e[0],mov(form,v)),dot(self.e[1],mov(form,v)))
                for a,v in zip(self.alg,self.v,strict=True)]

    def equator(self,t,alpha,jac=False,sub=1,frame=False):
        from scipy.signal import resample
        vals=self.eq.at(t,alpha,jac)
        e1,e2=(v[self.eqi] for v in self.e);v=self.v[1][self.eqi]
        a=self.second(self.alg[1][self.eqi].copy(),dot(e1,mov(vals[0],v)),dot(e2,mov(vals[0],v)))
        n=len(a);h=2*np.pi/(n*sub)
        # Midpoint Lie group products use the true periodic interpolating rows.
        # Only two independent bending entries enter dA, so two Frechet solves
        # suffice per segment for the derivatives of all 96 amplitudes.
        amid=resample(a,2*n*sub,axis=0)[1::2]
        if jac:
            dh1=np.einsum("ni,ncij,nj->nc",e1,vals[2],v)
            dh2=np.einsum("ni,ncij,nj->nc",e2,vals[2],v)
            dirs=np.stack([dh1,dh2],axis=-1)[:,:,None,None,:]*self.eq.z[:,None,:,None,None]*np.array([1.,2*t-1])[None,None,None,:,None]
            dirs=resample(dirs.reshape(n,-1,2),2*n*sub,axis=0)[1::2]
            step1=self.second(np.zeros((4,4)),h,0.);step2=self.second(np.zeros((4,4)),0.,h)
            sens=np.zeros((len(alpha),4,4));dpoints=[]
        F=np.eye(4);points=[];frames=[]
        for k,az in enumerate(amid):
            if k%sub==0:
                frames.append(F.copy());points.append(F[:3,3].copy())
                if jac:dpoints.append(sens[:,:3,3].copy())
            z=h*az
            if jac:
                E,D1=expm_frechet(z,step1)
                D2=expm_frechet(z,step2,compute_expm=False)
                dE=dirs[k,:,0,None,None]*D1+dirs[k,:,1,None,None]*D2
                sens=sens@E+F@dE
            else:E=expm(z)
            F=F@E
        if frame:return np.stack(frames),F
        points=np.stack(points);i=self.marks[:4];j=self.marks[4:]
        chord=points[i]-points[j];dist=np.linalg.norm(chord,axis=-1)
        if np.min(dist)<1.e-8:raise ValueError("A marked developed chord vanished")
        msg=dict(endpoint_frame_error=float(np.linalg.norm(F[:3,:3]-np.eye(3))),endpoint_translation=float(np.linalg.norm(F[:3,3])),
                 max_frame_orthogonality=float(np.max(abs(ch.adj(np.asarray(frames)[:,:3,:3])@np.asarray(frames)[:,:3,:3]-np.eye(3)))))
        if not jac:return dist,msg
        dx=np.stack(dpoints);jdist=np.einsum("ij,ikj->ik",chord/dist[:,None],dx[i]-dx[j])
        return dist,msg,jdist

    @staticmethod
    def rigid_step(z):
        # Exact exponential of the skew-equivariant affine generator in each
        # material meridian slice (the midpoint approximation is spatial).
        rot=z[...,:3,:3];v=z[...,:3,3]
        a=np.sqrt(np.sum(rot*rot,axis=(-2,-1))/2)
        c1=np.sinc(a/np.pi);c2=.5*np.sinc(a/(2*np.pi))**2
        c3=np.divide(1-c1,np.maximum(a*a,1e-300))
        c3=np.where(a<1e-3,1/6-a*a/120+a**4/5040,c3)
        r2=rot@rot
        out=np.broadcast_to(np.eye(4),z.shape).copy()
        out[...,:3,:3]+=ch.times(c1,rot)+ch.times(c2,r2)
        out[...,:3,3]=mov(np.eye(3)+ch.times(c2,rot)+ch.times(c3,r2),v)
        return out

    def cylinder(self,t,alpha,b,sub=2):
        W=self.W;eq,Fend=self.equator(t,alpha,sub=sub,frame=True)
        gen=self.generators(b)[0];frames=np.empty(gen.shape)
        i0=self.eqi;frames[i0]=eq
        for seq in (range(i0+1,len(W.x)),range(i0-1,-1,-1)):
            old=i0
            for i in seq:
                frames[i]=frames[old]@self.rigid_step(.5*(gen[i]+gen[old])*(W.x[i]-W.x[old]))
                old=i
        X=frames[...,:3,3]
        dx,dp=normalized_derivative(X,W.x)
        V=np.stack((dx,dp),axis=-1)
        actual=ch.adj(V)@V;expected=ch.adj(W.F)@W.g@W.F
        diag=np.sqrt(np.diagonal(expected,axis1=-2,axis2=-1))
        err=(actual-expected)/(diag[..., :,None]*diag[...,None,:])
        read={}
        for name,keep in zones(W.x).items():
            read[name]=[float(np.max(abs(err[keep,...,a,b]))) for a,b in ((0,0),(0,1),(1,1))]
        return X,dict(relative_differentiated_X_Gram=read,
                      equator_holonomy_rotation=float(np.linalg.norm(Fend[:3,:3]-np.eye(3))),
                      equator_holonomy_translation=float(np.linalg.norm(Fend[:3,3])),
                      polar_ring_spreads=[float(np.max(np.linalg.norm(q-np.mean(q,axis=0),axis=1))) for q in (X[0],X[-1])])


def zones(x):
    return dict(whole=np.ones(len(x),bool),center=abs(x)<2.,ring=(abs(x)>=2)&(abs(x)<=5.8),tips=abs(x)>5.8)


class Fit:
    def __init__(self,W,weak,dev,times,use,sub,weight):
        self.W=W;self.weak=weak;self.dev=dev;self.times=times;self.use=use;self.sub=sub;self.weight=weight
        self.a=None
        zero=np.zeros(W.nvar)
        lo=dev.equator(0,zero,sub=4)[0];hi=dev.equator(1,zero,sub=4)[0]
        self.initial_lengths0=lo;self.initial_lengths1=hi
        self.start=hi-lo;self.chosen=int(np.argmax(abs(self.start)))
        self.diam=int(np.argmax(lo));self.sign=(1 if self.start[self.chosen]>=0 else -1)
        self.target=None
    def set(self,r):
        self.target=r;self.a=None
    def eval(self,a):
        if self.a is not None and np.array_equal(a,self.a):return self.value,self.jac
        blocks=[];mat=[]
        for t in self.times:
            m,d=self.weak.read(t,a,True)
            blocks.append(m[self.use]/np.sqrt(len(self.times)));mat.append(d[self.use]/np.sqrt(len(self.times)))
        l0,_,j0=self.dev.equator(0,a,True,self.sub)
        l1,_,j1=self.dev.equator(1,a,True,self.sub)
        r=l1-l0-self.start;d=j1-j0
        # A distance change is at most twice the best registered maximum point
        # displacement. This initial selected chord only sets the *design* scale.
        # The true initial diameter remains to be bounded if a global position closes.
        r[self.chosen]=l1[self.chosen]-l0[self.chosen]-2*self.sign*self.target*l0[self.diam]
        d[self.chosen]-=2*self.sign*self.target*j0[self.diam]
        blocks.append(self.weight*r);mat.append(self.weight*d)
        self.a=a.copy();self.value=np.concatenate(blocks);self.jac=np.concatenate(mat)
        return self.value,self.jac

def strong(W,alpha,dev,output=None):
    xx,pp=np.meshgrid(np.arange(len(W.x)),np.arange(len(W.p)),indexing="ij")
    dims=xx.shape
    batch=Batch(W,xx.ravel(),pp.ravel())
    lam,rot=np.linalg.eigh(W.G)
    rg=(rot*np.sqrt(lam)[...,None,:])@ch.adj(rot)
    trprod=lambda a,b:ch.tr(a@b)
    Dcoeff=1-ch.convolution(W.M,W.M,trprod)/8
    floors=[Dcoeff]
    for _ in range(3):
        floors=[p for old in floors for p in ch.bisect_bernstein(old)]
    floor=np.minimum.reduce([q.min(axis=0) for q in floors])
    if floor.min()<=0:raise ArithmeticError("Nodal all-time Cayley denominator lower bound is not positive")
    # D has time degree six; before division E^T B_* E has numerator degree
    # twelve, and the six linear-in-time shears add at most twelve. Differentiate
    # the polynomial numerator before division in space. This keeps the time
    # degree <=30 even for a spatial derivative implemented by a global stencil.
    degree=30
    nodes=(1+np.cos(np.pi*np.arange(degree+1)/degree))/2
    current=[];geo=[];actual=[];positions=[];saved={}
    def cod0(d):
        return mov(d[0],W.F[..., :,1])-mov(d[1],W.F[..., :,0])
    K1=W.K[..., :,0,:];K2=W.K[..., :,1,:]
    def LC(b):
        return W.J0[...,None]*(mov(ch.adj(K2),b[..., :,0])-mov(ch.adj(K1),b[..., :,1]))
    for k,t in enumerate(nodes):
        num,dn=batch.at(float(t),alpha,numerator=True)
        D=dn.reshape(dims);pb=num.reshape(dims+(2,2));b=ch.times(1/D**2,pb)
        dP=ch.ambient_gradient(pb,W.Q,W.x);dd=normalized_derivative(D,W.x)
        c=D[...,None]*(cod0(dP)+LC(pb))-2*(dd[0][...,None]*mov(pb,W.F[..., :,1])-dd[1][...,None]*mov(pb,W.F[..., :,0]))
        current.append(mov(rg,c))
        geo.append(abs(W.J0*(W.Kg-ch.det2(W.G)*ch.det2(b))/np.sqrt(ch.det2(W.G))))
        if k in (0,degree//2,degree):
            d=ch.ambient_gradient(b,W.Q,W.x)
            directly=mov(rg,cod0(d)+LC(b))
            X,rd=dev.cylinder(float(t),alpha,b)
            rd.update(time=float(t),raw_discrete_codazzi=float(np.linalg.norm(directly,axis=-1).max()),
                      compared_product_rule=float(np.linalg.norm(directly-current[-1]/D[...,None]**3,axis=-1).max()))
            actual.append(rd);positions.append(X)
            if output is not None:
                tag={0:"one",degree//2:"half",degree:"zero"}[k]
                saved["B_"+tag]=b;saved["X_"+tag]=X
    coef=dct(np.stack(current),type=1,axis=0)/degree;coef[[0,-1]]*=.5
    C=np.sum(np.linalg.norm(coef,axis=-1),axis=0)/floor**3
    A=np.max(geo,axis=0);full=np.hypot(C,A);by={}
    for key,take in zones(W.x).items():
        by[key]=dict(Gauss=float(A[take].max()),Codazzi=float(C[take].max()),full=float(full[take].max()))
    X1,_,X0=positions
    weights=np.broadcast_to(np.gradient(W.x)[:,None]/np.cosh(W.x[:,None])**2,dims).copy()
    weights[[0,-1]]/=2;weights/=weights.sum()
    a=X0-np.sum(X0*weights[...,None],axis=(0,1))
    b=X1-np.sum(X1*weights[...,None],axis=(0,1))
    cov=np.einsum("xpi,xpj,xp->ij",a,b,weights,optimize=True)
    en=np.sum(weights*(dot(a,a)+dot(b,b)))
    best=np.sqrt(max(0.,en-2*np.linalg.svd(cov,compute_uv=False).sum()))
    result=dict(nodal_all_time_bounds=by,nodal_entire_time_denominator_lower=float(floor.min()),
                discrete_Gauss_samples=degree+1,algebraic_Gauss_preserved_for_all_t=True,
                physical_equatorial_and_meridional_development=actual,developed_material_weighted_full_O3_RMS=float(best),
                initial_cylinder_sample_bounding_box_diagonal=float(np.linalg.norm(np.ptp(X0,axis=(0,1)))),
                initial_cylinder_sample_extent=float(np.max(np.ptp(X0,axis=(0,1)))),
                physical_positions_globally_closed=False,whole_material_curvature_certified=False)
    if output is not None:
        np.savez_compressed(output,alpha=alpha,calibrated_B=W.Bs,phi=W.p,x=W.x,**saved)
        result["fixed_state"]=dict(name=output.name,bytes=output.stat().st_size,sha256=digest(output))
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    keys=("antecedent","positive_summary","reference","snapshot","inverse","curvature")
    for key in ("config","output")+keys:ap.add_argument("--"+key.replace("_","-"),required=True)
    args=ap.parse_args();cfg=json.loads(Path(args.config).read_text())
    p=Path(args.output);p.mkdir(parents=True,exist_ok=True)
    options=cfg["calibrated_fit"];start=time.perf_counter_ns()
    doc=dict(status="entered",frozen_sha256=cfg["frozen_sha256"],levels=[],
             scope="One globally positive fixed inverse metric, actual LC and restored material time generator. The Cayley and additional shear factors preserve the corrected Gauss determinant. Space is sampled; finite weak moments, path developments, a sampled registered displacement and a nodal polynomial time enclosure are distinct. No global sphere position, reach or target displacement is certified.")
    def save():
        doc["elapsed_ns"]=time.perf_counter_ns()-start
        tmp=p/"temp.json";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(p/"summary.json")
    save()
    try:
        W=World(*restore(cfg,{k:Path(getattr(args,k)) for k in keys}))
        dev=Developing(W);alpha=np.zeros(W.nvar)
        doc.update(calibrated=W.cal,reference_shape=[len(W.x),len(W.p)],variables=len(alpha),nilpotent_field_basis=W.modekeys,
                   actual_gram_weak_tests=W.testkeys)
        full=strong(W,alpha,dev,p/"gauss-calibrated-before-shears.npz")
        doc["initial"]=full;save()
        print("CALIBRATED_INITIAL",json.dumps(dict(cal=W.cal,by=full["nodal_all_time_bounds"],positions=full["physical_equatorial_and_meridional_development"]),allow_nan=False),flush=True)
        fit=None
        for j,spec in enumerate(options["levels"]):
            weak=Weak(W,*spec["stride"]);use=np.arange(len(W.testkeys))[:spec["train_tests"]]
            fit=Fit(W,weak,dev,spec["times"],use,spec["equator_sub"],options["chord_weight"])
            fit.set(spec["target"])
            lo=-options["coefficient_limit"];hi=-lo
            incoming=alpha.copy()
            value,jac=fit.eval(alpha);v=np.linspace(-1,1,len(alpha));v/=np.linalg.norm(v)
            h=2.e-6
            jerr=float(np.linalg.norm((fit.eval(alpha+h*v)[0]-fit.eval(alpha-h*v)[0])/(2*h)-jac@v)/(1+np.linalg.norm(jac@v)))
            svals=np.linalg.svd(jac,compute_uv=False)
            row=dict(level=j,fit=spec,initial_combined_residual=float(np.linalg.norm(value)),
                     analytic_Jacobian_centered_difference=jerr,maximum_singular=float(svals[0]),
                     minimum_computed_singular=float(svals[-1]),sv_above_1e_8_relative=int(np.count_nonzero(svals>1e-8*svals[0])),
                     selected_chord=fit.chosen,initial_scale_chord=fit.diam)
            doc["levels"].append(row);save()
            if spec["updates"]:
                sol=least_squares(lambda a:fit.eval(a)[0],alpha,jac=lambda a:fit.eval(a)[1],
                                  bounds=(lo,hi),max_nfev=spec["updates"],xtol=1e-9,ftol=1e-9,gtol=1e-9)
                alpha=sol.x.copy()
                row.update(evaluations=sol.nfev,solver_message=sol.message)
            row.update(final_combined_residual=float(np.linalg.norm(fit.eval(alpha)[0])),
                       max_control=float(np.max(abs(alpha))),max_change_in_controls=float(np.max(abs(alpha-incoming))))
            row["held_weak_and_marks"]=[]
            for t in (0.,.17,.39,.61,.83,1.):
                w=weak.read(t,alpha)
                l,info=dev.equator(t,alpha,sub=4)
                row["held_weak_and_marks"].append(dict(t=t,all_weak_max=float(np.max(abs(w))),all_weak_rms=float(np.sqrt(np.mean(w*w))),
                     raw_weak_max=float(np.max(abs(w*weak.norm))),arc_chords=l.tolist(),**info))
            last,first=(row["held_weak_and_marks"][i] for i in (-1,0))
            delta=np.abs(np.asarray(last["arc_chords"])-first["arc_chords"])
            row.update(developed_two_point_registered_lower=float(np.max(delta)/2),
                       four_initial_chord_scale=float(max(first["arc_chords"])))
            row["read"]=strong(W,alpha,dev,p/f"gauss-calibrated-shears-{j}.npz")
            save()
            print("CALIBRATED_SHEAR_LEVEL",json.dumps({k:v for k,v in row.items() if k!="held_weak_and_marks"},allow_nan=False),flush=True)
        doc["status"]="complete finite fixed-metric corrections and independent global-time nodal readouts"
        save()
    except Exception as e:
        doc.update(status="partial",error=repr(e),traceback=traceback.format_exc());save();raise


if __name__=="__main__":main()
