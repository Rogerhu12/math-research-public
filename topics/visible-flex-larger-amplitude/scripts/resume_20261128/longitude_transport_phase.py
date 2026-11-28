"""R807 finite global two-scalar solve on both physical and material periods."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys
import time
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"resume_20261126"))
import longitude_transport_fields as fld
import longitude_transport_system as eq


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def metric_hash(x):
    return digest(np.ascontiguousarray(x,dtype="<f8").tobytes())


def json_bytes(value):
    return (json.dumps(value,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n").encode()


def write(file,value):
    words=json_bytes(value)
    file.parent.mkdir(parents=True,exist_ok=True)
    tmp=file.with_suffix(".pending")
    tmp.write_bytes(words)
    os.replace(tmp,file)
    return {"path":file.name,"bytes":len(words),"sha256":digest(words)}


def note(event):
    print(json_bytes(event).decode().strip(),flush=True)


def interpolate(ts,z,t):
    if t<=ts[0]:return z[0]
    if t>=ts[-1]:return z[-1]
    k=np.searchsorted(ts,t,side="right")-1
    u=(t-ts[k])/(ts[k+1]-ts[k])
    return (1-u)*z[k]+u*z[k+1]


def coordinates(old,oldaxes,axes):
    idx={k:i for i,k in enumerate(axes)}
    new=np.zeros((len(old),len(axes),3))
    for i,key in enumerate(oldaxes):new[:,idx[key]]=old[:,i]
    return new


def advance(prm,job,family,spec,design,level,parent,z,times,stage):
    history=[];worst={};per=[]
    names=("gram","ss","sv","vv","d","j","area","curvature","normal_ball","root","inverse",
           "slope","speed_defect","speed","radius","height","normal_cosine","independent_length",
           "independent_slope","independent_J","independent_speed")
    last_started=None
    try:
        for i,t in enumerate(times[1:],1):
            last_started=i
            def progress(h):
                note({"stage":stage,"family":family,"level":level,"phase_index":i,**h})
            new,h=eq.train(z[i],spec,float(t),family,prm["amplitude"],design["weights"],progress)
            z[i]=new
            history.append({"phase_index":i,"blocks":h})
        for t in np.linspace(0,np.pi/2,spec["time_verify"]):
            result=eq.metric_rows(interpolate(times,z,t),spec,float(t),family,prm["amplitude"])
            per.append([float(t)]+[result[k][0] for k in names])
            for k,candidate in result.items():
                if k not in worst or (candidate[0]<worst[k][0] if k in ("area","slope","speed","normal_cosine","independent_slope","independent_J","independent_speed") else
                                      abs(candidate[0])>abs(worst[k][0])):
                    worst[k]=candidate
        score=(worst["gram"][0]+.18*max(eq.R*worst["curvature"][0]-1.,0.)
               +.30*max(worst["normal_ball"][0]-1.,0.)+.30*abs(worst["d"][0])+ .30*abs(worst["j"][0])
               +8.*abs(worst["root"][0])+8.*abs(worst["inverse"][0]))
        status="complete";error=None
    except (ValueError,ArithmeticError,FloatingPointError) as exc:
        score=1e10;status="numerical_failure"
        error={"type":type(exc).__name__,"message":str(exc),"last_started_knot":last_started,
               "returned_knots":len(history),"returned_verify_phases":len(per)}
    ident={"source_set":job["source_set"],"target":job["target_sha256"],"family":family,
           "spec":spec,"design":design,"phase_words":metric_hash(times),"point_words":metric_hash(z),
           "physical_amplitude":prm["amplitude"]}
    point=digest(json_bytes(ident))
    out=Path(job["out"])
    path=out/("stage-%02d-field.npz"%stage)
    np.savez(path,coefficients=z,phase_knots=times)
    raw=path.read_bytes()
    record={"stage":stage,"level":level,"family":family,"design":design["name"],"status":status,
            "error":error,"score":float(score),"extrema":worst,"history":history,"phase_knots":times.tolist(),
            "phase_columns":["t"]+list(names),"phase_rows":per,"closed_point_sha256":point,
            "point_sha256":ident["point_words"],"point_shape":list(z.shape),"identity":ident,
            "parent":None if parent is None else parent["point"],"field_npz_bytes":len(raw),
            "field_npz_sha256":digest(raw)}
    return record,point


def main():
    parser=argparse.ArgumentParser()
    for a in ("params","geometry-source","export-source","out"):parser.add_argument("--"+a,required=True)
    ar=parser.parse_args()
    out=Path(ar.out);out.mkdir(parents=True,exist_ok=True)
    prm=json.loads(Path(ar.params).read_text())
    if Path(ar.geometry_source).resolve()!=Path(fld.guide.__file__).resolve():
        raise ValueError("wrong R807 transport geometry source")
    xs=importlib.util.spec_from_file_location("torus_export",ar.export_source)
    ex=importlib.util.module_from_spec(xs);xs.loader.exec_module(ex)
    import closed_body_mesh_terminal as mt
    import closed_body_mesh_geometry as mg
    import r740_rolled_disk_seed as quad
    paths=[Path(__file__),Path(eq.__file__),Path(fld.__file__),Path(ar.params),Path(ar.geometry_source),
           Path(ar.export_source),Path(fld.guide.ref.__file__),Path(quad.__file__),
           Path(mt.__file__),Path(mg.__file__)]
    ids={p.name:{"sha256":digest(p.read_bytes()),"bytes":p.stat().st_size} for p in paths}
    target=digest(json_bytes([ids[Path(fld.guide.ref.__file__).name],ids[Path(quad.__file__).name],
                              24,"initial torus complete physical pullback",fld.P]))
    summary={"mechanism":prm["mechanism"],"sources":ids,"source_set":digest(json_bytes(ids)),
             "target_sha256":target,"stages":[],"terminals":{},"numerics":prm["numerics"]}
    job={"source_set":summary["source_set"],"target_sha256":target,"out":str(out)}
    def save():write(out/"summary.json",summary)
    save();best={};last={}
    families=prm["families"]
    order=[(f,i,0) for f in families for i in range(len(prm["starts"]))]
    order += [(f,None,i) for i in (1,2,3) for f in families]
    for stage,(family,choice,level) in enumerate(order):
        tic=time.monotonic()
        spec=prm["levels"][level]
        axes=fld.keys(spec["s_modes"],spec["v_modes"],family)
        times=np.linspace(0,np.pi/2,spec["intervals"]+1)
        if level==0:
            parent=None;design=prm["starts"][choice]
            rng=np.random.default_rng(design["seed"])
            scale=np.array([1/(1+m+k)**2 for m,k,_,_,_ in axes])[:,None]
            init=rng.normal(size=(len(axes),3))*scale*design["start_scale"]*fld.free(axes)
            z=np.sin(times)[:,None,None]**2*init[None]
        else:
            parent=best[family] if level==1 else last[family]
            design=parent["design"]
            lifted=coordinates(parent["z"],parent["axes"],axes)
            z=np.stack([interpolate(parent["times"],lifted,t) for t in times])
        z[0]=0.
        r,point=advance(prm,job,family,spec,design,level,parent,z,times,stage)
        r["elapsed_seconds"]=time.monotonic()-tic
        meta=write(out/("stage-%02d-return.json"%stage),r)
        short={k:r[k] for k in ("stage","level","family","design","status","error","score","extrema",
                                  "point_shape","closed_point_sha256","point_sha256","parent")}
        short["report"]=meta;summary["stages"].append(short);save();note(short)
        cur={"z":z,"times":times,"axes":axes,"spec":spec,"design":design,"point":point,"score":r["score"]}
        if level==0 and (family not in best or r["score"]<best[family]["score"]):best[family]=cur
        last[family]=cur
    mesh_times=np.linspace(0,np.pi/2,7)
    phases=np.unique(np.r_[np.linspace(0,np.pi/2,65),mesh_times])
    extra=np.unique(np.r_[0.,.07,.14,.248,fld.P/2-.14,fld.P/2-.07,fld.P/2,
                 fld.P/2+.07,fld.P/2+.14,fld.P-.248,fld.P-.14,fld.P-.07,
                 *[fld.guide.ref.table(float(t),24)[1][:-1,2] for t in (0.,np.pi/4,np.pi/2)]])
    c=np.arcsin(.375)
    vx=[0.,c,np.pi/2,np.pi-c,np.pi-.10,np.pi,np.pi+.10,np.pi+c,3*np.pi/2,2*np.pi-c]
    for family in families:
        cur=last[family];dest=out if family==families[0] else out/family
        dest.mkdir(exist_ok=True)
        def physical(s,v,t):
            return fld.actual(s,v,t,interpolate(cur["times"],cur["z"],t),cur["spec"],family)
        result=ex.export_final(dest,cur["point"],phases,fld.P,2*np.pi,physical,
                target_evaluator=lambda s,v:fld.guide.ref.chart_jet(s,v,0.,24),mesh_times=mesh_times,
                profile_extra=extra,section_extra=vx,orientation=1,
                progress=lambda data:note({"terminal":family,"measurement":data}))
        ix=write(dest/"closed-geometry-index.json",result)
        summary["terminals"][family]={"index":ix,"point":cur["point"],"phases":len(phases),
                 "returned":result.get("completed_phases"),"errors":result.get("errors"),
                 "finite_extrema":result.get("finite_extrema")}
        save()
    summary["finished"]=True;save();note({"finished":True,"stages":len(order),"families":families})


if __name__=="__main__":
    main()
