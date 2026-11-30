"""Certify an angular material chart on a complete, separately certified physical crown."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
import math
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from mpmath import iv


def load(name):
    path=Path(__file__).with_name(name+".py")
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    return mod


c=load("3f95_r262_ascending_child_directed")
corr=load("3f95_r262_ascending_centered_gram")
maps=load("3f95_r262_ascending_chart_directed")
F,I,base=c.F,c.I,c.base


def centered(w,m,ref,t0,t1,ds,du):
    # The chart changes the meaning of material angular position. Differentiate
    # these residuals as functions of the ORIGINAL s,u rectangle, where both
    # Vs and Uu are available as well as the distinct original derivatives Us,Vu.
    V,U,Vs,Us,Vu,Uu=(w[k] for k in ((1,0),(0,1),(2,0),(1,1),"angular_V",(0,2)))
    V0,U0=m[1,0],m[0,1]
    vb,ub,ab,bb=(ref[k] for k in ((1,0),(0,1),(2,0),(1,1)))
    def twice(d):return F.mul(F.pt(2.),d)
    def mean(d):return F.div(corr.directed_sum(F,d),F.pt(181.))
    de=twice(mean(I.dot(vb,ab)));dg=twice(mean(I.dot(ub,bb)))
    zero=(F.sub(I.normsq(V0),t0[0]),I.dot(V0,U0),F.sub(I.normsq(U0),t0[1]))
    radial=(F.sub(twice(I.dot(V,Vs)),de),F.add(I.dot(Vs,U),I.dot(V,Us)),F.sub(twice(I.dot(U,Us)),dg))
    angular=(twice(I.dot(V,Vu)),F.add(I.dot(Vu,U),I.dot(V,Uu)),twice(I.dot(U,Uu)))
    residual=[base.grow(z,F.hi(F.hi(ds*base.mag(a))+F.hi(du*base.mag(b)))) for z,a,b in zip(zero,radial,angular)]
    e,g=t1;x=F.div(residual[0],e);y=F.div(residual[1],I.iroot(F.mul(e,g)));z=F.div(residual[2],g)
    trace=F.mul(F.pt(.5),F.add(x,z));diff=F.mul(F.pt(.5),F.sub(x,z))
    ray=F.hi(base.mag(trace)+I.iroot(F.add(I.square(diff),I.square(y)))[1])
    row=F.hi(np.maximum(base.mag(x),base.mag(z))+base.mag(y))
    return float(np.max(np.minimum(row,ray)))


def circumference_floor(center,cell,target,nu):
    """Enclose the true mean speed and its induced lower bound for all angular re-markings."""
    U=center[0,1];Ubox=cell[0,1];Uu=cell[0,2]
    v=I.iroot(I.normsq(U));vbox=I.iroot(I.normsq(Ubox))
    if np.min(vbox[0])<=0:raise ArithmeticError("Unresolved angular speed in circumference quadrature")
    dv=F.div(I.dot(Ubox,Uu),vbox)
    # At symmetric offsets around the center, the linear part has zero mean.
    # If dv remains in [a,b], |mean(v)-v(mid)| <= h*(b-a)/4,
    # where h is the angular halfwidth. All sums use outward rounding.
    half=F.ivbox(iv.pi/(6*nu))[1]
    width=F.hi(dv[1]-dv[0])
    error=F.hi(F.hi(half*width)*.25)
    mean=F.div(corr.directed_sum(F,base.grow(v,error)),F.pt(float(nu)))
    residual=F.sub(F.div(I.square(mean),target[1]),F.pt(1.))
    lb=float(max(0.,float(residual[0]),float(-residual[1])))
    return lb,[float(v) for v in mean],float(np.max(error))


def main(o):
    print(json.dumps(dict(stage="nonzero_true_angular_chart_fixture",**maps.fixture(c))),flush=True)
    if F.sha(o.physical_receipt)!=o.receipt_sha:raise ValueError("Different literal physical proof")
    prior=json.loads(o.physical_receipt.read_bytes())
    if (prior["source"]!=F.sha(Path(c.__file__)) or prior["kernel"]!=F.sha(Path(base.__file__))
        or prior["summary"]["failed"]!=0 or prior["summary"]["geometry_failed"]!=0
        or not prior["strict_against_actual_nested_parent"] or prior["field"]!=F.sha(o.field)
        or prior["frame"]!=F.sha(o.frame) or prior["reference_frame"]!=F.sha(o.reference_frame)):
        raise ValueError("The matching complete physical shape proof is missing")
    nu=prior["halfsector_angular"]
    if nu<512 or nu&(nu-1) or not 6<=o.max_depth<=16:raise ValueError("Wrong closure resolution")
    x,shape,coef,target,_=c.field_data(o.field)
    native,_,span=base.coefficients(o.manifest)
    if span!=prior["source_span"] or span!=344 or coef!=prior["coefficient"] or target!=prior["observer_target"]:
        raise ValueError("Changed physical native cut or fixed target")
    spl,auth=c.complete_spline_tables(o.field,x,shape,o.base)
    if json.loads(json.dumps(auth))!=prior["additive_position"]:raise ValueError("Changed exact additive physical field")
    chart=maps.Chart(c,o.chart,o.chart_sha,prior["field"],coef,F.sha(o.base),target,nu)
    cm=c.true_frame(o.frame,nu,True);wf=c.true_frame(o.frame,nu)
    right=base.crown();df=F.DirectedDFT(2*nu);phase=df.phase(962,1,2*nu)
    raw=c.exact_radial_tables(native);start=shape[0].bit_length()-1;segments=c.subcells(raw,start)
    lo,hi=native;rs=np.zeros((3,3,961,2))
    for ax in range(3):
        fac=np.full(961,-2. if ax==1 else 2.);fac[0]=0. if ax==1 else 1.
        rs[:,ax,:,0],rs[:,ax,:,1]=F.mul((lo[:,::3,ax,int(ax==1)],hi[:,::3,ax,int(ax==1)]),F.pt(fac))
    k=SimpleNamespace(F=F,I=I,true_frame=c.true_frame,base=base)
    ref=corr.exact_references(k,c.bpair(rs),o.reference_frame);ids=np.arange(181)
    probes={Q(.5),*[Q.from_float(float.fromhex(z["t_hex"])) for z in prior["nested_parent"]["directed_point_witnesses"]]}
    probes.update(map(Q,o.parent_probe_t))
    lower=0.;floor=0.;floor_site=None;ring=0.;ring_site=None;ring_width=0.
    for t in sorted(probes):
        if not 0<=t<=1:raise ValueError("A parent material point is outside the domain")
        i=min(int(t*shape[0]),shape[0]-1)
        p=c.physical(c.evaluate_control(raw,t),c.evaluate_control(spl[i],t*shape[0]-i),right,cm,df,phase,nu,t,Q(0),True)
        gt=base.metric_boxes(base.physical(ref,right,t,Q(0)),ids,t,Q(0))
        lower=max(lower,c.relative(p,gt,lower=True))
        if o.measure_circumference:
            box=c.physical(c.evaluate_control(raw,t),c.evaluate_control(spl[i],t*shape[0]-i),right,wf,df,phase,nu,t,Q(0))
            radius,mean,err=circumference_floor(p,box,gt,nu)
            ring_width=max(ring_width,err)
            if radius>ring:ring,ring_site=radius,dict(t_hex=float(t).hex(),mean_speed=mean)
        V,U=p[1,0],p[0,1]
        # For every positive angular chart, I_ss-I_sv^2/I_vv equals exactly
        # the native |V x U|^2/|U|^2. A relative Gram bound encloses this
        # Schur complement between (1-eps)e and (1+eps)e.
        z=F.sub(F.div(I.normsq(I.cross(V,U)),F.mul(I.normsq(U),gt[0])),F.pt(1.))
        abs_lo=np.maximum(0.,np.maximum(z[0],-z[1]))
        index=int(np.argmax(abs_lo))
        if abs_lo[index]>floor:floor=float(abs_lo[index]);floor_site=[float(t).hex(),index]
    print(json.dumps(dict(stage="directed_all_angular_maps_schur_floor",physical=prior["field"],base=F.sha(o.base),
                          target=target,lower=floor,site=floor_site,parent_point_lower=lower)),flush=True)
    if o.measure_circumference:
        print(json.dumps(dict(stage="directed_all_angular_maps_circumference_floor",physical=prior["field"],
                              target=target,lower=ring,site=ring_site,largest_cell_mean_error=ring_width,
                              sampled_latitude_count=len(probes),angular_cells=nu)),flush=True)
    if o.points_only:
        result=dict(stage="angular_chart_points_only",physical=prior["field"],base=F.sha(o.base),target=target,
                    physical_proof=o.receipt_sha,chart=chart.identity,parent_point_lower=lower,
                    all_angular_charts_floor=floor,site=floor_site,source=F.sha(Path(__file__)))
        o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
        print(json.dumps(dict(**result,receipt=F.sha(o.out))),flush=True);return
    goal=math.nextafter(lower,-math.inf);du=F.ivbox(iv.pi/(6*nu))[1]
    if not 0<goal<.1:raise ArithmeticError("Missing physical parent witness")
    stats=dict(leaves=0,boxes=0,failed=0,upper=0.,max_depth=0)
    first=[]
    def visit(j,d,a,b):
        t=Q(j,1<<d);h=Q(1,1<<d)
        p=c.physical(a,b,right,wf,df,phase,nu,t,h)
        wrapped=chart.transform(p,t,h);orig_ref=base.physical(ref,right,t,h)
        gt=base.metric_boxes(orig_ref,ids,t,h)
        upper=c.relative(wrapped,gt)
        if upper>=goal and t*c.L>=Q(".0002") and (1-t-h)*c.L>=Q(".0002"):
            mid=t+h/2
            pt=c.physical(c.evaluate_control(a,Q(1,2)),c.evaluate_control(b,Q(1,2)),right,cm,df,phase,nu,mid,Q(0),True)
            m=chart.transform(pt,mid,Q(0),True)
            g0=base.metric_boxes(base.physical(ref,right,mid,Q(0)),ids,mid,Q(0))
            upper=min(upper,centered(wrapped,m,orig_ref,g0,gt,base.box(c.L*h/2)[1],du))
        if upper<goal or d==o.max_depth:
            stats["leaves"]+=1;stats["boxes"]+=nu;stats["max_depth"]=max(stats["max_depth"],d)
            stats["upper"]=max(stats["upper"],upper);stats["failed"]+=int(upper>=goal)
            if upper>=goal and len(first)<12:first.append([j,d,upper])
            return
        aa,ab=c.split(a);ba,bb=c.split(b)
        visit(2*j,d+1,aa,ba);visit(2*j+1,d+1,ab,bb)
    for j,(a,b) in enumerate(zip(segments,spl,strict=True)):
        visit(j,start,a,b)
        print(json.dumps(dict(stage="true_ascending_chart_segment",root=j,**stats)),flush=True)
    result=dict(chart=chart.identity,physical_proof=o.receipt_sha,physical=prior["field"],base=F.sha(o.base),
                target=target,frame=F.sha(o.frame),reference=F.sha(o.reference_frame),native_manifest=F.sha(o.manifest),
                source=F.sha(Path(__file__)),chart_kernel=F.sha(Path(maps.__file__)),physical_kernel=F.sha(Path(c.__file__)),
                old_directed_lower=lower,all_angular_charts_schur_floor=floor,floor_site=floor_site,
                geometry_by_global_identity_of_image=True,summary=stats,first_failed=first,
                strict=bool(not stats["failed"] and stats["upper"]<lower))
    o.out.write_text(json.dumps(result,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="complete_ascending_angular_chart",**result,receipt=F.sha(o.out))),flush=True)
    if not result["strict"]:raise ArithmeticError("Angular re-marking did not pay a strict complete reduction")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("manifest","field","base","chart","physical-receipt","frame","reference-frame","out"):
        p.add_argument("--"+name,type=Path,required=True)
    p.add_argument("--chart-sha",required=True);p.add_argument("--receipt-sha",required=True)
    p.add_argument("--max-depth",type=int,default=14);p.add_argument("--parent-probe-t",type=float,action="append",default=[])
    p.add_argument("--measure-circumference",action="store_true")
    p.add_argument("--points-only",action="store_true");main(p.parse_args())
