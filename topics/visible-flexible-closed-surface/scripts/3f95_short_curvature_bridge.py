"""Fit an XYZ annulus between the reconstructed W040 and R329 physical mouths.

All three free position components have zero boundary value and two zero radial
jets. Every field is C2 at its actual mouths. Numerical observations are sampled.
"""
import argparse
import hashlib
import importlib.util
import json
import math
import os
import zipfile
from pathlib import Path

for var in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[var]="1"
import numpy as np
from scipy.interpolate import BSpline
from scipy.sparse import csr_matrix, eye, kron, vstack
from scipy.sparse.linalg import spsolve

spec=importlib.util.spec_from_file_location("reconstructed_collar",Path(__file__).with_name("3f95_short_collar.py"))
core=importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
upper=core.prev


def rotate_to_cyl(vec,u):
    c,s=np.cos(u),np.sin(u)
    return np.stack((vec[...,0]*c+vec[...,1]*s,-vec[...,0]*s+vec[...,1]*c,vec[...,2]),axis=-1)


def angular(modes,u,deriv):
    """Cartesian derivatives of cylindrical harmonics, in the rotating basis."""
    comp,k=np.asarray(modes).T
    phase=u[:,None]*k-(comp==1)*np.pi/2
    def scalar(d):
        return k**d*np.cos(phase+d*np.pi/2)
    value=np.zeros((len(u),3,len(k)))
    for i in range(3):
        mask=comp==i
        if i==2 or deriv==0:
            value[:,i,mask]=scalar(deriv)[:,mask]
        elif deriv==1:
            value[:,i,mask]=scalar(1)[:,mask]
            value[:,1-i,mask]=(1-2*i)*scalar(0)[:,mask]
        else:
            value[:,i,mask]=(scalar(2)-scalar(0))[:,mask]
            value[:,1-i,mask]=(1-2*i)*2*scalar(1)[:,mask]
    return value


class Endpoints:
    def __init__(self,state,port):
        with np.load(state) as z:
            mesh=z['mesh'].copy()
            key='coefficients' if 'coefficients' in z.files else 'deltaSpectrum'
        if not mesh[-1]==upper.L:raise ValueError('Different physical collar endpoint')
        # At the final quintic knot the three prescribed rows are the exact
        # value and radial derivatives. Stream past all other angular rows.
        with zipfile.ZipFile(state) as archive,archive.open(key+'.npy') as handle:
            version=np.lib.format.read_magic(handle)
            if version==(1,0):shape,fortran,dtype=np.lib.format.read_array_header_1_0(handle)
            elif version==(2,0):shape,fortran,dtype=np.lib.format.read_array_header_2_0(handle)
            else:raise ValueError('Unsupported NPY shape header')
            if fortran or len(shape)!=4 or shape[:2]!=(len(mesh),3) or shape[-1]!=3:
                raise ValueError('Invalid collar tensor storage')
            row=int(np.prod(shape[1:],dtype=np.int64))*dtype.itemsize
            skip=(shape[0]-1)*row
            while skip:
                block=handle.read(min(skip,1<<20))
                if not block:raise ValueError('The physical collar archive is truncated')
                skip-=len(block)
            self.cs=np.frombuffer(handle.read(row),dtype=dtype).reshape(shape[1:])
        self.core=upper.Collar(core.physics.NormalCurve(),mesh,None)
        self.port=json.loads(Path(port).read_text())
        q=np.asarray(self.port['cylindricalRadialPVA'])
        self.rm=[(i,3*j) for i in range(3) for j in range(q.shape[-1]) if i!=1 or j]
        self.rc=np.stack([q[:,i,k//3] for i,k in self.rm],axis=1)
        with Path(state).open("rb") as physical:
            self.state_sha=hashlib.file_digest(physical,"sha256").hexdigest()
        self.port_sha=hashlib.sha256(Path(port).read_bytes()).hexdigest()
        self.cache={}

    def left(self,u):
        point,tangent,acc,_=upper.own_central(self.core.geo,u)
        k=np.arange(self.cs[0].shape[0])
        w=np.full(len(k),2.); w[[0,-1]]=1.
        ph=w[:,None]*np.exp(1j*k[:,None]*u)
        out=np.zeros((3,3,len(u),3))
        for i in range(3):
            for j in range(3):
                vec=((ph*(1j*k[:,None])**j).T@self.cs[i]).real
                if i==0:
                    vec+=(point,tangent,acc)[j]
                    if j==0:vec[:,2]+=upper.C+upper.L
                if (i,j)==(1,0):vec[:,2]+=1
                out[i,j]=rotate_to_cyl(vec,u)
        return out

    def right(self,u):
        return np.stack([np.stack([angular(self.rm,u,j)@row for j in range(3)]) for row in self.rc])

    def incoming_modes(self,order):
        if order not in self.cache:
            desc=[(i,3*j) for i in range(3) for j in range(order+1) if i!=1 or j]
            n=8*order+29
            u=(np.arange(n)+.31)*(2*np.pi/3)/n
            q=np.concatenate([self.left(u[p:p+64])[:,0] for p in range(0,n,64)],axis=1)
            coeff=np.stack([(2 if k else 1)*np.mean(q[:,:,i]*(np.sin(k*u) if i==1 else np.cos(k*u)),axis=1)
                            for i,k in desc],axis=1)
            self.cache[order]=(desc,coeff)
        return self.cache[order]


def radial(t,spans,d):
    knots=np.r_[np.zeros(5),np.linspace(0,1,spans+1),np.ones(5)]
    nc=len(knots)-6
    return BSpline(knots,np.eye(nc),5)(t,nu=d)[:,3:-3]


def turn_matrix(rad,ang):
    return [kron(csr_matrix(rad),csr_matrix(ang[:,c,:]),format='csr') for c in range(3)]


class Field:
    def __init__(self,ends,t,u,spans,nmode,length,order=80,operator=True):
        self.t,self.u=t,u
        self.shape=(len(t),len(u))
        modes=[(i,3*j) for j in range(nmode+1) for i in range(3) if i!=1 or j]
        self.nn=radial(t,spans,0).shape[1]*len(modes)
        self.base={};self.mat={};self.factors={};self.operator=operator
        left,right=ends.left(u),ends.right(u)
        dm,dc=ends.incoming_modes(order)
        freq=np.asarray(dm)[:,1]
        rates=.68*length*freq
        powers=length**np.arange(3)
        initials=np.stack([dc[0],length*dc[1]+rates*dc[0],
                           length**2*dc[2]+2*rates*length*dc[1]+rates**2*dc[0]])
        for a,b in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            full=upper.polynomials(t,a)
            cap=.095
            short=upper.polynomials(np.clip(t/cap,0,1),a)[:,:3]*cap**(np.arange(3)-a)
            short[t>=cap]=0
            block=np.einsum('tr,ruc->tuc',short,left[:,b]*powers[:,None,None])
            block+=np.einsum('tr,ruc->tuc',full[:,3:],right[:,b]*((-length)**np.arange(3))[:,None,None])
            # Incoming Fourier modes have the original three radial jets and a
            # frequency-dependent decay. Unexpanded endpoint data remain exact
            # in the compact quintic with physical width .095*length.
            envelope=np.zeros((len(t),len(freq)))
            for d in range(a+1):
                envelope+=math.comb(a,d)*(upper.polynomials(t,d)[:,:3]@initials)*(-rates)**(a-d)
            envelope*=np.exp(-t[:,None]*rates)
            envelope-=short@(dc*powers[:,None])
            block+=np.einsum('tk,uck->tuc',envelope,angular(dm,u,b))
            self.base[a,b]=(block/length**a).reshape(-1,3)
            rad=radial(t,spans,a)/length**a
            ang=angular(modes,u,b)
            self.factors[a,b]=(rad,ang)
            if operator:self.mat[a,b]=turn_matrix(rad,ang)
        if operator:
            self.center=kron(eye(len(t)),csr_matrix(np.eye(len(u))-np.full((len(u),len(u)),1/len(u))),format='csr')

    def jets(self,x,keys):
        result=[]
        for key in keys:
            if self.operator:
                extra=np.column_stack([a@x for a in self.mat[key]])
            else:
                rad,ang=self.factors[key]
                extra=np.einsum('tk,uck->tuc',rad@x.reshape(rad.shape[1],-1),ang,optimize=True).reshape(-1,3)
            result.append(self.base[key]+extra)
        return result

    def metric(self,x):
        v,u=self.jets(x,[(1,0),(0,1)])
        return [np.sum(a*b,axis=1) for a,b in ((v,v),(v,u),(u,u))]

    def means(self,e,g):
        return tuple(np.repeat(q.reshape(self.shape).mean(axis=1),self.shape[1]) for q in (e,g))

    def fit(self,x,target,need_jac,penalty=0.,curve_limit=8.4,support_weight=0.,support_limit=.16):
        v,u=self.jets(x,[(1,0),(0,1)])
        e,f,g=[np.sum(a*b,axis=1) for a,b in ((v,v),(v,u),(u,u))]
        e0,g0=self.means(e,g) if target is None else target
        scales=(1/e0,np.sqrt(2/e0/g0),1/g0)
        err=[(e-e0)*scales[0],f*scales[1],(g-g0)*scales[2]]
        der=[]
        def dot(a,mats):
            return sum(mat.multiply(a[:,i,None]) for i,mat in enumerate(mats)).tocsr()
        if need_jac:
            vm,um=self.mat[1,0],self.mat[0,1]
            der=[2*dot(v,vm),dot(u,vm)+dot(v,um),2*dot(u,um)]
            if target is None:
                der[0]=self.center@der[0];der[2]=self.center@der[2]
            der=[m.multiply(scale[:,None]) for m,scale in zip(der,scales)]
        if penalty or support_weight:
            n=np.cross(v,u);ar=np.linalg.norm(n,axis=1);n/=ar[:,None]
            a,b,d=self.jets(x,[(2,0),(1,1),(0,2)])
            l,m,h=[np.sum(z*n,axis=1) for z in (a,b,d)]
            # The two extremal normal curvatures in an orthonormal tangent basis.
            # At a repeated eigenvalue either orthogonal pair has its common value.
            ee=np.sqrt(e);gg=np.sqrt(g-f*f/e)
            ll=l/e;hh=(h-2*f*m/e+(f/e)**2*l)/gg**2
            mm=(m-f*l/e)/(ee*gg)
            theta=.5*np.arctan2(2*mm,ll-hh)
            for offset in (0.,np.pi/2) if penalty else ():
                q=np.sin(theta+offset)/gg
                p=np.cos(theta+offset)/ee-f*q/e
                speed=p[:,None]*v+q[:,None]*u
                acc=p[:,None]**2*a+2*(p*q)[:,None]*b+q[:,None]**2*d
                speed2=np.sum(speed*speed,axis=1)
                curv=np.sum(n*acc,axis=1)/speed2
                excess=curv-np.clip(curv,-curve_limit,curve_limit)
                err.append(penalty*excess)
                if need_jac:
                    active=abs(excess)>0
                    if not active.any():
                        der.append(csr_matrix((len(p),self.nn)));continue
                    tang=(acc-n*np.sum(acc*n,axis=1)[:,None])/ar[:,None]
                    cv=np.cross(u,tang)-2*(curv*p)[:,None]*speed
                    cu=np.cross(tang,v)-2*(curv*q)[:,None]*speed
                    j=dot(cv,self.mat[1,0])+dot(cu,self.mat[0,1])
                    for coef,key in ((p*p,(2,0)),(2*p*q,(1,1)),(q*q,(0,2))):
                        j+=dot(n,self.mat[key]).multiply(coef[:,None])
                    der.append(j.multiply((penalty*active/speed2)[:,None]))
            if support_weight:
                pos=self.jets(x,[(0,0)])[0]
                support=-np.sum(pos*n,axis=1)
                diff=np.minimum(0,support-support_limit)
                err.append(support_weight*diff)
                if need_jac:
                    tang=-(pos-n*np.sum(pos*n,axis=1)[:,None])/ar[:,None]
                    jac=dot(-n,self.mat[0,0])+dot(np.cross(u,tang),self.mat[1,0])+dot(np.cross(tang,v),self.mat[0,1])
                    der.append(jac.multiply((support_weight*(diff<0))[:,None]))
        return np.concatenate(err),vstack(der,format='csr') if need_jac else None

    def observe(self,x,target=None):
        pos,v,u,a,b,d=self.jets(x,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
        e,f,g=self.metric(x)
        e0,g0=self.means(e,g) if target is None else target
        se=e/e0-1;sg=g/g0-1;err=abs(se+sg)/2+np.hypot((se-sg)/2,f/np.sqrt(e0*g0))
        normal=np.cross(v,u);area=np.linalg.norm(normal,axis=1);normal/=area[:,None]
        l,m,n=[(v*normal).sum(axis=1) for v in (a,b,d)]
        tr=(g*l+e*n-2*f*m)/area**2
        curv=abs(tr)/2+np.sqrt(np.maximum(0,tr*tr/4-(l*n-m*m)/area**2))
        i,j=np.unravel_index(err.argmax(),self.shape);k,h=np.unravel_index(curv.argmax(),self.shape)
        return dict(relativeGram=float(err.max()),worst=[self.t[i],self.u[j]],kappa=float(curv.max()),
                    curvatureWorst=[self.t[k],self.u[h]],minArea=float(area.min()),minZ=float(pos[:,2].min()),
                    maxZ=float(pos[:,2].max()),maxNorm=float(np.linalg.norm(pos,axis=1).max()),
                    minSupport=float((-normal*pos).sum(axis=1).min()))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('collar',type=Path);ap.add_argument('port',type=Path);ap.add_argument('out',type=Path)
    ap.add_argument('--spans',type=int,default=8);ap.add_argument('--modes',type=int,default=6)
    ap.add_argument('--steps',type=int,default=30);ap.add_argument('--length',type=float,default=.57)
    ap.add_argument('--penalty',type=float,default=.004);ap.add_argument('--initial',type=Path)
    ap.add_argument('--frozen',type=Path);ap.add_argument('--angular',type=int,default=0)
    ap.add_argument('--radial',type=int,default=3)
    ap.add_argument('--anchored',type=Path)
    ap.add_argument('--seam-width',type=float,default=0.)
    ap.add_argument('--support-weight',type=float,default=0.)
    ap.add_argument('--support-limit',type=float,default=.16)
    ap.add_argument('--curvature-limit',type=float,default=8.4)
    a=ap.parse_args()
    ends=Endpoints(a.collar,a.port)
    na=a.angular or max(35,4*a.modes+11)
    def make(shifted):
        nt=a.radial*a.spans+3+int(shifted)*a.spans
        t=np.r_[0,(np.arange(nt)+(.347 if shifted else .5))/nt,1.]
        nu=na+int(shifted)*16
        u=(np.arange(nu)+(.631 if shifted else .5))*np.pi/(3*nu)
        return Field(ends,t,u,a.spans,a.modes,a.length,operator=not shifted)
    field=make(False);test=make(True)
    def load_values(path):
        with np.load(path) as z:
            if str(z['collarSHA'])!=ends.state_sha or str(z['portSHA'])!=ends.port_sha or float(z['length'])!=a.length:
                raise ValueError('The input has different physical endpoints or lengths.')
            return int(z['spans']),int(z['modes']),z['x'].copy()
    def resample(path):
        oldspan,oldmode,x=load_values(path)
        if (a.spans,a.modes)==(oldspan,oldmode):return x
        ts=np.linspace(0,1,6*max(a.spans,oldspan)+1)
        raw=radial(ts,oldspan,0)@x.reshape(oldspan-1,-1)
        out=np.zeros((a.spans-1,3*a.modes+2))
        overlap=min(raw.shape[1],out.shape[1])
        out[:,:overlap]=np.linalg.lstsq(radial(ts,a.spans,0),raw[:,:overlap],rcond=None)[0]
        return out.ravel()
    def target(f):
        if a.anchored:
            if a.frozen:raise ValueError('Select one frozen rotational target')
            mm=core.module('anchored_rotation_metric','3f95_short_anchored_metric.py')
            with np.load(a.anchored) as z:
                if str(z['collarSHA'])!=ends.state_sha or str(z['portSHA'])!=ends.port_sha or float(z['length'])!=a.length:
                    raise ValueError('Anchored metric and physical endpoints differ')
                values=mm.evaluate(f.t,z['logChebyshev'],a.length,float(z['width']))
            return tuple(np.repeat(v,len(f.u)) for v in values.T)
        if not a.frozen:return None
        sp,mo,y=load_values(a.frozen)
        gu=(np.arange(181)+.5)*np.pi/(3*181)
        rows=[]
        for start in range(0,len(f.t),8):
            old=Field(ends,f.t[start:start+8],gu,sp,mo,a.length,operator=False)
            e,_,g=old.metric(y)
            rows.append(np.stack([q.reshape(old.shape).mean(axis=1) for q in (e,g)],axis=1))
        values=np.concatenate(rows)
        if a.seam_width:
            mm=core.module('anchored_rotation_metric','3f95_short_anchored_metric.py')
            values=mm.join_germs(f.t,values,a.length,a.seam_width)
        return tuple(np.repeat(v,len(f.u)) for v in values.T)
    train_target,test_target=target(field),target(test)
    x=resample(a.initial) if a.initial else np.zeros(field.nn)
    ridge=1e-4
    def write():
        np.savez_compressed(a.out,x=x,spans=a.spans,modes=a.modes,length=a.length,collarSHA=ends.state_sha,portSHA=ends.port_sha)
    for step in range(a.steps+1):
        residual,J=field.fit(x,train_target,step<a.steps,a.penalty,a.curvature_limit,a.support_weight,a.support_limit)
        loss=float(np.linalg.norm(residual))
        if step%5==0 or step==a.steps:
            write()
            print(json.dumps(dict(step=step,loss=loss,observation=test.observe(x,test_target))),flush=True)
        if step==a.steps:break
        H=(J.T@J).tocsc();gradient=J.T@residual
        diagonal=H.diagonal();scale=np.maximum(diagonal,1e-5)
        for _ in range(10):
            damped=H.copy();damped.setdiag(diagonal+ridge*scale)
            dx=spsolve(damped,-gradient)
            trial=x+dx
            r,_=field.fit(trial,train_target,False,a.penalty,a.curvature_limit,a.support_weight,a.support_limit)
            if np.linalg.norm(r)<loss:
                x=trial;ridge=max(ridge/2.1,2e-10);break
            ridge*=4
        else:
            print("No accepted full step",flush=True);write();break


if __name__=="__main__":
    main()

