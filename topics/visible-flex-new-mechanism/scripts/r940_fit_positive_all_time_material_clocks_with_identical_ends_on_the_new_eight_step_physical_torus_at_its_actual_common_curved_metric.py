"""Fit actual all-phase pullbacks of a single curved tensor on the genuinely changed eight-step torus while preserving every endpoint displacement witness."""
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,block_diag,eye,hstack,vstack
from scipy.optimize import linprog
from geometry import Basis
from canonical_joint_normal import at_coeff,report
from entire_intrinsic_density import FourierTorus


def rational_lipschitz(c):
    p=np.empty(c.shape,dtype=object)
    for i in np.ndindex(c.shape):p[i]=Fraction.from_float(float(c[i]))
    l=Fraction(0)
    for row in p:
        bounds=[]
        for j in (0,1):
            v=abs(row-np.roll(row,1,axis=j)).sum(axis=2)
            bounds.append(row.shape[j]*v.max())
        l=max(l,sum(bounds))
    return l


class Atlas:
    def __init__(self,p):
        b=np.load(p/'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz')
        w=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
        self.z=b['site'];self.t=b['times'];self.H=w['H'];self.A=float(w['area']);self.invH=np.linalg.inv(self.H)
        self.k=w['frequencies'];self.cc,self.ss=np.split(w['coefficients'],2)
        m=FourierTorus(self.k,self.cc,self.ss,self.H[0],self.A);Z=m.normalizer();self.Z=.5*sum(Z)
        self.nx,self.ny=7,9;self.n=self.nx*self.ny;self.nb=8
        bs=Basis(self.z,*tuple(w['shape']),2)
        self.bs=np.array([a.toarray() for a in Basis(self.z,self.nx,self.ny,1).b])
        self.G=[]
        self.cells=[];self.weights=[]
        for i,t in enumerate(self.t):
            P=at_coeff(t,w['knots'],w['physical'])
            W=b['jets'][i] if i==0 else None
            if i==0:self.raw=b['jets']
            T=self.raw[i,:,1:3]+bs.jets(P)[:,1:3];self.G.append(T@T.swapaxes(1,2))
            x=t*self.nb;j=min(int(x),self.nb-1);a=x-j;a=a*a*(3-2*a)
            self.cells.append((j,(j+1)%self.nb));self.weights.append((1-a,a))
        self.G=np.array(self.G)
        del self.raw

    def price(self,c,rows=False):
        vals=[];active=[];rr=[];bb=[];det=1e9
        for i,g in enumerate(self.G):
            j,k=self.cells[i];a,b=self.weights[i]
            ctrl=a*c[j]+b*c[k]
            v=np.einsum('asp,pd->sad',self.bs,ctrl.reshape(self.n,2),optimize=True)
            z=self.z+v[:,0];J=np.eye(2)+v[:,1:].transpose(0,2,1);det=min(det,float(np.min(np.linalg.det(J))))
            phase=2*np.pi*z@self.k.T;co,si=np.cos(phase),np.sin(phase)
            density=self.A*np.exp(co@self.cc+si@self.ss)/self.Z
            S=density[:,None,None]*(J.transpose(0,2,1)@self.invH@J)
            Q=np.linalg.inv(np.linalg.cholesky(S));lam,basis=np.linalg.eigh(Q@g@Q.transpose(0,2,1))
            err=lam-1
            h,l=np.unravel_index(np.argmax(abs(err)),err.shape);vals.append(float(abs(err[h,l])));active.append([i,int(h),int(l)])
            if not rows:continue
            grad=2*np.pi*(-si*self.cc+co*self.ss)@self.k
            for sgn,col in [(-1.,0),(1.,1)]:
                dev=sgn*err[:,col]
                ids=np.unique(np.r_[np.argpartition(dev,-22)[-22:],int(np.argmax(dev))])
                vec=np.einsum('pji,pj->pi',Q[ids],basis[ids,:,col]);qvec=np.einsum('pda,pa->pd',J[ids],vec)
                dg=np.einsum('pa,apn->pn',vec,self.bs[1:3,ids])
                cov=self.bs[0,ids,:,None]*grad[ids,None,:]+2*(self.invH@qvec.T).T[:,None,:]*density[ids,None,None]*dg[:,:,None]
                cov*=(-sgn*lam[ids,col])[:,None,None]
                rr.append((i,cov.reshape(len(ids),-1)));bb.extend(-dev[ids])
        if rows:return max(vals),det,active,rr,np.asarray(bb)
        return max(vals),det,active

    def step(self,c,trust):
        e,det,active,rows,rhs=self.price(c,True)
        b=np.zeros((len(rhs),self.nb,2*self.n));p=0
        for i,row in rows:
            n=len(row)
            for cell,wt in zip(self.cells[i],self.weights[i]):b[p:p+n,cell]+=wt*row
            p+=n
        spans=[]
        for j in range(self.nb):
            B=b[:,j];sel=np.flatnonzero(np.max(abs(B),axis=1)>1.e-12)
            ids=sel[np.argsort(rhs[sel])[:420]]
            d=B[ids];d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1.e-12)
            V=np.linalg.svd(d,full_matrices=False)[2][:20]
            V/=np.maximum(abs(V).max(axis=1,keepdims=True),1.e-15)
            spans.append(csr_matrix(.0025*V.T))
        A=block_diag(spans,format='csr');M=csr_matrix(b.reshape(len(rhs),-1))@A;nc=A.shape[1]
        one=csr_matrix(-np.ones((len(rhs),1)));zero=csr_matrix((A.shape[0],1))
        cons=vstack([hstack([M,one]),hstack([A,zero]),hstack([-A,zero])],format='csr')
        op=linprog(np.r_[np.zeros(nc),1.],A_ub=cons,b_ub=np.r_[rhs,np.full(2*A.shape[0],trust)],
            bounds=[(-3.,3.)]*nc+[(0.,1.)],method='highs-ipm',options=dict(time_limit=100.))
        if not op.success:return None,dict(solver=op.message,current=e)
        return (A@op.x[:-1]).reshape(c.shape),dict(current=e,linear=float(op.x[-1]),rows=len(rhs))

    def solve(self,out):
        c=np.zeros((self.nb,self.nx,self.ny,2));hist=[];trust=.009
        for it in range(13):
            step,info=self.step(c,trust)
            if step is None:
                hist.append(info);break
            best=None
            for h in (1.,.5,.25,.125,.0625,.03125):
                cc=c+h*step
                old=info['current']
                # First a safe floating rejection, then an exact dyadic whole-space bound before accepting.
                l=float(np.max(sum(sz*np.max(np.sum(abs(cc-np.roll(cc,1,axis=ax)),axis=3),axis=(1,2))
                    for ax,sz in ((1,self.nx),(2,self.ny)))))
                if l>=.78:continue
                e,det,act=self.price(cc)
                if e<=old-3.e-7 and (best is None or e<best[0]):best=e,h,det,cc,act
            if best is None:
                hist.append(dict(it=it,accepted=False,**info));trust*=.5
                if trust<.00016:break
                continue
            e,h,det,c,act=best;L=rational_lipschitz(c)
            if L>=Fraction(78,100):raise ArithmeticError('global material atlas Lipschitz')
            hist.append(dict(it=it,accepted=True,**info,new=e,h=h,jacobian_sample=det,
                exact_lipschitz_numerator=L.numerator,exact_lipschitz_denominator=L.denominator,
                global_sigma_lower=float(1-L),worst_labels=act))
            np.savez_compressed(out/'new-positive-periodic-material-clock-on-the-actual-eight-step-world-torus-with-equal-endpoint-charts.npz',
                coefficients=c,knots=np.linspace(0,1,self.nb+1),xy_shape=[self.nx,self.ny],L_bound=[float(L)])
            print('actual comparison clock on the eight-step world with equal ends',it,h,e,float(L),det,flush=True)
        e,det,act=self.price(c)
        return dict(times=len(self.t),sites=len(self.z),endpoints_identical_by_construction=True,
                    full_estimate=e,minimum_measured_chart_jacobian=det,history=hist)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fit=Atlas(p);ans=fit.solve(out)
    report(out,'whole-positive-material-clock-and-the-one-unchanged-analytic-target-on-the-eight-step-torus-world.json',ans)
    print('final genuine eight-step torus pullback of the common curved tensor',ans['full_estimate'],flush=True)


if __name__=='__main__':main()
