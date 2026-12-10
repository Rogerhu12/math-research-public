"""Repair the literal 20711329 field using both fully persisted contact banks."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
import r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema as moving
import r940_stream_the_complete_radial_mean_metric_derivatives_and_refine_the_actual_physical_cap_in_nested_spaces as streamed
dense=moving.dense
parent=moving.parent

class AllRestoredExtrema(moving.MovingExtremaBank):
    def __init__(self,seed,directions,cfg,offset):
        super().__init__(seed,directions,cfg,offset)
        self.remember(cfg["_inherited_extrema_addresses"])
    def scan(self,z,cfg):
        local=dict(cfg);local["dense_geometry"]=self.cfg["dense_geometry"]
        return super().scan(z,local)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3])
    out.mkdir(exist_ok=True,parents=True);cfg["_physical_contact_output"]=str(out)
    names=[cfg["new_core_member_name"],"chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",
           cfg["physical_parent_member_name"]]
    paths=[next(root.rglob(n)) for n in names]
    digests=[hashlib.sha256(p.read_bytes()).hexdigest() for p in paths]
    if digests!=[cfg["new_core_member_sha"],cfg["parent_member"],cfg["physical_parent_member"]]:
        raise ArithmeticError(("incorrect actual repair input",digests))
    meta=dict(np.load(paths[0]));meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,np.load(paths[1]),cfg)
    saved=np.load(paths[2]);z=saved["physical_coefficients"].copy()
    directions=parent.Directions(seed.b,int(saved["radial_basis"]),int(saved["frequency"]),int(saved["degree"]))
    if len(z)!=1180:raise ArithmeticError("not the returned full nested field")
    addresses=[];contact_identity=[]
    for name,count in cfg["retained_contact_counts"].items():
        f=next(root.rglob(name));a=np.load(f,allow_pickle=False)
        if not np.array_equal(a["last_priced_physical_coefficients"],z):
            raise ArithmeticError(("contact bank belongs to another actual field",name))
        if str(a["source_parent"])!=cfg["contact_source_parent"]:
            raise ArithmeticError(("wrong contact ancestry",name,str(a["source_parent"])))
        q=a["material_addresses"]
        if q.shape!=(count,2) or not np.isfinite(q).all():
            raise ArithmeticError(("wrong saved contact addresses",name,q.shape,count))
        addresses.append(q)
        contact_identity.append(dict(member=name,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),addresses=count))
    report_path=next(root.rglob("whole-dense-physical-contact-exchange.json"))
    report=json.loads(report_path.read_text())
    if report["final_member"]["sha256"]!=digests[2] or report["identity"]["actual_physical_parent"]!=cfg["contact_source_parent"]:
        raise ArithmeticError("saved complete report belongs to another return")
    maxima=[]
    def keep(row):
        if not isinstance(row,dict):return
        if "worst_focal_t_u" in row:maxima.append(row["worst_focal_t_u"])
        elif "worst_focal_y_u" in row:
            y,u=row["worst_focal_y_u"];maxima.append([float(np.arccos(y)),u])
    keep(report["initial"]["dense"]);keep(report["final_geometry"]);keep(report["independent_geometry"])
    keep(report.get("whole_independent_grid",{}))
    for trial in report["trials"]:keep(trial.get("geometry",{}))
    if len(maxima)<23:raise ArithmeticError("missing saved accepted/rejected trial extrema")
    addresses.append(np.asarray(maxima,float))
    contact_identity.append(dict(member=report_path.name,sha256=hashlib.sha256(report_path.read_bytes()).hexdigest(),
                                 saved_trial_maxima=len(maxima),accepted_old_steps=report["accepted"]))
    explicit=np.asarray(cfg["newly_exposed_focal_addresses"],float)
    addresses.append(explicit)
    cfg["_inherited_extrema_addresses"]=np.vstack(addresses)
    identity=dict(seed_member=digests[0],original_world=digests[1],actual_physical_parent=digests[2],
                  new_core=[seed.dev.n,seed.dev.nr],spectral_parameters=[seed.b,seed.end,seed.g0,seed.rate],
                  spectral_modes=len(seed.k)-1,restored_contacts=contact_identity,
                  new_exposed_contacts=explicit.tolist(),directions=len(z),
                  initial_status="20711329 is an actual repair input: its independent radius-.286 focal price exceeds one",
                  continuation="restore both actual banks and every saved trial maximum; geometry first, then all metric signs",
                  scope="actual two-jets only; no inherited finite geometry price or continuum tube")
    (out/"actual-repaired-1180-input-identity.json").write_text(json.dumps(identity,indent=2)+"\n")
    print("ACTUAL_REPAIRED_1180_INPUT "+json.dumps(identity),flush=True)
    parent.Prepared=streamed.Prepared
    dense.GeometryBank=AllRestoredExtrema
    dense.continue_world(seed,directions,z,cfg,out,identity)

if __name__=="__main__":main()
