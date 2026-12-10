"""Joint spatial chord cones on the attained material graph and actual whole-cap position fields."""
import sys,json
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
from r940_move_the_initial_cap_and_the_whole_registered_movie_by_one_bounded_material_cartesian_field_with_a_fixed_terminal_surface import (
    N,K,M,RNEW,TAU,TIMES,Field,InitialMetric,Grid,Points,Samples,tensor,read_state,stencil,map2,at,price,POLE)
from r940_move_the_registered_cartesian_macro_cap_with_paired_three_dimensional_chord_windows_and_local_curvature_jets import inverse
from r940_register_the_new_convex_hull_initial_metric_to_the_actual_complete_macro_cap_by_two_positive_time_dependent_disk_shears import basis,shear
from r940_solve_the_joint_lipschitz_extension_of_all_terminal_waist_marks_through_the_true_initial_cap_material_path_network import lengths
def mag(z):return np.linalg.norm(z,axis=-1)
def spmat(b,ids):
    return sparse.coo_matrix((b.ravel(),(np.repeat(np.arange(len(ids)),16),ids.ravel())),shape=(len(ids),M)).tocsr()
def directions(b,ids,v):
    nr=len(ids);raw=b[:,:,None]*v[:,None,:];cols=3*ids[:,:,None]+np.arange(3)[None,None,:]
    return sparse.coo_matrix((raw.ravel(),(np.repeat(np.arange(nr),48),cols.ravel())),shape=(nr,3*M)).tocsr()
def diffs():
    nr=N-3;I=sparse.eye(M,format='csr');pad=sparse.csr_matrix((2*K,M));ar=sparse.vstack((pad,I,pad),format='csr')
    radial=ar[2*K:]-2*ar[K:-K]+ar[:-2*K]
    j=np.arange(M).reshape(nr,K);r1=np.roll(j,1,axis=1).ravel();r2=np.roll(j,2,axis=1).ravel()
    angle=I-2*I[r1]+I[r2]
    a=sparse.vstack((sparse.csr_matrix((K,M)),I-I[r1],sparse.csr_matrix((K,M))),format='csr')
    mixed=a[K:]-a[:-K]
    D=sparse.vstack((radial,mixed,angle),format='csr')
    bounds=np.r_[np.full(radial.shape[0],1.55*(.982/N)**2),np.full(mixed.shape[0],8.2*.982/(N*K)),np.full(angle.shape[0],42./K**2)]
    return sparse.kron(D,sparse.eye(3),format='csr'),np.repeat(bounds,3)
DD,DB=diffs()
class Changed:
    def __init__(self,physical,coef,F):
        p=physical;z,target,*_=p.eval(coef);self.z=z;self.inv=np.linalg.inv(np.linalg.cholesky(target@target.swapaxes(-1,-2)))
        self.y=p.y;self.v=p.v;self.t=p.t
        y,v,J,H=map2(self.y,self.v,at(p.t,F.mc));w=Points(F.W.p,self.y,TAU*self.v).w
        # Feed the existing [0.006,.982] stencil an affine radial change. Its actual support now starts at zero.
        a=(.982-.006)/.982;Y=.006+a*y;J=J.copy();H=H.copy();J[:,0]*=a;H[:,0]*=a
        self.ids,self.b=stencil(Y,v,J,H,w)
    def eval(self,c):
        z=self.z+np.einsum('nik,nkj->nij',self.b,c[self.ids]);G,L,n,k,V=tensor(z)
        e,P=np.linalg.eigh(self.inv@G@self.inv.swapaxes(-1,-2));E=self.inv.swapaxes(-1,-2)@P
        return z,G,n,k,V,e,E
    def values(self,c):
        z,G,n,k,V,e,E=self.eval(c);er=abs(e-1).max(axis=1);fc=RNEW*abs(k).max(axis=1);i=er.argmax();j=fc.argmax()
        return dict(t=self.t,gram=float(er[i]),focus=float(fc[j]),gram_site=[self.y[i],self.v[i]],focal_site=[self.y[j],self.v[j]],
                    mirror=float(np.min(z[:,0,2]-RNEW*abs(n[:,2]))))
    def linear(self,c):
        z,G,n,k,V,e,E=self.eval(c);err=abs(e-1).max(axis=1);fc=RNEW*abs(k).max(axis=1)
        ids=np.unique(np.r_[np.argsort(err)[-65:],np.argsort(fc)[-75:],np.arange(0,len(z),max(1,len(z)//120))])
        A=[];rr=[];sl=[];I=self.ids[ids];b=self.b[ids];T=z[ids,1:3];iv=np.linalg.inv(G[ids])
        def add(w,v,g):
            for sg in (-1.,1.):A.append(sg*w);rr.extend(-sg*v);sl.extend([g]*len(v))
        for j in (0,1):
            v=E[ids,:,j];p=np.einsum('ni,nik->nk',v,b[:,1:3]);X=(v[:,None,:]@T)[:,0];add(directions(2*p,I,X),e[ids,j]-1,0)
            v=V[ids,:,j];p=np.einsum('ni,nik->nk',v,b[:,1:3]);w=(v[:,None,:]@T)[:,0];s=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
            h=np.einsum('ni,nik->nk',s,z[ids,3:]);be=(iv@T@h[:,:,None])[:,:,0]
            q=np.einsum('ni,nik->nk',s,b[:,3:])-np.einsum('ni,nik->nk',be,b[:,1:3])
            J=directions(RNEW*q,I,n[ids])-directions(2*RNEW*k[ids,j,None]*p,I,w);add(J,RNEW*k[ids,j],1)
        mat=sparse.vstack(A,format='csr');nh=len(rr)
        return sparse.hstack((mat,sparse.coo_matrix((-np.ones(nh),(np.arange(nh),sl)),shape=(nh,3))),format='csr'),np.asarray(rr)
class InitialLength:
    def __init__(self,F,shared):
        self.F=F;self.shared=shared;self.W=F.W
    def actual(self,y,v):
        z,_=self.F.point(0.,y,v)
        # The initial controls of every other time-dependent field vanish.
        Y,V,J,H=map2(y,v,at(0.,self.F.mc));w=Points(self.F.W.p,y,TAU*v).w
        ids,b=stencil(Y,V,J,H,w);T=(z[:,1:3]+np.einsum('nik,nkj->nij',b[:,1:3],self.shared[ids]))
        T=T*np.stack((w[0],TAU*w[1]),axis=1)[:,:,None]
        return T@T.swapaxes(-1,-2),None
class World:
    def __init__(self,F,local,shared):
        self.F=F;self.c=local;self.s=shared;self.cache={}
    def any(self,t,xy):
        xy=np.asarray(xy,float);key=(float(t),xy.tobytes())
        if key not in self.cache:
            if len(self.cache)>400:self.cache.clear()
            self.cache[key]=Changed(Samples(self.F,self.c,t,xy[:,0],xy[:,1]),self.s,self.F)
        return self.cache[key]
class Graph:
    def __init__(self,W,data):
        self.W=W;P=data['coord'];edges=data['edges'];sel=np.all(edges>0,axis=1);self.e=edges[sel]-1
        self.i,self.j=self.e.T;self.L=data['L'][sel]
        if np.any(W.s):
            self.L=lengths(InitialLength(W.F,W.s),P,edges[sel],8)
        q=P[1:];self.y=np.maximum(0.,1.-np.sum(q*q,axis=1));self.y[self.y<1e-12]=0.;self.v=np.arctan2(q[:,1],q[:,0])/TAU;self.pts={}
        z,B=self.native(0.);self.lower=2*RNEW*np.sin(np.minimum(np.pi/2,mag(z[self.i]-z[self.j])/(2*RNEW)))
    def native(self,t):
        t=float(t)
        if t not in self.pts:
            y,v=inverse(self.y,self.v,at(t,self.W.F.mc));p=self.W.any(t,np.c_[y,v]);self.pts[t]=p.z[:,0],spmat(p.b[:,0],p.ids)
        return self.pts[t]
    def table(self,t,c):
        z,B=self.native(t);z=z+B@c;vec=z[self.i]-z[self.j];dd=mag(vec);return vec,dd,B
    def price(self,t,c):
        v,d,B=self.table(t,c);up=d/self.L;lo=d/self.lower;i=up.argmax();j=lo.argmin()
        return dict(t=float(t),upper=float(up[i]),lower=float(lo[j]),upper_pair=(1+self.e[i]).tolist(),lower_pair=(1+self.e[j]).tolist(),
                 need_largest=float(max(0.,np.max(d-self.L))),need_smallest=float(max(0.,np.max(self.lower-d))))
class MatrixEnergy:
    def __init__(self,world,n=18,m=39):
        from r940_fit_the_physical_complete_waist_cap_to_its_registered_spectrum_and_the_boundary_dirichlet_pair_of_the_induced_initial_disk import Quadrature
        self.W=world
        class Mesh:
            def __init__(self,ys,m):
                self.y=np.repeat(ys,m);self.v=np.tile(np.arange(m)/m,len(ys))
                self.p=Points(world.F.W.p,self.y,TAU*self.v);self.B=np.zeros((len(self.y),6,1))
        self.q=Quadrature(Mesh,n,m,2);self.states={}
        self.ij=np.triu_indices(10);self.factor=np.where(self.ij[0]==self.ij[1],1.,np.sqrt(2.))
        ef,*_=self.solve(0.,np.zeros((M,3)));self.l0=np.linalg.cholesky(ef)
    def solve(self,t,c):
        q=self.q;p=q.p
        if t not in self.states:
            from types import SimpleNamespace
            xn,vn=inverse(p.y,p.v,at(t,self.W.F.mc));src=self.W.any(t,np.c_[xn,vn])
            _,_,J,_=map2(xn,vn,at(t,self.W.F.mc))
            w=Points(self.W.F.W.p,xn,TAU*vn).w
            dn=np.stack((w[0],TAU*w[1]),axis=1);dm=np.stack((p.p.w[0],TAU*p.p.w[1]),axis=1)
            tr=np.linalg.inv(J).swapaxes(-1,-2)*dn[:,None,:]/dm[:,:,None]
            Z=src.z.copy();Z[:,1:3]=tr@src.z[:,1:3]
            b=src.b.copy();b[:,1:3]=tr@src.b[:,1:3]
            self.states[t]=SimpleNamespace(z=Z,b=b,ids=src.ids)
        v=self.states[t];q.world[t]=v.z+np.einsum('nik,nkj->nij',v.b,c[v.ids])
        return q.solve(t,np.zeros((p.B.shape[-1],3)))
    def at(self,t,c,load):
        from scipy.linalg import solve_triangular
        E,U,X,inv,j,sc=self.solve(t,c);left=solve_triangular(self.l0,E,lower=True)
        h=solve_triangular(self.l0,left.T,lower=True).T-np.eye(10);r=h[self.ij]*self.factor
        if not load:return r
        W=solve_triangular(self.l0,U.T,lower=True).T;v=self.states[t];A=np.zeros((len(r),3*M))
        for weight,d,ix in zip(self.q.weights,self.q.d,self.q.ix):
            grad=W[self.q.cell].swapaxes(-1,-2)@d;up=grad@inv[ix];aa=inv[ix]@X[ix];vel=up@X[ix]
            a,b=self.ij;gg=np.einsum('nki,nki->nk',grad[:,a],up[:,b])
            stress=gg[:,:,None,None]*aa[:,None]-up[:,a,:,None]*vel[:,b,None,:]-up[:,b,:,None]*vel[:,a,None,:]
            stress*=((weight*j[ix])[:,None]*sc[ix])[:,None,:,None];stress*=self.factor[None,:,None,None]
            for dim in range(2):
                basis=spmat(v.b[ix,1+dim],v.ids[ix])
                for component in range(3):A[:,component::3]+=(basis.T@stress[:,:,dim,component]).T
        return r,A
    def verify(self):
        c=np.zeros((M,3));t=float(TIMES[4]);r,A=self.at(t,c,True)
        v=np.random.default_rng(8471).normal(size=c.shape);v/=np.max(abs(v));h=2e-7
        fd=(self.at(t,c+h*v,False)-self.at(t,c-h*v,False))/(2*h);pd=A@v.ravel()
        err=float(np.max(abs(fd-pd)/(1+abs(fd))));sing=np.linalg.svd(A,compute_uv=False)
        if err>1e-5:raise ArithmeticError(('full whitened 55-entry physical energy derivative',err))
        return dict(error=err,singular=sing.tolist(),frob=float(mag(r)))
def cone_rows(threshold,vector):
    n=threshold.shape[0];z=sparse.vstack((threshold,vector),format='csr')
    perm=np.c_[np.arange(n),n+np.arange(3*n).reshape(-1,3)].ravel()
    return z[perm]
class Focal:
    def __init__(self,v,c):
        z,G,normal,k,V,e,E=v.eval(c);risk=RNEW*abs(k).max(axis=1)
        i=np.unique(np.r_[np.argsort(risk)[-5:],np.argsort(abs(e-1).max(axis=1))[-2:]])
        self.ids=v.ids[i];self.B=v.b[i];self.T=z[i,1:3];self.G=G[i]
        self.limit=np.maximum(.9998,risk[i]+1.e-7);self.v=V[i];self.tests=[]
        hh=z[i,3:];beta=(np.linalg.inv(G[i])@self.T@hh.swapaxes(-1,-2)).swapaxes(-1,-2)
        self.h=hh-beta@self.T;self.l=self.B[:,3:]-beta@self.B[:,1:3]
        for j in range(len(i)):
            a,b=self.v[j].T
            for q in (a,b,a+b,a-b):self.tests.append((j,q/np.linalg.norm(q)))
    def constraints(self):
        i=np.array([k for k,v in self.tests]);v=np.array([v for k,v in self.tests])
        sq=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        T=np.einsum('ni,nik->nk',v,self.T[i]);p=np.einsum('ni,nik->nk',v,self.B[i,1:3])
        w=np.einsum('ni,nik->nk',sq,self.l[i]);h=np.einsum('ni,nik->nk',sq,self.h[i]);base=np.sum(T*T,axis=1)
        top=directions(-2*self.limit[i,None]*p/base[:,None],self.ids[i],T)
        bot=sparse.kron(spmat(-RNEW*w/base[:,None],self.ids[i]),sparse.eye(3),format='csr')
        return cone_rows(top,bot),np.c_[self.limit[i],RNEW*h/base[:,None]].ravel()
    def exchange(self,d):
        T=self.T;dv=np.einsum('nik,nkj->nij',self.B[:,1:3],d[self.ids])
        E=T@dv.swapaxes(-1,-2);D=self.limit[:,None,None]*(self.G+E+E.swapaxes(-1,-2))
        A=RNEW*(self.h+np.einsum('nik,nkj->nij',self.l,d[self.ids]))
        added=0;self.peak_violation=0.
        for i,(H,Q) in enumerate(zip(D,A)):
            v=np.array([H[0,0],2*H[0,1],H[1,1]]);p=np.convolve(v,v)
            for w in Q.T:
                w=w*np.array([1.,2.,1.]);p-=np.convolve(w,w)
            # Stationary directions of the normalized binary quartic on the unit circle.
            der=np.arange(1,5)*p[1:];g=np.zeros(6);g[:4]+=der;g[2:]+=der;g[1:]-=4*p;g=g[:5]
            test=[np.array([0.,1.]),np.array([1.,0.]),np.linalg.eigh(H)[1][:,0]]
            for root in np.polynomial.polynomial.polyroots(g):
                if abs(root.imag)<1e-6*(1+abs(root.real)):
                    q=np.array([1.,root.real]);test.append(q/np.linalg.norm(q))
            order=[]
            for q in test:
                u=np.array([q[0]**2,2*q[0]*q[1],q[1]**2]);order.append(np.linalg.norm(u@Q)-q@H@q)
            j=int(np.argmax(order));q=test[j];self.peak_violation=max(self.peak_violation,order[j]/max(1.,np.linalg.norm(H)))
            if order[j]>1.e-7*max(1.,np.linalg.norm(H)) and not any(a==i and abs(np.dot(b,q))>1-1e-10 for a,b in self.tests):
                self.tests.append((i,q));added+=1
        return added
def feet_cones(v,c):
    from scipy.spatial import cKDTree
    z,G,n,k,V,e,E=v.eval(c);X=z[:,0];MIR=np.array([1.,1.,-1.]);S=np.vstack((X,X*MIR))
    tree=cKDTree(S);cands=set()
    for sg in (-1.,1.):
        _,jj=tree.query(X+sg*RNEW*n,k=min(len(S),9));ii=np.repeat(np.arange(len(X)),jj.shape[1]);j=jj.ravel()
        d=S[j]-X[ii];ds=np.sum(d*d,axis=1);mask=ds>1.e-11;q=np.flatnonzero(mask)
        if not len(q):continue
        score=2*RNEW*abs(np.einsum('ij,ij->i',d[q],n[ii[q]]))/ds[q]
        for k0 in q[np.argsort(score)[-22:]]:cands.add((ii[k0],j[k0]))
    if not cands:return sparse.csr_matrix((0,3*M)),np.zeros(0)
    i,jraw=np.array(sorted(cands)).T;j=jraw%len(X);mir=np.where((jraw>=len(X))[:,None],MIR[None],np.ones((1,3)))
    d=S[jraw]-X[i];d2=np.sum(d*d,axis=1);T=z[i,1:3];a=(np.linalg.inv(G[i])@T@d[:,:,None])[:,:,0]
    h=d-(a[:,None,:]@T)[:,0];lim=np.maximum(.9998,2*RNEW*mag(h)/d2+1e-7)
    bp=spmat(v.b[i,0],v.ids[i]);bq=spmat(v.b[j,0],v.ids[j]);dq=sparse.diags(mir.ravel())@sparse.kron(bq,sparse.eye(3),format='csr')
    dx=dq-sparse.kron(bp,sparse.eye(3),format='csr')
    da=spmat(np.einsum('ni,nik->nk',a,v.b[i,1:3]),v.ids[i])
    res=dx-sparse.kron(da,sparse.eye(3),format='csr')
    nr=len(i);mult=sparse.coo_matrix(((-2*lim[:,None]*d/d2[:,None]).ravel(),(np.repeat(np.arange(nr),3),np.arange(3*nr))),shape=(nr,3*nr))
    return cone_rows(mult@dx,sparse.diags(np.repeat(-2*RNEW/d2,3))@res),np.c_[lim,2*RNEW*h/d2[:,None]].ravel()
def validate_finite(v,c):
    rng=np.random.default_rng(517924);d=.00003*rng.normal(size=c.shape);F=Focal(v,c);err=0.
    inc=np.einsum('nik,nkj->nij',F.B[:,1:3],d[F.ids]);Tp=F.T+inc
    nn=np.cross(Tp[:,1],Tp[:,0]);nn/=mag(nn)[:,None]
    h=F.h+np.einsum('nik,nkj->nij',F.l,d[F.ids])
    for i,vv in F.tests:
        sq=np.array([vv[0]**2,2*vv[0]*vv[1],vv[1]**2])
        dv=vv@inc[i];old=vv@F.T[i];den=old@old+2*old@dv
        if den<=0:continue
        pred=RNEW*mag(sq@h[i])/den;real=RNEW*abs((sq@h[i])@nn[i])/((old+dv)@(old+dv))
        err=max(err,real-pred)
    if err>2e-11:raise ArithmeticError(('finite local vector cone does not dominate the actual curvature',err))
    F.exchange(d);return dict(maximum_excess=err,worst_normalized_quartic_violation=F.peak_violation)
def conic(t,c,views,P,trust,energy):
    # The graph upper windows are actual 3D second-order cones; each lower support uses a single recorded chord direction.
    A=[];b=[]
    for v,current,w in views:
        aa,bb=v.linear(current)
        if w!=1.:aa=sparse.hstack((w*aa[:,:3*M],aa[:,3*M:]),format=\x27csr\x27)
        A.append(aa);b.append(bb)
    row=lambda s:sparse.hstack((s,sparse.csr_matrix((s.shape[0],3))),format='csr')
    pc=DD@c.ravel();A.extend([row(DD),row(-DD)]);b.extend([DB-pc,DB+pc])
    eye=sparse.eye(3*M,format='csr');A.extend([row(eye),row(-eye)]);b.extend([np.full(3*M,trust),np.full(3*M,trust)])
    n=3*M+3;spx=sparse.coo_matrix((-np.ones(3),(np.arange(3),3*M+np.arange(3))),shape=(3,n))
    A.append(spx);b.append(np.array([0.,-.993,0.]));base=sparse.vstack(A,format='csr');rb=np.concatenate(b)
    vec,d,B=P.table(t,c);uu=d/P.L;lo=d/P.lower
    active=set(np.argsort(uu)[-65:])|set(np.argsort(lo)[:65]);best=None
    residual,J=energy.at(t,c,True);lim=mag(residual);Dq=sparse.vstack((sparse.csr_matrix((1,n)),row(-sparse.csr_matrix(J))),format=\x27csr\x27)
    grad=.65*(residual@J)/max(lim,.01)
    focal=[Focal(v,cur) for v,cur,w in views];ft,fb=feet_cones(views[0][0],views[0][1]);ft=row(ft)
    for cut in range(6):
        ix=np.array(sorted(active));EE=B[P.i[ix]]-B[P.j[ix]];norm=vec[ix]/d[ix,None]
        k3=sparse.kron(EE,sparse.eye(3),format='csr')
        tag=sparse.coo_matrix((norm.ravel(),(np.repeat(np.arange(len(ix)),3),np.arange(3*len(ix)))),shape=(len(ix),3*len(ix)))
        lw=sparse.hstack((-tag@k3,sparse.csr_matrix((len(ix),2)),-sparse.csr_matrix(P.lower[ix,None])),format='csr')
        threshold=sparse.hstack((sparse.csr_matrix((len(ix),3*M+2)),-sparse.csr_matrix(P.L[ix,None])),format='csr')
        rhs4=np.c_[P.L[ix],vec[ix]].ravel();base4=sparse.vstack((threshold,row(-k3)),format='csr')
        perm=np.column_stack((np.arange(len(ix)),len(ix)+np.arange(3*len(ix)).reshape(-1,3))).ravel()
        ge=[f.constraints() for f in focal];fr=np.concatenate([q[1] for q in ge]+[fb])
        fa=sparse.vstack([row(q[0]) for q in ge]+[ft],format='csr')
        z=sparse.vstack((base,lw,base4[perm],fa,Dq),format='csc');r=np.r_[rb,d[ix]-P.lower[ix],rhs4,fr,lim+.0015,residual]
        cones=[clarabel.NonnegativeConeT(len(rb)+len(ix))]+[clarabel.SecondOrderConeT(4)]*(len(ix)+len(fr)//4)+[clarabel.SecondOrderConeT(1+len(residual))]
        settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=90;settings.tol_gap_abs=5e-7;settings.tol_feas=2e-7
        Pm=sparse.diags(np.r_[np.full(3*M,.37),np.zeros(3)],format='csc')
        sol=clarabel.DefaultSolver(Pm,np.r_[grad,1.,3.,2.4],z,r,cones,settings).solve()
        if str(sol.status) not in ('Solved','AlmostSolved'):break
        x=np.array(sol.x);best=x[:3*M].reshape(M,3)
        Z,dd,_=P.table(t,c+best);upper=dd/P.L-1;lower=1-np.einsum('ij,ij->i',vec/d[:,None],Z)/P.lower
        fresh=set(np.argsort(upper)[-35:])|set(np.argsort(lower)[-35:])
        extra=sum(f.exchange(best) for f in focal)
        if (max(upper.max(),lower.max())<=x[-1]+2e-5 or fresh<=active) and not extra:break
        active|=fresh
    if best is not None:
        for a in (1.,.8,.6,.4,.25,.125,.0625,.03125):
            trial=a*best
            for f in focal:f.exchange(trial)
            if max(f.peak_violation for f in focal)<3e-7:return trial
    return np.zeros_like(c)

class Audit:
    def __init__(self,W,n,m,shift):
        self.W=W;self.save={};self.g=Grid(W.F,n,m,shift)
    def model(self,t):
        t=float(t)
        if t not in self.save:
            z,_=self.g.sample(t,self.W.c);q=Samples(self.W.F,self.W.c,t,self.g.y,self.g.v,z);self.save[t]=Changed(q,self.W.s,self.W.F)
        return self.save[t]
    def aggregate(self,c,tt,P,E,kept,ft,nsearch):
        rows=[];pts=[];z0=self.model(0.).eval(c[0])[0]
        for t in tt:
            t=float(t);v=self.model(t);d=at(t,c);q=v.values(d)
            parent=self.g.ref;pc=at(t,self.W.F.parent)
            q['gram']=float(max(q['gram'],np.max(abs(parent.pole(pc)-1))))
            q['focus']=float(max(q['focus'],RNEW*abs(tensor((parent.pole0+POLE@pc)[None])[3]).max()))
            if ft:
                z=v.eval(d)[0];rule=price(np.stack((z0,z)),RNEW,True)[0]['held_ordinary_and_opposite']
                q.update(ordinary=max(x[0] for x in rule),opposite=min(x[1] for x in rule))
            rows.append(q)
            if nsearch:kept.setdefault(t,set()).update((tuple(q['gram_site']),tuple(q['focal_site'])))
        dirs=np.array([[0.,0.],[1.,0.],[-1.,0.],[0.,1.],[0.,-1.],[1.,1.],[-1.,-1.],[1.,-1.],[-1.,1.]])
        for q in sorted(rows,key=lambda z:-z['focus'])[:nsearch]:
            t=q['t'];x=np.array(q['focal_site'])
            for i in range(3):
                a=x[None]+dirs*np.array([.0041,.0023])*.53**i;a[:,0]=np.clip(a[:,0],.0001,.9999994);a[:,1]%=1
                r=self.W.any(t,a).eval(at(t,c));x=a[abs(r[3]).max(axis=1).argmax()]
            kept[t].add(tuple(x))
        for t,xy in kept.items():
            a=self.W.any(t,sorted(xy)).values(at(t,c));pts.append(a)
        g=max(a['gram'] for a in rows+pts);k=max(a['focus'] for a in rows+pts)
        foc=max(rows+pts,key=lambda a:a['focus'])
        contact=max(0.,-min(v['mirror'] for v in rows),max(v.get('ordinary',1.) for v in rows)-1.,1.-min(v.get('opposite',1.) for v in rows))
        pol=np.unique(np.r_[TIMES,np.linspace(0.,1.,9)]) if ft else TIMES
        edges=[P.price(float(t),at(float(t),c)) for t in pol]
        beta=max(0.,max(x['upper'] for x in edges)-1.,1-min(x['lower'] for x in edges))
        em=[float(mag(E.at(float(t),at(float(t),c),False))) for t in pol];es=max(em)
        return dict(score=g+3*max(0.,k-.993)+1.5*contact+2.4*beta+.65*es,gram=g,focus=k,contact=contact,network=edges,
                    network_peak=beta,energy_frobenius=em,energy_peak=es,worst_focal=foc,rows=rows,spots=pts)
def diameter_radius(coeff):
    from fractions import Fraction as Q
    from math import isqrt
    f=Q.from_float;upper=max(sum(f(float(x))**2 for x in row) for row in coeff);scale=10**9
    v=upper*scale**2;m=isqrt(v.numerator//v.denominator)
    if m*m*v.denominator<v.numerator:m+=1
    displacement=Q(m,scale);diam=Q('2.06212707232')+2*displacement;wanted=diam*10**5
    radius=Q(-(-wanted.numerator//wanted.denominator),10**6)
    return radius,dict(coefficient_norm_upper=str(displacement),diameter_upper=str(diam),radius=str(radius))
def main(root,aux,out):
    global RNEW
    initial,rim,table,phi=read_state(root,aux)
    def read(n):return json.loads(next(aux.rglob(n)).read_text())
    old=read('convex-hull-physical-initial-cap-and-corotated-full-movie-on-its-own-new-tensor.json')
    maps=read('positive-relative-two-shear-disk-maps-for-the-actual-released-initial-metric.json')
    mm=read('compact_waist_cap_world_jets_with_material_path_radius_and_physical_contacts.json')
    state=read('actual_shared_bounded_initial_material_field_with_a_fixed_terminal_physical_cap.json')
    if 'independent' not in state:raise ValueError('only a completely priced signed initial field can be the source')
    ac=np.array(old['coeff']);rule=old['rule'];mc=np.array(maps['coeff'])
    if maps['chosen']=='original':ac*=0.;rule=([0.,0.,1.],0.)
    F=Field(initial,rim,table,phi,ac,rule,mc,InitialMetric(initial,ac),np.array(mm['parent_polar']),np.array(mm['centers']))
    W=World(F,np.array(state['selected_local_coefficients']),np.array(state['coeff']))
    radius,budget=diameter_radius(W.s);RNEW=np.nextafter(float(radius),np.inf)
    print('EXACT COEFFICIENT NORM AND INITIAL DIAMETER BUDGET FOR THIS FIXED PHYSICAL WORLD',budget,flush=True)
    path=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    P=Graph(W,path);E=MatrixEnergy(W);test=E.verify();test['finite_local']=validate_finite(W.any(float(TIMES[4]),np.c_[np.linspace(.013,.91,43),(np.arange(43)*.362+.024)%1]),np.zeros((M,3)))
    print('WHOLE WHITENED FIVE-FREQUENCY DISK ENERGY MATRIX DERIVATIVE AND PHYSICAL SINGULAR VALUES',test,flush=True)
    kept={}
    for t,y,v in state['kept']:kept.setdefault(float(t),set()).add((y,v))
    B=Audit(W,27,89,.361);H=Audit(W,41,139,.411);tt=np.unique(np.r_[np.linspace(0.,1.,17),TIMES,table['time']])
    c=np.zeros((len(TIMES),M,3));r=H.aggregate(c,tt,P,E,kept,True,4);start=r
    out.mkdir(exist_ok=True);dst=out/'actual_global_time_dependent_spline_worlds_with_all_marked_chord_and_boundary_energy_rows.json'
    meta=dict(time=TIMES.tolist(),n=N,k=K,initial=start,diameter_budget=budget,validation=test,full_matrix_indices='upper triangle 10 by 10 with square root of two off the diagonal',
              second_difference_caps=[1.55,8.2,42.],coeff=c.tolist(),steps=[],rejected=[])
    def save():dst.write_text(json.dumps(meta))
    save();print('FULL PHYSICAL GRAPH AND ALL ENERGY MODES ON THE SELECTED COMMON INITIAL METRIC',r['gram'],r['focus'],r['network'][-1],r['energy_peak'],flush=True)
    trust=.019
    for it in range(10):
        temp=H if it%3==2 else B;d=np.zeros_like(c)
        for j,t in enumerate(TIMES[1:],start=1):
            t=float(t);A=[(temp.model(t),c[j],1.)]
            for tm,loc in kept.items():
                k=np.clip(np.searchsorted(TIMES,tm,'right')-1,0,len(TIMES)-2);w=(tm-TIMES[k])/(TIMES[k+1]-TIMES[k])
                sh=1-w if j==k else w if j==k+1 else 0.
                if sh>1e-7:A.append((W.any(tm,sorted(loc)),at(tm,c),sh))
            d[j]=conic(t,c[j],A,P,trust,E)
        # The direct cubic second differences bound the whole uncomposed displacement in (y,v).
        if max(np.max(abs(DD@(co+di).ravel())-DB) for co,di in zip(c,d))>2e-5:raise ArithmeticError('conic solution outside the spline second-difference window')
        cheap=[]
        for f in (1.,.5,.25,.125):
            z=c+f*d
            try:
                vals=[B.model(float(t)).values(at(float(t),z)) for t in TIMES]
                net=[P.price(float(t),at(float(t),z)) for t in TIMES]
                cheap.append((max(x['gram'] for x in vals)+3*max(0.,max(x['focus'] for x in vals)-.993)+
                              2.4*max(0.,max(x['upper'] for x in net)-1.,1-min(x['lower'] for x in net)),f))
            except np.linalg.LinAlgError:continue
        win=False
        for _,f in sorted(cheap)[:3]:
            z=c+f*d
            try:
                q=H.aggregate(z,tt,P,E,kept,True,3)
                oldg,oldk=r['gram'],r['focus']
                for t,loc in kept.items():
                    v=W.any(t,sorted(loc)).values(at(t,c));oldg=max(oldg,v['gram']);oldk=max(oldk,v['focus'])
                oldscore=r['score']+oldg-r['gram']+3*(max(0.,oldk-.993)-max(0.,r['focus']-.993))
            except np.linalg.LinAlgError:continue
            if q['score']>=oldscore-2e-6 or q['focus']>oldk+.00025 or q['gram']>start['gram']+.001 or q['network_peak']>r['network_peak']+.00025:
                meta['rejected'].append([it,f,q['score'],q['gram'],q['focus'],q['network_peak'],q['worst_focal']]);continue
            c=z;r=q;win=True;meta['coeff']=c.tolist();meta['steps'].append(dict(index=it,alpha=f,metrics=q,coeff=c.tolist()));save()
            print('ACCEPTED WHOLE PHYSICAL MOVIE WITH A MOVED SPATIAL CHORD ENDPOINT AND TRUE GLOBAL SECOND JETS',it,f,q['score'],q['gram'],q['focus'],q['network'][-1],q['energy_peak'],flush=True);break
        trust=min(.032,trust*1.12) if win else .46*trust
        if not win:save()
        if trust<.00017:break
    del H,B,E;F.jet_cache.clear();F.any_cache.clear();F.O.fixed.clear();W.cache.clear();phi.cache.clear()
    indep=Audit(W,60,191,.399);EE=MatrixEnergy(W,29,71)
    r=indep.aggregate(c,np.unique(np.r_[np.linspace(0.,1.,29),TIMES,table['time']]),P,EE,kept,True,18)
    y,a=np.meshgrid(np.array([0.,.00075,.0015,.003,.0045,.006]),np.arange(91)/91,indexing='ij')
    collar=[W.any(float(t),np.c_[y.ravel(),a.ravel()]).values(at(float(t),c)) for t in np.linspace(0.,1.,9)]
    print('CHANGED THREE-JET WAIST COLLAR AND THE SAME CYLINDER TWO-JET',max(collar,key=lambda q:q['gram']),flush=True)
    meta.update(independent=r,collar=collar,kept=[[t,*v] for t,loc in kept.items() for v in sorted(loc)]);save()
    print('INDEPENDENT GLOBAL REGISTERED SPACE-TIME SHAPE WITH THE FULL MATERIAL GRAPH AND ALL FIFTY-FIVE ENERGY COMPONENTS',
          len(meta['steps']),r['score'],r['gram'],r['focus'],r['contact'],r['network'][-1],r['energy_peak'],r['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(x) for x in sys.argv[1:4]))
