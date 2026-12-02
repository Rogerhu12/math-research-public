"""Re-evaluate the actual original first physical cell at changed angular order with only the 32 genuine reference directions embedded."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from urllib.parse import unquote,urlparse

import numpy as np


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def peak(a):return float(np.max(abs(a)))


def material(model,source,path,provider):
    scripts=model/'native/scripts';port=scripts/'950f-tail-stage-port-v3.mjs';core=scripts/'950f-tail-stage-core.mjs'
    prefix,mark,_=port.read_text().partition('const actualBreakpoints=')
    manifest=model/'native/native-manifest.json';mf=read(manifest)
    for rec in mf['owned_sources']:assert sha(Path(rec['path']))==rec['sha256']
    source_files=[]
    for line in prefix.splitlines():
        if 'from "file:///' not in line:continue
        url=line.split('from "',1)[1].split('"',1)[0];u=urlparse(url);source_files.append(Path(unquote(u.path)))
    assert len(source_files)==2
    factory_links={q.name:sha(q) for q in source_files}
    assert mark and 'const physical=scaledMicroTail(' in prefix and 'const dn=createCompactTailDN(' not in prefix
    coretext=core.read_text()
    cut=coretext.split(' function cutJets(node){',1)[1].split(' const graphCache=',1)[0]
    assert 'return {radius:g.r,backgroundSlope:g.w' in cut and cut.rstrip().endswith('}')
    text=provider.read_text()
    assignments=[i for i in ast.walk(ast.parse(text)) if isinstance(i,ast.Assign) and any(isinstance(q,ast.Name) and q.id=='datajs' for q in i.targets)]
    assert len(assignments)==1;datajs=ast.literal_eval(assignments[0].value)
    guard="if(sol.states.length!==dn.tail.cells.length+1||sol.graph.length!==m*m||sol.states[0].length!==2*m)throw Error('Wrong original cut representation');"
    assert datajs.count(guard)==1 and datajs.count('Float64Array.from(sol.states[0])')==1
    datajs=datajs.replace(guard,"if(sol.graph.length!==m*m||sol.cut_node.length!==2*m)throw Error('Wrong explicit cut state');").replace('Float64Array.from(sol.states[0])','Float64Array.from(sol.cut_node)')
    engine="""
const dn=await (async()=>{
 const {subdividePhysical}=await import('./950f-tail-subdivision.mjs');
 const {createFastMomentumTailEngine}=await import('./periodic-quadrature/f6tail_fast_momentum.mjs');
 const {withCuspAwareRK}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_cusp_grid.mjs')));
 const {createMomentumPhysicalJetEvaluator}=await import(pathToFileURL(path.join(sourceRoot,'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs')));
 const originalStages=subdividePhysical(physical,cfg.depth,cfg.shootingParts),cell=originalStages.cells[0];
 const M=cfg.modes,K=2*M,N=cfg.quadrature,spacing=cfg.spacing,rho=2**physical.parameters.a,profile=cell.profiles.at(-1);
 const options={modes:M,spacing,quadrature:N,mu:cell.mu,orientation:physical.parameters.orientation,projectionFloor:cfg.projectionFloor};
 let engine=createFastMomentumTailEngine(options);if(cfg.cuspAwareFlow)engine=withCuspAwareRK(engine);
 const jetsEvaluator=createMomentumPhysicalJetEvaluator(engine,{spacing});
 function cutJets(node){"""+cut+"""
 let split=createFastSplitFluxMomentumTailEngine(options);if(cfg.cuspAwareFlow)split=withCuspAwareRK(split);Object.assign(engine,split);
 return {tail:{cells:[{...cell,engine}],parameters:physical.parameters},cutJets};
})();
"""
    with tempfile.TemporaryDirectory() as td:
        d=Path(td)
        for x in scripts.iterdir():(d/x.name).symlink_to(x.resolve())
        js=d/'single-physical-cell.mjs';js.write_text(prefix+engine+datajs)
        src=d/'node.json';src.write_text(json.dumps(source,allow_nan=False));jobs=d/'jobs.json';jobs.write_text(json.dumps([dict(source=str(src),output=str(path))]))
        ref=model/'native/repro/source-root';env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(ref),CLOSING_TAIL_CACHE=str(ref/'topics/large-amplitude-twist-flex/scripts'))
        for key in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(key,None)
        subprocess.run(['node','--max-old-space-size=160','--max-semi-space-size=4',js,model/'runtime.json',jobs],env=env,check=True)
        return dict(driver=sha(js),port=sha(port),core=sha(core),exporter=sha(provider),stage_subdivision=sha(scripts/'950f-tail-subdivision.mjs'),split_engine=sha(scripts/'950f-tail-stage-split.mjs'),runtime=sha(model/'runtime.json'),native_manifest=sha(manifest),
                    owned_sources_checked=len(mf['owned_sources']),external_original_factory_sources=factory_links,
                    physical_jets=sha(ref/'topics/large-amplitude-twist-flex/scripts/f6tail_momentum_physical_jets.mjs'),
                    captured_original_cut_body_sha256=hashlib.sha256(cut.encode()).hexdigest())


def main(a):
    sys.path.insert(0,str(a.provider.parent));from q151_analytic_cut import analytic
    old=a.lower;chart=old/'root-quad';native=old/'native';cut=old/'cut-quad';rr=read(chart/'return.json');cr=read(cut/'return.json')
    assert rr['source_root']==sha(old/'root/verified-state.npz') and sha(chart/'verified-state.npz')==rr['root']==cr['saved_root']
    assert sha((old/'jets-quad/jets.json'))==cr['bound_native_J']
    assert sha(chart/'graph-decimal.txt')==rr['graph_decimal'] and rr['modes']==32 and rr['mantissa_precision_bits']==113
    with np.load(chart/'verified-state.npz') as z:y=z['states'][0];g=z['graph'].copy()
    G=np.array([np.longdouble(v) for v in (chart/'graph-decimal.txt').read_text().splitlines()]).reshape(32,32)
    assert np.array_equal(G.astype(float),g)
    fixed=read(native/'binding.json');a.output.mkdir(parents=True,exist_ok=True)
    data={};values={};evidence={}
    for model in a.model:
        model=model.resolve();b=read(model/'binding.json');m=read(model/'runtime.json')['modes'];assert m in (32,40,48) and m not in data
        for key in ('h','physical_ri','physical_w','template','graph','annulus_geometry'):assert b[key]==fixed[key]
        if m==32:
            # A restored worker may have absolute runtime paths from its original runner.
            # Bind the replaced execution provider by its whole physical config, graph and cut before evaluating the actual a253 state.
            cfg=read(model/'runtime.json');reference=read(native/'runtime.json')
            for row in (cfg,reference):row.pop('traceFile',None)
            assert cfg==reference and sha(model/'graph.json')==rr['native_graph']
            assert read(model/'ready.json')['cut']==read(native/'ready.json')['cut']
        else:
            assert b['annulus_sha256']==fixed['annulus_sha256'] and b['fixed_port_angular_refinement']['lower_root']==rr['root']
            assert b['normalized_U'][:32]==fixed['normalized_U'] and not any(b['normalized_U'][32:])
        Y=np.zeros(2*m);Y[:32]=y[:32];Y[m:m+32]=y[32:];gg=np.zeros((m,m));gg[:32,:32]=g
        mat=a.output/f'material{m}.json';evidence[m]=material(model,dict(cut_node=Y.tolist(),graph=gg.ravel().tolist()),mat,a.provider)
        c=read(mat);j=c['jets'];assert c['modes']==m and len(c['B'])==(m+1)**2 and min(j['minLeading'],j['minD'])>0
        if m==32:
            actual_jets=read(old/'jets-quad/jets.json')['jets']
            assert json.dumps(j,separators=(',',':'),allow_nan=False).encode()==json.dumps(actual_jets,separators=(',',':'),allow_nan=False).encode()
        highG=np.zeros((m,m),dtype=np.longdouble);highG[:32,:32]=G
        full,checks=analytic(dict(c,graph=highG),np.longdouble)
        assert full.shape==(3*m+2,m) and np.isfinite(full).all()
        R=np.longdouble(.295);w=np.longdouble(fixed['physical_w']);h=np.longdouble(fixed['h'])
        data[m]=(np.r_[j['meanSlopeCorrection'],j['slope']]/w,np.r_[j['meanSecondCorrection'],j['second']]/h,
                 R*np.vstack([full[2*m],full[:m]])[:,:32],R*w/h*np.vstack([full[2*m+1],full[m:2*m]])[:,:32])
        evidence[m].update(material=sha(mat),physical_model_provider_field=b['annulus_sha256'],evaluated_physical_state_field=fixed['annulus_sha256'],identity32_replayed_exactly=(m==32),analytic_check=checks,
                           reported_original_directions=32,positive_guards=[j['minLeading'],j['minD']],original_engine_root_scaled_residual=c['root_relative_residual'])
    for m,h in [(32,40),(40,48),(32,48)]:
        if m not in data or h not in data:continue
        fields={}
        for name,x,y in zip(('normalized_slope','physical_second','normalized_slope_derivative','physical_second_derivative'),data[m],data[h],strict=True):
            fields[name]=dict(shared_all_represented_outputs=peak(y[:m+1]-x),shared_original_33_outputs=peak(y[:33]-x[:33]),new_outputs=peak(y[m+1:]))
        values[f'{m}-{h}']=fields
    np.savez_compressed(a.output/'common-directions.npz',**{f'm{m}_{k}':s for m,spec in data.items() for k,s in zip(('P','Q','dP','dQ'),spec,strict=True)})
    result=dict(field=fixed['annulus_sha256'],metric=fixed['annulus_geometry'],source_state=rr['root'],source_original_FJ=rr['final_original_output'],
                source_cut=cr['boundary_sha256'],source_graph=rr['graph_decimal'],first_cell_evidence=evidence,angular_projection_at_same_padded_cut=values,
                emitted=sha(a.output/'common-directions.npz'),scope='Only the 32 actual cut directions are compared. Each higher-order angular root here is at the padded cut state, before any change in the full nonlinear deep root.')
    (a.output/'return.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(values),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('lower','output','provider'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--model',nargs='+',required=True,type=Path);main(p.parse_args())
