"""Re-evaluate original physical cut derivatives at unchanged states and replacement tangent graphs."""
import argparse
import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from threadpoolctl import threadpool_limits

from native_grassmann import digest, read

TAIL=Path(__file__).resolve().parents[1]/"resume_a1252693/tail"
sys.path.insert(0,str(TAIL))
from q151_analytic_cut import analytic


def export(records, runtime, model, temp):
    # Reuse the exact original R178 evaluator text, with its original native profile and both trig tables.
    original=TAIL/"q151_analytic_cut.py"
    assignments=[item for item in ast.walk(ast.parse(original.read_text())) if isinstance(item,ast.Assign)
                 and any(isinstance(t,ast.Name) and t.id=="datajs" for t in item.targets)]
    if len(assignments)!=1:
        raise ValueError("Cannot identify the reviewed original-cut exporter")
    datajs=ast.literal_eval(assignments[0].value)
    scripts=model/"native/scripts"
    port=scripts/"950f-tail-stage-port-v3.mjs"
    prefix,marker,_=port.read_text().partition("let last=null,call=0")
    assert marker and "const dn=createCompactTailDN(" in prefix
    for entry in scripts.iterdir():
        (temp/entry.name).symlink_to(entry.resolve())
    driver=temp/"physical-chart-evaluation.mjs"
    driver.write_text(prefix+datajs)
    jobs=temp/"jobs.json"
    jobs.write_text(json.dumps(records))
    graph=model/"graph.json"
    manifest=model/"native/native-manifest.json"
    modules=model/"native/repro/source-root"
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(modules),
             CLOSING_TAIL_CACHE=str(modules/"topics/large-amplitude-twist-flex/scripts"),
             M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=digest(graph),
             VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(manifest),
             VISIBLE_FLEX_NATIVE_RUN_DIR=str(temp/"unused-native"))
    for key in ("LD_PRELOAD","LD_LIBRARY_PATH"):
        env.pop(key,None)
    subprocess.run(["node","--max-old-space-size=400",driver,runtime,jobs],env=env,check=True)
    return dict(reviewed_source=digest(original),original_native_port=digest(port),
                compiled_driver=digest(driver),manifest=digest(manifest),native_graph=digest(graph))


def peak(x):
    i,j=np.unravel_index(np.argmax(abs(x)),x.shape)
    return dict(index=[int(i),int(j)],signed=float(x[i,j]),maximum=float(abs(x[i,j])))


def blocks(raw):
    m=raw.shape[1]
    slope=np.longdouble(float(.295))*np.vstack((raw[2*m],raw[:m]))
    return dict(normalized_slope=peak(slope),nonconstant_second=peak(raw[m:2*m]),
                mean_second=peak(raw[2*m+1:2*m+2]),identity_rows=peak(raw[-m:]),all_native_rows=peak(raw))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--model",type=Path,required=True)
    p.add_argument("--stages",type=Path,nargs="+",required=True)
    p.add_argument("--charts",type=Path,nargs="+",required=True)
    p.add_argument("--raw-charts",type=Path,nargs="+")
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    assert np.finfo(np.longdouble).nmant == 63 and np.finfo(np.float64).nmant == 52
    model=a.model.resolve()
    srcbinding=read(model/"binding.json")
    a.out.mkdir(exist_ok=False,parents=True)
    products=[]
    stage_rows=[]
    rawdirs=a.raw_charts or [None]*len(a.stages)
    for i,(stage,chart,rawdir) in enumerate(zip(a.stages,a.charts,rawdirs,strict=True)):
        base=stage/"portable-native"
        binding=read(base/"binding.json")
        for key in ("h","template","actual_graph","graph"):
            assert binding[key]==srcbinding[key],key
        archived=stage/"root/verified-state.npz"
        old=read(stage/"jets/jets.json")
        statejson=stage/"jets/state.json"
        chartinfo=read(chart/"return.json")
        assert chartinfo["source_root"]==digest(archived)
        assert chartinfo["root"]==digest(chart/"verified-state.npz")
        assert chartinfo["graph_decimal"]==digest(chart/"graph-decimal.txt")
        assert chartinfo["native_binding"]==digest(base/"binding.json")
        with np.load(archived) as zb,np.load(chart/"verified-state.npz") as zc:
            assert zb["states"].tobytes()==zc["states"].tobytes()
            assert np.array_equal(old["J"]["graph"],zb["graph"].ravel())
            serialized=zc["graph"].ravel().copy()
        data_path=a.out/f"original-material-{i}.json"
        with tempfile.TemporaryDirectory() as td:
            deps=export([dict(source=str(statejson.resolve()),output=str(data_path.resolve()))],
                        (base/"runtime.json").resolve(),model,Path(td))
        data=read(data_path)
        assert data["jets"]==old["jets"] and data["graph"]==old["J"]["graph"]
        graphs=dict(archived=data["graph"],
                    assembled=[np.longdouble(s) for s in (chart/"graph-decimal.txt").read_text().splitlines()],
                    serialized=serialized)
        if rawdir:
            rr=read(rawdir/"return.json")
            assert rr["assembled_chart_graph"]==chartinfo["graph_decimal"]
            assert rr["source_root"]==chartinfo["source_root"] and rr["final_original_output"]==chartinfo["final_original_output"]
            rawgraph=rawdir/"graph-raw-decimal.txt"
            assert digest(rawgraph)==rr["raw_division_chart_graph"]
            graphs["raw"]=[np.longdouble(s) for s in rawgraph.read_text().splitlines()]
        matrices={}
        for name,g in graphs.items():
            physical,diagnostics=analytic({**data,"graph":g},np.longdouble)
            assert np.isfinite(physical).all() and np.array_equal(physical[-data["modes"]:],np.eye(data["modes"]))
            matrices[name]=physical
        products.append(matrices)
        row=dict(original_root=digest(archived),new_root=chartinfo["root"],native_graph_chart=chartinfo["graph_decimal"],
                 metric=binding["annulus_geometry"],field=binding["annulus_sha256"],RK=read(base/"runtime.json")["steps"],
                 original_jets=digest(stage/"jets/jets.json"),original_material=digest(data_path),source=deps,
                 archived_minus_assembled=blocks(matrices["archived"]-matrices["assembled"]),
                 serialized_minus_decimal=blocks(matrices["serialized"]-matrices["assembled"]))
        if rawdir:
            row["raw_division_minus_assembled"]=blocks(matrices["raw"]-matrices["assembled"])
        stage_rows.append(row)
        np.savez_compressed(a.out/f"physical-{i}.npz",**matrices)
    pairs=[{k:blocks(old[k]-new[k]) for k in old} for old,new in zip(products[:-1],products[1:],strict=True)]
    result=dict(stage_rows=stage_rows,coarse_minus_fine=pairs)
    (a.out/"return.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result,indent=2))


if __name__=="__main__":
    with threadpool_limits(limits=1):
        main()
