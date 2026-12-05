"""Finite Cartesian changes stay in the same ball through a positive material partition."""
import numpy as np
from fractions import Fraction as F
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist
import r938_change_the_world_position_using_the_variations_of_both_harmonic_boundary_fluxes_and_the_marked_annular_metric as geom

def unit(x):
    return x/max(np.linalg.norm(x),1e-15)

class Partition:
    def __init__(self,L,opts,stage):
        self.L=L;self.nang=opts['angular_counts'][stage%len(opts['angular_counts'])]
        self.shift=(stage%2)*np.pi/self.nang
        k=np.asarray(opts['knots'])*L
        self.lo,self.hi=k[0],k[-1]
        self.k=np.r_[[k[0]]*4,k[1:-1],[k[-1]]*4];self.count=len(self.k)-4
        self.spline=BSpline(self.k,np.eye(self.count),3,extrapolate=False)
        self.radial=list(range(3,self.count-3))
        self.groups=[(i,j) for i in self.radial for j in range(self.nang)]

    def radial_values(self,s):
        inside=((s>self.lo)&(s<self.hi))[...,None]
        return [self.spline(np.clip(s,self.lo,self.hi),nu=k)*inside for k in (0,1,2)]

    def angular_values(self,u,j):
        width=2*np.pi/self.nang
        q=np.angle(np.exp(1j*(u-j*width-self.shift)))/width;x=abs(q);s=np.sign(q);y=np.maximum(2-x,0)
        return [np.where(x<1,2/3-q*q+.5*x**3,y**3/6),
                np.where(x<1,-2*q+1.5*q*x,-s*y**2/2)/width,
                np.where(x<1,-2+3*x,y)/width**2]

    def jets(self,v,u,group):
        i,j=group;r,s,t=[z[...,i] for z in v];p,q,b=self.angular_values(u,j)
        return np.stack((r*p,s*p,r*q,t*p,s*q,r*b))

def column(W,b,point,weight=1.):
    h=b[...,None];V=point-weight*W[0]
    out=[h[0]*V,h[1]*V-weight*h[0]*W[1],h[2]*V-weight*h[0]*W[2]]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        out.append(h[k]*V-weight*(h[i]*W[j]+h[j]*W[i]+h[0]*W[k]))
    return np.stack(out)

def apply(W,s,u,part,groups,anchors,weights):
    vs=part.radial_values(s);out=W.copy()
    for group,c,q in zip(groups,weights,anchors):
        if c.sum()>0:out+=column(W,part.jets(vs,u,group),c@q,c.sum())
    return out

def exact_budget(weights,anchors,center,radius):
    rr=F(float(radius))**2;maximum=F(0);outside=0
    for c,points in zip(weights,anchors):
        cs=list(map(lambda v:F(float(v)),c))
        if min(cs)<0 or sum(cs)>1:raise ValueError('Invalid positive material partition')
        maximum=max(maximum,sum(cs))
        for p in points:
            val=sum((F(float(x))-F(float(z)))**2 for x,z in zip(p,center))
            if val>rr:outside+=1
    if outside:raise ValueError('An anchor falls outside the physical ball')
    return dict(maximum_weight_upper=np.nextafter(float(maximum),np.inf),all_anchors_inside=True)

def routes(W,r,count):
    X=W[0];ids=np.unique(np.rint(np.linspace(0,len(X)-1,9)).astype(int));Q=X[ids]
    edges=[]
    for v,w in zip(Q,Q[1:]):
        d=cdist(v,w);edges.append(np.where(d<2*r,2*r*np.arcsin(np.minimum(.9999999999999999,d/(2*r))),np.inf))
    out=[];n=Q.shape[1]
    for reverse in (False,True):
        costs=[v.T for v in edges[::-1]] if reverse else edges
        for sector in range(count):
            v=np.where(np.arange(n)*count//n==sector,0.,np.inf);parents=[]
            for M in costs:
                z=v[:,None]+M;j=z.argmin(axis=0);parents.append(j);v=z[j,np.arange(n)]
            j=int(np.argmin(v))
            if not np.isfinite(v[j]):continue
            path=[j];value=float(v[j])
            for q in parents[::-1]:path.append(int(q[path[-1]]))
            if not reverse:path.reverse()
            index=ids*n+path
            if any(np.array_equal(index,p[0]) for p in out):continue
            xx=X.reshape(-1,3)[index];d=np.diff(xx,axis=0);dist=np.linalg.norm(d,axis=1)
            units=d/np.maximum((dist*np.sqrt(1-(dist/(2*r))**2))[:,None],1e-15)
            out.append((index,units,value))
    if not out:raise ValueError('No conditional short-edge route on the actual grid')
    return out

class Rows:
    def __init__(self,grids,coords,metric,hard,r,pr,Lref,opts):
        W=grids[0];flat=W.reshape(6,-1,3);self.Lref=Lref;self.r=r
        X=flat[0];s,u=coords[0];self.path=routes(W,pr,opts['sectors'])
        pts=[];wts=[]
        self.kcases=[];lv=[]
        for grid,(ss,uu) in zip(grids,coords):
            C,N,P,K,V=geom.curvature(grid);ix=np.argsort(-abs(K).max(axis=1))[:opts['curvature_rows']]
            ik=np.argmax(abs(K[ix]),axis=1);sub=grid.reshape(6,-1,3)[:,ix]
            sc=ss.ravel()[ix];uc=uu.ravel()[ix];case=geom.curvature(sub)
            self.kcases.append((sub,sc,uc,ik,case));lv.extend(K[ix,ik])
            pts.extend(zip(sc,uc));wts.extend([1/len(ix)]*len(ix))
        self.k=np.array(lv)
        Ji,U,scale=metric
        eig,V=np.linalg.eigh(U@np.swapaxes(U,1,2));logs=.5*np.log(eig)
        im=np.argsort(-abs(logs).max(axis=1))[:opts['metric_rows']];jm=np.argmax(abs(logs[im]),axis=1)
        self.m=logs[im,jm];self.mcase=(flat[:,im],s.ravel()[im],u.ravel()[im],Ji[im],U[im],scale[im],V[im,:,jm],eig[im,jm])
        pts.extend(zip(s.ravel()[im],u.ravel()[im]));wts.extend([.6/len(im)]*len(im))
        pix=np.unique(np.concatenate([p[0] for p in self.path]));self.pathmap=[(np.searchsorted(pix,k),e) for k,e,_ in self.path]
        self.pcase=(flat[:,pix],s.ravel()[pix],u.ravel()[pix]);self.p=1-np.array([z[2] for z in self.path])/Lref
        pts.extend(zip(self.pcase[1],self.pcase[2]));wts.extend([.85/len(pix)]*len(pix))
        N=geom.curvature(W)[1];Y=np.vstack((X,hard[0]));normals=np.vstack((N,hard[1]))
        flip=np.array([1.,1.,-1.]);Z=np.vstack((Y,Y*flip));nn=np.vstack((normals,normals*flip))
        tree=cKDTree(Z);np0=len(Y);contact=[]
        for sg in (-1,1):
            centers=Z+sg*r*nn
            dd,j=tree.query(centers,k=5);valid=np.linalg.norm(Z[j]-Z[:,None,:],axis=-1)>1e-10
            scores=np.where(valid,dd,np.inf);idx=scores.argmin(axis=1);ds=scores[np.arange(len(Z)),idx]
            jj=j[np.arange(len(Z)),idx];pen=1-ds/r
            for i in np.argsort(-pen)[:opts['contact_rows']]:
                t=jj[i];contact.append((int(i),int(t),sg,(Z[t]-centers[i])/max(ds[i],1e-13),pen[i]))
        self.b=np.array([q[4] for q in contact]);cids=np.unique([j%np0 for q in contact for j in q[:2] if j%np0<len(X)])
        self.bcase=(flat[:,cids],s.ravel()[cids],u.ravel()[cids])
        pts.extend(zip(self.bcase[1],self.bcase[2]));wts.extend([1/max(1,len(cids))]*len(cids))
        self.selection=(np.array(pts),np.array(wts));self.shape=geom.curvature(self.bcase[0]) if len(cids) else None
        self.contacts=[]
        for i,t,sg,v,_ in contact:
            def gather(j):return (int(np.searchsorted(cids,j%np0)) if j%np0<len(X) else -1,flip if j>=np0 else np.ones(3))
            self.contacts.append((gather(i),gather(t),sg,v))

    def values(self):
        return [self.r*self.k,self.m,self.b,self.p]

    def prep(self,part,group):
        def b(s,u):return part.jets(part.radial_values(s),u,group)
        return [b(v[1],v[2]) for v in self.kcases]+[b(t[1],t[2]) for t in (self.mcase,self.bcase,self.pcase)]

    def variation(self,anchor,bas,L):
        dk=[]
        for (W,s,u,idx,data),B in zip(self.kcases,bas):
            dW=column(W,B,anchor);dk.extend(geom.dcurv(data,dW)[np.arange(len(idx)),idx])
        W,s,u,Ji,U,scale,v,eig=self.mcase
        dW=column(W,bas[-3],anchor);dP=np.stack((L*dW[1],dW[2]),axis=1)
        dU=(np.swapaxes(Ji,1,2)@dP)*scale[:,:,None]
        dm=np.sum(np.einsum('ni,nij->nj',v,U)*np.einsum('ni,nij->nj',v,dU),axis=1)/eig
        dW=column(self.bcase[0],bas[-2],anchor);db=[]
        if self.shape is not None:
            C,N=self.shape[:2];raw=np.cross(dW[2],C[1])+np.cross(C[2],dW[1])
            dn=(raw-N*(raw*N).sum(axis=1)[:,None])/np.linalg.norm(np.cross(C[2],C[1]),axis=1)[:,None]
        for (i,fi),(j,fj),sg,vv in self.contacts:
            vec=np.zeros(3)
            if i>=0:vec-=fi*(dW[0,i]+sg*self.r*dn[i])
            if j>=0:vec+=fj*dW[0,j]
            db.append(-vv@vec/self.r)
        dp=column(self.pcase[0],bas[-1],anchor)[0]
        path=[-np.sum(units*np.diff(dp[idx],axis=0))/self.Lref for idx,units in self.pathmap]
        return [self.r*np.array(dk),dm,np.array(db),np.array(path)]

def step(W,coords,part,rows,center,radius,opts):
    p,w=rows.selection;rb=part.radial_values(p[:,0]);priority=[]
    for group in part.groups:
        i,j=group;v=rb[0][:,i]*part.angular_values(p[:,1],j)[0]
        priority.append(float(w@v))
    ids=np.argsort(-np.array(priority))[:opts['groups']]
    s,u=coords;gr=[];anchors=[];jac=[[] for _ in range(4)];surface=geom.curvature(W);C,N,P=surface[:3]
    for j in ids:
        group=part.groups[j];i,k=group;sg=np.mean(part.k[i+1:i+4]);ug=part.shift+2*np.pi*k/part.nang
        idx=int(np.argmin(((s-sg)/part.L)**2+(.22*np.angle(np.exp(1j*(u-ug))))**2))
        x=C[0,idx];t=unit(P[idx,0]);v=unit(np.cross(N[idx],t))
        base=rows.prep(part,group);dense=[]
        for direction,size in ((N[idx],.23),(-N[idx],.23),(t,.15),(-t,.15),(v,.15),(-v,.15)):
            trial=x+size*direction-center
            q=center+trial*min(1.,(radius-1.e-5)/max(np.linalg.norm(trial),1e-15));dense.append(q)
            for arr,jc in zip(jac,rows.variation(q,base,part.L)):arr.append(jc)
        anchors.append(dense);gr.append(group)
    anchors=np.array(anchors);n=6*len(gr)
    objective=np.r_[np.full(n,.00006),opts['weights']]
    con=[];rhs=[]
    for j,(Fj,y) in enumerate(zip(jac,rows.values())):
        D=np.asarray(Fj).T;target=1. if j==0 else 0.
        signs=(1.,-1.) if j<2 else (1.,)
        for sign in signs:
            m=np.zeros((len(y),n+4));m[:,:n]=sign*D;m[:,n+j]=-1.;con.append(m);rhs.extend(target-sign*y)
        active=np.sign(y) if j<2 else np.ones(len(y))
        objective[:n]+=.05*opts['weights'][j]*np.mean(active[:,None]*D,axis=0)
    S=np.zeros((len(gr),n+4))
    for i in range(len(gr)):S[i,6*i:6*i+6]=1.
    con.append(S);rhs.extend([opts['mass_limit']]*len(gr))
    res=linprog(objective,A_ub=csr_matrix(np.vstack(con)),b_ub=rhs,bounds=[(0,opts['mass_limit'])]*n+[(0,None)]*4,method='highs')
    if not res.success:raise ArithmeticError(res.message)
    c=res.x[:n].reshape(-1,6)
    return gr,anchors,c,dict(controls=n,rows=len(rhs),lp_epigraphs=res.x[n:].tolist(),base_extrema=[float(abs(x).max()) for x in rows.values()],
                         selected_groups=gr,base_routes=[p[2] for p in rows.path],maximum_group_mass=float(c.sum(axis=1).max()))
