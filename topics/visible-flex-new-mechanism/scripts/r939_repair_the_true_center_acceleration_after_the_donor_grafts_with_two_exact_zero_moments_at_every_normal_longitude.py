"""Change the acceleration after both physical grafts while preserving their position and slope at every longitude."""
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_move_five_actual_rolling_center_surfaces_and_their_material_coordinates_against_the_same_initial_metric_and_both_signed_focal_radii as geom
import r939_recover_the_outer_parallel_and_its_exact_material_two_jet_by_two_bracketed_physical_inversions_with_local_convergence as recover

class Moments:
    def __init__(self,B,widths):
        self.B=B
        self.lo=B.z0+widths[0]/8;self.hi=B.z1-widths[1]/8;self.L=self.hi-self.lo
        n=np.r_[[0.]*4,[.0011,.0027,.0046,.0073,.011,.016,.024,.033,.049,.074,.102,
                   .15,.21,.29,.38,.47,.56,.65,.74,.825,.887,.93,.954,.969,.98,.987,
                   .992,.995,.9973,.9989],[1.]*4]
        A=BSpline(n,np.eye(len(n)-4),3);count=len(n)-4;self.A=A;self.F=A.antiderivative(1);self.G=A.antiderivative(2)
        t=list(map(Q.from_float,n));mass=[(t[j+4]-t[j])/4 for j in range(count)]
        cent=[sum(t[j:j+5])/5 for j in range(count)]
        i0,i1=[min(range(count),key=lambda j:abs(cent[j]-a)) for a in (Q(3,10),Q(7,10))]
        self.idx=[j for j in range(1,count-1) if j not in (i0,i1)]
        N=np.zeros((count,len(self.idx)))
        for l,j in enumerate(self.idx):
            left=-mass[j]*(cent[i1]-cent[j])/(cent[i1]-cent[i0]);right=-mass[j]-left
            c,d=left/mass[i0],right/mass[i1]
            if not (mass[j]+c*mass[i0]+d*mass[i1]==0 and mass[j]*cent[j]+c*mass[i0]*cent[i0]+d*mass[i1]*cent[i1]==0):
                raise ArithmeticError('Incomplete two physical moments')
            N[j,l]=1.;N[i0,l]=float(c);N[i1,l]=float(d)
        self.N=N;self.scale=self.L
        # Each new angular layer acts through actual old periodic cubic support controls.
        u=np.linspace(0.,12.,B.na);self.ang=np.maximum(0.,1-abs(u[:,None]-np.arange(13)))
        self.dim=(len(self.idx),self.ang.shape[1]);self.size=int(np.prod(self.dim))
        self.tail=max(abs(self.F(1)@N).max(),abs(self.G(1)@N).max())

    def factors(self,z,t):
        z=np.asarray(z);x=(z-self.lo)/self.L;sel=(x>0)&(x<1);x=np.clip(x,0.,1.)
        A=[(a(x)@self.N)*(v*sel[:,None]) for a,v in ((self.G,self.L**2),(self.F,self.L),(self.A,1.))]
        T=[self.B.angle(t,i)@self.ang for i in range(3)]
        return A,T

    def evaluate(self,z,t,c):
        A,T=self.factors(z,t);C=c.reshape(self.dim)
        return np.stack([np.sum((a@C)*b,axis=1) for a,b in ((A[0],T[0]),(A[1],T[0]),(A[2],T[0]),(A[0],T[1]),(A[1],T[1]),(A[0],T[0]+T[2]))])

    def rows(self,z,t):
        A,T=self.factors(z,t)
        def cross(a,b):
            return sparse.csr_matrix((a[:,:,None]*b[:,None,:]).reshape(len(a),self.size))
        return [cross(a,b) for a,b in ((A[0],T[0]),(A[1],T[0]),(A[2],T[0]),(A[0],T[1]),(A[1],T[1]),(A[0],T[0]+T[2]))]

class Bridge(recover.Bridge):
    def install(self,moments,c):
        self.moments=moments;self.new_coeff=c
    def center(self,z,t):
        raw=super().center(z,t)
        if hasattr(self,'new_coeff'):raw=raw+self.moments.evaluate(z,t,self.new_coeff)
        return raw

def material_rows(W,P,r):
    S=W.reshape(6,-1,3);X,T,U,A,M,C=S
    raw=np.cross(U,T);mag=np.linalg.norm(raw,axis=1);N=raw/mag[:,None]
    nh=np.linalg.norm(N[:,:2],axis=1);normal=N[:,:2]/nh[:,None];e=np.column_stack((-normal[:,1],normal[:,0]))
    DN=[]
    for v in (np.cross(M,T)+np.cross(U,A),np.cross(C,T)+np.cross(U,M)):
        DN.append((v-N*np.sum(N*v,axis=1)[:,None])/mag[:,None])
    DN=np.stack(DN);t=np.arctan2(normal[:,1],normal[:,0]);z=X[:,2]-r*N[:,2]
    Z=S[1:3,:,2]-r*DN[:,:,2];ang=np.einsum('ijk,jk->ij',DN[:,:,:2],e)/nh
    H=np.sum(X[:,:2]*normal,axis=1);g=np.sum(X[:,:2]*e,axis=1)
    DH=np.einsum('ijk,jk->ij',S[1:3,:,:2],normal)+g*ang
    raw=P.rows(z,t);F=raw[0].toarray();DF=Z[:,:,None]*raw[1].toarray()+ang[:,:,None]*raw[3].toarray()
    ratio=F/H[:,None];d=DF/H[None,:,None]-DH[:,:,None]*ratio/H[None,:,None]
    col=np.zeros((3,len(z),3,P.size));col[0,:,:2]=X[:,:2,None]*ratio[:,None,:]
    col[1:,:,:2]=S[1:3,:,:2,None]*ratio[None,:,None,:]+X[None,:,:2,None]*d[:,:,None,:]
    return col,z,t

def signed_ball_targets(W,hard,r):
    F=W.reshape(6,-1,3);N=np.cross(F[2],F[1]);N/=np.linalg.norm(N,axis=1)[:,None]
    nv=len(N);X=np.vstack([F[0],hard[0]]);NX=np.vstack([N,hard[1]]);nt=len(X);mirror=np.array([1.,1.,-1.])
    X=np.vstack([X,X*mirror]);NX=np.vstack([NX,NX*mirror]);tree=cKDTree(X);out=[]
    for sign in (-1.,1.):
        _,ix=tree.query(X+sign*r*NX,k=12);i=np.repeat(np.arange(len(X)),12);j=ix.ravel()
        v=X[j]-X[i];d2=np.sum(v*v,axis=1);ok=(d2>.022**2)&((i%nt<nv)|(j%nt<nv))
        vv=2*sign*r*np.einsum('na,na->n',NX[i[ok]],v[ok])/d2[ok]
        out.extend(1-vv[np.argsort(vv)[-min(len(vv),108):]])
    return np.array(out)

def solve(P,H,z,t,W,hard,r0,r,budget,slab,turns,field_limit):
    # All controls are physical h_zz before the two exact integrations.
    D=P.rows(z,t);p=H[1];aa=np.hypot(1.,p);B=1/(r0+r)
    col,_,_=material_rows(W,P,r0);b,sl=geom.ordered(W,col,hard,r)
    raw_sl=signed_ball_targets(W,hard,r)
    if not np.allclose(sl,np.maximum(0.,raw_sl),atol=3e-10):raise ArithmeticError('The normalized contact witnesses differ')
    dG=geom.labels.var.physical_gram(W,col);G=np.linalg.cholesky(W[1:3].reshape(2,-1,3).transpose(1,0,2)@W[1:3].reshape(2,-1,3).transpose(1,2,0))
    inv=np.linalg.inv(G);strain=np.einsum('nij,njkd,nlk->nild',inv,dG,inv,optimize=True)
    trace=[];solution=None;active=np.arange(len(z))%3==0
    active|=(H[2]/aa**3>B+.025)
    for j in range(turns):
        pre=p if solution is None else p+D[1]@solution
        f=np.hypot(1.,pre);slope=3*pre*f
        M=[];rhs=[]
        def put(A,u,tail=(0.,0.,0.,0.,0.)):
            v=sparse.csr_matrix(A);m=v.shape[0]
            M.append(sparse.hstack((v,sparse.csr_matrix(np.broadcast_to(tail,(m,5)))),format='csr'));rhs.append(np.broadcast_to(u,(m,)))
        # Tangent to the convex (1+p^2)^(3/2). A nonzero first slack is stored explicitly.
        cut=D[2]-B*sparse.diags(slope)@D[1];lim=B*(f**3+slope*(p-pre))-H[2]-.002*f**3
        # Scale by the original a^3 so the first objective has acceleration units.
        sc=sparse.diags(aa[active]**-3)
        put(sc@cut[active],lim[active]/aa[active]**3,(-1.,0.,0.,0.,0.))
        put(-D[5],H[5]-.0012)
        put(D[0],np.sqrt((budget-r0)**2-z*z)-H[0],(0.,-1.,0.,0.,0.))
        axis=abs(t-np.pi/2)<1e-9
        if axis.any():put(D[0][axis],slab-r0-H[0,axis],(0.,-1.,0.,0.,0.))
        # The two displacement gradients are constrained on the whole working layout.
        for sign in (-1.,1.):
            put(sign*D[0],.012);put(sign*D[1],.14);put(sign*D[3],.045)
        put(b,raw_sl+.000002,(0.,0.,0.,-1.,0.))
        for sign in (-1.,1.):put(sign*sparse.eye(P.size),np.zeros(P.size),(0.,0.,0.,0.,-1.))
        for (i,k,tol) in ((0,0,field_limit),(1,1,field_limit),(0,1,.7*field_limit)):
            for sign in (-1.,1.):put(sign*strain[:,i,k],tol,(0.,0.,-1.,0.,0.))
        mat=sparse.vstack(M,format='csr')
        sol=linprog(np.r_[np.zeros(P.size),1.,120.,.12,4.,.00025],A_ub=mat,b_ub=np.concatenate(rhs),
                    bounds=[(-6.,6.)]*P.size+[(0,None)]*5,method='highs-ipm')
        if not sol.success:
            if solution is None:raise ArithmeticError(sol.message)
            break
        new=sol.x[:P.size];V=H+np.stack([d@new for d in D]);acc=V[2]/np.hypot(1.,V[1])**3
        trace.append(dict(iteration=j,active=int(active.sum()),slacks=sol.x[-5:].tolist(),true_peak_qz=float(acc.max()),rho_min=float(V[5].min()),
            maximum_support_change=float(abs(D[0]@new).max()),maximum_height_slope_change=float(abs(D[1]@new).max())))
        if solution is None or acc.max()<best:solution=new;best=float(acc.max())
        # Exchange the genuinely bad points from the full layout and relinearize the slope.
        active|=acc>B-.04
    return solution,trace
