"""Match the actual lower shoulder to the recovered single-polar-end boundary.

Everything outside this shorter annulus is frozen. Its old full-cap field is
restricted without fitting, then a Codazzi lift supplies three new outer
shape traces. Free potentials vanish with two jets at both ends. The strong
Gauss residual and two independent physical developments meet in the interior.
"""
import argparse
import json
from pathlib import Path
import time
import traceback

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import solve
from scipy.spatial.distance import cdist

import r938_direct_strong_gauss_on_one_short_polar_cap_with_two_true_axis_joins as original
import r938_recover_the_actual_fitted_spindle_and_flat_outlet_without_refitting as polar


P = Polynomial([0.,1.])
STEP = 10*P**3-15*P**4+6*P**5
END_SLOPE = -4*P**3+7*P**4-3*P**5
END_CURVATURE = .5*P**3-P**4+.5*P**5
WEIGHT = P**3*(1-P)**3


def amplitude(shape, k):
    c=np.zeros((3,len(k)))
    for i in range(3):
        v=original.old.spectrum(shape[:,i],i==1)
        c[i,:min(len(k),len(v))]=v[:len(k)]
    return c


def decode(coeff,k,u):
    co=np.cos(np.outer(k,u))
    si=np.sin(np.outer(k,u))
    return np.stack((coeff[:,0]@co,coeff[:,1]@si,coeff[:,2]@co),axis=-1)


def exact_modes(z,dz,d2z,k,profile):
    p,v,q,d3,d4=[a[:,None] for a in profile]
    c=p*q-v**2
    dc=p*d3-v*q
    den=k*k+c
    if np.any(den<=0):
        raise ArithmeticError("Lost the nonzero-harmonic Codazzi chart")
    g=dc/den
    dg=(p*d4-q*q)/den-g*g
    V=p*p*(dz+g*z)
    Vt=2*p*v*(dz+g*z)+p*p*(d2z+g*dz+dg*z)
    return np.stack(((v/p*V-den*z)/p,-k*V/p**2,Vt/p),axis=1)


class Middle:
    def __init__(self,seed,oldpot,oldx,rim,top,cells):
        self.seed=seed
        self.oldpot=oldpot
        self.oldx=oldx.copy()
        self.profile=seed.profile
        self.k=seed.basis.k
        self.A=seed.profile.A
        self.B=float(rim["t"])
        self.W=self.B-self.A
        if abs(self.B-seed.profile.starts[5])>4e-13:
            raise ValueError("Frozen outer seam is not the start of the actual outer flat")
        self.knots=np.unique(np.r_[0.,1.,np.linspace(0.,1.,cells+1),.025,.115,.23,.39,.57,.75,.91,.975,
                     (self.profile.starts[1:5]-self.A)/self.W])
        knots=np.r_[[0.]*5,self.knots,[1.]*5]
        width=len(knots)-6
        self.spline=BSpline(knots,np.eye(width),5,extrapolate=False)
        self.w=width-6
        self.modes=np.arange(0,top+1,2)
        if top%2 or top<2 or top>=rim["u"].size//2:
            raise ValueError("Invalid free angular dimension on the actual rim")
        self.target=amplitude(rim["shape"],self.k)
        self.target_alias=float(np.max(abs(decode(self.target[None],self.k,rim["u"])[0]-rim["shape"])))
        self.shape_delta=self.target-oldpot.modes_at([self.B],oldx)[0]
        p,v,q,d3,d4=self.profile.fields(self.B)
        den=self.k[1:]**2+p*q-v*v
        g=(p*d3-v*q)/den
        gp=(p*d4-q*q)/den-g*g
        dl,dm,dn=self.shape_delta[:,1:]
        V=-p*p*dm/self.k[1:]
        zz=(v/p*V-p*dl)/den
        dz=V/p**2-g*zz
        d2z=(p*dn-2*v*V/p)/p**2-g*dz-gp*zz
        self.right=np.stack((zz,self.W*dz,self.W**2*d2z))
        self.mean_end=p*self.shape_delta[2,0]
        # The physical mean N=pn interpolates its terminal value. The second
        # column a*b with b>0 has strictly positive weighted terminal moment.
        self.quadratures={}
        m=self.integrals([1.],36)[0]
        if m[1]<=1e-8:
            raise ValueError("Insufficient mean-control moment")
        self.mean_pulse=(p*self.shape_delta[0,0]-m[0]*self.mean_end)/m[1]
        idx=np.argmax(abs(m[2:]))
        keep=np.delete(np.arange(len(m)-2),idx)
        self.mean_transform=np.eye(len(m)-2)[:,keep]
        self.mean_transform[idx]=-m[2:][keep]/m[2+idx]
        self.mean_residual=float(np.max(abs(self.integrals([1.],52)[0,2:]@self.mean_transform)))
        self.ranges=[]
        n=0
        for k in self.modes:
            width=len(keep) if k==0 else self.w
            self.ranges.append(slice(n,n+width));n+=width
        self.n=n
        self._modal_cache={}

    def integrals(self,zz,order=36):
        if order not in self.quadratures:
            self.quadratures[order]=[*leggauss(order),None]
        xx,ww,base=self.quadratures[order]
        def part(lo,hi):
            z=(hi+lo+(hi-lo)*xx)/2
            p,v,_=self.profile.at(self.A+self.W*z)
            a=v/p
            basis=np.column_stack((STEP(z),a*WEIGHT(z),self.spline(z)[:,1:-1]))
            return self.W*(hi-lo)/2*((ww*a)@basis)
        if base is None:
            base=[np.zeros(self.spline.c.shape[0])]
            for lo,hi in zip(self.knots[:-1],self.knots[1:]):
                base.append(base[-1]+part(lo,hi))
            self.quadratures[order][2]=base
        vals=[]
        for z in np.atleast_1d(zz):
            j=np.clip(np.searchsorted(self.knots,z,side="right")-1,0,len(base)-2)
            vals.append(base[j]+part(self.knots[j],z))
        return np.stack(vals)

    def modal_base(self,ts):
        ts=np.atleast_1d(ts).astype(float)
        key=ts.tobytes()
        if key in self._modal_cache:return self._modal_cache[key]
        z=np.clip((ts-self.A)/self.W,0.,1.)
        phys=self.profile.fields(ts);p,v=phys[:2]
        out=self.oldpot.modes_at(ts,self.oldx)
        arr=[]
        for order in range(3):
            H=np.stack([f.deriv(order)(z)/self.W**order for f in (STEP,END_SLOPE,END_CURVATURE)],axis=1)
            arr.append(H@self.right)
        out[:,:,1:]+=exact_modes(*arr,self.k[1:],phys)
        perf=self.integrals(z)
        out[:,0,0]+=(perf[:,0]*self.mean_end+perf[:,1]*self.mean_pulse)/p
        out[:,2,0]+=(STEP(z)*self.mean_end+v/p*WEIGHT(z)*self.mean_pulse)/p
        if len(self._modal_cache)<25:self._modal_cache[key]=out
        return out

    def columns(self,ts):
        ts=np.atleast_1d(ts)
        z=np.clip((ts-self.A)/self.W,0.,1.)
        fields=self.profile.fields(ts);p=fields[0,:,None]
        b=self.spline(z)
        meanL=self.integrals(z)[:,2:]@self.mean_transform
        meanN=b[:,1:-1]@self.mean_transform
        cols=[np.stack((meanL/p,0*meanL,meanN/p),axis=1)]
        db=self.spline(z,1)[:,3:-3]/self.W
        d2b=self.spline(z,2)[:,3:-3]/self.W**2
        for k in self.modes[1:]:
            cols.append(exact_modes(b[:,3:-3],db,d2b,k,fields))
        return cols

    def modes_at(self,ts,x):
        v=self.modal_base(ts).copy()
        for k,sl,col in zip(self.modes,self.ranges,self.columns(ts),strict=True):
            v[:,:,k//2]+=col@x[sl]
        return v

    def arrays(self,ts,u):
        ts=np.asarray(ts)
        base=decode(self.modal_base(ts),self.k,u)
        J=np.zeros((*base.shape,self.n))
        for k,sl,col in zip(self.modes,self.ranges,self.columns(ts),strict=True):
            phase=np.stack((np.cos(k*u),np.sin(k*u),np.cos(k*u)),axis=1)
            J[:,:,:,sl]=col[:,None,:,:]*phase[None,:,:,None]
        return base,J

def pose(e,T,N,X):
    out=np.zeros((len(e),4,4))
    out[:,:3,:]=np.stack((e,T,N,X),axis=-1)
    out[:,3,3]=1
    return out


class March:
    """Two physical poses move towards the same material circle, from opposite sides."""
    def __init__(self,mid,u,ts,start):
        self.u=u
        self.start=start
        self.ts=ts
        self.pick=np.unique(np.linspace(0,len(ts)-1,5).astype(int))[1:]
        fine=np.empty(2*len(ts)-1)
        fine[::2]=ts;fine[1::2]=(ts[:-1]+ts[1:])/2
        self.base,self.D=mid.arrays(fine,u)
        self.unit=[]
        for j in (0,1):
            M=np.zeros((4,4));M[2,j]=1.;M[j,2]=-1.
            self.unit.append(M)

    def run(self,x,derivative=False,full=False):
        v=self.base+self.D@x
        K=original.zero.matrix_field(v)
        a,b,c=K[:-1:2],K[1::2],K[2::2]
        dt=np.diff(self.ts)[:,None,None,None]
        I=np.eye(4)
        h2=I+dt*a/2;w2=h2@b
        h3=I+dt*w2/2;w3=h3@b
        h4=I+dt*w3
        E=I+dt*(a+2*w2+2*w3+h4@c)/6
        F=[self.start]
        for tx in E:F.append(F[-1]@tx)
        F=np.asarray(F)
        if not derivative:return F if full else F[self.pick],None
        derivatives=[]
        for stage in range(3):
            for j,M in enumerate(self.unit,1):
                da=M if stage==0 else np.zeros((4,4))
                db=M if stage==1 else np.zeros((4,4))
                dc=M if stage==2 else np.zeros((4,4))
                dw2=(dt*da/2)@b+h2@db
                dw3=(dt*dw2/2)@b+h3@db
                dw4=(dt*dw3)@c+h4@dc
                dE=dt*(da+2*dw2+2*dw3+dw4)/6
                derivatives.append((F[:-1]@dE,self.D[stage:stage+2*len(E):2,:,j]))
        results=[]
        for i in self.pick:
            suffix=np.broadcast_to(I,(len(self.u),4,4)).copy()
            tangent=np.zeros((len(self.u),4,4,len(x)))
            for j in reversed(range(i)):
                for pre,coeff in derivatives:
                    tangent+=(pre[j]@suffix)[:,:,:,None]*coeff[j,:,None,None,:]
                suffix=E[j]@suffix
            results.append(tangent)
        return F[self.pick],np.asarray(results)


class FullInput:
    def __init__(self,mid,collar,rim,ramp,disk):
        self.mid=mid;self.rim=rim;self.collar=collar
        self.lo=collar["t100000_state"]
        keys=[k for k in sorted(collar) if k.startswith("t") and k.endswith("_state") and int(k[1:7])<=100000]
        self.fixed=[collar[k][:,12:15] for k in keys]
        self.fixed_normals=[collar[k][:,9:12] for k in keys]
        center=collar["t000000_state"][:,12:15].copy();center[:,2]=0.
        self.fixed.append(center);self.fixed_normals.append(collar["t000000_state"][:,9:12])
        star=mid.profile.starts[6]
        p,v,_=mid.profile.at(star)
        u=rim["u"]
        a=np.column_stack((ramp["fields"][-1],ramp["e"][-1],ramp["T"][-1],ramp["N"][-1],ramp["X"][-1]))
        flat=[polar.developed(a,z,star,p,v,u) for z in np.linspace(mid.B,star,7)]
        self.fixed.extend([point["X"] for point in flat])
        self.fixed_normals.extend([point["N"] for point in flat])
        pick=np.linspace(0,len(ramp["t"])-1,5).astype(int)
        self.fixed.extend(ramp["X"][pick]);self.fixed_normals.extend(ramp["N"][pick])
        for r in np.linspace(.10,.16,4):
            X,E,_=polar.spindle(r,u,float(rim["sigma"]),float(rim["pole"]))
            self.fixed.append(X);self.fixed_normals.append(E[:,:,2])
        pick=np.linspace(0,len(disk["single_disk_X"])-1,9).astype(int)
        self.fixed.extend(disk["single_disk_X"][pick])
        self.fixed_normals.extend(disk["single_disk_frame"][pick,:,:,2])

    def march(self,u,steps,middle):
        a,b=self.mid.A,self.mid.B
        starts=self.mid.profile.starts
        def ticks(x,y):
            lo,hi=sorted([x,y])
            inside=starts[(lo<starts)&(starts<hi)]
            grid=np.unique(np.r_[np.linspace(lo,hi,steps+1),inside])
            return grid if x<y else grid[::-1]
        u0=polar.at(u,self.lo[:,3:15]).reshape(len(u),4,3)
        low=pose(*u0.transpose(1,0,2))
        upper=pose(*(polar.at(u,self.rim[k]) for k in ("e","T","N","X")))
        return (March(self.mid,u,ticks(a,middle),low),March(self.mid,u,ticks(b,middle),upper))


class Objective:
    def __init__(self,inputs,setting,held=False):
        self.I=inputs;self.mid=mid=inputs.mid;self.s=setting
        self.u=original.zero.angle_grid(setting["angles"],held)
        tau=(np.arange(setting["radial"])+(.7261 if held else .35))/setting["radial"]
        self.ts=mid.A+mid.W*np.unique(np.r_[tau,mid.knots])
        self.v,self.D=mid.arrays(self.ts,self.u)
        p,_,q=mid.profile.at(self.ts);self.K=-q/p
        self.sym=np.sqrt(len(self.u)*len(self.ts))
        n=setting["pose_angles"]
        if n%8:raise ValueError("Physical material cloud requires a true quarter-period permutation")
        self.angles=2*np.pi*np.arange(n)/n
        self.marches=inputs.march(self.angles,setting["pose_steps"],mid.A+mid.W/2)
        self.ids=np.arange(0,n,n//8)
        self.fixed=np.stack([polar.at(self.angles[self.ids],p) for p in inputs.fixed])
        self.active_fixed=np.unique(np.linspace(0,len(self.fixed)-1,min(14,len(self.fixed))).astype(int))
        self.fixed=self.fixed[self.active_fixed]
        self.symP=np.sqrt(n)

    def evaluate(self,x,der=False):
        v=self.v+self.D@x
        l,m,n=v.transpose(2,0,1)
        G=l*n-m*m-self.K[:,None]
        avg=(l+n)/2;dif=(l-n)/2;rr=np.sqrt(dif*dif+m*m+1e-30)
        kappa=abs(avg)+rr
        ex=np.maximum(kappa-self.s["curvature_goal"],0.)
        frame,dframe=self.marches[0].run(x,der)
        back,dback=self.marches[1].run(x,der)
        gap=frame[-1,:,:3,:]-back[-1,:,:3,:]
        pts=np.concatenate((self.fixed,np.take(frame[:,:,:3,3],self.ids,axis=1),
                            np.take(back[:,:,:3,3],self.ids,axis=1)))
        plane=np.array([1.,1.,-1.])
        pts=np.concatenate((pts,pts*plane))
        dpts=None
        if der:
            dpts=np.concatenate((np.zeros((*self.fixed.shape,len(x))),
                                 np.take(dframe[:,:,:3,3,:],self.ids,axis=1),
                                 np.take(dback[:,:,:3,3,:],self.ids,axis=1)))
            dpts=np.concatenate((dpts,dpts*plane[None,None,:,None]))
        D,dD,mat,dmat,mark=original.cloud_observables(pts,dpts)
        over=max(0.,D-2.85);under=max(0.,.3*max(2.85,D)-mat)
        wp=self.s["pose_weight"]/self.symP
        wc=self.s["curvature_weight"]/self.sym
        residual=np.r_[G.ravel()/self.sym,wp*gap.ravel(),wc*ex.ravel(),over,1.8*under]
        info=dict(strong_Gauss_RMS=float(np.sqrt(np.mean(G**2))),strong_Gauss_max=float(np.max(abs(G))),
            midpoint_X_max=float(np.max(np.linalg.norm(gap[:,:,3],axis=1))),
            midpoint_frame_max=float(np.max(abs(gap[:,:,:3]))),sampled_shape_peak=float(np.max(kappa)),
            sampled_piece_diameter=D,witness=mat,witness_over_sampled_D=mat/D,details=mark,
            sum_squares=float(residual@residual))
        if not der:return residual,None,info
        JG=original.zero.row_dot(np.stack((n,-2*m,l),axis=-1),self.D).reshape(-1,len(x))/self.sym
        JGAP=(dframe[-1,:,:3]-dback[-1,:,:3]).reshape(-1,len(x))*wp
        krow=np.stack(((np.sign(avg)+dif/rr)/2,m/rr,(np.sign(avg)-dif/rr)/2),axis=-1)
        JK=(wc*(ex>0)[:,:,None]*original.zero.row_dot(krow,self.D)).reshape(-1,len(x))
        JM=1.8*(under>0)*(.3*(D>2.85)*dD-dmat)
        return residual,np.vstack((JG,JGAP,JK,(over>0)*dD,JM)),info


def optimize(obj,x,count,save_step):
    history=[]
    for it in range(count):
        v,J,info=obj.evaluate(x,True)
        # Comparing in a normalized physical direction checks the nonlinear
        # double-sided pose transport as well as the fixed-frame Gauss rows.
        norm=np.maximum(np.linalg.norm(J,axis=0),1e-9)
        if it==0:
            q=np.cos(np.arange(len(x))*.719+.152)/norm;q/=max(1.,np.linalg.norm(q))
            eps=2e-6
            fd=(obj.evaluate(x+eps*q)[0]-obj.evaluate(x-eps*q)[0])/(2*eps)
            prob=J@q
            gsize=len(obj.ts)*len(obj.u);end=gsize+12*len(obj.angles)
            info["independent_directional_derivative_errors"]=[
                float(np.max(abs(fd[a:b]-prob[a:b]))) for a,b in ((0,gsize),(gsize,end),(end,len(fd)))]
        z=J/norm
        gram=z.T@z
        rhs=-(z.T@v)
        improved=False
        for damping in (.003,.04,.3):
            step=solve(gram+damping*np.eye(len(x)),rhs,assume_a="pos")/norm
            for fraction in (1.,.5,.25,.125,.0625,.03125):
                trial=x+fraction*step
                try:
                    with np.errstate(over="ignore",invalid="ignore"):
                        cost=obj.evaluate(trial)[2]["sum_squares"]
                except (FloatingPointError,np.linalg.LinAlgError):cost=np.inf
                if np.isfinite(cost) and cost<info["sum_squares"]*(1-1e-10):
                    x=trial;improved=True;break
            if improved:break
        info.update(iteration=it,accepted=improved)
        if improved:info.update(damping=damping,fraction=fraction,new_sum_squares=cost)
        history.append(info);save_step(x,history)
        if not improved:break
    return x,history

def physical_read(inputs,x,settings):
    mid=inputs.mid
    n=settings["angles"]
    u=2*np.pi*np.arange(n)/n
    steps=settings["radial"]
    marches=inputs.march(u,steps,(mid.A+mid.B)/2)
    positions=[];normals=[];actual={};pieces=[]
    for side,march in zip(("waist","disk"),marches,strict=True):
        F,_=march.run(x,False,True)
        ts=march.ts.copy()
        if ts[-1]<ts[0]:
            ts=ts[::-1];F=F[::-1]
        Y=F[:,:,:3,3]
        p=mid.profile.at(ts)[0][:,None,None]
        xu=np.fft.fftfreq(n)*n
        def angular(v,order):
            f=(1j*xu)**order
            if order%2:f[n//2]=0.
            return np.fft.ifft(np.fft.fft(v,axis=1)*f[None,:,None],axis=1).real
        spline=CubicSpline(ts,Y,axis=0)
        Xt=spline(ts,1);Xtt=spline(ts,2)
        Xu=angular(Y,1);Xuu=angular(Y,2);Xtu=angular(Xt,1)
        T=Xt;U=Xu/p
        cross=np.cross(T,U)
        area=np.linalg.norm(cross,axis=2)
        ok=area>1e-9
        NN=np.divide(cross,area[:,:,None],out=np.zeros_like(cross),where=ok[:,:,None])
        dot=lambda a,b:np.sum(a*b,axis=-1)
        E=dot(T,T);M=dot(T,U);G=dot(U,U)
        h=dot(Xtt,NN);f=dot(Xtu/p,NN);g=dot(Xuu/p**2,NN)
        ac=area[ok]**2
        peak=None
        if np.any(ok):
            mean=(h[ok]*G[ok]-2*f[ok]*M[ok]+g[ok]*E[ok])/(2*ac)
            kg=(g[ok]*h[ok]-f[ok]**2)/ac
            peak=float(max(abs(mean)+np.sqrt(np.maximum(0.,mean**2-kg))))
        j=-1 if side=="waist" else 0
        midd=dict(X=Y[j],Xt=Xt[j],Xu=Xu[j],Xtt=Xtt[j],Xtu=Xtu[j],Xuu=Xuu[j])
        keep=np.unique(np.r_[np.arange(0,len(ts),2),len(ts)-1])
        held=CubicSpline(ts[keep],Y[keep],axis=0)
        info=dict(position_Gram=[float(np.max(abs(g0))) for g0 in (E-1,M,G-1)],
               area_min=float(np.min(area)),cross_degeneracies=int(np.count_nonzero(~ok)),
               true_position_principal_peak=peak,
               transported_normal_agreement_min=float(np.min(dot(NN,F[:,:,:3,2])[ok])) if np.any(ok) else None,
               independent_midpoint_stride=[polar.maxnorm(held(ts[j],d)-spline(ts[j],d)) for d in (1,2)])
        pieces.append((side,midd,info))
        sel=np.unique(np.linspace(0,len(ts)-1,20).astype(int))
        positions.extend(Y[sel]);normals.extend(NN[sel])
        actual.update({side+"_t":ts,side+"_X":Y,side+"_frames":F[:,:,:3,:3],side+"_geometric_normals":NN})
    for ring in inputs.fixed:positions.append(polar.at(u,ring))
    for ring in inputs.fixed_normals:normals.append(polar.at(u,ring))
    pts=np.array(positions);N=np.array(normals)
    ids=np.unique(np.rint(np.linspace(0,n,49)[:-1]).astype(int))%n
    A=pts[:,ids].reshape(-1,3);Q=pts[:,(ids+n//4)%n].reshape(-1,3)
    normal=N[:,ids].reshape(-1,3)
    reflect=np.array([1.,1.,-1.])
    A=np.vstack((A,A*reflect));Q=np.vstack((Q,Q*reflect));normal=np.vstack((normal,normal*reflect))
    nn=np.linalg.norm(normal,axis=1)
    normal=np.divide(normal,nn[:,None],out=np.zeros_like(normal),where=nn[:,None]>1e-9)
    D=mat=0.;chord=np.inf
    for i in range(0,len(A),40):
        delta=A[None,:,:]-A[i:i+40,None,:]
        ds=np.linalg.norm(delta,axis=-1)
        D=max(D,float(np.max(ds)))
        mat=max(mat,float(np.max(abs(ds-cdist(Q[i:i+40],Q)))/2))
        along=abs(np.einsum("ijk,ik->ij",delta,normal[i:i+40]))
        valid=(ds>1e-9)&(along>1e-12)
        vals=np.divide(ds**2,2*along,out=np.full_like(ds,np.inf),where=valid)
        chord=min(chord,float(np.min(vals)))
    a=A-A.mean(axis=0);b=Q-Q.mean(axis=0)
    U,sv,V=np.linalg.svd(a.T@b)
    rms=float(np.sqrt(np.mean(np.sum((b-a@(U@V))**2,axis=1))))
    jumps={k:polar.maxnorm(pieces[0][1][k]-pieces[1][1][k]) for k in pieces[0][1]}
    info=dict(pieces={k:d for k,_,d in pieces},actual_interior_position_two_jet_jumps=jumps,
         sampled_two_distinct_piece_D=D,sampled_half_chord_lower=mat,sampled_full_O3_RMS_lower=rms,
         sampled_material_over_sampled_D=max(mat,rms)/D,sampled_normal_chord_radius=chord if np.isfinite(chord) else None,
         whole_closed_physical_surface_verified=False,global_reach_verified=False)
    return actual,info


def codazzi_read(mid,x,u):
    t0=np.unique(np.r_[mid.A+mid.W*(np.arange(40)+.417)/40,mid.A+mid.W*(mid.knots[:-1]+mid.knots[1:])/2])
    t0=t0[np.min(abs(t0[:,None]-(mid.A+mid.W*mid.knots)[None,:]),axis=1)>1e-4]
    err=[]
    for step in (3e-5,1.5e-5):
        mus=[]
        for shift in (-2,-1,0,1,2):
            t=t0+shift*step;cf=mid.modes_at(t,x);p,dp,_=mid.profile.at(t)
            mus.append(np.stack((p[:,None]*cf[:,0],p[:,None]**2*cf[:,1]),axis=1))
            if shift==0:ref=cf;pr=p;v=dp
        lt,mt=((mus[0]-8*mus[1]+8*mus[3]-mus[4])/(12*step)).transpose(1,0,2)
        co=np.cos(np.outer(mid.k,u));si=np.sin(np.outer(mid.k,u))
        err.append([float(np.max(abs((lt-mid.k*ref[:,1]-v[:,None]*ref[:,2])@co))),
                    float(np.max(abs((mt+pr[:,None]*mid.k*ref[:,2])@si)))])
    return err


def main():
    cmd=argparse.ArgumentParser(description=__doc__)
    for key in ("config","data","out"):cmd.add_argument("--"+key,type=Path,required=True)
    args=cmd.parse_args();cfg=json.loads(args.config.read_bytes())
    root=args.out;root.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns()
    report=dict(status="entered",source_sha256=polar.digest(Path(__file__)),levels=[],
        old_fits_repeated=0,old_negative_shoulder_integrations=0,old_positive_ramp_integrations=0)
    def save():
        report["elapsed_ns"]=time.perf_counter_ns()-start
        tmp=root/"summary.tmp";tmp.write_text(json.dumps(report,allow_nan=False)+"\n");tmp.replace(root/"summary.json")
    def file(group,meta):
        p=args.data/group/meta["name"]
        if polar.digest(p)!=meta["sha256"] or p.stat().st_size!=meta["bytes"]:
            raise ValueError("Wrong physical member "+meta["name"])
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def report_of(key):
        f=args.data/key/"summary.json"
        if polar.digest(f)!=cfg["parents"][key]["summary_sha256"]:raise ValueError(key+" summary")
        return json.loads(f.read_bytes())
    save()
    try:
        base=report_of("lower");e=base["levels"][2]
        lower=file("lower",e["lower"]["checkpoint"]);old_shape=file("lower",e["field_checkpoint"])
        full=report_of("compact");f=full["levels"][2]
        F=file("compact",f["field_checkpoint"]);disk=file("compact",f["single_disk_checkpoint"])
        direct=report_of("positive");z=direct["levels"][-1]
        if (direct["parent_summary_sha256"]!=cfg["parents"]["compact"]["summary_sha256"] or
            f["settings"]["iterations"]!=0 or direct["parent_fields"]["field_checkpoint"]!=f["field_checkpoint"]["sha256"]):
            raise ValueError("The returned polar end has different compact material data")
        rim=file("positive",z["outer_checkpoint"]);ramp=file("positive",z["ramp_checkpoint"])
        par=full["new_material"]
        p=original.Seed(lower,old_shape,e,par)
        restore=original.Pot(p,dict(radial_cells=6,angular_top=32))
        oldx=F["all_coefficients"]
        locked=[np.array_equal(F["original_angular_weights"],old_shape["coefficients"]),
           np.array_equal(F["pot_knots"],restore.knots),np.array_equal(F["modes"],restore.modes),
           np.array_equal(F["mean_elimination"],restore.mean_matrix),
           np.allclose(F["terminal_pulses"],restore.transfer.controls(float(oldx[-2]))[0],rtol=1e-12,atol=1e-11),
           F["original_lower_hash"].item()==e["lower"]["checkpoint"]["sha256"],
           F["original_shape_hash"].item()==e["field_checkpoint"]["sha256"],
           np.array_equal(oldx[-2:],[rim["sigma"].item(),rim["pole"].item()])]
        if not all(locked):raise ValueError("Original spatial field identity: "+str(locked))
        mid=Middle(p,restore,oldx,rim,cfg["highest_free_mode"],cfg["radial_cells"])
        inputs=FullInput(mid,lower,rim,ramp,disk)
        x=np.zeros(mid.n)
        entry=mid.modes_at([mid.A,mid.B],x)
        lower_error=np.max(abs(entry[0]-restore.modes_at([mid.A],oldx)[0]))
        upper_error=np.max(abs(entry[1]-mid.target))
        if max(lower_error,upper_error,mid.mean_residual)>2e-7:
            raise ValueError("The zero-free-field Codazzi lift does not lock both actual endpoint triples")
        report.update(material=par,actual_sigma=float(rim["sigma"]),actual_pole=float(rim["pole"]),
            cut_and_remaining=[mid.A,mid.B],midpoint=(mid.A+mid.B)/2,
            authentic_parent_hashes={k:cfg["parents"][k]["summary_sha256"] for k in cfg["parents"]},
            coefficients=mid.n,old_endpoint_modal_discrepancy=float(np.max(abs(mid.shape_delta))),
            target_full_angular_projection_residual=mid.target_alias,
            new_endpoint_modal_errors=[float(lower_error),float(upper_error)],independent_mean_transfer=mid.mean_residual)
        save()
        for i,level in enumerate(cfg["levels"]):
            rec=dict(level=i,settings=level);report["levels"].append(rec);save()
            def checkpoint(q,hist):
                rec["fit"]=hist
                rec["field_checkpoint"]=polar.archive(root,"short-middle-field-"+str(i)+".npz",
                    free=q,knots=mid.knots,modes=mid.modes,old_coefficients=oldx,
                    fixed_lift_right=mid.right,fixed_outer_modes=mid.target,mean_end=mid.mean_end,mean_pulse=mid.mean_pulse,
                    mean_transform=mid.mean_transform,physical_outer_sha256=z["outer_checkpoint"]["sha256"],
                    original_field_sha256=f["field_checkpoint"]["sha256"])
                save()
            before=x.copy()
            if level["steps"]:
                training=Objective(inputs,level["fit"])
                x,hist=optimize(training,x,level["steps"],checkpoint)
                del training
            else:
                hist=[]
            checkpoint(x,hist)
            if not level["steps"] and not np.array_equal(x,before):
                raise ArithmeticError("Frozen level changed the field")
            held=Objective(inputs,level["held"],True)
            rec["held"]=held.evaluate(x)[2]
            rec["independent_Codazzi_L_M"]=codazzi_read(mid,x,held.u)
            endpoint=mid.modes_at([mid.A,mid.B],x)
            rec["endpoint_three_field_mode_max"]=[float(np.max(abs(endpoint[0]-entry[0]))),float(np.max(abs(endpoint[1]-mid.target)))]
            del held
            save()
            data,summary=physical_read(inputs,x,level["position"])
            rec["physical"]=summary
            rec["position_checkpoint"]=polar.archive(root,"short-middle-true-positions-"+str(i)+".npz",**data)
            save()
            print("ACTUAL_SHORT_MIDDLE_TWO_SIDES",json.dumps({k:v for k,v in rec.items() if k not in ("fit","settings")}),flush=True)
        report["status"]="measured both actual shortened middle pieces on one frozen material"
        save()
    except Exception as exc:
        report.update(status="partial",error=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=="__main__":
    main()
