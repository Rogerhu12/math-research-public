"""Spatial-elasticity Green directions in all physical coefficients on the same eight-packet target."""
import argparse,inspect,importlib.util
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,kron,bmat,eye
from scipy.sparse.linalg import splu
HERE=Path(__file__).resolve().parent
def load(name):
    p=importlib.util.spec_from_file_location(name,HERE/(name+'.py'));m=importlib.util.module_from_spec(p);p.loader.exec_module(m);return m
S=load('3f95_strong_eight_smooth_span_pricing');D=S.D;K=D.K;E=S.E
FIVE='c1f78499e0d33f08854a34a073cac0e2cd6eb121f64402e5f26717aed785cce7'
def matrices(t):
    # Six-point Gaussian integration is exact for every required clamped
    # quintic basis product over one of its polynomial intervals.
    y,w=np.polynomial.legendre.leggauss(6);T=np.unique(t)
    dt=np.diff(T);xs=((T[1:]+T[:-1])[:,None]+dt[:,None]*y[None])/2
    W=(dt[:,None]*w[None]/2).ravel();B=[csr_matrix(x) for x in E.H.basis(t,xs.ravel())]
    return [[p.T@q.multiply(W[:,None]) for q in B] for p in B]
class Elastic:
    def __init__(self,b,project):
        self.old=K0(b,project);self.b=b;self.project=project;self.allowed=b.allowed.ravel()
        X=matrices(b.tx);Y=matrices(b.ty)
        self.n=b.shape[0]*b.shape[1]
        A=kron(X[1][1],Y[0][0]);B=kron(X[0][0],Y[1][1]);cross=kron(X[0][1],Y[1][0]);
        # At the unstrained flat reference, the three normalized strain components
        # are (2 dX_x, sqrt(2)(dX_y+dY_x), 2 dY_y).
        hess=kron(X[2][2],Y[0][0])+2*kron(X[1][1],Y[1][1])+kron(X[0][0],Y[2][2])
        ind=np.flatnonzero(self.allowed);ii=np.r_[ind,self.n+ind];self.idx=ind
        self.vec=[];self.nz=[]
        for smooth in (.0007,.003):
            h=smooth**2*hess+eye(self.n)*1e-8
            V=bmat([[4*A+2*B+h,2*cross],[2*cross.T,2*A+4*B+h]],format='csc')[ii,:][:,ii]
            # A genuine scalar tangent-gradient scale for each normal component.
            Z=(A+B+h).tocsc()[ind,:][:,ind]
            self.vec.append(splu(V));self.nz.append(splu(Z))
    def make(self,row,weight):
        r=self.project(row*self.old.allowed);a=r.reshape(self.n,self.b.shape[2],3)[self.idx]
        h=a.shape[0];w=self.old.tw
        raw=np.concatenate([a[:,:,0],a[:,:,1]],axis=0)
        d=np.zeros((self.n,self.b.shape[2],3))
        for lu,nz in zip(self.vec,self.nz):
            v=lu.solve(raw);d[self.idx,:,0]+=v[:h]*w;d[self.idx,:,1]+=v[h:]*w
            d[self.idx,:,2]+=nz.solve(a[:,:,2])*w*700.
        d=self.project(d.reshape(r.shape)*self.old.allowed)
        scale=np.sum(r*d)
        if scale<=1e-18:return self.old.make(row,weight)
        return weight*d/scale
K0=K.Riesz
def main(o):
    E.KERNEL=FIVE;E.roots=S.basis;seed=E.Eight.build();E.axes=lambda b,j:S.grid_axes(b,seed,j)
    def new_axes(b,j):
        x,y,t=S.grid_axes(b,seed,j)
        return (np.unique(np.r_[x,.2928944444444448,.15583333333,.33577777778]),
                np.unique(np.r_[y,.0160773333333335,.02266129,.01578267]),
                np.unique(np.r_[t,1.1703972631,1.35519683,1.13423815]))
    E.axes=new_axes;D.E=E;K.Riesz=Elastic
    text=inspect.getsource(D.run)
    if text.count('3f95_root_packet_full_xyz_v4.py')!=1:raise ValueError('kernel hook')
    ns=dict(vars(D));exec(compile(text.replace('3f95_root_packet_full_xyz_v4.py','3f95_root_packet_full_xyz_v5.py'),str(__file__),'exec'),ns)
    ns['run'](o)
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('root',type=Path);q.add_argument('out',type=Path);q.add_argument('--background',type=Path,nargs='*',default=[])
    q.add_argument('--x',type=int,default=12);q.add_argument('--y',type=int,default=16);q.add_argument('--modes',type=int,default=5)
    q.add_argument('--steps',type=int,default=6);q.add_argument('--sites',type=int,default=18);q.add_argument('--rounds',type=int,default=11)
    main(q.parse_args())
