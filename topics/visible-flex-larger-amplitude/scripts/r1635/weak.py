"""Whole-sphere weak radial moment continuation on the fixed R1600 material object."""
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares
from numpy.polynomial import Chebyshev
import d4 as phys

B=phys.B
e=phys.e
cutpoints=np.array([.25,.50,.75,1.,1.3,1.6,2.,2.5,3.2,4.,5.2,7.])
knots=np.r_[np.zeros(4),np.tanh(B*cutpoints)**2,np.ones(4)]
ns=len(knots)-4
spline=BSpline(knots,np.eye(ns),3,extrapolate=False)
def meridians(y,number,m,locked=False):
    assert number==ns
    z=(1-y*y)/(1+y*y);t=z*z;u=2*y/(1+y*y)
    dx=2*B*z*u*u;xx=2*B*B*u*u*(1-3*t)
    bs=spline(t);ds=spline(t,1);dds=spline(t,2)
    out=[]
    for j in range(m+1):
        k=2*j
        if j==1 and locked:
            f=t[:,None]*bs;df=t[:,None]*ds+bs;ddf=t[:,None]*dds+2*ds
        else:
            f=bs;df=ds;ddf=dds
        v=u**k;vx=-B*k*z*v;vxx=B**2*k*(k*t-u*u)*v
        h=v[:,None]*f;hx=vx[:,None]*f+v[:,None]*dx[:,None]*df
        hxx=vxx[:,None]*f+2*vx[:,None]*dx[:,None]*df+v[:,None]*(xx[:,None]*df+dx[:,None]**2*ddf)
        out.extend((k,h[:,i],hx[:,i],hxx[:,i]) for i in range(ns))
    return out

def geometry(y,q,m,locked=False):
    x=-np.log(y)/B
    K,gamma,(plus,minus),(u,v,w)=phys.geometry(x,q)
    values=[]
    for k,a,b,c in meridians(y,ns,m,locked):
        cs=np.cos(k*q);ss=-k*np.sin(k*q)
        h,dx,dq,xx,xq,qq=(a[:,None]*cs,b[:,None]*cs,a[:,None]*ss,
                             c[:,None]*cs,b[:,None]*ss,-k*k*a[:,None]*cs)
        xx,xq,qq=np.array([xx,xq,qq])-gamma[:,0]*dx-gamma[:,1]*dq
        values.append([h,u*dx+v*dq,w*dq,u*u*xx+2*u*v*xq+v*v*qq,
                       w*(u*xq+v*qq),w*w*qq])
    vals=np.transpose(np.array(values).reshape(len(values),6,-1),(1,2,0))
    return vals,K.ravel(),plus,minus,1/(u*w)

def quadrature(ng,nq):
    s,a=np.polynomial.legendre.leggauss(ng)
    edges=np.sort(np.r_[0,np.exp(-B*cutpoints),1])
    y=np.concatenate([.5*((b-a0)*s+b+a0) for a0,b in zip(edges[:-1],edges[1:])])
    ry=np.concatenate([.5*(b-a0)*a for a0,b in zip(edges[:-1],edges[1:])])
    q=(np.arange(nq)+.5)*np.pi/(2*nq)
    weights=ry*np.pi/(2*nq)/(B*y)
    return y,q,weights

class Moments:
    def __init__(self,m,ng,nq):
        self.m=m
        y,q,radial=quadrature(ng,nq)
        trial,K,plus,minus,dA=geometry(y,q,m)
        tested,_,_,_,_=geometry(y,q,m,False)
        weights=(radial[:,None]*dA).ravel()
        self.area=8*weights.sum();self.totalK=8*np.dot(weights,K)
        weights=weights/weights.sum()
        dh=(minus[0]-plus[0]).ravel()
        gradplus=plus[1].reshape(2,-1);dgrad=(minus[1]-plus[1]).reshape(2,-1)
        test_ids=[i for i in range(ns*(m+1)) if i!=ns-1]
        # A constant and the other test functions form the complete spline test space.
        tests=np.concatenate((np.array([[np.ones(len(K)),*np.zeros((5,len(K)))]]).transpose(1,2,0),
                              tested[:,:,test_ids]),axis=2)
        trial_ids=test_ids
        O,U,V=[np.column_stack([first,row[:,trial_ids]]) for row,first in zip(trial[:3],[dh,*dgrad])]
        self.ids=np.array(trial_ids);self.n=len(trial_ids)
        O,U,V=O.T,U.T,V.T
        wt,xx,xq,qq=(tests[i].T for i in (0,3,4,5))
        ell=weights*(xx+qq+2*K*wt)
        c0=weights*(-qq+3*K*wt);c1=weights*xq;c2=weights*(-xx+3*K*wt)
        self.lin=-ell@O.T+(c0*gradplus[0]+c1*gradplus[1])@U.T+(c1*gradplus[0]+c2*gradplus[1])@V.T
        self.quad=np.stack([(a*U+b*V)@U.T+(b*U+c*V)@V.T for a,b,c in zip(c0,c1,c2)])
        self.quad=(self.quad+self.quad.transpose(0,2,1))/2
        self.endpoint_error=float(np.max(abs(self.lin[:,0]+self.quad[:,0,0]/2)))
        self.lin[:,0]=-self.quad[:,0,0]/2
        self.kmean=np.dot(weights,K)
        self.constlin=self.lin[0]/(2*self.kmean)
        self.constquad=self.quad[0]/(2*self.kmean)
        kw=2*(wt[1:]@(weights*K))
        self.lin=self.lin[1:]-kw[:,None]*self.constlin
        self.quad=self.quad[1:]-kw[:,None,None]*self.constquad
        scaled=np.sqrt(np.sum(weights*wt[1:]**2,axis=1))
        self.scale=np.maximum(scaled,1e-9)
    def reduced(self,b,lam,jac=False):
        scale=lam*(1-lam)
        q=self.quad
        linear=self.lin[:,1:]+lam*q[:,0,1:]
        hess=np.einsum('ijk,k->ij',q[:,1:,1:],b,optimize=True)
        if jac:return (linear+scale*hess)/self.scale[:,None]
        out=-q[:,0,0]/2+linear@b+.5*scale*(hess@b)
        return out/self.scale
    def coefficients(self,b,lam):
        scale=lam*(1-lam)
        a=np.zeros(ns*(self.m+1));a[self.ids]=scale*b
        v=np.r_[lam,scale*b]
        c=self.constlin@v+.5*v@self.constquad@v
        a[:ns]+=c
        return a

def phase_basis(z,ids,degree):
    ph=[];active=[]
    for row,j in enumerate(ids//ns):
        for k in range(j%2,degree+1,2):
            ph.append((row,k));active.append(Chebyshev.basis(k)(z))
    return ph,np.array(active).T
def fit(m,degree,ng,nq,budget):
    eq=Moments(m,ng,nq)
    nz=2*degree+5
    z=(1+np.cos((np.arange(nz)+.5)*np.pi/nz))/2
    # z labels interpolation time. Every waist harmonic is free, and the other half follows by quarter shift.
    lam=(1-z)/2
    layout,P=phase_basis(z,eq.ids,degree);ii=np.array([i for i,k in layout])
    def positions(t):
        a=np.zeros((nz,eq.n))
        for j in range(nz):np.add.at(a[j],ii,P[j]*t)
        return a
    def fun(t,jac=False):
        moves=positions(t)
        if jac:
            return np.vstack([eq.reduced(v,l,True)[:,ii]*p[None,:] for v,l,p in zip(moves,lam,P)])
        return np.concatenate([eq.reduced(v,l) for v,l in zip(moves,lam)])
    start=np.zeros(len(ii))
    res=least_squares(fun,start,jac=lambda t:fun(t,True),max_nfev=budget,
                      x_scale='jac',ftol=2e-10,xtol=2e-10,gtol=3e-9)
    print('WEAK_JOINT_FIT',m,degree,res.nfev,res.cost,float(np.max(abs(fun(res.x)))),
          'area',eq.area,'total_K',eq.totalK,'endpoint quadrature check',eq.endpoint_error,flush=True)
    return eq,res.x,ii
def report(eq,sol,degree,ii,ng,nq):
    audit=Moments(eq.m,ng,nq)
    base=phys.basis
    phys.basis=lambda y,number,m:meridians(y,number,m)
    doc=[];saved={}
    try:
        strong=phys.Cap(ns,eq.m,77,62,.441)
        for alpha in [e,.32,.28,.20,.12,.04,0.]:
            z=alpha/e;lam=(1-z)/2
            _,p=phase_basis(np.array([z]),eq.ids,degree)
            b=np.zeros(eq.n);np.add.at(b,ii,p[0]*sol)
            co=eq.coefficients(b,lam);saved['scalar_'+str(alpha)]=co
            w=audit.reduced(b,lam);record=dict(alpha=alpha,weak_max=float(np.max(abs(w))),areas=[eq.area,audit.area],
                total_curvature=[eq.totalK,audit.totalK],full=strong.evaluate(co,alpha,report=True),world=[])
            for n,nn in [(112,96),(252,176)]:
                try:geo,pose,rings=phys.develop(co,ns,eq.m,alpha,n,nn)
                except ValueError as ex:geo=dict(guard=str(ex))
                else:
                    yy,xx,qq,norm=pose
                    geo['waist_z_range']=float(np.ptp(yy[:,2]))
                    qt=2*np.pi*np.arange(nn)/nn
                    geo['waist_radial_cos2']=float(np.mean(np.sum(yy*yy,axis=1)*np.cos(2*qt)))
                    geo['waist_meridian_tilt']=float(np.max(np.linalg.norm(xx[:,:2],axis=1)/np.linalg.norm(xx,axis=1)))
                    if n==252:saved['waist_'+str(alpha)]=pose
                record['world'].append(geo)
            print('REAL_WEAK_WHOLE_SPHERE',json.dumps(record,allow_nan=False),flush=True)
            doc.append(record)
            Path('weak_sphere.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
            np.savez_compressed('weak_sphere.npz',parameters=sol,**saved)
    finally:phys.basis=base
if __name__=='__main__':
    m,degree,ng,nq,budget={'quadratic':(4,2,5,40,45),'cubic':(6,3,7,50,55)}[os.environ['WEAK_WORD']]
    eq,sol,ii=fit(m,degree,ng,nq,budget)
    report(eq,sol,degree,ii,ng+4,nq+19)
