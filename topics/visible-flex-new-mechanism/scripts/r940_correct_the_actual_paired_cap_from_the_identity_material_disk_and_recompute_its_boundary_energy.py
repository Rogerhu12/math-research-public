"""Start the actual 51d4 cap with the identity mapping against the single protected g0.

No 2e7 geometry, registration, reference load or energy field is imported. The
first mesh, all twelve traces and their physical loads are made from 51d4.
"""
import hashlib,json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
import r940_correct_the_actual_terminal_cap_against_one_frozen_C2_initial_metric_with_coupled_physical_and_material_steps as fixed

parent=fixed.parent
energy=fixed.energy
material=fixed.material
prior=fixed.prior

def setup(cfg,root):
    def checked(name,want):
        path=next(root.rglob(name))
        if hashlib.sha256(path.read_bytes()).hexdigest()!=want:
            raise ArithmeticError(("actual defining member mismatch",name))
        return np.load(path,allow_pickle=False)
    meta=dict(checked(cfg["new_core_member_name"],cfg["new_core_member_sha"]))
    meta["outward_extension_parameters"]=np.array([.55,.985,7.,1.])
    meta["outward_extension_modes"]=np.array(54)
    seed=parent.inherited.Evaluator(meta,checked("chiral-closed-cap-with-a-developed-periodic-negative-strip.npz",cfg["parent_member"]),cfg)
    saved=checked(cfg["physical_parent_member_name"],cfg["physical_parent_member"])
    z=saved["physical_coefficients"].copy()
    d=parent.Directions(seed.b,int(saved["radial_basis"]),int(saved["frequency"]),int(saved["degree"]))
    if len(z)!=1180 or len(d.axes)!=len(z) or not np.isfinite(z).all():
        raise ArithmeticError("actual returned basis mismatch")
    plain=material.ActualWorld(seed,d,z)
    cfg["_paid_z"]=z
    cfg["_paid_background"]=parent.World(seed,d,z)
    m=material.Material(*cfg["material_basis"])
    return seed,plain,m,np.empty((0,m.nc)),dict(physical_field=cfg["physical_parent_member"],
        actual_shared_hard=cfg["new_core_member_sha"],body=cfg["parent_member"],
        physical_basis=[int(d.n),int(d.frequency),int(d.degree)],material_start="identity")

def restore(root,d,m,original_layers,cfg):
    if len(original_layers):raise ArithmeticError("an older registration leaked into this new solve")
    pieces=[];checks=[]
    for name,count in cfg["coupled_contact_counts"].items():
        f=next(root.rglob(name));a=np.load(f,allow_pickle=False)
        if str(a["source_parent"])!=cfg["contact_source_parent"] or not np.array_equal(a["last_priced_physical_coefficients"],cfg["_paid_z"]):
            raise ArithmeticError(("address bank differs from actual 51d4",name))
        xy=a["material_addresses"]
        if xy.shape!=(count,2) or not np.isfinite(xy).all():raise ArithmeticError("actual addresses")
        pieces.append(xy);checks.append(dict(member=name,count=count,sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
    f=next(root.rglob("whole-dense-physical-contact-exchange.json"))
    report=json.loads(f.read_text())
    if report["final_member"]["sha256"]!=cfg["physical_parent_member"] or report["identity"]["actual_physical_parent"]!=cfg["contact_source_parent"]:
        raise ArithmeticError("not the paired physical return")
    maxima=[]
    for v in [report["initial"]["dense"],report["final_geometry"],report["independent_geometry"],report["whole_independent_grid"]]+[q.get("geometry",{}) for q in report["trials"]]:
        if not isinstance(v,dict):continue
        if "worst_focal_t_u" in v:maxima.append(v["worst_focal_t_u"])
        elif "worst_focal_y_u" in v:
            y,u=v["worst_focal_y_u"];maxima.append([float(np.arccos(y)),u])
    if maxima:pieces.append(np.asarray(maxima,float))
    cfg["_returned_contact_addresses"]=np.vstack(pieces)
    return np.zeros(len(d.axes)),original_layers,dict(parent=cfg["physical_parent_member"],saved_banks=checks,
        trial_addresses=len(maxima),initial_increment=0,report_sha=hashlib.sha256(f.read_bytes()).hexdigest(),
        initial_material_layers=0,old_steps_repeated=0)

class FreshEnergy(prior.EnergyRows):
    def __init__(self,root,d,cfg):
        actual=cfg.pop("_paid_background");cfg.pop("_paid_z")
        X,flat,faces,traces,t,u=energy.mesh(actual,*cfg["fresh_energy_shape"])
        self.X=X;self.faces=faces;self.t=t;self.u=u;self.d=d;self.cached=None
        self.operator=energy.DiskEnergy(faces,np.arange(cfg["fresh_energy_shape"][1]),traces)
        self.reference,_=self.operator.solve(flat)
        self.E0,state=self.operator.solve(X);self.val0,V=eigh(self.E0,self.reference)
        loads=np.stack([self.operator.bilinear_vertex_load(state,V[:,k],V[:,k])/self.val0[k] for k in range(12)])
        self.J0=energy.project_loads(d,t,u,loads)
        if self.J0.shape!=(12,len(d.axes)):raise ArithmeticError("recomputed loads")
        fixed.emit("NEW_PAIRED_PHYSICAL_ENERGY",dict(actual=cfg["physical_parent_member"],shape=cfg["fresh_energy_shape"],
            bounds=self.val0[[0,-1]].tolist(),vertices=len(X),load_shape=list(self.J0.shape),prior_energy_used=False))

if __name__=="__main__":
    energy.mean.restore=setup
    fixed.restore=restore
    prior.EnergyRows=FreshEnergy
    fixed.main()
