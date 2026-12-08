"""Adjoints from world two-jets to one scalar normal field in the canonical harmonic torus chart."""
import numpy as np
from scipy.ndimage import spline_filter
import geometry as spl
from canonical_joint_normal import SH


def world_load(R,weights):
    tang=np.einsum('...ad,...d->...a',R.T,weights)@R.Linv.T
    return np.sum(R.N*weights,axis=-1)+R.velocity_adjoint(tang[...,0]+1j*tang[...,1])


class WorldJetLoad:
    def __init__(self,R,points,order=2):
        self.response=R
        self.basis=spl.Basis(points,*SH,order)
        self.n=len(points)

    def pull(self,load):
        coefficients=sum(B.T@load[:,i] for i,B in enumerate(self.basis.b))
        coefficients=coefficients.reshape(*SH,3)
        values=np.stack([spline_filter(coefficients[...,i],order=5,mode='grid-wrap') for i in range(3)],axis=-1)
        return world_load(self.response,values)


def contact_load(geo,j):
    cells=geo.W;out=np.zeros_like(cells);a=len(geo.ix);b=len(geo.i)
    if j<a:
        site=geo.ix[j];v=geo.v[j];k=geo.curvature[j]
        N=geo.N[site];T=geo.T[site];H=geo.H[site]
        multiplier=geo.r*np.sign(k)
        hv=np.einsum('a,b,abd->d',v,v,H)
        out[site,1:3]=multiplier*(-(geo.iG[site]@T@hv)[:,None]*N-2*k*v[:,None]*(v@T))
        out[site,3:6]=multiplier*np.array([v[0]**2,2*v[0]*v[1],v[1]**2])[:,None]*N
    elif j<a+b:
        l=j-a;i,q=geo.i[l],geo.j[l];d=cells[q,0]-cells[i,0];l2=d@d;c=geo.signed_chord[l]
        m=np.sign(c);N=geo.N[i]
        delta=m*2*(geo.r*N-c*d)/l2
        out[i,0]=-delta;out[q,0]=delta
        out[i,1:3]=-m*2*geo.r/l2*(geo.iG[i]@geo.T[i]@d)[:,None]*N
    else:
        l=j-a-b;i,q=geo.far[l]
        delta=(cells[q,0]-cells[i,0])/(geo.cap**2*geo.diameter[l])
        out[i,0]=-delta;out[q,0]=delta
    return out


def invariant_load(W,o,shape):
    T=W[:,1:3];rg=o.inverse.reshape(-1,2,2);D=o.D.reshape(-1,2,2)
    density=o.density.ravel();q=rg@D;n=len(W);answer=[]
    for a,b in ((0,0),(0,1)):
        da,db=q[:,:,a],q[:,:,b]
        energy=np.sum(D[:,:,a]*db,axis=1)
        dg=.5*energy[:,None,None]*rg-.5*(da[:,:,None]*db[:,None,:]+db[:,:,None]*da[:,None,:])
        L=np.zeros((n,3,3))
        L[:,1:3]=2*(density/n)[:,None,None]*(dg@T)
        answer.append(L)
    L=np.zeros((n,3,3));L[:,1:3]=(density/density.sum())[:,None,None]*(rg@T);answer.append(L)
    return answer


def endpoint_loads(X,Y,records):
    ends=[[],[]]
    for rec in records:
        ix=np.asarray(rec['labels']);w=np.asarray(rec['weights']);w=w/w.sum()
        p,q=X[ix],Y[ix];p=p-w@p;q=q-w@q
        u,sv,v=np.linalg.svd((p.T*w)@q);R=(u*np.array([1.,1.,rec['sign']*np.linalg.det(u@v)]))@v
        diff=q-p@R;norm=np.sqrt(w@(diff*diff).sum(1))
        load=w[:,None]*diff/norm
        for i,row in enumerate((-load@R.T,load)):
            L=np.zeros((len(X),1,3));np.add.at(L[:,0],ix,row);ends[i].append(L)
    return ends
