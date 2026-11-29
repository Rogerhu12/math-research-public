"""Read one completed R825 fixed-target parent without any replay of its Jacobians or optimizer."""
import hashlib,json,os,shutil,time
from pathlib import Path
import numpy as np
from r745_completed_source_and_paid_units import Donor
from r785_actual_nonlinear_cap_continuation_20261128 import Journal,pack
from r785_actual_matched_pose_search import arrays
from r825_reconstruct_accepted_world_surface import file,restore
from r825_actual_design_and_full_material_solve_20261129 import grids
from r825_complete_cartesian_material_surface import PhysicalSurface,Space
from r825_paid_cap_and_material_carrier import Native,token
from r825_expanded_strip_radial_index_resume import RadialIndexBase,FINGERPRINT


class CombinedBook(Journal):
    """Old units keep their original fingerprint/seconds; new scientific units have a separate journal."""
    def __init__(self,directory,parent_dir,identity,provider,limit):
        self.root=Path(directory);self.root.mkdir(parents=True,exist_ok=True)
        self.source=Path(parent_dir)
        self.identity=identity;self.start=time.monotonic();self.limit=limit;self.next=None
        self.data={};self.costs={};self.inherited={};self.parents={}
        for name,spec in provider["documents"].items():
            if name not in ("final.json","units.jsonl"):continue
            raw=(self.source/name).read_bytes()
            if len(raw)!=spec["bytes"] or hashlib.sha256(raw).hexdigest()!=spec["sha256"]:
                raise ValueError("different natural R825 parent document "+name)
            if name=="final.json":self.parent_final=json.loads(raw)
            else:
                for line in raw.splitlines():
                    o=json.loads(line);key=o["key"]
                    if key in self.data or o["fingerprint"]!=FINGERPRINT:raise ValueError("different R825 native journal")
                    self.inherited[key]=o["seconds"];self.data[key]=o["data"]
        if self.parent_final["identity"]!=FINGERPRINT or len(self.inherited)!=self.parent_final["retained_units"]:
            raise ValueError("incomplete natural R825 parent")
        self.parent_data=self.data.copy()
        self.path=self.root/"units.jsonl"
        if self.path.exists():
            for line in self.path.read_bytes().splitlines():
                o=json.loads(line);key=o["key"]
                if key in self.data or o["fingerprint"]!=self.identity:raise ValueError("wrong new R836 continuation")
                self.data[key]=o["data"];self.costs[key]=o["seconds"]
        self.opening=len(self.costs);self.file=self.path.open("a",buffering=1)

    def once(self,key,fn):
        if key in self.parent_data:
            rec=self.parent_data[key]
            if isinstance(rec,dict) and rec.get("kind")=="npz":
                # The file was matched to the parent's full source inventory during administrative
                # restore. The inherited reader arrays() additionally checks original bytes and SHA.
                name=rec["name"]
                if Path(name).name!=name:raise ValueError("invalid native basename")
                dst=self.root/name
                if not dst.exists():os.link(self.source/name,dst)
            return rec
        if key not in self.data and shutil.disk_usage(self.root).free < 2*1024**3:
            from r785_actual_nonlinear_cap_continuation_20261128 import Pause
            self.next=key
            self.pause_reason="physical disk reserve before next complete native scientific unit"
            raise Pause(key)
        return super().once(key,fn)


def exact_parent(b,upstream,request825,cfg,declared):
    pins=request825["completed_sources"]
    old,info=restore(b,upstream,pins)
    sectors={}
    for raw in file(upstream,pins["original_R799_units"]).splitlines():
        rec=json.loads(raw)
        for side in (-1,1):
            if rec["key"]==f"new_actual_positive_attachment_{side}":
                if side in sectors or rec["fingerprint"]!=pins["r799_fingerprint"]:raise ValueError("different R799 cap")
                sectors[side]=rec["data"]
    if set(sectors)!=set((-1,1)):raise ValueError("need both original R799 caps")
    info["true_original_sectors"]=sectors
    d=upstream/"r773";native=Native(b,upstream/"r734",Donor(d,json.loads(file(d,pins["r773_ledger"]))),info["original_792"])
    edges=info["material"]["r"][1:-1][[0,-1]]
    base=RadialIndexBase(b,native,old,info["theta"],info["center"],info["spin"],edges)
    selected=None;accounts=[];previous=None
    for stage,st in enumerate(cfg["stages"]):
        if not any(k.startswith(f"r825_s{stage}_d") for k in b.parent_data):break
        if stage:
            if previous is None:raise ValueError("later R825 state lacks its genuine fixed-target prior")
            base=RadialIndexBase(b,native,previous,info["theta"],info["center"],0.,
                                 previous.r[[0,-1]],st["depth"]-2,previous)
        rad,phi,segments=grids(info,native,st,st["depth"])
        space=Space(segments,st["degree"],st["bias_degree"])
        x=np.zeros(space.size);x[0]=1. if not stage else 0.
        source_accept=None;fixed_record=None
        for lev,lam in enumerate(st["levels"]):
            prefix=f"r825_s{stage}_d{st['depth']}_lambda{lev}_{float(lam).hex()}"
            bias=prefix+"_accepted_bias_chart"
            if bias in b.parent_data:
                source_accept=bias;x=np.asarray(b.parent_data[bias]["x"])
            for it in range(st["iterations"]):
                k=prefix+f"_it{it}_"+token(x)[:20]+"_accepted"
                if k not in b.parent_data:break
                source_accept=k;x=np.asarray(b.parent_data[k]["x"])
            if lam!=1.:continue
            pair=prefix+"_q_"+token(x)+"_actual_pair"
            spectrum=prefix+"_world_spectrum_"+token(x)
            if pair not in b.parent_data or spectrum not in b.parent_data:continue
            actual=arrays(b,pair,lambda:None);original=arrays(b,spectrum,lambda:None)
            if not bool(actual["regular"]) or not np.array_equal(actual["x"],x):
                raise ValueError("the selected actual R825 solution/initial physical readout is unavailable")
            state=PhysicalSurface.recovered(original,base,space,rad[0],st["mother_phi"],x,lam)
            fixed_record=dict(stage=stage,depth=st["depth"],position=spectrum,pair=pair,
                x_f64le=hashlib.sha256(np.asarray(x,dtype="<f8").tobytes()).hexdigest(),
                x_size=len(x),accepted_key=source_accept,absolute_center=(base.C+state.center_delta).tolist(),
                actual_independent=json.loads(bytes(actual["independent"])),ancestor_identity=base.parentsig)
            previous=state
            accounts.append(fixed_record)
            # Only select a literal fixed-target optimizer acceptance, or the explicitly approved parent record.
            if declared["position"]==spectrum: selected=(state,fixed_record)
        if fixed_record is None:break
    if selected is None:raise ValueError("declared fixed-target parent never occurs on the recorded accepted path")
    state,receipt=selected
    for k in ("position","pair","x_f64le","x_size","stage","depth","accepted_key"):
        if declared.get(k)!=receipt.get(k):raise ValueError("different actual selected R825 record: "+k)
    if receipt["accepted_key"] is not None and b.parent_final["actual_accepts"]<1:
        raise ValueError("cannot label an R825 initial field as an accepted state")
    b.once("r836_selected_actual_fixed_target_parent",lambda:dict(actual=receipt,paid_path=accounts,
          inherited_units=len(b.inherited),inherited_seconds=sum(b.inherited.values()),inherited_native_identity=FINGERPRINT))
    return state,info,native,receipt
