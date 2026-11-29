#!/usr/bin/env python3
"""Correct the actual toroidal high-frequency inlet, then optimize one complete fixed metric."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
from types import SimpleNamespace

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from scipy.linalg import LinAlgError

HERE=Path(__file__).resolve().parent


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m


torus=module("3f95_short_toroidal_return_screen")
schur=module("3f95_short_arc_placement_schur")
nested=module("3f95_short_arc_nested_level")
design,KEYS=torus.design,torus.KEYS
MID=(np.arange(181)+.5)*np.pi/(3*181)
DONOR="5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90"
TRUE_CUT=.7292
R0,H0,H1,FRACTION=1.0482754171890625,.7266922510173695,.96,.44


def emit(stage,**values):
    print(json.dumps(dict(stage=stage,**values),separators=(",",":"),allow_nan=False),flush=True)


def canonical(data):
    return json.dumps(data,sort_keys=True,separators=(",",":"),allow_nan=False).encode()


class Modal(torus.ReturnPorts):
    """Use the true Gamma at full strength and control only the finite incoming harmonics."""
    def __init__(self,donor,args,shape,cache):
        tau=shape[0] if args.kind=="turning" else None
        pair=shape if args.kind=="pairs" else None
        super().__init__(donor,R0,H0,H1,FRACTION,"wide",pair,tau)
        self.decay,self.threshold,self.modal_cache=args.decay,args.threshold,cache

    def correction(self,t,u):
        key=t.tobytes(),u.tobytes()
        C=self.donor.actual
        mode=3*np.arange(C.shape[-1])
        include=mode>self.threshold
        m=mode[include]
        # C is the actual Fourier displacement/velocity/acceleration relative
        # to Gamma+s e_z. The non-Fourier Gamma and all low modes stay literal.
        P,V,A=[a[:,include] for a in C]
        rate=self.decay*(m-self.threshold)
        comp=np.stack((P,V+rate*P,A+2*rate*V+rate**2*P))
        old=np.stack((P,V,A))
        width=self.length*self.fraction
        unit=np.minimum(t/self.fraction,1.)
        h=[design.base.upper.polynomials(unit,i)[:,:3]*width**(np.arange(3)-i) for i in range(3)]
        pre=[np.einsum("tj,jck->tck",v,comp,optimize=True) for v in h]
        exp=np.exp(-np.outer(t*self.length,rate))[:,None,:]
        jets=[exp*pre[0],exp*(pre[1]-rate*pre[0]),exp*(pre[2]-2*rate*pre[1]+rate**2*pre[0])]
        cs=np.cos(np.outer(m,u));sn=np.sin(np.outer(m,u))
        out={}
        for a,coeff in enumerate(jets):
            coeff-=np.einsum("tj,jck->tck",h[a],old,optimize=True)
            coeff[(t==0)|(t>=self.fraction)]=0.
            R,T,Z=coeff[:,0],coeff[:,1],coeff[:,2]
            r,tt,z=R@cs,T@sn,Z@cs
            out[a,0]=np.stack((r,tt,z),axis=-1)
            if a<2:
                ru,tu,zu=-(R*m)@sn,(T*m)@cs,-(Z*m)@sn
                out[a,1]=np.stack((ru-tt,tu+r,zu),axis=-1)
            if a==0:
                out[a,2]=np.stack((-(R*m**2)@cs-2*tu-r,-(T*m**2)@sn+2*ru-tt,-(Z*m**2)@cs),axis=-1)
        return out

    def left_field(self,t,u,length):
        key=t.tobytes(),u.tobytes()
        if key not in self.modal_cache:
            base=super().left_field(t,u,length)
            diff=self.correction(t,u)
            self.modal_cache[key]={k:base[k]+diff[k] for k in KEYS}
        return self.modal_cache[key]


class Frozen:
    def __init__(self,port,space,x,archive,out):
        self.port,self.space,self.x=port,space,x.copy()
        self.cache={}
        self.width=.0001
        self.info=dict(definition="immutable-181-angle-E-G-blended-with-exact-R358-and-constant-inner-germs-v1",
            width=self.width,source=port.payload_sha,manifest=port.manifest_sha,length=port.length,
            cut=TRUE_CUT,inlet_radius=R0,inlet_height=H0,cuff_height=H1,fraction=FRACTION,
            rate=port.decay,threshold=port.threshold,reference_space=space,reference_coefficients=design.arrsha(x),
            reference_shape=port.shape_parameters if port.tau is None else [port.tau],
            receiver="pairs" if port.tau is None else "turning",mean=design.arrsha(MID),
            bridge_driver=torus.inc.core.arc.hashfile(Path(__file__)),
            physical_formula=torus.inc.core.arc.hashfile(Path(torus.__file__)),
            receiver_source=torus.inc.core.arc.hashfile(Path((torus.free if port.tau is None else torus.turning).__file__)))
        self.identity=hashlib.sha256(canonical(self.info)).hexdigest()
        self.packet=design.save_field(out,"complete-frozen-metric",x=self.x,space=space,shape=self.info["reference_shape"],
                    metric_id=self.identity,definition=canonical(self.info).decode(),selected_design_field=archive)

    def __call__(self,t):
        key=t.tobytes()
        if key not in self.cache:
            model=design.Field(self.port,self.port.d,t,MID,*self.space)
            g=design.mean_metric(model,self.x)
            s=t*self.port.length
            # Here every cut lies above .418 in the constant-mu R358 segment.
            # This is the same analytic donor f, extended a positive distance
            # beyond the inlet. The far germ is the complete inner cylinder.
            f0,p0,mu2=self.port.raw.f,self.port.raw.p,self.port.raw.mu2
            mu=np.sqrt(mu2);f=f0*np.cosh(mu*s)+p0*np.sinh(mu*s)/mu
            near=np.column_stack((np.ones_like(f),f*f))
            far=np.broadcast_to(np.array([1.,self.port.inner**2]),g.shape)
            a=1-torus.smooth(np.clip(s/self.width,0.,1.))
            b=1-torus.smooth(np.clip((self.port.length-s)/self.width,0.,1.))
            self.cache[key]=g*(1-a-b)[:,None]+a[:,None]*near+b[:,None]*far
        return self.cache[key]


class Stage:
    def __init__(self,args,donor,space,out,common,cache,frozen=None):
        self.args,self.donor,self.space,self.out=args,donor,space,out
        self.cache,self.frozen,self.common=cache,frozen,common
        n,m=space
        self.t=np.unique(np.r_[0.,1.,FRACTION,np.arange(n+1)/n,(np.arange(3*n+3)+.5)/(3*n+3)])
        self.u=MID if frozen is None else np.unique(np.r_[0.,np.pi/3,(np.arange(3*m+41)+.271)*np.pi/(3*(3*m+41))])
        out.mkdir()
        self.pairs=[(1,0),(0,1)] if args.kind=="pairs" else [(1,0)]
        self.lower=np.array([-.14,-.02]) if args.kind=="pairs" else np.array([0.])
        self.upper=np.array([.14,.02]) if args.kind=="pairs" else np.array([1.])

    def evaluate(self,x,shape):
        port=Modal(self.donor,self.args,shape,self.cache)
        train=design.Field(port,port.d,self.t,self.u,*self.space)
        tc,uc=self.common
        check=design.Field(port,port.d,tc,uc,*self.space)
        if self.frozen is None:
            gt=design.mean_metric(train,x)
            cm=design.Field(port,port.d,tc,MID,*self.space)
            gc=design.mean_metric(cm,x)
        else:gt,gc=self.frozen(self.t),self.frozen(tc)
        obs=[torus.observe_field(port,m,x,g,self.args.reach) for m,g in ((train,gt),(check,gc))]
        return port,train,gt,gc,obs

    def record(self,it,x,shape,data):
        _,_,gt,gc,obs=data
        cap=[max(o["geometry_violations"].values()) for o in obs]
        peak=max(o["gram"] for o in obs)
        packet=design.save_field(self.out,"step-%03d"%it,x=x,shape=shape,space=self.space,
                    coefficient_sha=design.arrsha(x),target_sha=self.frozen.identity if self.frozen else "variable")
        row=dict(step=it,space=self.space,shape=shape.tolist(),field=packet["sha"],coefficient=design.arrsha(x),
                 target=self.frozen.identity if self.frozen else "variable",train_target=design.arrsha(gt),
                 common_target=design.arrsha(gc),peak=peak,violation=max(cap),training=obs[0],common=obs[1])
        emit("actual_toroidal_field",**row)
        return row

    def run(self,x,shape,steps):
        data=self.evaluate(x,shape)
        row=self.record(0,x,shape,data)
        mu=.001
        for it in range(1,steps+1):
            port,train,g,_,obs=data
            active=row["violation"]>0
            cfg=SimpleNamespace(peak_weight=4.,support=-1e20,sw=0.,kappa=8.05,
                                kw=.70 if active else .025)
            cols=[port.shape_column(train.t,train.u,dp,dq) for dp,dq in self.pairs]
            jets=[np.stack([c[k] for c in cols],axis=-1) for k in KEYS]
            H,B,Q,grad,_=schur.assemble(design.band,train,x,g,cfg,jets,fixed_metric=self.frozen is not None)
            accepted=False
            for _ in range(6):
                try:
                    scale,solve=schur.scaled_inverse(H,B,Q,mu)
                    step=-scale*solve(scale*grad)
                    cut=[]
                    # The tiny exact parameter box is imposed on this physical
                    # LM system. Restore the corresponding normal-equation
                    # solution for x instead of clipping a coupled step alone.
                    for j in range(len(shape)+1):
                        p=np.clip(shape+step[len(x):],self.lower,self.upper)-shape
                        bad=[k for k in range(len(shape)) if k not in cut and abs(p[k]-step[len(x)+k])>1e-13]
                        if not bad:break
                        cut.extend(bad)
                        ids=len(x)+np.asarray(cut)
                        eye=np.zeros((len(step),len(ids)));eye[ids,np.arange(len(ids))]=1.
                        inv=scale[:,None]*solve(scale[:,None]*eye)
                        step+=inv@np.linalg.solve(inv[ids],p[cut]-step[ids])
                except (LinAlgError,np.linalg.LinAlgError):
                    mu*=5;continue
                for fac in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
                    y=x+fac*step[:len(x)]
                    p=np.clip(shape+fac*step[len(x):],self.lower,self.upper)
                    test=self.evaluate(y,p)
                    peak=max(o["gram"] for o in test[-1])
                    gap=max(max(o["geometry_violations"].values()) for o in test[-1])
                    if ((active and gap<row["violation"]-1e-9) or
                        (not active and gap==0 and peak<row["peak"]*(1-2e-9))):
                        x,shape,data=y,p,test
                        row=self.record(it,x,shape,data)
                        mu=max(1e-8,.55*mu);accepted=True;break
                if accepted:break
                mu*=5
            if not accepted:
                emit("physical_torus_stage_stall",space=self.space,step=it,target=row["target"],last=row["field"],
                     gram=row["peak"],violation=row["violation"])
                break
        if row["violation"]>0:
            raise ArithmeticError(("The actual return field still fails a geometric gate",row["common"]["curvature_peak"]))
        return x,shape,row


def common_grid(port):
    edge=.0001/port.length
    t=np.unique(np.r_[0.,1.,FRACTION,np.arange(49)/48,(np.arange(113)+.379)/113,
                      .16820863309352518,edge/2,edge,1-edge/2,1-edge])
    u=np.unique(np.r_[0.,np.pi/3,(np.arange(107)+.414)*np.pi/(3*107),
                      port.u0,port.u0+port.w/2,port.u0+port.w,.5400651687884299])
    return t,u


def fixed_observer(port,space,x,t,u,frozen,reach,chunk=64):
    # The target is the same true 181-angle function for every position,
    # including each angular chunk and both radial spaces.
    target=frozen(t)
    peaks=[]
    for j in range(0,len(u),chunk):
        us=u[j:j+chunk]
        model=design.Field(port,port.d,t,us,*space)
        peaks.append(torus.observe_field(port,model,x,target,reach))
    gm=max(peaks,key=lambda r:r["gram"])
    km=max(peaks,key=lambda r:r["k"])
    return dict(gram=gm["gram"],at=gm["peak"],k=km["k"],curvature_peak=km["curvature_peak"],
                support=min(z["support"] for z in peaks),area=min(z["area"] for z in peaks),
                min_radius=min(z["minimum_radius"] for z in peaks),zmin=min(z["zmin"] for z in peaks),
                norm=max(z["norm"] for z in peaks),mixed=max(z["mixed"] for z in peaks),
                monitor_violation=max(max(z["geometry_violations"].values()) for z in peaks),
                radial=len(t),angular=len(u),target_sha=design.arrsha(target))


def actual_seams(port,x,space,u):
    left,right=port.left(u),port.direct_right(u)
    model=design.Field(port,port.d,np.array([0.,1.]),u,*space)
    result=[]
    for (a,b),val in zip(KEYS,model.jets(x,KEYS)):
        q=val.reshape(2,len(u),3)
        result.append([float(np.linalg.norm(q[0]-left[a,b],axis=1).max()),
                       float(np.linalg.norm(q[1]-right[a,b],axis=1).max())])
    if np.max(result)>2e-10:raise ArithmeticError(("Actual fitted seam error",result))
    return result


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for p in ("manifest","data","out"):a.add_argument("--"+p,type=Path,required=True)
    a.add_argument("--kind",choices=("pairs","turning"),default="pairs")
    a.add_argument("--decay",type=float,default=.6)
    a.add_argument("--threshold",type=int,default=12)
    a.add_argument("--tau",type=float,default=.4)
    a.add_argument("--reach",type=float,default=.115)
    a.add_argument("--first-steps",type=int,default=14)
    a.add_argument("--design-steps",type=int,default=20)
    a.add_argument("--fixed-steps",type=int,default=24)
    o=a.parse_args()
    if not (0<o.decay<=3 and 0<=o.threshold<=120 and .113<=o.reach<=.115 and 0<=o.tau<=1):
        raise ValueError("Unregistered physical input range")
    source=torus.inc.IncomingCuts(o.manifest,o.data)
    if source.original.payload_sha!=DONOR:raise ValueError("The full R358 gentle donor changed")
    o.out.mkdir(parents=True,exist_ok=False)
    donor=source.at(TRUE_CUT,0)
    shape=np.array([-.14,.02]) if o.kind=="pairs" else np.array([o.tau])
    old_base=torus.ReturnPorts(donor,R0,H0,H1,FRACTION,"wide",
                        shape if o.kind=="pairs" else None,shape[0] if o.kind=="turning" else None)
    cache={}
    port=Modal(donor,o,shape,cache)
    tf,mid,uf=torus.grid(139,631,port,True)
    old=torus.physical_observation(old_base,tf,mid,uf)
    corrected=torus.physical_observation(port,tf,mid,uf)
    if o.kind=="pairs" and (abs(old["gram"]-.07514154725345024)>3e-8 or abs(old["k"]-9.66490987280232)>3e-5):
        raise ArithmeticError(("Cannot reproduce original physical full-grid parent",old))
    if max(corrected["geometry_violations"].values())>0:
        raise ArithmeticError(("The actual high-frequency redesign does not meet the geometric gates",corrected))
    emit("actual_toroidal_compensated_inlet",source=donor.payload_sha,manifest=donor.manifest_sha,
         data=torus.inc.core.arc.hashfile(o.data),case=o.kind,shape=shape.tolist(),threshold=o.threshold,
         decay=o.decay,length=port.length,untreated=old,corrected=corrected,
         positive_orientation_coordinates="U cross V",true_sixjets=torus.seam(port,uf),
         differentiated_position=torus.position_derivative_check(port))
    # The coarse canonical programs above include the whole 631-angle tensor.
    # Release those transient field arrays before the sparse normal equations.
    cache.clear()
    common=common_grid(port)
    tiny,base,fine=(12,12),(24,18),(48,27)
    x=np.zeros((tiny[0]-1)*(3*tiny[1]+2))
    trial=Stage(o,donor,tiny,o.out/"dynamic-12",common,cache)
    x,shape,row=trial.run(x,shape,o.first_steps)
    x,conversion=nested.embed(x,tiny,base,port.length)
    emit("exact_embedded_variable_design",parent=row["field"],conversion=conversion)
    trial=Stage(o,donor,base,o.out/"dynamic-24",common,cache)
    x,shape,row=trial.run(x,shape,o.design_steps)
    frozen=Frozen(Modal(donor,o,shape,cache),base,x,row["field"],o.out)
    emit("immutable_complete_toroidal_target",metric_id=frozen.identity,definition=frozen.info,
         archive=frozen.packet["sha"],selected_design=row["field"],actual_common_target=design.arrsha(frozen(common[0])))
    S0=Stage(o,donor,base,o.out/"fixed-24",common,cache,frozen)
    x0,p0,r0=S0.run(x.copy(),shape.copy(),o.fixed_steps)
    x1,conversion=nested.embed(x0,base,fine,port.length)
    emit("exact_embedded_fixed_24_to_48",metric_id=frozen.identity,parent=r0["field"],conversion=conversion)
    S1=Stage(o,donor,fine,o.out/"fixed-48",common,cache,frozen)
    x1,p1,r1=S1.run(x1,p0.copy(),o.fixed_steps)
    P0,P1=Modal(donor,o,p0,cache),Modal(donor,o,p1,cache)
    compare={}
    for name,t,u in (("parent_grid",S0.t,S0.u),("child_grid",S1.t,S1.u),("common",*common),
                     ("independent_full_circle",tf,uf)):
        # The archive records all real evaluations even when the last, unseen
        # grid disqualifies the pair as a genuine sampled same-target successor.
        compare[name]=[fixed_observer(p,sp,y,t,u,frozen,o.reach)
                          for p,sp,y in ((P0,base,x0),(P1,fine,x1))]
    joins=[actual_seams(p,y,sp,uf) for p,sp,y in ((P0,base,x0),(P1,fine,x1))]
    good=all(b["gram"]<a0["gram"] and max(a0["monitor_violation"],b["monitor_violation"])==0
             for a0,b in compare.values())
    result=dict(kind=o.kind,metric_id=frozen.identity,metric_archive=frozen.packet["sha"],
                donor=donor.payload_sha,steps=[r0["step"],r1["step"]],parents=[r0["field"],r1["field"]],
                coefficients=[r0["coefficient"],r1["coefficient"]],shapes=[p0.tolist(),p1.tolist()],
                same_target_strict_descent_on_all_four_grids=good,
                endpoint_sixjet_errors=joins,comparison=compare)
    receipt=o.out/"physical-toroidal-solve.json"
    receipt.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    emit("physical_toroidal_same_target_comparison",receipt=torus.inc.core.arc.hashfile(receipt),**result)
    if not good:raise ArithmeticError("The independently observed full physical successor did not pass every descent and geometry gate")


if __name__=="__main__":
    main()
