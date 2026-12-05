"""A physical waist-gap constraint at the 6955 original Lobatto solution."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np
from scipy.linalg import null_space

scripts, work = map(lambda p: Path(p).resolve(), sys.argv[2:4])
sys.path.insert(0, str(scripts))
from fit_current_observations_old_response import restored
from fit_common_continuous_space import build

mode = sys.argv[1]
out = work / "out"
out.mkdir(parents=True, exist_ok=True)
read = lambda path: json.loads(path.read_bytes())
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
def save(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
def report(**kw):
    print(json.dumps(kw, allow_nan=False), flush=True)
def run(*argv):
    report(program=[str(x) for x in argv])
    subprocess.run(list(map(str, argv)), cwd=scripts, check=True)
def need(ok, name):
    if not ok:
        raise ValueError(name)

p = scripts / "parameters"
orig = work / "original"
paid = work / "matrix"
current = work / "rhs"
c0 = p / "common-lobatto48-raw128-r64-full"
joint_rel = Path("keep-shared-shoulder/joint-full72-axis-return.json")
cap_rel = Path("keep-shared-cap/joint-full72-axis-return-cap.json")
j0, cctl = c0 / joint_rel, c0 / cap_rel
raw = p / "keep-shared-cap/raw-100.json"
geo = p / "null-original-returns/keep/annulus-final.json"
inputs = {"support":p/"keep-shared-shoulder/equator-support.json", "raw":raw,
          "fixed":p/"keep-shoulder/fixed-target.json","physical":p/"keep-shoulder/physical.json"}
common = [v for k,path in inputs.items() for v in ["--"+k,path]]
F = "6955b1f150b1e90958d6662dd9a899f49f3006dd580b0ca9fc73d1acde7d59ac"
C = "47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a"
J = "d9c88bfcef4adaab04587444c735d307d2731e09f6ddf5343cbaba1340982d28"
CC = "a3f0ee771648562b31154627b905a6fd99854cd1a44c475243546fb87d9dfe89"
need(sha(j0)==J and sha(cctl)==CC, "mother common control")
node = ["node","--max-old-space-size=5200"]

if mode=="tangent":
    field=restored(orig,"full/shoulder/field.json",F)
    solver=r"""
const fs=require('fs'),path=require('path'), get=n=>require(path.join(process.cwd(),n));
const [fieldfile,jointfile,where]=process.argv.slice(1), read=p=>JSON.parse(fs.readFileSync(p));
const core=get('shared_raw_shoulder.cjs'), {endpointResponse}=get('free_raw_joint_schur.cjs');
const {structuredSolve}=get('structured_shoulder_linear.cjs'),{freeGeometry}=get('free_equator_geometry.cjs');
const {lobatto6Cell}=get('lobatto6_shoulder_cell.cjs'),{rightPortDirection}=get('analytic_raw_cone_derivatives.cjs');
const saved=read(fieldfile), f=saved.field,j=read(jointfile),p=path.join(process.cwd(),'parameters');
const eq=read(path.join(p,'keep-shared-shoulder/equator-support.json')), raw=read(path.join(p,'keep-shared-cap/raw-100.json')),g=read(path.join(p,'keep-shoulder/fixed-target.json'));
for(const [key,words] of Object.entries(j.words))for(const [n,w] of Object.entries(words))raw[key][(key==='z_even_cos_hex'?raw.even:raw.odd).indexOf(+n)]=w;
if(f.K!==48||saved.binding.raw!==j.canonical_sha256||f.radial_rule!=='lobatto6'||f.final.f>=2e-10)throw Error('Foreign native field');
const modes=Array.from({length:64},(_,i)=>2*i+2);
const derivative=(raw,K,r,col)=>rightPortDirection(raw,K,r,col,1024).derivative;
const result=core.originalFull(eq,raw,g,f.K,290,f.c,f,null,ctx=>endpointResponse(ctx,modes,null,derivative),freeGeometry,structuredSolve,lobatto6Cell);
if(Math.abs(result.gap-f.final.gap)>2e-13||result.nodes!==f.grid.length||result.columns.length!==128)throw Error('Different physical waist or tangent dimensions');
fs.writeFileSync(where,JSON.stringify(result)+'\n');console.log(JSON.stringify({stage:'native_mother_tangent',G:result.gap,max_gap_derivative:Math.max(...result.gapJac.map(Math.abs)),endpoint:result.base.length,columns:result.columns.length}));
"""
    # The program and its command-line arguments are passed independently.
    subprocess.run([*node,"-e",solver,str(field),str(j0),str(out/"fresh.json")],cwd=scripts,check=True)
    fresh=read(out/"fresh.json")
    m=read(restored(paid,"common-model.json","65b7481a0cfafd5f13fed87e3c89cb1059ac4ae4a2ef215ea611233b0e8748ab"))
    entries={"cap":"cap/quintic-response.json","cap_space":"cap/spatial-response.json","shoulder":"shoulder/response/response.json","shoulder_space":"shoulder/response/cartesian-response.npz"}
    files={k:restored(paid,v,m["sources"][k]) for k,v in entries.items()}
    manifest=read(restored(paid,"shoulder/response/cartesian-response.json","75fb74d9f6efa7b53796bbe6bcf33f6f0da47c5de31a9fb169fd11cd1061c668"))
    with np.load(files["shoulder_space"]) as sf:
        groups,units,polar=build(read(files["cap"]),read(files["cap_space"]),read(files["shoulder"]),dict(sf),manifest)
    qr=read(restored(current,"quasi-newton-model.json","daf717cd1ded9b3f35001861143f95941f8bc7243f4d790222794ab6adf49077"))
    rhsp=restored(current,"current-rhs.npz",qr["observation_sources"]["rhs"])
    with np.load(rhsp) as archive:
        rhs=dict(archive)
    names=m["mode_order"]; order=[fresh["columns"].index(n) for n in names]
    need(len(groups)==42 and len(names)==128 and abs(qr["current_material_gap"]-fresh["gap"])<3e-13,"matrix/waist identity")
    # Unknowns in physical-magnitude units. Reuse all 28072 measured rows.
    # The high frequency budget controls the C^3 size of planar raw changes.
    source_units=np.r_[polar,units]
    prior=np.r_[[.02,.003,.003,.003,.003,.00015],
        [(0.003 if a[0]=="z" else 0.0002)/(int(a[1:])/2)**3.5 for a in names]]
    factor=prior/source_units
    mats=[]; vec=[]; dg=None
    for group in groups:
        name=group["name"]; A=group["matrix"]*factor; b=rhs[name]
        if name=="material_gap_change":
            dg=np.r_[np.zeros(6),np.array(fresh["gapJac"])[order]*prior[6:]]
            continue
        if name=="shoulder_original_endpoint":
            A=np.pad(np.asarray(fresh["J"])[:,order]*prior[6:],((0,0),(6,0))); b=np.asarray(fresh["base"])
        if "_jet" in name:
            k=int(name.split("_jet")[1][0]); scale=[1e-5,2e-4,2e-4,.004,.004,.004][k]
        elif name.endswith("_dn"):
            scale=2e-4
        else:
            scale=2e-4
        mats.append(A/scale); vec.append(b/scale)
    A=np.vstack(mats); b=np.concatenate(vec)
    need(dg is not None and np.linalg.norm(dg)>0,"true gap response")
    goal=.0200409222
    particular=goal*dg/(dg@dg); Z=null_space(dg[None,:])
    # A positive Tikhonov weight keeps dimensionless controls bounded while
    # exact equality stays outside the least-squares objective.
    A=np.vstack((A,np.eye(len(dg))*.15)); b=np.r_[b,np.zeros(len(dg))]
    y=particular+Z@np.linalg.lstsq(A@Z,-(A@particular+b),rcond=1e-11)[0]
    need(abs(dg@y-goal)<5e-10 and np.isfinite(y).all(),"bordered solve")
    model={"raw":read(j0)["canonical_sha256"],"mode_order":names,"units":list(units),
           "candidates":[{"coordinates":(y*factor).tolist()}],"gap_base":fresh["gap"],
           "gap_change_predicted":float(dg@y),"goal":goal,"coordinate_prior":prior.tolist(),
           "fresh":sha(out/"fresh.json"),"physical_norm":float(np.linalg.norm(y*prior)),
           "dimensionless_max":float(abs(y).max()),"native_endpoint_rows":len(fresh["base"]),
           "legacy_spatial_tangent_raw":m["raw"],"legacy_physical_rhs":sha(rhsp)}
    save(out/"model.json",model)
    report(stage="bordered_direction",G=fresh["gap"],delta_G=float(dg@y),max_prior=float(abs(y).max()),physical_change=(y*prior)[:12].tolist(),weighted_rms=float(np.linalg.norm(A@y+b)/np.sqrt(len(b))))
    for frac in ("1","0.25"):
        run(sys.executable,scripts/"materialize_common_shape_step.py","--raw",raw,"--shared",j0,
            "--cap",cctl,"--model",out/"model.json","--candidate","0","--fraction",frac,
            "--out",out/frac)
else:
    fraction=sys.argv[4]; controls=work/"direction"/fraction
    joint,cap=controls/joint_rel,controls/cap_rel
    target=read(work/"direction"/"model.json")
    curve=read(joint)["canonical_sha256"]
    need(read(cap)["complete_cartesian_words_sha256"]==curve,"different shoulder/cap trial")
    runout=out/(mode+"-"+fraction);runout.mkdir(exist_ok=True)
    if mode=="shoulder":
        field=restored(orig,"full/shoulder/field.json",F)
        new=runout/"field.json"; edge=runout/"edge.json"
        run(*node,scripts/"shared_raw_shoulder.cjs",*common,"--joint",joint,"--order","48","--radial","290",
            "--equator","free","--linear-solver","structured","--radial-rule","lobatto6","--rays","1024",
            "--sub","6","--warm-field",field,"--field",new,"--checkpoint",runout/"checkpoint.json",
            "--edge-jets",edge,"--out",runout/"audit.json")
        val=read(new)["field"]["final"]
        report(stage="actual_full_shoulder",fraction=fraction,curve=curve,field=sha(new),gap=val["gap"],
               delta_G=val["gap"]-target["gap_base"],target_delta=float(fraction)*target["goal"],
               nonlinear_F=val["f"],endpoint_max=max(map(abs,[*val["left"],*val["right"],val["mean"]])))
        run(*node,scripts/"read_analytic_shoulder_terminal_jets.cjs",*common,"--joint",joint,
            "--field",new,"--field-sha256",sha(new),"--rays","1024","--step",".0005","--sub","6",
            "--out",runout/"direct.json","--jets-out",runout/"direct-jets.json")
    elif mode=="cap":
        seed=restored(orig,"full/cap/quintic.json",C)
        deno=[os.environ["DENO_BIN"],"run","--allow-all","--v8-flags=--max-old-space-size=4200"]
        run(*deno,scripts/"common_cap_quintic_trial.cjs","return",raw,geo,cap,seed,runout)
        q=read(runout/"quintic.json")
        report(stage="actual_cap_field",curve=q["canonical"],field=sha(runout/"quintic.json"),
               history=q["collocation"]["history"][-1])
        run(*deno,scripts/"read_common_quintic_cartesian.cjs",raw,geo,cap,runout,runout/"cartesian.json","1024","2")
        run(*deno,scripts/"common_cap_quintic_trial.cjs","verify",raw,geo,cap,runout)
    else:
        raise ValueError(mode)

