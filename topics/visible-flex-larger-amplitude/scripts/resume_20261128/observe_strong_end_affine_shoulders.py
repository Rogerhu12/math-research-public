"""Observe one complete Run123 family with its own public note and original finite receipt."""
import argparse
from contextlib import suppress
from copy import deepcopy
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import time
import traceback
from observe_run48_readme_publications import (
    LiveLog, READ_SINCE_PUBLICATION, REPOSITORY, TOPIC, blob_at, checked_pull,
    collect_fields, file_info, freeze_source, git, observation, revision, sha, timestamp,
)
import observe_prescribed_exit_shoulders as inherited

core=inherited.core
runner=core.parent.density.macro.original.runner
receipt=core.parent.receipt
original_durable=receipt.durable_measurements

SHAPE=("minimum_strong_end_retained_fraction","maximum_strong_end_energy","maximum_measured_projection_minus_exact_orthogonal_energy","maximum_strong_end_length_exchange","maximum_strong_end_first_angular_exchange","maximum_strong_end_second_angular_exchange","minimum_strong_end_true_curvature_reserve","maximum_strong_end_used_curvature_derivative_reserve","minimum_R974_anchor_retention","maximum_R974_paid_anchor_length_change","maximum_R974_measured_direction_loss",
       "maximum_R974_actual_squared_word_integral","maximum_R974_dwell_curvature_analytic_upper","maximum_actual_absolute_common_roll","maximum_actual_absolute_common_roll_angular_derivative",
       "maximum_actual_absolute_common_roll_second_derivative","maximum_roll_envelope","minimum_roll_anchor_retained_fraction",
       "maximum_roll_length_payment","maximum_actual_common_frame_endpoint_position_residual",
       "maximum_actual_common_frame_endpoint_angular_residual","maximum_actual_common_frame_endpoint_second_residual","minimum_R950_same_angle_anchor_ratio","minimum_R950_same_angle_normalization",
       "maximum_R950_optional_one_added","maximum_R950_optional_four_added",
       "maximum_R950_optional_one_angular_derivative","maximum_R950_optional_four_angular_derivative",
       "maximum_R950_a04_at_actual_longitudes","minimum_true_endpoint_dwell_retained_ratio","maximum_actual_each_end_dwell_deduction",
       "maximum_sampled_arc_out_of_plane_height","maximum_true_arc_curvature_analytic_upper",
       "minimum_physical_lift_scale","maximum_old_clock_physical_inverse_residual",
       "minimum_physical_anchor_dwell","minimum_unscaled_covariance_around_returned_mean",
       "minimum_symmetric_scale","minimum_continuous_squared_slope_room","maximum_scale_cost_amplitude",
       "maximum_scale_cost_curvature","maximum_scale_cost_signed_cross_integral","maximum_scale_cost_added_squared_integral",
       "maximum_same_position_JVP_real_secant_gap","maximum_same_position_transpose_contraction_gap")
COMPACT=("family_matrix_actual_execution","summary","runner_output_inventory","finite_stage_conclusions","measured_stage_values",
    "frozen_macro_lip_fields_measured_values","frozen_macro_lip_fields","finite_terminal_conclusions",
    "returned_mesh_identities","four_piece_physical_torus","terminal_true_phase_counts",
    "R881_shared_finite_model_statements","R974_curved_material_label_final","nonplanar_turn_stage_headlines","nonplanar_turn_final_family_headlines")


def pick(d,keys):
    return {k:d[k] for k in keys if isinstance(d,dict) and k in d}


def physical(v):
    if not isinstance(v,dict):
        return v
    return {k:dict(**pick(t,("requested_phases","returned_phases","original_failures")),
                   extrema=pick(t.get("extrema",{}),SHAPE)) for k,t in v.items()
            if k in ("inner","outer") and isinstance(t,dict)}


def straight_three(data):
    if not isinstance(data,dict):
        return {}
    if "error" in data:
        return {"error":deepcopy(data["error"])}
    out={}
    for side,y in data.items():
        if not isinstance(y,dict):
            continue
        a=pick(y,("requested_phases","returned_phases","angles","evaluated_dwell_longitudes",
                  "zero_width","positive_but_three_distinct_labels_unrepresentable","initial_error"))
        a["errors"]=y.get("errors",[])
        a["worst"]={}
        for key,row in y.get("worst",{}).items():
            a["worst"][key]=pick(row,("value","waypoint","phase","psi","upper_to_lower_arclength",
                                 "initial_qq","initial_lq","actual_qq","actual_lq","represented_actual_operator",
                                 "actual_world_direction_derivative_squared","dwell_start","dwell_length"))
        out[side]=a
    return out


def reduce_three(data):
    if not isinstance(data,dict) or "error" in data:
        return data if isinstance(data,dict) else {}
    result={}
    for side in ("outer","inner"):
        if not isinstance(data.get(side),dict):
            continue
        row=data[side]
        saved=pick(row,("requested_phases","returned_phases","positive_triples","column_names","maximum_abs_by_column","errors"))
        by=row.get("worst_by_bank",{})
        if by:
            peak=max(by.values(),key=lambda r:r["maximum_weighted_difference"])
            keys=("assigned_bank","phase","psi","upper_to_lower_arclength","actual_segments",
                  "actual","own_initial","signed_difference","maximum_weighted_difference",
                  "worst_label","worst_column","maxima_abs_over_bank")
            saved["largest_true_response"]=pick(peak,keys)
            if "observed" in by:
                saved["original_three_marked_labels"]=pick(by["observed"],keys)
            saved["component_maxima_by_curved_interval"]={k:r["maxima_abs_over_bank"] for k,r in by.items()}
        result[side]=saved
    if "straight_comparison_same_old_words" in data:
        plain=straight_three(data["straight_comparison_same_old_words"])
        result["separate_straight_comparison"]={side:{k:v.get("value") for k,v in r.get("worst",{}).items()}
            for side,r in plain.items() if isinstance(r,dict)}
    return result


def repo_headlines(records):
    compact=original_durable(records)
    chosen={k:compact[k] for k in COMPACT if k in compact}
    for k,v in compact.items():
        if "mesh" in k or k in ("terminal_supplements","summary","complete_returned_terminal_meshes"):
            chosen[k]=v
    return chosen


def documents(value,note):
    records,files=inherited.documents(value,note)
    root=Path(value["command"][-1])
    stage_rows={}
    details={}
    for path in sorted(root.glob("stage-*-return.json")):
        parts=core.read(path,{"actual","history","independent_endpoint_domain","independent_complete_matching_width","analytic_bounds","stage","status","error"})
        history=parts.get("history") or {}
        actual=parts.get("actual") or {}
        response=history.get("physical_shape_response") or {}
        locations=actual.get("central_nonplanar_gram_addresses") or {}
        item=pick(parts,("stage","status","error"))
        item.update(pick(response,("accepted_steps","completed_iterations","original_word_change_by_lip","strong_end_word_change_by_lip_end")))
        for name,loc in locations.items():
            item[name]=pick(loc,("phase","material_x","psi","upper_to_lower_arclength","segment_kind",
                 "turn_or_dwell_index","signed_physical_gram_change_ll_lq_qq","signed_relative_eigenvalues","error"))
            diag=loc.get("symmetric_response_at_this_material_site") or {}
            free=diag.get("R950_two_true_dwell_slope_directions",{}).get("R971_common_rotation_and_two_physical_lengths",{})
            if free:
                item[name]["common_roll"]=pick(free,("physical_roll","roll_angular_first",
                    "actual_absolute_physical_three_column_determinant","actual_physical_three_column_singular_values"))
            for count,key in ((2,"two_length_slope_local_angular_fit"),(3,"two_lengths_and_roll_local_angular_fit")):
                if key in diag:
                    item[name][f"local_{count}_column_angular_fit"]=pick(diag[key],("mixed_constraint_resolved",
                        "mixed_residual","minimum_angular_squared_norm","target_initial_angular_squared_norm",
                        "target_minus_minimum","remaining_position_rank"))
        bound=(parts.get("analytic_bounds") or {}).get("all_expanded_annuli")
        if bound:
            item["strong_end_expanded_annular_bound"]=pick(bound,("common_fixed_director_intervals",
                         "maximum_node_polynomial_residual","whole_native_polynomial_residual_upper",
                         "expanded_same_finite_F0_relative_gram_upper","expanded_gram_below_1e_minus_6",
                         "expanded_single_reach_lower","both_expanded_annuli_reach_lower","error"))
        stage_rows[path.name]=item
        training={k:v for k,v in response.items() if k not in ("first","last","curved_dwell_word_change_by_dwell_profile_and_normal")}
        for step in ("first","last"):
            if step in response:
                training[step]=pick(response[step],("objective","original_word_gradient_norm",
                    "strong_end_gradient_by_lip_and_end","physical_vector_targets","old_R932_turn_gradient_norm","curved_dwell_word_gradient_by_lip_dwell","common_roll_word_gradient_by_lip","optional_straight_word_gradient_by_lip","symmetric_word_gradient_norm","nonplanar_word_gradient_norm","by_lip_and_turn","error"))
        spectral=pick(history.get("actual_extreme_gram_training"),("phase_count","full_central_metric_sites",
            "minimum_addressed_eigengap","worst_by_lip","strong_end_physical_vector_targets","two_word_response_at_each_lip_true_validation_extreme","original_at_phase_0p875","same_position_derivative_checks","derivative_error"))
        new_training=(history.get("actual_extreme_gram_training") or {}).get("curved_dwell_true_gram_and_slopes")
        if new_training:
            item["R974_true_five_rows"]=[dict(side=y["side"],examined_triples=y["examined_triples"],
                 selected_scalar_rows=y["actual_selected_scalar_rows"],
                 worst_each_physical_column=[max(r["maxima_abs_over_bank"][i] for r in y["worst_by_bank"].values()) for i in range(5)])
                 for y in new_training]
        if spectral:
            item["true_spectral_target"]=pick(spectral,("phase_count","full_central_metric_sites","minimum_addressed_eigengap"))
            item["worst_trained_lip_eigenvalues"]=[r["signed_branch"] for r in spectral.get("worst_by_lip",[])]
        bounds=actual.get("curved_interval_three_material_labels") or {}
        three=reduce_three(bounds)
        if three:
            item["curved_three_label_maxima"]={side:r.get("maximum_abs_by_column") for side,r in three.items() if side in ("inner","outer")}
        details[path.name]={"three_material_labels":three,"training":training,"validation":locations,"true_eigen_training":spectral,
                "moments":physical(parts.get("independent_endpoint_domain")),
                "training_worst":[pick(a,("piece","maximum_true_initial_operator","maximum_mixed_difference",
                    "maximum_angular_difference","physical_l","material_psi","alpha")) for a in history.get("lips",[])]}
    if stage_rows:
        records["nonplanar_turn_stage_headlines"]=inherited.table(stage_rows)
    if value.get("terminal"):
        if details:
            records["nonplanar_turn_stage_response"]=inherited.table(details)
        frozen={}
        for path in sorted(root.rglob("fixed-field-refinement.json")):
            for row in core.read(path,{"evaluations"}).get("evaluations",[]):
                for label,entry in (("fixed",row),("original physical rediscretization",row.get("original_complete_rediscretization"))):
                    if isinstance(entry,dict):
                        key=f"{path.relative_to(root)} {row['level']} {label}"
                        frozen[key]=dict(addresses=entry.get("central_nonplanar_gram_addresses"),
                            moments=physical(entry.get("positive_endpoint_domain")),
                            three_material_labels=reduce_three(entry.get("curved_interval_three_material_labels") or {}))
        if frozen:records["nonplanar_turn_frozen_response"]=inherited.table(frozen)
        ends={}
        for path in sorted(root.rglob("positive-endpoint-terminal.json")):
            ends[path.relative_to(root).as_posix()]=physical(core.read(path,{"inner","outer","error"}))
        if ends:records["nonplanar_turn_final_family_headlines"]=inherited.table(ends)
        final_bounds={}
        for path in sorted(root.rglob("curved-interval-three-label-terminal.json")):
            final_bounds[path.relative_to(root).as_posix()]=reduce_three(core.read(path,{"inner","outer","error","straight_comparison_same_old_words"}))
        if final_bounds:records["R974_curved_material_label_final"]=inherited.table(final_bounds)
    else:
        records=repo_headlines(records)
        if details:
            last=max(details)
            records["current_actual_nonplanar_response"]={last:details[last]}
    summary=root/"summary.json"
    family_observation={"family":value["matrix_family"],"coordinator_pid":value.get("child_pid"),
        "scope":"only the original stages, parent, refinements and terminal of this matrix family"}
    if summary.is_file():
        family_observation.update(core.read(summary,{"selected_original_coarse_stage","finished","matrix_family_exception"}))
    workers=root/"matrix-coarse-workers.json"
    if workers.is_file():
        family_observation["original_coarse_workers"]=json.loads(workers.read_bytes())
    records["family_matrix_actual_execution"]=family_observation
    return records,files


def supervise_family(request_path, setup_conclusion, family):
    if os.environ.get("GITHUB_ACTIONS")!="true" or os.environ.get("GITHUB_REPOSITORY")!=REPOSITORY:
        raise RuntimeError("This scientific entry runs on the designated public GitHub Actions repository")
    repo=Path(os.environ["GITHUB_WORKSPACE"]).resolve()
    os.chdir(repo)
    trigger=os.environ["GITHUB_SHA"]
    revision(trigger+"^{commit}")
    request_relative=str(request_path.resolve().relative_to(repo))
    request_raw=blob_at(trigger,request_relative)
    request=json.loads(request_raw)
    run,attempt=os.environ["GITHUB_RUN_ID"],os.environ["GITHUB_RUN_ATTEMPT"]
    matrix = request["family_execution"]
    if family not in matrix["families"]:
        raise ValueError("Unexpected Run123 matrix family")
    prefix=request["attempt_note_prefix"]+"-"+family
    note=TOPIC+"/notes/"+prefix+"-"+run+"-"+attempt+".json"
    work=Path(os.environ["RUNNER_TEMP"])/(prefix+"-"+run+"-"+attempt)
    work.mkdir()
    frozen=work/"source"
    out=work/"field"
    adapter=request["control_only"]["family_execution_adapter"]
    script=frozen/adapter["path"]
    params=frozen/request["scientific_inputs"]["parameters"]["path"]
    command=[sys.executable,"-u",str(script),"--params",str(params),"--family",family,"--out",str(out)]
    contract=json.dumps(dict(commit=trigger,inputs=request["scientific_inputs"],family=family,adapter=adapter,argv=command),
        sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    git("config","user.name","math-research Actions")
    git("config","user.email","41898282+github-actions[bot]@users.noreply.github.com")
    base=checked_pull()
    READ_SINCE_PUBLICATION.append([timestamp(),base])
    value=dict(schema=request["actual_observation_schema"],run_number=request["run_number"],
        handoff_marker=matrix["handoff_markers"][family], matrix_family=family,
        matrix_job_name="Run123 "+family+" complete physical family",
        declared_execution_adapter=adapter, actual_frozen_execution_adapter=None,
        run=run,attempt=attempt,source_commit=trigger,initial_readme_checked_commit=base,
        command_identity_sha256=sha(contract),request=dict(path=request_relative,bytes=len(request_raw),sha256=sha(request_raw)),
        scientific_inputs=request["scientific_inputs"],actual_frozen_inputs=None,
        command=command,runner_scope="public ubuntu-latest 4 vCPU 16 GB",python=sys.version,
        machine=platform.machine(),system=platform.platform(),actual_logical_cpu_count=os.cpu_count(),
        actual_cpu_affinity=(sorted(os.sched_getaffinity(0)) if hasattr(os,"sched_getaffinity") else None),
        setup_python_step=setup_conclusion,
        run_started_utc=timestamp(),phase="initialization",terminal=False,child_started=False,
        child_pid=None,child_returncode=None,latest_observed_scalar_line=None,scientific_summary=None,
        whole_runner_field_files=None,scientific_sampled_success_inferred_by_launcher=False,
        exact_metric_or_global_geometry_inferred_by_launcher=False)
    process=None
    stdout=None
    last_summary=None
    completed_stages=0
    last_status=None
    observed=0
    last_publish=0.
    last_sync=time.monotonic()
    try:
        inputs=dict(request["scientific_inputs"],family_execution_adapter=adapter)
        captured=freeze_source(trigger,frozen,inputs)
        value["actual_frozen_execution_adapter"]=captured.pop("family_execution_adapter")
        value["actual_frozen_inputs"]=captured
        if setup_conclusion!="success":
            raise RuntimeError("The pinned Python setup returned "+setup_conclusion)
        env=dict(os.environ)
        for key in ("GITHUB_TOKEN","GH_TOKEN","ACTIONS_RUNTIME_TOKEN","ACTIONS_ID_TOKEN_REQUEST_TOKEN"):
            env.pop(key,None)
        env.update(request["scientific_environment"])
        env["GITHUB_WORKSPACE"]=str(frozen)
        install=[sys.executable,"-m","pip","install","--disable-pip-version-check","--no-input",
            "--only-binary=:all:",*request["dependencies"]]
        value.update(phase="installing-declared-numerical-dependencies",dependency_command=install)
        runner.publish_live(value,note)
        dependency=subprocess.run(install,cwd=frozen,env=env,check=False)
        value["dependency_returncode"]=dependency.returncode
        if dependency.returncode:
            raise RuntimeError("Pinned numerical dependency install returned "+str(dependency.returncode))
        from importlib.metadata import version
        package_names=[spec.split("==",1)[0] for spec in request["dependencies"]]
        value["actual_numeric_versions"]={name:version(name) for name in package_names}
        out.mkdir()
        value["scientific_environment"] = dict(request["scientific_environment"])
        value["phase"]="scientific-entry"
        process=subprocess.Popen(command,cwd=frozen,env=env,stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT,start_new_session=True)
        stdout=LiveLog(process.stdout,work/"complete-scientific-stdout-stderr.log")
        stdout.thread.start()
        value.update(child_started=True,child_pid=process.pid,child_started_utc=timestamp())
        runner.publish_live(value,note)
        last_publish=time.monotonic()
        while process.poll() is None:
            time.sleep(request["observe_period_seconds"])
            now=time.monotonic()
            snap=observation(out/"summary.json")
            digest=snap["file"]["sha256"] if snap else None
            count,line,_=stdout.sample()
            scientific=snap.get("complete_small_json") if snap else None
            stages=scientific.get("stages",[]) if isinstance(scientific,dict) else []
            status=scientific.get("status") if isinstance(scientific,dict) else None
            stage_changed=(digest is not None and digest!=last_summary
                and (len(stages)!=completed_stages or status!=last_status))
            scalar_due=(count!=observed or digest!=last_summary) and now-last_publish>=request["live_scalar_publish_period_seconds"]
            if (stage_changed or scalar_due) and now-last_publish>=request["minimum_publish_retry_seconds"]:
                value.update(phase="candidate-return" if stage_changed else "live-scalar",
                    observed_utc=timestamp(),latest_observed_scalar_line=line,
                    original_scalar_line_count=count,scientific_summary=snap)
                last_publish=now
                if runner.publish_live(value,note):
                    observed,last_summary=count,digest
                    completed_stages,last_status=len(stages),status
                    last_sync=now
            if now-last_sync>=request["readme_pull_period_seconds"]:
                value.update(phase="readme-maintenance",observed_utc=timestamp())
                if runner.publish_live(value,note):
                    last_sync=time.monotonic()
        stdout.thread.join()
        process.stdout.close()
        count,line,tail=stdout.sample()
        value.update(child_returncode=process.returncode,child_returned_utc=timestamp(),
            phase="scientific-return",latest_observed_scalar_line=line,original_scalar_line_count=count,
            scientific_summary=observation(out/"summary.json"),stdout_stderr=file_info(stdout.path),
            whole_runner_field_files=collect_fields(out,work),
            complete_scientific_stdout_and_runner_field_retained=True)
        if process.returncode:
            value["returned_terminal_log_lines"]=tail
        if stdout.error:
            value["stdout_capture_error"]=stdout.error
        if value["scientific_summary"] is None:
            value["scientific_summary_unavailable"]="the child returned without its summary.json"
    except BaseException as error:
        if process is not None and process.poll() is None:
            with suppress(ProcessLookupError):
                os.killpg(process.pid,signal.SIGTERM)
            try:process.wait(timeout=15)
            except subprocess.TimeoutExpired:
                with suppress(ProcessLookupError):
                    os.killpg(process.pid,signal.SIGKILL)
                process.wait()
        if stdout is not None:
            stdout.thread.join(timeout=30)
            if stdout.path.exists():value["stdout_stderr"]=file_info(stdout.path)
        value.update(phase="runner-or-entry-error",returned_utc=timestamp(),
            exception=dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()),
            child_returncode=None if process is None else process.returncode,
            scientific_summary=observation(out/"summary.json"),whole_runner_field_files=collect_fields(out,work) if out.exists() else [])
    value["terminal"]=True
    value["final_observed_utc"]=timestamp()
    final_body=(json.dumps(value,ensure_ascii=False,indent=2,allow_nan=False)+"\n").encode()
    (work/"complete-runner-conclusion.json").write_bytes(final_body)
    print(json.dumps(file_info(work/"complete-runner-conclusion.json")),flush=True)
    while True:
        try:
            if runner.publish(value,note):
                break
        except Exception as error:
            message=str(error)
            if any(reason in message for reason in ("Changed README at ","foreign attempt owns",
                    "terminal record cannot be replaced","Duplicate scientific run","Unexpected local change")):
                raise
            print(json.dumps(dict(terminal_publication_retry=message,utc=timestamp())),flush=True)
        time.sleep(20)
    rc=value["child_returncode"]
    if rc is not None and rc!=0:
        return rc if rc>=0 else 128-rc
    if value["phase"]=="runner-or-entry-error" or value["scientific_summary"] is None:
        return 1
    return 0


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--request",type=Path,required=True)
    parser.add_argument("--setup-conclusion",required=True)
    parser.add_argument("--family",required=True)
    args=parser.parse_args()
    # The inherited reducer replaces its private sheet fields with labels.
    # Give it a fresh nested observation on every publication of a cached stage.
    macro=core.parent.density.macro
    cached_piece=macro.piece_stage
    def independent_piece(name,sha):
        return deepcopy(cached_piece(name,sha))
    macro.piece_stage=independent_piece
    receipt.durable_measurements=repo_headlines
    identities=core.parent.density.macro.original.identities
    publish_with_original_identity_filter=identities.publish

    def publish_family_note(value,note):
        # Each runner has checked every physical file against the same immutable
        # request. Keep the returned matches and mismatches for this job. The
        # large common declaration already has its own complete byte identity.
        clean=dict(value)
        original=value.get("complete_public_source_bindings")
        if isinstance(original,dict) and isinstance(original.get("declared_sources"),dict):
            binding=dict(original)
            rows=binding.pop("declared_sources")
            ordered=json.dumps(rows,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                               allow_nan=False).encode("utf-8")
            binding.update(declared_role_count=len(rows),declared_identity_map_sha256=sha(ordered),
                           declared_source_request_pointer="/scientific_inputs",
                           identity_projection=["path","bytes","sha256","git_blob_sha"],
                           projection_encoding="UTF-8 JSON; recursive sorted keys; no whitespace or trailing LF")
            clean["complete_public_source_bindings"]=binding
        return publish_with_original_identity_filter(clean,note)

    identities.publish=publish_family_note
    receipt.install(runner,identities,documents)
    raise SystemExit(supervise_family(args.request,args.setup_conclusion,args.family))
