"""Six body velocity fields with a free terminal pose, integrated on the actual three-dimensional annulus."""
from collections import OrderedDict
import numpy as np
from scipy.interpolate import BSpline,BPoly
from scipy.spatial import cKDTree
from r885_complete_named_scientific_operands import aid
from r935_independent_cap_axes_and_full_cartesian_wings import Body,Mesh as PoseMesh,Design as Base,rotation
from r935_independent_spatial_wings_and_complete_ordered_contacts import Cloud as Coaxial


def dot(x,y):return np.sum(x*y,axis=-1,keepdims=True)
def skew(x):
    a,b,c=np.moveaxis(x,-1,0);zero=np.zeros_like(a)
    return np.stack((zero,-c,b,c,zero,-a,-b,a,zero),axis=-1).reshape(x.shape[:-1]+(3,3))


def polar(l,r):
    w,x=l[...,:1],l[...,1:];v,y=r[...,:1],r[...,1:]
    return ((w*v-dot(x,y))[...,None]*np.eye(3)+x[...,None]*y[...,None,:]+y[...,None]*x[...,None,:]
            +skew(w*y+v*x))


def pose_jet(q,qp,qpp):
    m=np.sqrt(dot(q,q));u=q/m;a=(qp-u*dot(u,qp))/m
    b=(qpp-u*(dot(a,qp)+dot(u,qpp))-2*a*dot(u,qp))/m
    return polar(u,u),2*polar(u,a),2*(polar(a,a)+polar(u,b))


def mult(x,v):return np.einsum('...ij,...j->...i',x,v)


def rhs(G,omega,v):
    q=G[...,:4];s=q[...,:1];k=q[...,1:]
    qp=np.concatenate((-dot(k,omega),s*omega+np.cross(k,omega)),axis=-1)/2
    return np.concatenate((qp,mult(polar(q,q)/dot(q,q)[...,None],v)),axis=-1)


class Rates(Base):
    def __init__(self,c):
        self.cells=c['cells'];self.modes=c['modes'];self.ramps=[];self.points=np.asarray(c['rate_breaks'])
        a,b=self.points[[0,-1]];knots=np.r_[np.full(3,a),self.points,np.full(3,b)]
        n=len(knots)-4;self.rate=BSpline(knots,np.eye(n)[:,3:-3],3);self.n=n-6
        self.npose=6*self.n;self.side_count=self.npose+3*len(self.cells)*len(self.modes);self.count=2*self.side_count
        self.nodes=np.unique(np.r_[0.,1.,self.points,np.linspace(0.,1.,c['panels']+1)])
        self.cache=OrderedDict()
    def values(self,y,k=0):
        return self.rate(np.clip(y,self.points[0],self.points[-1]),nu=k)
    def xyz(self,y,p):
        from r935_independent_cap_axes_and_full_cartesian_wings import angular_mode
        cols=[]
        for a,b in self.cells:
            h=b-a;t=np.clip((y-a)/h,0.,1.);z=t*(1-t);zp=1-2*t
            v=64*z**3;vp=192*z*z*zp/h;vpp=384*(z*zp*zp-z*z)/h**2
            for j in self.modes:
                e,f,g=angular_mode(p,j);cols.append(np.stack((v*e,vp*e,v*f,vpp*e,vp*f,v*g),axis=-1))
        return np.stack(cols,axis=1)
    def table(self,q,jac=False):
        key=(q[:self.npose].tobytes(),jac)
        if key in self.cache:return self.cache[key]
        base=q[:self.npose];par=base[None] if not jac else base[None]+1e-25j*np.eye(self.npose)
        par=par.reshape(-1,self.n,6);G=np.zeros((len(par),7),dtype=par.dtype);G[:,0]=1.
        def velocity(y,k=0):return np.einsum('j,bjk->bk',self.values(y,k),par)
        def data(y,G):
            t=velocity(y);dy=rhs(G,t[:,:3],t[:,3:])
            o,v=t[:,:3],t[:,3:];tp=velocity(y,1);op,vp=tp[:,:3],tp[:,3:]
            # Differentiate q'=q (0,omega)/2 and a'=R v.
            qq=G[:,:4];s=dy[:,:1];k=dy[:,1:4];z=qq[:,1:]
            qpp=np.concatenate((-dot(k,o)-dot(z,op),s*o+qq[:,:1]*op+np.cross(k,o)+np.cross(z,op)),axis=1)/2
            dd=mult(polar(qq,qq)/dot(qq,qq)[...,None],np.cross(o,v)+vp)
            return np.stack((G,dy,np.column_stack((qpp,dd))))
        vals=[data(self.nodes[0],G)]
        for a,b in zip(self.nodes[:-1],self.nodes[1:],strict=True):
            h=b-a;w=velocity(a);v=velocity((a+b)/2);z=velocity(b)
            k1=rhs(G,w[:,:3],w[:,3:]);k2=rhs(G+h*k1/2,v[:,:3],v[:,3:])
            k3=rhs(G+h*k2/2,v[:,:3],v[:,3:]);k4=rhs(G+h*k3,z[:,:3],z[:,3:])
            G=G+h*(k1+2*k2+2*k3+k4)/6;G[:,:4]/=np.sqrt(dot(G[:,:4],G[:,:4]))
            vals.append(data(b,G))
        tbl=BPoly.from_derivatives(self.nodes,vals);self.cache[key]=tbl
        while len(self.cache)>14:self.cache.popitem(last=False)
        return tbl
    def end(self,q):
        v=self.table(q)(1.)[0];return polar(v[:4],v[:4])/dot(v[:4],v[:4]),v[4:]
    def exact_end_data(self,q):return self.table(q)(1.)[0].copy()
    def jet(self,X,y,p,q,jac=False):
        t=self.table(q,jac);A,Ay,Ayy=[t(y,nu=i) for i in range(3)]
        R,Ry,Ryy=pose_jet(A[...,:4],Ay[...,:4],Ayy[...,:4])
        h=self.xyz(y,p);P=X+np.einsum('nkj,ka->nja',h,q[self.npose:].reshape(-1,3))
        def f(M,z):return np.einsum('nkij,nj->nki',M,z)
        Y=np.einsum('nkij,nlj->nkli',R,P)
        Y[:,:,1]+=f(Ry,P[:,0]);Y[:,:,3]+=2*f(Ry,P[:,1])+f(Ryy,P[:,0]);Y[:,:,4]+=f(Ry,P[:,2])
        for k,V in ((0,A),(1,Ay),(3,Ayy)):Y[:,:,k]+=V[...,4:]
        if not jac:return Y[:,0]
        A,Ay,Ayy=[self.table(q)(y,nu=i)[:,0] for i in range(3)]
        R,Ry,Ryy=pose_jet(A[:,:4],Ay[:,:4],Ayy[:,:4])
        J=h[:,:,None,:,None]*np.eye(3)[None,None,:,None,:];J=J.reshape(len(y),-1,6,3)
        Z=np.einsum('nij,nklj->nkli',R,J)
        for k,M,l,c in ((1,Ry,0,1),(3,Ry,1,2),(3,Ryy,0,1),(4,Ry,2,1)):
            Z[:,:,k]+=c*np.einsum('nij,nkj->nki',M,J[:,:,l])
        return np.concatenate((Y.imag*1e25,Z),axis=1)
    def transform(self,X,y,p,q):return self.jet(X,y,p,q)


class VelocityBody(Body):
    def tag(self):
        d=self.basis
        return ['one body-velocity frame along each independent physical wing',self.parent.tag(),
                d.points.tolist(),d.nodes.tolist(),d.cells,d.modes,aid(self.q)]
    def trial(self,dx):return VelocityBody(self.parent,self.basis,self.q+np.asarray(dx).reshape(self.q.shape))


class VelocityMesh(PoseMesh):
    def columns(self,ids):
        ids=np.asarray(ids,int);S=self.surface;n=S.basis.side_count;ans=np.zeros((len(ids),2*n,6,3))
        for i in range(2):
            take=np.flatnonzero(self.bottom[ids]==bool(i));j=ids[take]
            if len(j):ans[take,i*n:(i+1)*n]=S.basis.jet(self.original[j],self.field_y[j],self.angle[j],S.q[i],True)
        return ans
