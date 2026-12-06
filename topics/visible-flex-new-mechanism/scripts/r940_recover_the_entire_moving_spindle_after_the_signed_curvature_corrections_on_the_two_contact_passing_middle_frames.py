"""Recover the curvature fields on the contact-passing spindles and audit their action on all original material layouts."""
import json,sys,time
from fractions import Fraction
from pathlib import Path
import numpy as np
import r940_recover_the_complete_spindle_after_the_three_true_chord_quadratic_changes_that_remove_the_ordered_contact_witnesses_on_both_middle_frames as previous
import r940_repair_the_actual_middle_spindle_by_a_quadratic_graph_whose_source_normal_is_fixed_and_whose_flat_core_contains_both_ordered_contact_points as chord
contact=chord.ordered
core=chord.core
RetainedParent=previous.RetainedParent


class Movie(previous.Movie):
    def __init__(self,cfg,src,parent=None):
        self.parent=parent if parent is not None else previous.Movie(cfg,src)
        self.initial=self.parent.initial;self.ts=self.parent.ts;self._cache=None;self.stages=[]
        for name in cfg["contact_focal_movie"]["files"]:
            with np.load(Path(src)/name) as a:
                j=int(a["index"])
                if self.ts[j]!=float(a["time"]):raise ValueError("Unregistered time of anchored chord correction")
                fields=[chord.PairQuadratic(p,n,v,r,source) for p,n,v,r,source in zip(a["center"],a["normal"],a["tangent"],a["radius"],a["source"])]
                co=a["coeff"];owner=a["owner"]
                L=sum(abs(Fraction(float(c)))*chord.field_bound(f) for c,f in zip(co,fields))
                if 1-L<=0 or str(1-L)!=str(a["lower"]):raise ArithmeticError("Changed whole-space displacement bound")
                groups=[]
                for k in np.unique(owner):
                    ids=np.flatnonzero(owner==k)
                    f=fields[ids[0]]
                    if k!=len(groups) or any(g.r!=f.r or not np.array_equal(g.C,f.C) or not np.array_equal(g.e,f.e) for g in (fields[i] for i in ids)):
                        raise ValueError("A frozen co-located curvature group changed its center or axis")
                    groups.append((f.C,f.r,f.e,f.v))
                self.stages.append((j,fields,owner,co,groups))


def main(cfg,src,out):
    start = time.perf_counter()
    times = cfg["shared_read"]["times"]
    cloud = {}
    for j in (2,3):
        hard = core.area.read(src,f"closed-shape-hard-{j}.npz")
        cloud[times[j]] = hard["X"],hard["N"]
    source = RetainedParent(times,cloud)
    movie = Movie(cfg,src,source)
    audit, summary = [], []
    for key,last in cfg["contact_focal_movie"]["last"].items():
        j=int(key)
        stages = [s for s in movie.stages if s[0]==j]
        live = movie.weights(times[j])
        if len(stages)!=last+1 or len(live)!=len(stages):
            raise ValueError("Incorrect number of registered curvature corrections")
        for saved,actual in zip(stages,live):
            if not np.array_equal(saved[3],actual[2]):
                raise ValueError("The true cap cutoff changed an accepted middle coefficient")
        states = []
        for k in range(6):
            d = core.area.read(src,f"chord-quadratic-physical-world-{j}-{1 if j==2 else 0}-{k}.npz")
            f = core.area.read(src,f"contact-safe-focal-world-{j}-{last}-{k}.npz")
            if not all(np.array_equal(d[key],f[key]) for key in ("x","u","reference_G")):
                raise ValueError("Physical corrections changed material nodes or their reference")
            ids = list(np.linspace(0,len(d["x"])-1,18).astype(int))
            ids.append(np.linalg.norm(f["W"][0]-d["W"][0],axis=1).argmax())
            ids.append(np.abs(f["K"]).max(axis=1).argmax())
            for _,_,_,_,groups in stages:
                ids.extend(np.sum((d["W"][0]-center)**2,axis=1).argmin() for center,_,_,_ in groups)
            ids = np.unique(ids)
            source.seed = d,ids
            F = movie.eval(times[j],d["x"][ids],d["u"][ids],True)
            errors = [float(np.max(abs(x-y))) for x,y in ((core.pack(F),f["W"][:,ids]),(F["N"],f["N"][ids]),(F["K"],f["K"][ids]))]
            if max(errors)>2e-8:
                raise ArithmeticError((j,k,errors))
            audit.append(dict(index=j,layout=k,count=len(ids),six_jet=errors[0],normal=errors[1],curvature=errors[2]))
            states.append(core.physical(f["W"],f["N"],f["reference_G"]))
        rows = contact.source_contacts(states,cloud[times[j]],0.356055,42)
        np.savez_compressed(out/f"after-contact-safe-curvature-ordered-pairs-{j}.npz",**{f"{key}_{i}":v for i,row in enumerate(rows) for key,v in row.items()})
        i,k = min(((i,k) for i,row in enumerate(rows) for k in range(len(row["loss"]))),key=lambda ik:rows[ik[0]]["pair_radius"][ik[1]])
        row = rows[i]
        values = dict(index=j,maximum_gap=max(float(a["loss"].max()) for a in rows),
                      pair_radius=float(row["pair_radius"][k]),chord=float(row["chord"][k]),sign=int(row["sign"]),
                      cloud=int(row["layout"]),source=(row["x"][k]*row["left"][k]).tolist(),
                      target=(row["z"][k]*row["right"][k]).tolist(),source_normal=(row["N"][k]*row["left"][k]).tolist(),
                      target_normal=(row["M"][k]*row["right"][k]).tolist())
        summary.append(values)
    result=dict(seconds=time.perf_counter()-start,audit=audit,last_contacts=summary,full_parent_evaluations=0)
    (out/"summary.json").write_text(json.dumps(result,allow_nan=False))
    print("REGISTERED_CONTACT_SAFE_FOCAL_MOVIE",json.dumps(result,allow_nan=False),flush=True)


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
