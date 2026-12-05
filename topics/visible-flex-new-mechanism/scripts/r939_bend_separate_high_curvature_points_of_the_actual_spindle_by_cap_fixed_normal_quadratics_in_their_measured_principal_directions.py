"""Use actual eigenvectors from independent charts to bend compact neighborhoods without changing the fixed polar disk."""
import numpy as np
import r939_integrate_distributed_angular_spatial_fields_across_the_whole_upper_annulus_while_fixing_the_exact_implicit_spindle_disk_at_every_substep as spatial


class Local(spatial.generic.Displacement):
    def __init__(self,center,normal,tangent,radius,cap,op):
        self.center=np.asarray(center);self.e=np.asarray(normal);self.v=np.asarray(tangent)
        self.rad=float(radius);self.cap=cap;self.op=op;self.size=1
        if self.rad<=0 or self.center[2]-self.rad<.062:raise ValueError('The patch enters the lower hard collar')
    def active(self,X):
        d=X-self.center
        return np.einsum('nd,nd->n',d,d)<self.rad**2
    def traces(self,X,order):
        d=X-self.center;inv=1/self.rad**2;s=np.maximum(0.,1-(d*d).sum(axis=1)*inv)
        w=s**5;dw=(-10*inv*s**4)[:,None]*d;v=d@self.v;b=.5*v*v;db=v[:,None]*self.v
        # The cap gate equals one outside the indicated disk neighborhood.
        f=np.ones(len(X));g=np.zeros_like(X);hh=np.zeros((len(X),3,3))
        near=np.flatnonzero(np.linalg.norm(X-self.cap['pole'],axis=1)<self.cap['S']*self.cap['cut']+self.op['external_width'])
        if len(near):f[near],g[near],hh[near]=spatial.barrier.gate(X[near],self.cap,self.op['delta'],self.op['external_width'],self.op['soft_radius'])
        base=b*w;dg=w[:,None]*db+b[:,None]*dw
        value=f*base;gradient=g*base[:,None]+f[:,None]*dg
        if order<2:return value,gradient,None
        wh=(80*inv**2*s**3)[:,None,None]*(d[:,:,None]*d[:,None,:])-(10*inv*s**4)[:,None,None]*np.eye(3)
        bg=w[:,None,None]*np.outer(self.v,self.v)+b[:,None,None]*wh+db[:,:,None]*dw[:,None,:]+dw[:,:,None]*db[:,None,:]
        H=f[:,None,None]*bg+base[:,None,None]*hh+g[:,:,None]*dg[:,None,:]+dg[:,:,None]*g[:,None,:]
        return value,gradient,H
    def linear(self,X,order):
        v=np.zeros((len(X),1));g=np.zeros((len(X),1,3));H=np.zeros((len(X),1,3,3)) if order==2 else None
        i=np.flatnonzero(self.active(X))
        if len(i):
            v[i,0],g[i,0],h=self.traces(X[i],order)
            if H is not None:H[i,0]=h
        return v,g,H
    def bound(self,c):
        gate=(1+.944/np.sqrt(1-.944**2))/self.op['delta']+3.75/self.op['external_width']
        b=.5*self.rad**2*(1/6)*(5/6)**5
        win=5*self.rad*(3/11)**1.5*(8/11)**4
        deriv=self.rad*np.sqrt(1/11)*(10/11)**5*abs(self.v@self.e)
        return float(abs(c[0])*b),float(abs(c[0])*(b*gate+win+deriv))
    def finite(self,X,c):
        v,g,h=self.linear(X,2)
        return c[0]*v[:,0],c[0]*g[:,0],c[0]*h[:,0]
    def eval(self,F,c):
        _,b=self.bound(c)
        if b>=.94:raise ValueError('The localized line-map loses its global monotonicity bound')
        idx=np.flatnonzero(self.active(F['X']))
        if len(idx)==0 or c[0]==0:return F
        sub={k:F[k][idx] for k in ('X','T','N','II','G','K') if k in F}
        if 'acc' in F:sub['acc']=F['acc'][idx]
        y=super().eval(sub,c);out=dict(F)
        for k,w in y.items():
            if k not in F:
                G=F['T']@F['T'].transpose(0,2,1)
                if k=='G':out[k]=G
                elif k=='K':
                    L=np.linalg.inv(np.linalg.cholesky(G));out[k]=np.linalg.eigvalsh(L@F['II']@L.transpose(0,2,1))
                else:raise KeyError(k)
            else:out[k]=F[k].copy()
            out[k][idx]=w
        return out
    def stress(self,F,S):
        ii=np.flatnonzero(self.active(F['X']))
        if not len(ii):return np.zeros(1)
        _,g,_=self.traces(F['X'][ii],1)
        d=np.einsum('nid,nd->ni',F['T'][ii],g)
        return np.array([np.sum((S[ii]@self.e)*d)])

def select(frames,cap,op):
    candidates=[]
    for stage,F in enumerate(frames):
        Li=np.linalg.inv(np.linalg.cholesky(F['G']))
        K,V=np.linalg.eigh(Li@F['II']@Li.transpose(0,2,1));V=Li.transpose(0,2,1)@V
        for i in np.argsort(-abs(K).max(axis=1))[:op['candidates_per_atlas']]:
            if F['X'][i,2]<.092:continue
            m=int(np.argmax(abs(K[i])));e=F['N'][i];e=e/np.linalg.norm(e)
            v=V[i,:,m]@F['T'][i];v=v-(v@e)*e;v=v/np.linalg.norm(v)
            candidates.append((float(abs(K[i,m])),stage,int(i),F['X'][i],e,v))
    chosen=[];sources=[]
    for k,stage,i,center,normal,tangent in sorted(candidates,key=lambda v:-v[0]):
        r=min(op['patch_radius'],.88*(center[2]-.063))
        if any(np.linalg.norm(center-b.center)<op['patch_distance'] for b in chosen):continue
        field=Local(center,normal,tangent,r,cap,op);gate=field.traces(np.array([center+.015*r*tangent]),2)[2][0]
        if abs(tangent@gate@tangent)<.09:continue
        chosen.append(field);sources.append((stage,i,k))
        if len(chosen)==op['local_count']:break
    return chosen,sources
