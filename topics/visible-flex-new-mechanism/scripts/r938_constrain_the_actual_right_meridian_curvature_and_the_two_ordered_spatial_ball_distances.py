"""An epigraph program with complete working rays and physical two-sided ball distances."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,eye
from scipy.spatial import cKDTree
import r938_fit_the_material_radius_window_and_the_world_meridian_bending_of_the_same_cylindrical_bridge as first


def distance_rows(layout,Y,J):
    point,t,u=Y[:3]
    _,N,ar,*_=layout.spectra(Y)
    # J has leading coefficient and jet indices.
    dP,dt,du=J[:,:3].swapaxes(0,1)
    cr=np.cross(du,t)+np.cross(u,dt);dN=(cr-N*first.dot(N,cr)[...,None])/ar[...,None]
    P,V=layout.cloud(point,N);tree=cKDTree(P);n=layout.n;rank=len(J)
    def sample(rows,ids):
        active=ids<8*n;out=np.zeros((rank,len(ids),3));ii=ids[active]
        out[:,active]=rows.reshape(rank,n,3)[:,ii%n]*layout.flips[ii//n]
        return out
    out=[]
    for sign in (-1.,1.):
        C=P+sign*V/layout.B;_,j=tree.query(C,k=10);i=np.broadcast_to(np.arange(len(P))[:,None],j.shape).ravel();j=j.ravel()
        D=P[j]-P[i];good=(i!=j)&(first.dot(D,D)>1e-19)
        i=i[good];j=j[good];e=P[j]-C[i];dist=np.linalg.norm(e,axis=1);v=1-layout.B*dist
        take=np.argsort(v)[-layout.op['distance_pairs']:];i=i[take];j=j[take]
        # At zero center-distance, any chosen subgradient is only a trial direction.
        unit=e[take]/np.maximum(1e-12,dist[take,None]);delta=sample(dP,j)-sample(dP,i)-sign*sample(dN,i)/layout.B
        out.append((int(sign),v[take],-layout.B*first.dot(delta,unit),int(np.sum(dist[take]<1e-12))))
    return out


class Peaks:
    def __init__(self,n,keys):
        self.n=n;self.keys=keys;self.buf=[];self.rhs=[];self.by={}
        self.old=np.zeros(len(keys))
    def put(self,label,v,A,groups=True):
        v=np.asarray(v).ravel();A=A.reshape(self.n,-1).T
        if len(v)!=len(A) or not np.all(np.isfinite(A)) or not np.all(np.isfinite(v)):raise ValueError('Nonfinite peak row '+label)
        loc=self.keys.index(label) if groups else None
        ep=csr_matrix((len(v),len(self.keys)))
        if loc is not None:
            ep=csr_matrix((-np.ones(len(v)),(np.arange(len(v)),np.full(len(v),loc))),shape=(len(v),len(self.keys)))
            self.old[loc]=max(self.old[loc],float(v.max()))
        self.buf.append(hstack((csr_matrix(A),ep),format='csr'));self.rhs.append(-v)
        self.by[label]=self.by.get(label,0)+len(v)
    def solve(self,scales,op,iteration):
        base=vstack(self.buf,format='csr');n=self.n;k=len(self.keys)
        T=base.multiply(np.r_[scales,np.ones(k)]).tocsr()
        # Use absolute values of the scaled physical coefficients so directions
        # indistinguishable on the active rays have a definite cost.
        zero=csr_matrix((n,k))
        mat=vstack((hstack((T,csr_matrix((T.shape[0],n)))),
            hstack((eye(n),zero,-eye(n))),hstack((-eye(n),zero,-eye(n)))),format='csr')
        weights=np.asarray(op['peak_weight_sets'][iteration%len(op['peak_weight_sets'])])/(1+self.old)
        objective=np.r_[np.zeros(n),weights,np.full(n,op['l1']/n)]
        ans=linprog(objective,A_ub=mat,b_ub=np.r_[np.concatenate(self.rhs),np.zeros(2*n)],
            bounds=[(-1.,1.)]*n+[(0.,None)]*k+[(0.,1.)]*n,method='highs',options={'time_limit':op['lp_limit']})
        report=dict(status=int(ans.status),message=ans.message,rows=mat.shape[0],geometric_columns=n,total_unknowns=mat.shape[1],
            groups=self.keys,rows_by_group=self.by,initial_peaks=self.old,working_objective_weights=weights)
        if ans.x is None or ans.status!=0:return None,report
        report.update(objective=float(ans.fun),epigraph=ans.x[n:n+k],maximum_primal_excess=float(np.max(mat@ans.x-np.r_[np.concatenate(self.rhs),np.zeros(2*n)])))
        return scales*ans.x[:n],report


def direction(work,z,iteration):
    op=work.op;s=work.s;keys=['gram','phase','radius','meridian','curvature','inner_ball','outer_ball']
    pack=Peaks(s.n,keys);W,V=s.fields(work.x,work.u,z)
    dw,_,de,dp=first.variations(s,work.x,work.u,z,W,V,False)
    # Only first material derivatives are needed for these two groups.
    for tag,v,J in first.collar.signed_rows(work,W,np.moveaxis(dw,-1,0),work.choose(W)):
        if tag in ('gram','phase'):pack.put(tag,v,J)
    rt=first.collar.roots.read(W,work.p[:,0],work.ps,s.lam,s.radius,op['root_eps'])
    rv,rJ,ok=first.root_rows(rt,V,de,dp,op['root_eps'],s.radius,s.lam)
    pack.put('radius',rv[ok],rJ[ok].T)
    # Scales are in physical units. A localized acceleration basis can have a large
    # scalar coefficient while having modest actual displacement and acceleration.
    column_cost=np.maximum(np.max(np.abs(dw[:3]),axis=(0,1,2,3)),1e-5)
    del dw
    Y,Ydata=s.fields(work.x,work.u,z,True);dy,_,_,_=first.variations(s,work.x,work.u,z,Y,Ydata,True)
    J=np.moveaxis(dy,-1,0)
    for tag,v,A in first.collar.signed_rows(work,Y,J,work.choose(Y)):
        if tag=='curvature':pack.put('curvature',v,A)
    # Also constrain the actual fixed-azimuth meridian curvature throughout the
    # interval carrying the peak, including both endpoints of every new radial span.
    P,T,U,H,_,_=Y;dP,dT,dU,dH,_,_=J.swapaxes(0,1)
    _,N,area,*_=work.spectra(Y)
    dcr=np.cross(dU,T)+np.cross(U,dT);dN=(dcr-N*first.dot(N,dcr)[...,None])/area[...,None]
    speed=first.dot(T,T);k=first.dot(N,H)/speed;dk=(first.dot(dN,H)+first.dot(N,dH)-2*k*first.dot(T,dT))/speed
    active=work.x>=op['right_active_start']
    for sign in (-1.,1.):pack.put('meridian',sign*k[active]/work.B-1,sign*dk[:,active]/work.B)
    for side,v,A,zero in distance_rows(work,Y,J):pack.put('inner_ball' if side<0 else 'outer_ball',v,A)
    for i,(low,relative) in enumerate(zip(op['world_step_floor'],op['world_step_relative'],strict=True)):
        norm=np.linalg.norm(Y[i],axis=-1)
        bounds=(low+relative*norm)[...,None]*np.ones(3)/np.sqrt(3)
        for sign in (-1.,1.):pack.put('jet'+str(i),-bounds,sign*J[:,i],False)
        column_cost=np.maximum(column_cost,np.max(abs(dy[i]),axis=(0,1,2))/op['world_column_scales'][i])
    # Include meridian-label displacements and positive azimuth/height margins in
    # the compulsory subsequent interval test; these sampled bounds are additional.
    scales=np.minimum(1/column_cost,op['coefficient_ceiling'])
    return pack.solve(scales,op,iteration)
