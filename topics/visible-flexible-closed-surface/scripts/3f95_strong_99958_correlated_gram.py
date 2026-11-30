"""Enclose the full canonical Gram with its actual two-coordinate material composition."""
import argparse
import copy
from fractions import Fraction as Q
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import subprocess
import resource
import time

for key in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from mpmath import iv

ROOT=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("true_raw_jets",ROOT/"3f95_strong_99958_correlated_jets.py")
raw=importlib.util.module_from_spec(sp)
sp.loader.exec_module(raw)
I=raw.I
M=raw.M
I2=I.pt(2.)
NEST_BOUNDS=None
iv.dps=45


def affine(a,v,b,w):
    return [I.add(I.mult(a,x),I.mult(b,y)) for x,y in zip(v,w)]


def jacobian(clock):
    a,b=clock[1,0]
    c,d=clock[0,1]
    return (I.add(I.pt(1.),a),b),(c,I.add(I.pt(1.),d))


def pulled(jets,clock,second):
    v,u=jets[1,0],jets[0,1]
    (a,b),(c,d)=jacobian(clock)
    V=affine(a,v,b,u)
    U=affine(c,v,d,u)
    if not second:
        return V,U
    A,B,D=jets[2,0],jets[1,1],jets[0,2]
    H=[]
    for (p,q),(r,z),key in (((a,b),(a,b),(2,0)),((a,b),(c,d),(1,1)),((c,d),(c,d),(0,2))):
        cr=I.add(I.mult(p,z),I.mult(q,r))
        pure=affine(I.mult(p,r),A,I.mult(q,z),D)
        extra=affine(clock[key][0],v,clock[key][1],u)
        H.append([I.add(x,I.add(y,I.mult(cr,t))) for x,y,t in zip(pure,extra,B)])
    return V,U,*H


def metric(V,U):
    return I.normsq(V),I.dot(V,U),I.normsq(U)


def normalized_spectral(vals,e,g):
    q,f,p=I.div(vals[0],e),I.div(vals[1],I.iroot(I.mult(e,g))),I.div(vals[2],g)
    mid=I.mult(I.add(q,p),I.pt(.5))
    dif=I.mult(I.sub(q,p),I.pt(.5))
    rad=I.iroot(I.add(I.square(dif),I.square(f)))
    md=I.iroot(I.square(mid))
    return I.add(md,rad)


def repair(jets):
    def padding(k):
        return 2e-12 if NEST_BOUNDS is None else I.hi(2e-12+NEST_BOUNDS[f"{k[0]},{k[1]}"])
    return {k:[raw.angular.widen(x,padding(k)) for x in v] for k,v in jets.items()}


def exact_point_lower(physical,target,t):
    jets=repair(physical.jets(t,t,0.,((1,0),(0,1))))
    V,U=jets[1,0],jets[0,1]
    E,F,G=metric(V,U)
    e,g,_,_,_=target.interval(t,t)
    vals=I.sub(E,e),F,I.sub(G,g)
    lam=normalized_spectral(vals,e,g)[0]
    idx=int(np.argmax(lam))
    return float(lam[idx]),idx


def bounds(physical,target,chart,t0,t1,halfangle,moments=None,phase=None):
    L=physical.L
    tm=(t0+t1)/2
    ds=M.qbox(Q(L)*(t1-t0)/2)[1]
    center_chart=chart.jets(tm,tm,0.)
    entire_chart=chart.jets(t0,t1,halfangle)
    h0,h1=entire_chart[0,0]
    lo_t=I.lo(M.qbox(t0)[0]+I.lo(float(np.min(h0[0]))/L))
    hi_t=I.hi(M.qbox(t1)[1]+I.hi(float(np.max(h0[1]))/L))
    # The global positive-map check below and its exact identity boundary prove
    # that the transformed annular coordinates remain inside their closed domain.
    left=max(Q(0),min(tm,Q(float(lo_t))))
    right=min(Q(1),max(tm,Q(float(hi_t))))
    angle_width=I.hi(halfangle+raw.box_abs(h1))
    pm=physical.jets(tm,tm,0.,((1,0),(0,1)))
    pw=physical.jets(left,right,angle_width)
    # Mean-value transport from the uniform angular table to the real deformed
    # center (s+A,u+B). The offset retains both sign and component correlation.
    a,b=center_chart[0,0]
    for key,d1,d2 in (((1,0),(2,0),(1,1)),((0,1),(1,1),(0,2))):
        move=affine(a,pw[d1],b,pw[d2])
        pm[key]=[I.add(x,y) for x,y in zip(pm[key],move)]
    pm,pw=repair(pm),repair(pw)
    Vc,Uc=pulled(pm,center_chart,False)
    center=metric(Vc,Uc)
    V,U,A,B,D=pulled(pw,entire_chart,True)
    physical_box=metric(V,U)
    Es=I.mult(I2,I.dot(V,A))
    Fs=I.add(I.dot(A,U),I.dot(V,B))
    Gs=I.mult(I2,I.dot(U,B))
    Eu=I.mult(I2,I.dot(V,B))
    Fu=I.add(I.dot(B,U),I.dot(V,D))
    Gu=I.mult(I2,I.dot(U,D))
    e,g,ep,gp,edge=target.interval(t0,t1)
    em,gm,_,_,_=target.interval(tm,tm)
    values=[]
    means=[]
    for i,(sg,ug,ref,at,refp) in enumerate(zip((Es,Fs,Gs),(Eu,Fu,Gu),(e,I.pt(0.),g),(em,I.pt(0.),gm),(ep,I.pt(0.),gp))):
        whole=I.sub(physical_box[i],ref)
        if edge:
            spread=I.hi(I.hi(ds*raw.box_abs(sg))+I.hi(halfangle*raw.box_abs(ug)))
            taylor=I.sub(raw.angular.widen(center[i],spread),ref)
        else:
            slope=I.sub(sg,refp)
            spread=I.hi(I.hi(ds*raw.box_abs(slope))+I.hi(halfangle*raw.box_abs(ug)))
            taylor=raw.angular.widen(I.sub(center[i],at),spread)
        l,h=np.maximum(whole[0],taylor[0]),np.minimum(whole[1],taylor[1])
        if np.any(l>h):
            raise ArithmeticError("Direct and correlated canonical intervals disagree")
        values.append((l,h))
        if moments is not None:
            means.append(moments.average((l,h),I.sub(sg,refp),ug,I.sub(center[i],at),ds,halfangle,edge,I))
    spectral=normalized_spectral(values,e,g)
    true_mid=normalized_spectral((I.sub(center[0],em),center[1],I.sub(center[2],gm)),em,gm)
    packet=moments.densities(values,means,e,g,spectral[1],I) if moments is not None else None
    marked=phase.witness(center,I) if phase is not None else None
    return spectral[1],true_mid[0],packet,marked


def framefile(directory,n):
    path=directory/f"true-half-position-{n}.json"
    if not path.exists():
        subprocess.run(["node",str(ROOT/"3f95_r327_position_enclosure.cjs"),"--grid","half",
                        "--nodes",str(n),"--panels","8192","--out",str(path)],check=True)
    return path


def check_map(F,path,physical):
    with np.load(path,allow_pickle=False) as v,np.load(physical,allow_pickle=False) as p:
        if str(v["frozenSHA"])!=F.ids[2] or float(v["L"])!=F.L:
            raise ValueError("Wrong material chart")
        if (str(v["physicalSHA"])!=F.ids[5] and ("fixedMaterialChartSHA" not in p
                                                 or str(p["fixedMaterialChartSHA"])!=M.energy.canon.digest(path))):
            raise ValueError("Chart and actual finite position identities differ")
        return F.chart.diffeo(v["C"],int(v["spans"]),int(v["modes"]),float(v["cap"]),F.L)


def main(o):
    started=time.monotonic()
    direction_phase=None
    if o.phase_witness:
        sp=importlib.util.spec_from_file_location("strict_marked_phase_response",ROOT/"3f95_strong_99958_phase_pair.py")
        direction_phase=importlib.util.module_from_spec(sp)
        sp.loader.exec_module(direction_phase)
    phase_best=None
    moments=None
    if o.moments:
        sp=importlib.util.spec_from_file_location("correlated_cell_moments",ROOT/"3f95_strong_99958_correlated_moments.py")
        moments=importlib.util.module_from_spec(sp)
        sp.loader.exec_module(moments)
    accepted_moments=moments.Integral() if moments is not None else None
    sp=importlib.util.spec_from_file_location("physically_complete_group",ROOT/"3f95_strong_99958_full_group.py")
    full=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(full)
    full.install_gram(M)
    F,ids=M.energy.input_field(o)
    F.background_group=full.group(o.physical,o.background)
    F.ids=ids
    global NEST_BOUNDS
    sp=importlib.util.spec_from_file_location("exact_w192",ROOT/"3f95_strong_99958_exact_nesting.py")
    nesting=importlib.util.module_from_spec(sp)
    sp.loader.exec_module(nesting)
    NEST_BOUNDS=nesting.validate(o.physical,o.nest_parent,F.L)
    if F.L!=1.23 or F.frozen[0]!=F.L or min(F.seed[2],F.frozen[2],F.core[1],F.M)<0 or max(F.seed[2],F.frozen[2],F.core[1],F.M)>80:
        raise ValueError("The R330 repair and low modes require the registered bridge length and frequencies")
    with np.load(o.core,allow_pickle=False) as core:
        if str(core["seedSHA"])!=ids[3] or str(core["frozenSHA"])!=ids[2]:
            raise ValueError("The compact core belongs to another starting position or frozen metric")
    _,dc=F.ends.incoming_modes(80)
    incoming=hashlib.sha256(np.ascontiguousarray(dc).view(np.uint8)).hexdigest()
    disk=None
    old_sources=["acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd",
                 "648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65",
                 "fda33efc09ee618d99e9f6aecde3289344d720e0d015d1bb0288bbd50f9b7bb7",
                 "34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859"]
    expect=o.incoming_sha
    if expect is None and ids[:4]==old_sources:
        expect="d8930728430b9e3bef602662c28fb5cec1fef3e61edae5fccffde1f453971e19"
    if expect is not None and incoming!=expect:
        raise ValueError(("The literal compact entrance lift differs from the requested field",incoming,expect))
    if ids[1]!="648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65":
        sp=importlib.util.spec_from_file_location("current_production",ROOT/"3f95_strong_99958_adaptive_production.py")
        provider=importlib.util.module_from_spec(sp)
        sp.loader.exec_module(provider)
        provider.verify_disk(o.port)
        disk=M.energy.canon.digest(o.port.parent/"r332-r330-candidate-proof.json")
    o.work.mkdir(parents=True,exist_ok=True)
    positive=check_map(F,o.chart,o.physical)
    if positive["squaredFrobeniusUpper"]>=1:
        raise ArithmeticError("Global closed annulus contraction not certified")
    cgfile=framefile(o.work,181)
    gg=raw.angular.AngularFrame(F,181,json.loads(cgfile.read_text()))
    additional=set(M.edges(F))
    with np.load(o.chart,allow_pickle=False) as c:
        cap=Q(float(c["cap"]))
        additional.update(cap*Q(v) for v in np.linspace(0,1,int(c["spans"])+1))
    target=raw.Target(raw.Physical(F,gg,additional,False))
    # Always retain the original h24 witness even when the selected threshold is
    # the smaller genuine point lower of a later physical/material predecessor.
    fine_remainder=NEST_BOUNDS
    NEST_BOUNDS=None
    coarse=copy.copy(F)
    coarse.frozen=coarse.seed
    coarse_state=raw.Physical(coarse,gg,additional,False)
    h24_witness=(-1.,None,None)
    locations={Q(i,o.coarse_samples) for i in range(o.coarse_samples+1)}
    locations.update(Q(float(t)) for t in o.witness_t)
    if min(locations)<0 or max(locations)>1:
        raise ValueError("Comparison radial witness outside the bridge")
    for t in sorted(locations):
        lo,index=exact_point_lower(coarse_state,target,t)
        if lo>h24_witness[0]:
            h24_witness=lo,str(t),index
    print(json.dumps(dict(stage="actual-coarse-h24-point-lower",bound=h24_witness[0],
                          normalized_t=h24_witness[1],angle_index=h24_witness[2],nodes=181,
                          h24=ids[3],frozen=ids[2])),flush=True)
    outside_t=Q(float(.9821476091476091))
    if Q(float(F.core[0][1]))<=Q(.72) and cap<=Q(.72) and (F.background_group is None or Q(float(F.background_group[0][1]))<=Q(.72)):
        outside_value,outside_index=exact_point_lower(coarse_state,target,outside_t)
        active_end=Q(float(F.meta["window"][1]))
        exterior=dict(lower=outside_value,normalized_t=str(outside_t),angular_index=outside_index,half_sector_nodes=181,
                      parent_seed=ids[3],fixed_g=ids[2],active_right=str(active_end),
                      current_physical_field_has_this_immutable_witness=(active_end<=Q(.72)),
                      applies_to="Only the h24 seed with the indicated compact core, compact chart and physical corrections supported in [0,.72].")
        print(json.dumps(dict(stage="historical-compact-space-exterior-point-only",**exterior)),flush=True)
    else:
        exterior=None
    del coarse_state
    coarse_witness=h24_witness
    predecessor=None
    if (o.coarse_physical is None)!=(o.coarse_chart is None):
        raise ValueError("An actual predecessor requires both its physical and material files")
    if o.coarse_physical is not None:
        opt=copy.copy(o)
        opt.physical=o.coarse_physical
        opt.chart=o.coarse_chart
        prior,pids=M.energy.input_field(opt)
        prior.background_group=full.group(opt.physical,o.coarse_background)
        if pids[:5]!=ids[:5]:
            raise ValueError("Different actual sources in the predecessor comparison")
        prior.ids=pids
        pos=check_map(prior,opt.chart,opt.physical)
        if pos["squaredFrobeniusUpper"]>=1:
            raise ArithmeticError("The predecessor chart did not establish a global map")
        NEST_BOUNDS=nesting.validate(opt.physical,o.coarse_nest_parent,prior.L)
        sourceframe=gg
        if o.coarse_angles!=181:
            cp=framefile(o.work,o.coarse_angles)
            sourceframe=raw.angular.AngularFrame(prior,o.coarse_angles,json.loads(cp.read_text()))
        ck=set(additional)|set(M.edges(prior))
        coarse_state=raw.Physical(prior,sourceframe,ck,True)
        coarse_map=raw.Chart(prior,opt.chart,sourceframe)
        coarse_witness=(-1.,None,None)
        for t in sorted(locations):
            _,lower,_,_=bounds(coarse_state,target,coarse_map,t,t,0.)
            j=int(np.argmax(lower))
            if lower[j]>coarse_witness[0]:
                coarse_witness=float(lower[j]),str(t),j
        predecessor=dict(frozen_spatial_group=M.energy.canon.digest(o.coarse_background) if o.coarse_background else None,physical=pids[5],chart=M.energy.canon.digest(opt.chart),frozen=pids[2],
                         lower=coarse_witness,half_sector_nodes=o.coarse_angles,
                         exact_nest_jet_error=NEST_BOUNDS,checked_material_map=pos)
        print(json.dumps(dict(stage="actual-input-marked-predecessor-point-lower",**predecessor)),flush=True)
        del coarse_state,coarse_map,prior,sourceframe
    NEST_BOUNDS=fine_remainder
    actual_rows=None
    actual_outer_point=None
    records=[]
    pending=None
    passed_upper=0.
    true_lower=0.
    previous_count=None
    base=None
    stop=coarse_witness[0] if o.threshold is None else o.threshold
    if stop<=0:
        raise ArithmeticError("Need a strictly positive comparison threshold")
    for depth in range(o.depth+1):
        n=o.angles*2**depth
        file=framefile(o.work,n)
        frame=raw.angular.AngularFrame(F,n,json.loads(file.read_text()))
        physical=raw.Physical(F,frame,additional,True,rows=actual_rows)
        actual_rows=physical.rows
        chart=raw.Chart(F,o.chart,frame)
        if depth==0:
            _,ll,_,_=bounds(physical,target,chart,outside_t,outside_t,0.)
            jo=int(np.argmax(ll))
            actual_outer_point=dict(physical=ids[5],chart=M.energy.canon.digest(o.chart),lower=float(ll[jo]),
                                    normalized_t=str(outside_t),half_sector_nodes=n,angular_index=jo)
            print(json.dumps(dict(stage="selected-marked-physical-field-exterior-point",**actual_outer_point)),flush=True)
        half=I.iv_pair(iv.pi/(6*n))[1]
        pending_next={}
        unresolved_moments=moments.Integral() if moments is not None else None
        total=0
        pass_count=0
        current_upper=0.
        candidate_floor=0.
        knots=sorted(additional)
        for span,(a,b) in enumerate(zip(knots[:-1],knots[1:])):
            coarse_count=max(1,math.ceil((b-a)*o.radial))
            count=coarse_count*2**depth
            for j in range(count):
                key=(span,j)
                if pending is None:
                    use=np.arange(n)
                else:
                    parent=(span,j//2)
                    if parent not in pending:
                        continue
                    children=pending[parent]
                    use=np.sort(np.r_[2*children,2*children+1])
                l=a+(b-a)*Q(j,count)
                r=a+(b-a)*Q(j+1,count)
                if o.pilot_span is not None and span!=o.pilot_span:
                    continue
                limit,low,packet,pair=bounds(physical,target,chart,l,r,half,moments,direction_phase)
                if pair is not None and (phase_best is None or pair["epsilon_lower"]>phase_best["epsilon_lower"]):
                    phase_best=dict(**pair,normalized_t=str((l+r)/2))
                if not np.isfinite(limit).all():
                    raise ArithmeticError("Nonfinite interval result")
                candidate_floor=max(candidate_floor,float(low[use].max()))
                good=use[limit[use]<stop]
                bad=use[limit[use]>=stop]
                if moments is not None:
                    weight=(r-l)/n
                    accepted_moments.append(packet,good,weight,M)
                    unresolved_moments.append(packet,bad,weight,M)
                if len(good):
                    passed_upper=max(passed_upper,float(limit[good].max()))
                if len(bad):
                    pending_next[key]=bad
                total+=len(use)
                pass_count+=len(good)
                current_upper=max(current_upper,float(limit[use].max()))
        if depth==0:
            base=n*sum(max(1,math.ceil((b-a)*o.radial)) for i,(a,b) in enumerate(zip(knots[:-1],knots[1:]))
                       if o.pilot_span is None or i==o.pilot_span)
            if total!=base:
                raise ArithmeticError("The initial proof forest has an axial or angular gap")
        elif total!=4*previous_count:
            raise ArithmeticError("The unresolved proof forest was not completely subdivided")
        previous_count=sum(map(len,pending_next.values()))
        if previous_count!=total-pass_count:
            raise ArithmeticError("Duplicate or omitted unresolved boxes")
        true_lower=max(true_lower,candidate_floor)
        record=dict(depth=depth,threshold=stop,checked=total,passed=pass_count,remaining=previous_count,
                    current_upper=current_upper,passed_upper=passed_upper,true_point_lower=true_lower,
                    all_common_metrics_marked_pair=phase_best,
                    elapsed_seconds=time.monotonic()-started,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        if moments is not None:
            record["area_and_marked_capacity"]=accepted_moments.finish(unresolved_moments,o.pilot_span is None,I)
        records.append(record)
        print(json.dumps(dict(stage="actual-correlated-chart-Gram-cover",**record)),flush=True)
        pending=pending_next
        if not pending:
            break
        if true_lower>=stop:
            if o.threshold is None and stop<h24_witness[0] and true_lower<h24_witness[0] and depth<o.depth:
                # The selected predecessor point is insufficient for a strict
                # comparison. Already accepted cells pass the larger h24 bound
                # as well. Retain every old unresolved cell and all four children.
                print(json.dumps(dict(stage="actual-initial-coarse-bound-now-tested",
                                      former=stop,h24=h24_witness[0],true_point_lower=true_lower)),flush=True)
                stop=h24_witness[0]
            else:
                break
        del chart,physical,frame
    whole=o.pilot_span is None
    success=whole and previous_count==0
    out=dict(schema="R362-whole-actual-canonical-correlated-Gram-v1",identities=ids,
             chart=M.energy.canon.digest(o.chart),source=M.energy.canon.digest(Path(__file__)),
             frozen_spatial_group=M.energy.canon.digest(o.background) if o.background else None,
             actual_group_source=M.energy.canon.digest(Path(full.__file__)),
             exact_nest_ancestor=M.energy.canon.digest(o.nest_parent) if o.nest_parent is not None else None,
             exact_nest_jet_error=NEST_BOUNDS,compact_incoming=incoming,current_disk_proof=disk,positive_chart=positive,whole_domain=whole,initial_cells=base,
             all_common_metrics_marked_pair=phase_best,threshold=stop,remaining=previous_count,passed_upper=passed_upper,true_point_lower=true_lower,
             rigorous_upper=max(passed_upper,records[-1]["current_upper"]) if whole else None,
             coarse_h24_point_lower=h24_witness,historical_compact_space_exterior_point_only=exterior,selected_marked_exterior_point=actual_outer_point,additional_actual_predecessor=predecessor,
             strict_h24_descent=whole and max(passed_upper,records[-1]["current_upper"])<h24_witness[0],
             strict_whole_descent=whole and max(passed_upper,records[-1]["current_upper"])<coarse_witness[0],
             levels=records,bridge_upper_at_most_one_part_per_million=success and passed_upper<=1e-6)
    result=o.work/"correlated-chart-Gram.json"
    result.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps(dict(stage="actual-correlated-chart-Gram-result",receipt=M.energy.canon.digest(result),**out)),flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for name in ("collar","port","frozen","seed","core","physical","chart","work"):
        p.add_argument(name,type=Path)
    p.add_argument("--angles",type=int,default=256)
    p.add_argument("--radial",type=int,default=500)
    p.add_argument("--depth",type=int,default=2)
    p.add_argument("--coarse-samples",type=int,default=100)
    p.add_argument("--background",type=Path)
    p.add_argument("--coarse-background",type=Path)
    p.add_argument("--coarse-physical",type=Path)
    p.add_argument("--coarse-chart",type=Path)
    p.add_argument("--coarse-nest-parent",type=Path)
    p.add_argument("--coarse-angles",type=int,default=181)
    p.add_argument("--witness-t",type=float,nargs="*",default=[.005016632016632016,.016416494845360823,.023969620253164556,.027885654885654886,.0871875,.08817671517671517,.3542889812889813,.9821476091476091,.8802765072765073,.7721683991683992,.10272972972972973,.0525,.38755301455301455])
    p.add_argument("--threshold",type=float)
    p.add_argument("--nest-parent",type=Path,help="Exact 96-span ancestor of a refined 192-span physical tensor")
    p.add_argument("--incoming-sha",help="Bind the actual emitted low-mode entrance for a different backend or field")
    p.add_argument("--phase-witness",action="store_true",help="Certify two marked phases that require positive error for every common metric of this exact family")
    p.add_argument("--moments",action="store_true",help="Integrate the actual signed area and radial Dirichlet/flux responses on the same cells")
    p.add_argument("--pilot-span",type=int)
    args=p.parse_args()
    if min(args.angles,args.radial,args.coarse_samples,args.coarse_angles)<1 or args.depth<0:
        p.error("Positive proof densities and a nonnegative depth are required")
    main(args)
