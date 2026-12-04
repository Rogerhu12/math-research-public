"""Compare the frozen and transformed material circles on the same physical wide field."""
import numpy as np
import r938_fit_the_physical_height_of_the_complete_wide_annulus_and_solve_its_two_harmonic_material_coordinates as core
body=core.body


class Registered:
    def __init__(self,x,u,space,reg,control):
        self.x,self.u,self.space=x,u,space
        x0,u0=np.meshgrid(x,u,indexing='ij')
        self.tx,self.v,self.t,self.a,self.error=reg.inverse(x0,u0,control)
    def field(self,Y):
        return core.flatten_derivatives(core.paired(Y,self.tx,self.v),self.t,self.a)
    def columns(self,x,u,index):
        if not np.array_equal(x,self.x) or not np.array_equal(u,self.u):raise ValueError('Different registered grid')
        xx=self.tx.ravel()[index];v=self.v.ravel()[index]
        t=self.t.reshape(6,-1)[:,index];a=self.a.reshape(6,-1)[:,index]
        R=[self.space.R(xx,nu=i)/float(self.space.X.L)**i for i in range(3)]
        columns=[]
        for d,k,j in self.space.terms:
            Y=np.zeros((6,len(index),3));f=np.sin if d==1 else np.cos
            for l,(i,b) in enumerate(core.ORD):Y[l,:,d]=R[i][:,j]*k**b*f(k*v+b*np.pi/2)
            columns.append(core.flatten_derivatives(Y,t,a))
        return columns


def complete(g,Y,R,lam):
    X=g['X'];P=X[0];T,U=X[1:3]
    g['az']=float(np.cross(P,U)[:,2].min())
    g['transverse']=float(body.fit.dot(np.cross(U,T),P*[1,1,lam]).min())
    g['rad']=float(body.sphere.norm(P).max())
    return g


def harmonic_energy(Y,reg,metric,c,order,angles):
    v,w=np.polynomial.legendre.leggauss(order);e=Y.x
    x=(e[:-1,None]+np.diff(e)[:,None]*(v+1)/2).ravel()
    weights=(np.diff(e)[:,None]*w/2).ravel()*reg.L
    ang=np.arange(angles)*2*np.pi/angles;total=np.zeros(2)
    for j in range(0,len(x),12):
        sl=slice(j,j+12);xx=x[sl]
        t,u=np.meshgrid(xx,ang,indexing='ij')
        T,A=reg.jets(t,u,c)
        p=Y.field(xx,ang);T0,U0=p[1],p[2]
        G=body.fit.matrix(body.fit.dot(T0,T0).ravel(),body.fit.dot(T0,U0).ravel(),body.fit.dot(U0,U0).ravel())
        D=np.linalg.inv(G)*np.sqrt(np.linalg.det(G))[:,None,None]
        z=T[0].ravel()/reg.L;rate=np.sqrt(metric.A(z)/metric.Q(z));ww=np.repeat(weights[sl],len(ang))*2*np.pi/angles
        for k,row in enumerate((T,A)):
            a=row[1:3].reshape(2,-1).T.copy()
            if not k:a*=rate[:,None]
            total[k]+=.5*np.einsum('n,ni,nij,nj->',ww,a,D,a)
    return total.tolist()
