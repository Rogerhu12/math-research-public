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
import math
import os
import signal
import time
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np

Q20=Path(__file__).resolve().parents[2]/'resume_605683e0/q20'
sys.path.insert(0,str(Q20))
from twofold_micro_native import CONFIG,GRAPH,GEOMETRY,SCRIPTS,R,W,data,native,once,install_physical,digest

def check_affine_annulus(args, ds, saved, geom, port, field_sha):
    """Bind a new composite metric and actual U before constructing the original native factory."""
    geometry_dir=Path(__file__).resolve().parent.parent/'geometry'
    sys.path.insert(0,str(geometry_dir))
    from affine_macro_model import BASE, PORT, SUPPORT, install_background, metric_key, specification
    from annulus_lobatto import Annulus,Q,SOURCES,fl,assemble
    from cut_transport import fixed_cut_interval
    need=(args.affine_base_field,args.affine_target,args.affine_anchor_boundary,args.affine_anchor_binding)
    if not all(need) or args.angular_port is None:
        raise ValueError('An affine field requires its base field, target, genuine anchor boundary and original native binding')
    base_path=args.affine_base_field
    anchor_path=args.affine_anchor_field or base_path
    target=native.read(args.affine_target)
    assert list(SOURCES)==saved['source_sha256'] and saved['port_sha256']==PORT==digest(args.angular_port)
    assert saved['base_field_sha256']==target['base_field_sha256']==ds['base_field'].item()==digest(base_path)
    assert saved['target_sha256']==digest(args.affine_target) and target['base_metric']==BASE
    cells=geom['log_bernstein'];coeff=ds['coefficients'];H=ds['Hphysical'];m=len(H)
    assert m==saved['modes']==len(port['D'])==32 and coeff.shape==(13,) and np.isfinite(coeff).all()
    assert np.isfinite(H).all() and H.shape==(m,)
    assert geom==specification(cells,coeff) and metric_key(cells)==BASE==saved['original_annular_metric']
    key=metric_key(geom)
    assert key==ds['geometry'].item()==saved['metric']==saved['fixed_full_geometry']
    assert digest(args.geometry)==saved['geometry_file_sha256']
    assert [float(u).hex() for u in H]==saved['target_height_hex']
    assert [float(u).hex() for u in coeff]==saved['coefficients_hex']
    fraction=float(ds['fraction'])
    assert 0<=fraction<=1 and fraction==saved['fraction']
    if fraction==1:
        assert target['target_height_hex']==saved['target_height_hex'] and target['coefficients_hex']==saved['coefficients_hex']
    assert ds['R'].item()==saved['R']==R and ds['W'].item()==saved['W']==W
    assert float(ds['scale'])==saved['scale'] and all(Q(1,100000)<l<u<Q(295,1000) for _,l,u in SUPPORT)
    with np.load(base_path) as base:
        assert base['geometry'].item()==BASE and base['y'].shape[0]==2*m+1
        base_t=base['x'].copy()
    cut_path=args.affine_anchor_boundary;old=native.read(args.affine_anchor_binding)
    cut_record=native.read(cut_path.with_name('return.json'))
    assert cut_record['verified'] and (cut_record.get('verified_nonlinear_deep') or 'audit' in cut_record)
    assert cut_record['J_shape']==[3*m+2,m] and max(cut_record['root_blocks'].values())<1e-9 and min(cut_record['min_A'],cut_record['min_D'])>0
    assert cut_record['boundary_sha256']==saved['native_boundary_sha256']==digest(cut_path)
    assert saved['native_model']=='affine at verified full nonlinear root'
    assert old['template']==CONFIG and old['graph']==GRAPH and old['actual_graph']==port['graph_sha256']
    with np.load(cut_path) as cut, np.load(anchor_path) as anchor:
        assert saved['anchor_field_sha256']==digest(anchor_path)==cut_record['field']==old['annulus_sha256']==cut['source_field'].item()
        assert old['annulus_geometry']==cut_record['metric']==anchor['geometry'].item()==cut['geometry'].item()
        if anchor['geometry'].item()!=BASE:
            assert anchor['base_field'].item()==digest(base_path)
            assert metric_key(specification(cells,anchor['coefficients']))==anchor['geometry'].item()
        U0,P0,J0=[cut[k].copy() for k in ('U','P','J')]
        assert np.array_equal(U0,anchor['y'][:m,0]) and np.array_equal(U0,np.asarray(old['normalized_U']))
        assert anchor['x'][0]==0 and anchor['x'][-1]==base_t[-1]
    assert U0.shape==(m,) and P0.shape==(m+1,) and J0.shape==(m+1,m)
    assert all(np.isfinite(x).all() for x in (U0,P0,J0))
    fl.RO=Q(1,100000);cc=[(Q(l),Q(u),list(map(Q,c))) for l,u,c in cells]
    mesh=fl.numerical(cc);t=ds['x'];y=ds['y'].T;v=ds['dy'].T
    assert t[0]==base_t[0]==0 and t[-1]==base_t[-1]==mesh[1] and np.all(np.diff(t)>0)
    assert saved['radial_nodes']==len(t) and y.shape==v.shape==(len(t),2*m+1)
    assert np.isfinite(y).all() and np.isfinite(v).all()
    h=np.exp(-float(t[-1]));assert old['h']==h and old['physical_ri']==R*h and old['physical_w']==1.1*h*W
    model=Annulus(mesh,H.copy(),np.array(port['D']),saved['angles'])
    model.U0,model.P0,model.J0=U0,P0,J0
    original=install_background(model,coeff)
    # All supports start beyond the entire fixed log layer. The exact unchanged
    # log profile fixes the analytic cut; the preceding original binding fixes
    # the native rounded scale, whose tiny radial mismatch is retained.
    for check in (np.array([0.]),np.array([float(cc[-1][1])])):
        assert all(np.array_equal(a,b) for a,b in zip(original(check),model.background(check)))
    residual,domain=assemble(model,t,np.column_stack((y,v)),1.)
    norm=float(np.max(abs(residual)));assert norm<3e-9 and domain>0
    left,right,first=cc[0];width=right-left
    assert left==0 and len(first)==6 and fl.AA==Q(float(1.1))*Q(W)/Q(R)
    assert first[0]==fl.AA and 5*(first[1]-first[0])/width==-fl.AA
    assert 20*(first[2]-2*first[1]+first[0])/width**2==fl.AA
    lo,hi=fixed_cut_interval(cc[-1][1])
    assert lo>0 and hi>=lo
    radius_error=max(abs(Q(float(R*h))-lo),abs(Q(float(R*h))-hi))
    rel_error=radius_error/lo
    unit_radius=Q(float(h))*Q(R)
    unit_error=max(abs(unit_radius-lo),abs(unit_radius-hi))/lo
    assert max(rel_error,unit_error)<Q(2,10**14)
    sha_little=lambda a:hashlib.sha256(np.asarray(a,dtype='<f8').tobytes()).hexdigest()
    info=dict(schema='q151-complete-affine-annulus-v1',base_metric=BASE,geometry_file=digest(args.geometry),
              annular_history=digest(args.history),affine_target_sha256=digest(args.affine_target),base_field=digest(base_path),
              anchor_field=digest(anchor_path),anchor_native_boundary=digest(cut_path),anchor_native_binding=digest(args.affine_anchor_binding),
              actual_annular_fraction=fraction,actual_outer_height_hex=saved['target_height_hex'],actual_coefficients_hex=saved['coefficients_hex'],
              actual_outer_H_sha256=sha_little(H),actual_inner_U_sha256=sha_little(y[0,:m]),annulus_physical_residual=norm,
              annulus_min_D=float(domain),unchanged_log_end=str(cc[-1][1]),same_native_h_hex=float(h).hex(),
              analytic_cut='(1/100000)*exp(-B)',analytic_h='ri/R',analytic_slope_twojet='(AA*ri,0,0)',
              native_h_R_relative_difference_upper=math.nextafter(float(unit_error),math.inf),
              rounded_cut_relative_difference_upper=math.nextafter(float(rel_error),math.inf),
              inner_model='Original analytic metric tail; affine annular anchor is verification and warm input only')
    return dict(saved,metric=key),info

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ['work','chord','factory','template','annulus','history']:parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--angular-port',type=Path,help='Source-checked zero-height graph at the requested order and fixed depth')
    parser.add_argument('--angular-modes',type=int,choices=(32,40,42,44,48),default=32)
    parser.add_argument('--nonlinear-steps',type=int,choices=(16,32,64,128,256,512,1024,2048),default=16,help='Actual original RK steps per represented profile before cusp subdivision')
    for name in ('step-reference-work','step-reference-root','step-reference-boundary'):
        parser.add_argument('--'+name,type=Path)
    parser.add_argument('--same-order-radial',action='store_true',help='Bind a nested M32 same-metric radial refinement with the original full-H and genuine preceding native cut')
    parser.add_argument('--physical-depth',type=int,default=8,help='Explicit native depth at this same angular order and fixed physical metric')
    parser.add_argument('--depth-reference-port',type=Path,help='Genuine same-order native port at the separately recorded shorter depth')
    parser.add_argument('--depth-reference-field',type=Path,help='Its original field with identical material rim, radial scale and continuous metric')
    parser.add_argument('--angular-prefix-port',type=Path,action='append',default=[],help='Previously represented port, starting at verified M32')
    parser.add_argument('--angular-reference-binding',type=Path,help='Lower-order genuine native binding at the identical metric and physical cut')
    parser.add_argument('--angular-field-angles',type=int,help='Actual high annular field projection quadrature')
    parser.add_argument('--angular-germ-reference-field',type=Path,help='Explicit lower-order pure e459 reference for an identical analytic germ and genuine prefix graphs only')
    parser.add_argument('--fixed-u-depth-boundary',type=Path,help='Genuine shorter-depth nonlinear boundary at this identical accepted annular field and U')
    parser.add_argument('--fixed-u-depth-root',type=Path,help='Its matching original fresh verified-state.npz')
    parser.add_argument('--angular-field-port',type=Path,help='If different, the actual enclosing-order port used when the accepted field was solved')
    parser.add_argument('--angular-anchor-field',type=Path,help='Original accepted field of the finite boundary used by the annular solver')
    parser.add_argument('--angular-anchor-boundary',type=Path,help='Optional source-bound finite-nonlinear endpoint employed solely to reconstruct the accepted annular subsystem')
    parser.add_argument('--geometry',type=Path,help='Individual fixed geometry accompanying a separately accepted implicit field history')
    parser.add_argument('--depth-port',type=Path,help='Same physical metric with a longer original stable graph')
    parser.add_argument('--export-input-only',action='store_true',help='Stop the original physical process group once its complete authentic first F/J input and immutable stages are on disk; no root or output is asserted')
    parser.add_argument('--export-first-batch',action='store_true',help='Finish at the original first saved Newton iterate for the binary all-node solver')
    for name in ('affine-base-field','affine-target','affine-anchor-field','affine-anchor-boundary','affine-anchor-binding'):
        parser.add_argument('--'+name,type=Path)
    args=parser.parse_args();assert not (args.export_input_only and args.export_first_batch);assert 1<=args.workers<=32;work=args.work.resolve();work.mkdir(parents=True);events=work/'events';events.mkdir()
    cfg=native.read(data(args.template,'design.json',CONFIG));graph_file=data(args.template,'graph.json.gz',GRAPH)
    data(args.template,'geometry.json',GEOMETRY);port=native.read(graph_file.parent/'linear-port.json')
    chain=[]
    if not cfg['depth']<=args.physical_depth<=32:raise ValueError('Invalid requested physical depth')
    deeper=args.physical_depth>cfg['depth']
    if args.same_order_radial:
        assert not deeper and args.angular_modes==32 and args.angular_reference_binding and args.angular_anchor_field and args.angular_anchor_boundary
        assert not args.angular_germ_reference_field and not args.angular_prefix_port and not args.fixed_u_depth_boundary
    validate_field=deeper or args.angular_modes>32 or args.same_order_radial
    assert bool(args.fixed_u_depth_root)==bool(args.fixed_u_depth_boundary)
    if args.fixed_u_depth_boundary:assert deeper and not args.angular_germ_reference_field
    if args.angular_germ_reference_field:assert args.angular_modes>32 and not deeper
    if not deeper and (args.depth_reference_port or args.depth_reference_field):raise ValueError('Depth reference requires a longer physical depth')
    if validate_field and not (args.angular_port and args.geometry):raise ValueError('Missing actual high physical field/port')
    if not validate_field and (args.angular_prefix_port or args.angular_reference_binding or args.angular_anchor_boundary or args.angular_anchor_field or args.angular_field_port or args.angular_field_angles):raise ValueError('High-field options require explicit --angular-modes')
    if args.depth_port and args.angular_port:raise ValueError('Supply one resolved refinement before a simultaneous refinement')
    if args.angular_port:
        refined=native.read(args.angular_port);graph_file=args.angular_port.with_name('graph.json.gz')
        assert refined['config_sha256']==CONFIG and refined['graph_sha256']==digest(graph_file) and refined['modes']==args.angular_modes and refined['steps']==cfg['linearSteps'] and refined['stages']==144*args.physical_depth
        if deeper:
            from q151_depth_graph_chain import check_depth_chain
            chain=check_depth_chain(args.angular_port,args.angular_prefix_port,args.angular_modes,args.physical_depth,cfg,CONFIG,GRAPH)
            cfg['depth']=args.physical_depth
        else:
            assert refined['verified_prefix_graph_sha256']==GRAPH
        if args.angular_modes>32 and not deeper:
            from q151_angular_native import check_graph_chain
            chain=check_graph_chain(data(args.template,'graph.json.gz',GRAPH),port,args.angular_port,args.angular_prefix_port,args.angular_modes)
        port=refined
    if args.depth_port:
        refined=native.read(args.depth_port);graph_file=args.depth_port.with_name('graph.json.gz')
        if not (refined['config_sha256']==CONFIG and refined['original_graph_sha256']==GRAPH and refined['graph_sha256']==digest(graph_file) and refined['modes']==24 and 8<refined['depth']<=32 and refined['linear_far']==cfg['linearFar'] and refined['steps']==cfg['linearSteps'] and refined['stages']==144*refined['depth']):raise ValueError('Refined graph does not have the same physical metric and far field')
        port=refined;cfg['depth']=refined['depth']
    depth=cfg['depth'];stage_count=144*depth;M=len(port['D']);assert M in (24,32,40,42,44,48)
    report=native.read(args.history);field_sha=digest(args.annulus);records=report if args.geometry else report['history']
    saved=next(x for x in records if x.get('field_sha256')==field_sha and x.get('accepted') and x.get('modes')==M)
    affine_info={};angular_info={}
    with np.load(args.annulus) as ds:
        if args.geometry:
            from q151_annulus import SOURCES
            geom=native.read(args.geometry)
            if args.fixed_u_depth_boundary:
                from q151_fixed_u_depth import validate
                saved,angular_info=validate(args,ds,saved,geom,port,field_sha,chain)
            elif validate_field:
                from q151_angular_native import check_field
                saved,angular_info=check_field(args,ds,saved,geom,port,field_sha,chain)
            elif 'macro_affine' in geom:
                saved,affine_info=check_affine_annulus(args,ds,saved,geom,port,field_sha)
            else:
                assert hashlib.sha256(json.dumps(geom['geometry'],separators=(',',':')).encode()).hexdigest()==ds['geometry'].item();assert list(SOURCES)==saved['source_sha256']==geom['source_sha256'];gref=next(r for r in geom['history'] if r['metric']==ds['geometry'].item() and r['scale']==saved['scale'] and r['accepted']);saved={**saved,'metric':gref['metric']}
            assert saved['port_sha256']==digest((args.angular_field_port or args.angular_port) if validate_field else args.angular_port) and saved['radial_nodes']==len(ds['x']) and np.isfinite(ds['dy']).all()
        assert ds['y'].shape==(2*M+1,len(ds['x'])) and ds['geometry'].item()==saved['metric'] and float(ds['scale'])==saved['scale'] and np.isfinite(ds['y']).all()
        length=float(ds['x'][-1]);U=ds['y'][:M,0].copy()
    h=np.exp(-length);w=1.1*h*W
    assert 0<h<1 and len(port['D'])==M and np.isfinite(port['D']).all()
    target=U*R*w
    source=dict(annulus_sha256=field_sha,annulus_geometry=saved['metric'],annulus_scale=saved['scale'],normalized_U=U.tolist(),
                h=h,physical_ri=R*h,physical_w=w,computational_H=target.tolist(),height_physical=(h*target).tolist(),template=CONFIG,graph=GRAPH)
    if affine_info:source['affine_validation']=affine_info
    if angular_info:source['angular_validation']=angular_info
    if args.angular_port:source.update(angular_modes=M,actual_graph=digest(graph_file),accepted_geometry=digest(args.geometry) if args.geometry else None)
    if args.depth_port or deeper:source.update(physical_depth=depth,stage_count=stage_count,depth_graph_sha256=port['graph_sha256'])
    if args.nonlinear_steps!=16:
        from q151_step_refine import bind_refinement
        source['nonlinear_integration_refinement']=bind_refinement(args,source,M,depth)
    elif any((args.step_reference_work,args.step_reference_root,args.step_reference_boundary)):
        raise ValueError('A step refinement requires a genuinely larger original RK grid')
    emit_registered_factory(args,cfg,graph_file,source,port,validate_field)


def emit_registered_factory(args,cfg,graph_file,source,port,validate_field):
    """Build the original physical factory at its already validated port and emit its genuine first input."""
    work=args.work.resolve();events=work/'events';events.mkdir(parents=True,exist_ok=True)
    depth=cfg['depth'];stage_count=144*depth;M=len(source['normalized_U'])
    h,w=source['h'],source['physical_w'];U=np.asarray(source['normalized_U']);target=np.asarray(source['computational_H'])
    field_sha=source['annulus_sha256'];saved=dict(metric=source['annulus_geometry'],scale=source['annulus_scale'])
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
    ns=work/'native';subprocess.run([sys.executable,prep,'--source-topic',chord,'--dest',ns,'--native-cli',exe,'--modes',str(M),'--spacing','2','--quadrature','512','--steps',str(args.nonlinear_steps),'--workers',str(args.workers)],check=True)
    cfg.update(modes=M,spacing=2,quadrature=512,steps=args.nonlinear_steps,physicalSlopeFactor=float(1.1*h),microParent=CONFIG,solveTolerance=1e-9,chordMaxCorrections=3,maxIterations=12,traceFile=str(work/'trace.jsonl'))
    if args.nonlinear_steps!=16:cfg['auditSteps']=max(args.nonlinear_steps,cfg.get('auditSteps',0))
    run=work/'runtime.json';native.dump(run,cfg);manifest=ns/'native-manifest.json';root=ns/'repro/source-root'
    env=dict(os.environ,VISIBLE_FLEX_SOURCE_ROOT=str(root),CLOSING_TAIL_CACHE=str(root/'topics/large-amplitude-twist-flex/scripts'),
             VISIBLE_FLEX_NATIVE_MANIFEST=str(manifest),VISIBLE_FLEX_NATIVE_MANIFEST_SHA256=digest(manifest),VISIBLE_FLEX_NATIVE_RUN_DIR=str(work/'native-fields'),
             VISIBLE_FLEX_SPARSE_PYTHON=sys.executable,VISIBLE_FLEX_SPARSE_LINEAR_HELPER=str(SCRIPTS/'nonlinear_tail/m3_sparse_shooting_deliverable/sparse_shooting_linear.py'),
             M3_FULL_GRAPH=str(graph),M3_FULL_GRAPH_SHA256=digest(graph),M3_FULL_SOURCE=str(work/'binding.json'),M3_FULL_EVENTS=str(events))
    for k in ('LD_LIBRARY_PATH','LD_PRELOAD'):env.pop(k,None)
    with subprocess.Popen(['node','--max-old-space-size=12000' if args.nonlinear_steps==2048 else '--max-old-space-size=7500' if args.nonlinear_steps==1024 else '--max-old-space-size=3800',ns/'scripts/950f-tail-stage-port-v3.mjs',run],env=env,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,start_new_session=args.export_input_only) as proc:
        ready=json.loads(proc.stdout.readline());native.dump(work/'ready.json',ready)
        if args.nonlinear_steps!=16:
            assert ready['cut']==native.read(args.step_reference_work/'ready.json')['cut']
            assert native.read(manifest)['fixed_scope']['steps']==cfg['steps']==args.nonlinear_steps
        assert ready['parameters']['depth']==stage_count and ready['parameters']['physicalDepth']==depth
        if validate_field:
            from fractions import Fraction as Q
            expected_cuff=Q(float(.295))-Q(float(.245))
            assert Q(ready['parameters']['rCuff'])==expected_cuff and expected_cuff>0
        assert abs(ready['cut']['radius']/R-1)<1e-13 and abs(ready['cut']['backgroundSlope']/w-1)<5e-13
        assert np.max(abs(np.array(ready['linearSlope'])-np.array(port['D']))/np.maximum(1,abs(np.array(port['D']))))<1e-9
        req=dict(height=target.tolist(),jacobian=True,audit=True);print('physical U2',U[0],'uniform H2',target[0],flush=True)
        proc.stdin.write(json.dumps(req)+'\n');proc.stdin.flush()
        if args.export_input_only:
            # The unmodified native adapter writes its static metadata and the
            # entire actual wire, hashes it, then appends this batch_start.
            folder=work/'native-fields';event_path=folder/'events.jsonl'
            try:
                while True:
                    record=None
                    if event_path.exists():
                        for entry in event_path.read_bytes().splitlines(keepends=True):
                            if not entry.endswith(b'\n'):continue
                            ev=json.loads(entry)
                            if ev.get('event')=='batch_start' and ev.get('call')==1 and ev.get('withJac'):
                                record=ev;break
                    if record is not None:break
                    if proc.poll() is not None:raise RuntimeError(f'Original factory exited {proc.returncode} before saving the authenticated F/J input: {proc.stdout.read()[-2000:]}')
                    time.sleep(.10)
                actual=folder/'0001-jac-input.bin'
                assert Path(record['input']['path']).resolve()==actual and digest(actual)==record['input']['sha256']
                static=[folder/'static-template.bin',folder/'static-metadata.json.gz']
                assert all(v.is_file() for v in static)
                native.dump(work/'initial-export.json',dict(field=field_sha,metric=saved['metric'],physical_depth=depth,
                            stages=stage_count,authenticated_original_first_input=record['input']['sha256'],token=record['token'],
                            original_static={str(z.relative_to(work)):digest(z) for z in static},binding=digest(work/'binding.json'),
                            completion='Original input only. Full native nonlinear residual and fresh J are computed separately.'))
            finally:
                if proc.poll() is None:
                    os.killpg(proc.pid,signal.SIGTERM)
                    try:proc.wait(timeout=15)
                    except subprocess.TimeoutExpired:
                        os.killpg(proc.pid,signal.SIGKILL);proc.wait()
            return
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
