"""Apply the four new actual spatial maps to the retained complete second-layer jets.

Only literal pure functions are compiled from the pinned original spatial sources.
No geometry movie, material inverse, old PDE, mesh spectrum or optimizer is restored.
"""
import argparse,ast,hashlib,json,os,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline


def record(path):
    with path.open("rb") as stream:
        return dict(name=path.name,bytes=path.stat().st_size,
                    sha256=hashlib.file_digest(stream,"sha256").hexdigest())


def literal_functions(path,expected,names,namespace):
    raw=path.read_bytes()
    actual=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if actual!=expected:raise ValueError("Spatial source differs from its exact retained blob")
    tree=ast.parse(raw,str(path))
    nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    if {n.name for n in nodes}!=set(names):raise ValueError("Missing literal spatial function")
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),namespace)


def metric(G,I):
    L=np.linalg.inv(np.linalg.cholesky(G))
    return float(np.max(abs(np.linalg.eigvalsh(L@I@L.transpose(0,2,1))-1)))


def main():
    p=argparse.ArgumentParser()
    for key in ("config","input","out","project"):p.add_argument("--"+key,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_text());a.out.mkdir(exist_ok=True)
    begin=time.perf_counter_ns()
    manifest=json.loads((a.input/"input-manifest.json").read_text())
    for rec in manifest:
        got=record(a.input/rec["name"])
        if got["bytes"]!=rec["bytes"] or got["sha256"]!=rec["sha256"]:raise ValueError("Retained input changed")
    op=cfg["physical_transform"]
    base={"np":np,"BSpline":BSpline}
    literal_functions(a.project/op["base_script"],op["base_blob"],("basis","forms"),base)
    shape={"np":np,"original_basis":base["basis"]}
    literal_functions(a.project/op["shape_script"],op["shape_blob"],
                      ("basis","functions","increment","normals"),shape)
    rows=[];points=0
    for index in cfg["time_indices"]:
        name=op["coefficient_pattern"].format(index=index)
        with np.load(a.input/name,allow_pickle=False) as z:
            c=z["coeff"].copy();grid=z["grid"].copy()
            if int(z["index"])!=index or float(z["time"])!=cfg["physical_times"][index]:
                raise ValueError("The spatial field belongs to a different true time")
            if list(grid)!=op["grid"] or float(z["cap_pad"])!=op["cap_pad"]:
                raise ValueError("The new spatial definition changed its hard collar")
        for layout in range(2):
            oldname=op["input_pattern"].format(index=index,layout=layout)
            with np.load(a.input/oldname,allow_pickle=False) as z:
                d={k:z[k].copy() for k in z.files}
            oldW=d["W"];oldG=d["G"]
            if np.max(abs(oldW[1:3].transpose(1,0,2)@oldW[1:3].transpose(1,2,0)-oldG))>5e-11:
                raise ValueError("Saved second-layer Gram and its complete jet disagree")
            b=shape["basis"](oldW[0,:,2],grid)
            expected_N=shape["normals"](oldW[0],d["N"],b,c)
            W=shape["increment"](oldW,b,c)
            F,_,_=base["forms"](W,expected_N)
            err=float(np.max(abs(F["N"]-expected_N)))
            if err>1e-10:raise ValueError("The true oriented normals did not survive the spatial map")
            oldmetric=metric(d["reference_G"],oldG)
            d["previous_definition"]=d.get("definition",np.array(""))
            d.update(W=W,N=F["N"],G=F["G"],II=F["II"],K=F["K"],
                definition=cfg["physical_definition"],bare_physical_definition=cfg["bare_physical_definition"],
                fixed_reference_definition=cfg["new_initial_definition"],
                applied_spatial_parameter_file=name,spatial_transform_source=op["shape_blob"])
            dest=cfg["source_pattern"].format(index=index,layout=layout)
            target=a.out/dest;np.savez_compressed(target,**d)
            link=a.input/dest
            if link.exists():raise ValueError("A newly transformed field already exists")
            os.link(target.resolve(),link)
            rec=record(target);manifest.append(dict(rec,derived_from=oldname,spatial_parameters=name))
            row=dict(index=index,layout=layout,time=cfg["physical_times"][index],points=len(W[0]),
                previous_metric_peak=oldmetric,new_metric_peak=metric(d["reference_G"],F["G"]),
                curvature_min=float(F["K"].min()),curvature_max=float(F["K"].max()),
                oriented_normal_chain_error=err,source=oldname,parameters=name,retained=rec)
            rows.append(row);points+=len(W[0])
            print("NEW_PHYSICAL_SECOND_MATERIAL_JET",json.dumps(row),flush=True)
    (a.input/"input-manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
    summary=dict(status="complete",time_indices=cfg["time_indices"],fields=rows,
        counts=dict(new_spatial_jet_transformations=len(rows),new_spatial_jet_points=points,
            new_bare_movie_evaluations=0,repeated_old_bare_movie_points=0,
            new_material_inverses=0,new_pdes=0,new_optimizers=0),
        scientific_wall_ns=time.perf_counter_ns()-begin,
        verified_bare_movie_run=op["verified_bare_movie_run"],
        parent_material_family=cfg["material_basis_file"],
        scope="The four actual new spatial fields are applied after the complete two-layer material pullbacks. All original reference_G values and material coordinates are unchanged. Full old movie evaluations and models are not repeated.")
    (a.out/"physical-transform-summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    print("NEW_PHYSICAL_SECOND_MATERIAL_COMPLETE",json.dumps(dict(
        status=summary["status"],counts=summary["counts"],scientific_wall_ns=summary["scientific_wall_ns"],
        summary=record(a.out/"physical-transform-summary.json"))),flush=True)


if __name__=="__main__":main()
