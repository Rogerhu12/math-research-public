"""Evaluate both actual tangent columns at every queried material point."""
import argparse
import json
import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.interpolate import PchipInterpolator
from r940_price_the_complete_nonhorizontal_material_shear_of_the_area_corrected_outer_caps import make_oval, kernel, step, TWOPI, TMAX


def integral(y,x):
    return cumulative_simpson(y,x=x,initial=0)


class PositiveCap:
    def __init__(self,t,ns,nmer):
        s,k,p,h,angle,A,err=make_oval(t,ns,with_theta=True)
        self.err=err
        distinct=np.r_[True,np.diff(s)>1e-12]
        s,k,p,h,angle=[v[distinct] for v in (s,k,p,h,angle)]
        self.P=s[-1];self.A=A;self.p0=p[0]
        self.sdata=s
        # A monotone interpolation of the angle uses the exact half-turn
        # endpoint, not the arbitrary integral of a differentiated curve.
        angle[-1]=TWOPI
        self.omega=np.column_stack((angle,k,p,h,integral(h,s)))
        self.H2=.0002+(21.40-A)/self.P
        if self.H2<=0: raise ArithmeticError("negative cylinder length")
        neg=np.linspace(0,.4,nmer+1)
        ep=.015;b=.86
        length=b*np.pi/2+ep
        lt=np.unique(np.r_[np.linspace(0,length,2*nmer+1),np.linspace(0,ep,51),length-np.linspace(0,ep,51)])
        lt=lt[np.r_[True,np.diff(lt)>1e-13]]
        sp=step(np.minimum(lt,length-lt)/ep)
        # The two symmetric smooth clock fringes have exactly total loss ep.
        at=integral(sp,lt)/b
        at[-1]=np.pi/2
        l=np.r_[np.linspace(0,self.H2,7),self.H2+neg[1:],self.H2+.4+lt[1:]]
        al=np.r_[np.zeros(7),-.1*np.sin(np.pi*neg[1:]/.4)**2,at[1:]]
        keep=np.r_[True,np.diff(l)>1e-13]
        l,al=l[keep],al[keep]
        u=integral(np.sin(al),l)
        m=self.P-TWOPI*u
        mass=integral(m,l)
        if np.min(np.diff(mass))<=0: raise ArithmeticError("nonpositive meridian area increment")
        self.l_from_mass=PchipInterpolator(mass,l)
        self.offset=PchipInterpolator(l,u)
        self.sine=PchipInterpolator(l,np.sin(al))
        self.f0=mass[-1];self.ue=u[-1]
        self.Pt=self.P-TWOPI*self.ue
        self.At=A-self.P*self.ue+np.pi*self.ue**2
        self.Rc=.22;self.rc=.10
        self.width=self.Rc-self.rc
        self.E=self.f0+self.At-np.pi*self.rc**2
        self.Hint=self.omega[:,-1]
        self.Herr=abs(self.Hint[-1]-2*A)
        self.wseed=np.linspace(0,self.width,8193)
        self.wmass=self.polar_mass(self.wseed)
        if np.min(np.diff(self.wmass))<=0: raise ArithmeticError("nonpositive polar area increment")
        self.w_from_mass=PchipInterpolator(self.wmass,self.wseed)
        self.ow=np.interp
        self.geometric_knots=np.unique(np.r_[0,1,mass[::max(1,len(mass)//32)]/self.E,self.f0/self.E,
            self.polar_mass(self.width*np.unique(np.r_[np.linspace(0,1,60),np.geomspace(.0001,.2,14),
                                                         1-np.geomspace(.0001,.2,14)]))/self.E])
        self.geometric_knots=np.clip(self.geometric_knots,0,1)

    def profile(self,w):
        v=np.clip(w/self.width,0,1)
        # The alternate expression near the endpoint avoids cancellation.
        f=35*v**4-84*v**5+70*v**6-20*v**7
        r=1-v
        f=np.where(v>.5,1-(35*r**4-84*r**5+70*r**6-20*r**7),f)
        fp=140*v**3*r**3/self.width
        fpp=420*v**2*r**2*(1-2*v)/self.width**2
        return f,fp,fpp

    def polar_mass(self,w):
        f=self.profile(w)[0]
        a=1-f;b=f*self.Rc-w
        return self.f0+self.At-(a*a*self.At+a*b*self.Pt+np.pi*b*b)

    def values(self,u,v):
        shape=u.shape
        u=(u.reshape(-1)%1);v=np.clip(v.reshape(-1),0,1)
        area=v*self.E
        mer=(area<=self.f0)
        B0=np.empty_like(u);B1=np.empty_like(u);B2=np.empty_like(u)
        max_inverse=0.
        if mer.any():
            ar=area[mer];U=u[mer]
            l=self.l_from_mass(np.clip(ar,0,self.f0))
            off=self.offset(l);speed=self.sine(l)
            m=self.P-TWOPI*off
            lo=np.zeros_like(U);hi=np.full_like(U,self.P)
            for _ in range(38):
                s=(lo+hi)/2
                th=np.interp(s,self.sdata,self.omega[:,0])
                cond=s-off*th<m*U
                lo=np.where(cond,s,lo);hi=np.where(cond,hi,s)
            s=(lo+hi)/2
            th=np.interp(s,self.sdata,self.omega[:,0])
            max_inverse=float(np.max(abs((s-off*th)/m-U)))
            B0[mer]=m
            B1[mer]=speed*(th-TWOPI*U)*self.E/m
            B2[mer]=self.E/m
        if (~mer).any():
            ar=area[~mer];U=u[~mer]
            w=self.w_from_mass(np.clip(ar,self.wmass[0],self.wmass[-1]))
            f,fp,fpp=self.profile(w)
            a0=1-f; a1=f*self.Rc-w-a0*self.ue
            a0p=-fp;a1p=fp*(self.Rc+self.ue)-1
            D=self.ue+self.Rc
            H=self.Hint[-1]-D*self.P;K=self.P-D*TWOPI
            m=a0*self.P+a1*TWOPI+fp*(a0*H+a1*K)
            mp=a0p*self.P+a1p*TWOPI+fpp*(a0*H+a1*K)+fp*(a0p*H+a1p*K)
            lo=np.zeros_like(U);hi=np.full_like(U,self.P)
            def sums(ss):
                o=self.omega;grid=self.sdata
                idx=np.clip(np.searchsorted(grid,ss,side="right")-1,0,len(grid)-2)
                lam=(ss-grid[idx])/(grid[idx+1]-grid[idx])
                vv=o[idx]+lam[:,None]*(o[idx+1]-o[idx])
                th,kappa,p,h,ha=vv.T
                hcum=ha-D*ss
                kcum=ss-(p-self.p0)-D*th
                A=a0*ss+a1*th+fp*(a0*hcum+a1*kcum)
                return A,th,kappa,p,h,hcum,kcum
            for _ in range(39):
                ss=(lo+hi)/2
                cond=sums(ss)[0]<U*m
                lo=np.where(cond,ss,lo);hi=np.where(cond,hi,ss)
            ss=(lo+hi)/2
            pref,th,kappa,p,h,HC,KC=sums(ss)
            max_inverse=max(max_inverse,float(np.max(abs(pref/m-U))))
            prefw=a0p*ss+a1p*th+fpp*(a0*HC+a1*KC)+fp*(a0p*HC+a1p*KC)
            U_w=(prefw-U*mp)/m
            aa=a0+a1*kappa
            C=1+fp*(h-D)
            if np.min(aa)<=0 or np.min(C)<=0 or np.min(m)<=0:
                raise ArithmeticError("actual polar support foliation lost orientation")
            b=-fp*p
            # Both columns are evaluated in the same actual tangent frame.
            B0[~mer]=m/C
            B2[~mer]=C*self.E/m
            B1[~mer]=(b-B0[~mer]*U_w)*self.E/m
        if B0.min()<=0 or B2.min()<=0:
            raise ArithmeticError("height-area orientation failed")
        return np.stack((B0,B1,B2),axis=-1).reshape(shape+(3,)),max_inverse

def metric_defect(F,H):
    # Columns in phase-dependent orthonormal frames are
    # (a,0),(b,c). Compute the two-dimensional distortion without
    # subtracting large determinants. Both actual geometric frames
    # have the same orientation.
    a,b,c=np.moveaxis(F,-1,0);x,y,z=np.moveaxis(H,-1,0)
    r=a/x;t=c/z;p=(b-r*y)/z
    ell=np.arccosh(np.maximum(1,(r*r+t*t+p*p)/(2*r*t)))
    return ell,((r-t)**2+p*p)/(2*r*t)


def mapped(u,v,mode,a):
    if mode is None or a==0:
        return u,v,tuple(np.zeros_like(u) for _ in range(2))+(np.ones_like(u),)
    Z=v.copy()
    for _ in range(9):
        hu,hz,huu,huz,hzz=kernel(u,Z,mode)
        Z-=(Z+a*hu-v)/(1+a*huz)
    hu,hz,huu,huz,hzz=kernel(u,Z,mode)
    d=1+a*huz
    zu=-a*huu/d;zv=1/d
    uu=d+a*hzz*zu;uv=a*hzz*zv
    if np.max(abs(Z+a*hu-v))>1e-12:raise ArithmeticError("material inverse did not converge")
    return (u+a*hz)%1,Z,(uu,uv,zu,zv)


def price(cap,base,u,v,weights,mode=None,a=0):
    H,err0=base.values(u,v)
    U,Z,L=mapped(u,v,mode,a)
    F,err=cap.values(U,Z)
    if mode is not None and a:
        fu,bt,ct=np.moveaxis(F,-1,0)
        uu,uv,zu,zv=L
        # Re-orthogonalize both actual material tangent columns. The
        # normal part follows from their exact positive oriented area.
        t1=fu*uu+bt*zu;n1=ct*zu
        t2=fu*uv+bt*zv;n2=ct*zv
        nu=np.hypot(t1,n1)
        F=np.stack((nu,(t1*t2+n1*n2)/nu,fu*ct/nu),axis=-1)
    ell,Q=metric_defect(F,H)
    j,i=np.unravel_index(np.argmax(ell),ell.shape)
    jac=np.max(abs(F[...,0]*F[...,2]/cap.E-1))
    return dict(energy=float(np.sum(Q*weights)),max_log=float(ell[j,i]),
                rms_log=float(np.sqrt(np.sum(ell**2*weights))),max_material=(float(u[j,i]),float(v[j,i])),
                worst_actual_area_identity=float(jac),inverse_area_prefix_residual=max(err,err0))


def quadrature(a,b,nu,nz):
    # Integrate in true material area; include the actual projected-cap
    # transition bands at BOTH phases. Gauss points are interior leaves.
    cuts=np.unique(np.r_[np.linspace(0,1,nz+1),a.geometric_knots,b.geometric_knots])
    i=np.r_[True,np.diff(cuts)>1e-10]
    cuts=cuts[i]
    d=np.diff(cuts);c=(cuts[:-1]+cuts[1:])/2
    zz=np.ravel(np.stack((c-d/(2*np.sqrt(3)),c+d/(2*np.sqrt(3))),axis=1))
    aa,bb=np.meshgrid((np.arange(nu)+.5)/nu,zz)
    wt=np.repeat(d/2,2)[:,None]/nu
    return aa,bb,wt


def main():
    cmd=argparse.ArgumentParser()
    cmd.add_argument("config");cmd.add_argument("previous");cmd.add_argument("--out",required=True)
    a=cmd.parse_args()
    with open(a.config,encoding="utf8") as f:cfg=json.load(f)
    with open(a.previous,encoding="utf8") as f:prev=json.load(f)
    ts=prev["phases"]; candidates=prev["coefficient_nodes"]
    stages=[]
    for conf in cfg["grids"]:
        base=PositiveCap(ts[0],conf["ns"],conf["nmer"])
        stage=[]
        for index,t in enumerate(ts):
            cap=base if index==0 else PositiveCap(t,conf["ns"],conf["nmer"])
            u,v,w=quadrature(base,cap,conf["nu"],conf["nz"])
            cur=price(cap,base,u,v,w)
            row=dict(t=t,initial=cur,area=cap.E,turn_error=cap.err,
                     area_moment_error=cap.Herr,positive_weight_total=float(w.sum()*u.shape[1]))
            if index and candidates[index-1]:
                mode,amp=candidates[index-1]
                row["previous_material_map"]=price(cap,base,u,v,w,mode,amp)
            stage.append(row)
            print("R940_ACTUAL_POLAR_TANGENTS",len(stages),index,json.dumps(row),flush=True)
            with open(a.out,"w",encoding="utf8") as out:
                json.dump(dict(phases=ts,grids=cfg["grids"],source_maps=candidates,
                               full_stages=stages,active_stage=stage,material_target="21.40"),out)
        stages.append(stage)
    with open(a.out,"w",encoding="utf8") as out:
        json.dump(dict(phases=ts,grids=cfg["grids"],source_maps=candidates,
                       full_stages=stages,material_target="21.40"),out)


if __name__=="__main__":
    main()
