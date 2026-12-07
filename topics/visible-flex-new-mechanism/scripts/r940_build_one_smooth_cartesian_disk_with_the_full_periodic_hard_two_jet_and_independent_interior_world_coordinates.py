"""A regular material disk with exact knotwise hard two-jets and compact Cartesian controls."""
import numpy as np
from scipy.interpolate import BSpline,BPoly
from scipy.sparse import coo_matrix,eye,kron,diags,vstack
from scipy.sparse.linalg import lsqr

from uv import combine_polar_and_cartesian


def fourier_derivative(values,j):
    n=len(values);freq=np.fft.fftfreq(n,1/n)
    return np.fft.ifft(np.fft.fft(values,axis=0)*(1j*freq[:,None])**j,axis=0).real


class Rim:
    def __init__(self,W):
        self.W=np.asarray(W,float);n=len(W);t=np.arange(n+1)*2*np.pi/n
        self.fields=[]
        for value,first,second in ((W[:,0],W[:,2],W[:,5]),
              (W[:,1],W[:,4],fourier_derivative(W[:,4],1)),
              (W[:,3],fourier_derivative(W[:,3],1),fourier_derivative(W[:,3],2))):
            knots=np.stack((value,first,second),axis=1)
            self.fields.append(BPoly.from_derivatives(t,np.concatenate((knots,knots[:1]))))
    def evaluate(self,u,j=0):
        return np.stack([b(np.mod(u,2*np.pi),nu=j) for b in self.fields],axis=1)


class Disk:
    def __init__(self,rim,affine,L,spans=18,thickness=.08):
        self.rim=rim;self.affine=np.asarray(affine);self.L=L;self.spans=spans;self.thickness=thickness
        self.knots=np.r_[np.full(6,-1.),np.linspace(-1,1,spans+1)[1:-1],np.full(6,1.)]
        self.n=len(self.knots)-6
        self.spline=BSpline(self.knots,np.eye(self.n),5)
    def base(self,xy):
        x,y=xy.T;r=np.hypot(x,y);u=np.arctan2(y,x)
        J=np.zeros((len(x),6,3))
        J[:,0]=self.affine[0]+x[:,None]*self.affine[1]+y[:,None]*self.affine[2]
        J[:,1]=self.affine[1];J[:,2]=self.affine[2]
        ids=np.flatnonzero(r>.58)
        if not len(ids):return J
        v=r[ids];a=u[ids];z=np.clip((v-.58)/.30,0,1)
        h=z**4*(35+z*(-84+z*(70-20*z)))
        h1=140*z**3*(1-z)**3/.30
        h2=420*z**2*(1-z)**2*(1-2*z)/.30**2
        h,h1,h2=(b[:,None] for b in (h,h1,h2))
        dr=self.L*(1-v)[:,None];co=np.cos(a)[:,None];si=np.sin(a)[:,None]
        ar=co*self.affine[1]+si*self.affine[2]
        aru=-si*self.affine[1]+co*self.affine[2]
        f=[]
        for k in range(3):
            row=self.rim.evaluate(a,k);f.append(row[:,0]+dr*row[:,1]+.5*dr**2*row[:,2])
        r0=self.rim.evaluate(a);r1=self.rim.evaluate(a,1)
        P=f[0];Pr=-self.L*(r0[:,1]+dr*r0[:,2]);Prr=self.L**2*r0[:,2]
        Pu=f[1];Pru=-self.L*(r1[:,1]+dr*r1[:,2]);Puu=f[2]
        A=J[ids,0];Au=v[:,None]*aru
        Fr=ar+h*(Pr-ar)+h1*(P-A)
        Fu=Au+h*(Pu-Au)
        Frr=h*Prr+2*h1*(Pr-ar)+h2*(P-A)
        Fru=aru+h*(Pru-aru)+h1*(Pu-Au)
        Fuu=-v[:,None]*ar+h*(Puu+v[:,None]*ar)
        J[ids,0]=A+h*(P-A)
        J[ids,1:]=combine_polar_and_cartesian(Fr,Fu,Frr,Fru,Fuu,x[ids],y[ids])
        return J
    def design(self,xy,order=2):
        x,y=xy.T;t=1-x*x-y*y
        if t.min()<-1.e-9:raise ValueError('material outside the unit disk')
        t=np.maximum(t,0.);a=self.thickness**3;d=t**3+a
        m=t**3/d;md=3*a*t*t/d**2;mdd=6*a*t/d**2-18*a*t**4/d**3
        H=(m,-2*x*md,-2*y*md,4*x*x*mdd-2*md,4*x*y*mdd,4*y*y*mdd-2*md)
        b=self.spline
        def columns(z):
            index=np.clip(np.searchsorted(self.knots,z,side='right')-1,5,self.n-1)
            ind=index[:,None]-np.arange(5,-1,-1)[None,:]
            return ind,[np.take_along_axis(b(z,nu=j),ind,axis=1) for j in range(order+1)]
        ix,X=columns(x);iy,Y=columns(y);idx=np.repeat(np.arange(len(x)),36)
        cols=(ix[:,:,None]*self.n+iy[:,None,:]).ravel()
        pairs=[(0,0)] if not order else [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        P={(j,k):X[j][:,:,None]*Y[k][:,None,:] for j,k in pairs}
        terms=[[(0,0,0,1)]]
        if order:terms.extend([[(0,1,0,1),(1,0,0,1)],[(0,0,1,1),(2,0,0,1)],
                [(0,2,0,1),(1,1,0,2),(3,0,0,1)],[(0,1,1,1),(1,0,1,1),(2,1,0,1),(4,0,0,1)],
                [(0,0,2,1),(2,0,1,2),(5,0,0,1)]])
        return [coo_matrix((sum(coef*H[h][:,None,None]*P[j,k] for h,j,k,coef in row).ravel(),
                    (idx,cols)),shape=(len(x),self.n**2)).tocsr() for row in terms]
    def evaluate(self,xy,c):
        xy=np.asarray(xy,float)
        out=[]
        for part in np.array_split(xy,max(1,(len(xy)+799)//800)):
            J=self.base(part);D=self.design(part);out.append(J+np.stack([M@c for M in D],axis=1))
        return np.concatenate(out)
    def fit(self,xy,V,weights,smoothness):
        blocks=[];rhs=[]
        for idx in np.array_split(np.arange(len(xy)),max(1,(len(xy)+799)//800)):
            root=np.sqrt(weights[idx]);blocks.append(diags(root)@self.design(xy[idx],order=0)[0])
            rhs.append(root[:,None]*(V[idx]-self.base(xy[idx])[:,0]))
        B=diags([1.,-2.,1.],[0,1,2],shape=(self.n-2,self.n))
        I=eye(self.n);reg=vstack([kron(I,B),kron(B,I),1.e-3*eye(self.n**2)],format='csr')
        M=vstack(blocks+[np.sqrt(smoothness)*reg],format='csr')
        b=np.vstack(rhs+[np.zeros((reg.shape[0],3))])
        c=np.stack([lsqr(M,b[:,k],atol=3e-11,btol=3e-11,iter_lim=2600)[0] for k in range(3)],axis=1)
        return c


def geometry(J):
    T=J[:,1:3];G=T@T.swapaxes(1,2);area_vec=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(area_vec,axis=1)
    n=area_vec/np.maximum(area[:,None],1.e-30)
    B=np.einsum('nij,nj->ni',J[:,3:],n)
    eig,V=np.linalg.eigh(G);Q=(V/np.sqrt(np.maximum(eig,1.e-25))[:,None,:])@V.swapaxes(1,2)
    II=np.stack((B[:,0],B[:,1],B[:,1],B[:,2]),axis=1).reshape(-1,2,2)
    return G,n,area,np.linalg.eigvalsh(Q@II@Q)
