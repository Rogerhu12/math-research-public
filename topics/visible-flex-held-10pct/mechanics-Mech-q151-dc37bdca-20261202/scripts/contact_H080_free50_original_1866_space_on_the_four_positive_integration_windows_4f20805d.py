"""Restore the original 1866-direction H080 field and solve with the four 1869 quadrature windows.

The two candidates are tested on the same high-order positive rule. The
three discarded coefficients are never treated as an accepted state change.
No higher-space secant or reduced coordinate is reused in this space.
"""
import argparse
from copy import copy
from hashlib import sha256
import importlib
import inspect
from io import BytesIO
import json
import os
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
SIGNED = ["scripts/contact_H080_fixed_free50_positive_sources_with_the_two_signed_K36_windows_4f20805d.py","7a9dd60752fb5ea5a292cc57d8e48e98349c691f75845988e2b3b05fa0947cb3"]
SIGNED_REQUEST = ["parameters/contact_H080_fixed_free50_positive_sources_with_the_two_signed_K36_windows_4f20805d.json","6ccd64f9e9be42c0b83ce48f8a09d675bcf80fa499691a863f8614f2e886e367"]
FROZEN = ["scripts/contact_H080_fixed_free50_quarter_radius_sources_after_freezing_the_actual_shell_4f20805d.py","6be741abc5a33c16e1105fee5a06473c5775f97031a12c71ff0abf01adc8a3f3"]
PARENT = ["scripts/contact_H080_fixed_free50_measured_membrane_quarter_radius_and_independent_sources_4f20805d.py","436c677b12f752e82c64f72f1be4f1d028f66923c8607cbcce353ef505732097"]
HISTORY = ["scripts/contact_H080_fixed_free50_positive_shoulder_sources_at_its_measured_1024_field_4f20805d.py","4dbecced3e76b462ac0c98b189aa71f7084be7c5e4ebeeacc060c5da221d7a03"]
HELD = ["parameters/contact_H080_fixed_free50_quarter_radius_sources_after_freezing_the_actual_shell_4f20805d.json","f0eca3d6e0fcd4416fc4ee90cc3b726c1acfe2df17232f5851898a3b910d9d7a"]
BASIS = ["scripts/access_H080_free50_native_controls_from_the_measured_K32_reference_4f20805d.py","0cb31a29e6256a7280a72ef8e59edb5fe25121a0dc528fe7d209a45edcfa86db"]
BASIS_PLAN = ["parameters/access_H080_free50_native_controls_from_the_measured_K32_reference_4f20805d.json","d16b7172245b84867f9efb0104f17600721aa67032e896f78595dc04e83ddd0b"]
POSITIVE = ["scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py","6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed"]
PANELS = ["scripts/contact_positive_two_dimensional_material_quadrature_on_local_shoulder_windows_4f20805d.py","ddbf3d11708d1198ed9873b40fd5e3705af23bb41cf28c72e5937fb3f20d632b"]
HIGH = ["results/runs/48547156476/extension-1-read-H080-free50-after-63step-170tile-spline-value-reuse/output/current_H080_free50_recent_total_gradient_field_and_preserved_searches.json","aebc45420411080f01e673f8dfd3f72e6f478e3e783b1f6a5f1d3c3815d22db9"]
K32 = ["parameters/preserve_H080_free50_original_K32_K36_4f20805d.json","5e15642b308838e6b41de40facddd888eb19296040b42dd49a05c62015e4a996"]
WINDOWS = ["parameters/preserve_H080_free50_original_1863_1866_4f20805d.json","a687a028d3398c4c954cbb336286262ee3b7ab37b0b9c42b1d225cac9b7fe5b7"]
STORE = ["scripts/preserve_registered_original_archives_as_signed_byte_chunks_4f20805d.py","3d259dea666b47a0bfeda47928f6e62d1e201e3bc0c1ad8b96d1946571ff7875"]
DOWNLOAD = ["scripts/receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d.py","593e9ea1b2ff8c34362da277bddc71b0ee4568c3bea64606b1f2553171000491"]
SCHEMA = 'q151-H080-free50-comparable-1866-positive-v1'
HISTORY_GRID = 'original_frame/original_grid'
MEMBER = 'preserved_registered_original_archive_byte_chunks.json'
LOCATIONS = {
    15942438955: 'prior_grid/retained_frame/independent50/15942438955.zip',
    15957079978: 'prior_grid/retained_frame/actual_K36_endpoint.zip',
    15984747002: 'prior_grid/accepted_1863.zip',
    15991607910: 'accepted_1866.zip',
}


def check(value, why):
    if not value:
        raise ValueError(why)


def digest(data):
    return sha256(data).hexdigest()


def raw(v):
    return digest(np.ascontiguousarray(v).tobytes())


def path(ref):
    where = (BASE/ref[0]).resolve()
    check(where.is_relative_to(BASE) and digest(where.read_bytes()) == ref[1], 'Different source ' + ref[0])
    return where


def doc(ref):
    return json.loads(path(ref).read_bytes())


def module(ref):
    file = path(ref)
    mod = importlib.import_module(file.stem)
    check(Path(mod.__file__).resolve() == file, 'Different imported numerical source ' + ref[0])
    return mod


def write(file, data):
    file.parent.mkdir(exist_ok=True, parents=True)
    tmp = file.with_name(file.name+'.part')
    tmp.write_bytes(data)
    tmp.replace(file)


def encode(obj):
    return (json.dumps(obj, allow_nan=False, separators=(',', ':'))+'\n').encode()


def save(file, obj):
    data = encode(obj)
    check(len(data) < 100000, 'Oversize scientific output')
    write(file, data)


def arrays(file, owner, **values):
    f = BytesIO()
    meta = dict(owner=owner, payload={k:raw(v) for k,v in values.items()})
    np.savez(f, metadata=np.array(encode(meta).decode()), **values)
    check(f.tell()<5000000, 'Oversize coordinate file')
    write(file, f.getvalue())


def recover(file, owner):
    with np.load(file, allow_pickle=False) as f:
        m = json.loads(f['metadata'].item())
        values = {k:f[k].copy() for k in f.files if k!='metadata'}
    check(m == dict(owner=owner, payload={k:raw(v) for k,v in values.items()}) and
          all(np.isfinite(v).all() for v in values.values()), 'Different retained coordinates')
    return values


def download(folder, arc):
    dest = folder/(str(arc['archive_id'])+'.zip')
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.is_file():
        module(DOWNLOAD).archive_download(arc,dest)
    check(dest.stat().st_size == arc['archive_bytes'] and digest(dest.read_bytes()) == arc['archive_sha256'],
          'Different complete field archive')
    pack = ZipFile(dest)
    check(len(set(pack.namelist())) == len(pack.namelist()), 'Repeated member in original field archive')
    return pack


def install(a, groups):
    check(len(groups)==2, 'Expected both input groups')
    output = a.grid_dir/HISTORY_GRID
    seen = set()
    for spec, source in zip(groups,(K32,WINDOWS),strict=True):
        plan = doc(source)
        rec = doc(spec['preservation'])
        arc = spec['archive']
        check(plan['entry']==STORE and plan['transport']==DOWNLOAD and plan['chunk_bytes']==4000000 and
              rec['entry']==STORE and rec['request']==source and rec['all_preserved'] and
              rec['preserved_count']==2 and rec['chunk_bytes']==plan['chunk_bytes'] and
              [x['original'] for x in rec['archives']]==plan['archives'], 'Different preserved input group')
        with download(a.grid_dir/'preserved',arc) as pack:
            check(digest(pack.read(MEMBER))==spec['preservation'][1], 'Different verified preservation source')
            for row in rec['archives']:
                old = row['original']
                ident = old['archive_id']
                check(ident in LOCATIONS and ident not in seen and row['status']=='preserved' and
                      row['byte_exact_roundtrip'] and row['phase']=='complete', 'Different preserved original')
                seen.add(ident)
                n = (old['archive_bytes']+3999999)//4000000
                check(row['chunk_count']==len(row['chunks'])==n, 'Incomplete original archive')
                data = bytearray()
                for index,line in enumerate(row['chunks']):
                    name = 'original_archive_%s_part_%04d.npz'%(ident,index)
                    body = pack.read(name)
                    size = min(old['archive_bytes']-len(data),4000000)
                    check(line == dict(file=name, bytes=len(body),sha256=digest(body),array='archive_bytes',
                            dtype='uint8',shape=[size],chunk_index=index,chunk_count=n,offset=len(data),
                            payload_sha256=line['payload_sha256'],byte_exact_roundtrip=True),
                            'Different preserved archive input')
                    with np.load(BytesIO(body),allow_pickle=False) as f:
                        meta = json.loads(f['metadata'].item())
                        arr = f['archive_bytes']
                        check(set(f.files)=={'metadata','archive_bytes'} and arr.dtype==np.dtype('uint8') and
                              arr.shape==(size,) and digest(arr.tobytes())==line['payload_sha256'] and
                              meta==dict(schema='q151-signed-native-zip-byte-chunk-v1',original=old,
                              array='archive_bytes',chunk_index=index,chunk_count=n,offset=len(data),bytes=size,
                              payload_sha256=line['payload_sha256']), 'Different preserved archive payload')
                        data.extend(arr.tobytes())
                check(len(data)==old['archive_bytes']==row['reconstructed_bytes'] and
                      digest(data)==old['archive_sha256']==row['reconstructed_sha256'], 'Different joined ZIP')
                where = output/LOCATIONS[ident]
                if not where.exists():
                    write(where,data)
                check(digest(where.read_bytes())==old['archive_sha256'], 'Conflicting input at registered path')
    check(seen==set(LOCATIONS), 'Different original archive selection')


def high_endpoint(a, high):
    state = high['accepted_field']['state']
    name,size,fingerprint = state['source']
    check(name=='accepted_material_field.npz' and high['complete_readback'] and high['archive_read_complete']
          and high['material_frame']['shell_and_allowed']==[1875,1869], 'Different 1869 source')
    with download(a.grid_dir/'accepted',high['archive']) as z:
        body = z.read(name)
        check(len(body)==size and digest(body)==fingerprint,'Different 1869 accepted state')
    with np.load(BytesIO(body),allow_pickle=False) as f:
        x,d = f['x'].copy(),f['d'].copy()
        payload = [raw(v) for v in (x,d,f['secant_s'],f['secant_y'])]
        m = json.loads(f['metadata'].item())
    check(m['payload']==state['payload']==payload and payload[:2]==high['current_x_d'] and
          m['history']==high['accepted_field']['history'] and len(m['history'])==67 and
          x.shape==(1875,) and x.dtype==np.float64 and np.isfinite(x).all() and
          d.shape==(2,) and d.dtype==np.float64 and not d.any(),'Different 1869 candidate source')
    for tag in ('g3t1024','g5t1024'):
        for degree in ('4','8'):
            result = high['current_measured_sources'][tag][degree]
            f = result['actual']
            check(result['stationary'] and f['source_rule']==tag+'_rect'+degree and
                  f['proper_pose'] and f['constraint_residual']<1e-7 and f['projected_inf']<=2e-5 and
                  [f[k+'_sha256'] for k in ('x','d')]==payload[:2] and
                  f['operator_identity']==high['material_frame']['operator'],'Different 1869 verification')
    return x,d


def finger_measurement(cp, x, d, ctrl, signed):
    ec,gc,gd,moment,stats = cp.value(x,ctrl.theta,d,ctrl.p.penalty)
    check(raw(x)==signed['x_sha256'] and raw(d)==signed['d_sha256'] and not d.any() and
          len(stats['fingers'])==2 and np.isfinite(ec) and np.isfinite(moment) and np.isfinite(gc).all(),
          'Different actual finger field')
    outward = [float(v['outward_center_force_N']) for v in stats['fingers']]
    lengths = [float(v['pressure_normal_force_N']) for v in stats['fingers']]
    check(np.array_equal(-gd,outward) and all(np.isfinite(lengths)) and min(lengths)>=0.,
          'Different contact channels')
    return dict(x=raw(x),d=raw(d),upper_drive_torque_Nm=moment/1000.,lower_drive_torque_Nm=0.,
                pose_moment_Nmm=stats['pose_moment_Nmm'],pressure_normal_force_N=lengths,
                outward_center_force_N=outward,active_area_mm2=[v['active_area_mm2'] for v in stats['fingers']],
                active_nodes=[v['active_nodes'] for v in stats['fingers']],contact_J=ec/1000.,
                outward_minus_stored_finger_N=(np.asarray(outward)-signed['finger_N']).tolist(),
                measured_minus_stored_contact_J=ec/1000.-signed['contact_J'],
                measured_minus_stored_drive_Nm=moment/1000.-signed['drive_torque_Nm'],
                contact_gradient=raw(gc),contact_travel_gradient=raw(gd),
                coordinate_convention='The outward forces are the +y and -y projections. The scalar pressure integrals sum nonnegative normal loads. Moments are converted from N mm to N m.')


def frame(a, actual, higher, current, ctrl, rule, co, base_contact, old):
    window_module=module(["scripts/contact_H040_strain_peak_material_windows_4f20805d.py","c1ded65f5cfba3b6f9b5711f0cc39a274ad3abb16de72e0d963072e49b9c422b"])
    PeakWindows,JoinedWindows=window_module.PeakWindows,window_module.JoinedWindows
    t,ptr,x,d,_ = current
    p = doc(doc(SIGNED_REQUEST)['positive_request'])
    previous = doc(p['previous_space'])
    registered = previous['parent']
    check(p['positive_worker']==POSITIVE and p['positive_kernel']==PANELS and p['angular_background']==1024 and
          p['face_grids']==[[48,512],[48,1024]] and p['fixture']==[.8,'fixed','free',10] and
          p['correct'] and p['operator']==actual['material_frame']['operator'] and
          actual['material_frame']['initial_x']==p['x'] and actual['material_frame']['initial_d']==p['d'] and
          actual['material_frame']['endpoint']==p['endpoint'], 'Different 1869 positive rule')
    check(t['endpoint_sha256']==registered['endpoint'] and registered['plan']==HELD[1] and
          t['operator']==ctrl.operator_identity==registered['operator'] and
          t['final']==previous['original_response'] and t['final']['source_rule']=='g5t512' and
          co==ptr['model_contract'] and t['origin']['index']==10 and t['origin']['theta_deg']==50 and
          t['origin']['direction']=='increasing' and ctrl.W.shape==(1872,1866) and ctrl.A.shape==(6,1872) and
          not ctrl.soft and ctrl.p.gtol==2.e-5 and ctrl.theta==np.deg2rad(50.) and
          (raw(x),raw(d))==(registered['x'],registered['d']) and not d.any() and
          [raw(v) for v in (ctrl.A,ctrl.W,ctrl.shell._reference)]==
          [co[k] for k in ('A','W','H0')]==[registered[k] for k in ('A','W','H0')],
          'Different 1866 field, physical frame or fixture')
    foot = rule.stream.foot
    sites = list(foot.patches)
    fourth = previous['sites']['new_window']
    check(len(sites)==3 and sites[:2]==json.loads((a.out/'retained_K36_window_replay.json').read_bytes())['parent']['material_windows'] and
          sites[2]==previous['sites']['wide'] and registered['material_windows']==[fourth] and
          np.isclose(sites[2]['radius_mm'],sites[0]['radius_mm']/2,rtol=1e-12,atol=0.) and
          np.isclose(fourth['radius_mm'],sites[2]['radius_mm']/2,rtol=1e-12,atol=0.),
          'Different inherited source windows')
    all_sites = sites+[fourth]
    xh,dh = higher
    check(raw(dh)==raw(d) and raw(np.column_stack((ctrl.A,np.zeros((6,3)))))==actual['frame_A_W'][0],
          'Different upper constraints after the last three physical coordinates')
    # The replayed 1875-coordinate operator is used only for contact measurement.
    # Its tail is a physical displacement window. No high-space W or H is fabricated.
    more = PeakWindows([fourth])
    shell = old.new_ring(a,ctrl.shell,more,x,t)
    windows = JoinedWindows(foot,more)
    check(windows.patches==all_sites and shell.size==1875 and base_contact.shell.size==1863,
          'Different full material embedding')
    pressure = old.prior.embedding.augmented_contact(base_contact,shell,windows)
    contact_high = finger_measurement(pressure,xh,dh,ctrl,actual['last_reported_response'])
    check(np.allclose(contact_high['outward_center_force_N'],actual['last_reported_response']['finger_N'],
                      rtol=2e-10,atol=2e-11) and
          np.isclose(contact_high['upper_drive_torque_Nm'],actual['last_reported_response']['upper_drive_torque_Nm'],
                     rtol=2e-10,atol=2e-11) and
          np.isclose(contact_high['contact_J'],actual['last_reported_response']['contact_J'],rtol=2e-10,atol=2e-11),
          'Different 1869 same-field contact and pose')
    low = dict(p, x=raw(x), d=raw(d), operator=ctrl.operator_identity, endpoint=t['endpoint_sha256'],
               W_shape=[1872,1866], A_shape=[6,1872], sites=sites)
    profile = dict(physical=registered,original_source=t['final'],constraint_rows=raw(ctrl.A),basis=raw(ctrl.W),
                   natural=raw(ctrl.shell._reference),original_control=t['origin'],fixed_pressure_penalty=ctrl.p.penalty,
                   higher_source=HIGH,measured_1869_contact=contact_high,material_sites=all_sites,
                   lower_displacement_sites=sites,angular_background=1024,radial_orders=[3,5],
                   rectangle_orders=[4,8],face_grids=p['face_grids'],held_endpoint=t['endpoint_sha256'],
                   lower_x=raw(x),higher_x=raw(xh),higher_candidate=raw(xh[:1872]),
                   last_three_high_physical_coefficients=xh[1872:].tolist(),
                   compliance='fixed',spatial_coefficient_map='Keep indices 0 through 1871 of the physical vector. Drop only the three quarter-window coefficients.',
                   imported_reduced_steps=0,imported_gradient_changes=0)
    save(a.out/'H080_free50_1866_common_rule_definition.json',profile)
    return low,all_sites


def fresh_panels(physical, old_sites, integration):
    base = physical.panels.integrate
    check(Path(inspect.getsourcefile(base)).resolve()==path(PANELS), 'Different two-dimensional source')
    clause = 'stream.foot.patches==sites'
    adapted = physical.replace(base,clause,'stream.foot.patches==physical_sites and sites==four_sites',
                               physical_sites=old_sites,four_sites=integration)
    def on_four(directory,ctrl,rule,x,d,base,gradient,sites,guard):
        check(sites==old_sites and len(old_sites)==3 and integration[:3]==sites and len(integration)==4,
              'Different displacement or integration windows')
        return adapted(directory,ctrl,rule,x,d,base,gradient,integration,guard)
    return on_four


def continuity(ctrl, x0, x1):
    # Sample the common six-control pose branch. These finite observations do
    # not certify all intermediate configurations of an equilibrium path.
    rows = []
    for j in range(17):
        z = (1.-j/16.)*x0+(j/16.)*x1
        pose = ctrl.ex.pose_branch(z,False)
        rows.append(dict(fraction=j/16., proper_pose=bool(pose['proper_pose']),
                         constraint_residual=float(np.max(abs(ctrl.rows@z)))))
    return dict(samples=rows, all_observed_proper=all(v['proper_pose'] and
                v['constraint_residual']<1e-7 for v in rows))


def candidate_picker(a, ctrl, restricted):
    def choose(measure, old, d):
        test = continuity(ctrl,old,restricted)
        check(test['samples'][0]['proper_pose'] and test['samples'][0]['constraint_residual']<1.e-7,
              'Original physical branch changed')
        original,vo = measure(old,d,5)
        candidates = dict(old_1866=vo[2],truncated_1869=None)
        for field in original['orders'].values():
            check(field['actual']['x_sha256']==raw(old),'Different original 1866 measurement')
        def valid(values):
            return (np.isfinite(values[0]) and np.isfinite(values[1]).all() and
                    values[2]['proper_pose'] and values[2]['constraint_residual']<1.e-7)
        check(valid(vo),'Original field is not an admissible cold start')
        chosen = old
        label = 'old_1866'
        why = 'Retain the original field unless the second starting point has a strictly lower measured potential.'
        report = dict(x_original=raw(old),x_restricted=raw(restricted),d=raw(d),measurements=candidates,
                      branch=test,rule='g5t1024_rect8',criterion=why,accepted_updates=0)
        target = a.out/'H080_free50_two_actual_starting_fields.json'
        save(target,report)
        if test['samples'][-1]['proper_pose'] and test['samples'][-1]['constraint_residual']<1.e-7:
            try:
                _,v1 = measure(restricted,d,5)
            except ValueError as exc:
                if str(exc) not in ('Degenerate or nonfinite fine-rule field','Invalid deformed material shoulder',
                                    'Invalid material shell evaluation','Invalid original material rectangle'):
                    raise
                report['inadmissible_restricted_field'] = str(exc)
            else:
                candidates['truncated_1869'] = v1[2]
                report['restricted_minus_old_Nmm'] = float(v1[0]-vo[0])
                if test['all_observed_proper'] and valid(v1) and v1[0]<vo[0]:
                    chosen,label = restricted,'truncated_1869'
        report.update(selected=label,selected_x=raw(chosen),cold_initialization_only=True,
                      inherited_high_steps=False,initial_point_is_not_an_armijo_update=True)
        save(target,report)
        arrays(a.out/'H080_free50_initial_physical_coordinates.npz',
               dict(original=raw(old),truncated=raw(restricted),selected=label,travel=raw(d)),
               original=old,truncated=restricted,d=d)
        return chosen.copy(),d.copy()
    return choose


COEFFICIENTS = ["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
ACC = ["scripts/contact_H040_soft_free_actual_4096_source_8192_partial_4f20805d.py","800cce448e0590644166c9ee758ce953cb2e4b9105f409ce02b7cac0e4516a8f"]
DIRECTION = ["scripts/contact_phase_fine_trust_4f20805d.py","2bc104bf1ad538264fac8eb68cf0803c2d363c541fc61e753a72257dca464a6a"]


def uniform_operator(physical, coefficients):
    # Keep the original evaluate identity for the 800c accumulator. Limit
    # coefficient reuse to its actual scalar traversal, then restore rep.
    def radial(folder,ctrl,x,d,rule,origin):
        physical.radial(folder,ctrl,x,d,rule,origin)
        stream = rule.stream
        evaluate = stream.evaluate
        fn = getattr(evaluate,'__func__',None)
        if (getattr(evaluate,'__self__',None) is not stream or fn is None or
                fn.__code__.co_filename!=str(physical.HERE)+':independent_scalar' or
                not all(callable(fn.__globals__.get(k)) for k in ('begin','write'))):
            return
        from types import MethodType
        def scalar(self, point):
            try:
                try:
                    pair,_ = coefficients.coefficient_cache(self)
                except (AttributeError,OSError,TypeError,ValueError):
                    pair = None
                if pair is None:
                    return evaluate(point)
                geom,rep = pair
                with patch.object(geom,'rep',rep):
                    return evaluate(point)
            finally:
                self.evaluate=evaluate
        stream.evaluate=MethodType(scalar,stream)
    return radial


def direction_storage(a, ctrl):
    # Persist the actual reduced direction and trial coordinates before
    # each invocation that may be stopped by the material budget.
    def proposal(fn,it,x,d,matrix,g,radius):
        check(Path(inspect.getsourcefile(fn)).resolve()==path(DIRECTION),'Different trust-region direction')
        owner=dict(plan=a.plan_sha256,operator=ctrl.operator_identity,W=raw(ctrl.W),x=raw(x),d=raw(d),
                   i=it,g=raw(g),radius=radius,source=DIRECTION,rule='g5t1024_rect8')
        file=a.out/'1866_search'/('%04d'%it)/'direction.npz'
        if not file.is_file():
            delta,shift=fn(matrix,g,radius)
            slope=float(delta@g)
            check(np.isfinite(slope) and slope<0 and np.isfinite(shift),'Invalid new direction')
            arrays(file,owner,delta=delta,gradient=g,shift=np.asarray(shift),slope=np.asarray(slope),
                   matrix_sha256=np.frombuffer(bytes.fromhex(raw(matrix)),dtype=np.uint8))
        saved=recover(file,owner)
        check(raw(saved['gradient'])==raw(g) and saved['delta'].shape==g.shape==(1866,) and
              saved['slope'].item()<0,'Invalid retained direction')
        return saved['delta'],saved['shift'].item(),saved['slope'].item()
    def candidate(it,j,x,d,alpha,delta):
        folder=a.out/'1866_search'/('%04d'%it)
        owner=dict(direction=digest((folder/'direction.npz').read_bytes()),alpha=alpha,j=j,i=it,x=raw(x),d=raw(d))
        file=folder/('trial_%02d.npz'%j)
        if not file.is_file():
            nx,nd=ctrl.trial(x,d,alpha*delta)
            arrays(file,owner,x=nx,d=nd)
        val=recover(file,owner)
        check(val['x'].shape==x.shape and raw(val['d'])==raw(d),'Different fixed control candidate')
        return val['x'],val['d']
    return proposal,candidate


def correct(a,p,ctrl,make,current,co,guard,integration,physical,old,restricted):
    t,_,x,d,forces=current
    original_bind = """                if raw(x)==raw(x0) and order==5:
                    f,grad=original_row,original_g
                    rule.bind_signed(x,1000*f['shell_J'],grad,{k:f[k] for k in ('membrane_J','bending_J','shell_J')})
                elif raw(x)==raw(x0) and order in stored:
                    f,grad=stored[order]
                    rule.bind_signed(x,1000*f['shell_J'],grad,{k:f[k] for k in ('membrane_J','bending_J','shell_J')})
                else:radial(folder,ctrl,x,d,rule,origin)"""
    # The old 512-point material force is only evidence for the lower-space
    # owner. Every new G5/1024 and G3/1024 scalar source starts with radial.
    proposal,candidate = direction_storage(a,ctrl)
    solver = old.translated(physical.after,'same_four_positive_windows',[
        (original_bind,'                radial(folder,ctrl,x,d,rule,origin)'),
        ('    x,d=x0.copy(),d0.copy()','    x,d=choose(measure,x0,d0)'),
        ('            delta,shift=direction(hc,v[1],radius)\n            slope=float(delta@v[1])',
         '            delta,shift,slope=proposal(direction,it,x,d,hc,v[1],radius)'),
        ('                nx,nd=ctrl.trial(x,d,alpha*delta)',
         '                nx,nd=candidate(it,j,x,d,alpha,delta)')],
        choose=candidate_picker(a,ctrl,restricted),proposal=proposal,candidate=candidate,
        radial=uniform_operator(physical,module(COEFFICIENTS)),save=save)
    on_four = fresh_panels(physical,p['sites'],integration)
    with patch.object(physical.panels,'integrate',on_four):
        return solver(a,p,ctrl,make,x,d,t['final'],forces['shell_gradient'],t['origin'],co,guard,{})


def comparable(lower,higher):
    from contact_H040_strain_peak_material_windows_4f20805d import compare
    def difference(low,high,near_zero=False):
        return dict(compare(low,high,near_zero=near_zero),signed_1869_minus_1866=high-low)
    result={}
    for tag,data in (('g5t1024',lower['primary']),('g3t1024',lower['radial_comparison'])):
        for n in ('4','8'):
            a=data['orders'][n]['actual']
            b=higher['current_measured_sources'][tag][n]['actual']
            check(a['source_rule']==b['source_rule']==tag+'_rect'+n and
                  a['x_sha256']==lower['endpoint_x'] and a['d_sha256']==lower['endpoint_d']==b['d_sha256'] and
                  b['x_sha256']==higher['current_x_d'][0],
                  'Different configurations in the matched-rule comparison')
            measures={k:difference(a[k],b[k],k.endswith('_Nm')) for k in ('membrane_J','bending_J','shell_J','contact_J',
                'total_potential_J','upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm','amplitude_ratio')}
            measures['finger_N']=[difference(lo,hi) for lo,hi in zip(a['finger_N'],b['finger_N'],strict=True)]
            result[a['source_rule']]=dict(stationary=[data['orders'][n]['allowed'],True],
                projected_inf=[a['projected_inf'],b['projected_inf']],differences=measures)
    faces={}
    for grid,measurements in lower.get('faces',{}).items():
        faces[grid]={k:difference(v,higher['face_grids'][grid]['envelope'][k])
                     for k,v in measurements['envelope'].items() if k.endswith(('_strain','_MPa'))}
    return result,faces


def finish(a, ctrl, result, lower, restricted, higher):
    accepted=a.out/'accepted_material_field.npz'
    selection=json.loads((a.out/'H080_free50_two_actual_starting_fields.json').read_bytes())
    if accepted.is_file():
        with np.load(accepted,allow_pickle=False) as f:
            x,d=f['x'].copy(),f['d'].copy()
            history=json.loads(f['metadata'].item())
            check(history['history']==result['accepted_updates'] and history['plan']==a.plan_sha256 and
                  history['payload']==[raw(u) for u in (x,d,f['secant_s'],f['secant_y'])],
                  'Different final correction state')
    else:
        x=lower[2] if selection['selected']=='old_1866' else restricted
        d=lower[3]
        check(not result['accepted_updates'],'Missing final measured field')
    check(raw(x)==result['endpoint_x'] and raw(d)==result['endpoint_d'],'Different final field identity')
    differences,faces=comparable(result,higher)
    comparison=dict(definition='The 1866 and 1869 displacement spaces use a common set of four integration windows.',
        low_x=raw(x),high_x=higher['current_x_d'][0],fixed_d=raw(d),higher=HIGH,
        cold_choice=selection['selected'],accepted_steps=len(result['accepted_updates']),
        low_stationary=result['positive_source_stationarity'],low_endpoint=raw(x),
        scientific_quantities=differences,matched_surface_grids=faces,
        original_to_final_sampled_pose=continuity(ctrl,lower[2],x),
        final_to_restriction_sampled_pose=continuity(ctrl,x,restricted),
        final_contact=finger_measurement(ctrl.cp,x,d,ctrl,result['current']),
        reference_percent=2.,authorized_field_tolerance=ctrl.p.gtol,
        equilibrium_continuation_between_spaces_proved=False,
        all_four_low_sources_stationary=all(result['positive_source_stationarity'].values()))
    save(a.out/'H080_free50_displacement_comparison_on_the_same_four_sources.json',comparison)


def run(a):
    ref=[a.plan.resolve().relative_to(BASE).as_posix(),a.plan_sha256]
    request=doc(ref)
    check(request['schema']==SCHEMA and path(request['entry'])==HERE and
          request['lower']==HELD and request['higher']==HIGH and request['owner']==SIGNED_REQUEST and
          request['native']==BASIS_PLAN and (a.minutes,a.tile_rings,a.kernel_cache_mib)==(270.,4,0.),
          'Different displacement-space request')
    jobfile=a.plan.with_name(a.plan.stem+'_job.json')
    job=json.loads(jobfile.read_bytes())
    expected=dict(name=request['case'],script=HERE.name,args=['--plan','{task}/'+ref[0],
           '--plan-sha256',ref[1],'--cache','{cache}','--grid-dir','{grid}','--out','{out}',
           '--tile-rings','4','--minutes','270'])
    check(job==expected and os.environ['CASE']==job['name'] and
          (Path(os.environ['GITHUB_WORKSPACE'])/os.environ['TASK']).resolve()==BASE,
          'Different actual job and CLI')
    name=os.environ.get('REQUEST','extension_jobs_4f20805d.json')
    check(Path(name).name==name and name.endswith('.json'),'Different workflow request')
    tasks=json.loads((BASE/'parameters'/name).read_bytes())['jobs']
    check([task for task in tasks if task['name']==job['name']]==[job], 'Actual workflow did not request this field')
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.mkdir(parents=True,exist_ok=True)
    path(STORE)
    path(ACC)
    install(a,request['preserved'])
    high=doc(HIGH)
    higher=high_endpoint(a,high)
    access=module(BASIS)
    entry=module(SIGNED)
    physical=entry.physical
    frozen=entry.positive.producer.frozen
    old=frozen.original
    check(Path(physical.__file__).resolve()==path(POSITIVE) and
          Path(physical.panels.__file__).resolve()==path(PANELS) and
          Path(entry.positive.__file__).resolve()==path(HISTORY) and
          Path(frozen.__file__).resolve()==path(FROZEN) and
          Path(old.__file__).resolve()==path(PARENT) and entry.half is old.prior,
          'Different original window constructors')
    target=copy(a)
    target.request=path(SIGNED_REQUEST)
    target.request_sha=SIGNED_REQUEST[1]
    target.resume=target.resume_sha256=None
    completed={}
    class Measured(Exception):
        pass
    def handoff(folder,ctrl,build,x,d,f):
        check(f['source_rule']=='g5t512' and raw(x)==f['x_sha256'] and raw(d)==f['d_sha256'],
              'Different measured original source')
        return build
    def measure(legacy,plan,current,ctrl,rule,co,guard,base_contact,build):
        check(plan==doc(HELD) and legacy.plan_sha256==HELD[1], 'Different archived field')
        selection,sites=frame(a,high,higher,current,ctrl,rule,co,base_contact,old)
        restricted=higher[0][:1872].copy()
        result=correct(a,selection,ctrl,build,current,co,guard,sites,physical,old,restricted)
        finish(a,ctrl,result,current,restricted,high)
        completed.update(result)
        raise Measured()
    def at_parent(child):
        parent=copy(child)
        parent.out=a.grid_dir/'restored_lower_field'
        parent.grid_dir=a.grid_dir/HISTORY_GRID
        parent.plan=path(HELD)
        parent.plan_sha256=HELD[1]
        with patch.object(old,'independent',handoff),patch.object(old,'next_space',measure):
            return frozen.run(parent)
    with access.source_access(BASIS_PLAN,a.out),patch.object(entry.positive,'run',at_parent):
        try:
            entry.run(target)
        except Measured:
            pass
    check(completed.get('stage')=='actual positive rules at the retained material field',
          'Incomplete common-source comparison')
    return 0 if all(completed['positive_source_stationarity'].values()) else 2


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    parser.add_argument('--tile-rings',type=int,required=True)
    parser.add_argument('--minutes',type=float,required=True)
    parser.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=parser.parse_args()
    try:
        raise SystemExit(run(args))
    except Exception as error:
        save(args.out/'H080_free50_1866_source_stop.json',
             dict(type=type(error).__name__,message=str(error),traceback=traceback.format_exc()[-4000:]))
        raise
