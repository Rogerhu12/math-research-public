"""Use the live Cartesian, geometry and Hodge covectors of the nonlinearly accepted three-eighths world for a smaller measured shape-space solve."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix,coo_matrix,block_diag,vstack,hstack,eye
from scipy.optimize import linprog
from physical_whole_harmonic_clock import World
from canonical_joint_normal import report


class Reduced(World):
    def __init__(self,p):
        super().__init__(p,'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz',
                        'three-eighths-analytic-comparison-density-for-the-actual-world-coordinates.npz')
        self.focal_limit=.99972;self.ball_limit=.99976;self.invariant_band=2.5e-5
        marks=self.b[0,self.N:self.N+self.mark_count]
        self.end_project=np.eye(self.n)-np.linalg.pinv(marks,rcond=1.e-12)@marks
        if np.max(abs(marks@self.end_project))>2e-12:raise ArithmeticError('no terminal anchor nullspace')

    def physical_span(self,M,rhs,e):
        is_metric=np.asarray(M[:,-1].toarray()).ravel()<-.5
        blocks=[];allr=[]
        for j in range(self.knots):
            if j==0:
                blocks.append(csr_matrix((self.n*3,0)));allr.append(0);continue
            local=M[:,j*self.n*3:(j+1)*self.n*3].tocsr()
            anyrow=np.diff(local.indptr)>0
            metric_ids=np.flatnonzero(anyrow&is_metric)
            if not len(metric_ids):raise ValueError(('empty observed time block',j))
            metric_ids=metric_ids[np.argsort(rhs[metric_ids])[:180]]
            geo=np.flatnonzero(anyrow&~is_metric)
            geo=geo[np.argsort(rhs[geo])[:230]]
            def rows(ids):
                a=local[ids].toarray()
                if j+1==self.knots:a=np.einsum('rij,ik->rkj',a.reshape(-1,self.n,3),self.end_project).reshape(-1,self.n*3)
                return a/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1.e-13)
            A=np.vstack([rows(metric_ids),.48*rows(geo)])
            # Coordinate-level smoothing changes the span. Project the last clock block again afterwards.
            _,sig,V=np.linalg.svd(A,full_matrices=False)
            v=V[:min(18,int((sig>2e-10).sum()))]
            X=v.reshape(-1,*self.phase_shape,3)
            k1,k2=np.meshgrid(np.arange(self.phase_shape[0]),np.arange(self.phase_shape[1]),indexing='ij')
            filt=1/(1+.45*np.sin(np.pi*k1/self.phase_shape[0])**2+.45*np.sin(np.pi*k2/self.phase_shape[1])**2)
            X=np.fft.ifft2(np.fft.fft2(X,axes=(1,2))*filt[None,:,:,None],axes=(1,2)).real.reshape(-1,self.n,3)
            if j+1==self.knots:X=np.einsum('ij,rjd->rid',self.end_project,X)
            V=X.reshape(len(X),-1);V/=np.maximum(np.max(abs(V),axis=1,keepdims=True),1e-15)
            blocks.append(csr_matrix((.009*V).T));allr.append(len(V))
        return block_diag(blocks,format='csr'),allr

    def solve(self,out):
        P=self.zero.copy();c=self.c.copy();base,self.startperiod=self.price(P,c,period=True)
        events=[];trust=.014
        for it in range(8):
            obs,_=self.price(P,c,build=True);K,J=self.curvature(c)
            ids=np.argsort(-abs(K))[:380]
            self.simple(np.c_[np.sign(K[ids,None])*J[ids],np.zeros(len(ids))],
                        max(.980,float(max(abs(K)))+1e-5)-abs(K[ids]))
            M=coo_matrix((np.concatenate(self.vv),(np.concatenate(self.ri),np.concatenate(self.ci))),
                         shape=(len(self.rhs),self.size)).tocsr()
            rhs=np.asarray(self.rhs);W,nr=self.physical_span(M,rhs,obs[0]);nw=W.shape[1]
            Q=block_diag([W,eye(self.nc+1)],format='csr')
            # The first solve changes the physical images at a fixed common tensor.
            # Later steps can also vary all the genuine periodic density controls.
            fixed=it==0
            constraints=(M@Q).tocsr()
            worldbox=hstack([W,csr_matrix((self.nw,self.nc+1))],format='csr')
            constraints=vstack([constraints,worldbox,-worldbox],format='csr')
            lim=[(0,0)]*self.nc if fixed else [(-.0027/(1+np.linalg.norm(k)),.0027/(1+np.linalg.norm(k))) for k in np.tile(self.k,(2,1))]
            op=linprog(np.r_[np.zeros(nw+self.nc),1.],A_ub=constraints,b_ub=np.r_[rhs,np.full(2*self.nw,trust)],
                bounds=[(-1.5,1.5)]*nw+lim+[(0.,1.)],method='highs-ipm',options=dict(time_limit=170.))
            if not op.success:
                events.append(dict(it=it,accepted=False,reason=op.message,shape=constraints.shape));break
            delta=Q@op.x;dp=delta[:self.nw].reshape(P.shape);dc=delta[self.nw:-1]
            ordered=[]
            for h in (1.,.5,.25,.125,.0625,.03125):
                pp=P+h*dp;cc=c+h*dc
                v,_=self.price(pp,cc);intr=float(max(abs(self.curvature(cc)[0])))
                if max(v[1:3])>.99991 or v[0]>=obs[0]-2e-7 or intr>max(.99965,max(abs(K))+4e-5):continue
                ordered.append((float(v[0]),h,v,intr))
            found=None
            for _,h,v,intr in sorted(ordered,key=lambda q:q[0]):
                ps=P+h*dp;cs=c+h*dc
                _,hh=self.price(ps,cs,period=True);err=float(np.max(abs(hh-self.startperiod)))
                if err<=2.8e-4:
                    found=h,v,intr,err,ps,cs;break
            if found is None:
                trust*=.5;events.append(dict(it=it,accepted=False,linear=float(op.x[-1]),radius=trust))
                print('actual three-eighths world directional rejection',events[-1],flush=True)
                if trust<.00013:break
                continue
            h,v,intr,err,P,c=found;sl=slice(self.N,self.N+self.mark_count)
            mark=float(np.max(abs(self.jets(-1,P)[sl,0]-self.base[-1,sl,0])))
            amp_upper=float(np.max(np.linalg.norm(P,axis=-1)))
            tr=dict(it=it,accepted=True,h=h,spectrum=float(v[0]),focal=float(v[1]),ball=float(v[2]),
                signed_initial_motion=self.motion.tolist(),actual_endpoint_label_error=mark,world_sup_upper=amp_upper,
                retained_unmarked_motion_lower=.09777546436-amp_upper,first_world_unchanged=float(np.max(abs(P[0]))),
                invariant_drift=err,target_curvature=intr,linear=float(op.x[-1]),physical_directions=nw,fixed_density=fixed)
            events.append(tr)
            np.savez_compressed(out/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz',physical=P,
                knots=np.linspace(0.,1.,self.knots),shape=self.phase_shape,coefficients=c,frequencies=self.k,H=self.H,area=self.A)
            print('accepted returned torus genuine intrinsic and world step',tr,flush=True)
        return dict(baseline=base.tolist(),final=self.price(P,c)[0].tolist(),actual_bound_radius=self.r,events=events)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    W=Reduced(p);result=W.solve(out)
    report(out,'three-eighths-full-returned-world-and-actual-common-tensor-using-measured-free-directions.json',result)
    print('complete returned three-eighths torus and shared tensor final',result,flush=True)


if __name__=='__main__':main()
