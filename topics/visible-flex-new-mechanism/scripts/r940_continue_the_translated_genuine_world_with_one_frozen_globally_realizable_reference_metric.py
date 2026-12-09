"""Continue the genuine world with one newly fixed, globally realizable metric and a shorter initial cylinder."""
import hashlib,json,math,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from actual_local_world import ExactPrimitiveGamma,geometry
from actual_old_world_optimizer import invsqrt,prices
from negative_shoulder_material_coordinates import CompleteMaterialChart,CanonicalNegativeCoordinates,load_target,sha
from genuine_negative_shoulder_world import PositionShoulder,AdditiveCartesianField,GenuineShoulderCarrier
from free_complete_radial_comparison import FreeRadialComparison,curvature
from fixed_core_comparison_maps import variables,compose_layer,rational_layer_certificate
from prior_physical_world import world_variables,merit,new_bank,hot,scalars
from actual_joint_diameter_comparison import propose_true_joint_with_diameter
from fixed_root_reference_metric import FrozenCompleteReference

class TranslatedCartesianField(AdditiveCartesianField):
    def evaluate(self,z):
        value=super().evaluate(z)
        value[:,0,1]-=self.cap_translation
        return value

def emit(tag,**x):print(tag,json.dumps(x,allow_nan=False),flush=True)
def save(path,x):Path(path).write_text(json.dumps(x,indent=2,allow_nan=False)+"\n")
def load_npz(path):
    with np.load(path,allow_pickle=False) as f:return {k:np.asarray(f[k]) for k in f}
def positive_dyadic_lower(value):
    if not 0<value<=1:raise ArithmeticError("The actual inverse product is outside (0,1]")
    for bits in (256,512,1024,2048,4096):
        numerator=(value.numerator<<bits)//value.denominator
        if numerator:
            lower=Fraction(numerator,1<<bits)
            if not 0<lower<=value or value-lower>=Fraction(1,1<<bits):
                raise ArithmeticError("The directed dyadic inverse bound is invalid")
            return lower,dict(dyadic_bits=bits,positive_certified_lower=True,
                no_upward_rounding=True,strict_absolute_loss_below_two_to_minus_bits=True,
                exact_product_numerator_bits=value.numerator.bit_length(),
                exact_product_denominator_bits=value.denominator.bit_length())
    raise ArithmeticError("The positive inverse bound needs a larger explicit representation")

def worst_in_bins(points,values,count):
    q=np.asarray(points);xy=np.column_stack((q.real,q.imag)) if np.iscomplexobj(q) else q
    bins=np.clip(((xy+1)*count/2).astype(int),0,count-1)
    key=bins[:,0]*count+bins[:,1]
    order=np.lexsort((np.asarray(values),key));k=key[order]
    return order[np.r_[k[1:]!=k[:-1],True]]
def physical_hot_cover(g,z,cfg):
    # Each actual rejected world contributes physical feet even when its
    # comparison map or target tensor fails a separate gate first.
    result=[np.argsort(g["focal"])[-512:],np.argsort(g["point"])[-128:],
            np.argsort(g["support"])[:128]]
    for values,threshold in ((g["focal"],0.),(g["point"],0.),(-g["support"],-cfg["support_floor"])):
        feet=worst_in_bins(z,values,cfg["physical_activity_bins"])
        result.append(feet[np.asarray(values)[feet]>threshold])
    return np.unique(np.concatenate(result))

def complete_price_from_geometry(g,W,white):
    # This is exactly the original prices() Gram calculation, sharing
    # the already evaluated actual physical geometry.
    out=dict(g);T=white@W[:,1:3];ev=np.linalg.eigvalsh(T@T.swapaxes(1,2))
    out["relative_error"]=np.max(abs(ev-1),axis=1)
    out["relative_log_error"]=np.max(abs(np.log(ev)),axis=1)
    out["relative_eigenvalue_min"]=float(np.min(ev));out["relative_eigenvalue_max"]=float(np.max(ev))
    out["complete_relative_Gram_error"]=float(np.max(out["relative_error"]))
    out["complete_relative_log_error"]=float(np.max(out["relative_log_error"]))
    return out

def select_activity(state,z,Q,previous,required,cfg):
    # Every historical point remains in the full nonlinear bank. Only the
    # finite proposal rows are selected; all newly rejected trial hotspots
    # are mandatory in the next proposal even after a smaller acceptance.
    mandatory=np.unique(np.r_[hot(state),np.asarray(required,dtype=int),
        worst_in_bins(z,state["focal"],cfg["physical_activity_bins"])])
    scores=(state["focal"],state["relative_error"],state["point"],-state["support"])
    representatives=np.unique(np.concatenate([worst_in_bins(z,s,cfg["activity_bins"]) for s in scores]+
                           [worst_in_bins(Q[:,0],s,cfg["activity_bins"]) for s in scores[:2]]))
    old=np.asarray(previous,dtype=int)
    candidates=np.setdiff1d(np.unique(np.r_[representatives,old]),mandatory)
    peakf=max(float(np.max(state["focal"])),1e-8)
    peake=max(float(np.max(state["relative_error"])),1e-8)
    rank=np.maximum(state["focal"]/peakf,state["relative_error"]/peake)
    slots=max(0,cfg["maximum_selected_activity"]-len(mandatory))
    if len(candidates)>slots:
        candidates=candidates[np.argsort(rank[candidates])[-slots:]] if slots else np.array([],int)
    return np.unique(np.r_[mandatory,candidates])

def main():
    cfgpath,root,out=map(Path,sys.argv[1:]);cfg=json.loads(cfgpath.read_text());out.mkdir(exist_ok=True)
    began=time.perf_counter()
    for key in ("world","primitive","target","layers","bridge","continued_world","comparison_bundle","shoulder"):
        if sha(root/cfg[key+"_member"])!=cfg[key+"_sha256"]:
            raise ArithmeticError("A pinned actual joint input changed: "+key)
    data=load_npz(root/cfg["world_member"]);layers=load_npz(root/cfg["layers_member"])
    bridge=load_npz(root/cfg["bridge_member"]);parent=load_npz(root/cfg["continued_world_member"])
    bundle=load_npz(root/cfg["comparison_bundle_member"])
    previous=json.loads((root/cfg["continued_summary_member"]).read_text())
    parent_pair=json.loads((root/cfg["continued_pair_member"]).read_text())
    if parent_pair["world_sha256"]!=cfg["continued_world_sha256"] or parent_pair["comparison_sha256"]!=cfg["comparison_bundle_sha256"]:
        raise ArithmeticError("The actual returned world/comparison pair was split")
    if str(parent["actual_joint_state_sha256"])!=str(bundle["actual_joint_state_sha256"]) or str(parent["actual_joint_state_sha256"])!=parent_pair["actual_joint_state_sha256"]:
        raise ArithmeticError("The parent joint state identity changed")
    for key in ("material_chart_coefficients","material_chart_cells","material_map_composition_json","period","extension","transition"):
        if not np.array_equal(data[key],bridge[key]):raise ArithmeticError("The original construction Q64 changed")
    for key,want in (("fixed_target_sha256",cfg["target_sha256"]),
                     ("retained_complete_material_layers_sha256",cfg["layers_sha256"]),
                     ("original_Q64_bridge_sha256",cfg["bridge_sha256"]),
                     ("exact_waist_primitive_sha256",cfg["primitive_sha256"]),
                     ("shoulder_sha256",cfg["shoulder_sha256"])):
        if str(parent[key])!=want:raise ArithmeticError("The physical construction pin changed: "+key)
    if str(bundle["actual_frozen_world_sha256"])!=cfg["comparison_bundle_fitted_world_sha256"]:
        raise ArithmeticError("The saved comparison bundle's original fitted world changed")
    chart=CompleteMaterialChart(data,layers)
    construction_target,R=load_target(root,cfg,data)
    coordinates=CanonicalNegativeCoordinates(construction_target,R,cfg["lambda"],.45)
    definition=cfg["fixed_reference_parameters"]
    target=FrozenCompleteReference(construction_target,definition)
    if "fixed_reference_definition_sha256" in bundle:
        if str(bundle["fixed_reference_definition_sha256"])!=target.definition_sha256:
            raise ArithmeticError("A continued world changed the already fixed complete g")
        if str(bundle["fixed_reference_definition_json"])!=target.definition_json or bundle["metric_parameter"].size:
            raise ArithmeticError("The literal common-metric definition or its zero-dimensional parameter changed")
    else:
        restored=FreeRadialComparison(construction_target,int(bundle["metric_control_count"]),.97)
        restored.parameter=bundle["metric_parameter"].copy()
        if not np.array_equal(restored.controls(),bundle["metric_control_matrices"]) or not np.array_equal(restored.knots,bundle["metric_control_knots"]):
            raise ArithmeticError("The actual predecessor comparison tensor did not restore before its explicit replacement")
        restored.exact_positive_control_certificate()
    fixed_metric_audit=target.new_definition_audit()
    target.exact_positive_control_certificate()
    extra=[x.copy() for x in bundle["new_layer_coefficients"]];cells=int(bundle["new_layer_cells"]);cutoff_s=.97
    certificates=json.loads(str(bundle["new_layer_certificates_json"]))
    if len(extra)!=cfg["expected_comparison_layers"] or len(certificates)!=len(extra):
        raise ArithmeticError("The complete comparison layer sequence changed")
    for c in certificates:
        if Fraction(int(c["exact_Lipschitz_upper_numerator"]),int(c["exact_Lipschitz_upper_denominator"]))>=1:
            raise ArithmeticError("A retained actual map lacks its global inverse certificate")
    base_inverse=Fraction(int(bundle["full_comparison_sigma_min_lower_numerator"]),int(bundle["full_comparison_sigma_min_lower_denominator"]))
    gamma=ExactPrimitiveGamma(root/cfg["primitive_member"])
    original_height=float(data["h"])+float(data["extension"])
    old_translation=Fraction(str(parent["total_cap_vertical_translation"])) if "total_cap_vertical_translation" in parent else Fraction(0)
    total_translation=Fraction(definition["cap_vertical_translation_exact"])
    if float(parent["exact_Cauchy_height"])!=original_height-float(old_translation):
        raise ArithmeticError("The predecessor's authenticated physical cap height changed")
    height=original_height-float(total_translation)
    if Fraction.from_float(original_height)-Fraction.from_float(float(data["extension"]))-total_translation<=Fraction(1,32):
        raise ArithmeticError("The shorter actual central cylinder misses its stated small seat")
    # The saved shoulder jets use the original height. First restore them
    # exactly; applying the offset afterwards is one physical translation.
    shoulder=PositionShoulder(root/cfg["shoulder_member"],gamma,original_height)
    shoulder.height=original_height-float(old_translation)
    field=TranslatedCartesianField(int(parent["outer_base_cells"]),parent["outer_base_coefficients"],
                                int(parent["free_world_cells"]),parent["free_world_coefficients"])
    field.cap_translation=float(old_translation)
    begin=float(parent["blend_core"]);end=float(parent["blend_end"])
    carrier=GenuineShoulderCarrier(field,chart,coordinates,shoulder,begin,end)
    setup_translation=total_translation-old_translation
    probe=np.unique(np.r_[np.linspace(0,.999,191)*np.exp(2j*np.pi*.173),
        .999*np.exp(2j*np.pi*(np.arange(97)+.283)/97)])
    before=carrier.evaluate(probe)
    field.cap_translation=float(total_translation);shoulder.height=height;carrier.clear_cache()
    after=carrier.evaluate(probe);expected=before.copy();expected[:,0,1]-=float(setup_translation)
    translation_jet_error=np.max(abs(after-expected),axis=(0,2))
    if np.max(translation_jet_error)>2e-10:
        raise ArithmeticError(("The complete cap translation changed a nonposition jet",translation_jet_error.tolist()))
    setup_world_steps=int(setup_translation!=0)
    r=float(parent["normal_radius"]);D=float(parent["diameter_bound"]);orientation=float(parent["outward_sign"])
    ray=np.asarray(cfg["positive_ray_numerators"],float)/2**20
    if r!=float(cfg["normal_radius"]) or D!=float(cfg["diameter_bound"]) or not np.array_equal(np.asarray(cfg["positive_ray_numerators"]),parent["positive_ray_numerators"]):
        raise ArithmeticError("The restored parent radius, diameter or positive flow changed")
    if D<cfg["minimum_diameter_bound"] or Fraction.from_float(r)<Fraction.from_float(D)/10:
        raise ArithmeticError("The actual restored D/r relation is invalid")
    arrays=[parent["complete_new_working_points"],parent["complete_full_material_bank"],
            bundle["complete_comparison_working_points"],bundle["complete_comparison_material_bank"],bridge["reference_points"]]
    mandatory_arrays=[];mandatory_members=set(cfg.get("mandatory_saved_witness_members",[]))
    if "complete_mandatory_physical_points" in parent:
        arrays.append(parent["complete_mandatory_physical_points"])
        mandatory_arrays.append(parent["complete_mandatory_physical_points"])
    for member in cfg["additional_saved_witness_members"]:
        f=load_npz(root/member)
        for key in ("material_points","working_points","all_recovered_trial_material_points"):
            if key in f:
                arrays.append(f[key])
                if member in mandatory_members:mandatory_arrays.append(f[key])
    z=np.unique(np.concatenate(arrays));n=len(z)
    actual_mandatory=np.unique(np.concatenate(mandatory_arrays)) if mandatory_arrays else np.array([],dtype=z.dtype)
    mandatory_pool=np.searchsorted(z,actual_mandatory)
    if not np.array_equal(z[mandatory_pool],actual_mandatory):raise ArithmeticError("An actual mandatory historical foot was lost")
    Q0=chart.six(z);Q=Q0.copy()
    for c in extra:Q=compose_layer(Q,c,cells,cutoff_s)
    hard=np.sum(Q0[:,0]**2,axis=1)>=cutoff_s
    if not np.array_equal(Q[hard],Q0[hard]):raise ArithmeticError("The complete comparison maps changed the immutable core")
    white=invsqrt(target.pullback(Q));W=carrier.evaluate(z)
    inheritedD=D;inheritedr=r
    finite_position_budget=max(cfg["minimum_diameter_bound"],2*float(np.max(np.linalg.norm(W[:,0],axis=1)))+cfg["new_initial_point_margin"])
    D=min(D,finite_position_budget);r=float(np.nextafter(D/10,np.inf))
    if D>inheritedD or r>inheritedr+2e-15:
        raise ArithmeticError("The new translated-world position budget increased its old radius")
    state=prices(W,white,n,r,D,orientation,ray)
    if state is None:raise ArithmeticError("The restored true physical world lost rank")
    initial=scalars(state);initial["geometry_merit"]=merit(state,r,D,cfg["support_floor"])
    ids,signs,nworld=world_variables(field.cells,0.)
    mids,nmaterial=variables(cells,cutoff_s)
    parent_ids=np.searchsorted(z,parent["complete_new_working_points"])
    if not np.array_equal(z[parent_ids],parent["complete_new_working_points"]):raise ArithmeticError("A previous physical activity foot was lost")
    work=select_activity(state,z,Q,parent_ids,mandatory_pool,cfg)
    radial=np.unique(np.r_[0.,np.linspace(1e-4,1.,cfg["curvature_radial_points"]),np.unique(target.knots),np.unique(target.base.density.model.knots)])
    radial=radial[(radial>=0)&(radial<=1)]
    history=[];accepted=0;new_world_steps=0;new_map_steps=0;new_metric_steps=0;new_diameter_steps=0;new_certificates=[]
    emit("ACTUAL_TRUE_JOINT_XYZ_Q_G_D_RESTORED",initial=initial,whole_material_bank=n,
         parent_world_sha256=cfg["continued_world_sha256"],original_comparison_world_sha256=cfg["comparison_bundle_fitted_world_sha256"],
         complete_comparison_bundle_sha256=cfg["comparison_bundle_sha256"],comparison_layers=len(extra),
         parent_world_and_comparison_repriced_together=True,selected_proposal_points=len(work),
         all_parent_actual_material_bank_retained=True,mandatory_historical_physical_feet=len(mandatory_pool),
         no_old_direction_or_rejected_trial_recovery_repeated=True,
         new_fixed_reference_definition_sha256=target.definition_sha256,
         fixed_metric_audit=fixed_metric_audit,
         new_physical_cap_translation=str(setup_translation),
         total_cap_vertical_translation=str(total_translation),actual_new_Cauchy_height=height,
         actual_setup_world_steps=setup_world_steps,
         translation_actual_six_slot_errors=translation_jet_error.tolist(),
         finite_point_budget_before=inheritedD,finite_point_budget_after=D,
         complete_metric_variables=0,
         cap_translation_is_not_a_time_deformation=True)
    def snapshot():
        statehash=hashlib.sha256()
        statehash.update(target.definition_json.encode())
        statehash.update(str(total_translation).encode())
        for a in (field.base.coefficients,field.coefficients,np.asarray(extra),target.parameter,np.asarray([D,r,height])):
            value=np.ascontiguousarray(a);statehash.update(str(value.shape).encode());statehash.update(value.tobytes())
        pair_id=statehash.hexdigest()
        exact_lower=base_inverse
        for c in new_certificates:
            exact_lower*=1-Fraction(int(c["exact_Lipschitz_upper_numerator"]),int(c["exact_Lipschitz_upper_denominator"]))
        lower,rounding=positive_dyadic_lower(exact_lower)
        # Prepare every certificate string BEFORE writing a new physical
        # file. No large exact-product decimal conversion is required.
        numerator=str(lower.numerator);denominator=str(lower.denominator)
        certificate_text=json.dumps(certificates);rounding_text=json.dumps(rounding)
        world=dict(parent)
        world.pop("actual_complete_comparison_bundle_sha256",None)
        world.update(free_world_coefficients=field.coefficients,complete_new_working_points=z[work],complete_full_material_bank=z,
                     outer_base_coefficients=field.base.coefficients,
                     exact_Cauchy_height=np.asarray(height),
                     total_cap_vertical_translation=np.asarray(str(total_translation)),
                     fixed_reference_definition_sha256=np.asarray(target.definition_sha256),
                     fixed_reference_definition_json=np.asarray(target.definition_json),
                     actual_new_setup_world_steps=np.asarray(setup_world_steps),
                     complete_mandatory_physical_points=z[mandatory_pool],
                     normal_radius=np.asarray(r),diameter_bound=np.asarray(D),
                     actual_new_diameter_steps=np.asarray(new_diameter_steps),
                     accepted_new_world_steps=np.asarray(int(parent["accepted_new_world_steps"])+setup_world_steps+new_world_steps),
                     immediate_parent_world_sha256=np.asarray(cfg["continued_world_sha256"]),
                     new_world_steps_in_this_continuation=np.asarray(new_world_steps),
                     accepted_joint_XYZ_Q_g_steps=np.asarray(accepted),actual_joint_state_sha256=np.asarray(pair_id),
                     comparison_parent_bundle_sha256=np.asarray(cfg["comparison_bundle_sha256"]))
        wp=out/"actual-genuine-quartic-shoulder-and-Cartesian-cap-world.npz"
        bp=out/"actual-complete-fixed-core-comparison-chart-and-metric.npz"
        hp=out/"actual-true-joint-XIQgD-history.json"
        fp=out/"actual-new-Cauchy-cap-full-witnesses.npz"
        pp=out/"actual-true-joint-world-and-comparison-pair.json"
        staging=out/("pending-joint-state-"+pair_id);staging.mkdir(exist_ok=True)
        sw=staging/wp.name;sb=staging/bp.name;sh=staging/hp.name;sf=staging/fp.name;sp=staging/pp.name
        np.savez_compressed(sw,**world)
        np.savez_compressed(sb,new_layer_coefficients=np.asarray(extra),new_layer_cells=np.asarray(cells),
            new_layer_certificates_json=np.asarray(certificate_text),
            metric_parameter=target.parameter,metric_control_matrices=target.controls(),metric_control_knots=target.knots,
            metric_control_count=np.asarray(target.count),complete_comparison_working_points=z[work],complete_comparison_material_bank=z,
            fixed_reference_definition_sha256=np.asarray(target.definition_sha256),
            fixed_reference_definition_json=np.asarray(target.definition_json),
            total_cap_vertical_translation=np.asarray(str(total_translation)),
            full_comparison_sigma_min_lower_numerator=np.asarray(numerator),
            full_comparison_sigma_min_lower_denominator=np.asarray(denominator),
            inverse_lower_directed_dyadic_rounding_json=np.asarray(rounding_text),
            actual_frozen_world_sha256=np.asarray(sha(sw)),actual_joint_state_sha256=np.asarray(pair_id),
            fixed_world_construction_target_sha256=np.asarray(cfg["target_sha256"]),
            fixed_world_construction_material_layers_sha256=np.asarray(cfg["layers_sha256"]),
            exact_cutoff_numerator=np.asarray(float(cutoff_s).as_integer_ratio()[0]),
            exact_cutoff_denominator=np.asarray(float(cutoff_s).as_integer_ratio()[1]))
        worst=hot(state)
        np.savez_compressed(sf,material_points=z[worst],working_points=z[work],
            complete_relative_errors=state["relative_error"][worst],
            focal_ratios=1+state["focal"][worst],world_points=W[worst,0])
        save(sh,history)
        pair=dict(actual_joint_state_sha256=pair_id,world_member=wp.name,world_sha256=sha(sw),
                  comparison_member=bp.name,comparison_sha256=sha(sb),
                  actual_diameter_bound=D,actual_normal_radius=r,
                  fixed_reference_definition_sha256=target.definition_sha256,
                  total_cap_vertical_translation=str(total_translation),actual_Cauchy_height=height,
                  the_world_and_complete_comparison_bundle_must_be_restored_together=True)
        save(sp,pair)
        # All payloads have serialized successfully. Publish the pair
        # manifest last; readers must still verify both file hashes.
        for pending,final in ((sw,wp),(sb,bp),(sf,fp),(sh,hp),(sp,pp)):pending.replace(final)
        staging.rmdir()
        return pair
    pair=snapshot()
    for iteration in range(cfg["maximum_joint_steps"]):
        if time.perf_counter()-began>cfg["seconds_budget"]:break
        oldmerit=merit(state,r,D,cfg["support_floor"]);olderror=state["complete_relative_Gram_error"]
        local=dict(cfg);local["world_control_cells"]=int(field.cells);local["maximum_focal_epigraph"]=0. if oldmerit<=cfg["maximum_finite_geometry_violation"] else 1.1*oldmerit+.001
        oldcoeff=field.coefficients.copy();oldparameter=target.parameter.copy();oldD=D;oldr=r
        answer,report=propose_true_joint_with_diameter(carrier,z[work],W[work],Q[work],target,invsqrt(target.pullback(Q[work])),
                 ids,signs,nworld,mids,nmaterial,cells,cutoff_s,r,D,orientation,ray,olderror,local)
        record=dict(iteration=iteration,parent_geometry_merit=oldmerit,parent_complete_Gram_error=olderror,proposal=report)
        history.append(record)
        if answer is None:
            record["accepted"]=False;record["stop_reason"]="No finite direction passed the actual cone residual gate"
            pair=snapshot();emit("ACTUAL_TRUE_JOINT_XYZ_Q_G_D_PROPOSAL",**record);break
        if np.asarray(answer["metric"]).size or target.parameter.size:
            raise ArithmeticError("The frozen common metric acquired a free direction")
        dW=np.where(ids>=0,answer["world"][np.maximum(ids,0)]*signs,0.)
        dQ=np.where(mids>=0,answer["material"][np.maximum(mids,0)],0.);dp=answer["metric"];dD=answer["diameter"]
        np.savez_compressed(out/("actual-true-joint-diameter-direction-%03d.npz"%iteration),world_coefficient_increment=dW,
                            material_layer_increment=dQ,metric_parameter_increment=dp,working_points=z[work],
                            parent_free_world_coefficients=oldcoeff,parent_metric_parameter=oldparameter,
                            diameter_increment=np.asarray(dD),parent_diameter_bound=np.asarray(oldD),parent_normal_radius=np.asarray(oldr))
        trials=[];failed=[];chosen=None;trial_witnesses=[]
        for power in range(cfg["line_search_steps"]):
            alpha=2.**(-power);trialD=oldD+alpha*dD
            trialr=float(np.nextafter(trialD/10,np.inf))
            field.coefficients=oldcoeff+alpha*dW;trialW=carrier.evaluate(z)
            physical=geometry(trialW,trialr,trialD,orientation,ray)
            row=dict(step=alpha,actual_diameter_bound=trialD,actual_normal_radius=trialr,
                     full_physical_bank_priced_before_comparison_guards=True,physical_bank_points=n)
            trials.append(row)
            if physical is None:
                feet=np.argsort(np.sum(np.cross(trialW[:,1],trialW[:,2])**2,axis=1))[:512]
                failed.extend(feet.tolist());trial_witnesses.append((power,feet))
                row["immersed"]=False;continue
            physical_feet=physical_hot_cover(physical,z,cfg)
            failed.extend(physical_feet.tolist());trial_witnesses.append((power,physical_feet))
            row.update(scalars(physical),physical_hot_feet=len(physical_feet),
                       physical_geometry_merit=merit(physical,trialr,trialD,cfg["support_floor"]))
            if trialD<cfg["minimum_diameter_bound"] or trialD>oldD+2e-12 or trialr>oldr+2e-12:
                row["actual_diameter_guard"]=False;continue
            stepQ=alpha*dQ;certificate,L=rational_layer_certificate(stepQ,cells,cutoff_s)
            if L>=1:
                row["whole_map_inverse"]=False;continue
            target.parameter=oldparameter+alpha*dp
            try:positive=target.exact_positive_control_certificate()
            except ArithmeticError:
                row["positive_global_tensor"]=False;continue
            K=curvature(radial,target.radial_jets(radial));bound=cfg["curvature_safety_factor"]/trialr**2
            row.update(target_curvature_min=float(np.min(K)),target_curvature_max=float(np.max(K)))
            if max(float(np.max(K)),float(np.max(-K)))>bound+cfg["maximum_curvature_roundoff"]:
                row["target_curvature_guard"]=False;continue
            trialQ=compose_layer(Q,stepQ,cells,cutoff_s);trialwhite=invsqrt(target.pullback(trialQ))
            trial=complete_price_from_geometry(physical,trialW,trialwhite)
            gm=merit(trial,trialr,trialD,cfg["support_floor"]);error=trial["complete_relative_Gram_error"]
            row.update(geometry_merit=gm,actual_map_Lipschitz=float(L),**scalars(trial))
            if oldmerit<=cfg["maximum_finite_geometry_violation"]:
                good=gm<=cfg["maximum_finite_geometry_violation"] and error<olderror-cfg["minimum_Gram_decrease"]
            else:
                good=(gm<oldmerit-cfg["minimum_geometry_decrease"] and
                      error<=olderror+cfg["maximum_metric_cost_for_geometry_repair"] and
                      error+cfg["geometry_objective_weight"]*gm<olderror+cfg["geometry_objective_weight"]*oldmerit-1e-6)
            if good:
                chosen=(trialW,trialQ,trialwhite,trial,alpha,certificate,positive,trialD,trialr);break
            failed.extend(hot(trial).tolist())
        np.savez_compressed(out/("actual-whole-physical-trial-hotspots-%03d.npz"%iteration),
                            material_points=z[np.unique(failed)],
                            trial_power=np.concatenate([np.full(len(feet),power,int) for power,feet in trial_witnesses]),
                            trial_material_points=np.concatenate([z[feet] for _,feet in trial_witnesses]))
        record["actual_trials"]=trials
        mandatory_pool=np.unique(np.r_[mandatory_pool,np.asarray(failed,dtype=int)])
        record["cumulative_mandatory_physical_feet"]=len(mandatory_pool)
        if chosen is None:
            field.coefficients=oldcoeff;target.parameter=oldparameter;record["accepted"]=False
            nextwork=select_activity(state,z,Q,work,mandatory_pool,cfg)
            record["new_selected_failed_trial_feet"]=len(np.setdiff1d(nextwork,work))
            nochange=np.array_equal(nextwork,work);work=nextwork;pair=snapshot()
            emit("ACTUAL_TRUE_JOINT_XYZ_Q_G_D_PROPOSAL",**record)
            if nochange:break
            continue
        W,Q,white,state,alpha,certificate,positive,D,r=chosen
        if Fraction.from_float(r)<Fraction.from_float(D)/10:raise ArithmeticError("The accepted real radius was rounded below D/10")
        accepted+=1;physical_nonzero=bool(np.any(dW!=0));material_nonzero=bool(np.any(dQ!=0));metric_nonzero=bool(np.any(dp!=0))
        new_world_steps+=int(physical_nonzero);new_map_steps+=int(material_nonzero);new_metric_steps+=int(metric_nonzero);new_diameter_steps+=int(D!=oldD)
        if material_nonzero:
            extra.append(alpha*dQ);certificates.append(certificate);new_certificates.append(certificate)
        record.update(accepted=True,accepted_step=alpha,physical_XYZ_changed=physical_nonzero,
                      actual_diameter_changed=bool(D!=oldD),actual_diameter_bound=D,actual_normal_radius=r,
                      complete_material_chart_changed=material_nonzero,one_global_radial_tensor_changed=metric_nonzero,
                      physical_coefficient_increment_linf=float(np.max(abs(alpha*dW))),
                      material_coefficient_increment_linf=float(np.max(abs(alpha*dQ))),
                      metric_parameter_increment_linf=float(np.max(abs(alpha*dp),initial=0.)),
                      whole_new_layer_inverse_certificate=certificate,complete_positive_control_certificate=positive,
                      rejected_trial_hot_feet_carried_to_next_proposal=len(np.unique(failed)))
        work=select_activity(state,z,Q,work,mandatory_pool,cfg)
        if not np.array_equal(Q[hard],Q0[hard]):raise ArithmeticError("The literal comparison core changed")
        pair=snapshot();emit("ACTUAL_TRUE_JOINT_XYZ_Q_G_D_ACCEPTED",**record)
    fine=new_bank(*cfg["independent_final_grid"],offset=cfg["independent_final_offset"])
    fineQ=chart.six(fine)
    for c in extra:fineQ=compose_layer(fineQ,c,cells,cutoff_s)
    fineW=carrier.evaluate(fine);fineprice=prices(fineW,invsqrt(target.pullback(fineQ)),len(fine),r,D,orientation,ray)
    if fineprice is None:raise ArithmeticError("The independent true joint world lost rank")
    worst=hot(fineprice)
    np.savez_compressed(out/"independent-new-Cauchy-cap-witnesses.npz",material_points=fine[worst],
                        complete_relative_errors=fineprice["relative_error"][worst],focal_ratios=1+fineprice["focal"][worst])
    pair=snapshot()
    result=dict(initial=initial,final=scalars(state),final_geometry_merit=merit(state,r,D,cfg["support_floor"]),
        actual_accepted_joint_steps=accepted,actual_new_world_steps=new_world_steps,actual_new_comparison_layers=new_map_steps,
        actual_setup_world_steps=setup_world_steps,total_cap_vertical_translation=str(total_translation),
        actual_Cauchy_height=height,fixed_reference_definition_sha256=target.definition_sha256,
        fixed_metric_audit=fixed_metric_audit,common_metric_variables=0,
        initial_diameter_budget_before_translation=inheritedD,
        new_reference_and_central_cylinder_parameters_are_frozen_for_this_solve=True,
        actual_new_global_metric_steps=new_metric_steps,actual_new_diameter_steps=new_diameter_steps,
        actual_diameter_bound=D,actual_normal_radius=r,minimum_allowed_diameter_bound=cfg["minimum_diameter_bound"],
        radius_is_not_smaller_than_one_tenth_of_the_same_saved_D=bool(Fraction.from_float(r)>=Fraction.from_float(D)/10),total_world_steps=int(parent["accepted_new_world_steps"])+setup_world_steps+new_world_steps,
        total_complete_comparison_layers=len(extra),whole_material_bank=n,selected_last_proposal_points=len(work),
        independent_points=len(fine),independent=scalars(fineprice),
        independent_geometry_merit=merit(fineprice,r,D,cfg["support_floor"]),actual_pair=pair,
        actual_complete_positive_control_certificate=target.exact_positive_control_certificate(),
        full_historical_bank_preserved=True,all_current_rejected_trial_hotspots_kept_in_next_proposal=True,
        all_saved_historical_rejected_trial_feet_mandatory=True,cumulative_mandatory_physical_feet=len(mandatory_pool),
        every_trial_physical_bank_priced_before_map_and_target_guards=True,
        physical_bins_are_mandatory_in_proposals=True,physical_activity_bins=cfg["physical_activity_bins"],
        whole_raw_Cartesian_increment_Hessian_control_trust=cfg["world_Hessian_control_trust"],
        physical_construction_Q_and_cap_g_fixed=True,complete_Cauchy_core_nonposition_jets_fixed=True,
        new_initial_central_cylinder_length_explicit=True,physical_setup_translation_is_not_time_motion=True,
        shared_jet_core_certificate_does_not_automatically_certify_the_rounded_outer_world=True,
        no_continuous_full_Gram_or_closed_reach_certificate_claimed=True,no_completion_claimed=True,
        inherited_previous_physical_audit=previous.get("inherited_previous_physical_audit",previous.get("physical_first_second_derivative_audit")),
        finite_diameter_guard_is_not_a_continuous_initial_diameter_certificate=True,
        wall_seconds=time.perf_counter()-began)
    save(out/"actual-true-joint-XIQgD-summary.json",result);emit("ACTUAL_TRUE_JOINT_XYZ_Q_G_D_RESULT",**result)

if __name__=="__main__":main()
