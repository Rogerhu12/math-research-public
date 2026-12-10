"""Integrable local world deformations with identical material Gram increments at every phase."""
import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import hyp1f1
from selected_embedded_reference import Basis, SH, DEN, mix, time_row, layer, ordered_shear, rational_jets

IJ=((0,0),(0,1),(1,1))

def physical_jets(K,ts,t,g,q,area_basis):
    """Registered position, both first and three second derivatives of the priced parent."""
    z=np.array(q,dtype=float,copy=True);J=np.tile(np.eye(2),(len(q),1,1));U=np.zeros((len(q),2,2,2))
    for nodes,coef in g['extra']:
        k,w=time_row(nodes,t);layer(z,J,U,np.tensordot(w,coef[k:k+2],axes=1)/g['chart_den'],g['locks'],t)
    for c in g['chart']['layers']:
        ordered_shear(z,J,U,mix(g['chart']['nodes'],t,c)/g['chart']['denominator'])
    C=g['c'];ordered_shear(z,J,U,mix(C['time'],t,C['chart'][g['ix']])/int(C['chart_denominator']))
    z=(z+mix(g['f']['shift_time'],t,g['f']['registered_shift']))%1
    P=mix(ts,t,K)/DEN;origin=g['maps'];k,w=time_row(origin['knots'],t)
    b=w@(origin['centers'][k:k+2]/int(origin['denominator']))
    W=rational_jets(Basis(z,*SH,2).jets(P),b)
    Z=rational_jets(area_basis.jets(P),b)
    s=np.sqrt(g['astar']/np.linalg.norm(np.cross(Z[:,1],Z[:,2]),axis=1).mean())
    T=J@W[:,1:3]
    Y=np.einsum('pia,pabk,pjb->pijk',J,W[:,[3,4,4,5]].reshape(-1,2,2,3),J)+np.einsum('pija,pak->pijk',U,W[:,1:3])
    return s*np.stack((W[:,0],T[:,0],T[:,1],*(Y[:,i,j] for i,j in IJ)),axis=1)

def compose(a,b):
    """Scalar two-jets in position,x,y,xx,xy,yy order."""
    z=a*b[...,0,None]+a[...,0,None]*b
    z[...,0]=a[...,0]*b[...,0]
    for k,(i,j) in enumerate(IJ,3):
        z[...,k]+=a[...,i+1]*b[...,j+1]+a[...,j+1]*b[...,i+1]
    return z

def linear(x,v):
    a=np.zeros((len(x),6));a[:,0]=x@v;a[:,1:3]=v
    return a

def window(x,ell):
    r=np.maximum(0.,1-np.sum(x*x,axis=1)/ell**2)
    z=np.zeros((len(x),6));z[:,0]=r**4;z[:,1:3]=-8*r[:,None]**3*x/ell**2
    for k,(i,j) in enumerate(IJ,3):z[:,k]=48*r*r*x[:,i]*x[:,j]/ell**4-8*(i==j)*r**3/ell**2
    return z

QT=2**40

def quaternion_matrix(q):
    v=np.asarray(q,dtype=float)/QT
    x,y,z,w=v;K=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    return np.eye(3)+2*(w*K+K@K)/(v@v)

class RotationTable:
    """One continuous rational rotation per segment, defined by signed integer quaternions."""
    def __init__(self,times,matrices):
        self.t=np.asarray(times)
        self.q=np.rint(Rotation.from_matrix(matrices).as_quat()*QT).astype(np.int64)
        for i in range(1,len(self.q)):
            if sum(int(x)*int(y) for x,y in zip(self.q[i-1],self.q[i]))<0:self.q[i]*=-1
        if any(sum(int(x)**2 for x in row)<QT*QT*99//100 for row in self.q):
            raise ArithmeticError('a quantized rotation had small norm')
    def at(self,t):
        j=int(np.clip(np.searchsorted(self.t,t,side='right')-1,0,len(self.t)-2))
        a=(t-self.t[j])/(self.t[j+1]-self.t[j])
        return quaternion_matrix((1-a)*self.q[j]+a*self.q[j+1])

class BentPatch:
    # Four planar coefficients of w0+w1*phi/ell, and five axial linear/quadratic coefficients.
    count=9
    def __init__(self,center,ell,times,increments,rotations):
        if not 0<ell<.25 or times[0]!=0 or times[-1]!=1 or np.any(np.diff(times)<=0):
            raise ValueError('invalid material disk or time table')
        self.center=np.asarray(center);self.ell=ell
        U,s,V=np.linalg.svd(increments[0],full_matrices=False)
        if s[1]<=1e-10:raise ValueError('initial rank is less than two')
        self.axis_ticks=np.rint(QT*U[:,0]).astype(np.int64)
        self.axis_sign=int(np.sign(np.linalg.det(U)))
        v=self.axis_ticks.astype(float);v/=np.linalg.norm(v)
        self.v=np.stack((v,self.axis_sign*np.array([-v[1],v[0]])))
        u1,u2=V;S=np.column_stack((u1,np.cross(u2,u1),u2))
        if abs(np.linalg.det(S)-1)>1e-8:raise ArithmeticError('world orientation')
        self.base_ticks=np.rint(QT*Rotation.from_matrix(S).as_quat()).astype(np.int64)
        self.S=quaternion_matrix(self.base_ticks);self.curve=RotationTable(times,rotations);self.numerator=np.array([s[0],0.,0.,0.,0.,s[1],0.,0.,0.])
        self.points=np.asarray(times);self.source_error=float(np.max(np.abs(increments[0]@rotations.transpose(0,2,1)-increments)))
    def local(self,q):
        x=(q-self.center+.5)%1.-.5;ids=np.flatnonzero(np.sum(x*x,axis=1)<self.ell**2)
        x=x[ids];cut=window(x,self.ell)
        a,b=[linear(x,v) for v in self.v];p=compose(cut,a)
        h=np.stack([p,compose(cut,b),compose(cut,compose(a,a))/self.ell,
                    compose(cut,compose(a,b))/self.ell,compose(cut,compose(b,b))/self.ell],axis=-1)
        return ids,p,h
    def design(self,t,local):
        ids,p,h=local;S=self.curve.at(float(t))@self.S
        # The spatial angle is nonconstant at every positive phase.
        omega=(1.25*t+.3*np.sin(np.pi*t))/self.ell
        x=p[:,0];theta=1j*omega*x;O=np.exp(theta)
        out=np.zeros((len(x),6,3,self.count))
        for m in (0,1):
            start=x**(m+1)*hyp1f1(m+1,m+2,theta)/((m+1)*self.ell**m)
            diff=O*(x/self.ell)**m
            dd=1j*omega*diff+(O/self.ell if m else 0.)
            z=np.empty((len(x),6),complex);z[:,0]=start;z[:,1:3]=diff[:,None]*p[:,1:3]
            for k,(i,j) in enumerate(IJ,3):z[:,k]=dd*p[:,1+i]*p[:,1+j]+diff*p[:,k]
            for j,v in enumerate((z,1j*z)):
                out[:,:,:,2*m+j]=v.real[:,:,None]*S[:,0]+v.imag[:,:,None]*S[:,1]
        out[:,:,:,4:]=h[:,:,None,:]*S[None,None,:,2,None]
        return out

def covariance(T):
    return T@T.swapaxes(-1,-2)

def displacement_bound(patch,c):
    # max |x|(1-|x|²/ell²)^4 < .21ell, so |phi|<=.21ell.
    ell=patch.ell
    return ell*(.21*np.hypot(*c[:2])+.5*.21**2*np.hypot(*c[2:4])
                +.21*np.hypot(*c[4:6])+.105*(abs(c[6])+abs(c[7])*.5+abs(c[8])))

def audit(patch,t):
    c=np.array([.37,-.17,-.21,.22,.13,-.32,.08,.27,-.15])
    q=patch.center+patch.ell*np.array([[.04,.1],[.35,.24],[-.21,.56],[.15,-.52]])
    def alljets(t,q):
        loc=patch.local(q)
        if len(loc[0])!=len(q):raise ArithmeticError('audit site outside patch')
        return patch.design(t,loc)@c
    a=alljets(t,q);a0=alljets(0.,q);eps=patch.ell*1e-5
    err1=0.;err2=0.
    for i in range(2):
        h=np.eye(2)[i]*eps;der=(alljets(t,q+h)-alljets(t,q-h))/(2*eps)
        err1=max(err1,float(np.max(abs(der[:,0]-a[:,1+i]))))
        err2=max(err2,float(np.max(abs(der[:,1:3]-a[:,[3+i,4+i]]))))
    Q=covariance(a[:,1:3]);s=float(np.max(abs(covariance(a0[:,1:3])-Q)))
    if err1>2e-7 or err2>2e-4 or s>1e-10:raise ArithmeticError(('auxiliary differential',err1,err2,s))
    return dict(first=err1,second=err2,invariant_gram=s)
