"""Fit the three independent components of one periodic positive metric to every phase of the repaired torus, constraining its actual curvature, area and periods."""
from pathlib import Path
import numpy as np
from scipy.sparse import hstack,vstack,csr_matrix
from scipy.optimize import linprog
from geometry import Basis
from canonical_joint_normal import at_coeff,material,report
from repair_terminal_focal import Repair,bump,time_weight
from exact_periods import Periods


def pack(x):return np.stack((x[...,0,0],x[...,0,1],x[...,1,1]),axis=-1)
def mat(x):return x[...,[0,1,1,2]].reshape(*x.shape[:-1],2,2)
def prod(a,b):return np.stack((a[:,0]*b[:,0],a[:,0]*b[:,1]+a[:,1]*b[:,0],a[:,1]*b[:,1]),axis=1)


class Jet:
    def __init__(self,fit,z,shape):
        self.fit=fit;bs=Basis(z,*shape,2).b
        k,cc=fit.k,fit.cc;l=np.pi*2;arg=l*z@k.T;cs=np.cos(arg);sn=np.sin(arg);a,b=np.split(cc,2)
        v=cs*a+sn*b;dv=l*(-sn*a+cs*b)
        u=v.sum(axis=1);ux,uy=(dv@k).T
        h=np.c_[k[:,0]**2,k[:,0]*k[:,1],k[:,1]**2];uxx,uxy,uyy=(-l*l*v@h).T
        f=fit.A*np.exp(u)/fit.Z
        v0,vx,vy,vxx,vxy,vyy=bs
        def d(B,v):return B.multiply(v[:,None]).tocsr()
        self.B=[d(v0,f),d(vx,f)+d(v0,f*ux),d(vy,f)+d(v0,f*uy),
          d(vxx,f)+d(vx,2*f*ux)+d(v0,f*(uxx+ux*ux)),
          d(vxy,f)+d(vx,f*uy)+d(vy,f*ux)+d(v0,f*(uxy+ux*uy)),
          d(vyy,f)+d(vy,2*f*uy)+d(v0,f*(uyy+uy*uy))]
        self.base=np.stack([f,f*ux,f*uy,f*(uxx+ux*ux),f*(uxy+ux*uy),f*(uyy+uy*uy)],axis=1)[:,:,None]*pack(fit.S@fit.S)[None,None,:]

    def value(self,c):
        return self.base+np.stack([B@c@self.fit.C for B in self.B],axis=1)

    def row(self,loads,idx):
        blocks=[]
        for j in range(3):
            out=None
            for slot in range(len(self.B)):
                if not np.any(loads[:,slot]):continue
                r=self.B[slot][idx].multiply((loads[:,slot]@self.fit.C[j])[:,None]).tocsr()
                out=r if out is None else out+r
            if out is None:out=csr_matrix((len(idx),self.B[0].shape[1]))
            blocks.append(out)
        return hstack(blocks,format='csr')

    def curvature(self,c,idx=None):
        z=self.value(c)
        if idx is not None:z=z[idx]
        g,x,y,xx,xy,yy=z.transpose(1,0,2);G=mat(g);I=np.linalg.inv(G);den=np.linalg.det(G)
        p=np.c_[.5*x[:,0],x[:,1]-.5*y[:,0]]
        q=np.c_[.5*y[:,0],.5*x[:,2]]
        v=np.c_[y[:,1]-.5*x[:,2],.5*y[:,2]]
        mv=lambda w:np.einsum('pij,pj->pi',I,w)
        aa,bb,cc=mv(p),mv(q),mv(v)
        R=xy[:,1]-.5*(yy[:,0]+xx[:,2])+np.sum(q*bb-p*cc,axis=1)
        K=R/den;sign=self.fit.r**2
        if idx is None:return sign*K
        L=np.zeros_like(z);L[:,0]=prod(aa,cc)-prod(bb,bb)-R[:,None]*np.c_[I[:,0,0],2*I[:,0,1],I[:,1,1]]
        L[:,1]=np.c_[-.5*cc[:,0],-cc[:,1],bb[:,1]+.5*aa[:,0]]
        L[:,2]=np.c_[bb[:,0]+.5*cc[:,1],-aa[:,0],-.5*aa[:,1]]
        L[:,3,2]=-.5;L[:,4,1]=1;L[:,5,0]=-.5
        return sign*K,self.row(L*(sign/den)[:,None,None],idx)

    def invariants(self,c,shape,jac=False):
        g=self.value(c)[:,0];G=mat(g);I=np.linalg.inv(G);rho=np.sqrt(np.linalg.det(G))
        T=np.pad(np.linalg.cholesky(G),((0,0),(0,0),(0,1)))
        op=Periods(T.reshape(*shape,2,3));value=np.r_[op.H[0],np.log(rho.mean())]
        if not jac:return value
        V=op.D.reshape(-1,2,2);A=np.einsum('pij,pjk->pik',I,V)
        H=[]
        for j in range(3):
            if j==2:Q=.5*rho[:,None]*pack(I)/rho.mean()
            else:
                dot=np.sum(V[:,:,0]*A[:,:,j],axis=1)
                Q=rho[:,None]*(.5*dot[:,None]*np.c_[I[:,0,0],2*I[:,0,1],I[:,1,1]]-.5*(prod(A[:,:,0],A[:,:,j])+prod(A[:,:,j],A[:,:,0])))
            if j==2:Q[:,1]*=2.
            H.append(np.concatenate([(self.B[0].T@(Q@r))/len(Q) for r in self.fit.C]))
        return value,np.array(H)


class Fit:
    def __init__(self,p):
        self.world=Repair(p);w=self.world;self.k=w.f.k;self.cc=w.f.c;self.A=w.f.A;self.Z=.5*sum(w.f.Z);self.r=w.r
        ev,U=np.linalg.eigh(np.linalg.inv(w.f.H));self.S=(U*np.sqrt(ev))@U.T
        self.C=np.array([pack(self.S@m@self.S) for m in (np.array([[1.,0.],[0.,0.]]),
                        np.array([[0.,1.],[1.,0.]]),np.array([[0.,0.],[0.,1.]]))])
        self.shape=(9,11);self.n=99;self.I=np.array([1.,0.,1.])
        fine=(101,109);zf=material(fine,.273);self.fine=Jet(self,zf,self.shape)
        self.hs=(49,57);self.hm=Jet(self,material(self.hs,.141),self.shape)
        self.ref=self.hm.invariants(np.zeros((self.n,3)),self.hs)
        data=np.load(p/'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz')
        patch=np.load(p/'physical-terminal-focal-patch-for-the-eight-step-torus.npz')
        coeff=patch['coefficients'][:,None]*patch['normals'];self.t=data['times']
        z=data['site'];V=bump(z,patch['centers'],patch['widths']);delta=np.einsum('psn,nd->psd',V,coeff,optimize=True)
        raw=data['jets'];space=Basis(z,*w.f.P.shape[1:3],1);mb=Basis(z,*w.ctr_shape,1)
        A=[];B=[]
        for i,t in enumerate(self.t):
            T=raw[i,:,1:3]+space.jets(at_coeff(t,w.f.t,w.f.P))[:,1:]+time_weight(t)*delta[:,1:3]
            x=t*len(w.chart);j=min(int(x),len(w.chart)-1);h=x-j;h=h*h*(3-2*h)
            q=mb.jets((1-h)*w.chart[j]+h*w.chart[(j+1)%len(w.chart)]);Y=z+q[:,0];J=np.eye(2)+q[:,1:3].transpose(0,2,1)
            TY=np.linalg.solve(J.transpose(0,2,1),T)
            ph=2*np.pi*Y@self.k.T;f=self.A*np.exp(np.c_[np.cos(ph),np.sin(ph)]@self.cc)/self.Z
            O=np.linalg.solve(self.S.T,np.broadcast_to(np.eye(2),(len(Y),2,2)))@TY
            A.append(O@O.transpose(0,2,1)/f[:,None,None]);B.append(Basis(Y,*self.shape,0).b[0])
        self.Amom=np.concatenate(A);self.B=vstack(B,format='csr');self.ns=len(z)
        self.fd=None

    def spectrum(self,c,need=False):
        T=mat(self.I+self.B@c);Q=np.linalg.inv(np.linalg.cholesky(T))
        val,V=np.linalg.eigh(Q@self.Amom@Q.transpose(0,2,1));e=val-1.
        if not need:return float(np.max(abs(e)))
        M=[];rhs=[]
        for sign,col in ((-1.,0),(1.,1)):
            dev=sign*e[:,col];vv=dev.reshape(len(self.t),self.ns)
            ids=np.argpartition(vv,-18,axis=1)[:,-18:]+np.arange(len(self.t))[:,None]*self.ns
            ids=np.unique(np.r_[ids.ravel(),np.argpartition(dev,-700)[-700:]])
            w=np.einsum('pji,pj->pi',Q[ids],V[ids,:,col]);upper=val[ids,col]
            R=hstack([self.B[ids].multiply((-sign*upper*d)[:,None]) for d in [w[:,0]**2,2*w.prod(axis=1),w[:,1]**2]],format='csr')
            M.append(hstack((R,csr_matrix(-np.ones((len(ids),1)))),format='csr'));rhs.extend(-dev[ids])
        return float(np.max(abs(e))),M,rhs

    def solve(self,out):
        c=np.zeros((self.n,3));hist=[];radius=.045
        # Exact positivity will also follow from componentwise control bounds.
        for it in range(12):
            old,M,b=self.spectrum(c,True);K=self.fine.curvature(c)
            ids=np.unique(np.r_[np.argpartition(abs(K),-500)[-500:],np.arange(0,len(K),79)])
            kk,J=self.fine.curvature(c,ids);v,JH=self.hm.invariants(c,self.hs,True)
            if it==0:
                probe=np.sin(np.arange(self.n*3)*1.761).reshape(3,self.n).T*.014;h=2.e-5
                mc=(self.fine.curvature(c+h*probe)[ids]-self.fine.curvature(c-h*probe)[ids])/(2*h)
                mh=(self.hm.invariants(c+h*probe,self.hs)-self.hm.invariants(c-h*probe,self.hs))/(2*h)
                self.fd=[float(np.max(abs(mc-J@probe.T.ravel()))),float(np.max(abs(mh-JH@probe.T.ravel())))]
                if max(self.fd)>1e-6:raise ArithmeticError(('complete tensor curvature or period derivative',self.fd))
            RK=J.multiply(np.sign(kk)[:,None]);Z=csr_matrix((len(kk),1));M.append(hstack((RK,Z),format='csr'));b.extend(.965-abs(kk))
            for sign in (-1,1):
                M.append(hstack((csr_matrix(sign*JH),csr_matrix((3,1))),format='csr'));b.extend(8e-7-sign*(v-self.ref))
            bounds=[(max(-radius,-.26-q),min(radius,.26-q)) for q in c.T.ravel()]+[(0.,1.)]
            op=linprog(np.r_[np.zeros(self.n*3),1.],A_ub=vstack(M),b_ub=b,bounds=bounds,method='highs-ipm',options=dict(time_limit=160.))
            if not op.success:hist.append(dict(it=it,reason=op.message));break
            d=op.x[:-1].reshape(3,self.n).T;best=None
            for step in (1.,.5,.25,.125,.0625,.03125,.015625):
                cc=c+step*d;kmax=float(np.max(abs(self.fine.curvature(cc))))
                hv=self.hm.invariants(cc,self.hs);err=float(np.max(abs(hv-self.ref)))
                if kmax>.973 or err>max(1.6e-5,1.02*float(np.max(abs(v-self.ref)))):continue
                ev=self.spectrum(cc)
                if ev<old-1e-6 and (best is None or ev<best[0]):best=ev,step,kmax,err,cc
            if best is None:
                radius*=.48;hist.append(dict(it=it,accepted=False,current=old));continue
            e,step,kmax,herr,c=best;lower=min(1+c[:,0].min()-max(abs(c[:,1])),1+c[:,2].min()-max(abs(c[:,1])))
            if lower<.47999:raise ArithmeticError('positive convex hull')
            hist.append(dict(it=it,step=step,spectrum=e,curvature=kmax,invariant_error=herr,control_lower=float(lower)))
            np.savez_compressed(out/'full-three-component-positive-comparison-tensor-on-the-corrected-eight-step-torus.npz',
                deviation=c,control_shape=self.shape,S=self.S,area=self.A,H=self.world.f.H,frequencies=self.k,logdensity=self.cc)
            print('full common tensor on the actually corrected physical torus',hist[-1],flush=True)
        return dict(times=len(self.t),sites=self.ns,initial_target=self.spectrum(np.zeros_like(c)),final_target=self.spectrum(c),
            curvature_fd=self.fd,reference_invariants=self.ref.tolist(),final_invariants=self.hm.invariants(c,self.hs).tolist(),events=hist)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);f=Fit(p);r=f.solve(out)
    report(out,'complete-positive-quintic-three-component-torus-metric-with-intrinsic-curvature-and-period-rows.json',r)
    print('actual corrected torus at one complete smooth shared tensor',r,flush=True)


if __name__=='__main__':main()
