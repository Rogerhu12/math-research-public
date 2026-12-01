"""Evaluate the original 1152-span nonlinear polar DN in uniform length units.

If h=ri/R, changing all Cartesian coordinates by 1/h leaves the slopes and
first fundamental form in scaled material coordinates equal. The reference
radius is then R and the slope factor is 1.1*h. A computational height is
Hphys/h, slope is unchanged, and second radial derivative is h*Fphys_rr.
This removes the h**8 material factors from the native work units.
"""
import argparse
import base64
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np

Q20=Path(__file__).resolve().parents[2]/'resume_605683e0/q20'
sys.path.insert(0,str(Q20))
from twofold_micro_native import CONFIG,GRAPH,GEOMETRY,SCRIPTS,R,W,data,native,once,install_physical,digest

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ['work','chord','factory','template','annulus','history']:parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--angular-port',type=Path,help='Source-checked full 32-mode zero-height graph on the same depth')
    parser.add_argument('--geometry',type=Path,help='Individual fixed geometry accompanying a separately accepted implicit field history')
    parser.add_argument('--depth-port',type=Path,help='Same physical metric with a longer original stable graph')
    parser.add_argument('--export-first-batch',action='store_true',help='Finish at the original first saved Newton iterate for the binary all-node solver')
    args=parser.parse_args();assert 1<=args.workers<=32;work=args.work.resolve();work.mkdir(parents=True);events=work/'events';events.mkdir()
    cfg=native.read(data(args.template,'design.json',CONFIG));graph_file=data(args.template,'graph.json.gz',GRAPH)
    data(args.template,'geometry.json',GEOMETRY);port=native.read(graph_file.parent/'linear-port.json')
    if args.depth_port and args.angular_port:raise ValueError('Supply one resolved refinement before a simultaneous refinement')
    if args.angular_port:
        refined=native.read(args.angular_port);graph_file=args.angular_port.with_name('graph.json.gz')
        assert refined['config_sha256']==CONFIG and refined['verified_prefix_graph_sha256']==GRAPH and refined['graph_sha256']==digest(graph_file) and refined['modes']==32 and refined['steps']==cfg['linearSteps'] and refined['stages']==144*cfg['depth'];port=refined
    if args.depth_port:
        refined=native.read(args.depth_port);graph_file=args.depth_port.with_name('graph.json.gz')
        if not (refined['config_sha256']==CONFIG and refined['original_graph_sha256']==GRAPH and refined['graph_sha256']==digest(graph_file) and refined['modes']==24 and 8<refined['depth']<=32 and refined['linear_far']==cfg['linearFar'] and refined['steps']==cfg['linearSteps'] and refined['stages']==144*refined['depth']):raise ValueError('Refined graph does not have the same physical metric and far field')
        port=refined;cfg['depth']=refined['depth']
    depth=cfg['depth'];stage_count=144*depth;M=len(port['D']);assert M in (24,32)
    report=native.read(args.history);field_sha=digest(args.annulus);records=report if args.geometry else report['history']
    saved=next(x for x in records if x.get('field_sha256')==field_sha and x.get('accepted') and x.get('modes')==M)
    with np.load(args.annulus) as ds:
        if args.geometry:
            from q151_annulus import SOURCES
            geom=native.read(args.geometry);assert hashlib.sha256(json.dumps(geom['geometry'],separators=(',',':')).encode()).hexdigest()==ds['geometry'].item();assert list(SOURCES)==saved['source_sha256']==geom['source_sha256'];gref=next(r for r in geom['history'] if r['metric']==ds['geometry'].item() and r['scale']==saved['scale'] and r['accepted']);saved={**saved,'metric':gref['metric']}
            assert saved['port_sha256']==digest(args.angular_port) and saved['radial_nodes']==len(ds['x']) and np.isfinite(ds['dy']).all()
        assert ds['y'].shape==(2*M+1,len(ds['x'])) and ds['geometry'].item()==saved['metric'] and float(ds['scale'])==saved['scale'] and np.isfinite(ds['y']).all()
        length=float(ds['x'][-1]);U=ds['y'][:M,0].copy()
    h=np.exp(-length);w=1.1*h*W
    assert 0<h<1 and len(port['D'])==M and np.isfinite(port['D']).all()
    target=U*R*w
    source=dict(annulus_sha256=field_sha,annulus_geometry=saved['metric'],annulus_scale=saved['scale'],normalized_U=U.tolist(),
                h=h,physical_ri=R*h,physical_w=w,computational_H=target.tolist(),height_physical=(h*target).tolist(),template=CONFIG,graph=GRAPH)
    if args.angular_port:source.update(angular_modes=M,actual_graph=digest(graph_file),accepted_geometry=digest(args.geometry) if args.geometry else None)
    if args.depth_port:source.update(physical_depth=depth,stage_count=stage_count,depth_graph_sha256=port['graph_sha256'])
    native.dump(work/'binding.json',source)
    packed=json.loads(gzip.decompress(graph_file.read_bytes()));graph=work/'graph.json'
    native.dump(graph,{k:[np.frombuffer(base64.b64decode(row),dtype='<f8').tolist() for row in packed[k]] for k in ['graphs','gains']})
    chord=work/'chord-source';shutil.copytree(args.chord,chord);native.instrument(chord/'scripts')
    factory=work/'factory';shutil.copytree(args.factory,factory);physical=install_physical(factory,work)
    worker=chord/'scripts/950f-tail-stage-port-v3.mjs';s=worker.read_text()
    line=next(r for r in s.splitlines() if 'import {createRecalibrationFactory}' in r)
    s=once(s,line,'import {createRecalibrationFactory} from '+json.dumps(physical.as_uri())+';')
    s=once(s,'const physical=createRecalibrationFactory(cfg).assemble();','''const original=createRecalibrationFactory(cfg).assemble();
const physical=scaledMicroTail(original,1,cfg.physicalSlopeFactor,cfg.microParent);
physical.parameters={...physical.parameters,constructor:'q151_original_deep_DN_uniform_length_units'};''')
    # The ready-only linear derivative probe must have the same dimensionless
    # height under uniform length units as in the reference-radius test.
    s=once(s,'q=1e-18;node[j]=q','q=1e-18*cfg.physicalSlopeFactor;node[j]=q')
    s=once(s,'for(let n=0;n<1152;n++)','for(let n=0;n<dn.tail.cells.length;n++)')
    if args.export_first_batch:
        needle="console.log(JSON.stringify({event:'saved_original_iteration',folder:dir}));"
        s=once(s,needle,needle+"process.exit(0);")
    worker.write_text('import {scaledMicroTail} from '+json.dumps((Q20/'threefold_micro_scale.mjs').as_uri())+';\n'+s)
    ext=work/'native-source-template';shutil.copytree(SCRIPTS/'resume_n4_tail/native_extended',ext)
    cpp=ext/'frozen_flow_production.cpp';cpp.write_text(once(cpp.read_text(),'!(c.floor==.1||c.floor==.05)','c.floor!=.01'))
    prep=ext/'prepare_recovered_native.py';prep.write_text(once(prep.read_text(),'projectionFloor=.05','projectionFloor=.01'))
    exe=work/'batch';subprocess.run(['g++','-std=c++17','-O2','-fno-fast-math','-ffp-contract=off','-fexcess-precision=standard','-frounding-math','-DVF_BUILD_MAIN',cpp,'-o',exe,'-lm'],check=True)
    ns=work/'native';subprocess.run([sys.executable,prep,'--source-topic',chord,'--dest',ns,'--native-cli',exe,'--modes',str(M),'--spacing','2','--quadrature','512','--steps','16','--workers',str(args.workers)],check=True)
    cfg.update(modes=M,spacing=2,quadrature=512,steps=16,physicalSlopeFactor=float(1.1*h),microParent=CONFIG,solveTolerance=1e-9,chordMaxCorrections=3,maxIterations=12,traceFile=str(work/'trace.jsonl'))
    run=work/'runtime.json';native.dump(run,cfg);manifest=ns/'native-manifest.json';root=ns/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(manifest),VISIBLE_FLEX_NATIVE_RUN_DIR=str(work/'native-fields'),
             VISIBLE_FLEX_SPARSE_PYTHON=sys.executable,VISIBLE_FLEX_SPARSE_LINEAR_HELPER=str(SCRIPTS/'nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py'),
             M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=digest(graph),M3_FULL_SOURCE=str(work/'binding.json'),M3_FULL_EVENTS=str(events))
    for k in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(k,None)
    with subprocess.Popen(['node','--max-old-space-size=3800',ns/'scripts/950f-tail-stage-port-v3.mjs',run],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True) as proc:
        ready=json.loads(proc.stdout.readline());native.dump(work/'ready.json',ready)
        assert ready['parameters']['depth']==stage_count and ready['parameters']['physicalDepth']==depth
        assert abs(ready['cut']['radius']/R-1)<1e-13 and abs(ready['cut']['backgroundSlope']/w-1)<5e-13
        assert np.max(abs(np.array(ready['linearSlope'])-np.array(port['D']))/np.maximum(1,abs(np.array(port['D']))))<1e-9
        req=dict(height=target.tolist(),jacobian=True,audit=True);print('physical U2',U[0],'uniform H2',target[0],flush=True)
        proc.stdin.write(json.dumps(req)+'\n');proc.stdin.flush()
        while True:
            resp=json.loads(proc.stdout.readline())
            if resp.get('event')!='saved_original_iteration':break
            if args.export_first_batch:
                proc.wait(timeout=45);assert proc.returncode==0
                files=work/'native-fields';required=[files/'static-template.bin',files/'static-metadata.json.gz',files/'0001-jac-output.bin',files/'0001-jac-record.json',events/'newton-001-000/packet.json.gz']
                assert all(f.is_file() for f in required)
                native.dump(work/'initial-export.json',dict(field=field_sha,physical_depth=depth,stages=stage_count,files={str(f.relative_to(work)):digest(f) for f in required}));return
        packet=work/'response.json.gz';packet.write_bytes(gzip.compress(json.dumps(dict(source=source,request=req,response=resp),separators=(',',':'),allow_nan=False).encode(),mtime=0))
        result=dict(converged=resp.get('converged'),metric=saved['metric'],scale=saved['scale'],field=field_sha,packet=digest(packet),residual=resp.get('residual'),error=resp.get('error'),A=resp.get('minA'),D=resp.get('minD'))
        try:
            cp=resp['checkpoint'];ys=np.asarray(cp['states'],dtype=np.float64);js=np.asarray(resp['heightJetJacobian'],dtype=np.float64).reshape(3*M+2,M)
            result['verified']=bool(result['converged'] and ys.shape==(stage_count+1,2*M) and np.isfinite(ys).all() and cp['cutHeight']==req['height'] and np.isfinite(js).all() and max(resp['blocks'].values())==result['residual']<1e-9 and min(result['A'],result['D'],resp['audit']['minD'])>0)
            if result['verified']:
                j=resp['jets'];p=np.r_[j['meanSlopeCorrection'],j['slope']]/w;J=R*np.vstack([js[2*M],js[:M]])
                second=(np.r_[j['meanSecondCorrection'],j['second']]/h)
                np.savez_compressed(work/'boundary.npz',U=U,P=p,J=J,physical_second=second,geometry=saved['metric'],source_field=field_sha)
                result['boundary_sha256']=digest(work/'boundary.npz');result['nonlinear_inner_slope_norm']=float(np.max(abs(p)));result['physical_second_max']=float(np.max(abs(second)))
        except (KeyError,TypeError,ValueError) as e:result.update(verified=False,verification_error=repr(e))
        native.dump(work/'return.json',result);print(result,flush=True)
        proc.stdin.write('{"stop":true}\n');proc.stdin.flush();proc.wait(timeout=45)

if __name__=='__main__':main()
