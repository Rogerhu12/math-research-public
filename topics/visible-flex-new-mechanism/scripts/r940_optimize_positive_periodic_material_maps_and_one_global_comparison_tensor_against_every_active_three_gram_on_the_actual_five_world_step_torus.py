"""Minimize the complete physical metric peak on one moving torus using genuine material maps and one spatially varying, positive comparison tensor."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack
from geometry import Basis
from physical_ridge_work import Surface,Ridge
from positive_relative_area_flow import actual_g,spower
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from registered_wide_world import gfield


def sym(c):
    return np.stack((c[...,0],c[...,1],c[...,1],c[...,2]),axis=-1).reshape(*c.shape[:-1],2,2)


class Material:
    def __init__(self,w,shape):
        self.shape=shape;self.n=np.prod(shape);self.m=w.germ[0].fixed[:17]
        d=(self.m[:,None]-self.m[None]+.5)%1-.5
        ds=np.linalg.norm(d,axis=2);np.fill_diagonal(ds,np.inf)
        self.r=np.minimum(.045,.42*ds.min(axis=1))
        self.b=Basis(self.m,*shape,0).b[0].toarray()
    def fields(self,q):
        b=[x.toarray() for x in Basis(q,*self.shape,1).b]
        d=(q[:,None]-self.m[None]+.5)%1-.5;d2=np.sum(d*d,axis=2)/self.r**2;t=np.maximum(0,1-d2)
        corrections=[t**4]+[-8*t**3*d[:,:,j]/self.r**2 for j in (0,1)]
        return [v-g@self.b for v,g in zip(b,corrections)]
    def positive(self,c):
        u,v=self.shape
        x=c.reshape(len(c),u,v,2)
        f=lambda j:np.max(np.sum(abs(np.roll(x,-1,axis=j)-x),axis=-1),axis=(1,2))
        raw=u*f(1)+v*f(2)
        # Stored knot positions have <6e-15 Euclidean uncertainty. The
        # extra absolute term also covers the floating evaluation of the
        # nonnegative degree-five basis at these marked points.
        corr=np.max(2*(np.sum(abs(self.b@c),axis=2)+2e-11)/self.r[None],axis=1)
        return float(max(raw+corr))+1e-9


class Whole:
    def __init__(self,p):
        self.w=Surface(p);z=np.load(p/'coupled-nonuniform-world-strains-on-both-registered-torus-endpoints.npz')
        self.ridge=Ridge(z['normals'],z['levels'],z['widths']);self.tc=z['times'];self.world=z['control'][0]-z['control'][1]
        self.reg=Material(self.w,(10,13));self.hshape=(8,9);self.knots=np.linspace(0,1,7)
        self.ts=np.unique(np.r_[np.linspace(0,1,17),[.03875,.16375,.78875,.91375]])
        extras=np.load(p/'wide-two-ended-physical-and-registered-torus-after-held-contact-and-metric-exchange.npz')['common_labels']
        self.q=np.vstack((material((37,43),.421),self.w.germ[0].work_extra,extras))
        self.C=np.zeros((len(self.knots),self.reg.n,2));self.H=np.zeros((np.prod(self.hshape),3))
        self.nC=self.C.size;self.n=self.nC+self.H.size
        eq=np.kron(np.eye(len(self.knots)),np.kron(self.reg.b,np.eye(2)))
        self.E=csr_matrix(np.c_[eq,np.zeros((len(eq),self.H.size))])
    def bases(self,q):
        h,_=gfield(q,self.w.target['deviation'],self.w.gpar,False)
        return self.reg.fields(q),Basis(q,*self.hshape,0).b[0].toarray(),spower(h,-.5)
    def gram(self,t,q):
        i,h=time_pair(t,self.tc)
        return actual_g(self.w,self.ridge,(1-h)*self.world[i]+h*self.world[i+1],t,q%1)
    def split(self,v):
        return v[:self.nC].reshape(self.C.shape),v[self.nC:].reshape(self.H.shape)
    def phase(self,t,C,H,q,bases,rows=False):
        mats,hb,inv=bases;i,h=time_pair(t,self.knots);c=(1-h)*C[i]+h*C[i+1]
        y=q+mats[0]@c;J=np.eye(2)+np.stack((mats[1]@c,mats[2]@c),axis=-1)
        g=self.gram(t,y);target=np.eye(2)+sym(hb@H);T=inv@(J.transpose(0,2,1)@g@J)@inv
        L=np.linalg.inv(np.linalg.cholesky(target));e,U=np.linalg.eigh(L@T@L.transpose(0,2,1))
        worst=np.max(abs(e-1))
        if not rows:return worst,float(np.min(np.linalg.det(J)))
        U=L.transpose(0,2,1)@U
        indices=[];values=[];a=[];p=[];sigma=[]
        for j,s in ((0,-1),(1,1)):
            err=s*(e[:,j]-1);k=np.argsort(-err)[:44]
            indices.extend(k);values.extend(err[k]);a.extend(e[k,j]);p.extend(U[k,:,j]);sigma.extend([s]*len(k))
        k=np.array(indices);u=np.array(p);sg=np.array(sigma)
        wt=(inv[k]@u[:,:,None])[:,:,0];old=(J[k]@wt[:,:,None])[:,:,0];gv=(g[k]@old[:,:,None])[:,:,0]
        eps=2e-5;shift=np.array([[eps,0],[-eps,0],[0,eps],[0,-eps]])
        G=self.gram(t,(y[k,None]+shift).reshape(-1,2)).reshape(len(k),4,2,2)
        dg=np.stack((G[:,0]-G[:,1],G[:,2]-G[:,3]),axis=-1)/(2*eps)
        d=np.einsum('pi,pijc,pj->pc',old,dg,old)
        dB=wt[:,0,None]*mats[1][k]+wt[:,1,None]*mats[2][k]
        dc=mats[0][k,:,None]*d[:,None,:]+2*dB[:,:,None]*gv[:,None,:]
        # In whitened coordinates U is normalized for the moving target.
        dh=-np.array(a)[:,None,None]*hb[k,:,None]*np.stack((u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2),axis=1)[:,None,:]
        M=np.zeros((len(k),self.n))
        nc=self.reg.n*2
        M[:,i*nc:(i+1)*nc]=(1-h)*dc.reshape(len(k),-1);M[:,(i+1)*nc:(i+2)*nc]=h*dc.reshape(len(k),-1)
        M[:,self.nC:]=dh.reshape(len(k),-1)
        return worst,csr_matrix(M*sg[:,None]),np.array(values),[float(t),q[k[np.argmax(values)]].tolist()]
    def evaluate(self,C,H,q,ts,data,rows=False):
        v=[self.phase(t,C,H,q,data,rows) for t in ts]
        if not rows:return max(x[0] for x in v),min(x[1] for x in v)
        return max(x[0] for x in v),vstack([x[1] for x in v]).tocsr(),np.concatenate([x[2] for x in v]),[x[3] for x in v]
    def run(self,out):
        b=self.bases(self.q);C=self.C.copy();H=self.H.copy();hist=[];trust=.003
        x=np.r_[C.ravel(),H.ravel()]
        prior=self.evaluate(C,H,self.q,self.ts,b)[0];hot=[]
        for it in range(9):
            old,M,r,hh=self.evaluate(C,H,self.q,self.ts,b,True);hot=hh
            mat=hstack((M,-M,csr_matrix(-np.ones((len(r),1)))),format='csr')
            eq=hstack((self.E,-self.E,csr_matrix((self.E.shape[0],1))),format='csr')
            limit=np.r_[np.full(self.nC,trust),np.full(self.H.size,trust*5)]
            costs=np.r_[np.full(self.nC,1.5e-4),np.full(self.H.size,5e-5)]
            fit=linprog(np.r_[costs,costs,1.],A_ub=mat,b_ub=-r,A_eq=eq,b_eq=-(self.E@x),
                bounds=[(0,v) for v in np.r_[limit,limit]]+[(0.,old+1e-6)],method='highs',options={'time_limit':150})
            if not fit.success:hist.append(dict(iteration=it,message=fit.message));break
            d=fit.x[:self.n]-fit.x[self.n:2*self.n];accepted=False
            for step in (1,.5,.25,.125,.0625,.03125):
                new=np.rint((x+step*d)*2**39)/2**39;cc,hh=self.split(new)
                lp=self.reg.positive(cc);lo=np.linalg.eigvalsh(np.eye(2)+sym(hh)).min()
                if lp>.74 or lo<.77:continue
                val,j=self.evaluate(cc,hh,self.q,self.ts,b)
                if val<old-1.5e-5:
                    C,H,x=cc,hh,new;accepted=True
                    hist.append(dict(iteration=it,step=step,error=val,parent=old,det=j,global_Lip_upper=lp,control_SPD=lo))
                    print('accepted direct full physical Gram material and tensor step',hist[-1],flush=True);break
            if not accepted:trust*=.48;hist.append(dict(iteration=it,accepted=False,parent=old))
            else:trust=min(.005,trust*1.12)
            np.savez_compressed(out/'direct_marked_material_map_and_positive_spatial_metric_on_the_five_world_steps.npz',material=C,target=H,
                comparison_whitening='original positive three-component tensor',direction_time=self.knots,marks=self.reg.m,guards=self.reg.r,
                material_shape=self.reg.shape,target_shape=self.hshape)
        test=np.vstack((material((49,53),.366),self.w.germ[0].work_extra,np.array([s[1] for s in hot])))
        times=np.unique(np.r_[0,1,(np.arange(27)+.317)/27]);bp=self.bases(test)
        before=self.evaluate(self.C,self.H,test,times,bp);after=self.evaluate(C,H,test,times,bp);worldonly=self.evaluate(C,self.H,test,times,bp)
        ans=dict(original_training=prior,accepted_steps=sum('error' in r for r in hist),history=hist,held_parent=before,held_new=after,
            held_without_tensor_update=worldonly,training_points=len(self.q),training_times=len(self.ts),held_points=len(test),held_times=len(times),
            positive_material_lip=self.reg.positive(C),positive_tensor_min=float(np.linalg.eigvalsh(np.eye(2)+sym(H)).min()),
            free_phases=len(self.knots),unknowns=self.n,max_uncompensated_mark_displacement=float(np.max(abs(self.reg.b@C))))
        report(out,'full-positive-comparison-and-actual-fixed-mark-registration-on-the-five-step-world.json',ans)
        print('all directly evaluated physical Gram rows with a true material map and one positive spatial target',ans,flush=True)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);Whole(p).run(out)


if __name__=='__main__':main()
