"""Compact physical fields with exact transformed normals and two-sided curvature derivatives."""
import numpy as np


def cross_covector(a,b):
    outer=a[..., :,None]*b[...,None,:]
    return np.stack((outer[...,0,0],outer[...,1,1],outer[...,2,2],outer[...,0,1]+outer[...,1,0],
                     outer[...,0,2]+outer[...,2,0],outer[...,1,2]+outer[...,2,1]),axis=-1)


def symmetric(p):
    a,b,c,h,k,l=p
    return np.array([[a,h,k],[h,b,l],[k,l,c]])


class Ball:
    def __init__(self,X,center,radius):
        self.delta=X-center
        z=np.maximum(0.,1-(self.delta*self.delta).sum(1)/radius**2)
        self.eta=z**4
        self.grad=-8*z[:,None]**3*self.delta/radius**2
        self.hessian=(48*z[:,None,None]**2*self.delta[:,:,None]*self.delta[:,None,:]/radius**4
                      -8*z[:,None,None]**3*np.eye(3)/radius**2)
        self.C=self.eta[:,None,None]*np.eye(3)+self.grad[:,:,None]*self.delta[:,None,:]

    def shape_rows(self,n,a,b):
        # b is the second-form component along the same (unperturbed) material tangent a.
        Ca=np.einsum('ni,nij->nj',a,self.C);Cn=np.einsum('ni,nij->nj',n,self.C)
        d2=2*(a*self.grad).sum(1)[:,None]*a+np.einsum('ni,nij,nj->n',a,self.hessian,a)[:,None]*self.delta
        return 2*cross_covector(Ca,a),cross_covector(b[:,None]*Cn+d2,n)


def transform(F,T,n,N,centers,radius,controls):
    J=np.broadcast_to(np.eye(3),(len(F),3,3)).copy();Y=F.copy()
    primes=np.zeros((len(F),2,3,3))
    for center,p in zip(centers,controls):
        if not np.any(p):continue
        B=symmetric(p);ball=Ball(F,center,radius)
        y=ball.delta@B;Y+=ball.eta[:,None]*y
        J+=ball.C@B
        first=np.einsum('nia,na->ni',T,ball.grad)
        gradprime=T@ball.hessian
        primes+=(first[:,:,None,None]*B+gradprime[:,:,:,None]*y[:,None,None,:]
                 +ball.grad[:,None,:,None]*(T@B)[:,:,None,:])
    dual=np.linalg.inv(J).swapaxes(-1,-2)
    nr=np.einsum('na,nab->nb',n,dual);length=np.linalg.norm(nr,axis=1)
    nn=nr/length[:,None]
    first_normal=(N-np.einsum('na,niba->nib',nr,primes))@dual
    NN=(first_normal-np.einsum('nia,na->ni',first_normal,nn)[:,:,None]*nn[:,None,:])/length[:,None,None]
    return Y,T@J,nn,NN


class Responses:
    def __init__(self,F,T,n,N,centers,radius):
        self.T,self.n=T,n
        self.b=-T@N.swapaxes(1,2)
        self.b=.5*(self.b+self.b.swapaxes(1,2));self.g=T@T.swapaxes(1,2)
        self.area=np.sqrt(np.linalg.det(self.g));self.inv=np.linalg.inv(self.g)
        self.k=np.linalg.det(self.b)/self.area**2
        self.balls=[Ball(F,center,radius) for center in centers]

    def forms(self,w):
        a=np.einsum('ni,nia->na',w,self.T);b=np.einsum('ni,nij,nj->n',w,self.b,w)
        projected=[disk.shape_rows(self.n,a,b) for disk in self.balls]
        return np.concatenate([v[0] for v in projected],axis=1),np.concatenate([v[1] for v in projected],axis=1)

    def intrinsic(self,P,probes,powers=((1,2),(-1,2),(1,3))):
        m=len(self.area);eye=np.eye(2)
        q=[self.forms(np.broadcast_to(v,(m,2))) for v in (eye[0],eye[1],eye.sum(0))]
        def tensor(a,b,both):
            c=(both-a-b)/2
            return np.stack((np.stack((a,c),1),np.stack((c,b),1)),1)
        dg=tensor(q[0][0],q[1][0],q[2][0]);db=tensor(q[0][1],q[1][1],q[2][1])
        dlogA=.5*np.einsum('nij,nijk->nk',self.inv,dg)
        cof=self.b[:,::-1,::-1].copy();cof[:,0,1]*=-1;cof[:,1,0]*=-1
        dk=np.einsum('nij,nijk->nk',cof,db)/self.area[:,None]**2-2*self.k[:,None]*dlogA
        rows=[];values=[]
        for v in probes.T:
            alpha=(P.D@v[...,None])[...,0].reshape(m,2)
            flux=(self.inv@alpha[...,None])[...,0]
            norm=(flux*alpha).sum(1)
            derivative=norm[:,None]*dlogA-np.einsum('ni,nijk,nj->nk',flux,dg,flux)
            values.append(v@P.H@v);rows.append((self.area[:,None]*derivative).mean(0)/values[-1])
        rows.append((self.area[:,None]*dlogA).mean(0)/self.area.mean());values.append(self.area.mean())
        for sign,degree in powers:
            if degree==1 and np.any((self.k==0)&np.any(dk!=0,axis=1)):
                raise ArithmeticError('a first signed curvature power has no linear derivative on this quadrature rule')
            k=np.maximum(sign*self.k,0.)
            f=k**degree
            derivative=degree*sign*np.where(k>0.,k**(degree-1),0.)[:,None]*dk
            mass=(self.area*f).mean()
            if mass<=0:raise ArithmeticError('empty signed curvature region')
            rows.append((self.area[:,None]*(derivative+f[:,None]*dlogA)).mean(0)/mass)
            values.append(mass)
        return np.asarray(values),np.asarray(rows)
