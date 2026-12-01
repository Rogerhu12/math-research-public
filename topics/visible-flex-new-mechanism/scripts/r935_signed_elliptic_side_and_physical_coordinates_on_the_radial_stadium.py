"""Sample the negative definite side branch belonging to the exact fixed metric and fit finite positions."""
import numpy as np
from r935_actual_time_dependent_geometry_on_the_rounded_stadium_sphere import Mesh
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods


class SideMesh(Mesh):
    def __init__(self,W,q,spec):
        super().__init__(W,q,spec)
        self.side=np.flatnonzero((self.u>2.)&(self.u<3.))
        self.side_K=self.curv(self.X[self.side])[0].prod(axis=1)

    @staticmethod
    def curv(Z):
        T=Z[:,1:3];g=T@T.swapaxes(1,2);c=np.cross(T[:,0],T[:,1])
        n=c/np.linalg.norm(c,axis=1)[:,None]
        ii=np.einsum('nd,nid->ni',n,Z[:,3:])[:,[0,1,1,2]].reshape(-1,2,2)
        L=np.linalg.inv(np.linalg.cholesky(g));ks,v=np.linalg.eigh(L@ii@L.swapaxes(1,2))
        return ks,v,L,n,g

    def measure(self,q,beta,need,limit):
        r,rows=super().measure(q,beta,need,limit)
        I=self.side;Z=self.W.six(self.u[I],self.p[I],beta,q)
        ks,e,L,n,g=self.curv(Z)
        debt=self.tau*ks[:,-1]+self.tau**2*self.side_K
        ids=np.argsort(np.where(self.side_K>0,debt,-np.inf))[-limit:]
        j=ids[-1]
        r['signed_side']={'point':self.location(I[j]),'signed_debt':float(debt[j]),'target_K':float(self.side_K[j]),'actual_principal':ks[j].tolist()}
        if need:
            _,J=self.W.six(self.u[I[ids]],self.p[I[ids]],beta,q,True)
            for d,i in enumerate(ids):
                if self.side_K[i]<=0:continue
                v=e[i,:,-1]@L[i];a=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                T=Z[i,1:3];gamma=np.linalg.solve(g[i],T@(a@Z[i,3:]))
                Di=J[d]
                dh=n[i]@(np.einsum('i,idk->dk',a,Di[3:])-np.einsum('i,idk->dk',gamma,Di[1:3]))
                dg=2*(v@T)@np.einsum('i,idk->dk',v,Di[1:3])
                rows.append(('curvature',float(debt[i]),self.tau*(dh-ks[i,-1]*dg)))
        return r,rows

    def residuals(self,q,ph,need,limit):
        r,rows=super().residuals(q,ph,need,limit)
        r['signed_side_model_debt']=max(x['signed_side']['signed_debt'] for x in r['phases'])
        return r,rows
