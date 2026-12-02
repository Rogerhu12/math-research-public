"""Resume the archived ring fields with polar-stable scalar and longitude diagnostics."""
import argparse
import hashlib
import json
import traceback
from pathlib import Path
from time import monotonic_ns

import numpy as np

from r935_unit_Gauss_scalar_family_on_the_frozen_continuous_fifth_ring import (
    RingChart,RingGeometry,FixedPhase,Profile,QuadraticSeed,new_band,
)
from r935_unit_Gauss_rotation_and_scalar_closure_across_the_actual_octic_sheets import (
    check_chart,kernel_read,spherical_positions,solve,dq,periodic,
)
from r935_the_full_fixed_metric_cayley_equation_on_a_reflected_thick_sphere import dots
from r935_longdouble_refined_meridian_and_rotation_fields import _json_numbers


def norm(v):
    return np.sqrt(dots(v,v))


class StableChart(RingChart):
    def __init__(self,*args):
        super().__init__(*args)
        self.attenuation=np.zeros(3)
        self.shape=self.g.shape_at(np.arcsinh(np.tan(self.la)))
        u=np.cos(self.l)[:,None]
        # One smooth function of material latitude. The profile is near one
        # at the polar rings and is O(epsilon^4) in the central meridian.
        self.cap_weight=1/(1+(u/(2*self.g.eps))**2)**2
        self.base_u2=self.horizontal_squared(self.Q,self.shape)
        self.base_b=self.b(self.Q,self.p0)
        self.base_pq=self.base_b*self.base_u2
        self.height_cache=None

    def horizontal_squared(self,q,sh):
        h2=1/(np.cos(q)**2/self.g.P[0]+np.sin(q)**2/self.g.P[1])
        a=sh.V*(sh.z-sh.l)
        num=sh.u**2*h2
        return num/(a*a+num)

    def b(self,q,p):
        ax,ay=1/self.g.P[0],1/self.g.P[1]
        d=ax*np.cos(q)**2+ay*np.sin(q)**2
        return -p*(ax-ay)*np.sin(q)*np.cos(q)/d

    def exp_seed(self,load,stage,atten):
        z=np.zeros_like(self.omega)
        for i,base in enumerate((self.omega,self.omega2,self.omega3)[:stage]):
            power=4 if i==0 else 2
            den=1+atten[i]*load**power*self.cap_weight
            z+=load**(i+1)*base/den[:,:,None]
        r=norm(z)
        c=np.cross(z,self.normal)
        target=(self.normal+np.sinc(r/np.pi)[:,:,None]*c+
                .5*np.sinc(r/(2*np.pi))[:,:,None]**2*np.cross(z,c))
        h=target[:,:,0]+1j*target[:,:,1]
        wrapped=np.angle(h*np.exp(-1j*self.Q))
        wrapped[[0,-1]]=0.
        off=np.unwrap(wrapped,axis=1)
        off+=2*np.pi*np.rint((np.unwrap(off[:,0])-off[:,0])/(2*np.pi))[:,None]
        return off,target,wrapped

    def seed_angle(self,load):
        off,target,_=self.exp_seed(load,3,self.attenuation)
        return off,target

    def seed_read(self,load,stage,atten):
        off,T,wrapped=self.exp_seed(load,stage,atten)
        h=T[:,:,0]+1j*T[:,:,1]
        z=self.keep
        ratio=abs(h[z])/np.sqrt(self.base_u2[z])
        hq=dq(h)
        physical=(np.conj(h[z])*hq[z]).imag/np.maximum(abs(h[z])**2,1.e-38)
        rate=(1+dq(off))[z]
        wind=np.rint(np.sum(np.angle(np.roll(h[z],-1,axis=1)*np.conj(h[z])),axis=1)/(2*np.pi)).astype(int)
        hit=np.unravel_index(np.argmin(rate),rate.shape)
        row=self.l[z][hit[0]]
        return dict(load=float(load),seed_stage=int(stage),unwrapped_rate_min=float(np.min(rate)),
            wrapped_rate_min=float(np.min((1+dq(wrapped))[z])),geometric_rate_min=float(np.min(physical)),
            net_winding_range=[int(np.min(wind)),int(np.max(wind))],minimum_horizontal_over_original=float(np.min(ratio)),
            worst_material_latitude=float(row),worst_relative_ring_radius=float(np.cos(row)/self.g.eps),
            worst_original_normal_longitude=float(self.p[hit[1]]),
            sample_rate_in_caps_ring_center=[float(np.min(rate[m])) if np.any(m) else None for m in (
                np.cos(self.l[z])<self.g.eps/3,
                (np.cos(self.l[z])>=self.g.eps/3)&(np.cos(self.l[z])<2*self.g.eps),
                np.cos(self.l[z])>=2*self.g.eps)])

    def area_chart(self,coef,t,load):
        F,aux,rec=super().area_chart(coef,t,load)
        # Keep the height INCREMENT at full absolute precision. Its angular
        # derivatives are never computed by subtracting nearly unit heights.
        chi=F[0]
        H=self.I@self.arc(self.Q,chi-self.Q,1)
        self.height_cache=(chi,dq(H))
        return F,aux,rec

    def arguments(self,F):
        chi,P,al=F
        if self.height_cache is None or self.height_cache[0] is not chi:
            inc=dq(self.I@self.arc(self.Q,chi-self.Q,1))
        else:
            inc=self.height_cache[1]
        off=chi-self.Q
        return [a[1:-1] for a in (chi,inc,dq(inc),al,1+dq(off),self.D@off)]

    def local(self,q,h,v,al,c,d):
        sh=self.shape
        a=(sh.V*(sh.z-sh.l))[1:-1]
        u=sh.u[1:-1]
        ax,ay=1/self.g.P[0],1/self.g.P[1]
        cs,sn=np.cos(q),np.sin(q)
        h2=1/(ax*cs**2+ay*sn**2)
        den2=a*a+u*u*h2
        p=a/np.sqrt(den2)
        kb=h2*u*sh.V[1:-1]*(1-sh.potential[1:-1])/den2**1.5
        bb=self.b(q,p)
        locu=u*np.sqrt(h2/den2)
        # X_q is horizontal. |X_q|=rho*h_ellipse^3/(P_x*P_y).
        L=sh.rho[1:-1]*h2**1.5*ax*ay
        A=-u/locu
        h0=self.base_u2[1:-1]
        p0=self.p0[1:-1]
        udelta=-2*p0*h-h*h
        U=h0+udelta
        v0=self.base_pq[1:-1]
        vfull=v0+v
        bUminusv=(bb-self.base_b[1:-1])*h0+bb*udelta-v
        C,S=np.cos(al),np.sin(al)
        J=U*C+vfull*S
        return (A*(C*bUminusv+S*(U+bb*vfull))+L*(J*d-S*kb*c*c))/(np.sqrt(U)*L*(-A)*c)

    def scalar(self,chi,P,alpha):
        return self.local(*self.arguments((chi,P,alpha)))

    def block(self,x,t,load,jac=False):
        F,aux,rec=self.area_chart(x,t,load)
        args=self.arguments(F)
        r=self.local(*args)
        if not jac:
            return r,rec,F
        partial=[]
        for i in range(6):
            trial=list(args)
            trial[i]=trial[i]+1.e-19j
            partial.append(self.local(*trial).imag/1.e-19)
        chi=F[0]
        raw,rate=aux
        ang=np.exp(1j*raw[:,:,None]*np.arange(self.mode_fft.shape[1])[None,None,:])
        dc0=-(ang@self.mode_fft).real*(t**self.time_orders)[None,None,:]/periodic(rate,raw)[:,:,None]
        k=self.g.geo(chi,self.la)[1]
        source=self.g.geo(raw,self.la)[1][:,:,None]*dc0
        J=np.einsum("i,ijk->jk",self.I[-1],source,optimize=True)
        J-=np.mean(J,axis=0)
        dc=dc0.copy()
        dc[self.band]=(source-self.bump[:,:,None]*J[None,:,:])[self.band]/k[self.band,:,None]
        def lat(M,f):
            return (M@f.reshape(len(self.l),-1)).reshape(f.shape)
        dh=lat(self.I,k[:,:,None]*dc)
        dp=dq(dh)
        da=self.g.geo(chi,self.la)[0][:,:,None]*dc-dh
        mat=np.zeros_like(dc[1:-1])
        for v,b in zip((dc,dp,dq(dp),da,dq(dc),lat(self.D,dc)),partial,strict=True):
            mat+=b[:,:,None]*v[1:-1]
        return r,rec,mat.reshape(-1,len(x))

    def linear(self,modes,normalization):
        # Independent collapse of the true infinitesimal rotation before
        # height reconstruction. Differentiate the recovered physical mode
        # at actual angular labels and at neighboring meridian ordinates.
        raw=np.cross(self.omega,self.normal)
        ah=np.exp(-1j*self.Q)*(raw[:,:,0]+1j*raw[:,:,1])
        angle=np.zeros_like(self.Q)
        angle[1:-1]=ah[1:-1].imag/np.sqrt(self.base_u2[1:-1])
        zero=np.zeros(len(self.controls))
        F,aux,_=self.area_chart(zero,0.,1.)
        dc,dp,da=self.variation(F,aux,angle)
        vars=[v[1:-1] for v in (dc,dp,dq(dp),da,dq(dc),self.D@dc)]
        rr=self.local(*(a+1.e-19j*b for a,b in zip(self.arguments(F),vars,strict=True))).imag/1.e-19
        lat=self.l[1:-1]
        xx=np.arcsinh(np.tan(lat))
        def at(x,q):
            cp,sp,_=self.g.horizontal(q)
            return self.g.velocity(np.arctan(np.sinh(x)),np.arctan2(sp,cp),modes)/normalization
        step=.00008
        wr=(at(xx-2*step,self.p)-8*at(xx-step,self.p)+8*at(xx+step,self.p)-at(xx+2*step,self.p))/(12*step)
        wq=(at(xx,self.p-2*step)-8*at(xx,self.p-step)+8*at(xx,self.p+step)-at(xx,self.p+2*step))/(12*step)
        X,Y=self.g.tangents(self.Q[1:-1],self.la[1:-1])
        area=norm(np.cross(X,Y))
        div=norm(np.cross(wq,Y)-np.cross(np.cosh(xx)[:,None,None]*wr,X))/area
        wpanel=norm(np.cross(dq(self.omega)[1:-1],Y)-
                    np.cross((self.D@self.omega.reshape(len(self.l),-1)).reshape(self.omega.shape)[1:-1],X))/area
        def info(v):
            k,p=np.unravel_index(np.argmax(abs(v)),v.shape)
            return dict(max=float(abs(v[k,p])),absolute_material_latitude=float(abs(lat[k])),
                        normal_longitude=float(self.p[p]),core_max=float(np.max(abs(v[abs(lat)<1.3]))),
                        ring_max=float(np.max(abs(v[(np.cos(lat)>.4*self.g.eps)&(np.cos(lat)<2*self.g.eps)]))))
        return dict(analytic_chart_derivative=info(rr),direct_physical_mode_curl=info(div),panel_derivative_mode_curl=info(wpanel))


def calibrate(C,loads,times,opt,history):
    count=int(opt.get("calibration_times",9))
    T=max(map(abs,loads))
    levels=np.unique(np.r_[np.linspace(0.,T,count)[1:],
                          [a*b for a in loads for b in times]])
    g=np.zeros(3)
    for j in range(3):
        power=4 if j==0 else 2
        values=np.r_[0.,4.**np.arange(0,12)]/T**power
        for v in values:
            g[j]=v
            readings=[C.seed_read(y,j+1,g) for y in levels]
            minrate=min(a["unwrapped_rate_min"] for a in readings)
            minphys=min(a["geometric_rate_min"] for a in readings)
            horizontal=min(a["minimum_horizontal_over_original"] for a in readings)
            winds=all(a["net_winding_range"]==[1,1] for a in readings)
            allowed=(winds and min(minrate,minphys)>.18 and horizontal>.15)
            areaerr=None
            if allowed and j==2:
                C.attenuation=g.copy()
                try:
                    for y in levels:
                        C.area_chart(np.zeros(len(C.controls)),1.,y)
                except ArithmeticError as exc:
                    areaerr=repr(exc)
                    allowed=False
            history.append(dict(stage=j+1,coefficient=float(v),minimum_rate=minrate,
                                minimum_geometric_rate=minphys,minimum_horizontal_ratio=horizontal,
                                unit_winding=winds,area_failure=areaerr))
            if allowed:
                break
        else:
            raise ArithmeticError("no polar resummation preserved the fixed-load longitude and signed-area chart")
    return g,history


def main(old,cfg,ring,rootdoc,prepared,out):
    start=monotonic_ns()
    excluded=0
    opt=dict(cfg["search"].get("ring_gauss_scalar",{}))
    opt.update(cfg["search"].get("stable_ring_gauss",{}))
    root=next(r for r in reversed(rootdoc["targets"]) if r["readings"])
    if (rootdoc["eps"]!=ring["eps"] or rootdoc["ray"]!=ring["ray"] or
            rootdoc["center_columns"]!=ring["center_columns"]):
        raise ValueError("received material, root and meridian chart disagree")
    doc=dict(identity=cfg["identity"],static_profile_a=old["profile_a"],static_rectangle=old["static_proof"]["rectangle"],
             fixed_parameters=root["shape"]["fixed_parameters"],fixed_affine=root["frozen_affine_material"],levels=[])
    def save():
        nonlocal excluded
        now=monotonic_ns()
        doc["exclusive_science_ns"]=now-start-excluded
        out.mkdir(parents=True,exist_ok=True)
        raw=(json.dumps(_json_numbers(doc),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-now
        return raw
    def emit(label,value):
        nonlocal excluded
        now=monotonic_ns()
        print("R935_STABLE_RING",label,json.dumps(_json_numbers(value),separators=(",",":"),allow_nan=False),flush=True)
        excluded+=monotonic_ns()-now
    try:
        g=RingGeometry(old,cfg,ring,root)
        h,far,rtol=root["shape"]["quality"]
        ids=rootdoc["material_sturm_indices"]
        profile=Profile(old,g.cols,g.eps,g.N,g.par,far,h)
        modes={j:FixedPhase(profile,j,k,root["shape"]["modes"][str(j)],rtol) for j,k in zip((3,13,5),ids,strict=True)}
        p=2*np.pi*np.arange(192)/192
        normalization=float(np.mean(g.velocity(np.array([0.]),p,modes)[0,:,2]*np.sin(3*p)))
        identity=dict(frozen_shape=root["shape"],affine=root["frozen_affine_material"],columns=g.cols,
            material_sturm_indices=ids,eps=g.eps,sharpness=g.N,
            static_sha256=hashlib.sha256(json.dumps(old,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
            quadratic_grid=list(opt.get("quadratic_grid",[768,12,112])),cubic_seed=bool(opt.get("cubic_seed",True)))
        now=monotonic_ns()
        fields=QuadraticSeed.restore(prepared,identity)
        doc["prepared_bvp"]=dict(sha256=hashlib.sha256(prepared.read_bytes()).hexdigest(),
                                bytes=prepared.stat().st_size,restored=True,cubic=fields.report["cubic"])
        excluded+=monotonic_ns()-now
        doc["fixed_diameter_upper"]=g.diam
        doc["positive_band"]=opt.setdefault("positive_band",new_band(g))
        spec=opt.get("correction_modes",[[2,list(range(8)),[2,4,6,8,10,12,14,16,18,24,26,28]],
                                          [3,[0,1,4,5],list(range(1,44,2))]])
        controls=[(int(k),int(l),int(m)) for k,ls,ms in spec for l in ls for m in ms]
        doc["controls"]=controls
        saved={}
        damping=None
        loads=list(map(float,opt.get("loads",[.025,.05])))
        times=list(map(float,opt.get("time_nodes",[.33,.67,1.])))
        for n,na in opt.get("grids",[[84,96],[112,120]]):
            C=StableChart(g,modes,fields,normalization,n,na,controls,opt)
            row=dict(grid=[n,na],latitude_nodes=len(C.l),loads=[])
            doc["levels"].append(row)
            row["raw_seed"]=[C.seed_read(t*load,k,np.zeros(3)) for load in loads for t in times for k in (1,2,3)]
            row["linear"]=C.linear(modes,normalization)
            emit("raw_physical",dict(grid=[n,na],linear=row["linear"],first_failed_slot=row["raw_seed"][:3],
                                     original_endpoint=row["raw_seed"][-3:],static_profile_a=old["profile_a"]))
            save()
            if damping is None:
                row["resummation_selection"]=[]
                damping,_=calibrate(C,loads,times,opt,row["resummation_selection"])
            C.attenuation=damping.copy()
            row["frozen_attenuation"]=damping.tolist()
            row["same_load_adjusted"]=[C.seed_read(t*load,3,damping) for load in loads for t in times]
            row["polar_factors_at_maximum_load"]=[]
            for i,v in enumerate(damping):
                den=1+v*max(loads)**(4 if i==0 else 2)*C.cap_weight
                row["polar_factors_at_maximum_load"].append(dict(
                    pole=float(1/den[0,0]),ring=float(1/den[np.argmin(abs(np.cos(C.l)-g.eps)),0]),
                    equator=float(1/den[np.argmin(abs(C.l)),0])))
            emit("same_physical_loads",dict(grid=[n,na],frozen_attenuation=row["frozen_attenuation"],
                    factors=row["polar_factors_at_maximum_load"],endpoint=row["same_load_adjusted"][-1]))
            save()
            for load in loads:
                x=saved.get(load,np.zeros(len(controls))).copy()
                rec=dict(load=load)
                row["loads"].append(rec)
                try:
                    if load in saved:
                        rec["frozen_previous_scalar"]=[float(np.max(abs(C.block(x,t,load)[0]))) for t in times]
                    x,rec["solver"]=solve(C,x,load,times,opt)
                    rec["coefficients"]=x.tolist()
                    saved[load]=x.copy()
                    rec["holdout"]=[]
                    save()
                    for t in opt.get("holdout_times",[.167,.5,.833,1.]):
                        F,_,reading=C.area_chart(x,t,load)
                        r=C.scalar(*F)
                        audit=check_chart(C,F)
                        # Original collocation height differentiation remains
                        # independent of the signed area substituted above.
                        oldr=RingChart.scalar(C,*F)
                        audit["original_height_differentiation_max"]=float(np.max(abs(oldr)))
                        audit["two_scalar_formulas_difference"]=float(np.max(abs(oldr-r)))
                        hit=np.unravel_index(np.argmax(abs(r)),r.shape)
                        audit["worst_material_latitude_and_longitude"]=[float(C.l[1:-1][hit[0]]),float(C.p[hit[1]])]
                        amp=np.sqrt(np.mean(abs(np.fft.rfft(r,axis=1)/len(C.p))**2,axis=0))
                        audit["leading_longitude_modes"]=[[int(i),float(amp[i])] for i in np.argsort(amp)[-10:][::-1]]
                        audit["compact_max"]=float(np.max(abs(r[abs(C.l[1:-1])<1.30])))
                        position=spherical_positions(C,F,g,g.P,int(opt.get("position_degree",50)))
                        reg=position["registered_material"]
                        reg.pop("lower_over_D_upper_2p2",None)
                        reg["lower_over_actual_ring_diameter_upper"]=reg["lower"]/g.diam
                        rec["holdout"].append(dict(t=t,chart=reading,scalar=audit,physical_position=position))
                    saved[load]=x.copy()
                    emit("family",dict(grid=[n,na],load=load,solver=rec["solver"],endpoint=rec["holdout"][-1]))
                except Exception as exc:
                    rec.update(error=repr(exc),traceback=traceback.format_exc())
                    emit("incomplete",dict(grid=[n,na],load=load,error=repr(exc),traceback=rec["traceback"]))
                save()
        doc["status"]="completed the reported frozen-resummation chart and physical-position readings"
    except Exception as exc:
        doc.update(error=repr(exc),traceback=traceback.format_exc(),status="incomplete")
        emit("error",dict(error=repr(exc),traceback=doc["traceback"]))
    raw=save()
    emit("receipt",dict(exclusive_science_ns=doc["exclusive_science_ns"],summary_sha256=hashlib.sha256(raw).hexdigest(),
                        bytes=len(raw)))


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    for key in ("static","config","ring","previous","prepared","out"):
        ap.add_argument("--"+key,type=Path,required=True)
    a=ap.parse_args()
    main(*(json.loads(getattr(a,q).read_text()) for q in ("static","config","ring","previous")),a.prepared,a.out)
