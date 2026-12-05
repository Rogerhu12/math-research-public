"""Vary true physical height supports and material labels of one registered family, including its initial metric."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_transport_the_actual_outer_height_sections_past_two_moving_spindle_rims_and_register_the_new_surface_on_its_own_initial_metric as physical
import r939_repair_the_true_center_acceleration_after_the_donor_grafts_with_two_exact_zero_moments_at_every_normal_longitude as variations
import r939_read_sixteen_moving_center_bridges_after_lowering_the_terminal_pole_and_transporting_each_complete_physical_height_field as prior

def blend(j):
    k=min(j//4,3);t=(j-4*k)/4;v=t**3*(10-15*t+6*t*t)
    out=np.zeros(5);out[k:k+2]=[1-v,v];return out

class Modes:
    def __init__(self,body,r):
        self.body=body;self.r=r;self.lo=body.wide.ta+.015
        knots=np.r_[np.zeros(6),[.05,.12,.22,.33,.45,.58,.70,.80,.90,.96],np.ones(6)]
        self.B=BSpline(knots,np.eye(len(knots)-6),5)
        self.m=np.array([0,2,4,6,8,10]);self.size=(len(knots)-12)*len(self.m)
    def factors(self,z,t):
        U=physical.cut(self.body,t,self.r);width=U.a[0]-.009-self.lo
        if np.min(width)<=.12:raise ValueError('Inverted support window')
        x=(z-self.lo)/width;v=(x>0)&(x<1);y=np.clip(x,0.,1.)
        R=[self.B(y,nu=j)[:,3:-3]*v[:,None] for j in range(3)]
        f=U.a[2]/width;xt=-x*f;xzt=-f/width;xtt=x*(2*f*f-U.a[5]/width)
        C=np.cos(t[:,None]*self.m);S=-np.sin(t[:,None]*self.m)*self.m;CC=-C*self.m**2
        return R,(C,S,CC),1/width,xt,xzt,xtt
    def terms(self,z,t):
        (R,D,F),(C,S,V),iz,xt,izt,xtt=self.factors(z,t)
        return [[(R,C)],[(D*iz[:,None],C)],[(F*iz[:,None]**2,C)],[(D*xt[:,None],C),(R,S)],
          [(F*(iz*xt)[:,None]+D*izt[:,None],C),(D*iz[:,None],S)],
          [(F*xt[:,None]**2+D*xtt[:,None]+R,C),(D*(2*xt)[:,None],S),(R,V)]]
    def evaluate(self,z,t,c):
        M=c.reshape(-1,len(self.m))
        return np.stack([sum(np.einsum('ij,ij->i',R@M,A) for R,A in term) for term in self.terms(z,t)])
    def rows(self,z,t):
        return [sparse.csr_matrix(sum((R[:,:,None]*A[:,None,:]).reshape(len(z),self.size) for R,A in term)) for term in self.terms(z,t)]

class Bridge(physical.Bridge):
    def __init__(self,seed,P,c):
        self.__dict__.update(seed.__dict__);self.P=P;self.c=c
    def section(self,z,t):
        A=super().section(z,t)
        if np.any(self.c):A=A+self.P.evaluate(z,t,self.c)
        return A

def material(br,lab,extra,x,u):
    pulls=[]
    for c in reversed(extra):
        A,_=variations.geom.labels.material(x,u,c);pulls.append(A)
        x,u=(v[0].reshape(x.shape) for v in A)
    W,chart=prior.field(br,lab,x,u)
    for a in reversed(pulls):W=variations.geom.labels.pull(W,a)
    return W,chart

def hard_cloud(body,native,n):
    # Retain native material rows through the actual shoulder rim. Add the true
    # cap at z >= its angle-dependent port using the cap parametrization itself.
    ring=int(np.argmin(abs(native['t']-body.wide.ta)))
    rows=native['jets'][:ring+1:2,:,::max(1,len(native['u'])//n)].transpose(1,0,2,3).reshape(6,-1,3)
    no=np.cross(rows[2],rows[1]);no/=np.linalg.norm(no,axis=1)[:,None]
    t=2*np.pi*np.arange(n)/n
    # Choose height below the pole for each nonpolar circle so the elliptic
    # material cap extractor and its horizontal Gauss map remain regular.
    w,theta=np.meshgrid(np.linspace(0.,.998,35),t,indexing='ij');theta=theta.ravel()
    top=physical.cut(body,theta,.2997).a[0];z=top+(body.H-top)*w.ravel()
    h=body.sp.section(z,theta);X,N,_,_=physical.normal_data(h,z,theta)
    return (np.vstack([rows[0],X,[[0.,0.,body.H]]]),np.vstack([no,N,[[0.,0.,1.]]]))

def curvature(H):
    _,p,k,_,b,rho=H;a=np.hypot(1.,p);c=1/(a*rho);m=-b/a
    S=np.zeros((len(p),2,2));S[:,0,0]=c;S[:,0,1]=S[:,1,0]=c*m;S[:,1,1]=c*m*m-k/a**3
    return np.linalg.eigh(S)

def principal_rows(H,D,O):
    _,p,k,_,b,rho=H;a=np.hypot(1.,p);c=1/(a*rho);m=-b/a
    dc=-sparse.diags(c*p/a**2)@D[1]-sparse.diags(c/rho)@D[5]
    dm=-sparse.diags(1/a)@D[4]+sparse.diags(b*p/a**3)@D[1]
    dq=sparse.diags(1/a**3)@D[2]-sparse.diags(3*p*k/a**5)@D[1]
    out=[]
    for ray in O.transpose(2,0,1):
        t=ray[:,0]+m*ray[:,1];v=ray[:,1]
        out.append(sparse.diags(t*t)@dc+sparse.diags(2*c*t*v)@dm-sparse.diags(v*v)@dq)
    return out

def stations(A,z,t,c,P):
    H=A if not np.any(c) else A+P.evaluate(z,t,c)
    X,N,K,q=physical.normal_data(H,z,t)
    return H,X,N,K

def contacts(X,N,hard,r):
    F=len(X);co=np.array([1.,1.,-1.]);X=np.vstack((X,hard[0]));N=np.vstack((N,hard[1]));n=len(X)
    X=np.vstack((X,X*co));N=np.vstack((N,N*co));tree=cKDTree(X);out=[]
    for sg in (-1.,1.):
        _,idx=tree.query(X+sg*r*N,k=5);i=np.repeat(np.arange(len(X)),5);j=idx.ravel()
        V=X[j]-X[i];dis=np.linalg.norm(V,axis=1);use=(dis>.018)&((i%n<F)|(j%n<F));i,j,V=i[use],j[use],V[use]
        dif=V-sg*r*N[i];di=np.linalg.norm(dif,axis=1);val=r-di
        # Keep several contacts in each part of the surface instead of spending
        # every cut on rotations of a single pair near its closest point.
        cls=(i%n)//max(1,F//16);order=np.lexsort((-val,cls));q=order[np.r_[True,np.diff(cls[order])!=0]]
        take=np.unique(np.r_[q,np.argsort(val)[-24:]])
        out.append((sg,i[take],j[take],dif[take]/np.maximum(di[take,None],1e-12),val[take],n))
    return out

def contact_rows(A,z,t,P,con,r):
    F=len(t);co=np.array([1.,1.,-1.]);out=[]
    for sg,i,j,e,val,n in con:
        ends=[]
        for idx in (i,j):
            keep=idx%n<F;local=idx[keep]%n
            dx=np.zeros((len(idx),3,P.size));dn=np.zeros_like(dx)
            if len(local):
                D=P.rows(z[local],t[local]);dh,dp,ds=[D[q].toarray() for q in (0,1,3)]
                a=np.hypot(1.,A[1,local]);nz=A[1,local];cs=np.cos(t[local]);si=np.sin(t[local])
                dx[keep,0]=cs[:,None]*dh-si[:,None]*ds;dx[keep,1]=si[:,None]*dh+cs[:,None]*ds
                dn[keep,0]=(-nz*cs/a**3)[:,None]*dp;dn[keep,1]=(-nz*si/a**3)[:,None]*dp;dn[keep,2]=(-1/a**3)[:,None]*dp
            dx[idx>=n]*=co[None,:,None];dn[idx>=n]*=co[None,:,None]
            ends.append((dx,dn))
        # Penetration r-|Xj-Xi-sign*r Ni| in length units.
        out.append(-np.einsum('ni,nid->nd',e,ends[1][0]-ends[0][0]-sg*r*ends[0][1]))
    return np.vstack(out)

def selected(v,z,t,n=23):
    a=np.arccos(np.clip(abs(np.cos(t)),0,1))
    g=np.minimum(7,((z-z.min())/max(np.ptp(z),1e-9)*8).astype(int))*5+np.minimum(4,(a*10/np.pi).astype(int))
    idx=np.lexsort((-v,g));return np.unique(np.r_[idx[np.r_[True,np.diff(g[idx])!=0]],np.argsort(v)[-n:]])

def global_matrix(local,w,ns,nl):
    local=sparse.csr_matrix(local)
    if local.shape[1]==ns:local=sparse.hstack([local,sparse.csr_matrix((local.shape[0],nl))],format='csr')
    return sparse.hstack([b*local if b else sparse.csr_matrix(local.shape) for b in w],format='csr')

def solve(data,materials,coef,labels,r):
    size=data[0]['P'].size;nl=18;D=5*(size+nl);rows=[];rhs=[]
    def add(A,b,sl,weight=1.):
        A=sparse.csr_matrix(A);L=np.zeros((A.shape[0],6))
        if sl>=0:L[:,sl]=-1
        rows.append(sparse.hstack((weight*A,sparse.csr_matrix(L)),format='csr'));rhs.append(np.broadcast_to(b,(A.shape[0],))*weight)
    for f in data:
        j,P,z,t,H,hard,w=[f[k] for k in ('j','P','z','t','H','hard','weights')]
        H,X,N,K=stations(H,z,t,w@coef,P)
        con=contacts(X,N,hard,r);cv=contact_rows(H,z,t,P,con,r);vals=np.concatenate([a[4] for a in con])
        add(global_matrix(cv,w,size,nl),-vals,1)
        ids=np.unique(np.r_[selected(K[:,1],z,t),selected(-K[:,0],z,t),selected(-H[5],z,t),selected(np.linalg.norm(X,axis=1),z,t)])
        M=P.rows(z[ids],t[ids]);k,O=curvature(H[:,ids]);dK=principal_rows(H[:,ids],M,O)
        gg=lambda v:global_matrix(v,w,size,nl)
        for k_id in (0,1):
            for sg in (-1.,1.):add(gg(sg*dK[k_id]),1/r-sg*k[:,k_id],0)
        add(gg(-M[5]),H[5,ids]-.11,-1)
        for l,lim in ((0,.033),(1,.18),(3,.037)):
            for sg in (-1.,1.):add(gg(sg*M[l]),lim,-1)
        if j==0:
            wall=np.sqrt(np.maximum(0.,1.499**2-z[ids]**2))
            add(gg(M[0]),wall-H[0,ids],4)
            weak=np.flatnonzero(abs(np.cos(t))<.001)
            if len(weak):add(gg(P.rows(z[weak],t[weak])[0]),.7398-H[0,weak],4)
    tensors={};areas={}
    for j,(W,x,u,ref) in materials.items():
        f=data[j];P=f['P'];w=f['weights'];G=prior.base.earlier.gram(W).reshape(-1,2,2)
        C,_,_=variations.material_rows(W,P,0.)
        L,_=variations.geom.labels.var.angular_material(W,x,u);V=np.concatenate((C,L),axis=-1)
        dg=variations.geom.labels.var.physical_gram(W,V);tensors[j]=(G,dg,w)
        m=np.sqrt(np.linalg.det(G)).reshape(x.shape);intg=lambda f:np.trapezoid(np.mean(f,axis=1),x[:,0],axis=0)
        A=intg(m);rho=.5*np.einsum('nij,nijd->nd',np.linalg.inv(G),dg);da=intg(m[:,:,None]*rho.reshape(*x.shape,-1))
        areas[j]=(A,global_matrix(da[None,:]/A,w,size,nl))
    G0,d0,w0=tensors[0];B=np.linalg.inv(np.linalg.cholesky(G0));a0,da0=areas[0]
    for j,(G,dg,w) in tensors.items():
        if j==0:continue
        e,O=np.linalg.eigh(B@G@B.transpose(0,2,1));V=B.transpose(0,2,1)@O;logs=np.log(e)
        q=np.einsum('nip,nijd,njp->npd',V,dg,V,optimize=True)/e[:,:,None]
        q0=np.einsum('nip,nijd,njp->npd',V,d0,V,optimize=True)
        for l in (0,1):
            for sg in (-1.,1.):
                ii=np.argsort(sg*logs[:,l])[-44:]
                mat=global_matrix(q[ii,l],w,size,nl)-global_matrix(q0[ii,l],w0,size,nl)
                add(sg*mat,-sg*logs[ii,l],2)
        a,da=areas[j]
        for sg in (-1.,1.):add(sg*(da-da0),-sg*np.log(a/a0),3)
    # One weighted infinity bound on the coefficients prevents the null modes
    # of the metric from spending their full box when they do not help.
    I=sparse.eye(D,format='csr')
    for sg in (-1.,1.):add(sg*I,0.,5)
    bounds=[]
    for j in range(5):bounds.extend([(-.030,.030)]*size+([(0.,0.)] if j==0 else [(-.0016,.0016)])*nl)
    opt=linprog(np.r_[np.zeros(D),1.,21.,1.2,5.,80.,.07],A_ub=sparse.vstack(rows,format='csr'),b_ub=np.concatenate(rhs),
                bounds=bounds+[(0.,None)]*6,method='highs-ipm')
    if not opt.success:raise ArithmeticError(opt.message)
    mat=opt.x[:D].reshape(5,size+nl)
    return mat[:,:size],mat[:,size:],dict(slacks=opt.x[D:].tolist(),rows=sum(v.shape[0] for v in rows))
