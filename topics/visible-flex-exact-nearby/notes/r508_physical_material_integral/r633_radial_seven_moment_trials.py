"""Choose two local trial polynomials by reducing their original seven weak moments.

The Krylov steps and the score select binary64 polynomials. Only the subsequent
full matrix, physical-row and complement measurements certify those trials.
"""
import numpy as np
from r623_native_reference_material_defects import MASS, MODE, leg, ld, packed_phi
from r633_closed_scalar_response_posterior import weights
from r633_turn_radial_matrix import read, stress_columns, Series

D=np.longdouble
RAYS=np.array([[33/64,1],[1,-5/8]],dtype=D)


def project(p,T,gw,h):
    m=np.einsum('eqk,eq,eqm->km',T,gw/h,p)
    return p-np.einsum('eqk,km->eqm',T,(2*np.arange(6)+1)[:,None]*m)


class Local:
    def __init__(self,root,mesh,e,fft,native,gx):
        waves=[Series(root/'radial',j,mesh,e) for j in ('sn','ns')]
        parts=sorted({t for a in waves for edge in a.edges for t in edge})
        self.edges=list(zip(parts,parts[1:]))
        self.x,w,self.anti=gx
        self.fft=fft
        self.h=ld(parts[-1]-parts[0]);self.dx=np.array([ld(r-l) for l,r in self.edges])
        self.gw=self.dx[:,None]*w
        self.T=[];self.val=[];self.der=[];self.coeff=[];g=[];q=[];proposal=[]
        for l,r in self.edges:
            p,dp,t=packed_phi(parts[0],parts[-1],l,r,self.x)
            self.T.append(t);self.val.append(p);self.der.append(dp)
            v=[f.sample(l,r,self.x) for f in waves]
            if v[0][3]!=v[1][3]:raise ValueError('different native cell')
            coef,_=native.at(v[0][3],l,r);self.coeff.append(coef)
            for j,y in enumerate((g,q,proposal)):y.append(np.stack([k[j] for k in v],axis=-1))
        self.T,self.val,self.der=map(np.asarray,(self.T,self.val,self.der))
        self.raw=np.asarray(proposal)
        low=read(root,'south' if e==1216 else 'north',e,mesh)
        gl,ql=self.apply(np.einsum('eqs,smj->eqmj',self.der,low),
                         np.einsum('eqs,smj->eqmj',self.val,low))
        self.res=[]
        for k in range(4):
            self.res.append(self.dual(np.asarray(g)[:,:,:,k%2]-gl[:,:,:,k],np.asarray(q)[:,:,:,k%2]-ql[:,:,:,k]))
        self.res=np.stack(self.res,axis=-1)
        self.ww={}
        for key,j,v,wrow in weights(root,mesh):
            if key.startswith('4.79154e-10:'):
                if not np.all(v==RAYS[j]):raise ValueError('different low probes')
                wr,wa,wv=wrow[e]
                mg=np.einsum('eqi,eqj,eq->ij',self.val,self.val,self.gw)
                dg=np.einsum('eqi,eqj,eq->ij',self.der,self.der,self.gw)
                mats=MASS[:,None,None]*(wr*dg[None]+(wv+MODE**2*wa)[:,None,None]*mg[None])
                self.ww[j]=np.linalg.inv(np.asarray(mats,dtype=float)).astype(D)
        if set(self.ww)!={0,1}:raise ValueError('missing both complete original weights')

    def primitive(self,v):
        q=np.asarray(v,dtype=D)
        ends=np.einsum('eq,eqm->em',self.gw,q)
        prior=np.vstack((np.zeros_like(ends[:1]),np.cumsum(ends[:-1],axis=0)))
        return prior[:,None,:]+self.dx[:,None,None]*np.einsum('ab,ebm->eam',self.anti,q)

    def dual(self,g,q):
        return project((g-self.primitive(q))/MASS,self.T,self.gw,self.h)

    def apply(self,p,v):
        g=[];q=[]
        for k,c in enumerate(self.coeff):
            a,b=stress_columns(self.fft,c,p[k],v[k]);g.append(a);q.append(b)
        return np.asarray(g),np.asarray(q)

    def rows(self,z):
        g,q=self.apply(z[:,:,:,None],self.primitive(z)[:,:,:,None]);g=g[:,:,:,0];q=q[:,:,:,0]
        rows=np.einsum('eqs,eq,eqm->sm',self.der,self.gw,g)+np.einsum('eqs,eq,eqm->sm',self.val,self.gw,q)
        return rows,self.dual(g,q)

    def adjoint(self,t):
        p=np.einsum('eqs,sm->eqm',self.der,t);v=np.einsum('eqs,sm->eqm',self.val,t)
        g,q=self.apply(p[:,:,:,None],v[:,:,:,None]);return self.dual(g[:,:,:,0],q[:,:,:,0])

    def inner(self,a,b):return np.einsum('eq,m,eqm,eqm->',self.gw,MASS,a,b)

    def select(self,j):
        v=RAYS[j];z=project(self.raw@v,self.T,self.gw,self.h)
        target=[self.res[:,:,:,k:k+2]@v for k in (0,2)]
        W=lambda r:np.einsum('mab,bm->am',self.ww[j],r)
        best=None;trace=[]
        beta=D(18)*(1+1/D('.065'))/D('.0998')
        # CG on G*W^-1 G; every search direction is projected back into the
        # zero-node P5 complement. Score each iterate on the true signed
        # native model for BOTH old normal/transpose sources on this element.
        previous=None
        for it in range(13):
            row,Bz=self.rows(z);R=W(row)
            ordinary=max(D(0),np.sum(row*R))
            den=ordinary+beta*self.inner(Bz,Bz)
            inner=min(self.inner(f,Bz) for f in target)
            a=max(D(0),min(D(2),beta*inner/max(D('1e-80'),den)))
            score=ordinary*a*a+beta*max(self.inner(f-a*Bz,f-a*Bz) for f in target)
            trace.append([it,float(a),float(score),float(ordinary),float(self.inner(z,z))])
            if best is None or score<best[0]:best=(score,a*z.copy())
            direction=self.adjoint(R);gamma=self.inner(direction,direction)
            if gamma<D('1e-50') or it==12:break
            if previous is None:p=direction
            else:p=direction+(gamma/previous)*p
            rowp,_=self.rows(p);pG=np.sum(rowp*W(rowp))
            if not pG>D('1e-55'):break
            alpha=gamma/pG
            if not np.isfinite(alpha):break
            z=z-alpha*p
            previous=gamma
        return best[1],trace


    def bubble_check(self):
        # Candidate choice only. The field is identically zero at both nodes
        # and its five remaining coefficients use the original Legendre shapes.
        # Keep its phase/control signed P6 rows separate from a pure Z field.
        def A(coeff):
            p=np.einsum('eqs,sm->eqm',self.der[:,:,2:],coeff)
            z=np.einsum('eqs,sm->eqm',self.val[:,:,2:],coeff)
            g,q=self.apply(p[:,:,:,None],z[:,:,:,None]);g,q=g[:,:,:,0],q[:,:,:,0]
            return (np.einsum('eqs,eq,eqm->sm',self.der,self.gw,g)+
                    np.einsum('eqs,eq,eqm->sm',self.val,self.gw,q)),self.dual(g,q),p,z
        waves=[];info=[]
        for j,v in enumerate(RAYS):
            deriv=project(self.raw@v,self.T,self.gw,self.h)
            row,Bz=self.rows(deriv)
            # A positive diagonal preconditioner; final true rows are
            # re-integrated. The sign of the coefficient is inherited from A.
            diagonal=np.arange(3,12,2)[:,None]*self.h/(4*MASS[None,:])
            b=np.zeros((5,355),dtype=D);r=-row[2:].copy()
            y=diagonal*r;u=y.copy();gamma=np.sum(r*y)
            trace=[]
            for k in range(17):
                ar,az,_,_=A(b);rr=row+ar
                norm2=np.einsum('im,mij,jm->',rr,self.ww[j],rr)
                dz=[self.res[:,:,:,n:n+2]@v-Bz-az for n in (0,2)]
                trace.append([k,float(np.sqrt(max(D(0),norm2))),float(np.linalg.norm(rr[2:])),
                              *[float(np.sqrt(max(D(0),self.inner(x,x)))) for x in dz]])
                if k==16 or gamma<D('1e-75'):break
                p=A(u)[0][2:]
                den=np.sum(u*p)
                if den<=0:break
                alpha=gamma/den;b+=alpha*u;r-=alpha*p
                y=diagonal*r;new=np.sum(r*y);u=y+(new/gamma)*u;gamma=new
            waves.append(b);info.append(trace)
        return np.stack(waves,axis=-1)@np.linalg.inv(np.asarray(RAYS.T,dtype=float)).astype(D),info

    def build(self):
        signed=[];records=[]
        for j in range(2):
            z,history=self.select(j)
            signed.append(z);records.append(history)
        # The ray matrix has exact dyadic entries. The binary conversion only
        # selects the final two candidates, defined by the following literal
        # degree-11 coefficients and their exact whole-element P5 subtraction.
        rays=np.stack(signed,axis=-1)
        basis=rays@np.linalg.inv(np.asarray(RAYS.T,dtype=float)).astype(D)
        P=leg(2*self.x-1,11)
        gw=self.gw/self.dx[:,None]
        pol=np.einsum('qk,eq,eqmc->ekmc',P,gw,basis)*(2*np.arange(12)+1)[None,:,None,None]
        pol=np.asarray(pol,dtype=float)
        if not np.isfinite(pol).all():raise ValueError('nonfinite selected trial')
        literal=np.einsum('qk,ekmc->eqmc',P,pol.astype(D))
        coeff=np.einsum('eqk,eq,eqmc->kmc',self.T,self.gw/self.h,literal)
        self.common=coeff*(2*np.arange(6)+1)[:,None,None]
        scale=np.sqrt(np.sum(MASS[None,:,None]*np.sum(abs(pol.astype(D)),axis=1)**2,axis=1)).max(axis=0)
        cs=np.sqrt(np.sum(MASS[:,None]*np.sum(abs(self.common),axis=0)**2,axis=0))
        self.fee=D('3e-9')*(scale+cs)+D('1e-70')
        self.pol=pol;self.records=records
        return self

    def derivatives(self,k,t):
        return (
            np.einsum('qi,imc->qmc',leg(2*self.x-1,11),self.pol[k].astype(D))-
            np.einsum('qi,imc->qmc',t,self.common))
