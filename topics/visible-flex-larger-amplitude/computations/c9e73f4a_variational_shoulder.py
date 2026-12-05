"""Linearize the full two-ended physical development in spatial frames and exchange its worst actual principal Gram/curvature rows."""
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy import sparse
import osqp
from c9e73f4a_volterra_joint import Physical,theta,dot

class Variation:
    def __init__(self,f,z):
        self.f=f;self.m=m=f.m;self.o=o=f.build(z,False)
        s=self.s=m.s;r=self.r=m.r[:,None,None];q=f.q
        self.w=f.w;lo=.32*s[-1];hi=.72*s[-1];y=np.clip((s-lo)/(hi-lo),0,1)
        self.dw=f.ds[:,None,None];self.ddw=(60*y*(1-y)*(1-2*y)/(hi-lo)**2)[:,None,None]
        self.ol=o['OL'];self.orr=o['OR'];self.R=o['rot'];self.midx=o['mid'];self.q=q;w=self.w
        self.el=self.ol[...,0];self.er=o['ro'][...,0];self.nl=self.ol[...,2];self.nr=o['ro'][...,2];self.T=o['dt'];self.U=o['du']
        self.dx=o['ret']*(.25+s[-1]);self.X=o['xl']+w*self.dx;self.xr0=(o['xr']-o['xr'][self.midx,0])@self.R.T
        self.a=o['h'][:,:,None]/r;self.N=(1-w)*self.nl+w*self.nr
        self.P=self.a*self.N+2*self.dw*(self.er-self.el)+self.ddw*self.dx
        self.V=theta(self.T)/r
        l=f.Ls[2][None]+theta(theta(o['xl']-f.Ls0[None]));zR=(np.stack([z[5] for z in f.rc])+theta(theta(o['xr']-f.RX)))@self.R.T
        self.Z=((1-w)*l+w*zR)/r**2;self.K,self.D,_=f.real(o)
        E,F,G=o['E'],o['F'],o['G'];d=np.hypot(E-G,2*F);self.c=np.divide(E-G,d,out=np.ones_like(E),where=d>1e-12);self.sn=np.divide(2*F,d,out=np.zeros_like(E),where=d>1e-12)
        self.spec=np.stack([.5*(E+G+d),.5*(E+G-d)])
    def column(self,j,i):
        f=self.f;s=self.s;r=self.r;W=self.m.W[j][:,:,i];n=self.m.ks[j]
        a=W[0,:,None,None]*np.cos(n*self.q)[None,:,None]/r;b=W[1,:,None,None]*np.sin(n*self.q)[None,:,None]/r**2
        def shoot(O,rev):
            e=O[...,0];ang=cumulative_simpson(b*e-a*O[...,1],x=s,axis=0,initial=0)
            if rev:ang-=ang[-1].copy()
            de=np.cross(ang,e);dx=cumulative_simpson(de,x=s,axis=0,initial=0)
            if rev:dx-=dx[-1].copy()
            return ang,de,dx
        L,dl,xl=shoot(self.ol,False);R,dr,xr=shoot(self.orr,True);i=self.midx;A=L[i,0]-self.R@R[i,0]
        xr=(xr-xr[i,0])@self.R.T+xl[i,0]+np.cross(A,self.xr0)
        R=R@self.R.T+A;dr=np.cross(R,self.er);w=self.w;dxx=xr-xl;dx=xl+w*dxx;dT=(1-w)*dl+w*dr+self.dw*dxx;dU=theta(dx)/r
        dE=2*dot(dT,self.T);dF=dot(dT,self.U)+dot(self.T,dU);dG=2*dot(dU,self.U)
        md=dE+dG;df=self.c*(dE-dG)+2*self.sn*dF;dspec=np.stack([.5*(md+df),.5*(md-df)])
        dp=a*self.N+self.a*((1-w)*np.cross(L,self.nl)+w*np.cross(R,self.nr))+2*self.dw*(dr-dl)+self.ddw*dxx
        dV=theta(dT)/r;dZ=theta(theta(dx))/r**2;eps=2e-6
        T=self.T+eps*dT;U=self.U+eps*dU;normal=np.cross(T,U);d=dot(normal,normal);normal/=np.sqrt(d[...,None])
        P=dot(normal,self.P+eps*dp);Q=dot(normal,self.V+eps*dV);Z=dot(normal,self.Z+eps*dZ)
        mean=(dot(U,U)*P-2*dot(T,U)*Q+dot(T,T)*Z)/(2*d);K=abs(mean)+np.sqrt(np.maximum(0,mean**2-(P*Z-Q**2)/d))
        return dspec,(K-self.K)/eps,4*dot(self.X,dx)/np.maximum(self.D,1e-8)
def picks(a,num):
    if a.size<=num:return np.arange(a.size)
    q=np.unique(np.r_[np.argpartition(a.ravel(),-num)[-num:],np.arange(0,a.size,max(1,a.size//110))])
    return q
def solve(m,z,iters=3,nq=84,columns=90,checkpoint=None,seed=22026):
    f=Physical(m,nq);guard=Physical(m,max(145,nq+17));rng=np.random.default_rng(seed);history=[]
    def check(f,z):
        o=f.build(z,False);K,D,_=f.real(o);r=np.array([o['op'].max(),K.max()*D.max(),D.max(),np.mean(o['op']**2)**.5])
        if not np.all(np.isfinite(r)):raise ArithmeticError('nonfinite physical guard')
        return r
    for it in range(iters):
        print("variation-start",it,flush=True)
        v=Variation(f,z);q=nq;I=np.s_[:,:q];g0=v.spec[:,:,0:q];K=v.K[I];D=v.D[I];d0=D.max()
        ig=picks(abs(g0),740);ik=picks(K,380);id=picks(D,190);u0=g0.ravel()[ig];k0=K.ravel()[ik];d00=D.ravel()[id]
        # For multiple symmetry-equivalent maximum-diameter sites use their individual checked halfspaces.
        dim=m.length;block=[(n,j) for n,ww in enumerate(m.W) for j in range(ww.shape[-1])];order=np.arange(dim)
        if columns<dim:order=np.sort(rng.choice(dim,columns,replace=False))
        rows=[];topg=abs(g0).max();topk=K.max()
        for j,k in [block[i] for i in order]:
            dG,dK,dD=v.column(j,k);rows.append(np.r_[dG[:,:,:q].ravel()[ig],dK[I].ravel()[ik],dD[I].ravel()[id]])
        J=np.array(rows).T;Jg,Jk,Jd=np.split(J,[len(ig),len(ig)+len(ik)]);nc=len(order)
        A=np.vstack([np.c_[ Jg,-np.ones(len(ig)),np.zeros((len(ig),2))],np.c_[-Jg,-np.ones(len(ig)),np.zeros((len(ig),2))],np.c_[Jk,np.zeros(len(ik)),-np.ones(len(ik)),np.zeros(len(ik))],np.c_[Jd,np.zeros((len(id),2)),-np.ones(len(id))]])
        rhs=np.r_[-u0,u0,-k0,-d00];del v; old=check(guard,z);best=None
        print('model ready',it,old.tolist(),flush=True)
        for trust,weight,reg in [(.12,.04,.025),(.28,.075,.013),(.08,.12,.04),(.32,.025,.018)]:
            bounds=[(-trust,trust)]*nc+[(0,topg*1.005),(0,topk*1.001),(0,min(max(d0,m.body.mark/.201),m.body.mark/.2))]
            norm=.8/len(ig); HH=norm*(Jg.T@Jg)+reg*np.eye(nc);ff=norm*(Jg.T@u0)
            obj=np.r_[ff,1,weight*d0,weight*K.max()];P=sparse.block_diag((sparse.csc_matrix(HH),sparse.csc_matrix((3,3))),format='csc')
            C=sparse.vstack([sparse.csc_matrix(A),sparse.eye(nc+3)],format='csc');bounds=np.asarray(bounds);low=np.r_[np.full(len(rhs),-np.inf),bounds[:,0]];hi=np.r_[rhs,bounds[:,1]]
            qp=osqp.OSQP();qp.setup(P=P,q=obj,A=C,l=low,u=hi,verbose=False,polishing=False,max_iter=3000,eps_abs=8e-5,eps_rel=4e-5,adaptive_rho=True)
            lp=qp.solve();del qp
            if lp.x is None or lp.info.status_val not in (1,2,7) or not np.all(np.isfinite(lp.x)):continue
            dz=np.zeros_like(z);dz[order]=lp.x[:nc]
            for a in [1.,.45,.17,.055,.018]:
                new=z+a*dz;cur=check(f,new)
                if cur[0]>abs(g0).max()*1.002 or cur[1]>K.max()*d0+.001:continue
                act=check(guard,new)
                if act[0]>old[0] or act[1]>old[1] or act[2]>m.body.mark/.2:continue
                val=act[0]+.055*act[1]+.3*act[3]
                if best is None or val<best[0]:best=(val,new,act,trust,weight,a,int(lp.info.status_val))
        if best is None:history.append([old.tolist(),None]);continue
        z=best[1];history.append([old.tolist(),best[2].tolist(),list(best[3:])]);
        if checkpoint is not None:checkpoint(z,it,history)
        print('exchange',it,history[-1],flush=True)
    return z,history
