"""Fit the complete intrinsic density in positively oriented physical harmonic coordinates with a common endpoint registration."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,vstack
from scipy.optimize import linprog
from canonical_joint_normal import material,report
from entire_target_chart import field


def basis(z,k):
    a=2*np.pi*(z@k.T)
    return np.column_stack((np.cos(a),np.sin(a)))


class Model:
    def __init__(self,p):
        t=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
        m=np.load(p/'whole-positive-bicubic-harmonic-registration-of-the-physical-returned-torus.npz')
        self.time=m['times'];self.z=m['canonical_u'];self.k=t['density_frequencies'];self.u=t['density_coefficients'].copy()
        self.H=t['H'];self.A=float(t['area']);self.diameter=2.63482161374534
        self.basephase=np.exp(2j*np.pi*(self.z@self.k.T))
        Li=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(self.H)))
        G=m['canonical_gram'][:,:,[0,1,1,2]].reshape(*self.z.shape[:2],2,2)
        self.lam=np.linalg.eigvalsh(Li@G@Li.T)
        self.shift=m['translation'].copy();self.tr=m['endpoint_test']
        # The initial material labels and endpoint shift jointly determine the actual signed lower witnesses.
        valid=self.tr[self.tr[:,2:].min(axis=1)>.30005]
        self.gridPhi=basis(material((97,101),.19),self.k)
        self.w=np.tile((2*np.pi)**2*np.einsum('ki,ij,kj->k',self.k,self.H,self.k),2)
        if len(valid):
            Z=self.normalizer(self.u)[0]
            def end_cost(b):
                u=basis(self.z[-1]+b,self.k)@self.u
                return np.max(abs(self.lam[-1]*(Z/self.A)*np.exp(-u[:,None])-1.))
            v=min(valid,key=lambda z:end_cost(z[:2]))
            self.shift[-1]=v[:2];self.motion=v[2:]
        else:self.motion=self.tr[0,2:]
        self.nc=len(self.u);self.nt=len(self.time)

    def normalizer(self,c):
        e=np.exp(self.gridPhi@c);return float(e.mean()),e@self.gridPhi/e.sum()

    def geometry(self,c,sh,full=False):
        Z,v=self.normalizer(c);lo=[];hi=[];sites=[];jac=[]
        cc,ss=np.split(c,2);logz=np.log(Z/self.A)
        for i,site in enumerate(self.z):
            b=self.basephase[i]*np.exp(2j*np.pi*(self.k@sh[i]));phi=np.column_stack((b.real,b.imag));u=phi@c
            e=self.lam[i]*np.exp((logz-u)[:,None]);lo.append(1-e[:,0]);hi.append(e[:,1]-1)
            if full:
                ccos,csin=np.split(phi,2,axis=1)
                g=2*np.pi*((-csin*cc+ccos*ss)@self.k)
                al=np.argsort(lo[-1])[-36:];ah=np.argsort(hi[-1])[-36:]
                ids=np.r_[al,ah];sg=np.r_[e[al,0],-e[ah,1]]
                M=np.zeros((len(ids),self.nc+2*self.nt+1))
                M[:,:self.nc]=sg[:,None]*(phi[ids]-v)
                M[:,self.nc+2*i:self.nc+2*i+2]=sg[:,None]*g[ids];M[:,-1]=-1
                jac.append(csr_matrix(M));sites.extend(np.r_[lo[-1][al],hi[-1][ah]])
        return max(float(np.max(lo)),float(np.max(hi))),jac,sites

    def intrinsic(self,c):
        phi=self.gridPhi;Z,v=self.normalizer(c);u=phi@c;P=phi@(self.w*c)
        f=(self.diameter/10)**2*Z*np.exp(-u)/(2*self.A);K=f*P
        J=f[:,None]*(phi*self.w-P[:,None]*(phi-v))
        return K,J

    def solve(self,out):
        c=self.u.copy();sh=self.shift.copy();events=[];radius=.012
        n=self.nc+2*self.nt+1;obj=np.zeros(n);obj[-1]=1.
        for it in range(16):
            val,rows,base=self.geometry(c,sh,True);K,J=self.intrinsic(c)
            lim=max(.988,float(np.max(abs(K)))+2e-5)
            idx=np.argsort(-abs(K))[:1000]
            M=np.zeros((len(idx),n));M[:,:self.nc]=np.sign(K[idx])[:,None]*J[idx]
            rows.append(csr_matrix(M));rhs=np.r_[-np.asarray(base),lim-abs(K[idx])]
            bounds=[(-radius/(1+np.linalg.norm(k)),radius/(1+np.linalg.norm(k))) for k in np.tile(self.k,(2,1))]
            bounds.extend([(0,0)]*2+[(-radius,radius)]*(2*(self.nt-2))+[(0,0)]*2+[(0.,None)])
            lp=linprog(obj,A_ub=vstack(rows),b_ub=rhs,bounds=bounds,method='highs',options=dict(time_limit=75.))
            if not lp.success:
                events.append([it,val,0.,False]);break
            dx=lp.x[:-1];best=None
            for h in (1.,.5,.25,.125):
                nc=c+h*dx[:self.nc];ns=sh+h*dx[self.nc:].reshape(self.nt,2)
                nk=float(np.max(abs(self.intrinsic(nc)[0])))
                if nk>lim+1e-5:continue
                a=self.geometry(nc,ns)[0]
                if a<val-1e-7 and (best is None or a<best[0]):best=(a,h,nc,ns,nk)
            if best is None:
                radius*=.5;events.append([it,val,0.,False])
                if radius<2e-5:break
                continue
            a,h,c,sh,nk=best;events.append([it,a,h,True])
            np.savez_compressed(out/'common-density-in-the-positive-actual-torus-harmonic-atlas.npz',
                time=self.time,frequencies=self.k,coefficients=c,translation=sh,H=self.H,area=self.A,
                endpoint_signed=self.motion,work_curvature=nk,work_spectrum=a,history=events)
            print('true registered torus in the physical harmonic atlas, fixed terminal witness',events[-1],nk,flush=True)
        return dict(baseline=self.geometry(self.u,self.shift)[0],final=self.geometry(c,sh)[0],motion=self.motion,
                    phases=self.nt,sites=self.z.shape[1],true_density_modes=self.nc,events=events)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    d=Model(p);ans=d.solve(out)
    report(out,'canonical-torus-atlas-fit-of-the-common-density-with-the-same-two-material-motion-witnesses.json',ans)
    print('physical harmonic atlas final',ans['baseline'],ans['final'],ans['motion'],flush=True)

if __name__=='__main__':main()
