"""Fixed integral markings, two harmonic coordinates and their physical shape derivative."""
from collections import defaultdict
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse.linalg import splu


def cross2(a,b):
    return a[...,0]*b[...,1]-a[...,1]*b[...,0]


def bezout(a,b):
    r,s,t=abs(int(a)),1,0
    rr,ss,tt=abs(int(b)),0,1
    while rr:
        q=r//rr
        r,rr,s,ss,t,tt=rr,r-q*rr,ss,s-q*ss,tt,t-q*tt
    return r,s*(1 if a>=0 else -1),t*(1 if b>=0 else -1)


def tree(edges,ids,n):
    i,j=edges.T
    graph=sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[i,j],np.r_[j,i])),shape=(n,n))
    order,parent=breadth_first_order(graph,0,return_predecessors=True)
    if len(order)!=n:raise ArithmeticError("The primal or complementary dual graph is disconnected")
    lookup={tuple(sorted(edge)):int(k) for edge,k in zip(edges,ids)}
    parentedge=np.full(n,-1,int)
    for v in order[1:]:parentedge[v]=lookup[tuple(sorted((v,parent[v])))]
    return order,parent,parentedge


def raw_forms(m,co):
    loc=m.sign[:,:,None]*co[m.eid]
    return (loc[:,0,:,None]*m.grad[:,None,1,:]-
            loc[:,2,:,None]*m.grad[:,None,2,:])


def marking(m,core,D,segments):
    if m.euler!=0:raise ValueError("A genus-one mesh is required")
    attempts=[]
    for off,width in ((.173,.035),(.317,.045),(.459,.055),(.119,.065)):
        be,curl,bad=m.cocycle(core,width*D,off,segments)
        attempts.append((off,width,curl,bad))
        if curl==0 and np.any(be):break
    else:raise ArithmeticError("All physical collar cuts failed closure")
    e=m.edges;ids=np.arange(len(e))
    order,parent,pe=tree(e,ids,len(m.p))
    pot=np.zeros(len(m.p),int)
    for v in order[1:]:
        k=pe[v];p=parent[v]
        pot[v]=pot[p]+(1 if v>p else -1)*be[k]
    b=be-pot[e[:,1]]+pot[e[:,0]]
    slots=np.argsort(m.eid.ravel()).reshape(-1,2)
    dual=slots//3
    take=np.ones(len(e),bool);take[pe[order[1:]]]=False
    do,dp,de=tree(dual[take],ids[take],len(m.f))
    take[de[do[1:]]]=False
    free=np.flatnonzero(take)
    if len(free)!=2:raise ArithmeticError("Tree-cotree did not leave two integral generators")
    g,x,y=bezout(*b[free])
    if g!=1:raise ArithmeticError("The physical longitude-dual cut is not primitive")
    z=np.zeros(len(e),np.int64);z[free]=[y,-x]
    div=np.sum(m.sign*z[m.eid],axis=1)
    for v in do[:0:-1]:
        k=de[v];p=dp[v]
        side=0 if dual[k,0]==v else 1
        sign=m.sign.ravel()[slots[k,side]]
        z[k]=-div[v]*sign
        div[p]+=div[v];div[v]=0
    co=np.stack((z,be),axis=1)
    if np.any(np.sum(m.sign[:,:,None]*co[m.eid],axis=1)):
        raise ArithmeticError("A reconstructed companion cochain is not closed")
    raw=raw_forms(m,co)
    wedge=float(np.sum(m.area*np.einsum("fi,fi->f",m.normal,np.cross(raw[:,0],raw[:,1]))))
    if abs(abs(wedge)-1)>2.e-7:raise ArithmeticError("Integral intersection verification failed")
    if wedge>0:co[:,0]*=-1
    return co,dict(attempts=attempts,unoriented_wedge=wedge,free_edges=free.tolist(),
                   integer_coordinates_of_B=b[free].tolist(),physical_period=m.core_cycle(be,core))


class Chart:
    def __init__(self,m,co,positive=False):
        self.m,self.co,self.positive=m,co,positive
        a,b=m.edges.T;nv=len(m.p)
        kw=m.area[:,None,None]*(m.grad@m.grad.transpose(0,2,1))
        rr=np.broadcast_to(m.f[:,:,None],kw.shape)
        cc=np.broadcast_to(m.f[:,None,:],kw.shape)
        L=sparse.coo_matrix((kw.ravel(),(rr.ravel(),cc.ravel())),shape=(nv,nv)).tocsr()
        raw=raw_forms(m,co)
        if positive:
            ew=-np.asarray(L[a,b]).ravel()
            ew=np.maximum(ew,1.e-3*np.median(ew[ew>0]))
            ix=np.arange(len(a))
            d=sparse.coo_matrix((np.r_[-np.ones(len(a)),np.ones(len(a))],
                (np.r_[ix,ix],np.r_[a,b])),shape=(len(a),nv)).tocsr()
            L=d.T@d.multiply(ew[:,None]);rhs=-(d.T@(ew[:,None]*co))
        else:
            rhs=self.scatter(-m.area[:,None,None]*np.einsum('fic,fac->fia',m.grad,raw))
        self.fac=splu(L[1:,1:].tocsc())
        self.phi=np.zeros((nv,2));self.phi[1:]=self.fac.solve(rhs[1:])
        self.resid=np.linalg.norm(L@self.phi-rhs,axis=0)/np.maximum(np.linalg.norm(rhs,axis=0),1.e-30)
        self.forms=raw+np.einsum('fia,fic->fac',self.phi[m.f],m.grad)
        energy=np.einsum('f,fac,fbc->ab',m.area,self.forms,self.forms)
        self.energy=energy;self.P=float(energy[1,1]);self.Q=-float(energy[0,1])
        self.invgram=self.forms@self.forms.transpose(0,2,1)
        self.lam=self.invgram[:,1,1]
        edge=co+self.phi[b]-self.phi[a]
        loc=m.sign[:,:,None]*edge[m.eid]
        # Individual face lifts may differ by integer vectors on common edges.
        v0=self.phi[m.f[:,0]]%1.
        self.uv=np.stack((v0,v0+loc[:,0],v0-loc[:,2]),axis=1)
        self.jac=cross2(self.uv[:,1]-v0,self.uv[:,2]-v0)/m.double
        self.degree=float(m.area@self.jac)
        self.home=(bool(np.all(self.jac<0)) and abs(self.degree+1)<1.e-7)
        self.nodal_weight=self.scatter(np.broadcast_to(m.area[:,None],m.f.shape))
        self.logv=self.node_average(np.log(np.maximum(self.lam,1.e-300)))
        self.invA=None
        if self.home:
            A=(self.uv[:,1:]-v0[:,None]).transpose(0,2,1)
            self.invA=np.linalg.inv(A)
            # Inverse directly from physical face basis, avoiding cancellation in a covector Gram determinant.
            dp=(m.p[m.f[:,1:]]-m.p[m.f[:,:1]]).transpose(0,2,1)
            dF=dp@self.invA
            self.gram=dF.transpose(0,2,1)@dF
            self.flatgrad=np.einsum('fi,fij->fj',self.logv[m.f[:,1:]]-self.logv[m.f[:,:1]],self.invA)
        self.bins=None

    def scatter(self,vals):
        m=self.m;out=np.zeros((len(m.p),)+vals.shape[2:])
        np.add.at(out,m.f.ravel(),vals.reshape((m.f.size,)+vals.shape[2:]))
        return out

    def node_average(self,v):
        return self.scatter(np.broadcast_to((self.m.area*v)[:,None],self.m.f.shape))/self.nodal_weight

    def stats(self):
        return dict(positive_graph=self.positive,P=self.P,Q=self.Q,energy=self.energy.tolist(),
             harmonic_defect_det=float(np.linalg.det(self.energy)-1),residual=self.resid.tolist(),
             signed_degree=self.degree,nonnegative_faces=int(sum(self.jac>=0)),homeomorphism_test=self.home,
             jacobian_quantiles=np.quantile(self.jac,[0,.001,.5,.999,1]).tolist(),
             face_metric_scale_quantiles=np.quantile(self.lam,[0,.001,.5,.999,1]).tolist())

    def differential(self,W):
        if self.positive:raise ValueError("Harmonic derivative needs the harmonic solve")
        m=self.m
        dw=W[m.f]-W[m.f[:,:1]]
        B=np.einsum('fic,fij->fcj',dw,m.grad)
        sym=B+B.transpose(0,2,1);div=np.trace(B,axis1=1,axis2=2)
        C=div[:,None,None]*np.eye(3)-sym
        Ch=np.einsum('fij,faj->fai',C,self.forms)
        rhs=self.scatter(-m.area[:,None,None]*np.einsum('fij,faj->fia',m.grad,Ch))
        dphi=np.zeros_like(self.phi);dphi[1:]=self.fac.solve(rhs[1:])
        dE=np.einsum('f,fai,fbi->ab',m.area,self.forms,Ch)
        db=np.einsum('fi,fij->fj',dphi[m.f,1],m.grad)
        b=self.forms[:,1]
        dl=(2*np.einsum('fi,fi->f',b,db)-np.einsum('fi,fij,fj->f',b,sym,b))/np.maximum(self.lam,1.e-300)
        log=np.log(np.maximum(self.lam,1.e-300))
        dlogv=self.scatter(m.area[:,None]*(dl[:,None]+div[:,None]*(log[:,None]-self.logv[m.f])))/self.nodal_weight
        return dE,dphi,dlogv,dl

    def prepare_bins(self,nb=40):
        if not self.home:raise ValueError("The flat chart has an orientation failure")
        self.nb=nb
        self.bins=defaultdict(list)
        for i,uv in enumerate(self.uv):
            lo=np.floor(uv.min(axis=0)*nb-1.e-10).astype(int)
            hi=np.floor(uv.max(axis=0)*nb+1.e-10).astype(int)
            if np.max(hi-lo)>3*nb:raise ValueError("An unbounded lift cannot be indexed safely")
            for k in range(lo[0],hi[0]+1):
                for j in range(lo[1],hi[1]+1):
                    self.bins[(k%nb,j%nb)].append((i,k//nb,j//nb))

    def locate(self,q):
        if self.bins is None:self.prepare_bins()
        q=np.remainder(np.asarray(q),1.);q[q>=1.]=0.
        face=np.full(len(q),-1,int);bary=np.zeros((len(q),3));ambig=0
        groups=defaultdict(list)
        for i,key in enumerate(np.floor(q*self.nb).astype(int)):groups[tuple(key)].append(i)
        for key,ii in groups.items():
            pool=self.bins.get(key)
            if not pool:continue
            rows=np.unique(np.asarray(pool),axis=0);fi=rows[:,0];offset=rows[:,1:]
            for start in range(0,len(ii),128):
                ids=np.asarray(ii[start:start+128],int)
                part=q[ids,None]+offset[None]-self.uv[fi,0]
                t=np.einsum('cij,ncj->nci',self.invA[fi],part)
                bc=np.concatenate((1.-t.sum(axis=2,keepdims=True),t),axis=2)
                slack=bc.min(axis=2)
                ambig+=int(np.count_nonzero((slack>2.e-9).sum(axis=1)>1))
                j=np.argmax(slack,axis=1);l=np.arange(len(ids));good=slack[l,j]>=-2.e-9
                face[ids[good]]=fi[j[good]];bary[ids[good]]=bc[l[good],j[good]]
        if np.any(face<0) or ambig:
            raise ArithmeticError(f"Flat chart inverse missing {sum(face<0)} points or multicovered {ambig} interiors")
        return face,bary

    def flat_values(self,q):
        fi,bc=self.locate(q);vv=self.m.f[fi]
        return fi,bc,np.einsum('ni,nij->nj',bc,self.m.p[vv]),np.sum(bc*self.logv[vv],axis=1)
