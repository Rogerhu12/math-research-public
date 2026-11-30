"""Run the original full M3 1152-span nonlinear equations on the fixed scaled microtail."""
import argparse
import gzip
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys

HERE=Path(__file__).resolve().parent
SCRIPTS=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"g_branch"))
import reach10_m3_native_dn as original
from threefold_micro_binding import read_physical_packet

CONFIG="fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51"
PORT="4066bda18fd7e33a996cc7d722f75279ec272f208d45e3b8a03a7310a7ddb0b7"
GRAPH="add009831fb96c3f388a755eaf3c00f60c3330b3dd5cccf5f5d84b3c6e4944f1"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("original","design","work"):p.add_argument("--"+k,type=Path,required=True)
    p.add_argument("--annulus",type=Path)
    p.add_argument("--refined-graph",type=Path,help="Longer raw depth of the same frozen metric, with its checked physical graph")
    p.add_argument("--warm-manifest",type=Path,help="Native manifest of the archived warm response")
    p.add_argument("--warm",type=Path,help="Accepted identical-metric full native response packet")
    a=p.parse_args();work=a.work.resolve();events=work/"events";events.mkdir()
    graph=original.unique(a.original,"linear-graph.json");port=graph.parent/"solver-port.json";cfgfile=graph.parent/"config.json"
    if tuple(map(original.hashfile,(graph,port,cfgfile)))!=(GRAPH,PORT,CONFIG):raise ValueError("Wrong full M3 physical template")
    designfile=original.unique(a.design,"microtail-linear-design.json");d=original.read(designfile)
    assert d["source_old_G_config"]==CONFIG and d["source_old_G_port"]==PORT and d["vertical_over_h_squared"]==.8
    active_depth=8;active_modes=24;active_graph_sha=GRAPH
    if a.refined_graph:
        rec=original.read(original.unique(a.refined_graph,"refined-graph.json"))
        graph=original.unique(a.refined_graph,"linear-graph.json");active_graph_sha=original.hashfile(graph)
        active_depth=rec["rawDepth"];active_modes=rec["fixedModeCount"]
        if not (rec["physical_config"]==CONFIG and rec["source_graph"]==GRAPH and rec["sha256"]==active_graph_sha
                and active_modes in (24,32) and 8<=active_depth<=32 and (active_modes>24 or active_depth>8) and rec["actualStages"]==144*active_depth
                and rec["trueFar"]==48 and rec["linearSteps"]==original.read(cfgfile)["linearSteps"]):
            raise ValueError("Different refined physical graph")
    h=d["h"];gamma=d["vertical_over_h_squared"];native=work/"native-source";chord=work/"chord-source"
    physical_cut=d["r_inner"];cut_w=d["scaled_template_cut_w"]
    H=[r["linearized_U_from_actual_interior_H"]*physical_cut*cut_w for r in d["rows"]]
    origin="Linear connector propagation of all actual inner height components from r=.003"
    if a.annulus:
        report=original.read(original.unique(a.annulus,"annulus-return.json"))
        assert report["connector_sha256"]==original.hashfile(designfile) and report["stages"][-1]["accepted"]
        annfile=original.unique(a.annulus,"annulus-2.npz");assert original.hashfile(annfile)==report["stages"][-1]["field_sha256"]
        with original.np.load(annfile) as state:H=state["inner_H"].tolist()
        origin="Accepted original nonlinear outer annulus on this fixed physical metric: "+original.hashfile(annfile)
    assert len(H) in (24,active_modes) and max(map(abs,H))>0 and all(math.isfinite(x) for x in H)
    H=H+[0.]*(active_modes-len(H))
    warm_sha=None
    if a.warm:
        prior=read_physical_packet(a.warm,d,original.hashfile(designfile))
        old_manifest=a.warm_manifest or a.warm.parent/"native-manifest.json"
        old_digest=original.hashfile(old_manifest)
        if prior["response"]["checkpoint"]["parameters"]["nativeBatchManifestSHA256"]!=old_digest:
            raise ValueError("Archive manifest and original returned state differ")
        warm_sha=original.hashfile(a.warm)
        old_parameters=prior["response"]["checkpoint"]["parameters"]
        old_depth=old_parameters["physicalDepth"];old_modes=old_parameters["modes"]
        if old_depth>active_depth or old_modes>active_modes:raise ValueError("Physical continuation cannot coarsen the source field")
    original.instrument(chord/"scripts")
    worker=chord/"scripts/950f-tail-stage-port-v3.mjs"
    shutil.copy(HERE/"threefold_micro_scale.mjs",worker.parent)
    code=worker.read_text()
    code=original.once(code,"const physical=createRecalibrationFactory(cfg).assemble();",
        "const physical=scaledMicroTail(createRecalibrationFactory(cfg).assemble(),cfg.microHorizontal,cfg.microVertical, cfg.microParent);")
    # Report sampled scale covariance only as a check; the exact column identity is in the scaled factory.
    code=original.once(code,"event:'ready',parameters:dn.tail.parameters","event:'ready',linearScaleProbe:physical.linearScaleProbe,parameters:dn.tail.parameters")
    code=original.once(code,"for(let n=0;n<1152;n++)for(const v of test.residuals[n])",
                       "for(let n=0;n<test.residuals.length;n++)for(const v of test.residuals[n])")
    if a.warm:
        same_grid="""if(process.env.M3_MICRO_WARM){
 const raw=fs.readFileSync(process.env.M3_MICRO_WARM),cp=JSON.parse(zlib.gunzipSync(raw)).response.checkpoint;
 const current={...dn.tail.parameters,nativeBatchManifestSHA256:process.env.M3_MICRO_WARM_MANIFEST,shootingAlgorithm:'bounded-chord-v1',chordMaxCorrections:cfg.chordMaxCorrections,finalStageJacobian:'fresh-original'};
 const extended=process.env.M3_MICRO_EXTENDED==='yes',spectral=process.env.M3_MICRO_SPECTRAL==='yes';
 const oldM=cp.parameters.modes,oldDepth=cp.parameters.physicalDepth;
 if(spectral){if(oldM!==24||M!==32)throw Error('Unsupported spectral re-projection');current.modes=oldM;}
 if(extended){
  current.depth=144*oldDepth;current.physicalDepth=oldDepth;current.farPadding=current.linearFar-oldDepth;
 }
 const keys=new Set([...Object.keys(current),...Object.keys(cp.parameters)]);
 const diff=[...keys].filter(k=>k!=='traceFile'&&JSON.stringify(cp.parameters[k])!==JSON.stringify(current[k]));
 const expectedRaw=extended?dn.tail.rawNode.slice(0,oldDepth+1):dn.tail.rawNode;
 if(diff.length||JSON.stringify(cp.rawNode)!==JSON.stringify(expectedRaw)){
  const details=diff.map(k=>[k,cp.parameters[k],current[k]]);
  throw Error('Different native physical geometry or arithmetic '+JSON.stringify(details)+' raw-grid equal='+String(JSON.stringify(cp.rawNode)===JSON.stringify(expectedRaw)));
 }
 if(cp.states.length!==144*oldDepth+1||!cp.states.every(r=>r.length===2*oldM&&r.every(Number.isFinite)))throw Error('Missing original stages');
 const states=cp.states.map(v=>Float64Array.from(v));
 if(spectral){
  let oldEngine=null,oldMu=null,maxRawError=0,maxNewMean=0,highMomentum=0;
  for(let n=0;n<states.length;n++){
   const stage=dn.tail.cells[Math.min(n,dn.tail.cells.length-1)],outer=n<dn.tail.cells.length,x=outer?1:0;
   const profile=stage.profiles[0],port=outer?stage.portRatio:1,prior=states[n],y=new Float64Array(50);y.set(prior);
   if(stage.mu!==oldMu){oldMu=stage.mu;oldEngine=createFastSplitFluxMomentumTailEngine({modes:24,spacing:3,quadrature:512,mu:oldMu,orientation:1,projectionFloor:cp.parameters.projectionFloor});}
   for(let j=0;j<24;j++)y[24+j]*=port;
   const physical=oldEngine.toRaw(y,profile,x,oldEngine.root(y,profile,x)).raw,lift=new Float64Array(2*M);
   lift.set(physical.slice(0,24));lift.set(physical.slice(24),M);
   const solved=stage.engine.initializeFromRaw(lift,profile,x),newState=solved.state;
   const actual=stage.engine.toRaw(newState,profile,x,stage.engine.root(newState,profile,x)).raw;
   for(let j=0;j<2*M;j++)maxRawError=Math.max(maxRawError,Math.abs(actual[j]-lift[j])/Math.max(1,Math.abs(lift[j])));
   for(let j=0;j<M;j++)newState[M+j]/=port;
   for(let j=24;j<M;j++)highMomentum=Math.max(highMomentum,Math.abs(newState[M+j]));
   maxNewMean=Math.max(maxNewMean,Math.abs(solved.normalizedMeanResidual));
   states[n]=Float64Array.from(newState.slice(0,2*M));
  }
  trace({event:'full_geometric_mode_lift',stages:states.length-1,fromModes:24,toModes:M,maxRawError,maxNewMean,highMomentum});
 }
 if(extended){
  for(let stage=states.length-1;stage<dn.tail.gains.length;stage++){
   const node=new Float64Array(2*M),previous=states.at(-1);
   for(let j=0;j<M;j++){node[j]=previous[j]/dn.tail.gains[stage][j];node[M+j]=node[j]*dn.tail.graphs[stage+1][j];}
   states.push(node);
  }
 }
 if(states.length!==dn.tail.parameters.depth+1)throw Error('Incomplete physical continuation');
 last={states,jets:{height:cp.cutHeight}};
 trace({event:'identical_native_grid_direct_restart',packet:process.env.M3_MICRO_WARM_SHA,nodes:cp.states.length});
}
if(cfg.initialCheckpoint){"""
        code=original.once(code,"if(cfg.initialCheckpoint){",same_grid)
        literal="""const closeMicro=last&&!process.env.M3_MICRO_EXTENDED&&!process.env.M3_MICRO_SPECTRAL
   &&last.jets.height.length===M&&req.height.length===M
   &&Math.max(...req.height.map((v,j)=>Math.abs(v-last.jets.height[j])))<=1e-12*Math.max(1e-250,...last.jets.height.map(Math.abs));
  if(closeMicro){
   initial=last.states.map(row=>Float64Array.from(row));
   const r4=zero.radius**4,old=Float64Array.from(initial[0].slice(0,M));let changed=0;
   for(let j=0;j<M;j++){initial[0][j]=req.height[j]/r4;if(initial[0][j]!==old[j])changed++;}
   trace({event:'literal_physical_field_new_exact_cut',changedCutHeightCoordinates:changed,interiorStagesUnchanged:initial.length-1});
  }
  if(last&&!closeMicro){"""
        code=original.once(code,"if(last){",literal)
        code=original.once(code,"if(initial&&cfg.correctInitialBoundary!==false){",
                            "if(initial&&!closeMicro&&cfg.correctInitialBoundary!==false){")
    worker.write_text("import {scaledMicroTail} from './threefold_micro_scale.mjs';\n"+code)
    ext=SCRIPTS/"resume_n4_tail/native_extended"
    subprocess.run([sys.executable,ext/"prepare_recovered_native.py","--source-topic",chord,"--dest",native,
        "--native-cli",work/"frozen_flow_batch","--modes",str(active_modes),"--spacing","3","--quadrature","512",
        "--steps","16","--workers","2"],check=True)
    cfg=original.read(cfgfile)
    cfg.update(modes=active_modes,depth=active_depth,microHorizontal=h,microVertical=gamma,microParent=CONFIG,chordMaxCorrections=3,
               maxIterations=12,solveTolerance=min(cfg.get("solveTolerance",2e-10),1e-9),traceFile=str(work/"worker-trace.jsonl"))
    config=work/"runtime.json";original.dump(config,cfg);manifest=native/"native-manifest.json";root=native/"repro/source-root"
    if a.warm:
        old=original.read(old_manifest);fresh=original.read(manifest)
        expected_scope=dict(old["fixed_scope"],M=active_modes)
        if expected_scope!=fresh["fixed_scope"] or old["installer"]["sha256"]!=fresh["installer"]["sha256"]:
            raise ValueError("Different native arithmetic or installation algorithm")
        for key in ("executable","cpp","header","parallel_wrapper"):
            if old["native_files"][key]["sha256"]!=fresh["native_files"][key]["sha256"]:
                raise ValueError("Different native scientific solver binary/source: "+key)
        for name in ("950f-tail-stage-core.mjs","950f-tail-stage-split.mjs","950f-tail-subdivision.mjs","threefold_micro_scale.mjs"):
            def hashes(doc):
                return sorted(v["sha256"] for v in doc["owned_sources"] if Path(v["path"]).name==name)
            if not hashes(old) or hashes(old)!=hashes(fresh):raise ValueError("Different physical kernel: "+name)
    source=work/"actual-binding.json"
    original.dump(source,dict(template_config=CONFIG,template_port=PORT,template_graph=GRAPH,covariance="mu'=gamma*h^8*mu",
         active_physical_graph=active_graph_sha,physical_cell_count=active_depth,physical_modes=active_modes,
         source_true_regular_field=d["actual_regular_field"],fixed_connector=original.hashfile(designfile),
         input_H=H,input_origin=origin,direct_same_grid_seed=warm_sha,
         new_micro_radius=physical_cut,new_cut_w=cut_w,h=h,gamma=gamma,complete_annular_join=False))
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/"topics/large-amplitude-twist-flex/scripts"),
        VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=original.hashfile(manifest),
        VISIBLE_FLEX_NATIVE_RUN_DIR=str(work/"native-fields"),VISIBLE_FLEX_SPARSE_PYTHON=sys.executable,
        VISIBLE_FLEX_SPARSE_LINEAR_HELPER=str(SCRIPTS/"nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py"),
        M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=active_graph_sha,M3_FULL_EVENTS=str(events),M3_FULL_SOURCE=str(source))
    if a.warm and active_depth>old_depth:env["M3_MICRO_EXTENDED"]="yes"
    if a.warm and active_modes>old_modes:env["M3_MICRO_SPECTRAL"]="yes"
    if a.warm:env.update(M3_MICRO_WARM=str(a.warm.resolve()),M3_MICRO_WARM_SHA=warm_sha,M3_MICRO_WARM_MANIFEST=old_digest)
    for key in ("LD_LIBRARY_PATH","LD_PRELOAD"):env.pop(key,None)
    with subprocess.Popen(["node","--max-old-space-size=9000",native/"scripts/950f-tail-stage-port-v3.mjs",config],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        ready=json.loads(proc.stdout.readline());c=ready["cut"];par=ready["parameters"]
        assert par["constructor"]=="threefold_microtail_scaled_physical_v1" and par["sourceMetric"]==CONFIG
        assert par["horizontalScale"]==h and par["verticalOverHorizontalSquared"]==gamma and par["depth"]==144*active_depth
        assert abs(c["radius"]/physical_cut-1)<5e-13 and abs(c["backgroundSlope"]/cut_w-1)<5e-13
        expected=original.read(port)["linearSlope"]
        shift=max(abs(v*h-e)/max(1,abs(e)) for v,e in zip(ready["linearSlope"][:24],expected,strict=True))
        if active_depth==8:assert shift<3e-10,shift
        if len(ready["linearSlope"])!=active_modes:raise ValueError("Incomplete physical cut slopes")
        pre=events/"checked-input";pre.mkdir();original.dump(pre/"ready.json",ready);original.dump(pre/"source.json",original.read(source))
        original.publish(pre)
        print(json.dumps(dict(full_physical_cut=c["radius"],new_w=c["backgroundSlope"],normalized_D_comparison=shift,
                              probe=ready["linearScaleProbe"],H3=H[0],U3=H[0]/(physical_cut*cut_w))),flush=True)
        req=dict(height=H,jacobian=True,audit=True);proc.stdin.write(json.dumps(req)+"\n");proc.stdin.flush()
        while True:
            response=json.loads(proc.stdout.readline())
            if response.get("event")!="saved_original_iteration":break
            original.publish(Path(response["folder"]))
        folder=events/"full-return";folder.mkdir()
        shutil.copyfile(manifest,folder/"native-manifest.json")
        packet=dict(config=cfg,request=req,response=response,source=original.read(source))
        checkpoint=folder/"packet.json.gz";checkpoint.write_bytes(gzip.compress(json.dumps(packet,separators=(",",":"),allow_nan=False).encode(),mtime=0))
        accepted=response.get("converged") is True
        ret=dict(accepted=accepted,residual=response.get("residual"),blocks=response.get("blocks"),error=response.get("failed",response.get("error")),last_iteration=response.get("lastIteration"),
                 min_A=response.get("minA"),min_D=response.get("minD"),audit=response.get("audit"),history=response.get("history"),
                 packet_sha256=original.hashfile(checkpoint),finite_full_DN=False,full_outer_annulus_coupled=False)
        if accepted:
            cp=response["checkpoint"];J=response["heightJetJacobian"]
            if not(len(J)==active_modes*(3*active_modes+2) and all(map(math.isfinite,J)) and cp["cutHeight"]==H and len(cp["states"])==144*active_depth+1
                   and all(len(row)==2*active_modes and all(map(math.isfinite,row)) for row in cp["states"]) and cp["rawNode"]==list(range(0,144*active_depth+1,144))
                   and response["residual"]<cfg["solveTolerance"] and max(response["blocks"].values())<cfg["solveTolerance"]
                   and min(response["minA"],response["minD"])>0 and response["audit"]["minD"]>0 and response["audit"]["minLeading"]>0):
                raise ValueError("Incomplete original scalar, state, domain, DN or audit")
            ret["active_stages"]=144*active_depth;ret["active_modes"]=active_modes;ret["physical_DN_entries"]=len(J)
            if a.warm and active_depth>old_depth and active_modes==old_modes==24:
                old=prior["response"]
                for key in ("height","slope","second","meanSlopeCorrection","meanSecondCorrection"):
                    u=original.np.asarray(response["jets"][key]);v=original.np.asarray(old["jets"][key])
                    ret["depth_difference_"+key]=float(original.np.max(abs(u-v)))
                oldJ=original.np.asarray(old["heightJetJacobian"]).reshape(74,24)
                finalJ=original.np.asarray(J).reshape(74,24)
                ret["max_DN_entry_relative_change"]=float(original.np.max(abs(finalJ-oldJ)/original.np.maximum(1,abs(oldJ))))
                ret["prior_source_packet"]=warm_sha
            ret["finite_full_DN"]=True;ret["slope"]=response["jets"]["slope"];ret["second"]=response["jets"]["second"]
        original.dump(folder/"return.json",ret);original.publish(folder);print(json.dumps(ret),flush=True)
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.stdin.close()
        if proc.wait()!=0 or not accepted:raise RuntimeError("Full nonlinear scaled microtail remains open; last state retained")
if __name__=="__main__":main()
