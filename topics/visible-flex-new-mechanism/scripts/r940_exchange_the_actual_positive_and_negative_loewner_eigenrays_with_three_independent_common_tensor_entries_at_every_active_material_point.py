"""Primal free common tensor rows at the actual generalized eigenvectors of a finite moving material table."""
import numpy as np
from scipy.sparse import coo_matrix,csr_matrix,hstack,vstack
from complete_primal import price_all


class MaterialCones:
    """Local variables S are in the target whitening frame: H_new=L(I+S)L^T, H=L L^T."""
    def __init__(self,G,band=.018,angular_order=20,all_sites=False):
        self.G=np.asarray(G);self.base,self.H=price_all(self.G,angular_order)
        self.e=float(self.base['whole_table_primal_epsilon'])
        self.Q=np.linalg.inv(np.linalg.cholesky(self.H))
        self.F=self.Q@self.G@self.Q.swapaxes(-1,-2)
        self.eigen,self.U=np.linalg.eigh(self.F);self.band=band
        self.score=np.maximum(self.eigen[:,:,-1]-1,1-self.eigen[:,:,0])
        self.ids=np.arange(len(self.H)) if all_sites else np.flatnonzero(self.score.max(0)>self.e-band)
        self.local=np.full(len(self.H),-1,int);self.local[self.ids]=np.arange(len(self.ids))

    def initial(self):
        rows=[]
        for time in range(len(self.G)):
            for sign,side in [(1,1),(-1,0)]:
                val=self.eigen[time,self.ids,side]
                ids=self.ids[sign*(val-1)>self.e-self.band]
                if len(ids):rows.append((time,sign,ids,self.U[time,ids,:,side]))
        return rows

    def generate(self,rows,physical_jvp,physical_size,eps_trial=None):
        """Build inequalities (direction, common tensor, error increment) <= base signed slack."""
        ep=self.e if eps_trial is None else float(eps_trial);blocks=[];bounds=[]
        for time,sign,ids,u in rows:
            w=np.einsum('pji,pj->pi',self.Q[ids],u)
            # physical_jvp returns unwhitened w^T δG_t w for each site, including material motion.
            W=csr_matrix(physical_jvp(time,ids,w))
            if W.shape!=(len(ids),physical_size):raise ValueError('world/material ray derivative has incorrect dimensions')
            coeff=np.stack([u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2],1)
            col=3*self.local[ids,None]+np.arange(3)
            T=coo_matrix(((-sign*(1+sign*ep)*coeff).ravel(),
                         (np.repeat(np.arange(len(ids)),3),col.ravel())),
                         shape=(len(ids),3*len(self.ids))).tocsr()
            val=np.einsum('pi,pij,pj->p',u,self.F[time,ids],u)-1
            bounds.append(ep-sign*val)
            blocks.append(hstack([sign*W,T,-np.ones((len(ids),1))],format='csr'))
        if not blocks:return csr_matrix((0,physical_size+3*len(self.ids)+1)),np.empty(0)
        return vstack(blocks,format='csr'),np.concatenate(bounds)

    def separate(self,delta_G,S,de,eps_trial=None,tolerance=2e-6,max_each=96):
        """Find missing eigenvectors of the full two affine pencils, not of the previous direction list."""
        ep=self.e if eps_trial is None else float(eps_trial);X=np.asarray(S).reshape(-1,3)
        P=np.array([[X[:,0],X[:,1]],[X[:,1],X[:,2]]]).transpose(2,0,1)
        I=np.eye(2);q=self.Q[self.ids]
        D=self.F[:,self.ids]+q@delta_G@q.swapaxes(-1,-2)
        ret=[];over=0.
        for t,d in enumerate(D):
            for sign in (1,-1):
                B=sign*(d-(1+sign*ep)*(I+P))-de*I
                val,V=np.linalg.eigh(B);v=val[:,1];over=max(over,float(v.max()))
                hit=np.flatnonzero(v>tolerance)
                if len(hit)>max_each:hit=hit[np.argsort(-v[hit])[:max_each]]
                if len(hit):ret.append((t,sign,self.ids[hit],V[hit,:,1]))
        return over,ret
