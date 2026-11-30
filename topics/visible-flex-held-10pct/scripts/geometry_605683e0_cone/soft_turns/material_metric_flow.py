"""Implicit angular velocity on a fixed meridian, in uniform physical arclength angle u."""
import numpy as np
from scipy.linalg import lu_factor,lu_solve

from exact_protected_inlet import parameter_jets


class MaterialMetricFlow:
    def __init__(self,obj,N):
        if not obj.fixed:raise ValueError("The material metric velocity requires the frozen physical meridian")
        self.obj=obj;self.f=obj.flow(0.);self.N=N;self.m=obj.M;self.n=obj.n
        if self.f.warp_e!=0.:raise ValueError("The coefficient angle must be the physical material angle")
        self.B,self.Bu,self.Buu=self.f.basis(N)
        self.u=2*np.pi*np.arange(N)/N;omega=2*np.arange(1,self.m+1)
        self.pc=np.r_[np.ones((1,N))/N,2*np.cos(omega[:,None]*self.u)/N]
        self.ps=2*np.sin(omega[:,None]*self.u)/N
        vertical=np.zeros((1,N,3));vertical[:,:,2]=1.
        self.T=np.concatenate((self.B,vertical));self.Tu=np.concatenate((self.Bu,np.zeros_like(vertical)))
        self.jet_key=None;self.lut=None

    def parameter_fields(self,p):
        key=np.asarray(p,float).tobytes()
        if self.jet_key!=key:
            obj=self.obj;obj.initial(p);c=obj._core
            scale=np.r_[obj.support_amplitude,obj.pscale][:,None,None]
            F,Fu,_=parameter_jets(c,self.u)
            proj=obj.q*obj._initial_jac.T
            self.lut=(scale*F-np.einsum("jk,kuc->juc",proj,self.B,optimize=True),
                      scale*Fu-np.einsum("jk,kuc->juc",proj,self.Bu,optimize=True))
            self.jet_key=key
        return self.lut

    def apply(self,s,y,p,differentiate=False):
        obj=self.obj;flow=self.f;s=np.asarray(s,float);y=np.asarray(y,float)
        obj.initial(p)
        if differentiate:H0,H1=self.parameter_fields(p)
        V=np.empty((self.n+1,len(s)));JY=JP=None
        if differentiate:JY=np.empty((self.n+1,self.n,len(s)));JP=np.empty((self.n+1,self.m,len(s)))
        for k in range(0,len(s),12):
            sl=slice(k,k+12);ss=s[sl];f=flow.frame(ss,obj.q*y[:,sl],self.Bu,self.Buu);g=f["geo"]
            rad,ap,_=flow.profile(ss);sh=np.clip((ss-.5*flow.prefix_end)/(.4*flow.prefix_end),0.,1.)
            chi=1-sh**3*(10-15*sh+6*sh**2);chip=-30*sh**2*(1-sh)**2/(.4*flow.prefix_end)
            A=rad*chi;As=ap*chi+rad*chip
            old=flow.project(f["V"]-g["s1"],self.B).T
            for i in range(len(ss)):
                a=float(rad[i]);v=float(ap[i]);d=np.asarray(f["d"][i],float);base=np.asarray(g["s1"][i],float);base_u=np.asarray(g["sp"][i],float)
                qd=np.einsum("uA,uA->u",d,d)
                F0=self.ps@np.einsum("uA,uA->u",d/a,base)
                H0row=self.pc@(np.einsum("uA,uA->u",d,base_u)/a**2-v*qd/a**3)
                JF=self.ps@np.einsum("uA,kuA->uk",d/a,self.T)
                JH=self.pc@np.einsum("uA,kuA->uk",d/a**2,self.Tu)
                z=np.r_[old[i],float(np.mean(f["V"][i,:,2]))]
                for iteration in range(9):
                    U=base+np.einsum("k,kuA->uA",z,self.T)
                    E=np.einsum("uA,uA->u",U,U)-1.
                    fun=np.r_[self.pc@E,F0+JF@z,H0row+JH@z]
                    done=float(abs(fun).max())<6e-13
                    if done and not differentiate:break
                    JE=2*self.pc@np.einsum("uA,kuA->uk",U,self.T)
                    lu=lu_factor(np.r_[JE,JF,JH])
                    if done:break
                    dz=lu_solve(lu,-fun);z+=dz
                    if not np.isfinite(z).all():raise FloatingPointError("Nonfinite signed projected metric velocity")
                else:raise FloatingPointError("The actual material metric ring failed to solve")
                if np.min(np.einsum("uA,uA->u",U,f["Vnormal"][i]))<=0:
                    raise FloatingPointError("The positive signed meridian velocity branch was lost")
                V[:,k+i]=z
                if differentiate:
                    Wu=base_u+np.einsum("k,kuA->uA",z,self.Tu);right=Wu-2*v/a*d
                    # Changes are in the numerical BVP variables, which include the physical coefficient scales.
                    dD_y=obj.q*self.Bu
                    FY=self.ps@(np.einsum("uA,kuA->uk",U/a,dD_y))
                    HY=self.pc@(np.einsum("uA,kuA->uk",right/a**2,dD_y))
                    BY=np.r_[np.zeros((self.m+1,self.n)),FY,HY]
                    dD=A[i]*H1;dU=As[i]*H0;dWu=As[i]*H1
                    EP=2*self.pc@np.einsum("uA,kuA->uk",U,dU)
                    FP=self.ps@(np.einsum("uA,kuA->uk",d/a,dU)+np.einsum("uA,kuA->uk",U/a,dD))
                    HP=self.pc@(np.einsum("uA,kuA->uk",right/a**2,dD)+np.einsum("uA,kuA->uk",d/a**2,dWu))
                    JY[:,:,k+i]=lu_solve(lu,-BY);JP[:,:,k+i]=lu_solve(lu,-np.r_[EP,FP,HP])
        return V,JY,JP


def problem(source,row,m,N):
    import broad_protected as broad
    import turn_profile
    from frozen_physical_gap import more_modes
    from plateau_profile import PlateauTurns
    from solve import KIND,setup
    if "frozen_core_gap" not in row:raise ValueError("Require the true prescribed support constant")
    broad.GROWTH=row["support_gap_lambda_derivative"];broad.TRANSITION=row["broad_outer_transition"]
    broad.HALFWIDTH=row["material_halfwidth"];broad.K=row["target_curvature"]
    if "hybrid_material_core_low" in row:
        from hybrid_material_core import install as install_hybrid
        install_hybrid(row["hybrid_material_core_low"])
    if "complement_core_anchor" in row:
        from broad_complement_basis import install
        install(row["complement_core_anchor"])
    class Act(PlateauTurns):intermediate_angle=row["intermediate_cone_angle"]
    turn_profile.Turns=Act;_,cls=setup(source);port,_=more_modes(m)
    cfg=dict(direction="outward",vu=.4,vd=.4,delta=row["peak"],ramp=.49,cycles=1,prefix_bridge={"kind":KIND},turn_caps=row["turn_caps"])
    obj=cls(cfg,port,row["requested_q"],m,N,True,min(.21,row["requested_q"])*0.)
    obj.bcweights=np.full(m,.02);j=np.arange(2,m+1);obj.pscale=obj.q/(4*j*j-1.);obj._core_key=None
    broad.install(row["protection_homotopy"],1.,row["turn_caps"],fixed_gap=row["frozen_core_gap"])(obj)
    return obj,MaterialMetricFlow(obj,N)


def initial_transfer(source,packet,row,obj):
    from metric_ring_test import geometry
    from broad_transport import read,direct_parameters
    from scipy.interpolate import CubicSpline
    r,x,y,pp,sc,ss,poly=read(packet)
    p=direct_parameters(obj,r,pp,sc);obj.initial(p);new=obj.flow(p[0])
    if r.get("field_convention")=="physical-u-material-weak-metric-v1":
        _,old=problem(source,r,r["modes"],r["angular"]);oldobj=old.obj;oldobj.pscale=sc.copy();oldobj._core_key=None
        oldobj.initial(pp);src=oldobj.flow(pp[0])
    else:_,oldobj,src,_,_=geometry(source,packet)
    N=max(1536,64*obj.M);u=2*np.pi*np.arange(N)/N;Bo=src.basis(N)[0];Bn=new.basis(N)[0]
    guess=np.empty((obj.n,len(ss)));worst=mean=0.
    for k in range(0,len(ss),8):
        sl=slice(k,k+8);s=ss[sl];go=src.geo(s,N);gn=new.geo(s,N)
        raw=go["pos"]+oldobj.q*src.values(y[:,sl],Bo)
        for i in range(len(s)):
            th=go["theta"][i]
            tang=CubicSpline(np.r_[th,2*np.pi],np.vstack((raw[i],raw[i,0])),axis=0,bc_type="periodic")(u)
            rel=tang-gn["pos"][i]
            coef=new.project(rel[None,:,:],Bn)[:,0]/obj.q;guess[:,k+i]=coef
            loss=rel-obj.q*new.values(coef[:,None],Bn)[0];dz=float(loss[:,2].mean());loss[:,2]-=dz
            mean=max(mean,abs(dz));worst=max(worst,float(np.linalg.norm(loss,axis=1).max()))
    guess[:,0]=obj.initial(p);xx=obj.inverse_chart(ss,p[0]);xx[0]=0.;xx[-1]=1.
    if abs(obj.chart(xx,p[0])[0]-ss).max()>3e-12:raise ValueError("Physical meridian nodes changed")
    return xx,guess,p,dict(source=r["raw_sha256"],old_modes=r["modes"],new_modes=obj.M,
                         max_material_projection_loss=worst,max_removed_vertical_mean=mean,angular_samples=N)
