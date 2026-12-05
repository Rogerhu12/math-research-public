"""Smooth complete spatial layers with provable open hard collars and exact Cartesian jets."""
import numpy as np
from scipy.spatial import cKDTree


def switch(t):
    u=np.clip(t,0.,1.);w=u**3*(10+u*(-15+6*u));d=30*u*u*(1-u)**2;k=60*u*(1-u)*(1-2*u)
    return w,d,k

def lower_cap_clearance(hard,S,cut,na,nr):
    # The registered cap grid is uniform from the retained rim toward its pole, with the pole appended.
    cap=hard[0][na*nr:]
    if len(cap)!=na*nr+1:
        raise ValueError("The physical polar sample layout changed")
    cover=S*cut/(2*nr)+S*abs(np.sin(cut))*np.pi/na
    return cap,cover


class Field:
    def __init__(self,mode,center,axis,tangent,scale,interval):
        self.mode=int(mode);self.C=np.asarray(center);self.e=np.asarray(axis);self.v=np.asarray(tangent)
        self.r=float(scale);self.interval=tuple(map(float,interval));self.size=1
    def read(self,X,order=2):
        if self.mode<=2:
            d=X-self.C;r=self.r;u=np.maximum(0.,1-(d*d).sum(axis=1)/r**2);w=u**5
            dw=-10/r**2*u[:,None]**4*d
            if self.mode==0:v=np.full(len(X),r*r);g=np.zeros_like(X)
            elif self.mode==1:v=r*(d@self.v);g=np.broadcast_to(r*self.v,X.shape)
            else:v=.5*(d@self.v)**2;g=(d@self.v)[:,None]*self.v
            f=v*w;gf=v[:,None]*dw+w[:,None]*g
            if order<2:return f,gf,None
            eye=np.eye(3);Hw=80/r**4*u[:,None,None]**3*(d[:,:,None]*d[:,None,:])-10/r**2*u[:,None,None]**4*eye
            H=v[:,None,None]*Hw+dw[:,:,None]*g[:,None,:]+g[:,:,None]*dw[:,None,:]
            if self.mode==2:H+=w[:,None,None]*np.outer(self.v,self.v)
            return f,gf,H
        lo,hi=self.interval;L=hi-lo;t=(X[:,2]-lo)/L
        w,d,k=switch(t);d=d/L;k=k/L**2
        z=np.array([0.,0.,1.])
        if self.mode==3:
            return w,d[:,None]*z,k[:,None,None]*np.outer(z,z) if order==2 else None
        # Compact positive-radius change on each physical horizontal slice, with identity at both ends.
        m=(1-2*w);k=4*(m*k-2*d*d);d=4*m*d;w=4*w*(1-w)
        b=X@self.v
        g=w[:,None]*self.v+(b*d)[:,None]*z
        H=(b*k)[:,None,None]*np.outer(z,z)+d[:,None,None]*(np.outer(z,self.v)+np.outer(self.v,z))
        return w*b,g,H if order==2 else None

    def linear(self,X,order):
        v,g,H=self.read(X,order)
        return v[:,None],g[:,None],None if H is None else H[:,None]
    def monotonicity_cost(self,c):
        if self.mode<=2:
            # Maxima of u^p(1-u)^q on [0,1] give global derivative bounds for the compact polynomial.
            if self.mode==0:cost=(10/3)*(8/9)**4
            elif self.mode==1:cost=1+2*(4/5)**4
            else:cost=np.sqrt(1/11)*(10/11)**5+5*(3/11)**1.5*(8/11)**4
            return abs(c)*self.r*cost
        if self.mode==3:return 0. # the translation direction is horizontal and its cutoff depends only on height
        return abs(c)*abs(self.e@self.v)
    def points(self,X,c):
        return X+c*self.read(X,1)[0][:,None]*self.e
    def apply(self,F,c):
        if self.monotonicity_cost(c)>=.94:
            raise ValueError("The globally defined line map lost its positive speed guard")
        v,g,H=self.read(F['X']);e=self.e;T=F['T'];A=F['acc']
        dv=np.einsum('nid,nd->ni',T,g)
        da=np.einsum('nijd,nd->nij',A,g)+T@H@T.transpose(0,2,1)
        X=F['X']+(c*v)[:,None]*e;T=T+c*dv[:,:,None]*e;A=A+c*da[:,:,:,None]*e
        # Sherman-Morrison inverse transpose preserves the actual supplied normal orientation.
        N=F['N']-((c*(F['N']@e))/(1+c*(g@e)))[:,None]*g
        N=N/np.linalg.norm(N,axis=1)[:,None]
        G=T@T.transpose(0,2,1);II=-np.einsum('nd,nijd->nij',N,A);L=np.linalg.inv(np.linalg.cholesky(G))
        out=dict(F);out.update(X=X,T=T,frame=T,acc=A,N=N,G=G,I=G,II=II,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)))
        return out

def moving_support_factor(field,cap,cover,pad):
    # A product of C2 cutoffs in squared distance is exactly zero whenever any physical sample approaches the support.
    if field.mode>2:return 1.
    low=(field.r+cover+pad)**2;high=(field.r+cover+2*pad)**2
    d2=np.sum((cap-field.C)**2,axis=1);ids=d2<high
    if not ids.any():return 1.
    return float(np.prod(switch((d2[ids]-low)/(high-low))[0]))

def upper_guard(field,cap,cover,pad):
    if field.mode<=2:return moving_support_factor(field,cap,cover,pad)
    # Preserve the entire cap by a common rigid translation or the identity. Switch only in time.
    z=(cap[:,2]-cover-field.interval[1]-pad)/pad
    use=z<1
    return float(np.prod(switch(z[use])[0])) if np.any(use) else 1.

def directions(frames,refs,meshes,hard,op):
    cap,cover=lower_cap_clearance(hard,op['S'],op['cut'],192,29)
    tree=cKDTree(cap);found=[];origins=[];stages=[[],[],[]]
    for k,(F,G,M) in enumerate(zip(frames,refs,meshes)):
        L=np.linalg.inv(np.linalg.cholesky(F['G']))
        K,V=np.linalg.eigh(L@F['II']@L.transpose(0,2,1));V=L.transpose(0,2,1)@V
        L0=np.linalg.inv(np.linalg.cholesky(G));mu,E=np.linalg.eigh(L0@F['G']@L0.transpose(0,2,1));E=L0.transpose(0,2,1)@E
        for j in np.argsort(-abs(K).max(axis=1))[:800]:
            m=abs(K[j]).argmax();v=V[j,:,m]@F['T'][j]
            stages[0].append((abs(K[j,m]),k,int(j),F['X'][j],F['N'][j],v/np.linalg.norm(v)))
        for j in np.argsort(-abs(mu-1).max(axis=1))[:900]:
            m=abs(mu[j]-1).argmax();v=E[j,:,m]@F['T'][j];v=v/np.linalg.norm(v)
            stages[1].append((abs(mu[j,m]-1),k,int(j),F['X'][j],v,v))
        pressure=np.max(abs(np.einsum('rnd,nd->rn',M['loads'],M['N'])),axis=0)
        for j in np.argsort(-pressure)[:2200]:
            if M['X'][j,2]<=.084:continue
            stages[2].append((pressure[j],k,int(j),M['X'][j],M['N'][j],M['N'][j]))
    for q,rows in enumerate(stages):
        group=[]
        for w,k,j,C,e,v in sorted(rows,key=lambda p:-p[0]):
            mode=(2,1,0)[q];r=min(op['radii'][q],.92*(C[2]-.080),tree.query(C)[0]-cover-2.5*op['pad'])
            if r<op['min_radius']:continue
            if any(np.linalg.norm(C-f.C)<max(.025,.52*min(r,f.r)) for f in group):continue
            f=Field(mode,C,e,v,r,(0,1))
            if upper_guard(f,cap,cover,op['pad'])<1:continue
            group.append(f);found.append(f);origins.append((q,k,j,float(w),float(r)))
            if len(group)>=op['counts'][q]:break
    hi=cap[:,2].min()-cover-3*op['pad']
    if hi<=.25:raise ValueError("The polar disk leaves no free support slab")
    for d in ([1.,0.,0.],[0.,1.,0.]):
        found.append(Field(3,[0,0,0],d,d,0,(.095,hi)))
    for f1,f2 in ((0.,1.),(0.,.64),(.36,1.)):
        for a in np.arange(4)*np.pi/4:
            e=np.array([np.cos(a),np.sin(a),0.])
            found.append(Field(4,[0,0,0],e,e,0,(.095+(hi-.095)*f1,.095+(hi-.095)*f2)))
    return found,origins
