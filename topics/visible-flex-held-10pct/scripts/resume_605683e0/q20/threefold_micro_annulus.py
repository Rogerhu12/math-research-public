"""Solve the nonlinear threefold outer annulus on the fixed connector and regular metric."""
import argparse
import gzip
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

from regular_cap_darboux import digest,write
from threefold_micro_binding import read_physical_packet
from threefold_regular_cap import ThreefoldGrid,profile,radial,R,W
from threefold_micro_connector import Connector,bernstein,f as exact_float

class Annulus:
    def __init__(self,design,source_state,physical_H,inner_packet=None,angles=384):
        self.M=len(physical_H);M=self.M;self.n=max(angles,16*M)
        if M not in (24,32):raise ValueError("Expected 24 or 32 physical heights")
        angles=self.n
        self.connector=Connector(ro=exact_float(design["r_outer"]));self.ri=design["r_inner"];self.wi=design["scaled_template_cut_w"]
        self.H=np.asarray(physical_H,dtype=float);self.ms=3*np.arange(M+1)
        if self.H.shape!=(M,) or not np.isfinite(self.H).all():raise ValueError("Provide all finite nonconstant physical cut heights")
        th=2*np.pi*np.arange(angles)/angles
        self.co=np.cos(np.outer(self.ms,th));self.si=np.sin(np.outer(self.ms,th))
        self.dt=-self.ms[:,None]*self.si;self.dtt=-(self.ms**2)[:,None]*self.co
        self.project=self.co*np.r_[1,np.full(M,2)][:,None]/angles
        D=np.array([r["old_stable_D"] for r in design["rows"]])
        self.U0=np.zeros(M);self.P0=np.zeros(M+1);self.J0=np.zeros((M+1,M))
        if M==24:self.J0[1:]=np.diag(R*D)
        elif inner_packet is None:self.J0=None
        self.native=None
        if inner_packet is not None:
            rec=read_physical_packet(inner_packet,design,design["_connector_sha256"]);resp=rec["response"]
            if len(rec["request"]["height"])!=M:raise ValueError("The annulus and actual native physical response must have the same modes")
            self.native=resp["jets"]
            self.U0=np.asarray(rec["request"]["height"])/(self.ri*self.wi)
            self.P0=np.r_[resp["jets"]["meanSlopeCorrection"],resp["jets"]["slope"]]/self.wi
            J=np.asarray(resp["heightJetJacobian"],dtype=float).reshape(3*M+2,M)
            self.J0=self.ri*np.vstack([J[2*M],J[:M]])
        with np.load(source_state) as z:
            self.b=z["b"].copy();self.old_height=z["H"].copy()
            assert np.array_equal(self.old_height[1:25],[r["actual_cut_H"] for r in design["rows"]])

    def background(self,t):
        r=np.clip(self.ri*np.exp(t),self.ri,R)
        w,wp,_=profile(r);ro=float(self.connector.ro)
        for l,h,k,p in self.connector.meridian:
            inside=(r>=l-3e-18)&(r<=h+3e-18)
            u=np.clip((r[inside]-l)/(h-l),0,1)
            w[inside]=ro*bernstein(k,u);wp[inside]=bernstein(p,u)
        return r,w,r*wp/w

    def initialize(self,t):
        r,w,A=self.background(t)
        g=ThreefoldGrid((r/R)**2,np.ones(len(r)),36,30,12)
        v,vr,_=radial(g,self.b,self.old_height)
        return np.vstack([(v[:,1:self.M+1]/(r*w)[:,None]).T,(vr[:,:self.M+1]/w[:,None]).T])

    def point(self,t,y):
        r,w,A=self.background(t);E=1+w*w;M=self.M
        U,P=y[:M].T,y[M:].T
        z=P@self.co;ut=U@self.dt[1:];utt=U@self.dtt[1:];B=P@self.dt-ut
        E=E[:,None];w=w[:,None];A=A[:,None];S=1+z+E*utt
        if np.min(S)<=0:raise ValueError("Annular positive projection lost")
        v=(-A*(2*z+z*z+(1+z)*utt+w*w*ut*ut)+E*B*B)/S
        return A,E,w,S,z,ut,utt,B,v

    def rhs(self,t,y):
        A,E,w,S,p,ut,utt,B,v=self.point(t,y);M=self.M
        return np.vstack([y[M+1:]-(1+A.T)*y[:M],self.project@v.T])

    def jac(self,t,y):
        M=self.M;out=np.zeros((2*M+1,2*M+1,len(t)))
        for j in range(0,len(t),64):
            sl=slice(j,j+64);A,E,w,S,p,ut,utt,B,v=self.point(t[sl],y[:,sl])
            I=np.eye(M)[:,:,None]
            out[:M,:M,sl]=-(1+A.T)*I;out[:M,M+1:,sl]=I
            cp=(-A*(2+2*p+utt)-v)/S;cv=(-A*(1+p)-E*v)/S
            cu=(-2*A*w*w*ut-2*E*B)/S;cb=2*E*B/S
            def product(mult,basis):
                return ((self.project[:,None,:]*mult[None,:,:])@basis.T).transpose(0,2,1)
            out[M:,:M,sl]=product(cv,self.dtt[1:])+product(cu,self.dt[1:])
            out[M:,M:,sl]=product(cp,self.co)+product(cb,self.dt)
        return out

    def bc(self,lo,hi):
        if self.J0 is None:raise ValueError("Missing true 32-mode inner boundary response")
        M=self.M
        return np.r_[hi[:M]-self.H/(R*W),lo[M:]-(self.P0+self.J0@(lo[:M]-self.U0))]

    def bc_jac(self,lo,hi):
        if self.J0 is None:raise ValueError("Missing true 32-mode inner boundary derivative")
        M=self.M
        return (np.block([[np.zeros((M,M)),np.zeros((M,M+1))],[-self.J0,np.eye(M+1)]]),
                np.block([[np.eye(M),np.zeros((M,M+1))],[np.zeros((M+1,M)),np.zeros((M+1,M+1))]]))

    def audit(self,sol):
        t=np.unique(np.r_[sol.x,(sol.x[:-1]+sol.x[1:])/2,np.linspace(sol.x[0],sol.x[-1],2049)])
        M=self.M;physical=kinematic=projected=0.;minS=minD=1.
        for j in range(0,len(t),64):
            v=t[j:j+64];Y=sol.sol(v);Yt=sol.sol(v,1)
            A,E,w,S,p,ut,utt,B,rhs=self.point(v,Y)
            real_r=self.background(v)[0][:,None]
            pt=Yt[M:].T@self.co
            defect=(pt-rhs)*S/E*(w/real_r)**2
            physical=max(physical,float(np.max(abs(defect))))
            kinematic=max(kinematic,float(abs(Yt[:M]-self.rhs(v,Y)[:M]).max()))
            projected=max(projected,float(abs(Yt[M:]-self.project@rhs.T).max()))
            minS=min(minS,float(S.min()));minD=min(minD,float((1-w*w*(1+p)**2/E-w*w*ut*ut).min()))
        H=self.ri*self.wi*sol.y[:M,0];slope=self.wi*sol.y[M:,0]
        result=dict(full_unprojected_physical_Darboux_sample=physical,normalized_kinematic=kinematic,
                    normalized_projected_differential=projected,min_angular_denominator=minS,min_D=minD,
                    inner_H=H.tolist(),inner_slope=slope.tolist(),outer_slope=(W*sol.y[M:,-1]).tolist(),
                    bc=float(abs(self.bc(sol.y[:,0],sol.y[:,-1])).max()))
        if self.native is not None:
            at=np.array([0.]);yi=sol.y[:,0:1];dP=self.rhs(at,yi)[M:,0];A=self.background(at)[2][0]
            d2=(self.wi/self.ri)*(dP+A*yi[M:,0])
            old_slope=np.r_[self.native["meanSlopeCorrection"],self.native["slope"]]
            old_second=np.r_[self.native["meanSecondCorrection"],self.native["second"]]
            result["matched_inner"]=dict(height_delta=(H-self.ri*self.wi*self.U0).tolist(),
                height_U_delta=float(np.max(abs(yi[:M,0]-self.U0))),
                slope_delta=(slope-old_slope).tolist(),second_delta=(d2-old_second).tolist(),
                native_request_H=(self.ri*self.wi*self.U0).tolist())
        return result

class RadialUnits:
    """Invertible nodewise re-scaling r/R; solve the same annulus at every refinement."""
    def __init__(self,base):
        self.base=base;self.lo=base.ri/R
    def units(self,t):return self.lo*np.exp(t)
    def rhs(self,t,y):
        s=self.units(t);return self.base.rhs(t,s*y)/s-y
    def jac(self,t,y):
        s=self.units(t)
        return self.base.jac(t,s*y)-np.eye(y.shape[0])[:,:,None]
    def bc(self,lo,hi):
        raw=self.base.bc(lo*self.lo,hi);return raw/np.r_[np.ones(self.base.M),np.full(self.base.M+1,self.lo)]
    def bc_jac(self,lo,hi):
        a,b=self.base.bc_jac(lo*self.lo,hi);d=np.r_[np.ones(self.base.M),np.full(self.base.M+1,self.lo)][:,None]
        return a*self.lo/d,b/d
    def physical(self,sol):
        from types import SimpleNamespace
        def evaluate(t,order=0):
            s=self.units(t)
            if order==0:return s*sol.sol(t)
            if order==1:return s*(sol.sol(t,1)+sol.sol(t))
            raise ValueError("Physical audit uses only values and first derivatives")
        return SimpleNamespace(x=sol.x,y=evaluate(sol.x),sol=evaluate)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("design","disk","out"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--height",type=Path,help="JSON array of 24 or 32 physical outer heights on this same frozen metric")
    p.add_argument("--packet",type=Path);p.add_argument("--restart",type=Path);p.add_argument("--radial-normalization",action="store_true");a=p.parse_args()
    designfile,=a.design.rglob("microtail-linear-design.json");state,=a.disk.rglob("state.npz");d=json.loads(designfile.read_text())
    d["_connector_sha256"]=digest(designfile)
    assert digest(state)==d["actual_regular_field"]=="dda92f5fe2e040a8b315e19b67edb8f1c06408f13eb6e89a1e15c0b2665df22e"
    H=json.loads(a.height.read_bytes()) if a.height else [r["actual_cut_H"] for r in d["rows"]]
    ann=Annulus(d,state,H,a.packet);tip=math.log(R/ann.ri);tpl=tuple(p[1] for p in ann.connector.meridian)
    breakpoints=np.log(np.array(tpl)/ann.ri)
    if a.restart:
        earlier=json.loads((a.restart.parent/"annulus-return.json").read_bytes())
        accepted=earlier["stages"][-1]
        if not (accepted["accepted"] and accepted["field_sha256"]==digest(a.restart)
                and earlier["connector_sha256"]==digest(designfile) and earlier["actual_regular_seed_sha256"]==digest(state)):
            raise ValueError("The restart is not the accepted field on this fixed metric")
        with np.load(a.restart) as prev:
            t,Y=prev["t"].copy(),prev["states"].copy()
            old_H=prev["outer_H"].copy();old_M=len(old_H)
            if not (float(prev["r_inner"])==ann.ri and old_M in (24,32) and old_M<=ann.M and old_H.shape==(old_M,) and np.isfinite(old_H).all()
                    and Y.shape==(2*old_M+1,len(t)) and np.isfinite(Y).all() and np.all(np.diff(t)>0)
                    and t[0]==0. and t[-1]==tip):
                raise ValueError("Invalid physical restart coordinates or outer height")
        if old_M<ann.M:
            # U and P store the physical height and physical radial derivative series, including the mean P.
            # Their direct trigonometric embedding preserves both old functions at every angular point.
            extra=np.zeros((ann.M-old_M,len(t)))
            Y=np.vstack([Y[:old_M],extra,Y[old_M:],extra])
        elif not np.array_equal(old_H,H):
            tangent=a.restart.parent/"full-DN"/"full-outer-dn.npz"
            if tangent.is_file():
                report=json.loads((tangent.parent/"return.json").read_bytes())
                if report["full_file"]!=digest(tangent) or report["source_annulus"]!=digest(a.restart):
                    raise ValueError("Different annular predictor tangent")
                with np.load(tangent) as data:
                    X=data["all_state_derivatives"]
                    if X.shape!=(len(t),2*old_M+1,old_M) or not np.array_equal(data["t"],t):
                        raise ValueError("Different derivative mesh")
                    scale=RadialUnits(ann).units(t) if bool(data["radial_units"]) else 1.
                    Y=Y+(X@(np.asarray(H)-old_H)).T*scale
    else:
        t=np.unique(np.r_[0.,np.linspace(0,tip,161),breakpoints,tip]);Y=ann.initialize(t)
    fixed=RadialUnits(ann) if a.radial_normalization else ann
    if a.radial_normalization:Y=Y/fixed.units(t)
    a.out.mkdir(exist_ok=True,parents=True);reports=[]
    prior=digest(a.restart) if a.restart else None
    tolerances=[1e-10,5e-11] if a.restart else [1e-8,1e-10]
    for stage,tol in enumerate(tolerances,1):
        sol=solve_bvp(fixed.rhs,fixed.bc,t,Y,fun_jac=fixed.jac,bc_jac=fixed.bc_jac,tol=tol,bc_tol=1e-12,max_nodes=3200,verbose=1)
        f=a.out/("annulus-"+str(stage)+".npz")
        real=fixed.physical(sol) if a.radial_normalization else sol
        np.savez_compressed(f,t=sol.x,states=real.y,coeff=sol.sol.c,radial_units=a.radial_normalization,r_inner=ann.ri,outer_H=H,inner_H=ann.ri*ann.wi*real.y[:ann.M,0])
        check=Annulus(d,state,H,a.packet,angles=768);audit=check.audit(real)
        row=dict(accepted=bool(sol.success),solver_message=sol.message,requested_tolerance=tol,nodes=len(sol.x),
                 iterations=sol.niter,max_rms=float(sol.rms_residuals.max()),field_sha256=digest(f),audit=audit)
        reports.append(row);write(a.out/"annulus-return.json",dict(connector_sha256=digest(designfile),stages=reports,
                    actual_regular_seed_sha256=digest(state),requested_outer_height=list(H),restart_sha256=prior,native_packet_sha256=digest(a.packet) if a.packet else None,inner_model="true tangent at returned microtail" if a.packet else "native zero-state linear D",
                    requires_true_DN_at_final_inner_H=True))
        print(json.dumps({k:v for k,v in row.items() if k!="audit"}|dict(physical=audit["full_unprojected_physical_Darboux_sample"],
              S=audit["min_angular_denominator"],D=audit["min_D"],inner_H3=audit["inner_H"][0],outer_slope3=audit["outer_slope"][1],BC=audit["bc"])),flush=True)
        if not sol.success:raise RuntimeError("Fixed outer annulus missed its BVP tolerance")
        t,Y=sol.x,sol.y
if __name__=="__main__":main()
