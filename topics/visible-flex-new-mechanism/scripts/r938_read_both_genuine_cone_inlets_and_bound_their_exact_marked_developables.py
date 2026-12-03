"""Read the actual nonround flat entrance and independently certify its exact cone."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import time
import traceback
import zipfile
import numpy as np
from scipy.interpolate import CubicSpline
import r938_the_exact_developable_of_the_returned_nonround_cone_entrance as geom


def meta(path):
    return dict(name=path.name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def packed(path,data):
    tmp=path.with_suffix(".tmp.npz");np.savez_compressed(tmp,**data);tmp.replace(path);return meta(path)


def ring(z,i):
    with np.load(io.BytesIO(z.read(f"ring-{i:04d}.npz")),allow_pickle=False) as d:return {k:d[k] for k in d.files}


def read(q,lev,f0,old,folder,out,row,save):
    source=folder/f0["name"];row["source"]=meta(source)
    if row["source"]!=f0 or row["source"]!=old["checkpoint"] or old["old_unchanged_rings"]!=69:
        raise ValueError("The actual parent field differs")
    with zipfile.ZipFile(source) as z:
        base=ring(z,80);seed=ring(z,0);controls=seed["controls"][:2]
        if (float(base["t"])!=old["new_material"]["B"] or base["p"][2]!=0
                or not np.array_equal(base["waist_parameters"],[.31,.21,.15,.01])
                or old["new_rings"][11]["index"]!=80 or float(seed["t"])!=0):
            raise ValueError("The true open flat inlet was not restored")
        definition=geom.freeze(base);definition["controls"]=controls
        fp=out/f"registered-tangent-of-exact-cone-{lev}.npz";row["definition"]=packed(fp,definition);save()
        with np.load(fp,allow_pickle=False) as restored:definition={k:restored[k] for k in restored.files}
        n=int(definition["native_angles"]);p0,v,_=definition["uniform_material"]
        widths=q["widths"];previous={};latest={};row["numerical_readings"]=[]
        for fac in q["positive_angle_multipliers"]:
            f,X=geom.sampled(definition,fac*n);rows=[];this={}
            for jj,frac in enumerate(widths):
                s=frac[0]/frac[1];field,record=geom.numerical(f,X,p0,v,s)
                record["requested_s"]=frac
                if field is not None:
                    jets=field["jets"][:,::fac];y=field["y"][::fac];this[jj]=(y,jets)
                    if jj in previous:
                        yo,older=previous[jj]
                        if np.max(abs(yo-y))<5e-10:
                            record["native_generator_coordinate_difference"]=float(np.max(abs(yo-y)))
                        record["same_generators_six_jet_reading_difference"]=np.max(
                            np.linalg.norm(jets-older,axis=-1),axis=1).tolist()
                    it=round(s*1024)
                    if abs(it/1024-s)<1e-15 and 80+it<len(old["rings"]):
                        actual=ring(z,80+it);u=actual["u"]
                        if abs(float(actual["t"])-float(base["t"])-s)>2e-15:
                            raise ValueError("Actual material radius differs")
                        for name in ("angular_X_six_jets","radial_X_six_jets","ruled_jets"):
                            if name not in actual:continue
                            x=actual["ruled_u"] if name=="ruled_jets" else u
                            oldj=actual[name]
                            spl=CubicSpline(np.r_[x,x[0]+2*np.pi],np.concatenate((oldj,oldj[:,:1]),axis=1),
                                            axis=1,bc_type="periodic")
                            fixed=spl((y-x[0])%(2*np.pi)+x[0])
                            record["actual_"+name+"_mismatch"]=np.max(np.linalg.norm(jets-fixed,axis=-1),axis=1).tolist()
                    if fac==q["positive_angle_multipliers"][-1] and jj in q["keep_full_width_indices"]:
                        record["position"]=packed(out/f"exact-ruled-physical-six-jets-{lev}-{jj}.npz",field)
                    if fac==q["positive_angle_multipliers"][-1]:latest[jj]=(y.copy(),jets.copy())
                rows.append(record)
            previous=this
            row["numerical_readings"].append(dict(multiplier=fac,widths=rows));save()
            print("CORRECTED_RULED_JETS",lev,fac,json.dumps(rows,allow_nan=False),flush=True)
        row["directed"]=[]
        for spec in q["directed"]:
            result=geom.certify(definition,controls,spec["quarter_cells"],widths,spec["bits"],spec["taylor_order"])
            row["directed"].append(result);save()
            print("TRUE_CONICAL_COVER",lev,json.dumps(result,allow_nan=False),flush=True)
        return latest


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for name in ("config","parents","out"):ap.add_argument("--"+name,type=Path,required=True)
    a=ap.parse_args();q=json.loads(a.config.read_bytes());out=a.out;out.mkdir(exist_ok=True,parents=True)
    start=time.perf_counter_ns();doc=dict(status="entered",source_sha256=meta(Path(__file__))["sha256"],levels=[],
            old_PDE_steps=0,new_PDE_steps=0,frozen_new_derivative_curve=True,old_negative_seam_exact=False,
            global_closed_sphere=False,whole_normal_tube_certified=False)
    def save():
        doc["science_ns"]=time.perf_counter_ns()-start
        tmp=out/"summary.tmp";tmp.write_text(json.dumps(doc,allow_nan=False)+"\n");tmp.replace(out/"summary.json")
    save()
    try:
        p=q["parents"][0];folder=a.parents/"0";sf=folder/"summary.json"
        if meta(sf)!=dict(name="summary.json",bytes=p["summary_bytes"],sha256=p["summary_sha256"]):
            raise ValueError("Wrong official new material summary")
        old=json.loads(sf.read_bytes());fields=[]
        if (old["source_sha256"]!=p["source_sha256"] or old["status"]!="incomplete fixed-new-metric comparison"
                or [len(r["new_rings"]) for r in old["levels"]]!=[22,23]):
            raise ValueError("Different physical shutdown and partial open cones")
        for lev,item in enumerate(old["levels"]):
            row=dict(level=lev,parent_new_rings=len(item["new_rings"]));doc["levels"].append(row);save()
            fields.append(read(q,lev,p["files"][lev],item,folder,out,row,save))
        for j in sorted(set(fields[0])&set(fields[1])):
            a0,j0=fields[0][j];a1,j1=fields[1][j]
            spl=CubicSpline(np.r_[a1,a1[0]+2*np.pi],np.concatenate((j1,j1[:,:1]),axis=1),
                            axis=1,bc_type="periodic")
            fine=spl((a0-a1[0])%(2*np.pi)+a1[0])
            doc.setdefault("independent_boundary_definitions_at_same_material_labels",[]).append(dict(width=q["widths"][j],
                six_jets=np.max(np.linalg.norm(j0-fine,axis=-1),axis=1).tolist()))
        doc["status"]="actual developable positions and directed whole-strip conditions returned";save()
    except Exception as exc:
        doc.update(status="partial actual cone geometry",error=repr(exc),traceback=traceback.format_exc())
        save();raise


if __name__=="__main__":main()
