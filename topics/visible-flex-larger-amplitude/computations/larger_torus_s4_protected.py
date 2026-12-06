"""Geometry constrained version of the closed Cartesian S4 inverse search."""
from __future__ import annotations
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,json,argparse
from scipy.optimize import least_squares
from larger_torus_s4_circle import S4Torus

class Protected(S4Torus):
    Cbound=3.6
    ball=1.375
    offset=.275
    geometry_weight=30
    mark_floor=.6
    def initial(self,clock='bishop'):
        return super().initial(clock)
    def markrows(self):
        r=np.zeros(len(self.modes))
        for i,(c,n,j) in enumerate(self.modes):
            if c==0:
                sf=np.sin(n*np.pi/2) if j%2 else np.cos(n*np.pi/2)
                r[i]=sf*(1-(-1)**j)
        return r,self.gauge[2],self.gauge[3]
    def geometry(self,x,jac=False):
        P=self.B@x;S,Q,gram=self.parts(x);E,F,G=gram
        V=np.cross(S.T,Q.T).T;area=np.linalg.norm(V,axis=0);nu=-V/np.maximum(area,1e-30)
        SS=self.Bss@x;SQ=self.Bsq@x;QQ=self.Bqq@x
        L=np.sum(nu*SS,axis=0);M=np.sum(nu*SQ,axis=0);N=np.sum(nu*QQ,axis=0)
        dnu=None
        if jac:
            dV=(np.cross(self.Bs.transpose(1,2,0),Q.T[:,None,:])+np.cross(S.T[:,None,:],self.Bq.transpose(1,2,0))).transpose(2,0,1)
            nu_dV=np.einsum('cp,cpj->pj',nu,dV)
            dnu=-(dV-nu[:,:,None]*nu_dV[None,:,:])/np.maximum(area,1e-30)[None,:,None]
            dE=2*np.einsum('cp,cpj->pj',S,self.Bs);dF=np.einsum('cp,cpj->pj',S,self.Bq)+np.einsum('cp,cpj->pj',Q,self.Bs);dG=2*np.einsum('cp,cpj->pj',Q,self.Bq)
            dL=np.einsum('cp,cpj->pj',SS,dnu)+np.einsum('cp,cpj->pj',nu,self.Bss)
            dM=np.einsum('cp,cpj->pj',SQ,dnu)+np.einsum('cp,cpj->pj',nu,self.Bsq)
            dN=np.einsum('cp,cpj->pj',QQ,dnu)+np.einsum('cp,cpj->pj',nu,self.Bqq)
        values=[];ders=[]
        def penalty(v,dv=None):
            values.append(self.geometry_weight*np.maximum(v,0))
            if jac:ders.append(self.geometry_weight*np.where((v>0)[:,None],dv,0))
        for pm in [-1,1]:
            A=(self.Cbound*E+pm*L)/self.scaleE;B=(self.Cbound*F+pm*M)/self.scaleF;C=(self.Cbound*G+pm*N)/self.scaleG
            diff=(A-C)/2;hyp=np.sqrt(diff*diff+B*B+1e-20);low=(A+C)/2-hyp
            dl=None
            if jac:
                dA=(self.Cbound*dE+pm*dL)/self.scaleE;dB=(self.Cbound*dF+pm*dM)/self.scaleF[:,None];dC=(self.Cbound*dG+pm*dN)/self.scaleG[:,None]
                dl=((dA+dC)/2-(diff[:,None]*(dA-dC)/2+B[:,None]*dB)/hyp[:,None])/(-self.Cbound)
            penalty(-low/self.Cbound,dl)
        penalty((.12-area)/.12,nu_dV/.12 if jac else None)
        pr=np.sum(P*P,axis=0);dp=2*np.einsum('cp,cpj->pj',P,self.B) if jac else None
        penalty(pr/self.ball**2-1,dp/self.ball**2 if jac else None)
        for d in [-self.offset,self.offset]:
            Y=P+d*nu;p=np.hypot(Y[0],Y[1]);p=np.maximum(p,1e-20)
            er=np.array([Y[0]/p,Y[1]/p,0*p]);co=(Y[0]*Y[0]-Y[1]*Y[1])/(p*p)
            ray=(p-1)*er;ray[2]=Y[2]-self.H*co
            support=np.sum(nu*ray,axis=0);dSupport=dP=None
            if jac:
                dY=self.B+d*dnu;dP=np.einsum('cp,cpj->pj',er,dY);dEr=(dY-er[:,:,None]*dP[None,:,:])/p[None,:,None];dEr[2]=0
                dCo=(2*Y[0,:,None]*dY[0]-2*Y[1,:,None]*dY[1]-2*co[:,None]*p[:,None]*dP)/(p*p)[:,None]
                dRay=er[:,:,None]*dP[None,:,:]+(p-1)[None,:,None]*dEr;dRay[2]=dY[2]-self.H*dCo
                dSupport=np.einsum('cp,cpj->pj',ray,dnu)+np.einsum('cp,cpj->pj',nu,dRay)
            penalty((.002-support)/.03,-dSupport/.03 if jac else None)
            penalty((.2-p)/.2,-dP/.2 if jac else None)
        r,zp,zm=self.markrows();rv=r@x
        for zz in [zp,zm]:
            z=zz@x;v=np.array([1-(rv*rv+z*z)/(self.mark_floor**2)])
            dv=(-2*(rv*r+z*zz)/(self.mark_floor**2))[None,:] if jac else None
            penalty(v,dv)
        return np.concatenate(ders if jac else values)
    def residual(self,x,gap,anchor,lam):
        z=super().residual(x,gap,anchor,0)
        return np.r_[z[:3*self.size],20*(self.gauge[0]@x-1),lam*self.reg*(x-anchor),self.geometry(x)]
    def jac(self,x,gap,anchor,lam):
        z=super().jac(x,gap,anchor,0)
        return np.r_[z[:3*self.size],20*self.gauge[:1],np.diag(lam*self.reg),self.geometry(x,True)]
    def assess(self,x):
        z=super().assess(x);r,zp,zm=self.markrows();d=np.sqrt((r@x)**2+min((zp@x)**2,(zm@x)**2))
        z['fourOrbitLower']=float(d);z['fourOrbitRatio']=float(d/z['centeredD'])
        return z

def main():
    p=argparse.ArgumentParser();p.add_argument('--ns',type=int,default=5);p.add_argument('--nq',type=int,default=5);p.add_argument('--height',type=float,default=.3);p.add_argument('--minor',type=float,default=.3);p.add_argument('--mark-floor',type=float,default=.6);p.add_argument('--oversample',type=int,default=2);p.add_argument('--max',type=int,default=300);p.add_argument('--regularization',type=float,default=.003);p.add_argument('--geometry-weight',type=float,default=30);p.add_argument('--load');p.add_argument('--out',required=True);p.add_argument('--check-jac',action='store_true');a=p.parse_args()
    m=Protected(a.ns,a.nq,a.oversample,a=a.minor,H=a.height);m.geometry_weight=a.geometry_weight;m.mark_floor=a.mark_floor;x=m.initial()
    if a.load:
        old=np.load(a.load)
        for mode,value in zip(old['modes'],old['x']):
            key=tuple(mode)
            if key in m.index:x[m.index[key]]=value
    anchor=x.copy()
    if a.check_jac:
        x+=np.random.default_rng(71).normal(size=len(x))*.0004
        j=m.jac(x,0,anchor,a.regularization);v=np.random.default_rng(9).normal(size=len(x));h=1e-7
        fd=(m.residual(x+h*v,0,anchor,a.regularization)-m.residual(x-h*v,0,anchor,a.regularization))/(2*h)
        print(json.dumps({'jacobianAbsoluteError':float(np.max(np.abs(fd-j@v))),'jacobianRelativeError':float(np.linalg.norm(fd-j@v)/np.linalg.norm(fd))}),flush=True)
        return
    print(json.dumps({'initial':m.assess(x)}),flush=True);it=0
    def callback(intermediate_result):
        nonlocal it;it+=1
        if it%20==0:
            np.savez(a.out,x=intermediate_result.x,modes=m.modes,ns=a.ns,nq=a.nq,H=a.height,minor=a.minor)
            print(json.dumps({'iteration':it,'cost':float(intermediate_result.cost),'geometryPenalty':float(np.max(m.geometry(intermediate_result.x)))}),flush=True)
    r=least_squares(m.residual,x,jac=m.jac,args=(0,anchor,a.regularization),ftol=1e-12,xtol=1e-12,gtol=1e-10,max_nfev=a.max,callback=callback)
    np.savez(a.out,x=r.x,modes=m.modes,ns=a.ns,nq=a.nq,H=a.height)
    fine=Protected(a.ns,a.nq,max(4,a.oversample+1),a=a.minor,H=a.height);fine.mark_floor=a.mark_floor
    print(json.dumps({'cost':float(r.cost),'evaluations':r.nfev,'optimality':float(r.optimality),'geometryPenalty':float(np.max(m.geometry(r.x))),'grid':m.assess(r.x),'fine':fine.assess(r.x)}),flush=True)
if __name__=='__main__':main()
