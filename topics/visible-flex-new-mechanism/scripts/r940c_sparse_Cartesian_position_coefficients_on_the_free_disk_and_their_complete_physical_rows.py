"""Fit sparse Cartesian coefficient blocks at fixed C material points, with actual curvature and support rows."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import ConvexHull,cKDTree
from scipy.spatial.distance import cdist
from r940c_polynomial_planar_collar_and_complete_material_disk_coordinates import (
    TOTAL,DEPTH,HARD,disk_coordinate,physical_labels)
from r940c_refinable_quintic_positions_on_one_complete_material_disk import (
    axis_rules,product_weights,xy_jet,cutoff)
from r940c_full_exact_reference_and_broad_upper_cap_spatial_controls import target
from r940c_exact_spherical_latitude_twists_and_principal_curvature_rate_intervals import eig
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def row_scale(A,b):
    return A.multiply(np.asarray(b)[:,None]).tocsr()


def vector_rows(A,b):
    return sparse.hstack([row_scale(A,b[:,d]) for d in range(3)],format='csr')


def fixed_metric(z):
    r=np.linalg.norm(z,axis=1);e=np.zeros_like(z)
    good=r>1.e-14;e[good]=z[good]/r[good,None];e[~good]=[1.,0.]
    p=np.arctan2(z[:,1],z[:,0]);rot=np.column_stack((-e[:,1],e[:,0]))
    a=np.zeros_like(r);b=a.copy()
    for k,idx,t in physical_labels(r):
        g=target(k,t,p[idx]);u,ut,_=disk_coordinate(k,t)
        a[idx]=np.sqrt(g[:,0])/abs(ut)
        b[idx]=np.sqrt(g[:,1])/np.maximum(u,1.e-14)
    a[~good]=TOTAL;b[~good]=TOTAL
    H=e[:,:,None]*e[:,None,:]/a[:,None,None]+rot[:,:,None]*rot[:,None,:]/b[:,None,None]
    return H,a*b


def make_rules(rows,n,phase):
    pts=[np.zeros((1,2))]
    for i,r in enumerate(np.linspace(.013,.997,n)):
        count=max(12,round((n*2+15)*np.sqrt(r)))
        p=(np.arange(count)+phase+.157*(i%4))*2*np.pi/count
        pts.append(r*np.column_stack((np.cos(p),np.sin(p))))
    seen=set()
    for row in rows:
        for field in ('curvature_site','eta_site'):
            key=tuple(row[field])
            if key in seen:continue
            seen.add(key);k,t,p=key;u=float(disk_coordinate(k,np.array([t]))[0][0])
            r,ang=np.meshgrid(np.clip(u+np.array([-.009,-.003,-.001,0,.001,.003,.009]),.0001,.9998),
                              p+np.array([-.065,-.02,0,.02,.065]),indexing='ij')
            pts.append(np.column_stack((r.ravel()*np.cos(ang.ravel()),r.ravel()*np.sin(ang.ravel()))))
    return np.unique(np.vstack(pts),axis=0)


def columns(z,n):
    i,U=axis_rules(z[:,0],n);j,V=axis_rules(z[:,1],n);W=product_weights(U,V);b=cutoff(xy_jet(z));ww=b[:,0,None,None]
    one=lambda i:b[:,i,None,None]
    S=(ww*W[0],ww*W[1]+one(1)*W[0],ww*W[2]+one(2)*W[0],
       ww*W[3]+2*one(1)*W[1]+one(3)*W[0],
       ww*W[4]+one(1)*W[2]+one(2)*W[1]+one(4)*W[0],
       ww*W[5]+2*one(2)*W[2]+one(5)*W[0])
    side=2*n+9
    ci=(i[:,:,None]*side+j[:,None,:]).reshape(len(z),36)
    ptr=36*np.arange(len(z)+1)
    op=[sparse.csr_matrix((w.ravel(),ci.ravel(),ptr),shape=(len(z),side**2)) for w in S]
    for d in op:d.eliminate_zeros()
    return op


def weighted_sum(operators,weights):
    return sum(row_scale(a,w) for a,w in zip(operators,weights,strict=True))


class Samples:
    @measured('C_refinable_disk_exact_first_and_second_derivative_columns_on_the_actual_metric_and_curvature_mesh')
    def __init__(self,body,z,n,tau):
        self.z=z;self.n=n;self.body=body;self.tau=tau
        self.six=Y=body.cartesian(z);self.gauge,Harea=fixed_metric(z)
        S=self.gauge;self.op=op=columns(z,n);X=Y[:,1:3];T=S@X;G=T@T.swapaxes(1,2)-np.eye(2)
        self.metric=G;self.ext=np.max(abs(np.linalg.eigvalsh(G)),axis=1)
        # Keep all original sites even if their volume quadrature is small.
        self.mass=np.sqrt(np.clip(Harea/np.median(Harea),.07,4.))
        d=[weighted_sum(op[1:3],S[:,i].T) for i in range(2)]
        self.J=[2*vector_rows(d[0],T[:,0]),np.sqrt(2.)*(vector_rows(d[0],T[:,1])+vector_rows(d[1],T[:,0])),
                2*vector_rows(d[1],T[:,1])]
        self.errors=[G[:,0,0],np.sqrt(2.)*G[:,0,1],G[:,1,1]]
        N=np.cross(X[:,0],X[:,1]);area=np.linalg.norm(N,axis=1)
        if np.min(area)<=1.e-8:raise ValueError('nonregular free-disk polynomial in Cartesian coordinates')
        N/=area[:,None];self.N=N
        I=X@X.swapaxes(1,2);h=np.einsum('nid,nd->ni',Y[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
        k,V=eig(h,I);self.k=k;self.signed=np.column_stack((-k[:,0],k[:,1]))*tau;self.Jk=[]
        for i,sign in ((0,-1),(1,1)):
            v=V[:,:,i];v0,v1=v.T;prod=np.stack((v0**2,2*v0*v1,v1**2),axis=1)
            XX=np.einsum('ni,nid->nd',prod,Y[:,3:])
            Xt=np.einsum('ni,nid->nd',v,X)
            gamma=np.linalg.solve(I,np.einsum('nid,nd->ni',X,XX)[:,:,None])[:,:,0]
            hess=weighted_sum(op[3:],prod.T)-weighted_sum(op[1:3],gamma.T)
            first=weighted_sum(op[1:3],v.T)
            self.Jk.append(sign*tau*(vector_rows(hess,N)-2*vector_rows(first,k[:,i,None]*Xt)))
        self.width=op[0].shape[1]

    def actual(self,delta):
        d=delta.reshape(-1,3)
        return self.six+np.stack([a@d for a in self.op],axis=1)

    def scores(self,delta):
        y=self.actual(delta);t=y[:,1:3];G=self.gauge@t;v=np.linalg.eigvalsh(G@G.swapaxes(1,2))-1
        cross=np.cross(t[:,0],t[:,1]);area=np.linalg.norm(cross,axis=1)
        if not np.all(np.isfinite(area)) or area.min()<=1e-8:return None
        n=cross/area[:,None];h=np.einsum('nid,nd->ni',y[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
        k,_=eig(h,t@t.swapaxes(1,2))
        return dict(eta=float(np.max(abs(v))),rms=float(np.sqrt(np.mean(v**2))),curvature_ratio=float(self.tau*np.max(abs(k))),
                    maximum_move=float(np.linalg.norm(y[:,0]-self.six[:,0],axis=1).max()))

    def macro(self,geometry):
        # Sample the same two images and both extreme chord labels. Static cap points have zero columns.
        V=self.six[:,0];X=V.copy()
        from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import upper_static
        rr,pp=np.meshgrid(np.r_[0.,.15,.265,.305,.6,.9,1.13],2*np.pi*np.arange(73)/73,indexing='ij')
        fixed,_=upper_static((rr*np.cos(pp)).ravel(),(rr*np.sin(pp)).ravel());X=np.vstack((X,fixed))
        hull=ConvexHull(X).vertices
        D=-1.
        for first in range(0,len(hull),128):
            u=hull[first:first+128];dist=cdist(X[u],X[hull]);i,j=np.unravel_index(dist.argmax(),dist.shape)
            if dist[i,j]>D:ii,jj=int(u[i]),int(hull[j]);D=float(dist[i,j])
        def derivative(i,e):
            if i>=len(V):return sparse.csr_matrix((1,3*self.width))
            A=self.op[0][i]
            return sparse.hstack([A*m for m in e],format='csr')
        e=(X[ii]-X[jj])/D;dD=derivative(ii,e)-derivative(jj,e)
        rows=[];rhs=[]
        # Add the two signed ball centers in both orders. For a moving/held pair the
        # radius-height projection takes the true whole 0..2pi minimum on the finite labels.
        take=[];aim=[];selected=[]
        fullN=np.vstack((-self.N,upper_static((rr*np.cos(pp)).ravel(),(rr*np.sin(pp)).ravel())[1]))
        def rz(Y):return np.column_stack((np.linalg.norm(Y[:,:2],axis=1),Y[:,2]))
        def lift(Y,d):
            h=np.linalg.norm(Y[:2])
            if h<1e-9 and abs(d[0])>1e-8:return None
            return np.r_[Y[:2]/max(h,1e-15)*d[0],d[1]]
        def nrow(i,e):
            if i>=len(V):return sparse.csr_matrix((1,3*self.width))
            T=self.six[i,1:3];P=np.linalg.solve(T@T.T,T@e)
            J=-self.op[1][i]*P[0]-self.op[2][i]*P[1]
            return sparse.hstack([J*value for value in fullN[i]],format='csr')
        M=np.arange(len(V));S=np.arange(len(V),len(X));tau=self.tau
        for typ,src,dst,use_rz in (('moving',M,M,False),('static',S,S,False),
                ('moving source',M,S,True),('static source',S,M,True)):
            XX=rz(X[dst]) if use_rz else X[dst];tree=cKDTree(XX)
            for sign in (-1,1):
                C=X[src]+sign*tau*fullN[src];C2=rz(C) if use_rz else C
                ds,js=tree.query(C2,k=min(12,len(dst)))
                hits=[]
                for l in range(len(src)):
                    for d0,z0 in zip(ds[l],js[l],strict=True):
                        i=int(src[l]);j=int(dst[z0]);d2=float(d0**2);r0=X[i]
                        if i==j:continue
                        chord=(np.linalg.norm(rz(r0[None])[0]-XX[z0]) if use_rz else np.linalg.norm(r0-X[j]))
                        if chord<.026:continue
                        weight=max(.04,chord**2);violation=(tau*tau-d2)/weight
                        if violation>-.23:hits.append((violation,i,j,l,int(z0),weight))
                        break
                for val,i,j,l,z0,weight in sorted(hits,reverse=True)[:9]:
                    vec=C2[l]-XX[z0];src_vec=lift(C[l],vec) if use_rz else vec
                    tgt_vec=lift(X[j],vec) if use_rz else vec
                    if src_vec is None or tgt_vec is None:continue
                    grad=2*(derivative(j,tgt_vec)-derivative(i,src_vec)-sign*tau*nrow(i,src_vec))
                    grad+=(2*tau-2*sign*(src_vec@fullN[i]))*.1*dD
                    take.append(grad/weight);aim.append(min(0.,-.006-val));selected.append((typ,sign,i,j,val))
        if take:
            block=sparse.vstack(take,format='csr');factor=.14/np.sqrt(len(take))
            rows.extend([block*factor]);rhs.extend((factor*np.asarray(aim)).tolist())
        block=sparse.vstack(rows,format='csr') if rows else sparse.csr_matrix((0,3*self.width))
        return block,np.array(rhs),dD,dict(measured_diameter=D,diameter_pair=[ii,jj],ordered_pair_sites=selected)

    @measured('C_sparse_complete_metric_and_signed_principal_steps_with_moving_diameter_and_held_support')
    def solve(self,geometry,power,curve,bend,damp):
        n=len(self.z);eta=max(1.e-5,float(self.ext.max()))
        wm=self.mass*np.sqrt(.025+(self.ext/eta)**power)/np.sqrt(n)
        A=[row_scale(J,wm) for J in self.J];rhs=[-wm*e for e in self.errors]
        if not hasattr(self,'geometric_linearization'):self.geometric_linearization=self.macro(geometry)
        Jm,res,dD,meta=self.geometric_linearization
        A.append(Jm*.20);rhs.append(res*.20)
        Jalign,ralign=self.material_alignment
        A.append(.85*Jalign);rhs.append(-.85*ralign)
        for j,K in enumerate(self.Jk):
            val=self.signed[:,j];ids=np.flatnonzero(val>.84)
            if not len(ids):continue
            wt=curve*np.sqrt(np.maximum(0.,(val[ids]-.84)/max(.04,float(val.max()-.84))))/np.sqrt(len(ids))
            rows=K[ids]+sparse.csr_matrix((.1*val[ids]/self.tau)[:,None])@dD
            A.append(row_scale(rows,wt));rhs.append((.972-val[ids])*wt)
        # A material-scale second derivative regularizes the actual Cartesian change.
        T=self.gauge;rr=T@T.swapaxes(1,2)
        lap=weighted_sum(self.op[3:],(rr[:,0,0],2*rr[:,0,1],rr[:,1,1]))
        A.append(sparse.block_diag([lap*bend/np.sqrt(n)]*3,format='csr'));rhs.append(np.zeros(3*n))
        M=sparse.vstack(A,format='csr');y=np.concatenate(rhs)
        diag=np.asarray(M.multiply(M).sum(axis=0)).ravel()
        scales=1/np.sqrt(damp*damp+diag);S=sparse.diags(scales)
        W=sparse.vstack((M@S,sparse.diags(damp*scales)),format='csr')
        z=lsmr(W,np.r_[y,np.zeros(W.shape[1])],maxiter=460,atol=1.5e-8,btol=1.5e-8)
        d=(scales*z[0]).reshape(3,self.width).T
        size=np.linalg.norm(self.op[0]@d,axis=1).max()
        d*=min(1.,.37/max(size,1.e-12))
        return d.reshape(2*self.n+9,2*self.n+9,3),dict(iterations=z[2],status=z[1],initial=float(y@y),
            final_linear=float(np.sum((M@d.T.ravel()-y)**2)),maximum_original_displacement=float(size),
            coefficient_grid=self.n,spatial_unknowns=W.shape[1],rows=M.shape[0],macro=meta,
            curvature_weight=curve,bend_weight=bend,peak_power=power)
