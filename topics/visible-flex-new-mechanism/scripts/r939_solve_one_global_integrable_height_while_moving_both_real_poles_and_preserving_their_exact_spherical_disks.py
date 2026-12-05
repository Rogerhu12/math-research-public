"""Move the two real cap poses and solve global axial height fields on both exact finite Gram sheets."""
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog

import r939_select_and_move_true_spatial_tangent_frames_against_a_single_fixed_metric_on_the_entire_two_cap_sphere as mod

TAU=2*np.pi


class Height:
    def __init__(self,S,nrad,harmonics):
        self.S=S;self.bound=mod.native.b.POLE-.70*S
        self.harmonics=harmonics
        nodes=np.linspace(-self.bound,self.bound,nrad+1)
        knots=np.r_[[nodes[0]]*6,nodes[1:-1],[nodes[-1]]*6]
        b=len(knots)-6
        self.spline=BSpline(knots,np.eye(b)[:,3:-3],5,extrapolate=False)
        self.n=self.spline.c.shape[1]*(1+2*harmonics)

    def material(self,s,u):
        inside=abs(s)<self.bound
        v=np.clip((s+self.bound)/(2*self.bound),0.,1.)
        h=np.stack([2*v**3*(10-15*v+6*v*v)-1,30*v*v*(1-v)**2/self.bound,
                    np.zeros_like(v),30*v*(1-v)*(1-2*v)/self.bound**2,
                    np.zeros_like(v),np.zeros_like(v)])
        radial=[np.nan_to_num(self.spline(s,nu=i),nan=0.)*inside[:,None] for i in range(3)]
        phase=[np.ones_like(u),*sum(([np.cos(k*u),np.sin(k*u)] for k in range(1,self.harmonics+1)),[])]
        waven=np.r_[0,np.repeat(np.arange(1,self.harmonics+1),2)]
        first=[np.zeros_like(u),*sum(([-k*np.sin(k*u),k*np.cos(k*u)] for k in range(1,self.harmonics+1)),[])]
        wave=[np.stack(phase,axis=-1),np.stack(first,axis=-1),-np.stack(phase,axis=-1)*waven**2]
        B=np.stack([(radial[i][:,:,None]*wave[k][:,None,:]).reshape(len(s),-1)
                    for i,k in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]])
        return h,B

    @staticmethod
    def time(t):return np.array([(1-t)**2,2*t*(1-t),t*t])

    def values(self,t,h,B,coef,shifts):
        return (self.time(t)@shifts)*h+B@(self.time(t)@coef)


def axis(poles):
    v=poles[1]-poles[0]
    return v/np.linalg.norm(v)


def displaced(j,m,ts,poles,coeff,shifts):
    h,B=m;out=j.copy();new=[]
    for i,t in enumerate(ts):
        vec=axis(poles[i][0]);q=Height.time(t)
        f=(q@shifts)*h+B@(q@coeff)
        out[i]+=f[...,None]*vec
        new.append((poles[i][0]+np.array([-1.,1.])[:,None]*(q@shifts)*vec,poles[i][1]))
    return out,new


class Sheet:
    def __init__(self,j,g,base,ts,poles,shifts):
        self.ts=ts;self.h,self.B=base
        self.inv=np.linalg.inv(np.linalg.cholesky(g))
        self.grad=self.inv@np.moveaxis(self.B[1:3],0,1)
        self.times=[];self.floors=[]
        for it,t in enumerate(ts):
            P=np.stack([j[it,1],j[it,2]],axis=-1)
            n=axis(poles[it][0])
            T=self.inv@P.swapaxes(-1,-2)
            w=T@n
            Q=T@T.swapaxes(-1,-2)-w[...,None]*w[:,None,:]
            b,V=np.linalg.eigh(Q)
            # v are the projected metric eigenvectors; either sign is a sheet choice.
            v=V.swapaxes(-1,-2)
            dir0=np.einsum('nij,nj->ni',v,w)
            D=v@self.grad
            b0=Height.time(t)@shifts
            dh=(self.inv@self.h[1:3].T[...,None])[...,0]
            add=np.einsum('nij,nj->ni',v,dh)
            self.times.append((b,dir0+b0*add,np.where(dir0[:,0]>=0,1.,-1.),D))
            self.floors.append(float(abs(b[:,1]-1).max()))

    def cuts(self,coeff,eta,limit,cap):
        rows=[];rhs=[];worst=0.
        l=1-eta;h=1+eta
        for t,item in zip(self.ts,self.times):
            b,w0,sign,D=item;q=Height.time(t);cc=q@coeff
            w=w0+D@cc
            mat=w[:,:,None]*w[:,None,:]
            mat[:,0,0]+=b[:,0];mat[:,1,1]+=b[:,1]
            lam,vec=np.linalg.eigh(mat)
            worst=max(worst,float(np.max(abs(lam-1))))
            if cap==0:continue
            large=lam[:,1]-h
            for i in np.argsort(large)[-cap:]:
                if large[i]<=1e-8:continue
                v=vec[i,:,1];sg=1. if v@w[i]>=0 else -1.
                allowed=np.sqrt(max(0.,h-np.dot(b[i],v*v)))
                vecrow=(sg*v)@D[i]
                rows.append((q[:,None]*vecrow).ravel());rhs.append(allowed-sg*v@w0[i])
            bmin=l-b[:,0];gap=b[:,1]-l
            active=(bmin>1e-12)&(gap>1e-10)
            rho=np.zeros_like(gap);slope=np.zeros_like(gap)
            rho[active]=np.sqrt(bmin[active]*(1+w[active,1]**2/gap[active]))
            slope[active]=bmin[active]*w[active,1]/(gap[active]*rho[active])
            violation=np.where(active,rho-sign*w[:,0],-np.inf)
            for i in np.argsort(violation)[-cap:]:
                if violation[i]<=1e-8:continue
                a=np.array([-sign[i],slope[i]])
                direction=a@D[i]
                rows.append((q[:,None]*direction).ravel());rhs.append(slope[i]*w[i,1]-rho[i]-a@w0[i])
        return rows,rhs,worst


def solve(sheets,n,start,configs):
    coeff=np.zeros((3,n));record=[];best=float('inf')
    floor=max(max(s.floors) for s in sheets)
    for level in configs:
        eps=max(level,floor+.00015)
        cuts=[];base=[];x=coeff.copy()
        for it in range(11):
            worst=0.;count=0
            for s in sheets:
                aa,bb,eta=s.cuts(x,eps,None,10)
                worst=max(worst,eta);cuts+=aa;base+=bb;count+=len(aa)
            if worst<best:
                best=worst;coeff=x.copy()
            if count==0:break
            C=np.array(cuts);rhs=np.array(base);scale=np.maximum(np.linalg.norm(C,axis=1),1.)
            mat=np.column_stack([C/scale[:,None],-1/scale])
            opt=linprog(np.r_[np.zeros(3*n),1.],A_ub=mat,b_ub=rhs/scale,
                        bounds=[(-start,start)]*(3*n)+[(0.,None)],method='highs')
            if not opt.success:break
            # Strict quadratic regularization by a finite damped acceptance is unnecessary for feasibility;
            # compare a blended step as well to avoid an arbitrary extreme point in unused scalar modes.
            nc=opt.x[:-1].reshape(3,n)
            blends=[nc,.52*nc+.48*x,.20*nc+.8*x]
            scores=[]
            for a in blends:
                sc=max(ss.cuts(a,eps,None,0)[2] for ss in sheets)
                scores.append(sc)
                if sc<best:best=sc;coeff=a.copy()
            x=blends[np.argmin(scores)]
        record.append(dict(target=eps,finite_axis_floor=floor,rows=len(cuts),best_true_peak=best))
    return coeff,record
