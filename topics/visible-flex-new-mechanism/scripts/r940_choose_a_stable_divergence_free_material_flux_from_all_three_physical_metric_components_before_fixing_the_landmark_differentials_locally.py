"""Reuse the positive proxy densities. Fit the remaining Hamiltonian flux to the full physical metric, with only positional interpolation in the global Fourier system."""
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
from physical_ridge_work import Surface,Ridge
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from registered_wide_world import gfield
from positive_relative_area_flow import Flux,spower,raw,scalar,vectors,jacobian_goal,actual_g,flow


class StableFlux(Flux):
    def __init__(self,q,k):
        super().__init__(q,k)
        co,si=raw(q,k)
        self.M=np.concatenate((co[:,None,:]*self.v.T[None],si[:,None,:]*self.v.T[None]),axis=2).reshape(2*len(q),-1)
        # Penalize short wavelengths while enforcing only the two values per
        # global site. A quadratic local Hamiltonian supplies the derivative.
        self.pen=np.tile(1/(1+.07*np.sum(k*k,axis=1))**1.5,2)
        A=self.M*self.pen
        U,s,Vt=np.linalg.svd(A,full_matrices=True)
        rank=int(np.sum(s>s[0]*1e-8))
        self.eq=(self.pen[:,None]*Vt[:rank].T/s[:rank])@U[:,:rank].T
        self.free=self.pen[:,None]*Vt[rank:].T
        self.valspec=[float(x) for x in [rank,len(s),s[-1],s[0]]]

    def design(self,q,f0,ft,G0,Gt,DG,f0m,ftm,G0m,Gtm):
        k=self.k;den=2*np.pi*np.sum(k*k,axis=1)[:,None];a,b=f0-ft
        C=-b[:,None]*k/den;S=a[:,None]*k/den
        mv,_=vectors(self.m,k,C,S)
        p=self.eq@(-mv.ravel())
        co,si=raw(q,k);om=2*np.pi*k
        ro=scalar(q,k,f0);grad=(-si*f0[0]+co*f0[1])@om
        V,D=vectors(q,k,C,S);V=V/ro[:,None]
        D=(D-V[:,:,None]*grad[:,None,:])/ro[:,None,None]
        Q=spower(G0,-.5)
        def pack(A):
            return np.stack((A[:,0,0],np.sqrt(2)*A[:,0,1],A[:,1,1]),axis=1)
        def load(v,d):
            g=np.einsum('pijd,pd->pij',DG,v)+d.swapaxes(1,2)@Gt+Gt@d
            return pack(Q@g@Q)
        base=load(V,D)
        goal=pack(Q@(G0-Gt)@Q)
        vec=np.r_[self.v,self.v];col=np.c_[co,si];trig=np.c_[-si,co]
        columns=[]
        for j,n in enumerate(vec):
            v=(col[:,j]/ro)[:,None]*n
            g=(trig[:,j,None]*om[j%len(k)]-col[:,j,None]*grad/ro[:,None])/ro[:,None]
            columns.append(load(v,n[None,:,None]*g[:,None,:]).ravel())
        A=np.stack(columns,axis=1)
        # A local weight favors rows currently furthest from the common target
        # without dropping other sites. Ridge regularization bounds free energy.
        w=np.repeat((1+4*np.linalg.norm(goal,axis=1))/np.sqrt(len(q)),3)
        M=(A*w[:,None])@self.free
        rhs=(goal.ravel()-base.ravel()-A@p)*w
        reg=.15;sol=np.linalg.solve(M.T@M+reg**2*np.eye(M.shape[1]),M.T@rhs)
        p=p+self.free@sol
        c,s=np.split(p,2);C=C+c[:,None]*self.v;S=S+s[:,None]*self.v
        val,J=vectors(self.m,k,C,S)
        K=jacobian_goal(G0m,Gtm,f0m,ftm)
        D=K-J;tr=np.trace(D,axis1=1,axis2=2)
        D-=.5*tr[:,None,None]*np.eye(2)
        h=self.R.T@D;h=(h+h.swapaxes(1,2))/2
        return (C,S,-val@self.R,h),[float(abs(val).max()),float(abs(h).max()),float(np.max(abs(p))),float(abs(tr).max())]


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    source=np.load(p/'positive_area_flux_and_registered_landmark_differentials_on_five_world_steps.npz')
    z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
    world=Surface(p);R=Ridge(z['normals'],z['levels'],z['widths']);physical=z['control'][0]-z['control'][1]
    def G(t,q):
        j,h=time_pair(t,z['times'])
        return actual_g(world,R,(1-h)*physical[j]+h*physical[j+1],t,q%1)
    k=source['modes'];marks=world.germ[0].fixed
    if len(marks)!=len(source['marks']):marks=source['marks']
    F=StableFlux(marks,k);shape=(27,31);grid=material(shape,.271);ts=source['time'];fs=source['density']
    G0=G(0.,grid);G0m=G(0.,marks);f0m=scalar(marks,k,fs[0]);fields=[];details=[]
    for i,t in enumerate(ts):
        gg=G(t,np.vstack((grid,marks)));gt=gg[:len(grid)];m=gg[len(grid):]
        rawg=gt.reshape(*shape,2,2)
        grad=np.stack([((np.roll(rawg,-1,axis=j)-np.roll(rawg,1,axis=j))*shape[j]/2).reshape(-1,2,2) for j in range(2)],axis=-1)
        data,stats=F.design(grid,fs[0],fs[i],G0,gt,grad,f0m,scalar(marks,k,fs[i]),G0m,m)
        fields.append(data);details.append(stats)
    fields=[np.stack(v) for v in zip(*fields)];kwargs=dict(C=fields[0],S=fields[1],linear=fields[2],hessian=fields[3],
        marks=marks,guard=F.guard,times=ts,modes=k,density=fs)
    np.savez_compressed(out/'stable_full_metric_hamiltonian_flux_and_compact_fixed_differentials.npz',**kwargs)
    hot=np.array([.13791609703139726,.4695274914232447])
    q=np.vstack((marks,hot,material((29,31),.427),material((17,19),.539)))
    h,_=gfield(q,world.target['deviation'],world.gpar,False);Q=spower(h,-.5);I0=G(0.,q);Q0=spower(I0,-.5)
    density=np.sqrt(np.linalg.det(I0));table=[];times=np.unique(np.r_[ts[::4],(np.arange(12)+.573)/12])
    stops=(1/32,1/16,.125,.25,.5,1.)
    for t in times:
        i,v=time_pair(t,ts);ft=(1-v)*fs[i]+v*fs[i+1]
        data=[(1-v)*x[i]+v*x[i+1] for x in fields]
        traj=flow(F,q,fs[0],ft,data,32,stops)
        if t==1.:
            deep=flow(F,q,fs[0],ft,data,64,stops)
            refinement=[max(abs(deep[a][i]-traj[a][i]).max() for a in stops) for i in (0,1)];traj=deep
        row=[]
        for alpha,(xy,j) in traj.items():
            g=G(t,xy) if t else I0;target=(1-alpha)*fs[0]+alpha*ft
            det=np.linalg.det(j);transport=det*scalar(xy,k,target)/scalar(q,k,fs[0])
            h=j.swapaxes(1,2)@g@j
            e=np.linalg.eigvalsh(Q@h@Q);ev=np.linalg.eigvalsh(Q0@h@Q0)
            pair=abs((ev-1)/(ev+1));vmax=float(np.max(abs(e-1)))
            vmin=float(det.min());drift=float(np.max(abs(xy[:len(marks)]-marks)))
            if vmin<=0 or not np.isfinite(vmax):raise ArithmeticError(('nonpositive resolved numerical flow',t,alpha,vmin,vmax))
            row.append([alpha,vmax,float(pair.max()),float(pair[:len(marks)].max()),
                float(abs(np.log(det*np.sqrt(np.linalg.det(g))/density)).max()),vmin,float(abs(transport-1).max()),drift])
        table.append(row)
        print('all material metric tests for stabilized area flow',t,[(a[0],a[1],a[2],a[6]) for a in row],flush=True)
    table=np.array(table)
    ans=dict(area_proxy_from='original stored positive density polynomials on the five world steps',
        times=times.tolist(),quantities=table[0,:,0].tolist(),relative_metric=table[:,:,1].max(axis=0).tolist(),two_time_pair=table[:,:,2].max(axis=0).tolist(),
        protected_pair=table[:,:,3].max(axis=0).tolist(),actual_log_area=table[:,:,4].max(axis=0).tolist(),det_lower=table[:,:,5].min(axis=0).tolist(),
        proxy_transport=table[:,:,6].max(axis=0).tolist(),landmark_drift=table[:,:,7].max(axis=0).tolist(),endpoint_refinement=refinement,
        value_condition=F.valspec,design_envelopes=np.max(details,axis=0).tolist(),samples=len(q))
    np.savez_compressed(out/'independent_complete_material_spectrum_of_the_stabilized_five_step_flow.npz',table=table,coordinates=q,times=times)
    report(out,'complete-physical-gram-and-volume-errors-after-stabilizing-the-true-marked-area-flow.json',ans)
    print('complete stabilized marked area flow and actual spectral comparison',ans,flush=True)


if __name__=='__main__':main()
