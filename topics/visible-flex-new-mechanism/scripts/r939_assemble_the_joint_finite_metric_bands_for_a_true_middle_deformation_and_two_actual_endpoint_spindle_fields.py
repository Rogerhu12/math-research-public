"""Sparse finite physical bands between a moving frame and its deformed true middle surface."""
import numpy as np
from scipy import sparse
from scipy.spatial import cKDTree

import r939_reconstruct_the_scalar_radius_at_every_material_point_about_three_distinct_spatial_centers_on_the_full_meridian_spindle as ray

md,patch=ray.md,ray.patch
tr=ray.tr
cap=md.core.cap


def blend(t):
    x=float(t)
    if x<=.5:
        v=patch.smooth(2*x)
        return np.array([1-v,v,0.])
    v=patch.smooth(2*x-1)
    return np.array([0.,1-v,v])


def scale(A,c):
    return A.multiply(np.asarray(c)[:,None]).tocsr()


def columns(A,vec):
    return sparse.hstack([scale(A,vec[:,q]) for q in range(3)],format='csr')


def knots(cfg):
    edges=np.linspace(-cfg['deform_end'],cfg['deform_end'],cfg['deform_cells']+1)
    return np.r_[[edges[0]]*4,edges,[edges[-1]]*4]


def material_basis(s,u,k,na,order):
    # Omit unused derivative orders from the retained data.
    q=md.mer.Interpolator(s,u,k,na)
    nr=len(k)-5
    ids=(q.ir[:,:,None]-3)*na+q.ia[:,None,:]
    ii=np.broadcast_to(np.arange(len(s))[:,None,None],ids.shape)
    valid=(ids>=0)&(ids<(nr-6)*na)
    out=[]
    for a,b in order:
        v=q.r[a][:,:,None]*q.u[b][:,None,:]
        sel=valid & (v!=0)
        out.append(sparse.coo_matrix((v[sel],(ii[sel],ids[sel])),
                                     shape=(len(s),(nr-6)*na)).tocsr())
    return out


def mixed_basis(B,mask):
    w,ws,wu,wss,wsu,wuu=mask
    return [scale(B[0],w),scale(B[1],w)+scale(B[0],ws),
      scale(B[2],w)+scale(B[0],wu),scale(B[3],w)+2*scale(B[1],ws)+scale(B[0],wss),
      scale(B[4],w)+scale(B[1],wu)+scale(B[2],ws)+scale(B[0],wsu),
      scale(B[5],w)+2*scale(B[2],wu)+scale(B[0],wuu)]


def derivative(B,v,first=1):
    return scale(B[first],v[:,0])+scale(B[first+1],v[:,1])


class Frame:
    def __init__(self,model,cfg,t,s,u,Y,M,J,G,poles,normals,base):
        self.t,self.s,self.u,self.Y,self.J,self.p,self.n=t,s,u,Y,J,poles,normals
        self.M=M
        self.w=blend(t)
        self.base=base
        self.dim=base[0].shape[1]
        vals=Y.copy();vals[0]-=np.array([2433437,-159725,-75724])/1048576.
        self.mask=patch.taper(patch.square(vals),cfg['initial_mask_flat']**2,cfg['initial_mask_stop']**2)
        self.ref=material_basis(M[:,0],M[:,1],knots(cfg),cfg['deform_angles'],[(1,0),(0,1)])
        pref=[]
        for ids in np.array_split(np.arange(len(s)),int(np.ceil(len(s)/650))):
            pref.append(cap.tangent(model.read(.5,M[ids,0],M[ids,1])))
        self.anchorP=np.concatenate(pref)@J
        self.P=cap.tangent(Y)
        self.H=tr(J)@G@J
        self.anchor_res=float(np.max(abs(tr(self.anchorP)@self.anchorP-self.H)))
        if self.anchor_res>2e-7:
            raise ArithmeticError(f'raw induced reference field mismatch: {self.anchor_res}')
        self.C=tr(np.linalg.inv(np.linalg.cholesky(self.H)))

    def vector(self,x):
        return np.asarray(x).reshape(3,3,self.dim).transpose(0,2,1)

    def moved(self,x,orders):
        c=self.vector(x)
        unmasked=self.w[1]*c[1]+self.w[2]*c[2]
        direct=np.stack([B@c[0] for B in self.base[:max(orders)+1]]) if self.w[0]!=0 else None
        deriv=[]
        for j in orders:
            delta=self.base[j]@unmasked
            if direct is not None:
                v=direct[j]*self.mask[0,:,None]
                if j==1 or j==2:v+=direct[0]*self.mask[j,:,None]
                if j==3:v+=2*direct[1]*self.mask[1,:,None]+direct[0]*self.mask[3,:,None]
                if j==4:v+=direct[1]*self.mask[2,:,None]+direct[2]*self.mask[1,:,None]+direct[0]*self.mask[4,:,None]
                if j==5:v+=2*direct[2]*self.mask[2,:,None]+direct[0]*self.mask[5,:,None]
                delta+=self.w[0]*v
            deriv.append(self.Y[j]+delta)
        return np.stack(deriv)

    def tangents(self,x):
        c=self.vector(x)
        P=self.moved(x,(1,2)).transpose(1,2,0)
        D=np.stack([B@c[1] for B in self.ref],axis=-1)
        return P,self.anchorP+D@self.J

    def sparse_source(self,ids,terms):
        B=[m[ids] for m in self.base]
        B0=mixed_basis(B,self.mask[:,ids]) if self.w[0]!=0 else B
        blocks=[]
        for weight,base in zip(self.w,(B0,B,B)):
            if weight==0:
                blocks.append(sparse.csr_matrix((len(ids),3*self.dim)))
            else:
                out=sparse.csr_matrix((len(ids),3*self.dim))
                for selector,vec in terms:
                    out+=columns(selector(base),weight*vec)
                blocks.append(out)
        return sparse.hstack(blocks,format='csr')

    def sparse_anchor(self,ids,v,vec):
        z=(self.J[ids]@v[:,:,None])[:,:,0]
        B=derivative([m[ids] for m in self.ref],z,0)
        zero=sparse.csr_matrix((len(ids),3*self.dim))
        return sparse.hstack([zero,columns(B,vec),zero],format='csr')

    def bands(self,x,eps,nrows):
        P,Q=self.tangents(x)
        P0=self.P;Q0=self.anchorP
        rows=[];bounds=[]
        for side in (-1,1):
            if side>0:
                M=tr(P)@P-(1+eps)*(tr(Q0)@Q+tr(Q)@Q0-tr(Q0)@Q0)
            else:
                M=(1-eps)*(tr(Q)@Q)-(tr(P0)@P+tr(P)@P0-tr(P0)@P0)
            eig,axis=np.linalg.eigh(tr(self.C)@M@self.C)
            ids=np.argsort(eig[:,-1])[-nrows:]
            v=(self.C[ids]@axis[ids,:,1,None])[:,:,0]
            vcol=v[:,:,None]
            src=2*((P[ids] if side>0 else -P0[ids])@vcol)[:,:,0]
            anc=2*((-(1+eps)*Q0[ids] if side>0 else (1-eps)*Q[ids])@vcol)[:,:,0]
            D=self.sparse_source(ids,[(lambda b:derivative(b,v),src)])+self.sparse_anchor(ids,v,anc)
            rows.append(D);bounds.append(D@x-eig[ids,-1])
        return rows,bounds

    def geometry(self,r,cfg):
        vals,V,P,I,N=md.core.prev.shape.principal(self.Y)
        rows=[];rhs=[]
        for q,sg in ((0,-1),(1,1)):
            value=sg*vals[:,q]
            ids=np.unique(np.r_[np.argsort(value)[-cfg['shape_peak_rays']:],
                      np.flatnonzero(value>cfg['shape_peak_start'])[::cfg['shape_peak_stride']]])
            ids=ids[value[ids]>cfg['shape_peak_floor']]
            if not len(ids):continue
            v=V[ids,:,q];a,b=v.T;Y=self.Y[:,ids]
            pv=(P[ids]@v[:,:,None])[:,:,0]
            yvv=a[:,None]**2*Y[3]+2*(a*b)[:,None]*Y[4]+b[:,None]**2*Y[5]
            t=np.linalg.solve(I[ids],tr(P[ids])@yvv[:,:,None])[:,:,0]
            def cov(base):
                return scale(base[3],a*a)+2*scale(base[4],a*b)+scale(base[5],b*b)-derivative(base,t)
            rows.append(self.sparse_source(ids,[(cov,sg*N[ids]),(lambda base:derivative(base,v),-2*value[ids,None]*pv)]))
            rhs.append(np.maximum(cfg['max_k'],value[ids]+1e-7)-value[ids])
        if self.p is not None:
            _,X,n=md.core.prev.prev.elastic.balls.frame(self.Y,self.p,self.n)
            ds,js=cKDTree(X-r*n).query(X+r*n,k=2)
            i=np.arange(len(X));m=(js[:,0]==i).astype(int)
            j=js[i,m];dist=ds[i,m]
            a=np.argsort(dist)[:cfg['shape_peak_rays']];b=j[a];d=dist[a]
            if d.min()<1e-10:raise ArithmeticError('coincident selected centers')
            V=(X[a]+r*n[a]-X[b]+r*n[b])/d[:,None]
            row=sparse.csr_matrix((len(a),9*self.dim))
            for idx,sg in ((a,-1),(b,1)):
                ii=np.flatnonzero(idx<len(self.s))
                if not len(ii):continue
                jj=idx[ii];tang=np.linalg.solve(I[jj],tr(P[jj])@V[ii,:,None])[:,:,0]
                m=self.sparse_source(jj,[(lambda base:base[0],sg*V[ii]),
                                       (lambda base:derivative(base,tang),r*N[jj])])
                lift=sparse.csr_matrix((np.ones(len(ii)),(ii,np.arange(len(ii)))),shape=(len(a),len(ii)))
                row+=lift@m
            rows.append(row);rhs.append(np.maximum(0,2*r-d)-(2*r-d))
        return rows,rhs

    def read(self,x,r,balls=False):
        P,Q=self.tangents(x)
        C=tr(np.linalg.inv(np.linalg.cholesky(tr(Q)@Q)))
        vals=np.linalg.eigvalsh(tr(C)@tr(P)@P@C)-1
        i,j=np.unravel_index(np.argmax(abs(vals)),vals.shape)
        y=self.moved(x,range(6));k=md.core.prev.shape.principal(y)[0]
        a,b=np.unravel_index(np.argmax(abs(k)),k.shape)
        gap=None
        if balls and self.p is not None:gap=float(md.core.prev.prev.pair_gap(y,self.p,self.n,r))
        return dict(e=float(abs(vals[i,j])),signed_e=float(vals[i,j]),point=[self.t,float(self.s[i]),float(self.u[i])],
            k=float(abs(k[a,b])),k_point=[self.t,float(self.s[a]),float(self.u[a]),float(k[a,b])],ball=gap)
