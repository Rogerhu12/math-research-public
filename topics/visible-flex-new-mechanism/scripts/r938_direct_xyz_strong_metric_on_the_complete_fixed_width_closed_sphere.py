"""Correct the actual closed XYZ map on its one fixed material by strong metric rows.

The chart adds quintic radial splines to Cartesian coordinates. Both boundary
two-jets of every update vanish. The lower shoulder is free away from the true
waist. The entire physical disk, fixed taper and rest of the domain use the
same material labels as the saved finite position. Each accepted result is
saved in the same complete closed-map representation.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.spatial.distance import pdist, squareform
from scipy.sparse.linalg import LinearOperator, lsmr

import r938_one_closed_hermite_position_from_the_actual_short_polar_bridge as closed


def certificate_for_new_waist():
    """Rational physical waist and full constant-sector curvature checks on the same compact p."""
    from fractions import Fraction as F
    R=F(299,1000);low=F(11,40);eps=F(1,25)
    x=F(3299,10000);pi_lower=F(333,106);pi_upper=F(355,113)
    angle=lambda pi:low*(1-R)*pi/(2*(1-low*R))
    if not x<angle(pi_lower)<angle(pi_upper)<F(3301,10000):raise ArithmeticError("Turning-angle enclosure")
    gap=(1/low-R)*(x-x*x/2-x**3/6)-(1/R-low)*eps**2/3
    if gap<=3*R:raise ArithmeticError("The true waist fails the conditional 0.3D chord margin")
    L=F(38,100);A=F(1,10);k=F(15,100)
    def S(z):return z**4*(35-84*z+70*z*z-20*z**3)
    def Sd(z):return 140*z**3*(1-z)**3
    def a(z):return F(28,100)*(A+L*z)**3
    bins=list(map(F,("0",".4",".47",".50",".53",".56",".60",".70","1")))
    rows=[]
    for left,right in zip(bins,bins[1:]):
        peak=min(right,max(left,F(1,2)))
        v=a(right)+(k-a(right))*S(right)
        q=F(84,100)*(A+L*right)**2*(1-S(left))+(k-a(left))*Sd(peak)/L
        margin=low**2-v*v-R*R*q*q
        if margin<=0:raise ArithmeticError("Constant-sector curvature exceeds the available focal budget")
        rows.append(dict(interval=[str(left),str(right)],velocity_upper=str(v),acceleration_upper=str(q),
                         squared_budget_slack=str(margin)))
    return dict(physical_R=str(R),physical_k_low=str(low),physical_k_high=str(1/R),
                quarter_turn_chord_lower=str(gap),conditional_maximum_D=str(10*R),
                constant_sector_checks=rows,whole_nonaxisymmetric_surface_thickness_proved=False)


def install_waist(radius,low):
    from fractions import Fraction as F
    radius=F(radius);low=F(low)
    if (radius,low) not in ((F(8,25),F(3,10)),(F(299,1000),F(11,40))):
        raise ValueError("Unsupported physical waist radius or curvature")
    lower=closed.parent.lower
    lower.K_LOW=float(low);lower.K_HIGH=float(1/radius)
    angle=float(low)*(1-float(radius))*np.pi/(2*(1-float(low*radius)))
    lower.SWITCH=float(radius)*(np.pi/2-angle)


def directed_read(definition,position,spec):
    from fractions import Fraction as F
    from functools import lru_cache
    import r938_directed_local_gram_of_the_one_closed_hermite_position as verified
    low=F(int(definition["true_waist_curvature_numerator"]),int(definition["true_waist_curvature_denominator"]))
    rr=F(int(definition["true_waist_radius_numerator"]),int(definition["true_waist_radius_denominator"]))
    if (rr,low)==(F(8,25),F(3,10)):
        return verified.assess(definition,position,spec)
    if (rr,low)!=(F(299,1000),F(11,40)):
        raise ValueError("The directed waist formula lacks these physical data")
    original=verified.Waist
    class ReleasedWaist(original):
        @lru_cache(maxsize=32768)
        def theta(self,q):
            b=verified.b;pi=verified.arb.pi()
            j=(2*q+F(1,2))//1
            x=pi*b(2*q-j)
            angle=b(low*(1-rr)/(2*(1-low*rr)))*pi
            switch=b(rr)*(pi/2-angle)
            eps=b(F(1,25));jump=b(1/rr-low)
            if x<=-switch-eps:raw=-switch
            elif x>=switch+eps:raw=switch
            elif x>=-switch+eps and x<=switch-eps:raw=x
            else:
                Ma,Pa=self.cum((x-switch)/eps);Mb,Pb=self.cum((x+switch)/eps);M=self.K[-1][0]
                raw=(switch*Ma+x*(Mb-Ma)-eps*(Pb-Pa)-switch*(M-Mb))/M
            return j*pi+b(low)*x+jump*raw

        def traces(self,lo,hi):
            # The updated curvature jump <3.08 still gives |k'|<616,
            # |k''|<30800, |k'''|<14631000 and |(exp(i theta))''''|<2e7.
            b=verified.b;rad=verified.arb.pi()*b(hi-lo);q=(lo+hi)/2
            gamma=verified.sub(self.arc(q),self.center);tangent=self.tangent(q)
            return ([v+verified.sym(rad) for v in gamma]+[b(F(1,100))],
                    [v+verified.sym(b(1/rr)*rad) for v in tangent]+[verified.arb(0)])
    try:
        verified.Waist=ReleasedWaist
        answer=verified.assess(definition,position,spec)
        answer["true_curvatures"]=[str(low),str(1/rr)]
        return answer
    finally:
        verified.Waist=original


def restore(definition,par):
    r=object.__new__(closed.Raw)
    r.A=float(par["A"]);r.B=r.A+float(par["W"]);r.R=float(par["R"])
    r.t=definition["knots_t"].copy()
    r.coeff=definition["real_Fourier_coefficients"].copy()
    r.sigma=float(definition["true_disk_sigma"]);r.pole=float(definition["true_disk_pole"])
    r.profile=closed.geo.Profile(par)
    if r.t[-1]!=r.B or float(definition["fixed_width"])!=closed.WIDTH:
        raise ValueError("The closed material has different knots or physical taper")
    return r


class Space:
    def __init__(self,raw,settings):
        self.raw=raw
        self.radial_count=int(settings["radial_cells"]);top=int(settings["highest_mode"])
        if top<2 or top%2 or top>=raw.coeff.shape[2]-1:
            raise ValueError("Unsupported correction azimuths")
        targets=[raw.t[0],raw.A,*np.linspace(raw.A,raw.B,self.radial_count+1),
                 raw.B-closed.WIDTH,*raw.profile.starts]
        ids=sorted(set(int(np.argmin(abs(raw.t-p))) for p in targets))
        # A knot already in the archived quintic grid keeps every correction
        # piece quintic on every original interval. This includes [0,.10].
        knots=raw.t[ids]
        kk=np.r_[[raw.t[0]]*5,knots,[raw.t[-1]]*5]
        self.spl=BSpline(kk,np.eye(len(kk)-6),5,extrapolate=False)
        self.nrad=len(kk)-12
        self.axes=np.r_[np.zeros(top//2,int),np.ones(top//2,int),np.full(top//2+1,2,int)]
        self.k=np.r_[np.arange(1,top,2),np.arange(1,top,2),np.arange(0,top+1,2)]
        self.sine=self.axes==1
        self.ncol=len(self.k);self.n=self.nrad*self.ncol
        self.settings=settings

    def radial(self,t):
        R=np.array([self.spl(t,nu=j)[:,3:-3] for j in range(3)])
        R[:,(t==self.raw.t[0])|(t==self.raw.t[-1])]=0.
        return R

    def angular(self,u):
        return np.array([np.where(self.sine[None,:],np.sin(u[:,None]*self.k+j*np.pi/2),
                                  np.cos(u[:,None]*self.k+j*np.pi/2))*self.k**j for j in range(3)])

    def definition(self,original,x):
        # Basis amplitude is in physical XYZ. The Fourier convention is
        # Re(c_k exp(iku)), so y sine increments have multiplier -i.
        C=self.radial(self.raw.t)@x.reshape(self.nrad,self.ncol)
        out={k:v.copy() for k,v in original.items()}
        a=out["real_Fourier_coefficients"]
        for j,(axis,k,si) in enumerate(zip(self.axes,self.k,self.sine,strict=True)):
            a[:,:,k,axis]+=C[:,:,j]*(-1j if si else 1.)
        if not (np.array_equal(a[:,0],original["real_Fourier_coefficients"][:,0]) and
                np.array_equal(a[:,-1],original["real_Fourier_coefficients"][:,-1])):
            raise ArithmeticError("A physical end two-jet changed")
        return out


# Packed jets X, T=X_t, U=X_u/p, X_tt, X_tu/p, X_uu/p². Contracting the last
# three with the physical unit normal removes chart-Christoffel terms.
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))


class Evaluation:
    def __init__(self,space,setting,held=False):
        self.space=space;r=space.raw
        n=int(setting["angles"]);nr=int(setting["radial"])
        if n%4 or n<=2*max(space.k):raise ValueError("Undersampled physical azimuth")
        offset=.37 if held else 0.
        self.u=2*np.pi*(np.arange(n)+offset)/n
        regular=r.B*(np.arange(nr)+(.47 if held else .5))/nr
        self.t=np.unique(np.clip(np.r_[0.,.05,r.A,regular,r.profile.starts,r.B-closed.WIDTH,r.B],0,r.B))
        self.p=np.array([r.radius(t) for t in self.t])
        self.R=space.radial(self.t);self.S=space.angular(self.u)
        self.base=closed.Closed(r,self.u,int(setting.get("waist_order",20)))
        jets=[self.base.jets(t) for t in self.t]
        self.origin=np.stack([np.stack([z[a,b] for z in jets])/self.p[:,None,None]**b for a,b in ORDERS],axis=2)
        self.shape=self.origin.shape[:2]

    def apply(self,x):
        out=np.zeros_like(self.origin)
        rows=x.reshape(self.space.nrad,self.space.ncol)
        for j,(a,b) in enumerate(ORDERS):
            amp=(self.R[a]@rows)/self.p[:,None]**b
            for d in range(3):
                use=self.space.axes==d
                out[:,:,j,d]=amp[:,use]@self.S[b][:,use].T
        return out

    def transpose(self,force):
        out=np.zeros((self.space.nrad,self.space.ncol))
        for j,(a,b) in enumerate(ORDERS):
            for d in range(3):
                use=self.space.axes==d
                out[:,use]+=self.R[a].T@((force[:,:,j,d]@self.S[b][:,use])/self.p[:,None]**b)
        return out.ravel()

    def scale(self):
        # Scale unknowns once per spatial grid, retaining physical coefficients.
        total=np.ones((self.space.nrad,self.space.ncol))
        for a,b in ORDERS[1:]:
            w=1. if a+b==1 else .025
            rr=np.max(abs(self.R[a])/self.p[:,None]**b,axis=0)
            total+=w*rr[:,None]*self.space.k[None,:]**b
        return (1/total).ravel()


class Marks:
    def __init__(self,grid):
        self.grid=grid;r=grid.space.raw
        n=len(grid.u)
        angles=np.unique(np.linspace(0,n-1,min(36,n)).astype(int))
        ri=np.unique(np.r_[np.linspace(0,len(grid.t)-1,min(19,len(grid.t))).astype(int),
                          np.argmin(abs(grid.t-r.A)),len(grid.t)-1])
        iu,iv=np.meshgrid(ri,angles,indexing="ij")
        self.tags=np.column_stack((iu.ravel(),iv.ravel()))
        disk=[]
        for rad in (r.R,r.R*.5,0.):
            z,_=closed.disk_jets(rad,grid.u,r.sigma,r.pole);disk.append(z[0,0])
        cyl=grid.base.waist[0].copy();cyl[:,2]=0.
        self.fixed=np.stack([cyl,*disk])
        self.fixed_tags=np.array([(i,j) for i in range(len(self.fixed)) for j in angles])
        self.quarter=n//4

    def points(self,Y,shift):
        n=len(self.grid.u)
        i,j=self.tags.T;f,g=self.fixed_tags.T
        v=np.vstack((Y[i,(j+shift)%n],self.fixed[f,(g+shift)%n]))
        return np.vstack((v,v*closed.REFLECT))

    def read(self,Y):
        P=self.points(Y,0);Q=self.points(Y,self.quarter)
        ap=squareform(pdist(P));aq=squareform(pdist(Q))
        di=np.unravel_index(np.argmax(ap),ap.shape)
        ij=np.unravel_index(np.argmax(abs(ap-aq)),ap.shape)
        D=float(ap[di]);w=float(abs(ap[ij]-aq[ij])/2)
        if D<=0:raise ArithmeticError("The true position cloud collapsed")
        def force(points,pair,shift):
            out=np.zeros_like(Y)
            i,j=pair;v=points[i]-points[j];dist=np.linalg.norm(v)
            if dist<1e-14:return out
            for k,sign in ((i,1),(j,-1)):
                m=k%(len(points)//2)
                if m>=len(self.tags):continue
                ir,iu=self.tags[m];u=(iu+shift)%len(self.grid.u)
                z=sign*v/dist
                out[ir,u]+=z if k<len(points)//2 else z*closed.REFLECT
            return out
        dD=force(P,di,0)
        dw=np.sign(ap[ij]-aq[ij])*(force(P,ij,0)-force(Q,ij,self.quarter))/2
        a=P-P.mean(axis=0);cc=Q-Q.mean(axis=0);ll,_,rr=np.linalg.svd(a.T@cc)
        rms=float(np.sqrt(np.mean(np.sum((cc-a@(ll@rr))**2,axis=1))))
        return D,w,dD,dw,dict(sampled_D_lower=D,pairwise_material_lower=w,
             full_O3_RMS_lower=rms,ratio_using_sampled_D=w/D,global_material_ratio_certified=False,
             active_D_pair=[int(v) for v in di],active_material_pair=[int(v) for v in ij])

def vdot(a,b):
    return np.einsum("...j,...j->...",a,b)


class Objective:
    def __init__(self,grid,settings):
        self.grid=grid;self.marks=Marks(grid);self.settings=settings
        self.right=grid.scale()

    def linearize(self,x):
        f=self.grid.origin+self.grid.apply(x)
        X,T,U,TT,TU,UU=np.moveaxis(f,2,0)
        cross=np.cross(T,U);area=np.linalg.norm(cross,axis=-1)
        smooth=np.sqrt(area**2+1e-16);N=cross/smooth[:,:,None]
        denom=max(1,np.prod(self.grid.shape))**.5
        D,mat,dD,dmat,obs=self.marks.read(X)
        r=D*.1
        # Six local rows. The two Loewner eigenvalue rows are computed in the
        # material basis. The bound +-r II <= I is equivalent to |k_i|<=1/r
        # at a regular point. A positive-star-support row also detects folds.
        H=np.zeros((*self.grid.shape,6))
        G=np.zeros((*self.grid.shape,6,6,3))
        dscale=np.zeros_like(H)
        E,F,V=vdot(T,T),vdot(T,U),vdot(U,U)
        H[:,:,0]=E-1;G[:,:,0,1]=2*T
        H[:,:,1]=F;G[:,:,1,1]=U;G[:,:,1,2]=T
        H[:,:,2]=V-1;G[:,:,2,2]=2*U
        gram=np.max(abs(H[:,:,:3]),axis=(0,1))
        w4=float(self.settings["gram_quartic_weight"])
        for j in range(3):
            val=H[:,:,j].copy();g=np.sqrt(1+w4*val**2)
            H[:,:,j]=val*g
            G[:,:,j]*=((1+2*w4*val**2)/g)[:,:,None,None]
        # A small positive floor in the optimization guard supplies force on
        # rank-defective cells. Reported support and principal values below
        # use the actual, unregularized coordinate derivatives.
        aa=np.sqrt(area**2+.12**2)
        support=-vdot(X,cross)
        H[:,:,3]=support-r*aa
        G[:,:,3,0]=-cross
        P=-X-r*cross/aa[:,:,None]
        G[:,:,3,1]=np.cross(U,P);G[:,:,3,2]=np.cross(P,T)
        dscale[:,:,3]=-.1*aa
        ee=vdot(cross,TT);ff=vdot(cross,TU);gg=vdot(cross,UU)
        gaps=[]
        for j,sign in ((4,1.),(5,-1.)):
            matrix=np.empty((*self.grid.shape,2,2))
            matrix[:,:,0,0]=smooth*E+sign*r*ee
            matrix[:,:,0,1]=matrix[:,:,1,0]=smooth*F+sign*r*ff
            matrix[:,:,1,1]=smooth*V+sign*r*gg
            lam,vec=np.linalg.eigh(matrix)
            gaps.append(float(np.min(lam[:,:,1]-lam[:,:,0])))
            a=vec[:,:,0,0,None];b=vec[:,:,1,0,None]
            vel=a*T+b*U
            acc=a*a*TT+2*a*b*TU+b*b*UU
            speed=vdot(vel,vel)
            P=N*speed[:,:,None]+sign*r*acc
            H[:,:,j]=lam[:,:,0]
            G[:,:,j,1]=np.cross(U,P)+2*smooth[:,:,None]*a*vel
            G[:,:,j,2]=np.cross(P,T)+2*smooth[:,:,None]*b*vel
            G[:,:,j,3]=sign*r*a*a*cross;G[:,:,j,4]=sign*r*2*a*b*cross;G[:,:,j,5]=sign*r*b*b*cross
            dscale[:,:,j]=sign*.1*vdot(cross,acc)
        # Negative eigenvalues or insufficient support enter the objective.
        # At a repeated eigenvalue the chosen vector is a valid subgradient.
        for j,w in ((3,self.settings["support_weight"]),(4,self.settings["curvature_weight"]),
                    (5,self.settings["curvature_weight"])):
            weight=float(w)*(H[:,:,j]<0.)
            H[:,:,j]*=weight;G[:,:,j]*=weight[:,:,None,None];dscale[:,:,j]*=weight
        H/=denom;G/=denom;dscale/=denom
        deficit=max(0.,float(self.settings["target_material_ratio"])*D-mat)
        wmat=float(self.settings["material_weight"])
        macro_force=wmat*(float(self.settings["target_material_ratio"])*dD-dmat)*(deficit>0.)
        residual=np.r_[H.ravel(),wmat*deficit]
        regular=area>1e-10
        mins=np.sqrt(np.maximum(0.,(E+V)/2-np.hypot((E-V)/2,F)))
        principal=None;smallest=None
        if np.any(regular):
            area2=area[regular]**2
            et,ft,gt=ee[regular]/area[regular],ff[regular]/area[regular],gg[regular]/area[regular]
            mean=(et*V[regular]-2*ft*F[regular]+gt*E[regular])/(2*area2)
            curvature=(et*gt-ft*ft)/area2
            principal=max(float(np.max(abs(mean)+np.sqrt(np.maximum(0.,mean*mean-curvature)))),
                          closed.parent.lower.K_HIGH,float(np.sqrt(1+self.grid.space.raw.sigma/np.cos(self.grid.space.raw.R)**2)))
            smallest=min(float(np.min(support[regular]/area[regular])),
                         self.grid.space.raw.pole*np.cos(.12)-self.grid.space.raw.R)
        obs.update(strong_relative_Gram=gram.tolist(),smallest_sampled_material_singular=float(mins.min()),
             least_signed_star_support=smallest,orientation_reversed_or_zero=int(np.count_nonzero(support<=0)),
             actual_maximum_sampled_principal=principal,numerical_rank_defects=int(np.count_nonzero(~regular)),
             sampled_D_times_curvature_over_10=None if principal is None else D*principal/10,
             compressed_Loewner_eigenvalue_gaps=gaps,objective_norm=float(np.linalg.norm(residual)))
        def forward(v):
            y=self.grid.apply(self.right*np.asarray(v).ravel());d=np.sum(dD*y[:,:,0])
            h=np.einsum("abijk,abjk->abi",G,y,optimize=True)+dscale*d
            return np.r_[h.ravel(),np.sum(macro_force*y[:,:,0])]
        def transpose(v):
            flat=np.asarray(v).ravel();h=flat[:-1].reshape(H.shape)
            y=np.einsum("abijk,abi->abjk",G,h,optimize=True)
            y[:,:,0]+=np.sum(dscale*h)*dD+flat[-1]*macro_force
            return self.right*self.grid.transpose(y)
        op=LinearOperator((len(residual),self.grid.space.n),matvec=forward,rmatvec=transpose,dtype=float)
        return residual,op,obs


def diagnostics(obj,x):
    r,J,info=obj.linearize(x);n=len(x)
    seed=np.sin(np.arange(1,n+1)*.731)
    seed/=np.linalg.norm(seed);test=np.cos(np.arange(1,len(r)+1)*.117)
    test/=np.linalg.norm(test)
    lhs=float(test@(J@seed));rhs=float(seed@(J.T@test))
    info["Jacobian_adjoint_pair_relative_error"]=abs(lhs-rhs)/(1+abs(lhs)+abs(rhs))
    e=1e-6
    a=obj.linearize(x+e*obj.right*seed)[0];b=obj.linearize(x-e*obj.right*seed)[0]
    d=(a-b)/(2*e)
    # Active diameter/material witnesses, hinge boundaries and repeated
    # 2x2 eigenvalues can make a centered derivative nonunique.
    info["centered_true_objective_directional_difference"]=float(np.linalg.norm(d-J@seed)/(1+np.linalg.norm(d)))
    return info


def solve(obj,x,setting,checkpoint):
    history=[];mu=float(setting["damping"])
    for j in range(int(setting["updates"])):
        residual,J,pre=obj.linearize(x)
        sol=lsmr(J,-residual,damp=mu,atol=2e-5,btol=2e-5,maxiter=int(setting["lsmr_iterations"]))
        step=obj.right*sol[0]
        limit=float(setting["physical_step_limit"])
        if np.max(abs(step))>limit: step*=limit/np.max(abs(step))
        row=dict(iteration=j,before=pre,lsmr_stop=int(sol[1]),lsmr_iterations=int(sol[2]),
                 damping=mu,maximum_coefficient_suggestion=float(np.max(abs(step))),accepted=False)
        for mult in (1.,.5,.25,.125,.0625,.03125,.015625):
            y=x+mult*step;new,_,out=obj.linearize(y)
            if np.isfinite(new).all() and np.linalg.norm(new)<np.linalg.norm(residual)*(1-1e-8):
                row.update(accepted=True,fraction=mult,after=out)
                x=y;mu=max(mu*.65,1e-5);break
        history.append(row);checkpoint(x,history)
        if not row["accepted"]:
            mu*=6
            if np.linalg.norm(step)<1e-11 or mu>20:break
    return x,history

def saved(out,tag,definition):
    f=out/(tag+".npz");tmp=out/(tag+".partial.npz")
    np.savez_compressed(tmp,**definition);tmp.replace(f)
    return dict(name=f.name,bytes=f.stat().st_size,sha256=closed.digest(f))


def handoff_error(grid,newgrid,x):
    if not np.array_equal(grid.t,newgrid.t) or not np.array_equal(grid.u,newgrid.u):
        raise ValueError("Different held material addresses")
    return [closed.maxnorm(v) for v in np.moveaxis(grid.origin+grid.apply(x)-newgrid.origin,2,0)]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ("parent","config","out"):ap.add_argument("--"+arg,type=Path,required=True)
    opt=ap.parse_args();cfg=json.loads(opt.config.read_text())
    root=opt.out;root.mkdir(parents=True,exist_ok=True);beg=time.perf_counter_ns()
    out=dict(status="entered",levels=[],source_sha256=closed.digest(Path(__file__)),
             repeated_Codazzi_or_Gauss_fits=0,complete_C2_position=True,
             intrinsic_metric_frozen=True,single_absolute_polar_disk=True,
             fixed_physical_patch_width=closed.WIDTH,all_time_distinct_image_or_reach_proved=False)
    def save():
        out["science_ns"]=time.perf_counter_ns()-beg
        tmp=root/"summary.tmp";tmp.write_text(json.dumps(out,allow_nan=False)+"\n");tmp.replace(root/"summary.json")
    save()
    old_waist=(closed.parent.lower.K_LOW,closed.parent.lower.K_HIGH,closed.parent.lower.SWITCH)
    try:
        ref=cfg["parent"];summary=opt.parent/"summary.json"
        if closed.digest(summary)!=ref["summary_sha256"]:raise ValueError("Different closed-sphere parent")
        parent=json.loads(summary.read_bytes())
        row=next(row for row in parent["levels"] if row["parent_level"]==ref["source_level"])
        if row["coefficient_archive"]["sha256"]!=ref["definition_sha256"]:
            raise ValueError("Different preserved finite sphere")
        definition=closed.checked_npz(opt.parent,row["coefficient_archive"])
        par=cfg["new_material"]
        if (par["A"]!=".1" or par["W"]!="1.83" or par["R"]!=".1" or
                par["metric_proof"]!="792f0ffd2511d8c0121cbc5a34e4f6567dcbece1"):
            raise ValueError("A different material requires different certificates")
        from fractions import Fraction
        requested=Fraction(cfg["physical_waist_low"])
        prior=Fraction(int(definition.get("true_waist_curvature_numerator",3)),
                       int(definition.get("true_waist_curvature_denominator",10)))
        if str(prior)!=str(ref["physical_waist_low"]):
            raise ValueError("Prior true waist does not match its archived identity")
        radius=Fraction(cfg["physical_waist_radius"])
        oldradius=Fraction(int(definition.get("true_waist_radius_numerator",8)),
                           int(definition.get("true_waist_radius_denominator",25)))
        if str(oldradius)!=str(ref["physical_waist_radius"]):raise ValueError("Different prior physical waist radius")
        install_waist(radius,requested)
        definition["true_waist_radius_numerator"]=np.array(radius.numerator)
        definition["true_waist_radius_denominator"]=np.array(radius.denominator)
        if (radius,requested)==(Fraction(299,1000),Fraction(11,40)):
            out["new_waist_exact_budget"]=certificate_for_new_waist()
        definition["true_waist_curvature_numerator"]=np.array(requested.numerator)
        definition["true_waist_curvature_denominator"]=np.array(requested.denominator)
        out.update(prior_physical_waist_low=str(prior),selected_physical_waist_low=str(requested),
            replaced_physical_boundary=(prior!=requested or oldradius!=radius),old_lower_Cauchy_trace_assumed_exact=False,
            selected_physical_waist_radius=str(radius),prior_physical_waist_radius=str(oldradius),
            conditional_reach_implies_macro=(radius==Fraction(299,1000) and requested==Fraction(11,40)))
        original=definition["real_Fourier_coefficients"]
        out["source_definition_sha256"]=ref["definition_sha256"]
        out["incoming_parent_directed_Gram"]=row.get("local_directed_Gram",[])
        if not any(s["updates"] for s in cfg["levels"]) or cfg["levels"][-1]["updates"]:
            raise ValueError("Require actual position updates and a separate fixed-field read")
        previous_sha=None
        for i,setting in enumerate(cfg["levels"]):
            r=restore(definition,par);space=Space(r,setting);x=np.zeros(space.n)
            rec=dict(level=i,settings=setting,variables=space.n,radial_basis_dimension=space.nrad,
                     angular_modes_by_component=[space.k[space.axes==d].tolist() for d in range(3)])
            out["levels"].append(rec);save()
            if setting["updates"]:
                fit=Objective(Evaluation(space,setting["training"]),setting)
                rec["initial"]=diagnostics(fit,x);save()
                def checkpoint(y,history):
                    rec["updates"]=history
                    rec["checkpoint"]=saved(root,"direct-XYZ-closed-"+str(i),space.definition(definition,y))
                    save()
                x,history=solve(fit,x,setting,checkpoint)
                rec["updates"]=history
            else:
                rec["updates"]=[]
            next_def=space.definition(definition,x)
            if not np.array_equal(next_def["real_Fourier_coefficients"][:,0],original[:,0]):
                raise ArithmeticError("The complete true-waist two-jet changed")
            if not np.array_equal(next_def["real_Fourier_coefficients"][:,-1],original[:,-1]):
                raise ArithmeticError("The single true disk two-jet changed")
            held=Evaluation(space,setting["held"],held=True)
            newraw=restore(next_def,par)
            newspace=Space(newraw,setting)
            newheld=Evaluation(newspace,setting["held"],held=True)
            rec["representation_six_jet_difference"]=handoff_error(held,newheld,x)
            rec["independent"]=Objective(newheld,setting).linearize(np.zeros(newspace.n))[2]
            if not setting["updates"] and not np.array_equal(definition["real_Fourier_coefficients"],next_def["real_Fourier_coefficients"]):
                raise ArithmeticError("The independent held level changed the physical position")
            rec["definition"]=saved(root,"direct-XYZ-final-"+str(i),next_def)
            rec["identical_definition_bytes_to_previous"]=(previous_sha==rec["definition"]["sha256"])
            previous_sha=rec["definition"]["sha256"]
            definition=next_def
            p=setting["position"]
            rec["complete_position"]=closed.measure(newraw,p["angles"],p["radial"],p["waist_order"],root,"direct-XYZ-"+str(i))
            rec["coarse_continuum"]=closed.coarse_continuum(newraw);save()
            if setting.get("directed_checks"):
                rec["local_directed_Gram"]=[]
                for spec in setting["directed_checks"]:
                    result=directed_read(definition,rec["complete_position"],spec)
                    frontier=result.pop("open_rectangles",[])
                    result["open_rectangle_count"]=len(frontier)
                    if frontier:
                        f=root/("direct-XYZ-frontier-"+str(i)+"-"+str(len(rec["local_directed_Gram"]))+".json")
                        f.write_text(json.dumps(frontier)+"\n")
                        result["saved_frontier"]=dict(name=f.name,bytes=f.stat().st_size,sha256=closed.digest(f))
                    rec["local_directed_Gram"].append(result);save()
                    if result["cover_passed"] or result["proven_Gram_threshold_violation"]:break
            print("CLOSED_XYZ_STRONG_FIXED_METRIC",json.dumps(dict(level=i,variables=space.n,
                  before=rec.get("initial"),held=rec["independent"],handoff=rec["representation_six_jet_difference"],
                  position=rec["complete_position"],definition=rec["definition"],
                  directed=rec.get("local_directed_Gram"))),flush=True)
        out["status"]="measured the corrected closed XYZ maps and the frozen final map";save()
    except Exception as exc:
        out.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print("DIRECT_CLOSED_XYZ_FAILURE",out["traceback"],flush=True);raise
    finally:
        closed.parent.lower.K_LOW,closed.parent.lower.K_HIGH,closed.parent.lower.SWITCH=old_waist


if __name__=="__main__":
    main()
