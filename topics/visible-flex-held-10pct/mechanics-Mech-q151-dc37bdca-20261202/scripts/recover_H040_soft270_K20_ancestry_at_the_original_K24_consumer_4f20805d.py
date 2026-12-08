"""Recover the four K20 inputs consumed by the signed H040 K24 endpoint reader."""
import builtins
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

import contact_H040_soft_free270_continue_the_verified_git_cycle_field_and_material_search_4f20805d as native

BASE = native.BASE
REQUEST = ['parameters/recover_H040_soft270_K20_ancestry_at_the_original_K24_consumer_4f20805d.json',
           'd0f2da3edddf2285f618d7b2052aab150feb9c54e59d239b41772b996dd27120']
RECEIPT = 'H040_K20_ancestry_from_fixed_outputs_and_the_exact_K24_embedding.json'
SCHEMA = 'q151-h040-k20-ancestry-at-the-signed-k24-consumer-v1'
check = native.check


def registration():
    plan = native.signed(REQUEST)
    check(plan['schema'] == SCHEMA, 'Different signed K20 ancestry plan')
    for path, size, signature in plan['sources'].values():
        body = (BASE / path).read_bytes()
        check(len(body) == size and sha256(body).hexdigest() == signature,
              'Different signed K20 ancestry input '+path)
    return plan


def fixed_file(ref, item):
    relative, size, signature = item
    path = BASE / relative
    if path.is_file() and path.stat().st_size == size:
        body = path.read_bytes()
        if sha256(body).hexdigest() == signature:
            return json.loads(body)
    full = (BASE.relative_to(native.ROOT) / relative).as_posix()
    args = ['git', '-C', str(native.ROOT)]
    spec = ref + ':' + full
    result = subprocess.run([*args,'show',spec], capture_output=True)
    if result.returncode:
        subprocess.run([*args,'fetch','--no-tags','--filter=blob:none','origin',ref],
                       capture_output=True,check=True)
        result = subprocess.run([*args,'show',spec],capture_output=True,check=True)
    body = result.stdout
    check(len(body) == size and sha256(body).hexdigest() == signature,
          'Different immutable K20 output '+relative)
    return json.loads(body)


def same_source(value, ref):
    return Path(value.__code__.co_filename).resolve() == (BASE/ref[0]).resolve()


def ancestor(plan, q, folder, outer, k24, out, origin):
    # The caller has already verified its complete K24 frame, physical state
    # and 1235-component force from the K24 archive.
    import numpy as np
    docs = {key:fixed_file(plan['k20_commit'], row) for key,row in plan['member'].items()}
    run, pointer, summary, detail, spectral = (docs[k] for k in ('run','progress','summary','detail','spectrum'))
    archive_read = json.loads((BASE/plan['sources']['original_readback'][0]).read_bytes())
    src = archive_read['source']
    member = run['outputs']
    args = run['job']['args']
    check(q == json.loads((BASE/plan['sources']['k24_plan'][0]).read_bytes())['anchor'] and
          q['artifact_id'] == src['artifact_id'] == 15780487185 and
          (int(q['run']),q['job_id'],q['case'],q['source_sha'],q['zip_bytes'],q['zip_sha256']) ==
          (src['run'],src['job'],src['case'],src['source_sha'],src['zip_bytes'],src['zip_sha256']) and
          run['run_id'] == q['run'] and (run['case'],run['source_sha'],run['solver_step']) ==
          (q['case'],q['source_sha'],'success') and q['receipt_sha256'] == src['run_sha256'] ==
          plan['member']['run'][2], 'Different original K20 execution')
    check(args[args.index('--plan')+1] == '{task}/'+q['producer_plan'] and
          args[args.index('--plan-sha256')+1] == q['producer_plan_sha256'] == summary['plan_sha256'] ==
          archive_read['plan_sha256'] and
          native.signed([q['producer_plan'],q['producer_plan_sha256']])['anchor'] ==
          pointer['origin'] == summary['parent'] == detail['parent'] == archive_read['actual_parent'],
          'Different K20 registered K16 parent')
    for key in ('progress','summary','detail','spectrum'):
        path, size, signature = plan['member'][key]
        spec = member[Path(path).name]
        check((size,signature) == (spec['bytes'],spec['sha256']), 'Different original K20 '+key+' member')
    check(summary['stage']==detail['stage']=='complete' and summary['schema']==
          'q151-loaded-compliant-radial-Ritz-actual-source-v1' and
          q['summary_sha256']==archive_read['summary_sha256']==plan['member']['summary'][2] and
          q['detailed_sha256']==archive_read['detail_sha256']==summary['detailed_sha256']==plan['member']['detail'][2],
          'Different archived K20 completion')
    c = pointer['model_contract']
    observation = pointer['observed']
    check(c['producer_sha256']==summary['producer_sha256']==run['script_sha256']==q['producer_sha256'] and
          c==outer['c']['parent_contract'] and (c['K'],c['M'],c['h_mm'],c['theta_deg'],c['gap'],c['end'],
          c['source_rule'],c['contact_radial'],c['contact_angular'],c['penalty'],c['finger_stiffness'])==
          (20,8,.4,270.,'compliant','free','g5t512',96,3072,128.,1.) and
          c['source_parent_sha256']==summary['parent']['summary_sha256'] and
          observation==summary['final']==detail['final']==archive_read['physical_final'] and
          observation['proper_pose'] and observation['projected_inf']<=2.e-5 and observation['constraint_residual']<1.e-7,
          'Different historical K20 field, parameters or original stationarity')
    endpoint = q['endpoint']
    check(endpoint==summary['endpoint']==archive_read['endpoint'] and pointer['file']==summary['last_field']['file'] and
          member[endpoint]['sha256']==q['endpoint_sha256']==pointer['state_sha256']==summary['last_field']['state_sha256']==
          archive_read['endpoint_sha256'] and pointer['rule']==summary['last_field']['rule']=='g5t512',
          'Different K20 checkpoint registration')
    for key in ('x','d'):
        field = key+'_sha256'
        check(member[endpoint]['npy_raw_payload_sha256'][key+'.npy'] ==
              q[field] == observation[field] == pointer[field] == summary['terminal_arrays'][field],
              'Different originally registered K20 '+key+' payload')
    head = summary['spectrum_head']
    spectrum = spectral['spectrum']
    values = spectrum['sorted_eigenvalues']
    check(head==detail['spectrum_head']==archive_read['actual_spectrum_head']==q['declared_spectrum']==outer['s']['old_spectrum'] and
          head['dimension']==len(values)==1031 and all(spectrum[key]==value for key,value in head.items()) and
          np.isfinite(values).all() and np.all(np.diff(values)>=0) and values[0]==head['active_side_lowest'] and
          summary['spectrum_sha256']==q['spectrum_sha256']==plan['member']['spectrum'][2] ==
          archive_read['full_spectrum_member_checked']['sha256'] and
          k24.stability(head,summary.get('spectrum_switch_refinement'))==q['effective_classification'],
          'Different complete measured K20 spectrum')

    # Original coordinate_indices() and nested_tangent() retain all 1029 old
    # allowed columns in K24. The last 15 physical rows are the F15 block.
    W = outer['frame']['W']
    radial = np.arange(17*24*3).reshape(17,24,3)
    kept = np.r_[radial[:,:20,:].ravel(),np.arange(17*24*3,1239)]
    added = radial[:,20:,:].ravel()
    inclusion = outer['s']['inclusion']
    check(W.shape==(1239,1233) and k24.raw(W)==outer['c']['W_sha256']==inclusion['fine_W_sha256'] and
          inclusion['old_columns_retained_exact'] is True and
          (inclusion['old_coordinates'],inclusion['old_allowed'],inclusion['fine_coordinates'],
           inclusion['fine_allowed'],inclusion['added'])==(1035,1029,1239,1233,204) and not np.any(W[added,:1029]),
          'Different original K20 to K24 coordinate inclusion')
    Wold = np.ascontiguousarray(W[kept,:1029])
    whash = k24.raw(Wold)
    check(whash==inclusion['old_W_sha256']==c['W_sha256']==summary['terminal_arrays']['W_sha256']==
          summary['target_frame_identity']['W_sha256']==detail['target_frame_identity']['W_sha256']==
          'a20737649f9ad7f27ce409e1fc35d3bfcd32eabf3a91540448d85bfc4282d1cd',
          'Recovered original K20 basis differs from the signed K20 field')

    # The finer K16 used a different contact quadrature at unchanged Ritz order.
    # old_model() originally ran inside the coarser K16 endpoint reader.
    fine = c['parent_contract']
    coarse = fine['parent_contract']
    check(fine['axis']=='finger-pad quadrature' and
          (fine['K'],fine['M'],fine['contact_radial'],fine['contact_angular'],fine['penalty'])==(16,8,96,3072,128.) and
          fine['W_sha256']==coarse['W_sha256']==summary['inclusion']['old_W_sha256'] and
          fine['A_sha256']==coarse['A_sha256'] and
          coarse['K']==16 and coarse['M']==8 and (coarse['contact_radial'],coarse['contact_angular'],coarse['penalty'])==
          (48,1536,128.), 'Different original finer-pad transition')
    physical = sys.modules[Path(plan['sources']['physical_history'][0]).stem]
    finepad = sys.modules[native.TARGET]
    check(same_source(physical.old_model, plan['sources']['physical_history']) and
          Path(finepad.__file__).resolve()==(BASE/native.LOADER[0]).resolve(), 'Different native history reader')
    physics = physical.old_model(coarse,'registered-radial-peak',270.,(48,1536,128.))
    original = native.signed(native.NATIVE_PLAN)['original']
    check(physics['native']==original==origin['native_source'], 'Different K20 native archive registration')
    manifest, pack = finepad.archive(original, folder)
    with pack as z:
        cycle = json.loads(finepad.member(z,manifest,'cycle.json'))
    row, par = cycle['states'][q['index']], cycle['parameters']
    check(q['index']==54 and row['direction']==q['direction']=='increasing' and q['theta_deg']==270. and
          abs(q['theta_deg']-row['theta_deg'])<=4*np.spacing(max(1.,abs(q['theta_deg']))) and
          physics['model']==cycle['model_source_sha256'] and
          (par['K'],par['M'],par['h'],par['gap'],par['end'])==(12,8,.4,'compliant','free'),
          'Different measured H040 native state or physical model')
    physics['parameters'] = par
    receipt = dict(schema=SCHEMA,source_plan=REQUEST,parent_request=origin['request'],
                   k20_execution=src,k20_git_commit=plan['k20_commit'],verified_original_members=plan['member'],
                   signed_endpoint=dict(member=endpoint,bytes=member[endpoint]['bytes'],sha256=q['endpoint_sha256'],
                                        x=q['x_sha256'],d=q['d_sha256'],endpoint_arrays_loaded=False),
                   passed_k24_ancestry=dict(parent_contract_sha256=sha256(native.canonical(c)).hexdigest(),
                         spectrum_dimension=len(values),K20_W=whash,K24_W=k24.raw(W),embedded_shape=list(Wold.shape),
                         physics_sha256=sha256(native.canonical(physics)).hexdigest()),
                   native_cycle_member=native.CYCLE_RECEIPT,returned=['contract','original_spectrum','frame.W','physics'],
                   old_k20_zip_recovered=False, old_k20_full_projected_force_recomputed=False,
                   new_material_integrals_for_input=0,new_equilibria_for_input=0)
    native.save(out/RECEIPT,receipt)
    return dict(contract=c,original_spectrum=head,frame={'W':Wold},physics=physics)


@contextmanager
def at_k24_consumer(out, origin):
    plan = registration()
    target = Path(plan['sources']['consumer'][0]).stem
    old_id = 15780487185
    previous_import = builtins.__import__
    installed = []

    def install(module):
        if installed:
            check(module is installed[0][0], 'Different K24 consumer module')
            return
        check(same_source(module.measured_K24,plan['sources']['consumer']) and
              same_source(module.measured_K20,plan['sources']['old_loader']), 'Different K24 ancestry lookup')
        original = module.measured_K20
        scope = module.measured_K24.__code__

        def linked(q,folder):
            if q.get('artifact_id')!=old_id:
                return original(q,folder)
            caller = sys._getframe(1)
            check(caller.f_code is scope and caller.f_globals is module.__dict__,
                  'K20 ancestry must be read by the signed, fully loaded K24 endpoint')
            return ancestor(plan,q,folder,caller.f_locals,module,out,origin)

        installed.append((module,original,linked))
        module.measured_K20 = linked

    def import_at_original_time(name, globals=None, locals=None, fromlist=(), level=0):
        value = previous_import(name,globals,locals,fromlist,level)
        if level==0 and name==target:
            install(sys.modules[target])
        return value

    try:
        with patch.object(builtins,'__import__',import_at_original_time):
            if target in sys.modules:
                install(sys.modules[target])
            yield
    finally:
        if installed:
            module, previous, selected = installed[0]
            check(module.measured_K20 is selected, 'K24 ancestry lookup changed during restoration')
            module.measured_K20 = previous
