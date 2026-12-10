"""Continue the actual eaa3d60b repair field with both literal geometry lattices in every trial.

The earlier six steps reduced only their working bank. This source keeps both
lattices and all their saved extrema in one stable-index bank. A third lattice
remains a final additional falsification test. No sampled result is a continuous
reach certificate and no earlier geometry price is inherited.
"""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from scipy.ndimage import maximum_filter
import r940_continue_the_attained_chiral_cap_by_retaining_true_between_grid_physical_extrema as moving
import r940_stream_the_complete_radial_mean_metric_derivatives_and_refine_the_actual_physical_cap_in_nested_spaces as streamed
dense=moving.dense
parent=moving.parent

class PairedLiteralExtrema(moving.MovingExtremaBank):
    def __init__(self,seed,directions,cfg,offset):
        super().__init__(seed,directions,cfg,offset)
        self.blocks=[(np.arange(self.grid_count),self.grid_shape)]
        self.is_paired=list(cfg["dense_geometry"])==list(cfg["paired_first_grid"])
        if self.is_paired:
            other=dict(cfg);other["dense_geometry"]=cfg["paired_second_grid"]
            second=moving.MovingExtremaBank(seed,directions,other,(.813,.733))
            if second.grid_count!=len(second.q):
                raise ArithmeticError("explicit contacts must be inserted after both initial grids")
            start=len(self.q)
            self.q=np.concatenate((self.q,second.q),axis=0)
            self.base=np.concatenate((self.base,second.base),axis=1)
            self.sc=np.concatenate((self.sc,second.sc),axis=0)
            self.factor=np.concatenate((self.factor,second.factor),axis=1)
            self.blocks.append((np.arange(start,len(self.q)),second.grid_shape))
            self.grid_count=len(self.q)
            self.keys={tuple(row) for row in np.round(self.q,14)}
            self.shape=(1,len(self.q))
            del second
        self.remember(cfg["_inherited_extrema_addresses"])
        self.first_scan=True

    def starts(self,values):
        points=[];labels=[]
        for channel,keep in enumerate(self.cfg["oracle_starts"]):
            v=values[channel];selected=[]
            # Each actual lattice has its own seed quota; an old narrow ridge
            # cannot consume all seeds before the other lattice is examined.
            for indices,shape in self.blocks:
                grid=v[indices].reshape(shape)
                local=grid>=maximum_filter(grid,size=(3,3),mode=("nearest","wrap"))
                local_ids=np.flatnonzero(local.ravel())
                rings=np.arange(shape[0])*shape[1]+grid.argmax(axis=1)
                ids=indices[np.unique(np.r_[local_ids,rings])]
                chosen=ids[np.argsort(v[ids])[-min(keep,len(ids)):]]
                selected.extend(chosen)
            hot=np.arange(self.grid_count,len(self.q))
            if len(hot):
                selected.extend(hot[np.argsort(v[hot])[-min(keep,len(hot)):]])
            selected=np.unique(np.asarray(selected,dtype=int))
            points.extend(self.q[selected]);labels.extend([channel]*len(selected))
        return np.asarray(points),np.asarray(labels,dtype=int)

    def scan(self,z,cfg):
        if self.first_scan and not self.is_paired:
            suffix="-".join(map(str,cfg["paired_first_grid"]))
            f=Path(cfg["_physical_contact_output"])/("retained-extrema-"+suffix+".npz")
            if not f.exists():raise ArithmeticError("the final audit lost the actual final paired contact bank")
            a=np.load(f,allow_pickle=False)
            if not np.array_equal(a["last_priced_physical_coefficients"],z):
                raise ArithmeticError("final audit contact bank belongs to a different actual last state")
            if str(a["source_parent"])!=cfg["physical_parent_member"]:
                raise ArithmeticError("final audit contact ancestry mismatch")
            self.remember(a["material_addresses"])
        self.first_scan=False
        local=dict(cfg);local["dense_geometry"]=self.cfg["dense_geometry"]
        values=super().scan(z,local)
        self.last_oracle["literal_grid_shapes"]=[list(shape) for _,shape in self.blocks]
        self.last_oracle["both_lattices_checked_before_acceptance"]=self.is_paired
        return values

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
    if len(maxima)<int(cfg["minimum_old_trial_maxima"]):raise ArithmeticError("missing saved accepted/rejected trial extrema")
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
                  initial_status="eaa3d60b is an actual six-step repair input with independent focal 1.016645040467945",
                  continuation="restore the actual six-step endpoint and both saved banks; every trial checks both full lattices in one stable-index bank; the final third lattice also inherits all new contacts",
                  scope="actual two-jets only; no inherited finite geometry price or continuum tube")
    (out/"actual-paired-oracle-input-identity.json").write_text(json.dumps(identity,indent=2)+"\n")
    print("ACTUAL_PAIRED_ORACLE_INPUT "+json.dumps(identity),flush=True)
    parent.Prepared=streamed.Prepared
    dense.GeometryBank=PairedLiteralExtrema
    dense.continue_world(seed,directions,z,cfg,out,identity)

if __name__=="__main__":main()
