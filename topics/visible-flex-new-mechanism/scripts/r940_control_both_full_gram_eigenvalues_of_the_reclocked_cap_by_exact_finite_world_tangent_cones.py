"""Bound both singular values of an affine world-tangent trial on the actual fixed cap metric."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy import sparse
import clarabel
import r940_apply_the_two_positive_material_clocks_to_the_actual_combined_cap_and_price_its_full_radial_metric_and_world_two_jets as registered
import r940_bound_the_entire_gaussian_curvature_of_a_free_radial_cap_metric_in_true_meridian_length_and_price_its_physical_schur_windows as target
import r940_choose_an_intrinsically_curvature_feasible_metric_on_the_true_reclocked_shoulder_cap_and_replay_its_two_spectral_branches as recovered
cap=registered.cap
local=registered.shapes.old.local
solve=local.solve


class FixedMetric:
    def __init__(self,p):
        [f]=list(Path("material-clock").rglob(registered.OUT+".npz"))
        with np.load(f) as b:
            base=registered.clocks.Basis(*b["radial_range"],*b["basis_shape"].astype(int))
            self.chart=registered.clocks.PositiveClocks(base,b["radial_speed_coefficients"],b["angular_speed_coefficients"])
        [f]=list(Path("curvature-target").rglob(recovered.OUT+".npz"))
        with np.load(f) as b:
            if float(b["material_flat_start"])!=p.D or float(b["material_pole"])!=p.total:
                raise ValueError("the fixed metric and the physical parent use different material radii")
            self.speed=target.Speed(p.D,p.flat,b["speed_coefficients"])
            self.circle=target.CircleRadius(self.speed,p.total,b["hard_boundary"],int(b["radius_cells"]))
            self.coeff=b["radius_coefficients"]
        self.cert=self.circle.interval_proof(self.coeff);self.total=p.total
        exact=self.circle.boundary([Fraction(float(v)) for v in self.circle.bc],self.speed.exact_length()/self.circle.cells,
            Fraction(self.speed.flat)*(Fraction(float(p.total))-Fraction(self.speed.stop)))
        ii=[0,1,2,self.circle.n-3,self.circle.n-2,self.circle.n-1]
        discrepancy=max(abs(Fraction(float(self.coeff[i]))-v) for i,v in zip(ii,exact))
        self.cert["six_saved_vs_defining_ordinate_error"]=float(np.nextafter(float(discrepancy),np.inf))
        self.coeff=self.coeff.copy()
        self.coeff[ii]=[float(v) for v in exact]

    def curvature(self,s,u):
        w=self.chart.eval_r(s,u)[0];R=self.circle
        t=np.clip(self.speed.length(w)*R.cells/R.L,0,R.cells)
        sec=(R.b(t,nu=2)@self.coeff)*(R.cells/R.L)**2
        return np.where(w<R.stop,-sec/R.evaluate(w,self.coeff),0.)

    def frame(self,s,u):
        w,angle,j,j2=self.chart.full(s,u)
        a=self.speed.speed(w);c=self.circle.evaluate(w,self.coeff)
        if np.any(c<=0) or np.any(a<=0):raise ArithmeticError("a non-polar chart lost positivity")
        j[:,:,1]/=(self.total-s)[:,None]
        D=j*np.stack((a,c),axis=1)[:,:,None]
        H=np.swapaxes(D,-1,-2)@D
        return np.linalg.inv(np.linalg.cholesky(H))


def physical_spectrum(sh,L):
    E=L@sh["T"];M=E@np.swapaxes(E,-1,-2)
    roots=np.linalg.eigvalsh(M)
    if roots.min()<=0:raise ArithmeticError("one complete tangent pair has lost rank")
    return E,np.log(roots)


def separated(s,u,prices,n,width,angle):
    selected=[]
    for k in np.argsort(-prices):
        if u[k]>np.pi/2+.0000001:continue
        if all(((s[k]-s[i])/width)**2+((u[k]-u[i])/angle)**2>1 for i in selected):
            selected.append(k)
            if len(selected)==n:break
    return selected


class World:
    def __init__(self,parent,centers):
        self.p=parent;self.d=parent.d
        self.extra=[]
        for a,b in centers:
            for c in range(3):
                if (b<1e-5 and c==2) or (abs(b-np.pi/2)<1e-5 and c==0):continue
                self.extra.append((a,b,min(.50,.9*a,.9*(parent.D-a)),.38,0,c))
        self.coord=np.r_[self.d.coord,[int(f[-1]) for f in self.extra]].astype(int)
        self.frequency=np.r_[self.d.frequency,np.full(len(self.extra),3.)];self.nw=len(self.coord)
        self.tip_idx=self.d.nw-1
        self.groups=[np.where(self.coord==j)[0] for j in range(3)]

    def basis(self,s,u):
        b,_=self.d.basis(s,u)
        if self.extra:
            packets=[local.packet(s,u,*f) for f in self.extra]
            b=[np.column_stack([block,*[a[j].ravel() for a in packets]]) for j,block in enumerate(b)]
        return b

    def true_world(self,s,nu,x):
        w=self.p.physical(s,nu)[0].reshape(-1,6,3)
        if np.any(x):
            b=self.basis(s,np.arange(nu)*2*np.pi/nu)
            for j,bb in enumerate(b):
                for c,k in enumerate(self.groups):w[:,j,c]+=bb[:,k]@x[k]
        return w.reshape(len(s),nu,6,3)


class Bank:
    def __init__(self,p,world,metric,s,nu,rolling=False):
        self.p=p;self.world=world;self.s=s;self.nu=nu;self.shape=(len(s),nu)
        self.u=2*np.pi*np.arange(nu)/nu;self.ss=np.repeat(s,nu);self.uu=np.tile(self.u,len(s))
        self.L=metric.frame(self.ss,self.uu);self.r=p.total-self.ss
        self.K=metric.curvature(self.ss,self.uu)
        self.W=p.physical(s,nu)[0].reshape(-1,6,3)
        self.B=world.basis(s,self.u)
        self.tip=float(p.physical(np.array([p.total]),4)[0][0,0,0,1])
        self.rolling=rolling
        self.saved_h=np.zeros((len(s),2))

    def calc(self,x,feet=True):
        w=self.W.copy()
        for c,idx in enumerate(self.world.groups):
            for j,b in enumerate(self.B):w[:,j,c]+=b[:,idx]@x[idx]
        w=w.reshape(*self.shape,6,3)
        sh=cap.shell(w,self.saved_h,self.s,self.p.total)
        E,log=physical_spectrum(sh,self.L)
        rates=1.01*abs(sh["k"])
        sd=dict(log=float(abs(log).max()),rms=float(np.sqrt(np.mean(log**2))),focal=float(rates.max()),
                diameter=float(max(2*np.linalg.norm(sh["w"][:,0],axis=1).max(),2*abs(self.tip+x[self.world.tip_idx]),
                                    2*np.linalg.norm(self.p.front[1][...,11:14],axis=-1).max())))
        err=sh["k"].prod(axis=1)-self.K
        sd["gauss_peak"]=float(abs(err).max());sd["gauss_rms"]=float(np.sqrt(np.mean(err**2)))
        cl=pair=None
        if self.rolling and feet:
            cl=cap.cloud(sh,w,self.p.total,self.s,self.p.front[1],np.arange(self.nu)*(2048//self.nu),
                         max(1,len(self.s)//32),max(1,self.nu//55),self.tip+x[self.world.tip_idx])
            pair=cap.rolling(cl,24)
            sd["ordinary"],sd["opposite"]=pair[0][0][0],pair[1][0][0]
        return dict(sh=sh,E=E,log=log,statistics=sd,cloud=cl,pairs=pair)

    def physical_col(self,j):
        # Every column is an actual Cartesian field, and the reference coordinate differential is fixed.
        idx=np.arange(self.world.nw);rows=self.world.coord
        dx=np.zeros((2,3,len(idx)))
        dx[0,rows,idx]=self.B[1][j];dx[1,rows,idx]=self.B[2][j]/self.r[j]
        return np.einsum("ai,icd->acd",self.L[j],dx)

    def sphere_row(self,data,item):
        old=cap.foot_row(self.world,data["sh"],self.B,data["cloud"],item)
        # The mature foot routine uses its last column for a free pole. Extras follow that column here.
        if self.world.tip_idx!=self.world.nw-1:
            P,N,idx,rr=data["cloud"];rate,i,j,op=item
            if idx[i]==-2 or idx[j]==-2:
                class Swapped:pass
                m=Swapped();m.coord=self.world.coord.copy();m.nw=self.world.nw
                z=self.world.tip_idx;order=np.arange(m.nw);order[z],order[-1]=order[-1],order[z]
                m.coord=m.coord[order]
                reordered=[v[:,order] for v in self.B]
                old=cap.foot_row(m,data["sh"],reordered,data["cloud"],item)[order]
        return old


def solve_step(banks,data,world,trust=.022):
    n=world.nw; active=[]; guards=[]
    for bank,st in zip(banks,data):
        for side in (0,1):
            rr=st["log"][:,side]*(2*side-1)
            ids=separated(bank.ss,bank.uu,rr,29,.15,.17)
            active.extend((bank,st,j) for j in ids)
            k=1.01*abs(st["sh"]["k"][:,side])
            for j in separated(bank.ss,bank.uu,k,53,.11,.11):
                guards.append((cap.focal_row(world,st["sh"],bank.B,j,side),max(.995,k[j]+5e-7)-k[j]))
        if st["pairs"]:
            for fam in st["pairs"]:
                for row in fam[:15]:
                    guards.append((bank.sphere_row(st,row),max(.995,row[0]+3e-7)-row[0]))
        sh=st["sh"];d=2*np.linalg.norm(sh["w"][:,0],axis=1)
        for j in separated(bank.ss,bank.uu,d,8,.12,.15):
            xx=sh["w"][j,0];dr=2*xx/max(1e-12,np.linalg.norm(xx))
            guards.append((dr[world.coord]*bank.B[0][j],10.092-d[j]))
    # De-duplicate the same material point within one bank before assembling its two closed matrix cones.
    unique={(id(b),int(j)):(b,v,j) for b,v,j in active};active=list(unique.values())
    m=len(active);N=n+2+m;v=n;w=n+1
    sparse_rows=[];rhs=[];cones=[]
    def cone(A,b):
        sparse_rows.append(sparse.csr_matrix(-np.asarray(A)));rhs.extend(np.atleast_1d(b).tolist())
        cones.append(clarabel.SecondOrderConeT(len(b)))
    def sym(d0,dc):
        cone(np.stack([dc[0,0]+dc[1,1],dc[0,0]-dc[1,1],2*dc[0,1]]),
             [d0[0,0]+d0[1,1],d0[0,0]-d0[1,1],2*d0[0,1]])
    for i,(b,st,j) in enumerate(active):
        T=st["E"][j];dx=b.physical_col(j);M=T@T.T
        m1=np.einsum("ac,bck->abk",T,dx);m1+=np.swapaxes(m1,0,1).copy()
        z=n+2+i
        low=np.zeros((2,2,N));low[:,:,:n]=m1;low[0,0,w]=low[1,1,w]=-1.
        up=-low.copy();up[:,:,w]=0.;up[0,0,v]=up[1,1,v]=1.;up[0,0,z]=up[1,1,z]=-1.
        sym(M,low);sym(-M,up)
        Q=np.zeros((8,N));Q[0,z]=1.;Q[1,z]=1.;Q[2:,:n]=2*dx.reshape(6,n)
        cone(Q,[1.,-1.,0.,0.,0.,0.,0.,0.])
    Q=np.zeros((3,N));Q[0,v]=Q[0,w]=Q[1,v]=1.;Q[1,w]=-1.
    cone(Q,[0.,0.,2.])
    # The vertex v bounds both untransformed relative eigenvalues through v*w>=1.
    A=np.zeros((len(guards),N));bnd=[]
    for j,(grad,gap) in enumerate(guards):A[j,:n]=grad;bnd.append(gap)
    lim=trust/(1+(world.frequency/8)**2)
    A=sparse.vstack([sparse.csr_matrix(A),sparse.eye(n,N),-sparse.eye(n,N)],format="csr")
    sparse_rows.append(A);rhs.extend(np.r_[bnd,lim,lim].tolist());cones.append(clarabel.NonnegativeConeT(A.shape[0]))
    costs=np.zeros(N);costs[v]=1.;costs[n+2:]=1e-7/m
    # A secondary Frobenius pressure includes shear and both diagonal entries on both physical grids.
    wr=[];res=[]
    for bank,st in zip(banks,data):
        q=np.arange(0,len(bank.ss),max(1,len(bank.ss)//75))
        for j in q:
            T=st["E"][j];D=bank.physical_col(j);G=T@T.T
            dG=np.einsum("ac,bck->abk",T,D);dG+=dG.swapaxes(0,1).copy()
            wr.extend((dG[0,0],np.sqrt(2.)*dG[0,1],dG[1,1]))
            res.extend((G[0,0]-1.,np.sqrt(2.)*G[0,1],G[1,1]-1.))
    R=np.asarray(wr);factor=.18/len(wr)
    costs[:n]+=factor*R.T@np.asarray(res)
    main=np.diag(.20*(1+(world.frequency/8)**4))+factor*(R.T@R)
    hess=sparse.block_diag((sparse.csc_matrix(main),sparse.eye(2+m)*5e-10),format="csc")
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=90;settings.time_limit=140
    solver=clarabel.DefaultSolver(sparse.triu(hess,format="csc"),costs,sparse.vstack(sparse_rows,format="csc"),
              np.asarray(rhs),cones,settings)
    sol=solver.solve()
    if sol.x is None:return None,dict(status=str(sol.status))
    q=np.array(sol.x);step=q[:n]
    violation=0.
    for b,st,j in active:
        T=st["E"][j]+np.einsum("ack,k->ac",b.physical_col(j),step);roots=np.linalg.eigvalsh(T@T.T)
        violation=max(violation,roots[-1]-q[v],q[w]-roots[0])
    info=dict(status=str(sol.status),sites=m,physical_directions=n,geometry_rows=len(guards),spectral_bound=float(q[v]),
              lower_bound=float(q[w]),checked_gram_violation=float(violation),actual_norm=float(np.linalg.norm(step)))
    if violation>2e-6 or not np.isfinite(step).all():return None,info
    return step,info
