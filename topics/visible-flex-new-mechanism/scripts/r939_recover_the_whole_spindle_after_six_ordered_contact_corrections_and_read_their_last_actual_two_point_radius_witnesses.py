"""Recover six ordered contact corrections on the entire movie and verify their effect at retained material points."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import r939_recover_the_complete_spindle_movie_with_the_four_new_terminal_curvature_changes_guarded_by_the_true_polar_cells as parent_movie
import r939_separate_the_actual_ordered_ball_witnesses_by_compact_plateau_translations_and_finite_normal_preservation_at_critical_sources as contact

core = contact.core


class Movie(parent_movie.Movie):
    def __init__(self, cfg, src, parent=None):
        self.parent = parent if parent is not None else parent_movie.Movie(cfg,src)
        self.initial = self.parent.initial
        self.ts = self.parent.ts
        self._cache = None
        self.stages = []
        for name in cfg["contact_movie"]["files"]:
            with np.load(Path(src)/name) as rec:
                j = int(rec["index"])
                if float(rec["time"]) != self.ts[j]:
                    raise ValueError("Saved contact step has a different time owner")
                fs = []
                for mode,center,normal,tangent,radius in zip(rec["mode"],rec["center"],rec["normal"],rec["tangent"],rec["radius"]):
                    cls = contact.Plateau if int(mode)==3 else core.Quadratic
                    fs.append(cls(int(mode),center,normal,tangent,radius))
                groups = []
                owner, co = rec["owner"],rec["coeff"]
                for k in np.unique(owner):
                    ids = np.flatnonzero(owner==k)
                    f = fs[ids[0]]
                    if k != len(groups) or any(g.r != f.r or not np.array_equal(g.C,f.C) or not np.array_equal(g.e,f.e) for g in (fs[i] for i in ids)):
                        raise ValueError("Co-located support group changed")
                    groups.append((f.C,f.r,f.e,f.v))
                speed = contact.full_speed(groups,fs,owner,co)
                if str(speed)!=str(rec["lower"]) or speed<=0:
                    raise ArithmeticError("Whole-space positive-speed bound changed")
                self.stages.append((j,fs,owner,co,groups))


class RetainedParent:
    def __init__(self, times, hard):
        self.ts = np.asarray(times)
        self.initial = None
        self.cloud = hard

    def hard(self, t):
        return self.cloud[float(t)]

    def eval(self, t, x, u, second=True):
        d, ids = self.seed
        if not (np.array_equal(d["x"][ids],x) and np.array_equal(d["u"][ids],u)):
            raise ValueError("The incremental audit requested a different parent point")
        F,_,_ = core.area.forms(d["W"][:,ids],d["N"][ids])
        F["frame"],F["I"] = F["T"],F["G"]
        return F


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
    for j in (2,3):
        stages = [s for s in movie.stages if s[0]==j]
        live = movie.weights(times[j])
        if len(stages)!=3 or len(live)!=3:
            raise ValueError("Three registered physical changes are required at each middle time")
        for saved,actual in zip(stages,live):
            if not np.array_equal(saved[3],actual[2]):
                raise ValueError("The true cap cutoff changed an accepted middle coefficient")
        states = []
        for k in range(6):
            d = core.area.read(src,f"actual-finite-jet-field-{j}-2-{k}.npz")
            f = core.area.read(src,f"ball-core-true-world-{j}-2-{k}.npz")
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
        np.savez_compressed(out/f"after-three-steps-ordered-pairs-{j}.npz",**{f"{key}_{i}":v for i,row in enumerate(rows) for key,v in row.items()})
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
    print("REGISTERED_ORDERED_FILM_RETURN",json.dumps(result,allow_nan=False),flush=True)


if __name__ == "__main__":
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
