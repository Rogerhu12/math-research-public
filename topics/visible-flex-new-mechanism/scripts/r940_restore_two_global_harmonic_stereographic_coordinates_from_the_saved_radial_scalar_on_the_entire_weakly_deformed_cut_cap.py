"""Restore one physical sphere chart from its two scalar harmonic coordinates.

All trial functions are C4 spatial functions of the one regular stereographic
coordinate of the *initial* cap. The deformed world map is r sigma(Z) on all
charts including the center, with no trace-local frame integration.
"""
from pathlib import Path
import sys,json
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.interpolate import CubicSpline,BPoly
from scipy.spatial import cKDTree,Delaunay
from scipy.signal import resample
import squared as surf
from squared import cap,dot

def mul(a,b):
    g=a*b[:,0,None]+b*a[:,0,None];g[:,0]=a[:,0]*b[:,0]
    g[:,3]+=2*a[:,1]*b[:,1];g[:,4]+=a[:,1]*b[:,2]+a[:,2]*b[:,1];g[:,5]+=2*a[:,2]*b[:,2]
    return g
def compose(v,f,first,second):
    n=first[:,None]*v;n[:,0]=f;n[:,3:]+=second[:,None]*v[:,[1,1,2]]*v[:,[1,2,2]];return n
def const(v):
    q=np.zeros((len(v),6));q[:,0]=v;return q
def root(q):
    a=np.sqrt(np.maximum(q[:,0],1.e-25));return compose(q,a,.5/a,-.25/a**3)
def inv(q):
    a=1/q[:,0];return compose(q,a,-a*a,2*a**3)
def atan(z,x):
    a=x[:,0];b=z[:,0];u=np.maximum(a*a+b*b,1.e-20);px=-b/u;pz=a/u
    v=x*px[:,None]+z*pz[:,None];v[:,0]=np.arctan2(b,a)
    i,j=[1,1,2],[1,2,2]
    v[:,3:]+=(2*a*b/u**2)[:,None]*(x[:,i]*x[:,j]-z[:,i]*z[:,j])+((b*b-a*a)/u**2)[:,None]*(z[:,i]*x[:,j]+x[:,i]*z[:,j]);return v
def stereographic(j):
    x,y,z=j.transpose(2,0,1);r=root(mul(x,x)+mul(y,y)+mul(z,z));v=inv(r+y)
    return r,np.stack((mul(x,v),mul(z,v)),axis=2)
def inverse_map(z,r):
    x,v=z;one=const(np.ones(len(r)));q=mul(x,x)+mul(v,v);w=mul(r,inv(one+q))
    return np.stack((2*mul(x,w),mul(one-q,w),2*mul(v,w)),axis=2)
def smoother(j,l,h):
    z=np.clip((j[:,0]-l)/(h-l),0,1)
    return compose(j,z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/(h-l),60*z*(1-z)*(1-2*z)/(h-l)**2)
def shift(u,v):
    return np.concatenate((u,u[:1]+v))
class Boundary:
    def __init__(self,J0,hard):
        n=len(hard);src=resample(J0,n,axis=0);r,Z0=stereographic(src);rh,zh=stereographic(hard)
        self.x0=Z0;self.hard=hard
        x=Z0[:,:,0];z=Z0[:,:,1];theta=atan(z,x);angles=np.unwrap(theta[:,0]);self.origin=angles[0]
        if min(np.diff(shift(angles,2*np.pi)))<=0:raise ValueError('initial disk is not star-shaped in its chosen plane coordinates')
        self.ang=shift(angles,2*np.pi);self.theta=theta;r0=root(mul(x,x)+mul(z,z))
        self.ray=self.physical_angular_fit(r0)
        self.Zdata=[self.rim_decomposition(zh[:,:,k]-Z0[:,:,k]) for k in (0,1)]
    def physical_angular_fit(self,g):
        t=self.theta;d=g[:,2]/t[:,2];dd=(g[:,5]-d*t[:,5])/t[:,2]**2
        a=np.column_stack((g[:,0],d,dd));return BPoly.from_derivatives(self.ang,np.vstack((a,a[:1])))
    def rim_decomposition(self,g):
        A=self.x0[:,1:3];xi=self.x0[:,0];grad=np.linalg.solve(A,g[:,1:3,None])[:,:,0]
        nat=g[:,[3,4,4,5]].reshape(-1,2,2)-np.einsum('nijk,nk->nij',self.x0[:,[3,4,4,5]].reshape(-1,2,2,2),grad)
        invA=np.linalg.inv(A);H=invA@nat@invA.swapaxes(1,2)
        u=dot(grad,xi);v=np.einsum('ni,nij,nj->n',xi,H,xi)
        return (self.physical_angular_fit(g),CubicSpline(self.ang,np.r_[u,u[0]],bc_type='periodic'),
                CubicSpline(self.ang,np.r_[v,v[0]],bc_type='periodic'))
    def geometry(self,xi):
        x,z=xi.transpose(2,0,1);radius=root(mul(x,x)+mul(z,z));th=atan(z,x)
        th[:,0]=self.origin+(th[:,0]-self.origin)%(2*np.pi)
        a=th[:,0];b=compose(th,self.ray(a),self.ray(a,1),self.ray(a,2))
        return th,mul(radius,inv(b))
    def radial_level(self,pts):
        a=self.origin+(np.arctan2(pts[:,1],pts[:,0])-self.origin)%(2*np.pi)
        return np.linalg.norm(pts,axis=1)/self.ray(a)
    def lifts(self,xi,functions,hard):
        th,v=self.geometry(xi);one=const(np.ones(len(v)));t=v-one
        chi=smoother(v,.10,.88)
        free=one-mul(v,smoother(v,.15,.58))
        if hard:free=mul(mul(free,free),free)
        result=[]
        for funcs in functions:
            vals=[compose(th,g(th[:,0]),g(th[:,0],1),g(th[:,0],2)) for g in funcs]
            h=vals[0]
            if hard:h=h+mul(t,vals[1])+mul(mul(t,t),vals[2])*.5
            result.append(mul(chi,h))
        return free,result

def reference_fields(ref,archive,mode):
    X=ref.table[:,:3];E=ref.table[:,3:9].reshape(-1,2,3);N=ref.table[:,9:12];b=ref.table[:,12:15]
    j=np.concatenate((X[:,None],E,b[:,:,None]*N[:,None]),axis=1);r0,xi=stereographic(j)
    if mode=='harmonic':
        c=archive['coeff'];cen=archive['centers'];sc=archive['scales'];store=[]
        for ids in np.array_split(np.arange(len(X)),32):
            m=surf.Chunk(ref.table[ids],cen,sc);store.append((m.IC.T+m.ops@c).T)
        f=np.concatenate(store);r=root(2*f)
    else:r=r0
    return j,xi,r0,r
def weights(xi,bound):
    p,ids=np.unique(np.round(xi[:,0],12),axis=0,return_index=True)
    T=Delaunay(p,qhull_options='Qbb Qc Qz Q12').simplices
    center=np.mean(p[T],axis=1);T=T[bound.radial_level(center)<1.0000001]
    a=p[T[:,1]]-p[T[:,0]];b=p[T[:,2]]-p[T[:,0]];areas=abs(a[:,0]*b[:,1]-a[:,1]*b[:,0])/2
    w=np.zeros(len(p));np.add.at(w,T.ravel(),np.repeat(areas/3,3));out=np.zeros(len(xi));out[ids]=w
    J=abs(np.linalg.det(xi[:,1:3]));return out/J,dict(area=float(sum(areas)),sites=len(ids),min_J=float(min(J)),triangles=len(T))
class Basis:
    def __init__(self,xi,mask,spacing,bound,degree=5):
        v=np.arange(-1.0,1.01,spacing);u=np.stack(np.meshgrid(v,v,indexing='ij'),axis=-1).reshape(-1,2)
        cen=u[bound.radial_level(u)<1.11];self.cen=cen;self.scale=2.7*spacing
        p=xi[:,0];N=len(p);M=len(cen);self.dim=M+6
        pairs=cKDTree(p).sparse_distance_matrix(cKDTree(cen),self.scale,output_type='coo_matrix')
        i=pairs.row;j=pairs.col;w=p[i]-cen[j];scale=self.scale
        q=np.maximum(1-dot(w,w)/scale**2,0);dw=-10*q[:,None]**4*w/scale**2
        H=80*q[:,None,None]**3*w[:,:,None]*w[:,None,:]/scale**4
        H-=10*q[:,None,None]**4*np.eye(2)[None]/scale**2
        T=xi[i,1:3];grad=np.einsum('nij,nj->ni',T,dw)
        A=T@H@T.swapaxes(1,2);h=A[:,[0,0,1],[0,1,1]]+np.einsum('nij,nj->ni',xi[i,3:],dw)
        entries=mul(mask[i],np.column_stack((q**5,grad,h)))
        x,z=xi.transpose(2,0,1);one=const(np.ones(N))
        poly=np.array([mul(mask,p) for p in (one,x,z,mul(x,x),mul(x,z),mul(z,z))])
        self.op=[]
        for k in range(6):
            B=sp.coo_matrix((entries[:,k],(i,j)),shape=(N,M)).tocsr()
            self.op.append(sp.hstack((B,sp.csr_matrix(poly[:,:,k].T)),format='csr'))
    def apply(self,c):
        return np.stack([A@c for A in self.op],axis=1)
def geometry(j,r,Z):
    F=inverse_map(Z,r);T=F[:,1:3];G=T@T.swapaxes(-1,-2);err=G-np.eye(2)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    k0=(F[:,[3,4,4,5]]@N[:,:,None]).reshape(-1,2,2);W=np.linalg.inv(np.linalg.cholesky(G))
    k=np.linalg.eigvalsh(W@k0@W.swapaxes(1,2));support=dot(F[:,0],N)
    return F,N,np.max(abs(np.linalg.eigvalsh(err)),axis=1),np.max(abs(k),axis=1),support
def harmonic(ref,j,xi,r0,r,bound,dA,spacing,hard,tag,phase=.025):
    mask,D=bound.lifts(xi,bound.Zdata,hard);base=np.array([xi[:,:,i]+D[i] for i in range(2)])
    B=Basis(xi,mask,spacing,bound);U,V=B.op[1:3];p,q=r[:,1:3].T
    lam=1-p*p-q*q
    if min(lam)<=0:raise ValueError(('sphere chart degenerates',float(min(lam))))
    L=np.sqrt(lam);xx=(L+p*p/L)*dA;xy=p*q/L*dA;yy=(L+q*q/L)*dA
    def weighted(A,w):return A.multiply(w[:,None]).tocsr()
    A=U.T@(weighted(U,xx)+weighted(V,xy))+V.T@(weighted(U,xy)+weighted(V,yy))
    b=-U.T@(xx[:,None]*base[:,:,1].T+xy[:,None]*base[:,:,2].T)-V.T@(xy[:,None]*base[:,:,1].T+yy[:,None]*base[:,:,2].T)
    # Integrate the analytically zero initial-coordinate equation by
    # subtraction. This leaves the zero-phase position exactly represented.
    p0,q0=r0[:,1:3].T;l0=np.sqrt(1-p0*p0-q0*q0)
    x0=(l0+p0*p0/l0)*dA;h0=p0*q0/l0*dA;y0=(l0+q0*q0/l0)*dA
    b+=U.T@(x0[:,None]*xi[:,1]+h0[:,None]*xi[:,2])+V.T@(h0[:,None]*xi[:,1]+y0[:,None]*xi[:,2])
    reg=1.e-11*max(A.diagonal());coeff=spsolve(A.tocsc()+reg*sp.eye(B.dim,format='csc'),b)
    Z=base.transpose(1,2,0)+B.apply(coeff);F,N,err,k,sup=geometry(j,r,Z.transpose(2,0,1))
    data={}
    for i in range(4):
        ix=ref.labels==i
        data[str(i)]=dict(n=int(sum(ix)),gram=float(max(err[ix])),peak=float(max(k[ix])),support=float(min(sup[ix])))
    Z1=Z[:,1:3,:];plane=np.linalg.det(Z1)*np.sign(np.linalg.det(xi[:,1:3]))
    n=len(ref.s);M=surf.frame(ref.raw[0]);H=ref.hard.j
    # Realized native edge tangents and Hessians are determined from the
    # same orthonormal reference jets on both sides of the declared seam.
    S=resample(H,n,axis=0);native=ref.raw[0];targetN=surf.unpack(native)
    T=native[:,1:3];G=T@T.swapaxes(1,2);A0=np.linalg.inv(np.linalg.cholesky(G));E=A0@T
    A0[:,1,:]*=np.sign(dot(np.cross(E[:,0],E[:,1]),targetN))[:,None];E=A0@T;U0=np.linalg.inv(A0)
    conn=native[:,3:]@E.swapaxes(1,2)
    Fs=F[:n,1:3];grad=U0@Fs;cov=F[:n,[3,4,4,5]].reshape(n,2,2,3)
    hh=np.einsum('nia,njb,nabc->nijc',U0,U0,cov,optimize=True)[:,[0,0,1],[0,1,1]]+conn@Fs
    native_F=np.concatenate((F[:n,:1],grad,hh),axis=1);edge=np.max(np.linalg.norm(native_F-S,axis=2),axis=0)
    # Only actual physical points enter the finite rolling-ball diagnostic.
    sample=np.r_[np.flatnonzero(ref.labels==0)[::6],np.flatnonzero(ref.labels==1)[::3],np.flatnonzero(ref.labels==2)[::2],np.flatnonzero(ref.labels==3)]
    belt=np.load('actual-hard.npz')['jets'];bf=belt[::max(1,len(belt)//12),::max(1,belt.shape[1]//192)]
    # The sampled belt needs the same true phase shift as the boundary.
    omega=2j*np.pi*np.fft.fftfreq(belt.shape[1],d=cap.PERIOD/belt.shape[1])
    bf=np.fft.ifft(np.fft.fft(belt[::max(1,len(belt)//12)],axis=1)*np.exp(omega*.32*phase/.95)[None,:,None,None],axis=1).real[:,::max(1,belt.shape[1]//192)]
    balls=surf.pair_gates(np.vstack((F[sample,0],bf[:,:,0].reshape(-1,3))),np.vstack((N[sample],surf.unpack(bf.reshape(-1,6,3)))),.946346)
    info=dict(spacing=spacing,basis=B.dim,hard_jet=hard,parts=data,all_gram=float(max(err)),all_peak=float(max(k)),
        min_support=float(min(sup)),sphere_chart_jacobian=[float(min(plane)),float(max(plane))],edge_six=edge.tolist(),
        weak_residual=float(np.linalg.norm(A@coeff-b,ord=np.inf)),balls=balls)
    np.savez_compressed('out/harmonic-world-'+tag+'.npz',six=F,N=N,labels=ref.labels,gram_error=err,curvature=k,
        radial_two_jet=r,sphere_chart_two_jets=Z,centers=B.cen,coefficients=coeff,edge_six=native_F)
    return info
def main():
    Path('out').mkdir(exist_ok=True)
    a=np.load('stored/full-developed-sphere-2.npz');ref=surf.Reference(.025);j,xi,r0,r=reference_fields(ref,a,'harmonic')
    b=Boundary(ref.raw[0],ref.hard.j)
    dA,area=weights(xi,b);rows=[]
    for spacing in (.17,.115):
        for hard in (False,True):
            q=harmonic(ref,j,xi,r0,r,b,dA,spacing,hard,str(spacing)+'-'+str(int(hard)))
            rows.append(q);print('TRUE_GLOBAL_HARMONIC_CAP',json.dumps(q),flush=True)
            Path('out/harmonic-report.json').write_text(json.dumps(dict(plane=area,rows=rows),indent=2))
if __name__=='__main__':main()
