"""Measure the two material poles using two transverse tangent directions at the same true point."""
import numpy as np
from scipy.spatial import cKDTree
from r935_actual_time_dependent_geometry_on_the_rounded_stadium_sphere import Mesh
from r935_signed_elliptic_side_and_physical_coordinates_on_the_radial_stadium import SideMesh
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import original,fixed_lower_relief


def normal_frame(T):
    cp=np.cross(T[:,0],T[:,1])
    return np.array([1.,-1.])[:,None]*cp/np.linalg.norm(cp,axis=1)[:,None]


def archived_pair(terrain):
    # Both labels are on the lower pointwise-fixed disk of H48. Only this old witness is read.
    u=np.array([5.,5.,4.818522727272727]);p=np.array([0.,np.pi/2,.03468662573689553])
    X=fixed_lower_relief(original(u,p,terrain),u,terrain);T=X[:2,1]
    n=-np.cross(T[0],T[1]);n/=np.linalg.norm(n)
    d=X[2,0]-X[0,0];t=.506
    return dict(source=u[0],target=[u[2],p[2]],beta=.14765485471872028,same_point_chart_residual=float(np.linalg.norm(X[0,0]-X[1,0])),
                actual_normal=n.tolist(),archived_fixed_normal=[0.,0.,-1.],actual_plus_gap=float(d@d-2*t*n@d),
                actual_minus_gap=float(d@d+2*t*n@d),old_fixed_plus_gap=float(d@d+2*t*d[2]))


class PoleMesh(Mesh):
    def pole_data(self,q,beta):
        u=np.array([0.,0.,5.,5.]);p=np.array([0.,np.pi/2,0.,np.pi/2])
        Z=self.W.six(u,p,beta,q);T=Z[:,1].reshape(2,2,3)
        if np.max(abs(Z[[0,2],0]-Z[[1,3],0]))>1e-8:raise ValueError('pole charts split a material point')
        return T,normal_frame(T)

    def measure(self,q,beta,need,limit):
        W=self.W;Y=W.six(self.u,self.p,beta,q)
        X=Y[:,0];A=Y[:-2,1:3];G=A@A.swapaxes(1,2)
        L=self.inv;V=L@A;values,vec=np.linalg.eigh(V@V.swapaxes(1,2))
        err=values-1;order=np.argsort(abs(err).ravel())[::-1];worst,j=np.unravel_index(order[0],err.shape)
        metric=[(i,k) for i,k in zip(*np.unravel_index(order[:limit],err.shape))]
        cr=np.cross(A[:,0],A[:,1]);vol=np.linalg.norm(cr,axis=1)
        if np.min(vol)<2e-10 or not np.isfinite(vol).all():raise ValueError('singular true material chart')
        n=cr/vol[:,None]
        polar_T,polar_n=self.pole_data(q,beta)
        normal=np.vstack((n,polar_n))
        II=np.einsum('nd,nid->ni',n,Y[:-2,3:]);M=II[:,[0,1,1,2]].reshape(-1,2,2)
        C=np.linalg.inv(np.linalg.cholesky(G));kv,ev=np.linalg.eigh(C@M@C.swapaxes(1,2))
        ksort=np.argsort(abs(kv).ravel())[::-1]
        curv=[(i,j) for i,j in zip(*np.unravel_index(ksort[:limit],kv.shape))]
        ki,kj=curv[0];tau=self.tau
        tree=cKDTree(X);contacts=[];idx=np.arange(len(X))
        for sign in (-1.,1.):
            c=X+sign*tau*normal;dd,near=tree.query(c,k=2);other=np.where(near[:,0]==idx,near[:,1],near[:,0])
            delta=X[other]-X
            rem=(delta*delta).sum(axis=1)-2*sign*tau*(normal*delta).sum(axis=1)
            for i in np.argsort(rem)[:limit]:contacts.append((float(rem[i]),int(i),int(other[i]),sign))
        contacts.sort();contacts=contacts[:limit]
        dist,pair=tree.query(X,k=2);di=int(np.argmin(dist[:,1]))
        rows=[]
        if need:
            ids=np.unique([i for i,k in metric+curv]+[k for _,i,j,_ in contacts for k in (i,j)])
            _,d=W.six(self.u[ids],self.p[ids],beta,q,True);lookup={int(i):k for k,i in enumerate(ids)}
            for i,k in metric:
                t=vec[i,:,k]@L[i];v=t@A[i];J=d[lookup[i]]
                row=2*np.einsum('d,i,idk->k',v,t,J[1:3])
                rows.append(('metric',float(abs(err[i,k])),np.sign(err[i,k])*row))
            for i,k in curv:
                v=ev[i,:,k]@C[i];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                J=d[lookup[i]];T=v@A[i];H=h@Y[i,3:]
                gamma=np.linalg.solve(G[i],A[i]@H)
                dh=np.einsum('d,dk->k',n[i],np.einsum('i,idk->dk',h,J[3:])-np.einsum('i,idk->dk',gamma,J[1:3]))
                dg=2*np.einsum('d,i,idk->k',T,v,J[1:3])
                rows.append(('curvature',float(tau*abs(kv[i,k])-1),tau*np.sign(kv[i,k])*(dh-kv[i,k]*dg)))
            for gap,i,j,sign in contacts:
                diff=X[j]-X[i];J=d[lookup[i]];diffJ=d[lookup[j],0]-J[0]
                if i>=self.n-2:
                    end=i-(self.n-2);U=polar_T[end]
                    coeff=np.linalg.solve(U@U.T,U@diff)
                    _,jp=self.W.six(np.full(2,self.u[i]),np.array([0.,np.pi/2]),beta,q,True)
                    ndiff=-np.einsum('i,d,idk->k',coeff,polar_n[end],jp[:,1])
                else:
                    coeff=np.linalg.solve(G[i],A[i]@diff)
                    ndiff=-np.einsum('a,d,adk->k',coeff,n[i],J[1:3])
                dgap=2*diff@diffJ-2*sign*tau*(normal[i]@diffJ+ndiff)
                rows.append(('ball',-gap/tau**2,-dgap/tau**2))
        a,i,j,sign=contacts[0]
        return dict(beta=float(beta),eta=float(np.max(abs(err[worst]))),
                    rms=float(np.sqrt(np.mean(err**2))),gram_point=self.location(worst),
                    gram_eigenvalues=values[worst].tolist(),actual_gram=G[worst].tolist(),target_gram=self.target[worst].tolist(),
                    k_tau=float(tau*abs(kv[ki,kj])),curvature_point=self.location(ki),minimum_signed_squared_ball=a,
                    ball=[self.location(i),self.location(j),sign],closest=[self.location(di),self.location(pair[di,1]),float(dist[di,1])]),rows


class FullMesh(SideMesh,PoleMesh):
    def __init__(self,W,q,spec,extra):
        super().__init__(W,q,spec)
        # Preserve both actual H48 peaks and hard witnesses on training meshes.
        if not extra:return
        labs=[]
        for y,p in extra:
            dif=(self.p-p+np.pi)%(2*np.pi)-np.pi
            if not np.any((abs(dif)<1e-11)&(abs(self.u-y)<1e-11)) and (y,p) not in labs and 0<y<5:labs.append((y,p))
        if not labs:return
        uy,up=np.asarray(labs).T;Z=W.six(uy,up,0.,q)
        self.u=np.r_[self.u[:-2],uy,self.u[-2:]];self.p=np.r_[self.p[:-2],up,self.p[-2:]]
        self.X=np.concatenate((self.X[:-2],Z,self.X[-2:]),axis=0)
        self.n=len(self.u);self.interior=np.arange(self.n-2)
        T=Z[:,1:3];G=T@T.swapaxes(1,2)
        self.target=np.concatenate((self.target,G));self.inv=np.concatenate((self.inv,np.linalg.inv(np.linalg.cholesky(G))))
        self.d2,self.i,self.j=farthest(self.X[:,0]);self.D=np.sqrt(self.d2)
        self.side=np.flatnonzero((self.u>2.)&(self.u<3.));self.side_K=self.curv(self.X[self.side])[0].prod(axis=1)
