"""Solve both fixed-circle Dirichlet fields on the actual Gamma20 cap and vary the complete world against one radial comparison."""
import json,time
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r940_define_a_single_piecewise_biquintic_world_cap_with_periodic_angular_jets_and_its_exact_hard_and_planar_edges as physical
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as base
import r940_join_the_exact_gamma20_product_waist_to_the_canonical_cap_through_one_complete_frozen_two_jet_negative_annulus as shoulder

OUT="actual-closed-gamma20-cap-with-a-true-world-step-and-a-fixed-circle-harmonic-disk"
def dot(a,b):return np.einsum("...i,...i->...",a,b)
def tr(a):return np.trace(a,axis1=-2,axis2=-1)
def herm(a):return (a+a.swapaxes(-1,-2))/2
def lmat(a):
    w,q=np.linalg.eigh(a)
    if np.min(w)<=0:raise ArithmeticError("nonpositive comparison")
    return (q*np.log(w)[:,None,:])@q.swapaxes(-1,-2)
def ld(a,v):
    w,q=np.linalg.eigh(a);x=q.swapaxes(-1,-2)@v@q
    f=1/w;d=w[:,1]-w[:,0];a=np.empty_like(d);ok=d>w[:,0]*1.e-8
    a[ok]=np.log1p(d[ok]/w[ok,0])/d[ok];a[~ok]=2/(w[~ok,0]+w[~ok,1])
    x[:,0,0]*=f[:,0];x[:,1,1]*=f[:,1];x[:,0,1]*=a;x[:,1,0]*=a
    return q@x@q.swapaxes(-1,-2)

class World:
    def __init__(self,C):
        self.C=C;self.S=C.S
        self.labels=[(a,b,m,k) for a,b in ((.16,.155),(.35,.22),(.54,.23),(.74,.23)) for m in range(4) for k in range(3) if k!=2 or m!=0]
        self.n=len(self.labels)+1

    def fields(self,s,u,orders=(0,1,2,3,4,5)):
        t=s/self.S;ans=np.empty((len(s),len(orders),3,self.n))
        rr=np.column_stack((np.cos(u),np.zeros_like(u),np.sin(u)))
        pp=np.column_stack((-np.sin(u),np.zeros_like(u),np.cos(u)));up=np.zeros_like(rr);up[:,1]=1
        for c,(a,b,m,k) in enumerate(self.labels):
            z=(t-a)/b;g=np.maximum(0.,1-z*z)
            B=(g**5,-10*z*g**4/(self.S*b),(80*z*z*g**3-10*g**4)/(self.S*b)**2)
            n=2*m;angle=n*u
            if k==2:
                trig=(np.sin(angle),n*np.cos(angle),-n*n*np.sin(angle));e=(pp,-rr,-pp)
            else:
                trig=(np.cos(angle),-n*np.sin(angle),-n*n*np.cos(angle));e=(rr,pp,-rr) if k==0 else (up,np.zeros_like(rr),np.zeros_like(rr))
            angleder=(trig[0][:,None]*e[0],trig[1][:,None]*e[0]+trig[0][:,None]*e[1],
                      trig[2][:,None]*e[0]+2*trig[1][:,None]*e[1]+trig[0][:,None]*e[2])
            for j,i in enumerate(orders):
                d,k2=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))[i]
                ans[:,j,:,c]=B[d][:,None]*angleder[k2]
        z=np.clip((t-.45)/.38,0.,1.);mask=(t>.45)&(t<.83)
        w=(z**3*(10+z*(-15+6*z)),mask*30*z**2*(1-z)**2/(.38*self.S),mask*60*z*(1-z)*(1-2*z)/(.38*self.S)**2)
        ans[:,:,:,-1]=0
        for j,i in enumerate(orders):
            if i in (0,1,3):ans[:,j,1,-1]=w[(0,1,3).index(i)]
        return ans

class Radial:
    def __init__(self,c,cp,k,m=22):
        self.c=c;self.cp=cp;self.k=k;self.n=m-3
        knots=np.r_[np.zeros(4),np.arange(1,m-3)/(m-3),np.ones(4)]
        self.b=BSpline(knots,np.eye(m)[:,:self.n],3)
        self.h1=-(1+cp);self.h2=-k*c*c/2-self.h1
    def parts(self,t):
        return 2*np.log(self.c)+self.h1*(t-1)+self.h2*(t-1)**2/2,self.b(t)
    def read(self,t,x):
        h,b=self.parts(t);return h+b@x,self.h1+self.h2*(t-1)+self.b(t,1)@x,self.h2+self.b(t,2)@x

class Disk:
    def __init__(self,world,rad,nr,nu):
        self.world=world;self.rad=rad;self.nu=nu;p=2*np.pi*np.arange(nu)/nu
        # The triangular disk, cotangent-free stiffness and two fixed-circle solves follow the
        # complete single-pole algebra in af19275c. The coefficient here is the actual physical Gram.
        rr=np.linspace(0.,1.,nr+1);m=np.tile(p,nr)
        self.t=np.r_[0.,np.repeat(rr[1:],nu)];self.theta=np.r_[0.,m];self.s=world.S*(1-self.t)
        self.xy=self.t[:,None]*np.column_stack((np.cos(self.theta),np.sin(self.theta)))
        j=np.arange(nu);k=(j+1)%nu;T=[np.stack((np.zeros(nu,int),j+1,k+1),axis=1)]
        for i in range(1,nr):
            b=1+(i-1)*nu
            first=np.stack((b+j,b+nu+j,b+nu+k),axis=1);second=np.stack((b+j,b+nu+k,b+k),axis=1)
            # Alternate the diagonal with the same rule under both material mirrors.
            other=np.stack((b+j,b+nu+j,b+k),axis=1);other2=np.stack((b+k,b+nu+j,b+nu+k),axis=1)
            alternate=((j>=nu//4)&(j<nu//2))|(j>=3*nu//4)
            T.extend((np.where(alternate[:,None],other,first),np.where(alternate[:,None],other2,second)))
        self.T=np.concatenate(T);Y=self.xy[self.T]
        twice=(Y[:,1,0]-Y[:,0,0])*(Y[:,2,1]-Y[:,0,1])-(Y[:,1,1]-Y[:,0,1])*(Y[:,2,0]-Y[:,0,0])
        if twice.min()<=0:raise ArithmeticError("unoriented disk")
        self.mass=twice/2
        self.basis=np.stack((np.roll(Y[:,:,1],-1,axis=1)-np.roll(Y[:,:,1],-2,axis=1),
                             np.roll(Y[:,:,0],-2,axis=1)-np.roll(Y[:,:,0],-1,axis=1)),axis=2)/twice[:,None,None]
        shape=(len(self.T),3,3);self.ij=(np.broadcast_to(self.T[:,:,None],shape).ravel(),np.broadcast_to(self.T[:,None,:],shape).ravel())
        z=Y.mean(axis=1);t=np.linalg.norm(z,axis=1);u=np.arctan2(z[:,1],z[:,0])
        self.ss=world.S*(1-t);self.uu=u
        transform=np.stack((-world.S*z[:,0]/t,-world.S*z[:,1]/t,-z[:,1]/t**2,z[:,0]/t**2),axis=1).reshape(-1,2,2)
        self.P=world.C.field(self.ss,u)[:,1:3];self.P=transform.swapaxes(-1,-2)@self.P
        self.dP=np.einsum("nki,nkvc->nivc",transform,world.fields(self.ss,u,(1,2)))
        self.free=len(self.t)-nu
        cb,cp=rad.c,rad.cp;d=self.s
        rr=1-d/cb+(1+cp)*d*d/(2*cb*cb)
        self.collar=rr[:,None]*np.column_stack((np.cos(self.theta),np.sin(self.theta)))
        factor=np.clip((d-.025)/.48,0.,1.);self.mix=factor**3*(10+factor*(-15+6*factor))
    def solve(self,co):
        P=self.P+np.einsum("nijk,k->nij",self.dP,co);G=P@P.swapaxes(-1,-2)
        mass=np.sqrt(np.linalg.det(G));I=np.linalg.inv(G);A=mass[:,None,None]*I
        mat=np.einsum("nai,nij,nbj,n->nab",self.basis,A,self.basis,self.mass)
        L=sparse.coo_matrix((mat.ravel(),self.ij),shape=(len(self.t),len(self.t))).tocsc()
        N=self.free;factor=splu(L[:N,:N]);W=self.xy.copy();W[:N]=factor.solve(-(L[:N,N:]@W[N:]))
        U=self.mix[:,None]*W+(1-self.mix[:,None])*self.collar
        DW=np.einsum("nab,nac->nbc",self.basis,W[self.T])
        D=np.einsum("nab,nac->nbc",self.basis,U[self.T])
        J=np.linalg.det(D);inv=np.linalg.inv(D);B=herm(inv@G@inv.swapaxes(-1,-2));mid=U[self.T].mean(axis=1);t=dot(mid,mid)
        self.state=(P,G,I,mass,factor,DW,D,inv,B,mid,t,W,U)
        energy=float(np.sum(self.mass*np.einsum("nij,nij->n",DW@DW.swapaxes(-1,-2),A))/2)
        return dict(minimum_chart_det=float(J.min()),uncorrected_minimum_det=float(np.linalg.det(DW).min()),
            harmonic_energy=energy,Dirichlet_gap_above_polygon_area=energy-self.nu*np.sin(2*np.pi/self.nu)/2,
            max_mapped_radius=float(np.linalg.norm(U,axis=1).max()),max_angular_collar_move=float(np.max(np.linalg.norm(U-W,axis=1))))
    def derivatives(self,index,h):
        P,G,I,mass,factor,DW,D,inv,B,mid,t,W,U=self.state
        dp=self.dP[:,:,:,index];dG=herm(dp@P.swapaxes(-1,-2))*2
        A=mass[:,None,None]*(I*tr(I@dG)[:,None,None]/2-I@dG@I)
        load=-self.mass[:,None,None]*np.einsum("nai,nij,njk->nak",self.basis,A,DW)
        rhs=np.zeros_like(W);np.add.at(rhs,self.T.ravel(),load.reshape(-1,2));dW=np.zeros_like(W)
        dW[:self.free]=factor.solve(rhs[:self.free]);dU=self.mix[:,None]*dW
        dD=np.einsum("nki,nkj->nij",self.basis,dU[self.T]);dB=herm(inv@dG@inv.swapaxes(-1,-2)-2*inv@dD@B)
        dt=2*dot(mid,dU[self.T].mean(axis=1));dh=self.rad.read(t,h)[1]*dt
        return ld(B,dB)-dh[:,None,None]*np.eye(2)
    def residual(self,h):
        B,mid,t=self.state[8:11];log=lmat(B);v=self.rad.read(t,h)[0];return log-v[:,None,None]*np.eye(2)

class Geometry:
    def __init__(self,W,S,n):
        self.W=W;self.S=S;C=W.C;u=np.arange(n)*2*np.pi/n
        r=np.unique(np.r_[C.s,(C.s[:-1]+C.s[1:])/2,C.s[-1]+.6*(C.S-C.s[-1])])
        self.ss=np.repeat(r,n);self.uu=np.tile(u,len(r))
        self.X=C.field(self.ss,self.uu);self.n=n
        self.raw_indices=np.arange(len(self.ss));self.coarse=np.flatnonzero(((self.raw_indices//n)%21==0)&((self.raw_indices%n)%max(1,n//56)==0))
        # Preserve the original full defining waist/shoulder. Only pairs having a moving soft foot need new sampling.
        A=S.tensors(S.s[:-1:4],56);_,N,_,_=shoulder.prices(A)
        th=np.arange(56)*2*np.pi/56;F,T,_=S.curve(S.curve.R*th)
        top=np.zeros_like(F);top[:,1]=1;Z=np.repeat(F[None],7,axis=0);Z[:,:,1]=np.linspace(0,S.height,7,endpoint=False)[:,None]
        self.fixed=np.vstack((A[:,:,0].reshape(-1,3),Z.reshape(-1,3)))
        self.fixed_n=np.vstack((N.reshape(-1,3),np.tile(np.cross(T/np.linalg.norm(T,axis=1)[:,None],top),(7,1))))
    def values(self,x):
        v=self.X.copy()
        for a in range(0,len(v),1600):
            sl=slice(a,a+1600);v[sl]+=np.einsum("nkjc,c->nkj",self.W.fields(self.ss[sl],self.uu[sl]),x)
        G,N,k,A=shoulder.prices(v[None]);self.current=(v,G[0],N[0],k[0]);return dict(
            focal=float(1.01*np.max(abs(k))),centered_diameter=float(2*np.max(np.linalg.norm(v[:,0],axis=1))),
            area_density_min=float(A.min()))
    def balls(self):
        v,g,n,k=self.current;ids=self.coarse;a=v[ids,0];m=n[ids];flip=np.array([1.,-1.,1.]);vals=[]
        for b,o,same in ((a,m,True),(a*flip,m*flip,False),(self.fixed,self.fixed_n,False),(self.fixed*flip,self.fixed_n*flip,False)):
            val=shoulder.sampled_balls(a,m,b,o,same);vals.append(max(val["ratios"]))
        return vals
    def linear(self):
        v,G,N,k=self.current
        ch=np.linalg.inv(np.linalg.cholesky(G))
        out=[];rhs=[];thresh=1.01*np.max(abs(k),axis=1)
        idx=np.unique(np.r_[np.argsort(thresh)[-550:],np.arange(0,len(v),max(1,len(v)//1800))])
        W=v[idx];n=N[idx];ig=ch[idx];g=G[idx]
        db=self.W.fields(self.ss[idx],self.uu[idx]);a,b=W[:,1],W[:,2]
        def symtwo(x):
            z=np.empty((len(x),2,2));z[:,0,0]=x[:,0];z[:,0,1]=z[:,1,0]=x[:,1];z[:,1,1]=x[:,2];return z
        II=symtwo(np.einsum("njc,nc->nj",W[:,3:],n));cross=np.linalg.norm(np.cross(b,a),axis=1)
        mats=np.empty((len(W),2,2,2,self.W.n))
        for j in range(self.W.n):
            h=db[:,:,:,j];dg=2*herm(h[:,1:3]@W[:,1:3].swapaxes(-1,-2))
            dn=np.cross(h[:,2],a)+np.cross(b,h[:,1]);dn=(dn-dot(dn,n)[:,None]*n)/cross[:,None]
            di=symtwo(np.einsum("njc,nc->nj",h[:,3:],n)+np.einsum("njc,nc->nj",W[:,3:],dn))
            for z,sg in enumerate((-1,1)):mats[:,z,:,:,j]=ig@(dg+sg*1.01*di)@ig.swapaxes(-1,-2)
        for z,sg in enumerate((-1,1)):
            val,q=np.linalg.eigh(ig@(g+sg*1.01*II)@ig.swapaxes(-1,-2));q=q[:,:,0]
            out.append(-np.einsum("ni,nijc,nj->nc",q,mats[:,z],q));rhs.append(.94*val[:,0])
        ids=np.unique(np.r_[np.argsort(np.linalg.norm(v[:,0],axis=1))[-300:],idx[::7]])
        dz=self.W.fields(self.ss[ids],self.uu[ids],(0,))[:,0];out.append(2*np.einsum("ni,nic->nc",v[ids,0],dz));rhs.append(.9*((10.09/2)**2-dot(v[ids,0],v[ids,0])))
        return np.vstack(out),np.concatenate(rhs)

def radconstraint(rad,h):
    t=np.linspace(0,1,641);b=rad.b(t);bh=rad.b(t,1)+t[:,None]*rad.b(t,2)
    g,gp,gpp=rad.read(t,h);a=gp+t*gpp;v=.475*np.exp(g)/(1.01**2)
    return np.r_[bh-v[:,None]*b,-bh-v[:,None]*b],np.r_[v-a,v+a]

def optimize_rad(d,x):
    r=d.rad;B,mid,t=d.state[8:11];eig=np.log(np.linalg.eigvalsh(B));cost=np.r_[np.zeros(r.n),1.]
    for stage in range(4):
        h=r.read(t,x)[0];m=r.b(t);n=len(t);m0,b0=radconstraint(r,x)
        mat=np.vstack((np.c_[-m,-np.ones(n)],np.c_[m,-np.ones(n)],np.c_[m0,np.zeros(len(b0))]))
        rhs=np.r_[h-eig[:,1],eig[:,0]-h,b0]
        sol=linprog(cost,A_ub=mat,b_ub=rhs,bounds=[(-.45,.45)]*r.n+[(0,None)],method="highs")
        if not sol.success:raise ArithmeticError("radial target LP "+sol.message)
        x=x+sol.x[:-1]
    return x

def evaluation(d,h):
    rr=d.residual(h);v=np.linalg.eigvalsh(rr);a=np.linspace(0,1,2001);g,p,q=d.rad.read(a,h)
    return dict(log_peak=float(np.max(abs(v))),log_min=float(v[:,0].min()),log_max=float(v[:,1].max()),log_rms=float(np.sqrt(np.mean(v*v))),
                target_K_range=[float(k) for k in (-2*np.exp(-g)*(p+a*q)).take([np.argmin(-2*np.exp(-g)*(p+a*q)),np.argmax(-2*np.exp(-g)*(p+a*q))])])

def step(d,geom,h):
    R=d.residual(h);val,q=np.linalg.eigh(R);k=d.world.n;m=d.rad.n;n=len(R)
    # Both extreme Rayleigh directions, plus fixed directions near the current high-eigenvalue set.
    a=np.arange(n);local=np.max(abs(val),axis=1);ii=np.unique(np.r_[np.argsort(local)[-320:],np.arange(0,n,max(1,n//260))])
    U=np.concatenate((q[:,:,0],q[:,:,1],np.tile(np.array([1.,1.])/np.sqrt(2),(len(ii),1)),np.tile(np.array([1.,-1.])/np.sqrt(2),(len(ii),1))))
    idx=np.r_[a,a,ii,ii];base=np.einsum("ni,nij,nj->n",U,R[idx],U);rmat=d.rad.b(d.state[10])
    J=np.empty((len(idx),k+m))
    for j in range(k):
        v=d.derivatives(j,h);J[:,j]=np.einsum("ni,nij,nj->n",U,v[idx],U)
    J[:,k:]=-rmat[idx];ga,gb=geom.linear();ca,cb=radconstraint(d.rad,h)
    rows=np.vstack((np.c_[J,-np.ones(len(J))],np.c_[-J,-np.ones(len(J))],np.c_[ga,np.zeros((len(ga),m+1))],
                    np.c_[np.zeros((len(ca),k)),ca,np.zeros(len(ca))]))
    rhs=np.r_[-base,base,gb,cb];sol=linprog(np.r_[np.zeros(k+m),1],A_ub=rows,b_ub=rhs,
                  bounds=[(-.055,.055)]*k+[(-.16,.16)]*m+[(0,None)],method="highs")
    if not sol.success:raise ArithmeticError("joint world and radial step "+sol.message)
    return sol.x[:k],sol.x[k:k+m],float(sol.x[-1])

def load_world():
    [capfile]=list(Path("canonical").rglob(base.OUT+".npz"));[shfile]=list(Path("sleeve").rglob(shoulder.OUT+".npz"))
    with np.load(capfile) as z:C=physical.Canonical(z["s"],z["jet"],z["hard"],float(z["tip"]),float(z["flat"]),float(z["S"]))
    with np.load(shfile) as z:
        par=json.loads(str(z["curve_parameters"]));cfg=json.loads(str(z["radial_profile_parameters"]));curve=shoulder.waist.NewCircularSeatWaist(par)
        S=shoulder.Sleeve(z["ell"],z["jet"],z["initial_fourier"],z["canonical_edge_fourier"],curve,float(Fraction(par["central_half_height"])))
    b=float(Fraction(cfg["maximum_weak_meridian_curvature"]));ramp=float(Fraction(cfg["curvature_ramp_length"]))
    s=S.s[-1]
    if s>=ramp:beta=b*(s-ramp/2);bp=b
    else:
        y=s/ramp;bp=b*shoulder.betainc(9,9,y);beta=b*ramp*(y*shoulder.betainc(9,9,y)-.5*shoulder.betainc(10,9,y))
    c=shoulder.radial_C(np.array([s]),cfg,curve)[0]
    cp=curve.R*np.sin(beta)/curve.rw;k=-curve.R*bp*np.cos(beta)/(curve.rw*c)
    return World(C),S,Radial(c,cp,k)

def main():
    start=time.perf_counter();w,S,r=load_world();d=Disk(w,r,36,64);fine=Disk(w,r,64,112)
    geom=Geometry(w,S,80);x=np.zeros(w.n);h=np.zeros(r.n);chart=d.solve(x);fchart=fine.solve(x)
    h=optimize_rad(d,h);initg=geom.values(x);initg["balls"]=geom.balls()
    parent=dict(fit=evaluation(d,h),held=evaluation(fine,h),chart=chart,held_chart=fchart,geometry=initg)
    print("ACTUAL ENTIRE HARMONIC DISK PARENT",json.dumps(parent),flush=True)
    delta=np.random.default_rng(61913).normal(size=w.n);delta/=np.linalg.norm(delta)
    ana=sum(delta[j]*d.derivatives(j,h) for j in range(w.n));k=2.e-6
    d.solve(x+k*delta);P=d.residual(h);d.solve(x-k*delta);M=d.residual(h);d.solve(x)
    fd=float(np.max(abs((P-M)/(2*k)-ana)));history=[]
    for it in range(5):
        geom.values(x);d.solve(x);fine.solve(x);old=evaluation(d,h);oldfine=evaluation(fine,h)
        dx,dh,pred=step(d,geom,h);trials=[];accepted=None
        for kk in range(9):
            alpha=2.**(-kk);X=x+alpha*dx;H=h+alpha*dh;ainfo=d.solve(X);binfo=fine.solve(X)
            train=evaluation(d,H);held=evaluation(fine,H);gg=geom.values(X)
            ok=(min(ainfo["minimum_chart_det"],binfo["minimum_chart_det"])>0 and gg["focal"]<1 and gg["centered_diameter"]<10.10 and
                train["log_peak"]<old["log_peak"]-1.e-8 and held["log_peak"]<=oldfine["log_peak"]+1.e-7)
            if ok:
                gg["balls"]=geom.balls();ok=max(gg["balls"])<1.
            trials.append(dict(alpha=alpha,fit=train["log_peak"],held=held["log_peak"],geometry=gg,accepted=bool(ok)))
            if ok:
                x,h=X,H;accepted=alpha;break
        history.append(dict(iteration=it,predicted=pred,accepted=accepted,trials=trials))
        print("TRUE HARMONIC DISK WORLD STEP",json.dumps(history[-1]),flush=True)
        if accepted is None:break
    actualchart=d.solve(x);coarse=evaluation(d,h);heldchart=fine.solve(x);held=evaluation(fine,h)
    finalg=geom.values(x);finalg["balls"]=geom.balls()
    independent=Disk(w,r,83,144);last=independent.solve(x);finest=evaluation(independent,h)
    y=Geometry(w,S,144);dense=y.values(x);dense["balls"]=y.balls()
    report=dict(complete=True,parent_closed_world=48321141043,parent_coefficients=[48304160070,48316132272],
          physical_controls=w.n,radial_controls=r.n,finite_difference_deviation=fd,parent=parent,history=history,
          accepted=sum(q["accepted"] is not None for q in history),fit=coarse,held=held,independent=finest,
          charts=[actualchart,heldchart,last],geometry=dense,initial_control_geometry=finalg,seconds=time.perf_counter()-start)
    np.savez_compressed(OUT+".npz",world=x,radial=h,labels=np.asarray(w.labels),comparison_knots=r.b.t,
        boundary=np.array([r.c,r.cp,r.k]),material_t=independent.t,material_u=independent.theta,harmonic=independent.state[11],
        clamped_disk=independent.state[12],tri=independent.T)
    Path(OUT+".json").write_text(json.dumps(report,allow_nan=False,separators=(",",":")))
    print("ENTIRE PHYSICAL GAMMA20 HARMONIC CAP RESULT",json.dumps(report,allow_nan=False),flush=True)
if __name__=="__main__":main()
