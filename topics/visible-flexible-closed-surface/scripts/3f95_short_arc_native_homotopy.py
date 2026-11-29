"""Continue a real native R21 segment from its original low-error field to the full gentle inlet.

The zero-control field at continuation parameter zero is the actual original
six-jet segment on every point of its domain. The original native segment
remains as an exact zero-two-jet interior term at the final parameter. Only
the final parameter is a complete input with the chosen moving shoulders.
"""
import argparse
import copy
import importlib.util
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
HERE=Path(__file__).resolve().parent
DEFINITION="original-R21-whole-native-segment-plus-exact-two-ended-Hermite-inlet-v1"


def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


inc=module("3f95_short_arc_incoming_cut")
receiver=module("3f95_short_r349_common_receiver")
core=inc.core
design,proj,arc,metric=core.design,core.proj,core.arc,core.metric
KEYS=core.arc.api.KEYS


class NativeSegment:
    def __init__(self,goal,d):
        self.goal,self.d=goal,d
        end,scale,height,L=d
        self.begin=end-L/scale
        if not 0<self.begin<end<float(goal.raw.src.metric.total):
            raise ValueError("The exact initial segment must lie on the genuine native R21 prefix")
        if end>=float(goal.raw.src.common_start/goal.raw.src.metric.lam) and not hasattr(goal.raw.src,"common_cut_target"):
            raise ValueError("The real endpoint reconstruction is required on the corrected R21 suffix")
        self.raw=copy.copy(goal.raw);self.raw.scale,self.raw.height=scale,height
        self.tables={}

    def at(self,sigma):
        return Ports(self,float(sigma))

    def slices(self,t,u):
        key=(t.tobytes(),u.tobytes())
        if key not in self.tables:
            end,scale,height,L=self.d
            # In the native prefix tau = begin + physical_bridge_s/scale.
            # Raw.point returns derivatives already expressed in this scaled
            # physical s, including the actual fixed negative registration.
            vals=[self.raw.point(self.begin+(end-self.begin)*tt,u) for tt in t]
            complete=np.stack(vals,axis=0)
            A=self.goal.right(self.begin,scale,height,u)
            R=self.goal.right(end,scale,height,u)
            goal=self.goal.left_field(t,u,L)
            start={};change={}
            for i,(a,b) in enumerate(KEYS):
                P=design.base.upper.polynomials(t,a)*np.tile(L**np.arange(3),2)/L**a
                old=np.einsum("tk,kuc->tuc",P[:,:3],A[:,b],optimize=True)
                right=np.einsum("tk,kuc->tuc",P[:,3:],R[:,b],optimize=True)
                # The generic Field adds the right Hermite jet back afterward.
                start[a,b]=complete[:,i]-right
                change[a,b]=goal[a,b]-old
            self.tables[key]=start,change
        return self.tables[key]


class Ports:
    def __init__(self,family,sigma):
        self.family,self.sigma,self.goal=family,sigma,family.goal

    def __getattr__(self,name):
        return getattr(self.goal,name)

    def left(self,u):
        _,l,h,_=self.family.d
        old=self.goal.right(self.family.begin,l,h,u)
        return old+self.sigma*(self.goal.left(u)-old)

    def native_bubble_xssu(self,t,u):
        """Exact additional X_ssu of the native segment at the final homotopy state."""
        if self.sigma!=1.:raise ValueError("Only the completed physical inlet uses the frozen metric oracle")
        end,scale,height,L=self.family.d
        tau=self.family.begin+(end-self.family.begin)*np.asarray(t)
        native=[]
        for zz in tau:
            z=copy.copy(self.family.raw);z.s0=float(zz)
            native.append(z.native_entrance(u)[2,1])
        M=design.base.upper.polynomials(t,2)*np.tile(L**np.arange(3),2)/L**2
        edge=np.concatenate((self.goal.right(self.family.begin,scale,height,u)[:,1],
                             self.goal.right(end,scale,height,u)[:,1]),axis=0)
        return np.asarray(native)-np.einsum("tk,kuc->tuc",M,edge,optimize=True)

    def left_field(self,t,u,L):
        if L!=self.family.d[3]:raise ValueError("Different physical native segment length")
        start,change=self.family.slices(t,u)
        return {key:start[key]+self.sigma*change[key] for key in KEYS}


def source_check(family):
    p=family.at(0.)
    d=family.d;t=np.r_[0.,.137,.259,.45,.681,.813,.977,1.]
    u=np.unique(np.r_[np.linspace(0,np.pi/3,73),p.u0,p.u0+p.w])
    m=design.Field(p,d,t,u,8,6)
    original=np.stack([family.raw.point(family.begin+(d[0]-family.begin)*q,u) for q in t])
    errs=[float(np.max(np.linalg.norm(val.reshape(*m.shape,3)-original[:,j],axis=-1)))
          for j,val in enumerate(m.jets(np.zeros(m.nn),KEYS))]
    tau=family.begin+(d[0]-family.begin)*t
    f=np.asarray(p.raw.src.metric.profile(np.asarray(tau,dtype=np.longdouble))[0],float)*d[1]
    target=np.stack((np.ones_like(f),f*f),axis=1)
    obs=design.observe(m,np.zeros(m.nn),target,dict(L=d[3]))
    if max(errs)>3e-11 or obs["gram"]>3e-8:
        raise ArithmeticError(("The true initial native six jets or its original fixed metric was lost",errs,obs))
    return dict(initial_six=errs,original_relative=obs["gram"],original_K=obs["k"],original_support=obs["support"])


def nested_move(x,old,new,length):
    if new[0]==2*old[0]:
        return module("3f95_short_arc_nested_level").embed(x,old,new,length)
    if new[0]!=old[0] or new[1]<old[1]:
        raise ValueError("A nested native level must retain every original control")
    old_columns=3*old[1]+2
    fine=np.zeros((new[0]-1,3*new[1]+2))
    fine[:,:old_columns]=x.reshape(old[0]-1,old_columns)
    return fine.ravel(),dict(old=old,new=new,exact_angular_zero_extension=True)


def future_common(port):
    tc,uc=proj.common_grid(port)
    future_t=[tc]
    future_u=[uc]
    # The 96-stage training grid revealed a curvature peak hidden by the
    # old common observer. Include this exact Cartesian sampling product.
    spans,modes=96,30
    future_t.extend([(np.arange(3*spans+3)+.5)/(3*spans+3),np.arange(spans+1)/spans])
    angles=max(65,3*modes+5)
    future_u.append((np.arange(angles)+.271)*np.pi/(3*angles))
    return np.unique(np.concatenate(future_t)),np.unique(np.concatenate(future_u))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for a in ("manifest","data","early","cap-box","out"):
        p.add_argument("--"+a,type=Path,required=True)
    p.add_argument("--placement",type=Path,help="Use the four actual physical scalars from another saved design")
    p.add_argument("--physical",default="1.839999999295373,.9850000000039766,-.224999802504892,.37")
    p.add_argument("--incoming-cut",type=float)
    p.add_argument("--nested-design",action="store_true",help="Preserve exact knot nesting and include future frozen geometry sites before selection")
    p.add_argument("--rotation",type=int,choices=(0,1),default=1)
    p.add_argument("--endpoint-cache",type=Path);p.add_argument("--endpoint-report",type=Path)
    p.add_argument("--parent-cache",type=Path);p.add_argument("--parent-report",type=Path)
    p.add_argument("--homotopy-steps",type=int,default=14);p.add_argument("--design-steps",type=int,default=28)
    p.add_argument("--fixed-steps",type=int,default=30);p.add_argument("--peak-steps",type=int,default=18)
    p.add_argument("--top",type=int,default=3)
    o=p.parse_args()
    if min(o.homotopy_steps,o.design_steps,o.fixed_steps,o.top)<1 or o.peak_steps<0:
        raise ValueError("Positive physical solve limits required")
    if bool(o.endpoint_cache)!=bool(o.endpoint_report):raise ValueError("Both corrected-native source inputs are required")
    d=tuple(map(float,o.physical.split(",")));phase=o.rotation
    if o.placement:
        with np.load(o.placement,allow_pickle=False) as z:
            d=tuple(map(float,z["physical"]));phase=int(z["rotation"])
    if len(d)!=4 or d[3]<=0:raise ValueError("Four genuine physical coordinates required")
    bx,cap=receiver.cap_budget(o.cap_box,o.early)
    bounds=bx["cut_by_restriction"] if o.endpoint_cache else bx["cut_interval"]
    if (not bounds[0]<=d[0]<=bounds[1] or not bx["lambda"][0]<=d[1]<=bx["lambda"][1]
            or not bx["height"][0]<=d[2]<=bx["height"][1]):
        raise ValueError("Receiving cap lies outside the paid complete geometry box")
    cap=dict(cap,L=d[3])
    sol=inc.IncomingCuts(o.manifest,o.data)
    if o.endpoint_cache:receiver.install(sol.original,o.data,o.endpoint_report,o.endpoint_cache,o.parent_cache,o.parent_report)
    cut=sol.end if o.incoming_cut is None else o.incoming_cut
    goal=sol.at(cut,phase);fam=NativeSegment(goal,d)
    o.out.mkdir(parents=True,exist_ok=False)
    check=source_check(fam)
    proj.D=d
    common=future_common(goal) if o.nested_design else proj.common_grid(goal)
    original_id=proj.metric_id
    def mid(p,sp,x,mode):
        return proj.identity(dict(predecessor=original_id(p,sp,x,mode),definition=DEFINITION,
          source=arc.hashfile(Path(__file__)),germ_source=arc.hashfile(HERE/"3f95_short_r349_c2_metric.py"),
          phase=phase,physical=d,incoming=cut,native_start=fam.begin,progress=p.sigma,
          native_profile=arc.hashfile(o.data),endpoint=arc.hashfile(o.endpoint_cache) if o.endpoint_cache else None))
    proj.metric_id=mid
    proj.emit("native_continuation_initial",actual_donor=goal.payload_sha,physical=d,incoming=cut,
       receiver_start=fam.begin,source_definition=DEFINITION,cap_certificate=arc.hashfile(o.cap_box),**check)
    n=0;step=8;sp=(24,12) if o.nested_design else (20,12)
    x=np.zeros((sp[0]-1)*(3*sp[1]+2))
    while n<64:
        k=min(64,n+step);sigma=k/64
        ports=fam.at(sigma)
        stage=proj.Stage(ports,cap,sp,o.out/("continuation-%02d-from-%02d"%(k,n)),common,None)
        try:y,row=stage.run(x,o.homotopy_steps,o.top)
        except ArithmeticError as err:
            if "No genuinely feasible observed field" not in str(err):raise
            if step==1:raise
            step=max(1,step//2)
            proj.emit("native_continuation_shorter",last=n/64,proposed=sigma,new_step=step/64)
            continue
        n=k;x=y
        proj.emit("native_continuation_accepted",progress=sigma,selected=row)
        if step<8 and row["common"]["gram"]<.01:step=min(8,2*step)
    ports=fam.at(1.)
    design_values=[(sp,x.copy())]
    for new in (((48,18),(48,22)) if o.nested_design else ((32,18),(48,22))):
        if o.nested_design:
            warm,info=nested_move(x,sp,new,d[3])
            proj.emit("native_exact_embedding",**info)
        else:
            warm=design.transfer(x,sp,new)
        label="true-design-%d-m%d"%new if o.nested_design else "true-design-%d"%new[0]
        stage=proj.Stage(ports,cap,new,o.out/label,common,None)
        x,row=stage.run(warm,o.design_steps,o.top);sp=new
        design_values.append((sp,x.copy()))
    design.target_frozen=lambda *a:metric.target(design,*a)
    if o.nested_design:
        # Before choosing the single fixed g, compare the explicit C2-germ
        # target that each feasible real candidate would actually freeze.
        tested=[]
        for space,value in design_values:
            field=design.Field(ports,d,*common,*space)
            trial_g=design.target_frozen(ports,d,common[0],space,value)
            trial=design.observe(field,value,trial_g,cap)
            proj.emit("genuine_native_germ_candidate",space=space,common=proj.compact(trial),
                      coefficient=design.arrsha(value),metric=design.arrsha(trial_g))
            if proj.geo.sample_feasible(trial):tested.append((trial["gram"],space,value))
        if not tested:raise ArithmeticError("No genuine full-common native germ candidate")
        _,sp,x=min(tested,key=lambda v:v[0])
    frozen=(sp,x.copy())
    target=proj.metric_id(ports,*frozen,"frozen")
    g=design.target_frozen(ports,d,common[0],*frozen)
    saved=design.save_field(o.out,"native-continuation-fixed",x=x,space=sp,physical=d,incoming=cut,rotation=phase,
       donor=goal.payload_sha,target_sha=target,t=common[0],g=g,representation=DEFINITION,
       native_start=fam.begin,source_sha=arc.hashfile(Path(__file__)),
       incoming_source=arc.hashfile(HERE/"3f95_short_arc_incoming_cut.py"),cap_certificate=arc.hashfile(o.cap_box),
       receiver_endpoint_sha=arc.hashfile(o.endpoint_cache) if o.endpoint_cache else "",
       receiver_endpoint_report_sha=arc.hashfile(o.endpoint_report) if o.endpoint_report else "")
    proj.emit("native_continuation_real_freeze",target=target,packet=saved["sha"],physical=d,incoming=cut,
              common_metric=design.arrsha(g),two_jets=proj.seam(ports,sp,x,common[1]))
    predecessor=None
    predecessor_state=None
    for new in ((48,22),(96,30)):
        if o.nested_design:
            warm,info=nested_move(x,sp,new,d[3]);proj.emit("native_exact_embedding",**info)
        else:
            warm=x if sp==new else design.transfer(x,sp,new)
        stage=proj.Stage(ports,cap,new,o.out/("fixed-%d"%new[0]),common,frozen)
        x,row=stage.run(warm,o.fixed_steps,o.top);sp=new
        if row["target_sha"]!=target or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("A physical successor changed the frozen native-segment metric")
        peak=max(row["training"]["gram"],row["common"]["gram"])
        if o.nested_design and new==(96,30) and not peak<predecessor:
            proj.emit("native_finer_stage_without_gain",target=target,predecessor=predecessor,actual_finer=peak)
        proj.emit("native_continuation_fixed",target=target,selected=row,two_jets=proj.seam(ports,sp,x,common[1]))
        if new==(48,22):
            predecessor=peak
            if o.nested_design:
                predecessor_state=(sp,x.copy(),row,stage.train.t.copy(),stage.train.u.copy(),stage.fixed[0].copy())
    if o.peak_steps:
        mm=module("3f95_short_arc_frozen_spectral")
        stage=proj.Stage(ports,cap,sp,o.out/"same-g-spectrum-96",common,frozen)
        y,row=mm.refine(proj,stage,x,o.peak_steps,o.top)
        if row["target_sha"]!=target or row["common_target_sha"]!=design.arrsha(g):
            raise ArithmeticError("The native segment spectral step changed its frozen target")
        proj.emit("native_continuation_spectrum",target=target,selected=row,two_jets=proj.seam(ports,sp,y,common[1]))
    if o.nested_design:
        coarse_space,coarse_x,coarse_row,coarse_t,coarse_u,coarse_g=predecessor_state
        final_x=y if o.peak_steps else x
        coarse_at_fine=design.Field(ports,d,stage.train.t,stage.train.u,*coarse_space)
        coarse_cross=design.observe(coarse_at_fine,coarse_x,stage.fixed[0],cap)
        del coarse_at_fine
        fine_at_coarse=design.Field(ports,d,coarse_t,coarse_u,*sp)
        fine_cross=design.observe(fine_at_coarse,final_x,coarse_g,cap)
        del fine_at_coarse
        old_peak=max(coarse_row["common"]["gram"],coarse_row["training"]["gram"],coarse_cross["gram"])
        new_peak=max(row["common"]["gram"],row["training"]["gram"],fine_cross["gram"])
        valid=(bool(coarse_row["feasible"]) and bool(row["feasible"])
               and proj.geo.sample_feasible(coarse_cross) and proj.geo.sample_feasible(fine_cross))
        improved=(new_peak<old_peak and row["common"]["gram"]<coarse_row["common"]["gram"])
        proj.emit("native_same_sites_refinement",target=target,old_coefficient=design.arrsha(coarse_x),
                  new_coefficient=design.arrsha(final_x),old_grid=coarse_row["training_grid"],
                  new_grid=row["training_grid"],common_grid=row["common_grid"],
                  old_at_new=proj.compact(coarse_cross),new_at_old=proj.compact(fine_cross),
                  old_three_grid_peak=old_peak,new_three_grid_peak=new_peak,
                  common_old=coarse_row["common"]["gram"],common_new=row["common"]["gram"],
                  all_sample_geometry_passed=bool(valid),both_comparisons_improved=bool(improved))
        if not valid or not improved:
            raise ArithmeticError("The actual finer native stage did not improve a feasible frozen predecessor on the same sites")


if __name__=="__main__":
    main()
