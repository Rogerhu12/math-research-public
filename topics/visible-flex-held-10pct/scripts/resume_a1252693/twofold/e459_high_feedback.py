"""One finite-order coupled step on a frozen metric after a genuine native return."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
GEO = HERE.parent / 'geometry'
TAIL = HERE.parent / 'tail'


def read(path):
    return json.loads(path.read_text())


def write(path, payload):
    path.parent.mkdir(exist_ok=True, parents=True)
    temp = path.with_suffix(path.suffix + '.new')
    temp.write_text(json.dumps(payload, indent=2, allow_nan=False) + '\n')
    temp.replace(path)


def sha(path):
    with path.open('rb') as source:
        return hashlib.file_digest(source, 'sha256').hexdigest()


def require(test, message):
    if not test:
        raise ValueError(message)


def bits(values):
    return np.asarray(values, dtype='<f8').tobytes()


def fingerprint(folder, files):
    return {str(p.relative_to(folder)): sha(p) for p in files}


def ring_paths(ring):
    row = read(ring / 'final.json')
    field, geom = ring / row['field'], ring / row['geometry']
    require(row in read(ring / 'history.json') and row['accepted']
            and row['field_sha256'] == sha(field) and row['geometry_file_sha256'] == sha(geom)
            and row['metric'] == row['fixed_full_geometry'], 'Unbound ring result')
    return row, field, geom


def packet(folder):
    sm = read(folder / 'summary.json')
    require(sm['fixed'] and sm['solver_success'] and sm['terminal_kind'] == 'prescribed-physical-Dirichlet-height'
            and sm['raw_sha256'] == sha(folder / 'state.npz')
            and sm['quintic_sha256'] == sha(folder / 'physical.npz'), 'Unbound physical shoulder')
    return sm


def gate(ring, native, port):
    """Re-evaluate all original finite rows at the exact returned inner input."""
    sys.path[:0] = [str(TAIL), str(GEO)]
    from q151_annulus import Annulus, Q, fl, SOURCES
    from annulus_lobatto import assemble
    from affine_macro_model import BASE, metric_key, specification, install_background

    row, field, gg = ring_paths(ring)
    original = read(gg)
    binding = read(native / 'binding.json')
    bound = binding['angular_validation']
    cutpath = native / 'jets/boundary.npz'
    receipt = read(cutpath.with_name('return.json'))
    p = read(port)
    saved = native/'verified/verified-state.npz'
    hist = read(native/'verified/history.json')[-1]
    wire = native/'original-wire/final.output'
    wire_input = native/'original-wire/final.input'
    with wire_input.open('rb') as src:
        header = src.read(108)
    require(receipt['saved_root'] == sha(saved) and hist['fresh_jacobian'] 
            and hist['blocks'] == receipt['root_blocks'] and hist['output_sha256'] == sha(wire)
            and len(header) == 108 and header[44:108].decode('ascii') == hist['input_fingerprint'],
            'Missing paid original F/J input, output, or verified full native state')
    with np.load(field) as f, np.load(cutpath) as cut:
        H, coeff, t = f['Hphysical'], f['coefficients'], f['x']
        m = len(H)
        y, v = f['y'].T, f['dy'].T
        require(m in (40,42,48) and row['modes'] == m and y.shape == v.shape == (len(t),2*m+1)
                and row['radial_nodes'] == len(t), 'Different angular order or mesh')
        require(row['metric'] == binding['annulus_geometry'] == cut['geometry'].item() == receipt['metric']
                == f['geometry'].item() == metric_key(original)
                and original == specification(original['log_bernstein'], coeff)
                and bound['base_metric'] == metric_key(original['log_bernstein']) == BASE
                and list(SOURCES) == row['source_sha256'], 'Different full metric')
        require(bound['schema'] == 'q151-angular-fixed-metric-v1' and bound['geometry_file'] == sha(gg)
                and bound['annular_history'] == sha(ring/'history.json')
                and binding['annulus_sha256'] == receipt['field'] == cut['source_field'].item() == sha(field)
                and bound['actual_outer_height_hex'] == row['target_height_hex'] == list(map(float.hex,map(float,H)))
                and bound['actual_coefficients_hex'] == row['coefficients_hex'] == list(map(float.hex,map(float,coeff)))
                and bits(y[0,:m]) == bits(binding['normalized_U']) == bits(cut['U']), 'Different native input or outer trace')
        require(p['modes'] == m and p['config_sha256'] == fl.CONFIG
                and p['graph_sha256'] == sha(port.with_name('graph.json.gz'))
                and sha(port) == row['port_sha256'] and p['stages'] == row['stage_count']
                and p['stages'] == 144*row['physical_depth'], 'Different radial graph or depth')
        require(receipt['boundary_sha256'] == sha(cutpath) and receipt['verified']
                and max(receipt['root_blocks'].values()) < 1e-9 and min(receipt['min_A'],receipt['min_D']) > 0
                and receipt['J_shape'] == [3*m+2,m] and cut['J'].shape == (m+1,m), 'Missing original native value or all-mode variation')
        if receipt.get('verified_nonlinear_deep'):
            for k in ('saved_root','bound_native_J','source_input','verified_source'):
                require(isinstance(receipt[k],str) and len(receipt[k]) == 64, 'Missing true-cut identity')
        else:
            audit = receipt['audit']
            required = {'fullD','normalizedFullDefect','minLeading','minD','formalCurvature','maxPhysicalPV','actualMetric','holonomy'}
            require(set(audit) == required and np.isfinite(list(audit.values())).all()
                    and min(audit['minLeading'],audit['minD']) > 0, 'Incomplete all-level native audit')
        fl.RO = Q('.00001')
        radial = fl.numerical([(Q(l),Q(r),list(map(Q,c))) for l,r,c in original['log_bernstein']])
        model = Annulus(radial,H.copy(),np.zeros(m),row['angles'])
        model.U0, model.P0, model.J0 = cut['U'], cut['P'], cut['J']
        install_background(model,coeff)
        residual, domain = assemble(model,t,np.c_[y,v],1.)
        ds = float(model.wi*np.max(abs(y[0,m:] - cut['P'])))
        A = model.background(t[:1])[2][0]
        d2 = float(np.max(abs(model.wi/model.ri*(v[0,m:]+A*y[0,m:]) - cut['physical_second'])))
        error = float(np.max(abs(residual)))
    require(all(np.isfinite([error,domain,ds,d2])), 'Nonfinite original re-entry')
    return dict(modes=m,metric=row['metric'],field=sha(field),geometry=sha(gg),binding=sha(native/'binding.json'),
                real_cut=sha(cutpath),native_state=sha(saved),native_FJ=hist['output_sha256'],native_input=sha(wire_input),native_return=sha(cutpath.with_name('return.json')),outer_H=hashlib.sha256(bits(H)).hexdigest(),
                inner_U=hashlib.sha256(bits(y[0,:m])).hexdigest(),root_blocks=receipt['root_blocks'],original_annular_rows=error,
                min_domain=float(domain),inner_physical_slope=ds,inner_physical_second=d2,
                passed=bool(error<3e-9 and domain>0 and max(ds,d2)<3e-9))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('source','ring','seed','native','port','out','scratch'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--original-design',type=Path)
    parser.add_argument('--fractions',default='.0625,.25,1')
    parser.add_argument('--shoulder-tol',type=float,default=2e-8)
    parser.add_argument('--finite-tol',type=float,default=2e-9)
    args=parser.parse_args()
    ring,seed,native,port,out,scratch = [getattr(args,k).resolve() for k in ('ring','seed','native','port','out','scratch')]
    out.mkdir(parents=True,exist_ok=True)
    scratch.mkdir(parents=True,exist_ok=True)
    row,field,geom=ring_paths(ring)
    cut=native/'jets/boundary.npz'
    sm=packet(seed)
    H=np.asarray(sm['imposed_height'])
    m=row['modes']
    require(sm['modes']==m and sm['annular_metric']==row['metric'] and sm['angular_source_field']==sha(field)
            and list(map(float.hex,map(float,H)))==row['target_height_hex'], 'Shoulder seed belongs to another angular field')
    fractions=[float(x) for x in args.fractions.split(',')]
    require(fractions and len(set(fractions))==len(fractions) and all(0<f<=1 for f in fractions)
            and args.finite_tol>0 and 0<args.shoulder_tol<=5e-8,'Invalid finite tolerances or step fractions')
    sources=[Path(__file__).resolve(),HERE/'e459_angular_shoulder.py',HERE/'shoulder_dn_jac.py',HERE/'shoulder_rim.py',
             HERE/'physical_port.py',GEO/'annulus_angular_response.py',TAIL/'q151_outer_implicit_dn.py']
    identity=dict(ring=sha(field),geometry=sha(geom),history=sha(ring/'history.json'),seed=sha(seed/'summary.json'),
                  binding=sha(native/'binding.json'),cut=sha(cut),receipt=sha(cut.with_name('return.json')),port=sha(port),
                  fractions=fractions,shoulder_tol=args.shoulder_tol,finite_tol=args.finite_tol,
                  original_design=sha(args.original_design) if args.original_design else None,
                  code={x.name:sha(x) for x in sources},peak=sm['peak'],turn_caps=sm['turn_caps'])
    marker=out/'input.json'
    if marker.exists():require(read(marker)==identity, 'Different signed continuation or solver configuration')
    else:write(marker,identity)
    progress=out/'progress.json'
    state=read(progress) if progress.exists() else dict(input=sha(marker),stages={},trials=[])
    require(state['input']==sha(marker),'Changed stage root')
    def save():write(progress,state)
    def finish(status,**kw):
        write(out/'handoff.json',dict(status=status,metric=row['metric'],order=m,original_input=identity,**kw))
        print('HIGH_FEEDBACK',json.dumps(read(out/'handoff.json')),flush=True)

    def execute(name,script,argv,files,*,pending=False):
        old=state['stages'].get(name,{})
        if old.get('returncode')==0:
            directory=out/old['directory']
            require(all(sha(directory/k)==v for k,v in old['outputs'].items()),'Changed paid '+name)
            return directory
        if old.get('returncode') not in (None,124,137,143,-9,-15):return None
        # A hard wall interruption may leave complete files after the subprocess
        # exits but before the parent records its receipt. Reuse those outputs.
        prev=out/old['directory'] if old.get('directory') else None
        if prev and all((prev/p).is_file() for p in files):
            old.update(returncode=0,outputs=fingerprint(prev,[prev/p for p in files]));save()
            return prev
        attempt=old.get('attempt',-1)+1
        directory=out/(name+'-'+str(attempt))
        call=[sys.executable,'-u',str(script),*map(str,argv),'--out',str(directory)]
        if pending and prev and (prev/'pending.npz').is_file():call+=['--pending',str(prev/'pending.npz')]
        state['stages'][name]=dict(directory=directory.name,attempt=attempt,command=call)
        save()
        with (out/(directory.name+'.log')).open('w') as log:
            code=subprocess.run(call,stdout=log,stderr=subprocess.STDOUT).returncode
        data=state['stages'][name]
        data['returncode']=code
        data['outputs']=fingerprint(directory,[directory/p for p in files if (directory/p).is_file()])
        save()
        if code:return None
        require(len(data['outputs'])==len(files), 'Stage returned without full receipts: '+name)
        return directory

    ring_files=['field-000.npz','geometry-000.json','history.json','final.json','outer-dn.npz','outer-dn.json']
    shoulder_files=['angular-joint.json','regular-port-48.json','dirichlet-001/state.npz','dirichlet-001/physical.npz','dirichlet-001/summary.json']
    def ring_step(name,target,parent):
        call=['--field',field,'--geometry',geom,'--port',port,'--boundary',cut,'--native-anchor-field',field,
              '--modes',m,'--angles',row['angles'],'--physical-depth',row['physical_depth'],
              '--tol','2e-9','--step','.25','--min-step',str(1/4096),'--max-attempts',55,
              '--full-dn','--dn-batch',8,'--rim-vector',target,'--shoulder-anchor',parent]
        if args.original_design:call+=['--original-design',args.original_design]
        return execute(name,GEO/'annulus_angular_response.py',call,ring_files)
    def shoulder(name,ring_dir,tail,seed_dir,affine=False):
        call=['--source',args.source.resolve(),'--seed',seed_dir,'--annulus',ring_dir,'--tail',tail,
              '--tol',args.shoulder_tol,'--max-nodes',4000,'--warm-stride',3,'--paged-storage',scratch/(name+'-factors')]
        if affine:call+=['--allow-affine-end']
        return execute(name,HERE/'e459_angular_shoulder.py',call,shoulder_files,pending=True)
    def handoff_pair(ring_dir,shoulder_dir):
        rr,ff,gg=ring_paths(ring_dir)
        joint=read(shoulder_dir/'angular-joint.json');p=shoulder_dir/'dirichlet-001';s=packet(p)
        require(joint['field']==rr['field_sha256']==s['angular_source_field'] and joint['metric']==s['annular_metric']==row['metric']
                and joint['raw']==s['raw_sha256'] and joint['physical']==s['quintic_sha256'] and s['peak']==sm['peak']
                and s['turn_caps']==sm['turn_caps'] and s['meridian_length']==sm['meridian_length'], 'Different coupled field or fixed controls')
        slope=np.array(joint['actual_slope_coefficients']);second=np.array(joint['actual_second_coefficients'])
        require(slope.shape==second.shape==(m+1,) and np.isfinite(np.r_[slope,second]).all(),'Incomplete rim')
        return dict(ring=os.path.relpath(ring_dir,out),field=ff.name,field_sha256=sha(ff),geometry=gg.name,geometry_sha256=sha(gg),
                    history_sha256=sha(ring_dir/'history.json'),packet=os.path.relpath(p,out),raw_sha256=s['raw_sha256'],
                    physical_sha256=s['quintic_sha256'],joint_sha256=sha(shoulder_dir/'angular-joint.json'),
                    target_height_hex=rr['target_height_hex'],native_at_current_U=joint['deep_at_current_U'],
                    nonconstant_slope_max=float(np.max(abs(slope[1:]))),mean_slope=float(slope[0]),mean_second=float(second[0]),
                    nonconstant_second_max=float(np.max(abs(second[1:]))),G=float(joint['G']),actual_4096=joint)
    def target(path,values,**origin):
        write(path,dict(metric=row['metric'],fixed_peak_hex=float(sm['peak']).hex(),fixed_turn_caps_hex=list(map(float.hex,map(float,sm['turn_caps']))),
                        target_height_hex=list(map(float.hex,map(float,values))),**origin))
    paid=gate(ring,native,port)
    write(out/'reentry.json',paid)
    if not paid['passed']:
        unchanged=out/'same-height.json';target(unchanged,H,source_field=sha(field))
        corrected=ring_step('same-height-ring',unchanged,seed)
        if corrected is None:
            finish('same-height original annulus did not return at the fresh native anchor',reentry=paid);return
        cf=ring_paths(corrected)[1]
        with np.load(cf) as f:
            changed=hashlib.sha256(bits(f['y'][:m,0])).hexdigest()!=paid['inner_U']
            require(bits(f['Hphysical'])==bits(H),'Changed fixed height on native recorrection')
        physical=shoulder('same-height-shoulder',corrected,corrected/'outer-dn.npz',seed,True)
        if physical is None:
            finish('same-height ring returned; complete shoulder pending',reentry=paid,ring=os.path.relpath(corrected,out));return
        finish('same-height corrected field needs native binding; equal U can reuse the verified original response' if not changed else 'same-height corrected field requires the true native at the changed U',reentry=paid,
               inner_U_bits_changed=changed,selected=handoff_pair(corrected,physical));return

    outer=native/'outer'
    if not (outer/'outer-dn.json').is_file():
        outer=execute('true-outer',TAIL/'q151_outer_implicit_dn.py',
                      ['--field',field,'--history',ring/'history.json','--geometry',geom,'--boundary',cut,
                       '--affine-native-binding',native/'binding.json','--angles',row['angles'],'--node-nullspace','--dn-batch',8],
                      ['outer-dn.npz','outer-dn.json'])
        if outer is None:
            finish('true original ring passed; all-column outer response pending',reentry=paid);return
    op=outer/'outer-dn.npz';orec=read(outer/'outer-dn.json')
    require(orec['packet']==sha(op) and orec['source_field']==sha(field) and orec['endpoint_source']==sha(cut)
            and orec['affine_native_binding']==sha(native/'binding.json') and orec['verified_nonlinear_deep']
            and orec['metric']==row['metric'] and orec['J_shape']==[3*m+2,m] and orec['relative_backward_error']<1e-11,
            'Different true original all-mode response')
    curr=shoulder('current-shoulder',ring,op,seed)
    if curr is None:
        finish('fresh native verified; tight physical shoulder pending',reentry=paid);return
    baseline=handoff_pair(ring,curr)
    require(baseline['native_at_current_U'],'Unverified current native')
    if baseline['nonconstant_slope_max']<=args.finite_tol:
        finish('finite nonconstant modes met tolerance; check higher order and full seam',reentry=paid,selected=baseline);return
    curpacket=curr/'dirichlet-001'
    tangent=execute('current-jacobian',HERE/'shoulder_dn_jac.py',
                    ['--source',args.source.resolve(),'--packet',curpacket,'--tail',op,'--workspace',scratch/'current-jacobian','--stream-boundary'],
                    ['shoulder-dn.npz','shoulder-dn.json'])
    if tangent is None:
        finish('real shoulder and native verified; original shoulder variation pending',reentry=paid,selected=baseline);return
    tj=tangent/'shoulder-dn.npz';sj=read(tangent/'shoulder-dn.json')
    with np.load(tj) as sh,np.load(op) as tail:
        require(sj['packet']==sha(tj) and sj['columns']==m and sj['verified_nonlinear_deep'] and sj['tangent_backward']<2e-12
                and tail['nonlinear_deep'].item() and tail['field'].item()==sha(field) and tail['inner_boundary'].item()==sha(cut)
                and bits(sh['H'])==bits(tail['physical_H'])==bits(H)
                and sh['shoulder'].item()==baseline['raw_sha256'] and sh['physical'].item()==baseline['physical_sha256']
                and sh['tail_sha'].item()==sha(op) and sh['J'].shape==tail['J'].shape==(3*m+2,m),'Unbound full shoulder variation')
        jac=sh['J'][:m]-tail['J'][:m];gap=sh['value'][:m]-tail['value'][:m]
        dx=np.linalg.solve(jac,-gap)
        residual=float(np.max(abs(jac@dx+gap)))
        require(np.isfinite(dx).all() and residual<5e-10,'All-mode Schur equations failed')
    write(out/'direction.json',dict(shoulder=sha(tj),outer=sha(op),all_original_rows=sj['rows'],
          nonconstant_slope_max=baseline['nonconstant_slope_max'],finite_functional_gap=float(max(abs(gap))),
          finite_residual=residual,singular_values=np.linalg.svd(jac,compute_uv=False).tolist(),
          delta_height_hex=list(map(float.hex,map(float,dx)))))
    for i,fraction in enumerate(fractions):
        label='trial-%03d'%i
        wanted=out/(label+'.json')
        target(wanted,H+fraction*dx,fraction=fraction,source_shoulder=baseline['raw_sha256'],source_tangent=sha(tj),source_tail=sha(op))
        rr=ring_step(label+'-ring',wanted,curpacket)
        trial=dict(fraction=fraction,target=sha(wanted),ring_returned=rr is not None)
        ps=shoulder(label+'-shoulder',rr,rr/'outer-dn.npz',curpacket,True) if rr else None
        trial['shoulder_returned']=ps is not None
        if ps:
            after=handoff_pair(rr,ps)
            require(after['target_height_hex']==read(wanted)['target_height_hex'] and not after['native_at_current_U'],'Trial lineage failed')
            trial.update(actual=after,strict_decrease=after['nonconstant_slope_max']<baseline['nonconstant_slope_max'])
        if len(state['trials'])>i:state['trials'][i]=trial
        else:state['trials'].append(trial)
        save()
        if trial.get('strict_decrease'):
            finish('actual finite shoulder/annular nonconstant gap decreased; new U requires full native verification',
                   reentry=paid,baseline=baseline,selected=after,trial=trial,original_direction=sha(out/'direction.json'));return
    finish('no tested real pair reduced the finite nonconstant gap',reentry=paid,baseline=baseline,trials=state['trials'])


if __name__=='__main__':
    main()
