"""Finite physical curvature cones and a pair of ordered material shears with independent narrow collar controls."""
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r939_move_the_true_physical_outer_sections_and_both_material_labels_of_all_polar_frames_against_the_same_changing_initial_metric_and_two_ordered_balls as old

class Space(old.Modes):
    def __init__(self,body,r):
        super().__init__(body,r)
        self.knots=np.r_[np.zeros(6),[.008,.026,.064,.135,.23,.345,.49,.63,.745,.85,.932,.975],np.ones(6)]
        self.B=BSpline(self.knots,np.eye(len(self.knots)-6),5)
        self.m=np.array([0,2,4,6,8,10,2,4])
        self.phase=np.r_[np.zeros(6),[-np.pi/2]*2];self.size=(len(self.knots)-12)*len(self.m)
    def factors(self,z,t):
        R,_,iz,xt,izt,xtt=super().factors(z,t);ph=t[:,None]*self.m+self.phase
        C=np.cos(ph);S=-np.sin(ph)*self.m
        return R,(C,S,-C*self.m**2),iz,xt,izt,xtt

class Body(old.physical.Bridge):
    def __init__(self,body,P,c):
        self.__dict__.update(body.__dict__);self.seed=body;self.P=P;self.c=c
    def section(self,z,t):
        H=self.seed.section(z,t)
        return H if not np.any(self.c) else H+self.P.evaluate(z,t,self.c)

class Labels:
    def __init__(self):
        # These knots have finite positive gaps on both genuine hard material rims.
        self.lo=.00055;self.hi=.99955;t=np.r_[[self.lo]*6,[.003,.008,.019,.045,.10,.20,.36,.55,.74,.88,.954,.982,.994], [self.hi]*6]
        self.t=t;self.B=BSpline(t,np.eye(len(t)-6),5)
        self.m=np.array([0,2,2,4,4]);self.phase=np.array([0,0,-np.pi/2,0,-np.pi/2])
        self.nr=len(t)-12;self.side=self.nr*len(self.m);self.size=2*self.side
    def raw(self,x,u):
        x=np.ravel(x);u=np.ravel(u);ok=(x>self.lo)&(x<self.hi)
        v=np.clip(x,self.lo,self.hi);B=[self.B(v,nu=i)[:,3:-3]*ok[:,None] for i in range(3)]
        p=u[:,None]*self.m+self.phase;C=np.cos(p);S=-np.sin(p)*self.m
        def cross(b,c):return (b[:,:,None]*c[:,None,:]).reshape(len(v),self.side)
        return [cross(b,a) for b,a in ((B[0],C),(B[1],C),(B[0],S),(B[2],C),(B[1],S),(B[0],-C*self.m**2))]
    def margin(self,c):
        a=c.reshape(2,self.nr,-1)
        A=np.pad(a[0],((3,3),(0,0)));D=5*np.diff(A,axis=0)/(self.t[6:-1]-self.t[1:-6])[:,None]
        # The zero harmonic carries its true sign; other harmonics have absolute value at most one.
        return [float(1+np.min(D[:,0]-np.sum(abs(D[:,1:]),axis=1))),float(1-np.max(np.sum(abs(a[1])*self.m,axis=1)))]
    def map(self,x,u,c):
        if min(self.margin(c))<.07:raise ArithmeticError('A material shear lacks a positive global derivative bound')
        v=x.ravel();t=u.ravel();dc,du=np.split(c,2)
        P=old.physical.J;w=old.physical.w
        xx=P.array(np.stack([g@dc for g in self.raw(v,t)]))+P(v,1.,0.)
        v2=float(0)+xx.a[0];b=[q@du for q in self.raw(v2,t)]
        uu=P(t,0.,1.)+w.pull(*b,xx,P(t,0.,1.))
        return np.stack([xx.a,uu.a])
    def cols(self,W,x,u):
        Y=W.reshape(6,-1,3);b,bt,bu=self.raw(x,u)[:3]
        a=[]
        for j,(t,v) in enumerate(((3,4),(4,5))):
            V=Y[j+1]
            a.append(np.stack([V[:,:,None]*b[:,None,:],Y[t,:,:,None]*b[:,None,:]+V[:,:,None]*bt[:,None,:],
                       Y[v,:,:,None]*b[:,None,:]+V[:,:,None]*bu[:,None,:]]))
        return np.concatenate(a,axis=-1)

def actual(br,lab,original,new,L,x,u):
    layers=[]
    for c in reversed(new):
        A=L.map(x,u,c);layers.append(A);x,u=[k[0].reshape(x.shape) for k in A]
    W,ch=old.material(br,lab,original,x,u)
    for A in reversed(layers):W=old.variations.geom.labels.pull(W,A)
    return W,ch

def pencil(H,change,sign,B):
    p,k,b,rho=H[[1,2,4,5]];dp,dk,db,dr=change[[1,2,4,5]];a=np.hypot(1.,p)
    G=np.empty((len(p),2,2));G[:,0,0]=rho**2;G[:,0,1]=G[:,1,0]=rho*b;G[:,1,1]=a*a+b*b
    DG=np.empty_like(G);DG[:,0,0]=2*rho*dr;DG[:,0,1]=DG[:,1,0]=b*dr+rho*db;DG[:,1,1]=2*p*dp+2*b*db
    base=a[:,None,None]*G;C=np.linalg.inv(np.linalg.cholesky(base))
    M=B*((a+p*dp/a-(a*a)*dp**2/8)[:,None,None]*G+a[:,None,None]*DG)
    M[:,0,0]+=sign*(rho+dr);M[:,1,1]-=sign*(k+dk)
    ev,O=np.linalg.eigh(C@M@C.transpose(0,2,1));V=C.transpose(0,2,1)@O
    return ev[:,0],V[:,:,0]

def cone_rows(H,D,change,sign,B,ray):
    p,b,rho=H[[1,4,5]];a=np.hypot(1.,p);v,y=ray.T;c=rho*v+b*y
    def mul(s,M):return sparse.diags(s)@M
    return (mul(2*B*a*v*c+sign*v*v,D[5])+mul(2*B*a*y*c,D[4])+
       mul(B*(2*a*p*y*y+p/a**2-a*change[1]/4),D[1])-mul(sign*y*y,D[2]))

def solve(data,materials,curr,L,r,rounds):
    ns=data[0]['P'].size;nl=L.size;D=5*(ns+nl);B=1/r
    rows=[];rhs=[];domains=[];glob=old.global_matrix
    def add(M,b,sl=-1):
        M=sparse.csr_matrix(M);n=M.shape[0];tail=np.zeros((n,6))
        if sl>=0:tail[:,sl]=-1.
        rows.append(sparse.hstack([M,sparse.csr_matrix(tail)],format='csr'));rhs.append(np.broadcast_to(b,(n,)))
    for f in data:
        P,z,t,w=f['P'],f['z'],f['t'],f['weights'];H=f['H']+P.evaluate(z,t,w@curr)
        domains.append((H,P,z,t,w));X,N,K,_=old.physical.normal_data(H,z,t)
        ids=old.selected(abs(K).max(1),z,t,35);M=P.rows(z[ids],t[ids])
        q=lambda m:glob(m,w,ns,nl)
        for k,lim in ((0,.024),(1,.15),(3,.046)):
            for sg in (-1.,1.):add(q(sg*M[k]),lim)
        # Retain physical penetrating chords as a secondary objective while the
        # global spectral conditions are still above the desired budget.
        con=old.contacts(X,N,f['hard'],r);vals=np.concatenate([x[4] for x in con])
        add(q(old.contact_rows(H,z,t,P,con,r)),-vals,1)
        if f['j']==0:
            ids=old.selected(H[0]-np.sqrt(np.maximum(0.,1.499**2-z*z)),z,t)
            add(q(P.rows(z[ids],t[ids])[0]),np.sqrt(np.maximum(0.,1.499**2-z[ids]**2))-H[0,ids],4)
            a=np.flatnonzero(abs(np.cos(t))<.001);add(q(P.rows(z[a],t[a])[0]),.7398-H[0,a],4)
    tensor={};area={}
    for j,(W,x,u,_) in materials.items():
        d=data[j];P=d['P'];w=d['weights'];G=old.prior.base.earlier.gram(W).reshape(-1,2,2)
        V,_,_=old.variations.material_rows(W,P,0.)
        Q=old.variations.geom.labels.var.physical_gram(W,np.concatenate([V,L.cols(W,x,u)],axis=-1));tensor[j]=(G,Q,w)
        a=np.sqrt(np.linalg.det(G)).reshape(x.shape);integ=lambda y:np.trapezoid(np.mean(y,axis=1),x[:,0],axis=0)
        A=integ(a);delta=.5*np.einsum('nij,nijd->nd',np.linalg.inv(G),Q);area[j]=(A,glob((integ(a[:,:,None]*delta.reshape(*x.shape,-1))/A)[None,:],w,ns,nl))
    g,q,w0=tensor[0];C=np.linalg.inv(np.linalg.cholesky(g))
    for j,(G,Q,w) in tensor.items():
        if j==0:continue
        ev,O=np.linalg.eigh(C@G@C.transpose(0,2,1));v=C.transpose(0,2,1)@O;log=np.log(ev)
        dd=np.einsum('nip,nijd,njp->npd',v,Q,v,optimize=True)/ev[:,:,None]
        d0=np.einsum('nip,nijd,njp->npd',v,q,v,optimize=True)
        for k in (0,1):
            for sg in (-1,1):
                ix=np.argsort(sg*log[:,k])[-55:]
                add(sg*(glob(dd[ix,k],w,ns,nl)-glob(d0[ix,k],w0,ns,nl)),-sg*log[ix,k],2)
        for sg in (-1,1):add(sg*(area[j][1]-area[0][1]),-sg*np.log(area[j][0]/area[0][0]),3)
    for sg in (-1,1):add(sg*sparse.eye(D),0,5)
    # Prevent infeasible narrow-collar radial shears before the true global
    # positivity test. The exact finite check uses the untruncated full spline.
    bounds=[];span=L.t[6:6+L.nr]-L.t[3:3+L.nr]
    for j in range(5):
        rad=np.broadcast_to((.022*np.maximum(span,.002))[:,None],(L.nr,len(L.m))).ravel()
        lim=np.r_[np.full(ns,.020),rad,np.full(L.side,.018)]
        if j==0:lim[ns:]=0
        bounds.extend(list(zip(-lim,lim)))
    ans=np.zeros((5,ns+nl));trace=[]
    for it in range(rounds):
        worst=0.
        for H,P,z,t,w in domains:
            c=w@ans[:,:ns];delta=P.evaluate(z,t,c)
            ix=old.selected(-H[5]-delta[5],z,t)
            add(glob(-P.rows(z[ix],t[ix])[5],w,ns,nl),H[5,ix]-.115)
            for sg in (-1,1):
                val,V=pencil(H,delta,sg,B);ix=old.selected(-val,z,t,50)
                M=cone_rows(H[:,ix],P.rows(z[ix],t[ix]),delta[:,ix],sg,B,V[ix]);worst=max(worst,float(-val.min()))
                # Each tangent is an upper support of this concave Rayleigh
                # function. A failed final matrix check is reported at the trial.
                add(glob(-M,w,ns,nl),val[ix]-M@c,0)
        obj=np.r_[np.zeros(D),1.,8.,1.65,4.,75.,.06]
        sol=linprog(obj,A_ub=sparse.vstack(rows,format='csr'),b_ub=np.concatenate(rhs),bounds=bounds+[(0,None)]*6,method='highs-ipm')
        if not sol.success:raise ArithmeticError(sol.message)
        ans=sol.x[:D].reshape(5,ns+nl)
        trace.append(dict(exchange=it,previous_worst_matrix_deficit=worst,slacks=sol.x[D:].tolist(),constraints=sum(R.shape[0] for R in rows)))
    return ans[:,:ns],ans[:,ns:],dict(exchanges=trace)
