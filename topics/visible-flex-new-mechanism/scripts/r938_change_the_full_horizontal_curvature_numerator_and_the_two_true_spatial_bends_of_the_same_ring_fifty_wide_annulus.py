"""Control the full physical reciprocal-radius numerator on horizontal circles and resolve two different principal peaks."""
import numpy as np
from scipy.optimize import linprog
import r938_limit_the_transverse_bending_of_the_same_wide_body_by_positive_angular_averages_of_its_reciprocal_radius as paid
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import cylindrical,cartesian,product,inverse
P=paid.parent

class Adjustment:
    def __init__(self,old,control,options):
        self.old=old;self.control=np.asarray(control);self.world=old.world
        self.windows=np.array(options['curvature_windows']);self.M=options['kernel_degree']
        self.sites=np.array(options['forcing_angles']);k=np.arange(1,self.M+1)
        h=2*(1-k/(self.M+1))/(1-4*k*k)
        self.H=h[None,:]*np.cos(2*self.sites[:,None]*k)
        self.widths=np.r_[1.,np.sum(abs(self.H),axis=1)]
        self.count=len(self.widths);self.size=self.count*len(self.windows)
        boundaries=np.unique(self.windows.ravel());test=(boundaries[:-1]+boundaries[1:])/2
        mask=(test[:,None]>self.windows[:,0])&(test[:,None]<self.windows[:,1])
        self.pos=np.unique((mask[:,:,None]*self.widths).reshape(len(test),-1),axis=0)
    def fields(self,x,u):
        lo,hi=self.windows.T;d=hi-lo;t=np.clip((x[:,None]-lo)/d,0.,1.);b=t*(1-t);v=1-2*t
        R=[64*b**3,192*b*b*v/d,384*b*(v*v-b)/d**2]
        k=2*np.arange(1,self.M+1)
        A=[np.column_stack((np.ones_like(u) if i==0 else np.zeros_like(u),
                            (k**i*np.cos(u[:,None]*k+i*np.pi/2))@self.H.T)) for i in range(3)]
        return np.stack([np.einsum('ni,nj->ijn',R[i],A[j]).reshape(self.size,-1)
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)
    def prepare(self,x,u):
        x,u=np.broadcast_arrays(x,u);f=self.old.out(x,u,self.control)
        r,z,er,et=cylindrical(f,u);q=inverse(r);b=self.fields(x,u)
        return q,np.moveaxis(product(q[:,None,:],np.moveaxis(b,1,0)),0,1),z,er,et
    def evaluate(self,data,c,der=False):
        if np.max(self.pos@abs(c))>.91:raise ValueError('The full reciprocal radius positivity bound failed')
        q,G,z,er,et=data;R=inverse(q+np.tensordot(c,G,axes=1))
        X=cartesian(R,er,et);X[:,:,2]=z
        if not der:return X
        dR=np.moveaxis(product(-product(R,R)[:,None,:],np.moveaxis(G,1,0)),0,1)
        return X,cartesian(dR,er,et)
    def out(self,x,u,c):
        return self.evaluate(self.prepare(x,u),c)

def transverse(data,c):
    base,G,z,_,_=data;a=-z[2]/z[1];a2=-(z[5]+2*a*z[4]+a*a*z[3])/z[1]
    q=base+np.tensordot(c,G,axes=1)
    def L(v):return v[...,0,:]+v[...,5,:]+2*a*v[...,4,:]+a*a*v[...,3,:]+a2*v[...,1,:]
    aphi=(q[2]+a*q[1])/q[0];az=q[1]/(z[1]*q[0]**2)
    W=(1+aphi*aphi)*np.sqrt(1+aphi*aphi+az*az)
    return L(q)/W,L(G)/W

def derivative(c,site,mark,hard,k0,profile,state,stage):
    old=P.old;_,sp=old.stats(site,c,hard,k0,True);_,mr=old.metric(mark,c,profile,state,True)
    f,g,rows,balls,rad=sp;bd=P.diam.Budget(f,g,hard,0)
    k,dk=paid.horizontal_rows(f,g,rad,bd.dr)
    pieces=[transverse(v,c) for v in site.parts]
    val=np.concatenate([q[0] for q in pieces]);DER=np.concatenate([q[1] for q in pieces],axis=1)
    # Normal U cross T points outward. With N dot second derivative the signed horizontal numerator is -k.
    signerr=min(np.max(abs(k-val)),np.max(abs(k+val)))
    if signerr>1e-7*max(1,np.max(abs(k))):raise ValueError('Fixed-height numerator disagrees with the true normal '+str(signerr))
    for sign in (-1,1):
        ids=np.argsort(-sign*k)[:160];rows.extend((sign*rad*k[i],sign*dk[:,i]) for i in ids)
        ids=np.argsort(-sign*val)[:180];rows.extend((sign*rad*val[i],sign*rad*DER[:,i]) for i in ids)
    e,J=mr;n=len(c);p=2*n+3;A=[];b=[]
    def ep(v,d,j):
        h=np.zeros((len(v),p));h[:,:n]=d;h[:,n+j]=-1;A.append(h);b.append(-np.asarray(v))
    vals,rs=zip(*rows);ep(vals,np.stack(rs),0)
    if balls:
        vv,gg=zip(*balls);ep(1+6*np.asarray(vv),6*np.stack(gg),1)
    for sign in (-1,1):
        v=e.ravel()*sign;ix=np.argsort(-v)[:460];ep(v[ix],sign*J.reshape(-1,n)[ix],2)
    tr=P.diam.trust_rows(f,g,stage['trust'],stage['trust_rows'])
    tr=np.pad(tr,((0,0),(0,n+3)));A.extend((tr,-tr));b.extend((np.ones(len(tr)),np.ones(len(tr))))
    # Every active radial-window set shares a certified sup bound, all the way around the circle.
    I=np.eye(n);Z=np.zeros((n,3));A.extend((np.column_stack((I,Z,-I)),np.column_stack((-I,Z,-I))))
    b.extend((-c,c));S=site.fit.pos
    A.append(np.column_stack((np.zeros((len(S),n+3)),S)));b.append(np.full(len(S),.90))
    lim=stage['limit']
    sol=linprog(np.r_[np.zeros(n),stage['weights'],np.full(n,3e-6)],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                bounds=[(-lim,lim)]*n+[(0,None),(1,None),(0,None)]+[(0,None)]*n,method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    d=sol.x[:n];jet,frac=P.diam.fit.trust(f,np.tensordot(d,g,axes=1),stage['trust'])
    return frac*d,dict(rows=sum(map(len,b)),columns=n,numerator_agreement=float(signerr),horizontal_peak=float(abs(k).max()),
                      normalized_horizontal_numerator=float(abs(val).max()),jet=jet,trust_scale=float(frac),
                      positive_radius_margin=float(1-np.max(S@abs(c+frac*d))),epigraph=sol.x[n:n+3].tolist())
