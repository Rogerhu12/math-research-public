"""Try the untried qualified direction of the unchanged actual 34th field.

Native 47996672939 retained a valid reserved-cone direction, then discarded
it when a later exchange returned None. This source restores that exact
vector, its original frame, and the LATEST expanded working set. There is
no replay of either cone, of the old PDE, or of a previous physical step.
The original complete-field nonlinear, hard, chart and mesh gates remain.
"""
from pathlib import Path
import json,sys
import numpy as np
import retained_two_bank_parent as R

K,B,S=R.K,R.B,R.S
original_audit=K.State.audit
RUN_ROOT=None
RUN_OUT=None
CFG=None
RESTORED=False
INITIAL=None
HISTORY=None
RAW=None
SAVED=None
DEFINITION=None

def read_original_inputs(cfg,root,out):
    global INITIAL,HISTORY,RAW,SAVED,DEFINITION
    initial_path=B.named(root,cfg["retained_direction_initial_member"])
    INITIAL=json.loads(initial_path.read_text())
    HISTORY=json.loads(B.named(root,cfg["retained_direction_history_member"]).read_text())
    if not HISTORY or HISTORY[0].get("accepted",True) is not False:
        raise ArithmeticError("The exact failed exchange history was not restored")
    exchanges=HISTORY[0]["exchanges"]
    first=exchanges[0]
    if first["cone"]["raw_solver_iterate_member"]!="actual-joint-focal-raw-cone-001.npz":
        raise ArithmeticError("This is not the retained first qualified reserved cone")
    if len(exchanges)<2 or exchanges[-1]["cone"].get("predicted_full_log_bound") is not None:
        raise ArithmeticError("The original later empty cone return was not located")
    report=first["cone"]
    if report["status"] not in ("Solved","AlmostSolved"):
        raise ArithmeticError("The original direction was never solver-qualified")
    if report["maximum_original_unscaled_violation"]>cfg["cone_raw_tolerance"]:
        raise ArithmeticError("The original direction failed its actual unscaled cones")
    RAW=np.load(B.named(root,cfg["retained_raw_cone_member"]))
    SAVED=np.load(B.named(root,cfg["retained_direction_member"]))
    DEFINITION=np.load(B.named(root,cfg["retained_bank_definition_member"]))
    old=np.load(B.named(root,cfg["physical_member"]))
    latest=np.load(B.named(root,cfg["latest_unchanged_complete_parent_member"]))
    parent=np.load(B.named(root,cfg["parent_checkpoint_member"]))
    if int(latest["new_joint_steps_accepted"])!=0 or int(latest["prior_joint_steps_restored"])!=34:
        raise ArithmeticError("The latest completed parent was not the unchanged 34th field")
    if np.any(parent["parameters"]!=0):
        raise ArithmeticError("The latest parent contains an actual update; an old vector cannot be reused")
    same={}
    for key in ("world_six_global_rows","pole_six","V"):
        same[key]=bool(np.array_equal(old[key],latest[key]))
    if not all(same.values()):
        raise ArithmeticError(("The original physical frame is not exactly the latest actual parent",same))
    if len(parent["metric_sites"])<cfg["minimum_retained_metric_sites"] or len(parent["geometry_sites"])<cfg["minimum_retained_geometry_sites"]:
        raise ArithmeticError("The expanded actual working set was truncated")
    record=dict(original_native_run=47996672939,
        original_raw_member=report["raw_solver_iterate_member"],
        original_qualified_cone=report,
        original_later_empty_cone=exchanges[-1]["cone"],
        original_full_linear_check=first["full_linear"],
        complete_original_physical_arrays_bitwise_equal_to_latest_parent=same,
        latest_metric_sites=int(len(parent["metric_sites"])),
        latest_geometry_sites=int(len(parent["geometry_sites"])),
        latest_accepted_steps=int(latest["new_joint_steps_accepted"]),
        previous_cone_or_PDE_solves_repeated=0,
        no_old_finite_trial_exists=True,
        actual_finite_trials_still_required=True)
    K.old_save(out/"retained-qualified-direction-and-overwritten-return.json",record)
    K.old_emit("ACTUAL_RETAINED_QUALIFIED_JOINT_DIRECTION",record)

def same_original_basis(M):
    pairs=(("physical_parameter_scales",M.scales),
           ("coordinate_parameter_scales",M.qscales),
           ("coarse_orbit_centers",M.orbits))
    for key,current in pairs:
        if not np.array_equal(DEFINITION[key],current):
            raise ArithmeticError(("The saved direction's original basis or scaling changed",key))
    if not np.array_equal(RAW["physical_and_coordinate_active_ids"],M.active):
        raise ArithmeticError("The original complete active-coordinate layout changed")

def retained_parameter_audit(self):
    M=self.view.model;same_original_basis(M)
    if np.any(self.z!=0):
        raise ArithmeticError("A retained zero-base audit was requested at a new field")
    audit=dict(INITIAL["new_parameter_chain_audit"])
    audit.update(previous_parameter_chain_audit_repeated=False,
        retained_parameter_audit_native_run=47996672939,
        same_complete_physical_parent_and_both_banks=True)
    return audit

def restore_qualified_direction(state,cfg):
    global RESTORED
    if RESTORED:raise ArithmeticError("The old qualified direction must be tried at most once")
    M=state.view.model;same_original_basis(M)
    if not np.array_equal(SAVED["at_parameters"],state.z) or not np.array_equal(RAW["base_parameters"],state.z):
        raise ArithmeticError("The retained direction is being applied at the wrong true parameter base")
    if str(RAW["solver_status"]) not in ("Solved","AlmostSolved"):
        raise ArithmeticError("An unqualified raw vector cannot be used")
    raw=np.asarray(RAW["solver_vector"]);ids=np.asarray(RAW["physical_and_coordinate_active_ids"],int)
    scale=np.asarray(RAW["right_scales"])
    recovered=np.zeros(M.size);recovered[ids]=raw[:len(ids)]*scale
    direction=np.asarray(SAVED["direction"])
    if not np.array_equal(recovered,direction):
        raise ArithmeticError("The saved direction differs from its original scaled solver vector")
    K.assert_affine_direction(M,direction)
    report=dict(HISTORY[0]["exchanges"][0]["cone"])
    report.update(saved_qualified_direction_restored=True,
        current_metric_sites=len(state.view.mi),current_geometry_sites=len(state.view.gi),
        old_cone_solve_repeated=False,
        enlarged_working_set_is_not_claimed_feasible_by_the_old_cone=True,
        all_original_full_nonlinear_gates_required=True)
    # Restore a complete positive focal weight field from THIS actual
    # direction. The original full-field checker then computes the ray
    # guard and scores needed for new working points; no cone is solved.
    K.update_weights(M,K.current_full(M,state.z),direction,
        "retained qualified direction; original basis and base; no cone re-solve")
    state.refresh_weights()
    RESTORED=True
    K.old_emit("ACTUAL_RESTORED_CONE_USED_FOR_ITS_FIRST_TRUE_TRIAL",report)
    return direction.copy(),report

def run(cfg,root,out):
    global RUN_ROOT,RUN_OUT,CFG
    RUN_ROOT=root;RUN_OUT=out;CFG=dict(cfg);out.mkdir(parents=True,exist_ok=True)
    if cfg["outer_iterations"]!=1 or cfg["maximum_same_base_exchanges"]!=1:
        raise ArithmeticError("One retained direction must not become a repeated old-input loop")
    read_original_inputs(cfg,root,out)
    K.State.audit=retained_parameter_audit
    K.cone_direction=restore_qualified_direction
    R.run(cfg,root,out)
    result=json.loads((out/"summary.json").read_text())
    result.update(original_qualified_native_run=47996672939,
        previous_cone_solves_repeated=0,previous_PDE_solves_repeated=0,
        saved_direction_received_new_actual_nonlinear_trials=True,
        complete_latest_working_set_retained=True,
        completion_claimed=False)
    K.old_save(out/"summary.json",result)
    K.old_emit("ACTUAL_FIRST_FINITE_TRIAL_OF_RETAINED_JOINT_DIRECTION_RESULT",
        dict(new_joint_steps_accepted=result["new_joint_steps_accepted"],
             metric_sites=result["metric_sites"],geometry_sites=result["geometry_sites"],
             stop=result["stop"],final_full=result["final_full"],
             previous_cone_solves_repeated=0,previous_PDE_solves_repeated=0,
             completion_claimed=False))

if __name__=="__main__":
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
