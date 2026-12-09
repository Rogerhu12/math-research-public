"""The same radial-degree-six material response on one complete physical positive wing."""
from pathlib import Path
import math
import numpy as np
from numpy.polynomial.legendre import legvander
from r607_negative_wave_reference_residual import gauss
from r623_corrected_positive_row import cosgrid
from r623_negative_material_loads import MASS,original_shapes
from r623_remote_positive_trials import CUT,FACE
from r623_remote_positive_ports import PADS
from r623_correlated_material_tests import rows,UP,SMALL

RAYS={'forward':(1.,0.),'reverse':(0.,1.),'half-forward-plus-reverse':(.5,1.),
      'forward-minus-reverse':(1.,-1.)}
J=3*np.arange(355,dtype=float)
M=np.sqrt(MASS)

def quadrature():
    # The integral of [V*x - d_theta(flux)] has degree at most ten.
    # The square of the equilibrated flux has degree at most twenty.
    x,w=gauss(12);L=legvander(2*x-1,12)
    B=np.empty((12,12));B[:,0]=x
    for j in range(1,12):B[:,j]=(L[:,j+1]-L[:,j-1])/(4*j+2)
    integ=(B*(2*np.arange(12)+1))@(L[:,:12].T*w)
    if max(np.sum(abs(integ),axis=1))>=3:raise ValueError('antiderivative transform')
    return x,w,integ

class Material:
    def __init__(self,side,fields,key,orientation='normal'):
        doc,clock,ends,ins=rows(fields)
        if doc['side']!=side or orientation not in ('normal','transpose'):raise ValueError('different probe half')
        self.lo,self.clock,self.ends,self.ins=doc['first'],clock,ends,ins
        self.ix=2*int(orientation=='transpose')
        self.w=np.array(RAYS[key]);self.side=side;self.previous=None
        a,b=sorted((CUT[side],FACE[side]))
        self.nodes=np.unique(np.r_[a,clock[(clock>a)&(clock<b)],b])
        self.ref=doc['files']
    def select(self,l,r):
        e=max(0,min(len(self.clock)-2,int(np.searchsorted(self.clock,(l+r)*.5,'right')-1)))
        a,b=self.clock[e:e+2];h=b-a
        if l<a or r>b:raise ValueError('material polynomial clock')
        if e!=self.previous:
            mode=np.concatenate((self.ends[e:e+2],self.ins[e]),axis=0)[:,:,self.ix:self.ix+2]
            F=(mode@self.w)*M[None,:]
            scale=(abs(mode)@abs(self.w))*M[None,:]
            fe=1.e-12*(scale.sum(axis=0)+SMALL)
            pe=2.e-12*(scale.sum(axis=0)+SMALL)/h
            sv=(np.maximum(abs(F[0]),abs(F[1]))+np.einsum('i,ij->j',2/np.arange(3,12,2),abs(F[2:]))+fe)*UP
            sp=(abs(F[1]-F[0])/h+2*abs(F[2:]).sum(axis=0)/h+pe)*UP
            vals=np.stack((sv,sp,J*sv,J*sp,J**2*sv,fe,pe,J*fe))
            norms=np.linalg.norm(vals,axis=1)*UP+SMALL
            sup=1.415*vals[:3].sum(axis=1)*UP+SMALL
            self.previous=e;self.bundle=F,sv,sp,fe,pe,norms,sup
        return (e,a,b,*self.bundle)
    def sample(self,l,r,x):
        _,a,b,F,sv,sp,fe,pe,norms,sup=self.select(l,r)
        xx=(((l-a)+(l-b))+2*(r-l)*x)/(b-a)
        B,T=original_shapes(xx,b-a)
        return B@F,T@F,norms,sup
    def at(self,i,edge):
        l,r=self.nodes[i:i+2]
        return self.sample(l,r,np.array([float(edge)]))[:2]
    def flux(self,i,edge,bank,fft,sgn):
        from r623_remote_equilibrated_residuals import analyse
        l,r=self.nodes[i:i+2];u=(l,r)[edge];f,p=self.at(i,edge)
        row=max(0,min(len(bank.rows)-1,bank.starts.searchsorted(u,'right' if edge==0 else 'left')-1))
        a,b=bank.rows[row][0][:2];x=((u-a)+(u-b))/(b-a)
        cc=bank.coeff(row)[:2,:,:709].copy();co=np.einsum('k,ckj->cj',[1.,x,x*x,x**3],cc)
        co[:,1:]*=2;D,S=fft.grid(co,[0,1]);P=cosgrid(fft,p);A=cosgrid(fft,-f*J,True)
        return analyse(fft,-sgn*(D*P+S*A),1063,False)[0]
    def root_bounds(self):
        face=FACE[self.side];pad=PADS[self.side];sign=1 if self.side=='south' else -1
        l,r=sorted((face,face+sign*pad))
        _,_,_,_,_,_,_,_,n,_=self.select(l,r)
        return n

def trial_interval(mat,l,r,x,fft,model):
    f,p,norms,sup=mat.sample(l,r,x)
    H=cosgrid(fft,f);A=cosgrid(fft,-f*J,True);P=cosgrid(fft,p)
    D,S,G,V=model
    return -(D*P+S*A),-(S*P+G*A),-V*H,norms,sup,(P,A,H)
