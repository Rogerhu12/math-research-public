"""Solve strong Gauss and one physical polar disk on the compact redesigned material.

The lower actual 0.10 outlet and the old bridge weights are read from the official
mixed archive. The whole previous profile and its fitted terminal controls stay
in the antecedent. The new meridian is selected once, and its complete polynomial
pieces and the true polar metric remain fixed over every subsequent iteration.
"""
import argparse
import hashlib
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from scipy.signal import resample

import r938_the_mild_physical_outlet_and_full_spindle_disk_with_matched_mixed_bridge as old
import r938_frozen_full_codazzi_potential_with_strong_gauss_and_common_spindle_rim as zero
import r938_compact_true_axial_rims_for_the_new_polar_material as geometry


def number(v):return float(geometry.rational(v))
O=np.array([[0.,0.,-1.],[0.,1.,0.],[1.,0.,0.]])


class Seed:
    def __init__(self,arr,saved,row,par):
        global A,W,B
        A=number(par["A"]);W=number(par["W"]);B=A+W
        self.radius=number(par["radius"]);self.R=number(par["R"]);self.h=number(par["h"])
        if self.radius!=1.:raise ValueError("This positional solver uses a true unit round disk")
        self.sigma=1/self.h**2-1
        self.rim_scale=self.radius*np.sin(self.R)
        # The immutable parent was already reconstructed before these module-local
        # constants are changed. Each run only evaluates this one new material.
        zero.A,zero.B,zero.W=A,B,W
        old.A,old.B,old.R,old.S,old.C,old.END=A,B,self.R,self.rim_scale,np.cos(self.R),B+self.R
        key="t%06d"%round(1e6*A)
        self.basis=old.Basis(arr["u"],arr[key+"_state"],arr[key+"_shape"],row["settings"])
        self.waist_points=arr["t000000_state"][:,12:15]
        self.profile=geometry.Profile(par)
        self.sol=self.basis.antiderivatives(self.profile)
        self.amp=np.zeros((5+self.basis.ra,len(self.basis.k)))
        self.amp[0]=self.basis.N0;self.amp[1,0]=1.
        if not np.array_equal(saved["ids"],np.array(self.basis.ids,dtype=str)):
            raise ValueError("The warm retained spatial weights have different labels")
        for w,(_,name,j) in zip(saved["coefficients"],self.basis.ids,strict=True):
            self.amp[5+j]+=w*self.basis.atoms[name]
    def modal(self,t):
        k=self.basis.k;p=self.profile.at(t)[0];z=self.sol(t);J,I,H=np.split(z[1:],3)
        return np.stack(((self.basis.L0+k*self.basis.M0*z[0]+I@self.amp-k*k*(H@self.amp))/p,
                        (self.basis.M0-k*(J@self.amp))/p**2,self.basis.radial_sources(t,self.profile)@self.amp))


def disk_with_tangent(r,u,sigma):
    """Physical spindle and its analytic derivative with respect to extrusion sigma.
    The intrinsic radius, angular labels and dr²+sin(r)²du² are independent of sigma.
    """
    h=1/np.sqrt(1+sigma);hp=-h**3/2
    sr,cr=np.sin(r),np.cos(r)
    cu,su=np.cos(u),np.sin(u)
    ct=sr*cu;a=1-ct**2;st=np.sqrt(a)
    theta=np.arccos(ct)
    alpha=np.arctan2(sr*su,cr)/h
    ap=-alpha*hp/h
    ca,sa=np.cos(alpha),np.sin(alpha)
    zp=np.sqrt(1-(h*ct)**2);dzp=-h*hp*ct**2/zp
    nodes,ww=np.polynomial.legendre.leggauss(26)
    dz=(theta-np.pi/2)/2
    cq=np.cos(np.pi/2+dz[:,None]*(1+nodes))
    sq=np.sqrt(1-(h*cq)**2)
    height=dz*(sq@ww);dheight=dz*((-h*hp*cq*cq/sq)@ww)
    X=np.column_stack((h*st*ca,h*st*sa,height))
    dX=np.column_stack((st*(hp*ca-h*sa*ap),st*(hp*sa+h*ca*ap),dheight))
    V=np.column_stack((h*ct*ca,h*ct*sa,zp));dV=np.column_stack((ct*(hp*ca-h*sa*ap),ct*(hp*sa+h*ca*ap),dzp))
    P=np.column_stack((-st*sa,st*ca,0*u));dP=np.column_stack((-st*ca*ap,-st*sa*ap,0*u))
    N=np.column_stack((-zp*ca,-zp*sa,h*ct));dN=np.column_stack((-dzp*ca+zp*sa*ap,-dzp*sa-zp*ca*ap,hp*ct))
    def frame(V,P,N):
        e=(su/st)[:,None]*V+(cr*cu/a)[:,None]*P
        T=(cr*cu/st)[:,None]*V-(su/a)[:,None]*P
        return np.stack((e,T,N),axis=-1)
    return X,frame(V,P,N),dX,frame(dV,dP,dN)


class EndTransfer:
    """Only the extrinsic prescribed terminal shape changes on the same material."""
    def __init__(self,parent):
        self.parent=parent
        self.k=k=parent.basis.k
        J,I,H=np.split(parent.sol(B)[1:],3)
        self.Js=J;self.Is=I
        self.im=np.stack([I[j]-k*k*H[j] for j in (2,3,4)])
        self.den=J[2]*self.im[1]-J[3]*self.im[0]
        if min(J[2:4])<=0 or abs(I[3])<1e-5 or np.min(self.den[1:]/(J[2]*J[3]*k[1:]**2))<1e-4:
            raise ValueError("Original two-pulse terminal rank failed on the frozen material")
        self.reference=np.zeros((3,len(k)))
        self.cache=None

    def goal(self,sigma):
        u=self.parent.basis.u
        a=1-(np.sin(self.parent.R)*np.cos(u))**2
        lam=np.sqrt(1+sigma/a);dl=1/(2*a*lam)
        g1=-np.sin(u)/np.sqrt(a);g2=-np.cos(self.parent.R)*np.cos(u)/np.sqrt(a)
        def triple(l,v):
            vals=(l+v*g1*g1,v*g1*g2,l+v*g2*g2)
            return np.stack([old.spectrum(val,i==1)/self.parent.radius for i,val in enumerate(vals)])
        return triple(lam,1/lam-lam),triple(dl,-(1+1/lam**2)*dl)

    def controls(self,sigma):
        if self.cache is None or self.cache[0]!=sigma:
            goal,dgoal=self.goal(sigma)
            def solve_pulses(g):
                k=self.k;J=self.Js
                h3=g[2].copy()
                mu=self.parent.rim_scale**2*g[1]+k*J[4]*h3
                ell=self.parent.rim_scale*g[0]-self.im[2]*h3
                sel=-mu[1:]/k[1:]
                h1=np.zeros_like(k,dtype=float);h2=h1.copy()
                h1[1:]=(sel*self.im[1,1:]-J[3]*ell[1:])/self.den[1:]
                h2[1:]=(J[2]*ell[1:]-sel*self.im[0,1:])/self.den[1:]
                h2[0]=ell[0]/self.Is[3]
                return np.stack((h1,h2,h3))
            self.cache=(sigma,solve_pulses(goal-self.reference),solve_pulses(dgoal))
        return self.cache[1:]

    def rows(self,ts):
        k=self.k;rows=[]
        for t in ts:
            p=self.parent.profile.at(t)[0]
            J,I,H=np.split(self.parent.sol(t)[1:],3)
            f=self.parent.basis.radial_sources(t,self.parent.profile)
            l=np.stack([(I[j]-k*k*H[j])/p for j in (2,3,4)])
            m=np.stack([-k*J[j]/p**2 for j in (2,3,4)])
            n=np.stack([np.full(len(k),f[j]) for j in (2,3,4)])
            rows.append(np.stack((l,m,n)))
        return np.stack(rows)

    def modal(self,ts,sigma):
        h,_=self.controls(sigma)
        return np.einsum("tijk,jk->tik",self.rows(ts),h,optimize=True)


class ReleasedValues:
    def __init__(self,pot,ts,u):
        self.base,shape=pot.bundle(ts,u)
        self.design=np.empty((*shape.shape[:-1],shape.shape[-1]+1))
        self.design[:,:,:,:-1]=shape
        self.shape=self.design[:,:,:,:-1]
        self.transfer=pot.transfer
        self.rows=self.transfer.rows(ts)
        k=self.transfer.k
        self.co=np.cos(np.outer(k,u));self.si=np.sin(np.outer(k,u))

    def read(self,x,derivative):
        h,dh=self.transfer.controls(float(x[-1]))
        def decode(h):
            v=np.einsum("tijk,jk->tik",self.rows,h,optimize=True)
            return np.stack((v[:,0]@self.co,v[:,1]@self.si,v[:,2]@self.co),axis=-1)
        v=self.base+self.shape@x[:-1]+decode(h)
        if derivative:self.design[:,:,:,-1]=decode(dh)
        return v,self.design


class Pot(zero.Potential):
    def __init__(self, parent, cfg):
        count=cfg["radial_cells"];top=cfg["angular_top"]
        if count<3 or top<2 or top%2 or top>parent.basis.k[-1]:
            raise ValueError("Invalid spatial potential space")
        self.parent=parent
        self.profile=parent.profile
        self.modes=np.arange(0,top+1,2)
        self.knots=np.unique(np.r_[0.,1.,np.arange(1,count)/count,.015,.22,.47,.53,.985,*parent.profile.edges])
        knots=np.r_[[0.]*5,self.knots,[1.]*5]
        n=len(knots)-6
        self.spl=BSpline(knots,np.eye(n),5,extrapolate=False)
        self.d3=self.profile.d2.deriv()/W
        self.d4=self.d3.deriv()/W
        self.width=n-6
        self.sections=[]
        # Each mean basis element vanishes at both ends. Eliminate one weighted
        # integral by its largest absolute entry, including through zeros of p'.
        self.quadratures={}
        b=self.integral([1.],32)[-1]
        self.pivot=int(np.argmax(abs(b)))
        if abs(b[self.pivot])<=1e-10:
            raise ArithmeticError("Unresolved angular-mean transfer on the selected p")
        keep=np.delete(np.arange(len(b)),self.pivot)
        self.mean_matrix=np.eye(len(b))[:,keep]
        self.mean_matrix[self.pivot]=-b[keep]/b[self.pivot]
        self.mean_check=float(np.max(abs(self.integral([1.],48)[0]@self.mean_matrix)))
        if self.mean_check>1e-12:
            raise ArithmeticError("The independent mean integral does not close")
        offset=0
        for k in self.modes:
            width=self.width if k else len(keep)
            self.sections.append(slice(offset,offset+width))
            offset+=width
        self.n=offset

        self.transfer=EndTransfer(parent)
        self.transfer.reference=parent.modal(B)
    def modes_at(self,ts,x):
        v=np.stack([self.parent.modal(t) for t in ts])+self.transfer.modal(ts,float(x[-2]))
        for k,sl,r in zip(self.modes,self.sections,self.radial(ts),strict=True):
            v[:,:,k//2]+=r@x[sl]
        return v
    def overlay(self,x):
        pot=self
        class Model:
            basis=pot.parent.basis
            profile=pot.parent.profile
            sigma=float(x[-2])
            def physical_coeff(self,t,unused,co,si):
                v=pot.modes_at([t],x)[0]
                return v[0]@co,v[1]@si,v[2]@co
        return Model()


def rk4_transport(s,b,grid,nt,x,derivative):
    """True four-by-four poses at the quarter stations and their exact RK4 tangent."""
    v,D=grid.read(x[:-1],derivative)
    K=zero.matrix_field(v);I=np.eye(4);dt=W/nt
    k0,km,k1=K[:-1:2],K[1::2],K[2::2]
    u2=I+dt*k0/2;b2=u2@km
    u3=I+dt*b2/2;b3=u3@km;u4=I+dt*b3
    E=I+dt*(k0+2*b2+2*b3+u4@k1)/6
    parts=[]
    if derivative:
        null=np.zeros((4,4))
        for stage in range(3):
            for comp,G in enumerate(b,1):
                d0=G if stage==0 else null
                dm=G if stage==1 else null
                d1=G if stage==2 else null
                db2=(dt/2)*(d0@km)+u2@dm
                db3=(dt/2)*(db2@km)+u3@dm
                db4=dt*(db3@k1)+u4@d1
                dE=dt*(d0+2*db2+2*db3+db4)/6
                parts.append((dE,D[stage:stage+2*len(E):2,:,comp]))
    F=s.copy()
    dF=np.zeros((*F.shape,len(x))) if derivative else None
    stations=[];dstations=[]
    for i,e in enumerate(E):
        if derivative:
            dF=np.einsum("uikp,ukj->uijp",dF,e,optimize=True)
            for dE,dr in parts:
                dF[:,:,:,:-1]+=(F@dE[i])[:,:,:,None]*dr[i,:,None,None,:]
        F=F@e
        if i+1 in (nt//4,nt//2,3*nt//4,nt):
            stations.append(F.copy())
            if derivative:dstations.append(dF.copy())
    return stations,dstations


class Physical:
    def __init__(self,pot,s):
        self.s=s;nt=s["seam_steps"];n=s["seam_angles"]
        if nt%4 or n%8:raise ValueError("Physical sample needs integer quarter shifts")
        self.seed=pot.parent;self.n=n;self.nt=nt
        self.u=np.arange(n)*2*np.pi/n
        self.pick=np.arange(0,n,n//8)
        self.grid=ReleasedValues(pot,np.linspace(A,B,2*nt+1),self.u)
        self.f=np.zeros((n,4,4))
        self.f[:,:3]=resample(self.seed.basis.pose,n,axis=0).reshape(n,4,3).transpose(0,2,1)
        self.f[:,3,3]=1.
        self.fixed=np.stack((resample(self.seed.waist_points,n,axis=0)[self.pick],self.f[self.pick,:3,3]))
        self.units=[]
        for j in (0,1):
            M=np.zeros((4,4));M[2,j]=1;M[j,2]=-1;self.units.append(M)

    def evaluate(self,x,derivative):
        sigma,zpole=x[-2:];h=1/np.sqrt(1+sigma);hp=-h**3/2
        stations,ds=rk4_transport(self.f,self.units,self.grid,self.nt,x,derivative)
        X,E,Xs,Es=disk_with_tangent(self.seed.R,self.u,sigma)
        goal=np.concatenate((O@E,(X@O.T+np.array([0,0,zpole-h]))[:,:,None]),axis=-1)
        rim=stations[-1][:,:3]-goal
        jac=ds[-1][:,:3].copy() if derivative else None
        if derivative:
            jac[:,:,:, -2]-=np.concatenate((O@Es,(Xs@O.T-np.array([0,0,hp]))[:,:,None]),axis=-1)
            jac[:,2,3,-1]-=1.
        points=[q.copy() for q in self.fixed]
        points+=[r[self.pick,:3,3] for r in stations]
        dpts=[np.zeros((8,3,len(x))) for _ in range(2)] if derivative else []
        if derivative:dpts+=[dr[self.pick,:3,3] for dr in ds]
        for rr in (self.seed.R,.5*self.seed.R,0.):
            X,_,dX,_=disk_with_tangent(rr,self.u[self.pick],sigma)
            points.append(X@O.T+np.array([0,0,zpole-h]))
            if derivative:
                dd=np.zeros((8,3,len(x)));dd[:,:,-2]=dX@O.T-np.array([0,0,hp]);dd[:,2,-1]=1.;dpts.append(dd)
        points=np.stack(points)
        plane=np.array([1.,1.,-1.])
        points=np.concatenate((points,points*plane),axis=0)
        dr=None
        if derivative:
            dr=np.stack(dpts);dr=np.concatenate((dr,dr*plane[None,None,:,None]))
        return rim,jac,cloud_observables(points,dr)


def cloud_observables(points,dr):
    """Every witness allows all of O(3) and a translation. The active finite
    branch gives a trial derivative. Re-evaluate the true maximum on each trial.
    """
    raw=points.reshape(-1,3);shift=np.roll(points,-2,axis=1).reshape(-1,3)
    i,j=np.triu_indices(len(raw),1)
    av=raw[i]-raw[j];bv=shift[i]-shift[j]
    avn=np.linalg.norm(av,axis=1);bvn=np.linalg.norm(bv,axis=1)
    D=int(np.argmax(avn));Q=int(np.argmax(abs(bvn-avn)))
    best=abs(bvn[Q]-avn[Q])/2;which="two_marked_chords"
    gradient=dg=None
    if dr is not None:
        dv=dr.reshape(len(raw),3,-1);sv=np.roll(dr,-2,axis=1).reshape(len(raw),3,-1)
        def one(ab,length,dv,ix):
            return ab[ix]@(dv[i[ix]]-dv[j[ix]])/max(length[ix],1e-15)
        dg=one(av,avn,dv,D)
        gradient=np.sign(bvn[Q]-avn[Q])*(one(bv,bvn,sv,Q)-one(av,avn,dv,Q))/2
    # Finite full-O(3) Procrustes duals. Each selection carries unit mass,
    # making its minimum weighted RMS a lower bound on supremum displacement.
    # A rank-deficient covariance can have multiple optimal rotations; keep
    # the chosen SVD branch and the actual nonsmooth acceptance test separate.
    rings=len(points)//2;svd_best=0.;rank=None
    for ii in range(rings):
        groups=[(ii,),(0,ii),(ii,rings-1)]
        for group in groups:
            labels=np.unique(np.r_[group,np.array(group)+rings])
            a=points[labels].reshape(-1,3);b=np.roll(points[labels],-2,axis=1).reshape(-1,3)
            a=a-a.mean(axis=0);b=b-b.mean(axis=0)
            U,s,Vh=np.linalg.svd(a.T@b);Qrot=U@Vh
            miss=b-a@Qrot
            rms=float(np.sqrt(np.sum(miss*miss)/len(a)));svd_best=max(svd_best,rms)
            if rms>best+1e-13:
                best=rms;which="full_O3_weighted_groups_"+str(group);rank=int(np.sum(s>s[0]*1e-12))
                if dr is not None:
                    da=dr[labels].reshape(len(a),3,-1)
                    db=np.roll(dr[labels],-2,axis=1).reshape(len(a),3,-1)
                    gradient=(np.einsum("ij,ijp->p",miss,db)-np.einsum("ij,ijp->p",miss@Qrot.T,da))/(len(a)*rms)
    return float(avn[D]),dg,float(best),gradient,dict(active=which,active_O3_rank=rank,largest_O3_dual=svd_best)


class Objective:
    def __init__(self,pot,s,held):
        self.s=s
        n=s["radial"];u=zero.angle_grid(s["angular"],held)
        self.ts=np.unique(np.r_[A,B,A+W*(np.arange(n)+(.319 if held else .5))/n,A+W*pot.knots,A+W*pot.profile.edges])
        self.u=u
        self.grid=ReleasedValues(pot,self.ts,u)
        self.physical=Physical(pot,s)
        p,_,q=pot.profile.at(self.ts);self.K=-q/p
        self.scale=np.sqrt(len(self.ts)*len(u))
    def evaluate(self,x,with_jac=False):
        v,D=self.grid.read(x[:-1],with_jac)
        l,m,n=v.transpose(2,0,1)
        ga=zero.curvature_residual(v,self.K)
        rim,jrim,(diam,dd,mat,dm,read)=self.physical.evaluate(x,with_jac)
        w=self.s["seam_weight"]/np.sqrt(len(rim))
        mid=(l+n)/2;dif=(l-n)/2;rr=np.sqrt(dif*dif+m*m+1e-30)
        peak=abs(mid)+rr;excess=np.maximum(0,peak-self.s["curvature_goal"])
        wc=self.s["curvature_weight"]/self.scale
        wd=self.s["diameter_weight"];wm=self.s["material_weight"]
        over=max(0.,diam-self.s["diameter_goal"])
        # The true finite dual must pay 0.3 times an explicit upper design
        # goal as well as 0.3 times the current physical chord maximum.
        witness_goal=.3*max(diam,self.s["material_diameter_goal"])
        short=max(0.,witness_goal-mat)
        residual=np.r_[ga.ravel()/self.scale,w*rim.ravel(),wc*excess.ravel(),wd*over,wm*short]
        im=np.unravel_index(np.argmax(abs(ga)),ga.shape)
        info=dict(sigma=float(x[-2]),requested_pole_height=float(x[-1]),strong_Gauss_RMS=float(np.sqrt(np.mean(ga**2))),
                  strong_Gauss_max=float(np.max(abs(ga))),Gauss_worst_location=[float(self.ts[im[0]]),float(self.u[im[1]])],
                  Gauss_radial_quarters=[float(np.max(abs(q))) for q in np.array_split(ga,4)],
                  fixed_rigid_rim_position_max=float(np.max(np.linalg.norm(rim[:,:,3],axis=1))),
                  fixed_rigid_rim_frame_max=float(np.max(abs(rim[:,:,:3]))),
                  sampled_two_sided_diameter=diam,material_witness=mat,material_witness_details=read,
                  material_over_sample_D=float(mat/diam),sampled_shape_peak=float(np.max(peak)),
                  sum_squares=float(residual@residual))
        if not with_jac:return residual,None,info
        cr=zero.row_dot(np.stack((n,-2*m,l),axis=-1),D).reshape(-1,len(x)-1)/self.scale
        cp=np.stack(((np.sign(mid)+dif/rr)/2,m/rr,(np.sign(mid)-dif/rr)/2),axis=-1)
        cc=(wc*(excess>0)[:,:,None]*zero.row_dot(cp,D)).reshape(-1,len(x)-1)
        z=wm*(short>0)*(.3*(diam>self.s["material_diameter_goal"])*dd-dm)
        J=np.vstack((np.column_stack((cr,np.zeros(len(cr)))),w*jrim.reshape(-1,len(x)),
                     np.column_stack((cc,np.zeros(len(cc)))),wd*(over>0)*dd,z))
        return residual,J,info


def newton(obj,x,iterations,limits):
    hist=[]
    for it in range(iterations):
        r,J,d=obj.evaluate(x,True)
        norms=np.maximum(np.linalg.norm(J,axis=0),1e-11)
        N=J/norms;H=N.T@N;rhs=-(N.T@r)
        eig=np.linalg.eigvalsh(H)
        d.update(iteration=it,scaled_singular_range=[float(np.sqrt(max(0.,eig[0]))),float(np.sqrt(eig[-1]))],
                 numerical_small_singular_count=int(np.sum(eig<1e-12*eig[-1])),
                 scaled_gradient_max=float(np.max(abs(rhs))))
        if it==0:
            probes=[]
            for j in (-2,-1,None):
                vec=np.zeros(len(x))
                if j is None:
                    vec=np.cos(.71+.83*np.arange(len(x)))/norms;vec/=max(1.,np.linalg.norm(vec))
                else:vec[j]=1.
                step=1.5e-6
                diff=(obj.evaluate(x+step*vec)[0]-obj.evaluate(x-step*vec)[0])/(2*step)
                val=J@vec;n0=len(obj.ts)*len(obj.u);n1=n0+12*obj.physical.n
                def error(a,b):
                    return [float(np.max(abs(a-b))),float(np.linalg.norm(a-b)/max(np.linalg.norm(a),np.linalg.norm(b),1e-13))]
                probes.append(dict(variable=("potential" if j is None else ("sigma" if j==-2 else "pole")),
                       Gauss=error(diff[:n0],val[:n0]),rigid_disk=error(diff[n0:n1],val[n0:n1]),
                       active_diameter_and_material=error(diff[-2:],val[-2:])))
            d["centered_derivative_checks"]=probes
        attempts=[];accepted=False
        for damp in obj.s["damping"]:
            HH=H+damp*np.eye(len(x));step=solve(HH,rhs,assume_a="pos")
            tail=np.clip(x[-2:]+step[-2:]/norms[-2:],limits[:,0],limits[:,1])
            step[-2:]=(tail-x[-2:])*norms[-2:]
            step[:-2]=solve(HH[:-2,:-2],rhs[:-2]-HH[:-2,-2:]@step[-2:],assume_a="pos")
            step/=norms
            for length in (1.,.5,.25,.125,.0625,.03125):
                trial=x+length*step
                with np.errstate(over="ignore",invalid="ignore"):
                    try:sval=obj.evaluate(trial)[0];cost=float(sval@sval)
                    except (FloatingPointError,np.linalg.LinAlgError):cost=np.inf
                attempts.append([float(damp),length,cost if np.isfinite(cost) else None])
                if cost<d["sum_squares"]*(1-1e-11):
                    x=trial;accepted=True;break
            if accepted:break
        d.update(accepted=accepted,trials=attempts);hist.append(d)
        if not accepted:break
    return x,hist


def held(pot,x,settings,par):
    obj=Objective(pot,settings,True)
    _,_,d=obj.evaluate(x)
    del obj
    base=pot.parent;u=zero.angle_grid(settings["angular"],True)
    co=np.cos(np.outer(base.basis.k,u));si=np.sin(np.outer(base.basis.k,u))
    ends=pot.modes_at([A,B],x)
    def decomp(v):
        return np.stack((v[:,0]@co,v[:,1]@si,v[:,2]@co),axis=-1)
    p0=pot.profile.at(A)[0]
    incoming=np.stack((base.basis.L0@co/p0,base.basis.M0@si/p0**2,base.basis.N0@co),axis=-1)
    low,top=decomp(ends);want=old.spindle(base.R,u,float(x[-2]))
    all_rad=pot.radial([A,B])
    d.update(lower_orthonormal_three_trace_max=np.max(abs(low-incoming),axis=0).tolist(),
             upper_true_spindle_three_trace_max=np.max(abs(top-want),axis=0).tolist(),
             maximal_clamped_endpoint_basis_entry=max(float(np.max(abs(r))) for r in all_rad),
             independent_angular_mean_transfer=pot.mean_check)
    mid=A+W*(pot.knots[1:]+pot.knots[:-1])/2
    p,dp,ddp=pot.profile.at(mid)
    hh=W*np.minimum(4e-5,np.diff(pot.knots)/8)
    def LMN(ts):
        z=pot.modes_at(ts,x);p=pot.profile.at(ts)[0][:,None]
        return np.stack((p*z[:,0],p*p*z[:,1],p*z[:,2]),axis=1)
    v=LMN(mid);der=(-LMN(mid+2*hh)+8*LMN(mid+hh)-8*LMN(mid-hh)+LMN(mid-2*hh))/(12*hh[:,None,None])
    k=base.basis.k
    d["independent_Codazzi_L_M_max"]=[float(np.max(abs((der[:,0]-k*v[:,1]/p[:,None]**2-
                       (dp/p)[:,None]*v[:,2])@co))),float(np.max(abs((der[:,1]+k*v[:,2])@si)))]
    sigma=float(x[-2]);q=dict(par,evaluated_sigma=str(sigma),pole=str(float(x[-1])))
    d["updated_two_axis_certificate"]=geometry.exact_axes(q,[-geometry.arb.pi()/4,geometry.arb.pi()/3])
    d["strict_two_axis_margin_preserved"]=d["updated_two_axis_certificate"] is not None
    return d


def one_disk_picture(data,model,x,level):
    """Keep the two physical rims distinct. Every point on this disk uses
    exactly one pose, including its real pole. When the rims disagree the
    collection is an open pair of pieces, with no inferred global surface tube.
    """
    from scipy.interpolate import CubicSpline
    from scipy.spatial.distance import cdist
    u=data["u"];tb=data["t"][data["t"]<=B+1e-12]
    nt=level["position_timesteps"];td=np.linspace(B,B+model.parent.R,nt+1)
    xb=data["X"][:len(tb)];fb=data["frames"][:len(tb)]
    cap=[];cap_frames=[]
    sigma,pole=x[-2:];off=np.array([0.,0.,pole-1/np.sqrt(1+sigma)])
    for t in td:
        X,E,_=old.spindle(max(0.,B+model.parent.R-t),u,sigma,True)
        cap.append(X@O.T+off);cap_frames.append(O@E)
    cap=np.stack(cap);cap_frames=np.stack(cap_frames)
    Ebridge=fb[-1].reshape(len(u),3,3).transpose(0,2,1)
    mismatch=xb[-1]-cap[0]
    frame_mismatch=Ebridge-cap_frames[0]
    dots=np.einsum("uij,uij->uj",Ebridge,cap_frames[0])
    norms=np.linalg.norm(Ebridge,axis=1)
    angles=np.arccos(np.clip(dots/np.maximum(norms,1e-15),-1.,1.))
    du=np.stack([old.lower.derivative(q) for q in cap])
    dt=CubicSpline(td,cap,axis=0)(td,1)
    radius=np.sin(B+model.parent.R-td)
    valid=radius>.002
    p=radius[valid,None]
    pin=[np.sum(dt[valid]**2,axis=2)-1,np.sum(dt[valid]*du[valid],axis=2)/p,
         np.sum(du[valid]**2,axis=2)/p**2-1]
    # Each cloud uses matching labels at every point. The two oriented limits
    # at the rim are separate rows and remain separately visible in the archive.
    bi=np.unique(np.r_[np.linspace(0,len(xb)-1,22).astype(int),np.searchsorted(tb,A)])
    ci=np.unique(np.linspace(0,len(cap)-1,9).astype(int))
    unit_ids=np.arange(len(u))[::max(1,len(u)//64)]
    xy=np.concatenate((xb[bi],cap[ci]))
    first=xy[:,unit_ids].reshape(-1,3)
    phase=xy[:,(unit_ids+len(u)//4)%len(u)].reshape(-1,3)
    plane=np.array([1.,1.,-1.]);first=np.vstack((first,first*plane));phase=np.vstack((phase,phase*plane))
    diam=mat=0.
    for j in range(0,len(first),64):
        v=cdist(first[j:j+64],first);v1=cdist(phase[j:j+64],phase)
        diam=max(diam,float(np.max(v)));mat=max(mat,float(np.max(abs(v-v1)))/2)
    a=first-first.mean(axis=0);b=phase-phase.mean(axis=0);U,s,Vh=np.linalg.svd(a.T@b)
    full_rms=float(np.sqrt(np.sum((b-a@(U@Vh))**2)/len(a)))
    max_base=float(np.max(np.linalg.norm(first,axis=1)))
    return dict(bridge_at_rim_X=xb[-1],bridge_at_rim_frame=Ebridge,
                single_disk_X=cap,single_disk_frame=cap_frames,single_disk_t=td,
                true_rim_position_difference=mismatch,true_rim_frame_difference=frame_mismatch,
                true_rim_frame_angles=angles,physical_azimuths=u),dict(
             one_rigid_polar_disk=True,retained_both_rim_limits=True,
             seam_position_max=float(np.max(np.linalg.norm(mismatch,axis=1))),
             seam_frame_max=float(np.max(abs(frame_mismatch))),
             seam_three_frame_angle_max=np.max(angles,axis=0).tolist(),
             disk_relative_position_Gram_away_from_pole=[float(np.max(abs(q))) for q in pin],
             disk_true_analytic_principal_upper=float(np.sqrt(1+sigma/np.cos(model.parent.R)**2)),
             disk_single_pole_spread=float(np.max(np.linalg.norm(cap[-1]-cap[-1,0],axis=1))),
             disk_excluded_polar_latitudes=int(np.count_nonzero(~valid)),
             combined_distinct_piece_sampled_D=diam,combined_pairwise_material_lower=mat,
             combined_full_O3_RMS_lower=full_rms,pairwise_lower_over_sampled_D=mat/diam,
             largest_sampled_distance_to_origin=max_base,
             closed_surface_verified=False,whole_reach_verified=False)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ("config","parent","out"):ap.add_argument("--"+arg,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());root=a.out;root.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    ans=dict(status="entered",source_sha256=zero.digest(Path(__file__)),levels=[],science_ns=0,
             old_shoulder_integration_repeated=False,old_bridge_fitting_repeated=False,
             selected_once_then_fixed_metric=True,complete_surface_closed=False,
             whole_space_Gram_certified=False,all_time_reach_certified=False)
    def save():
        ans["science_ns"]=time.perf_counter_ns()-start
        p=root/"summary.tmp";p.write_text(json.dumps(ans,allow_nan=False)+"\n");p.replace(root/"summary.json")
    save()
    try:
        ref=cfg["parent"];meta=a.parent/"summary.json"
        if zero.digest(meta)!=ref["summary_sha256"]:raise ValueError("Different parent return")
        rr=json.loads(meta.read_bytes())["levels"][ref["level"]]
        def get(row,sha):
            p=a.parent/row["name"]
            if p.stat().st_size!=row["bytes"] or row["sha256"]!=sha:raise ValueError("Different parent member")
            return zero.payload(p,sha)
        collar=get(rr["lower"]["checkpoint"],ref["lower_sha256"])
        archived=get(rr["field_checkpoint"],ref["bridge_sha256"])
        if str(archived["lower_file_sha256"])!=ref["lower_sha256"]:raise ValueError("Unrelated shoulder archive")
        # Check both complete old representations without reintegrating the
        # original lower flow or optimizing its failed annular coefficients.
        parent=zero.Frozen(collar,archived,rr)
        ans.update(original_shape_check=parent.old_field_check,old_design=parent.design.tolist())
        par=cfg["new_material"]
        keep="t%06d"%round(1e6*number(par["A"]))
        if keep+"_state" not in collar or keep+"_shape" not in collar:raise ValueError("Missing exact saved outlet")
        ans["directed_geometry"]=geometry.certify(cfg,collar[keep+"_state"])
        ans["full_angle_necessary_samples"]=geometry.whole_support(collar[keep+"_state"],par,old.spindle)
        print("NEW_COMPACT_MATERIAL_DIRECTED_GEOMETRY",json.dumps(ans["directed_geometry"]),flush=True)
        print("NEW_COMPACT_FULL_ANGLE_NECESSARY_SAMPLES",json.dumps(ans["full_angle_necessary_samples"]),flush=True)
        save()
        seed=Seed(collar,archived,rr,par);pot=Pot(seed,cfg)
        x=np.r_[np.zeros(pot.n),seed.sigma,number(par["pole"])]
        if not any(q["iterations"] for q in cfg["levels"]) or cfg["levels"][-1]["iterations"]:
            raise ValueError("Missing direct solve or literal fixed-field verification")
        limits=np.array(cfg["geometric_limits"],float)
        if limits.shape!=(2,2) or np.any(x[-2:]<limits[:,0]) or np.any(x[-2:]>limits[:,1]):
            raise ValueError("Initial spindle or pole outside the requested extrinsic interval")
        # Retain all original lower position slices through the actual new join.
        collar_used={k:v for k,v in collar.items() if k.startswith("t") and
                     k.endswith("_state") and int(k.split("_")[0][1:])<=round(1e6*A)}
        ans.update(new_material=par,new_meridian_segments=seed.profile.widths,
                   new_meridian_edges=seed.profile.edges.tolist(),new_meridian_boundary_p=seed.profile.p0,
                   material_parameters_frozen=True,potential_dimension=pot.n,
                   real_lower_halfperiod_error=seed.basis.symmetry_error,
                   retained_lower_times=sorted(collar_used),first_sigma=float(x[-2]),first_pole=float(x[-1]))
        ans["initial"]=held(pot,x,cfg["levels"][0]["check"],par);save()
        print("NEW_COMPACT_INITIAL_FULL_FIELD",json.dumps(ans["initial"]),flush=True)
        for i,level in enumerate(cfg["levels"]):
            rec=dict(level=i,settings=level);ans["levels"].append(rec);save()
            before=x.copy()
            if level["iterations"]:
                obj=Objective(pot,level["fit"],False)
                x,history=newton(obj,x,level["iterations"],limits);del obj
            else:history=[]
            if not level["iterations"] and not np.array_equal(x,before):
                raise ArithmeticError("Independent held read changed a physical field")
            rec["fit"]=history
            name=root/f"compact-material-field-{i}.npz"
            np.savez_compressed(name,all_coefficients=x,original_angular_weights=archived["coefficients"],
                 incoming_field_subkey=keep,pot_knots=pot.knots,modes=pot.modes,mean_elimination=pot.mean_matrix,
                 terminal_pulses=pot.transfer.controls(float(x[-2]))[0],metric_segment_names=geometry.KEYS,
                 metric_segment_widths=seed.profile.widths,metric_boundary_values=seed.profile.p0,
                 original_lower_hash=ref["lower_sha256"],original_shape_hash=ref["bridge_sha256"])
            rec["field_checkpoint"]=dict(name=name.name,bytes=name.stat().st_size,sha256=zero.digest(name));save()
            rec["held"]=held(pot,x,level["check"],par);save()
            X,measure=old.actual_position(pot.overlay(x),x,collar_used,level["position"])
            rec["meridian_wise_development"]=measure
            disk_data,rec["single_rigid_disk_and_true_bridge"]=one_disk_picture(X,pot,x,level["position"])
            disk_file=root/f"one-rigid-polar-disk-with-both-rim-limits-{i}.npz"
            np.savez_compressed(disk_file,**disk_data)
            rec["single_disk_checkpoint"]=dict(name=disk_file.name,bytes=disk_file.stat().st_size,sha256=zero.digest(disk_file))
            name=root/f"compact-material-real-positions-{i}.npz";np.savez_compressed(name,**X)
            rec["real_position_checkpoint"]=dict(name=name.name,bytes=name.stat().st_size,sha256=zero.digest(name))
            save();print("COMPACT_DIRECT_GAUSS_AND_TRUE_POSITION",json.dumps({k:v for k,v in rec.items()
                       if k not in ('fit','settings')}),flush=True)
        ans["status"]="measured all requested levels including the fixed-field independent read";save()
    except Exception as exc:
        ans.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save()
        print("COMPACT_MATERIAL_FAILURE",ans["traceback"],flush=True);raise


if __name__=="__main__":
    main()
