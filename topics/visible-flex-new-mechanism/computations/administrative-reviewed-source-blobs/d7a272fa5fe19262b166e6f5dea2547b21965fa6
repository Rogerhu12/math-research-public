"""Signed mean-curvature integrals and the exact derivative of each finite cubature on six material faces."""
import numpy as np
from numpy.polynomial.legendre import leggauss


def quadrature(order):
    if order < 2:
        raise ValueError('at least two interior cubature nodes are required')
    x,w=leggauss(order)
    labels=[];weights=[];orientation=[]
    for axis in range(3):
        for sign in (-1,1):
            for i,u in enumerate(x):
                for j,v in enumerate(x):
                    labels.append((axis,sign,float(u),float(v)))
                    weights.append(float(w[i]*w[j]))
                    orientation.append(sign*(-1 if axis==1 else 1))
    return labels,np.asarray(weights),np.asarray(orientation)


def integral(Y,B,w,o,differential):
    t=Y[:,1:3];z=np.cross(t[:,0],t[:,1]);G=t@t.swapaxes(1,2)
    if not np.all(np.isfinite(G)) or np.any(np.linalg.eigvalsh(G)[:,0]<=0.):
        raise ArithmeticError('degenerate measured tangent in the signed curvature cubature')
    inv=np.linalg.inv(G);weight=w*o
    cells=np.einsum('ni,nki->nk',z,Y[:,3:6])
    h2=cells[:,[0,1,1,2]].reshape(-1,2,2)
    contraction=np.einsum('nij,nij->n',inv,h2)
    area=float(np.sum(w*np.linalg.norm(z,axis=1)))
    mean=float(-np.sum(weight*contraction))
    if not differential:return mean,area,None,None
    Hcov=inv@h2@inv
    P=(inv[:,0,0,None]*Y[:,3]+2*inv[:,0,1,None]*Y[:,4]+inv[:,1,1,None]*Y[:,5])
    tangent=2*(Hcov@t)
    tangent[:,0]-=np.cross(t[:,1],P);tangent[:,1]-=np.cross(P,t[:,0])
    # Positive columns are actual translation directions e_j times one material scalar b.
    first=np.einsum('n,nak,naj->kj',weight,B[:,1:3],tangent,optimize=True)
    lap=inv[:,0,0,None]*B[:,3]+2*inv[:,0,1,None]*B[:,4]+inv[:,1,1,None]*B[:,5]
    J=first-np.einsum('n,nk,nj->kj',weight,lap,z,optimize=True)
    det=np.linalg.det(G)
    K=(h2[:,0,0]*h2[:,1,1]-h2[:,0,1]**2)/det**2
    normal_J=2*np.einsum('n,nk,nj->kj',weight*K,B[:,0],z,optimize=True)
    return mean,area,J,normal_J


class EndCurvature:
    def __init__(self,shell,rule,edges,tau,eta):
        labels,self.w,self.o=rule
        lookup={tuple(k):i for i,k in enumerate(shell.mesh.labels)}
        self.ids=np.asarray([lookup[k] for k in labels]);self.B=shell.B[self.ids]
        self.end=shell.end[self.ids]
        self.reference,self.area,_,_=integral(shell.mesh.f[self.ids],None,self.w,self.o,False)
        self.budget=float(6*np.pi*edges*self.area*eta*(1+eta)/(tau*(1-eta)))
        self.floor=max(self.budget,.015*abs(self.reference),1.e-6)

    def read(self,q,differential=False):
        value,area,J,Jn=integral(self.end+self.B@q,self.B,self.w,self.o,differential)
        delta=value-self.reference
        row=dict(reference_integral=self.reference,terminal_integral=value,change=delta,
                 reference_area=self.area,terminal_area=area,finite_variation_budget=self.budget,
                 quadrature_points=len(self.ids),finite_cubature=True,continuous_enclosure=False)
        if differential:
            row['normal_velocity_against_discrete_derivative']=float(np.max(abs(Jn-J)))
        return row,(delta,J,max(abs(delta),self.floor))
