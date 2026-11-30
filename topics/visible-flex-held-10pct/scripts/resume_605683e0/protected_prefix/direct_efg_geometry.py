"""Direct E/F/G correction with the true two-sided curvature matrices.

The soft residual is the negative eigenvalue of K*g+II and K*g-II in
the fixed material orthonormal frame. The normal variation and all second
derivatives are differentiated; no frozen-normal or sampled-ODE surrogate
is used. All reported geometric checks remain numerical until certified.
"""
import argparse,sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator
import direct_efg as base

class CurvatureResidual(base.Residual):
    soft_curvature=3.1
    hard_curvature=3.22
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        q=self.q
        val=q.evaluate(self.s,self.ff.N,True,c=np.zeros_like(q.c))
        self.baseXss=val[2];self.baseXpp=val[4];self.baseXsp=val[5]
        self.B2=csr_matrix(q.basis(self.s,2)[:,q.free])
        e,ep,epp=q.prefix.chart(self.s);th=self.ff.psi
        rho=1-e[:,None]*np.cos(2*th)
        rp=2*e[:,None]*np.sin(2*th)
        us=-ep[:,None]*np.sin(2*th)/2
        uss=-epp[:,None]*np.sin(2*th)/2
        usp=-ep[:,None]*np.cos(2*th)
        self.ps=-us/rho
        self.pss=-(uss+2*usp*self.ps+rp*self.ps**2)/rho
        self.psu=-(usp+rp*self.ps)/rho**2
        self.puu=-rp/rho**3
        self.a=q.flow.profile(self.s)[0][:,None]
        self.rho=rho
        if np.max(abs(self.ps+self.v))>5e-13:raise ValueError("Different original material chart")
        self.C11=(np.ones_like(rho),2*self.ps,self.ps**2,self.pss)
        self.C12=(np.zeros_like(rho),1/(self.a*rho),self.ps/(self.a*rho),self.psu/self.a)
        self.C22=(np.zeros_like(rho),np.zeros_like(rho),1/(self.a*rho)**2,self.puu/self.a**2)
    def second(self,c):
        ss=self.baseXss+self.ff.eval(self.B2@c)
        sp=self.baseXsp+self.ff.eval(self.B1@c,1)
        pp=self.baseXpp+self.ff.eval(self.B0@c,2)
        p=self.baseXp+self.ff.eval(self.B0@c,1)
        return [sum(co[:,:,None]*v for co,v in zip(row,(ss,sp,pp,p)))
                for row in (self.C11,self.C12,self.C22)]
    def residual(self,c,cache=False):
        A,B=self.fields(c);sec=self.second(c)
        n=np.cross(B,A);area=np.linalg.norm(n,axis=2);n/=area[:,:,None]
        E=np.sum(A*A,axis=2);F=np.sum(A*B,axis=2);G=np.sum(B*B,axis=2)
        II=[np.sum(n*s,axis=2)for s in sec]
        out=[E-1,np.sqrt(2)*F,G-1];vectors=[]
        for sign in (-1,1):
            a=self.soft_curvature*E+sign*II[0]
            b=self.soft_curvature*F+sign*II[1]
            d=self.soft_curvature*G+sign*II[2]
            rad=np.sqrt((a-d)**2+4*b*b);value=(a+d-rad)/2
            safe=np.maximum(rad,1e-30)
            v0=.5*(1-(a-d)/safe);v1=.5*(1+(a-d)/safe);v01=-b/safe
            active=value<0
            vectors.append((sign,active,v0,v01,v1))
            out.append(np.minimum(value,0))
        r=np.stack(out,axis=-1)*self.weight[:,:,None]
        if cache:
            self.A,self.B,self.e,self.f,self.h=A,B,E-1,F,G-1
            self.normal,self.area,self.sec,self.II,self.eig=n,area,sec,II,vectors
            det=E*G-F*F
            tr=(II[0]*G+II[2]*E-2*II[1]*F)/det
            kd=(II[0]*II[2]-II[1]**2)/det
            self.curvature=(abs(tr)+np.sqrt(np.maximum(0,tr*tr-4*kd)))/2
        return r.ravel()
    def stats(self,c):
        result=super().stats(c)
        ix=np.unravel_index(np.argmax(self.curvature),self.curvature.shape)
        result.update(curvature=float(self.curvature.max()),curvature_radial=float(self.s[ix[0]]),
                      curvature_angle=float(self.ff.psi[ix[1]]))
        return result
    def admissible(self,c):
        self.residual(c,True)
        return bool(np.max(self.curvature)<=self.hard_curvature)
    def scale_columns(self):
        super().scale_columns()
        # Second-order scaling prevents mesh-dependent near-null wrinkles.
        # It is only a variable preconditioner, not a change of target g.
        extra=[]
        w=self.weight**2
        active=np.maximum(self.eig[0][1],self.eig[1][1])
        for axis,(p,dp)in enumerate(self.bases):
            ms=(self.ff.odd if axis<2 else np.r_[0,self.ff.even])
            pp=-ms[:,None]**2*p
            normal2=self.normal[:,:,axis]**2
            weight=w*(.002+active)*normal2
            d=(self.B2.power(2).T@(weight@(p*p).T)+
               2*self.B1.power(2).T@((weight/self.a**2)@(dp*dp).T)+
               self.B0.power(2).T@((weight/self.a**4)@(pp*pp).T))
            extra.append(d)
        self.scale=1/np.sqrt(1/self.scale**2+np.concatenate(extra,axis=1))
    def operator(self):
        A,B,n,area=self.A.copy(),self.B.copy(),self.normal.copy(),self.area.copy()
        sec=[s.copy()for s in self.sec];eig=self.eig
        sc=self.scale.copy();shape=self.q.c.shape
        def variations(d):
            c=d.reshape(shape)*sc
            p=self.ff.eval(self.B0@c,1)
            da=self.ff.eval(self.B1@c)-self.v[:,:,None]*p
            db=p/self.ar[:,:,None]
            dn0=np.cross(db,A)+np.cross(B,da)
            dn=(dn0-n*np.sum(n*dn0,axis=2)[:,:,None])/area[:,:,None]
            ss=self.ff.eval(self.B2@c);sp=self.ff.eval(self.B1@c,1);pp=self.ff.eval(self.B0@c,2)
            ds=[sum(co[:,:,None]*v for co,v in zip(row,(ss,sp,pp,p)))
                for row in (self.C11,self.C12,self.C22)]
            de=2*np.sum(A*da,axis=2)
            df=np.sum(B*da+A*db,axis=2)
            dg=2*np.sum(B*db,axis=2)
            di=[np.sum(dn*s+n*v,axis=2)for s,v in zip(sec,ds)]
            return de,df,dg,di
        def mv(d):
            de,df,dg,di=variations(d);out=[de,np.sqrt(2)*df,dg]
            for sign,active,v0,v01,v1 in eig:
                e=self.soft_curvature*(v0*de+2*v01*df+v1*dg)
                e+=sign*(v0*di[0]+2*v01*di[1]+v1*di[2])
                out.append(np.where(active,e,0))
            return (np.stack(out,axis=-1)*self.weight[:,:,None]).ravel()
        def rmv(y):
            y=y.reshape((*self.shape,5))*self.weight[:,:,None]
            ge=y[:,:,0].copy();gf=np.sqrt(2)*y[:,:,1];gg=y[:,:,2].copy()
            gi=[np.zeros(self.shape)for _ in range(3)]
            for j,(sign,active,v0,v01,v1)in enumerate(eig):
                v=y[:,:,j+3]*active
                ge+=self.soft_curvature*v*v0
                gf+=2*self.soft_curvature*v*v01
                gg+=self.soft_curvature*v*v1
                for dest,fac in zip(gi,(v0,2*v01,v1)):dest+=sign*v*fac
            ga=2*ge[:,:,None]*A+gf[:,:,None]*B
            gb=gf[:,:,None]*A+2*gg[:,:,None]*B
            gn=sum(v[:,:,None]*s for v,s in zip(gi,sec))
            gn=(gn-n*np.sum(n*gn,axis=2)[:,:,None])/area[:,:,None]
            ga+=np.cross(gn,B);gb+=np.cross(A,gn)
            gs=ga;gp=-self.v[:,:,None]*ga+gb/self.ar[:,:,None]
            ss=np.zeros_like(ga);sp=np.zeros_like(ga);pp=np.zeros_like(ga)
            for v,row in zip(gi,(self.C11,self.C12,self.C22)):
                for dest,co in zip((ss,sp,pp,gp),row):dest+=v[:,:,None]*co[:,:,None]*n
            coeff=(self.B1.T@self.ff.adjoint(gs)+self.B0.T@self.ff.adjoint(gp,1)+
                   self.B2.T@self.ff.adjoint(ss)+self.B1.T@self.ff.adjoint(sp,1)+
                   self.B0.T@self.ff.adjoint(pp,2))
            return (coeff*sc).ravel()
        return LinearOperator((int(np.prod(self.shape)*5),int(np.prod(shape))),
                              matvec=mv,rmatvec=rmv,dtype=float)

if __name__=="__main__":
    p=argparse.ArgumentParser(add_help=False)
    p.add_argument("--soft-curvature",type=float,default=3.1)
    p.add_argument("--hard-curvature",type=float,default=3.22)
    a,remaining=p.parse_known_args()
    CurvatureResidual.soft_curvature=a.soft_curvature
    CurvatureResidual.hard_curvature=a.hard_curvature
    base.Residual=CurvatureResidual
    sys.argv=[sys.argv[0],*remaining]
    base.main()
