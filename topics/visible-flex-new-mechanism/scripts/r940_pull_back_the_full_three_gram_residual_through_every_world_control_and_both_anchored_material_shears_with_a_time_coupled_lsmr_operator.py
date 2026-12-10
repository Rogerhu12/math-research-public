"""Physical and material forward/adjoint operators for a frozen common surface metric."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import LinearOperator,lsmr
from affine_conformal_rows import Basis,SH,DEN,coordinates,rational_jets,mix
from joint_world_and_material_rows import NM,DIM,RATIO
from large_periodic_world_loads import ND,NPTS
from positive_registered_final_world import SIZE,regs,layer
from selected_embedded_reference import material
from full_spline_active_program import temporal_support

SQ2=np.sqrt(2.)
def pack(S):
    return np.column_stack((S[:,0,0],SQ2*S[:,0,1],S[:,1,1]))

def unpack(a):
    return a[:,[0,1,1,2]].reshape(-1,2,2)*np.array([[1.,1/SQ2],[1/SQ2,1.]])

def transpose(a):
    return a.swapaxes(-1,-2)

class SectionDerivative:
    def __init__(self,K,ts,t,g,values,project):
        q=g['q'];self.v=values;self.q=q;self.t=t;self.n=len(q)
        self.torus=K;self.ts=ts;self.g=g;self.project=project
        self.L=g['Hinv']
        mass=np.asarray(g.get('area_quadrature_weights',np.ones(len(q))),float)/np.linalg.det(self.L)
        if np.any(mass<0) or not mass.sum()>0:raise ArithmeticError('material area quadrature')
        self.mass=mass/mass.sum()
        self.G,self.dG=regs(t,K,ts,g,q,g['extra'],g['locks'],2)
        self.Gbar=self.L@self.G@transpose(self.L);self.res=pack(self.Gbar-np.eye(2))
        self.wx=2*(values.b2*values.Zm[:,0]-values.b)
        self.w=coordinates(values.b,values.Zm[:,0])[0]
        self.scale=values.s/self.w;self.U=self.L@values.J
        self.P=self.scale[:,None,None]*(self.U@values.Zm[:,1:3])
        if np.max(abs(self.Gbar-self.P@transpose(self.P)))>2e-9:raise ArithmeticError('whitened true material and world fields disagree')
        eta,grad,_,ix=g['locks'].mask(q,t);a=Basis(g['locks'].q,*SIZE,0).b[0].tocsr()[ix]
        b=Basis(q,*SIZE,1).b
        self.B=[(b[0]-diags(1-eta)@a).tocsr()]+[(b[j+1]+diags(grad[:,j])@a).tocsr() for j in range(2)]
        self.W=values.bm.B;self.da=values.da;self.xgrad=self.wx/self.w[:,None]
    def act(self,d):
        c=d[:ND].reshape(NPTS,3);m=RATIO*d[ND:].reshape(2,-1).T
        x=self.W[0]@c;T=np.stack([self.W[j]@c for j in (1,2)],axis=1)
        Q=self.scale[:,None,None]*(self.U@T);P=Q@transpose(self.P)
        scalar=2*np.sum(self.xgrad*x,axis=1)+self.da@d[:ND]
        GW=P+transpose(P)-scalar[:,None,None]*self.Gbar
        v=self.B[0]@m;V=np.stack([self.B[j]@m for j in (1,2)],axis=1)
        p=V@self.G
        GM=p+transpose(p)+np.einsum('pa,paij->pij',v,self.dG)
        return pack(GW+self.L@GM@transpose(self.L))
    def adj(self,a):
        S=unpack(a);z=np.einsum('pij,pij->p',S,self.Gbar)
        y=2*self.scale[:,None,None]*(transpose(self.U)@(S@self.P))
        c=self.W[0].T@(-2*z[:,None]*self.xgrad)
        for j in range(2):c+=self.W[j+1].T@y[:,j]
        dc=c.ravel()-z.sum()*self.da
        R=transpose(self.L)@S@self.L;v=np.einsum('pij,paij->pa',R,self.dG)
        V=2*(R@self.G);m=self.B[0].T@v
        for j in range(2):m+=self.B[j+1].T@V[:,j]
        return np.r_[dc,RATIO*m.T.ravel()]
    def audit(self,seed=1):
        rng=np.random.default_rng(seed);d=rng.normal(size=DIM);d/=max(abs(d))
        a=rng.normal(size=(self.n,3));response=self.act(d)
        left=np.vdot(a,response);right=d@self.adj(a)
        c=(self.project.P@d[:ND].reshape(NPTS,3)).reshape(*SH,3)
        m=RATIO*d[ND:].reshape(2,*SIZE).transpose(1,2,0);h=3e-7
        result=[]
        for sign in (-1,1):
            x=self.q.copy();J=np.broadcast_to(np.eye(2),(len(x),2,2)).copy();U=np.zeros((len(x),2,2,2))
            layer(x,J,U,sign*h*m,self.g['locks'],self.t)
            y,P=material(x,self.t,self.g)
            Z=self.v.raw+sign*h*c
            Y=rational_jets(Basis(y,*SH,1).jets(Z),self.v.b)
            A=rational_jets(self.g['BA'].jets(Z),self.v.b)
            scale=np.sqrt(self.g['astar']/np.linalg.norm(np.cross(A[:,1],A[:,2]),axis=1).mean())
            F=scale*self.L@J@P@Y[:,1:3];result.append(pack(F@transpose(F)-np.eye(2)))
        fd=np.max(abs((result[1]-result[0])/(2*h)-response))
        dot=abs(left-right)/(1+abs(left)+abs(right))
        if dot>2e-11 or fd>3e-5:raise ArithmeticError(('entire registered world derivative',dot,fd))
        return [self.t,float(dot),float(fd)]
    def compress(self):
        # The retained actions use only the small sparse evaluation maps and
        # exact local arrays. Drop the redundant full raw world/curvature heap.
        self.v=None;self.g=None;self.project=None;self.torus=None

def solve_full(stations,ts,nodes,power=0.,regularization=.08,smooth=.035,maxiter=140):
    nt,n=len(stations),len(nodes);nn=stations[0].n;times=np.array([st.t for st in stations])
    if not np.all(np.diff(times)>0) or times[0]!=0 or times[-1]!=1:raise ArithmeticError('full closed time rule required')
    wtime=np.diff(np.r_[0.,.5*(times[1:]+times[:-1]),1.])
    qmass=stations[0].mass
    partition=np.zeros((nt,n))
    for i,t in enumerate(times):
        for j,z in temporal_support(ts,t,nodes).items():partition[i,j]=z
    amp=np.stack([np.linalg.norm(s.res,axis=1) for s in stations])
    weights=np.sqrt(wtime[:,None]*qmass[None]*(.25+amp/max(amp.max(),1e-9))**power)
    norm=np.sqrt(np.sum(weights**2));weights/=norm
    step=np.diff(nodes)
    reg=regularization/np.sqrt(n);smo=smooth/np.sqrt(n)
    widths=1/np.sqrt(np.maximum(1.e-4,step)*n)
    sizes=[3*nn*nt,n*DIM,(n-1)*DIM];N=sum(sizes)
    def act(z):
        X=z.reshape(n,DIM);Y=partition@X
        r=np.stack([s.act(u) for s,u in zip(stations,Y)])*weights[:,:,None]
        return np.r_[r.ravel(),reg*X.ravel(),(smo*widths[:,None]*np.diff(X,axis=0)).ravel()]
    def adj(v):
        R=v[:sizes[0]].reshape(nt,nn,3)*weights[:,:,None]
        S=np.stack([s.adj(r) for s,r in zip(stations,R)])
        X=partition.T@S+reg*v[sizes[0]:sizes[0]+sizes[1]].reshape(n,DIM)
        d=smo*widths[:,None]*v[-sizes[2]:].reshape(n-1,DIM)
        X[1:]+=d;X[:-1]-=d
        return X.ravel()
    op=LinearOperator((N,n*DIM),matvec=act,rmatvec=adj,dtype=float)
    rr=weights[:,:,None]*np.stack([s.res for s in stations]);rhs=np.r_[-rr.ravel(),np.zeros(N-sizes[0])]
    rng=np.random.default_rng(132);x=rng.normal(size=n*DIM);v=rng.normal(size=N)
    a=op@x@v;b=x@(op.rmatvec(v));err=abs(a-b)/(1+abs(a)+abs(b))
    if err>3e-11:raise ArithmeticError(('global three-Gram adjoint',err))
    z=lsmr(op,rhs,atol=1e-6,btol=1e-6,maxiter=maxiter)
    X=z[0].reshape(n,DIM);nrm=np.max(abs(X))
    if not nrm>0:raise ArithmeticError('zero full three-Gram direction')
    before=np.sum(rr*rr);after=np.sum((rr.ravel()+op.matvec(z[0])[:sizes[0]])**2)
    return X,dict(time=len(times),sites=nn,active_packed_rows=sizes[0],controls=n*DIM,
                  power=power,lsmr_stop=int(z[1]),iterations=int(z[2]),normal_residual=float(z[4]),
                  adjoint_error=float(err),initial_energy=float(before),linear_energy=float(after),maximum_step=float(nrm))
