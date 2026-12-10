"""Continue the literal returned chiral cap in an exactly nested physical space."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
import r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema as moving
import r940_stream_the_complete_radial_mean_metric_derivatives_and_refine_the_actual_physical_cap_in_nested_spaces as streamed

dense=moving.dense
parent=moving.parent

class RestoredExtrema(moving.MovingExtremaBank):
    def __init__(self,seed,directions,cfg,offset):
        super().__init__(seed,directions,cfg,offset)
        added=self.remember(cfg["_inherited_extrema_addresses"])
        self.restored_address_count=len(added)

    def scan(self,z,cfg):
        local=dict(cfg)
        local["dense_geometry"]=self.cfg["dense_geometry"]
        return super().scan(z,local)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);cfg["_physical_contact_output"]=str(out)
    names=[cfg["new_core_member_name"],"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",
           cfg["physical_parent_member_name"]]
    paths=[next(root.rglob(n)) for n in names]
    digests=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
    if digests!=[cfg["new_core_member_sha"],cfg["parent_member"],cfg["physical_parent_member"]]:
        raise ArithmeticError(("incorrect actual physical parent",digests))
    meta=dict(np.load(paths[0]));meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,np.load(paths[1]),cfg)
    saved=np.load(paths[2]);oldz=saved["physical_coefficients"]
    old=parent.Directions(seed.b,int(saved["radial_basis"]),int(saved["frequency"]),int(saved["degree"]))
    addresses=[];contact_identity=[]
    for name in cfg["inherited_contact_members"]:
        f=next(root.rglob(name));a=np.load(f,allow_pickle=False)
        if not np.array_equal(a["last_priced_physical_coefficients"],oldz):
            raise ArithmeticError(("the retained contacts were not priced on the same actual endpoint",name))
        if str(a["source_parent"])!=cfg["inherited_contact_source_parent"]:
            raise ArithmeticError(("wrong contact ancestry",name,str(a["source_parent"])))
        q=a["material_addresses"]
        if q.ndim!=2 or q.shape[1]!=2 or not np.isfinite(q).all():raise ArithmeticError("invalid retained addresses")
        if len(q)!=cfg["inherited_actual_contact_count"]:raise ArithmeticError(("unexpected surviving contact count",len(q)))
        addresses.append(q)
        contact_identity.append({"member":name,"sha256":hashlib.sha256(f.read_bytes()).hexdigest(),"addresses":len(q)})
    report_path=next(root.rglob(cfg["inherited_report_member"]))
    report=json.loads(report_path.read_text())
    if report["final_member"]["sha256"]!=digests[2] or report["identity"]["actual_physical_parent"]!=cfg["inherited_contact_source_parent"]:
        raise ArithmeticError("the saved candidate report belongs to another world")
    maxima=[]
    def keep(row):
        if not isinstance(row,dict):return
        if "worst_focal_t_u" in row:maxima.append(row["worst_focal_t_u"])
        elif "worst_focal_y_u" in row:
            y,u=row["worst_focal_y_u"];maxima.append([float(np.arccos(y)),u])
    keep(report["initial"]["dense"]);keep(report["final_geometry"]);keep(report["independent_geometry"])
    keep(report.get("whole_independent_grid",{}))
    for trial in report["trials"]:keep(trial.get("geometry",{}))
    if len(maxima)<20:raise ArithmeticError("the actual saved trial maxima were not recovered")
    addresses.append(np.asarray(maxima,float))
    contact_identity.append({"member":report_path.name,"sha256":hashlib.sha256(report_path.read_bytes()).hexdigest(),
                             "saved_trial_maxima":len(maxima),
                             "old_working_addresses_reported_but_not_persisted":report["final_geometry"]["extrema_search"]["retained_contacts"],
                             "reason":"the old independent scan overwrote the same output suffix; new banks use their own grid identity"})
    cfg["_inherited_extrema_addresses"]=np.vstack(addresses)
    directions,z=streamed.nested_refinement(old,oldz,cfg["new_radial_count"],cfg["nested_physical_frequency"])
    transfer=streamed.actual_refinement_gate(old,oldz,directions,z)
    identity={"seed_member":digests[0],"original_world":digests[1],"actual_physical_parent":digests[2],
              "new_core":[seed.dev.n,seed.dev.nr],"spectral_parameters":[seed.b,seed.end,seed.g0,seed.rate],
              "spectral_modes":len(seed.k)-1,"nested_transfer":transfer,"inherited_contacts":contact_identity,
              "new_continuation":"exact nested fields and complete mean-metric derivatives; surviving actual independent contacts and every saved trial maximum",
              "construction_budget":{"radius":cfg["radius"],"diameter_ceiling":cfg["diameter_ceiling"],
                                     "focal_goal":cfg["focal_goal"],"support_floor":cfg["support_floor"]},
              "scope":"every finite physical price is recomputed; no transferred tube or ideal-core certificate"}
    (out/"actual-nested-input-identity.json").write_text(json.dumps(identity,indent=2)+"\n")
    print("ACTUAL_NESTED_PHYSICAL_INPUT "+json.dumps(identity),flush=True)
    parent.save(out,"actual-exact-nested-start",z,directions,digests[0],digests[1],transfer)
    parent.Prepared=streamed.Prepared
    dense.GeometryBank=RestoredExtrema
    dense.continue_world(seed,directions,z,cfg,out,identity)

if __name__=="__main__":main()
