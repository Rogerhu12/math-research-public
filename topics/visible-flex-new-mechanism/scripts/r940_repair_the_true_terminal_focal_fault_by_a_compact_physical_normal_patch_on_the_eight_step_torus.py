"""Repair the measured terminal focal fault of the eight-step torus with a compact, physical, smooth normal displacement."""
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.ndimage import maximum_filter
from geometry import Basis
from verify_genuine_eight_steps import Field
from coordinate_accepted_torus import worldjet,contact
from canonical_joint_normal import at_coeff,material,report


def time_weight(t):
    s=np.clip((t-.932)/.060,0.,1.)
    return s**3*(10+s*(-15+6*s))


def patch_points(shape,offset):
    x=(np.indices(shape).reshape(2,-1).T+offset)/np.array(shape)
    return np.array([.327,.441])+x*np.array([.095,.102])


def bump(z,centers,widths):
    d=(z[:,None,:]-centers[None,:,:]+.5)%1-.5
    a=1/widths**2
    r=np.maximum(0.,1-np.sum(d*d*a[None,:,None],axis=2))
    x,y=(-2*d*a[None,:,None]).transpose(2,0,1)
    return np.stack((r**4,4*r**3*x,4*r**3*y,12*r**2*x*x-8*r**3*a,12*r**2*x*y,12*r**2*y*y-8*r**3*a),axis=1)


def principal(W):
    T=W[:,1:3];H=W[:,[3,4,4,5]].reshape(-1,2,2,3)
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.transpose(0,2,1);I=np.linalg.inv(G);P=np.linalg.inv(np.linalg.cholesky(G))
    II=np.einsum('pijd,pd->pij',H,N)
    k,V=np.linalg.eigh(P@II@P.transpose(0,2,1))
    return T,H,N,I,k,P.transpose(0,2,1)@V


class Repair:
    def __init__(self,p):
        self.f=Field(p)
        self.r=self.f.r
        state=np.load(p/'new-positive-periodic-material-clock-on-the-actual-eight-step-world-torus-with-equal-endpoint-charts.npz')
        self.chart=state['coefficients'];self.ctr_shape=self.chart.shape[1:3]
        u=np.linspace(.345,.401,5);v=np.linspace(.461,.519,5)
        xy=np.array(np.meshgrid(u,v,indexing='ij')).reshape(2,-1).T
        self.center=np.tile(xy,(2,1));self.width=np.repeat([.024,.044],len(xy))
        W=self.frame(1.,self.f.charts(self.center))
        self.norm=np.cross(W[:,1],W[:,2]);self.norm/=np.linalg.norm(self.norm,axis=1)[:,None]
        self.n=len(self.center)
        self.old=np.load(p/'actual-new-eight-step-torus-missed-feet-and-measured-extrema.npz')['data']
        self.bad=self.old[np.argmax(self.old[:,1]),4:6]
        if np.max(abs(self.bad-[.3677398843930636,.4904517766497462]))>1e-10:raise ArithmeticError('wrong original witness')

    def frame(self,t,q):
        y,I,R,sp=q;W,_=worldjet(self.f.F,float(t),y,I,R)
        return W+sp.jets(at_coeff(t,self.f.t,self.f.P))

    def atlas_target(self,z,t,B):
        x=t*len(self.chart);j=min(int(x),len(self.chart)-1);h=x-j;h=h*h*(3-2*h)
        c=(1-h)*self.chart[j]+h*self.chart[(j+1)%len(self.chart)]
        Y=B.jets(c);J=np.eye(2)+Y[:,1:3].transpose(0,2,1);p=2*np.pi*(z+Y[:,0])@self.f.k.T
        den=self.f.A*np.exp(np.c_[np.cos(p),np.sin(p)]@self.f.c)/(.5*sum(self.f.Z))
        S=den[:,None,None]*(J.transpose(0,2,1)@np.linalg.inv(self.f.H)@J)
        return np.linalg.inv(np.linalg.cholesky(S))

    def tables(self,z,ts):
        C=self.f.charts(z);bs=Basis(z,*self.ctr_shape,1)
        return [(float(t),self.frame(t,C),self.atlas_target(z,t,bs)) for t in ts]

    def dual_rows(self,t,W,b):
        T,H,N,I,k,V=principal(W);usable=(b[:,0].max(axis=1)>0)
        cov=[];rhs=[]
        for sg,c in ((-1.,0),(1.,1)):
            val=sg*self.r*k[:,c]
            i=np.flatnonzero(usable)
            i=i[np.argsort(val[i])[-175:]]
            u=V[i,:,c];Tu=np.einsum('pa,pad->pd',u,T[i])
            hu=np.einsum('pa,pb,pabd->pd',u,u,H[i])
            al=np.einsum('pab,pbd,pd->pa',I[i],T[i],hu)
            b2=np.einsum('pa,pan->pn',np.c_[u[:,0]**2,2*u.prod(axis=1),u[:,1]**2],b[i,3:])
            bgrad=np.einsum('pa,pan->pn',al,b[i,1:3])
            bu=np.einsum('pa,pan->pn',u,b[i,1:3])
            R=self.r*sg*((b2-bgrad)*(N[i]@self.norm.T)-
                     (2*k[i,c])[:,None]*bu*(Tu@self.norm.T))*time_weight(t)
            cov.append(R);rhs.append(-val[i])
        return np.vstack(cov),np.concatenate(rhs)

    def solve(self,z,ts):
        b=bump(z,self.center,self.width);tab=self.tables(z,ts)
        c=np.zeros(self.n);hist=[];trust=.000085
        def stat(c):
            change=np.einsum('psj,jd->psd',b,c[:,None]*self.norm,optimize=True)
            kmax=ball=sp=0.;work=[]
            for t,W,S in tab:
                A=W+time_weight(t)*change;work.append(A);k,_,v=contact(A,self.r)
                T=S@A[:,1:3];ev=np.linalg.eigvalsh(T@T.transpose(0,2,1))
                kmax=max(kmax,max(k));ball=max(ball,max(v));sp=max(sp,np.max(abs(ev-1)))
            return np.array([kmax,ball,sp]),work
        initial,_=stat(c)
        for it in range(6):
            v,frames=stat(c);rows=[];rhs=[]
            for (t,_,_),W in zip(tab,frames):
                M,r=self.dual_rows(t,W,b);rows.append(M);rhs.extend(r)
            M=np.vstack(rows);n=self.n
            # Signed coefficients c+dc are controlled in the one norm, so every material point moves by at most 0.00038.
            C=np.block([[M,np.zeros_like(M),-np.ones((len(M),1))],
                [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))],
                [np.zeros((1,n)),np.ones((1,n)),np.zeros((1,1))]])
            op=linprog(np.r_[np.zeros(n),.30*np.ones(n),1.],A_ub=C,b_ub=np.r_[rhs,-c,c,.00038],
                      bounds=[(-trust,trust)]*n+[(0.,.00038)]*n+[(.992,1.1)],method='highs')
            if not op.success:hist.append(dict(solver=op.message));break
            best=None
            for h in (1.,.5,.25,.125):
                q=c+h*op.x[:n];obs,_=stat(q)
                if obs[0]>v[0]-1.e-6 or obs[1]>max(.9995,initial[1]+2e-7) or obs[2]>initial[2]+.0003:continue
                if best is None or obs[0]<best[0][0]:best=obs,h,q
            if best is None:
                trust*=.40;hist.append(dict(it=it,accepted=False,focal=v[0]));continue
            obs,h,c=best;hist.append(dict(it=it,h=h,metrics=obs.tolist(),one_norm=float(sum(abs(c)))))
            print('actual moving terminal focal patch and common chart',hist[-1],flush=True)
            if obs[0]<.9979:break
        return c,initial,stat(c)[0],hist

    def check(self,c,z,ts):
        b=bump(z,self.center,self.width)
        U=np.einsum('psj,jd->psd',b,c[:,None]*self.norm,optimize=True)
        C=self.f.charts(z);B=Basis(z,*self.ctr_shape,1);rows=[]
        for t in ts:
            W=self.frame(t,C)+time_weight(t)*U
            S=self.atlas_target(z,t,B);T=S@W[:,1:3]
            e=np.abs(np.linalg.eigvalsh(T@T.transpose(0,2,1))-1.)
            f,pr,v=contact(W,self.r);i=int(np.argmax(f));j=int(np.argmax(v));s,d,sg=pr[j]
            rows.append(dict(t=float(t),focal=float(f[i]),ball=float(v[j]),spectral=float(e.max()),focal_site=z[i].tolist(),
                             ball_from=z[s].tolist(),ball_to=z[d].tolist(),sign=int(sg)))
        return rows


def main():
    out=Path('world');out.mkdir(exist_ok=True)
    f=Repair(Path('previous'))
    z=np.vstack((material((61,73),.183),patch_points((45,51),.391),f.bad,f.f.spikes))
    c,base,end,hist=f.solve(z,[.938,.955,.97,.982,.990,.995,1.])
    if np.sum(abs(c))>.00038001:raise ArithmeticError('world displacement budget')
    np.savez_compressed(out/'physical-terminal-focal-patch-for-the-eight-step-torus.npz',coefficients=c,centers=f.center,widths=f.width,normals=f.norm)
    keep=np.unique(np.r_[np.linspace(.932,1.,27),f.old[f.old[:,0]>=.932,0]])
    y=np.vstack((material((101,121),.471),patch_points((77,83),.137),f.bad,f.f.spikes))
    rows=f.check(c,y,keep)
    times=sorted(set(v['t'] for k in ['focal','ball','spectral'] for v in sorted(rows,key=lambda q:-q[k])[:3]))
    y=np.vstack((material((181,197),.371),patch_points((119,137),.543),f.bad,f.f.spikes))
    fine=f.check(c,y,times)
    ans=dict(base=base.tolist(),final=end.tolist(),training_times=7,independent_times=len(keep),fine_times=times,all_world_bound=.000381,
        new_independent_maxima={k:max(a[k] for a in rows+fine) for k in ['focal','ball','spectral']},
        critical={k:sorted(rows+fine,key=lambda q:-q[k])[:4] for k in ['focal','ball','spectral']},
        true_parent_spike=f.bad.tolist(),coeff_l1=float(np.sum(abs(c))),history=hist,
        inherited_initial_fixed=True,signed_lower=[.30338834287-.000381/2.6,.46682212125-.000381/2.6],
        unmarked_lower=.08439506436-.000381)
    report(out,'focal-repair-and-independent-fine-world-material-prices-on-the-true-eight-step-torus.json',ans)
    print('genuine eight-step torus physical focal repair',ans,flush=True)


if __name__=='__main__':main()
