"""Continue the H040 material search with the exact K20 ancestry consumed by K24."""
import argparse
import builtins
from contextlib import contextmanager
import importlib
import json
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch
import sys
import traceback

import contact_H040_soft_free270_measured_model_quality_on_new_fine_gram_directions_4f20805d as quality
import recover_H040_soft270_K20_ancestry_at_the_original_K24_consumer_4f20805d as ancestry

HERE = Path(__file__).resolve()
BASE = quality.BASE
SCHEMA = 'q151-H040-free270-fine-gram-k20-ancestry-and-model-quality-v1'
QUALITY = ["scripts/contact_H040_soft_free270_measured_model_quality_on_new_fine_gram_directions_4f20805d.py","5514944af29cbfeee68116d718f2c0fc29559f205f5ede9372984f48ba6ab7a9"]
ANCESTRY = ["scripts/recover_H040_soft270_K20_ancestry_at_the_original_K24_consumer_4f20805d.py","964ebba0253ed84de73b300b9130a09fc19fc9bb91c5194e6fcdf2a040492f66"]
ENGINE, ORIGIN, CYCLE_RECEIPT, FIRST_READER = quality.ENGINE, quality.ORIGIN, quality.CYCLE_RECEIPT, quality.FIRST_READER
canonical, signed, digest, check = quality.canonical, quality.signed, quality.digest, quality.check


DELIVERY = 'q151-h040-original-archive-delivery-at-registered-consumer-v1'
MATERIALIZER_PATH = 'scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py'
MATERIALIZER_SHA = 'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0'
ARCHIVE_FUNCTIONS = {"contact_soft_K24_signed_fine_grid_4f20805d":[["scripts/contact_soft_K24_signed_fine_grid_4f20805d.py","255944b788983e8d6c94278109301026895e095a2ed7dd55487190b7c52d4865"],["scripts/contact_source_path_inputs_4f20805d.py","04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7"]],"contact_soft_K24_M12_H040_signed_fine_grid_4f20805d":[["scripts/contact_soft_K24_M12_H040_signed_fine_grid_4f20805d.py","efbf0a63450c37195649f58cace9558b5b1f2bc83406e70f9686531bd7dc5ded"],["scripts/contact_source_path_inputs_4f20805d.py","04032c60877504d2e6661f46707563b93b7eaae929a7fc927cbc115ddfcfe3e7"]],"contact_H040_actual_angular_budget_phase_input_4f20805d":[["scripts/contact_H040_actual_angular_budget_phase_input_4f20805d.py","e941163e351c5ea01230b631981dc6714984d583cd6bfaddc044a5f1dc365429"],["scripts/contact_thin_compliant_history_K12_signed_4f20805d.py","f82cf417ae39dccaf3158b5480c3bb3c20b86eeef052ea4acbf086470531470e"]]}


def original_target(record, folder):
    # Both signed readers put the complete ZIP beside the other source inputs.
    return Path(folder)/(str(record['artifact_id'])+'.zip')


def write_delivery(path, value):
    data = canonical(value)+b'\n'
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp = path.with_suffix('.tmp')
    tmp.write_bytes(data)
    tmp.replace(path)


ORIGINAL_ARCHIVES = [{"archive_id":15787883570,"archive_bytes":19710079,"archive_sha256":"deba8c9c2390010407751fcdad010114d864e7b4f11456a9e672a3cf43aa2023","run_id":47232027285,"source_commit":"1eea012cad2887c94491c3ef9238157d538f0ccb","archive_name":"q151-extension-47232027285-1-contact-H040-soft-270-K20-to-K24-on-fine-pads"},{"archive_id":15804165732,"archive_bytes":41465820,"archive_sha256":"ae8b49253706a6bc94519a6e63d703eea196ecf0d37a01584bfd762d8464e2e6","run_id":47250893159,"source_commit":"cfa29ff7ca451e3af62d97c6607312dbb7a6b51a","archive_name":"q151-extension-47250893159-1-contact-H040-soft-out270-K24-M8-to-M12-on-fine-pads"},{"archive_id":15821174461,"archive_bytes":70929200,"archive_sha256":"d055a50e3904915ed0611d5d33403704a4790e9c4eb5ce2a5111ba5a5d002fd7","run_id":47261821872,"source_commit":"424e85e6bb714c12861dae4b117ec92898f8f8f2","archive_name":"q151-extension-47261821872-1-contact-H040-soft-out270-K24-M12-to-M16-same-fine-pads"}]
M12_READER = 'contact_soft_K24_M12_H040_signed_fine_grid_4f20805d'
M16_READER = 'contact_H040_actual_angular_budget_phase_input_4f20805d'


def delivery_name(artifact_id):
    return 'H040_original_radial_and_angular_archive_'+str(artifact_id)+'.json'


def spec_for(record):
    return dict(archive_id=record['artifact_id'],archive_bytes=record['zip_bytes'],
                archive_sha256=record['zip_sha256'],run_id=int(record['run']),
                source_commit=record['source_sha'],
                archive_name='q151-extension-'+str(record['run'])+'-1-'+record['case'])


@contextmanager
def original_parent_archives(a, reg):
    source = reg['parent_archive_materializer']
    tool = importlib.import_module(Path(source['entry'][0]).stem)
    check(Path(tool.__file__).resolve()==(BASE/source['entry'][0]).resolve() and
          digest(Path(tool.__file__))==source['entry'][1], 'Different signed original-ZIP materializer')
    original_import = builtins.__import__
    k24 = Path(ancestry.registration()['sources']['consumer'][0]).stem
    targets = {k24:('archive',ORIGINAL_ARCHIVES[0]),M12_READER:('archive',ORIGINAL_ARCHIVES[1]),
               M16_READER:('branch_archive',ORIGINAL_ARCHIVES[2])}
    active = {}
    traces = {}

    def install(name,mod):
        if name in active:
            check(active[name][0] is mod,'Changed registered archive consumer module')
            return
        operation, expected = targets[name]
        old = getattr(mod,operation)
        consumer, reader = ARCHIVE_FUNCTIONS[name]
        check(Path(mod.__file__).resolve()==(BASE/consumer[0]).resolve() and digest(BASE/consumer[0])==consumer[1] and
              Path(old.__code__.co_filename).resolve()==(BASE/reader[0]).resolve() and
              digest(BASE/reader[0])==reader[1] and old.__name__==operation,
              'Different original archive reader or consumer')
        def exact(record,folder):
            if record.get('artifact_id')!=expected['archive_id']:
                return old(record,folder)
            check(spec_for(record)==expected,'Changed registered original archive request')
            target = original_target(record,folder)
            grid = Path(a.grid_dir).resolve()
            check(target.resolve().is_relative_to(grid),'Original archive lookup is outside the active grid')
            delivered = tool.materialize(source['plan'],expected,target,grid/'source_archive_materializer')
            identity = expected['archive_id']
            check(delivered['original']==expected and delivered['original_zip_bytes_verified'] is True and
                  [delivered['target']['bytes'],delivered['target']['sha256']]==
                  [expected['archive_bytes'],expected['archive_sha256']],
                  'Different materialized original archive')
            how = traces.setdefault(identity,dict(schema=DELIVERY,request=reg['request'],original=expected,
                                    materializer=source,consumer=consumer,archive_reader=reader,
                                    grid_target=target.resolve().relative_to(grid).as_posix(),
                                    first_delivery=delivered,successful_original_opens=0))
            path = a.out/delivery_name(identity)
            write_delivery(path,how)
            result = old(record,folder)
            how['successful_original_opens']+=1
            write_delivery(path,how)
            return result
        active[name]=(mod,operation,old,exact)
        setattr(mod,operation,exact)

    def load_at_original_time(name,globals=None,locals=None,fromlist=(),level=0):
        result = original_import(name,globals,locals,fromlist,level)
        if level==0 and name in targets:
            install(name,sys.modules[name])
        return result

    try:
        with patch.object(builtins,'__import__',load_at_original_time):
            for name in targets:
                if name in sys.modules:
                    install(name,sys.modules[name])
            yield
    finally:
        for module,operation,previous,override in reversed(list(active.values())):
            check(getattr(module,operation) is override, 'Changed original archive callback during source assembly')
            setattr(module,operation,previous)


def self_ref():
    return [str(HERE.relative_to(BASE)),digest(HERE)]


def expected_origin(outer_ref):
    q = signed(outer_ref)
    check(q['quality_method']==QUALITY and q['ancestry_method']==ANCESTRY and
          q['ancestry_plan']==ancestry.REQUEST and digest(BASE/ANCESTRY[0])==ANCESTRY[1] and
          digest(BASE/QUALITY[0])==QUALITY[1], 'Different K20 link or new-direction method')
    # Keep the original 2453 search, source signatures, new-direction policy
    # and registered numerical options. This outer entry owns its actual run.
    materializer = q['parent_archive_materializer']
    check(materializer is not None and materializer['entry']==[MATERIALIZER_PATH,MATERIALIZER_SHA] and
          digest(BASE/MATERIALIZER_PATH)==MATERIALIZER_SHA and signed(materializer['plan']),
          'Unbound original-archive materialization input')
    original = quality.in_scope(quality.expected_origin,self_ref=self_ref,SCHEMA=SCHEMA)(outer_ref)
    return dict(original,parent_archive_materializer=materializer,k20_ancestry=dict(method=ANCESTRY,plan=ancestry.REQUEST,
                receipt=ancestry.RECEIPT),quality_method=QUALITY)


def source_implementation(entry):
    if entry==self_ref():
        return sys.modules[__name__]
    return quality.source_implementation(entry)


def verify_link(value, ref, registration):
    check(isinstance(value,dict) and isinstance(ref,list), 'Original K20 ancestry evidence is absent')
    data = canonical(value)+b'\n'
    cfg = signed(ancestry.REQUEST)
    raw = signed([cfg['sources']['original_readback'][0],cfg['sources']['original_readback'][2]])
    source = raw['source']
    frozen = cfg['member']
    check(ref==[ancestry.RECEIPT,len(data),sha256(data).hexdigest()] and
          value['schema']==ancestry.SCHEMA and value['source_plan']==ancestry.REQUEST and
          value['parent_request']==registration['request'] and value['k20_execution']==source and
          value['k20_git_commit']==cfg['k20_commit'] and value['verified_original_members']==frozen and
          value['native_cycle_member']==CYCLE_RECEIPT and value['returned']==['contract','original_spectrum','frame.W','physics'] and
          value['old_k20_zip_recovered'] is False and value['old_k20_full_projected_force_recomputed'] is False and
          value['new_material_integrals_for_input']==value['new_equilibria_for_input']==0,
          'Different saved K20 ancestry or native-cycle ownership')
    endpoint = value['signed_endpoint']
    p = raw['physical_final']
    check(endpoint['member']==raw['endpoint'] and endpoint['sha256']==raw['endpoint_sha256'] and
          endpoint['x']==p['x_sha256'] and endpoint['d']==p['d_sha256'] and
          endpoint['endpoint_arrays_loaded'] is False and endpoint['bytes']==
          ancestry.fixed_file(cfg['k20_commit'],cfg['member']['run'])['outputs'][endpoint['member']]['bytes'],
          'Different originally measured K20 endpoint')
    link = value['passed_k24_ancestry']
    summary = ancestry.fixed_file(cfg['k20_commit'],cfg['member']['summary'])
    saved = ancestry.fixed_file(cfg['k20_commit'],cfg['member']['progress'])
    check(link['spectrum_dimension']==raw['actual_spectrum_head']['dimension']==1031 and
          link['K20_W']==summary['target_frame_identity']['W_sha256']==saved['model_contract']['W_sha256'] and
          link['parent_contract_sha256']==sha256(canonical(saved['model_contract'])).hexdigest() and
          link['embedded_shape']==[1035,1029] and
          all(len(link[k])==64 for k in ('K24_W','physics_sha256','parent_contract_sha256')),
          'Different inherited K20 basis or spectrum')


def verify_delivery(item, ref, registration, original):
    data = canonical(item)+b'\n'
    name = delivery_name(original['archive_id'])
    check(ref==[name,len(data),sha256(data).hexdigest()] and item['schema']==DELIVERY and
          item['request']==registration['request'] and item['original']==original and
          item['materializer']==registration['parent_archive_materializer'],
          'Different original archive delivery proof')
    index = ORIGINAL_ARCHIVES.index(original)
    stem = (Path(signed(ancestry.REQUEST)['sources']['consumer'][0]).stem if index==0 else
            M12_READER if index==1 else M16_READER)
    unit, reader = ARCHIVE_FUNCTIONS[stem]
    check(item['consumer']==unit and item['archive_reader']==reader and
          type(item['successful_original_opens']) is int and item['successful_original_opens']>=0,
          'Different consuming method or original archive open count')
    delivered = item['first_delivery']
    check(delivered['original']==original and delivered['original_zip_bytes_verified'] is True and
          Path(delivered['target']['file']).name==str(original['archive_id'])+'.zip' and
          Path(item['grid_target']).name==str(original['archive_id'])+'.zip' and
          [delivered['target']['bytes'],delivered['target']['sha256']]==
          [original['archive_bytes'],original['archive_sha256']] and
          delivered['original_archive_downloaded'] is False, 'Different delivered original ZIP identity')
    if delivered['delivery']=='verified_existing_original_zip':
        check(delivered['actual_container_verified'] is False and delivered['chunks']==[] and
              all(delivered[k] is None for k in ('backup','backup_receipt','selected_original_record')),
              'Existing archive receipt claimed backup reconstruction')
    else:
        rows = signed(registration['parent_archive_materializer']['plan'])['bindings']
        match = [row for row in rows if row['original']==original]
        check(len(match)==1 and delivered['backup']==match[0]['backup'] and
              delivered['backup_receipt']==match[0]['receipt'] and
              type(delivered['selected_original_record']) is int and delivered['selected_original_record']>=0,
              'Different signed backup source or published preservation receipt')
        check(delivered['delivery']=='reconstructed_from_signed_backup_chunks' and
              delivered['actual_container_verified'] is True and delivered['backup'] and delivered['backup_receipt'] and
              delivered['selected_original_record'] is not None and delivered['chunks'],
              'Missing signed backup reconstruction receipt')
    return item['successful_original_opens']>0


def verified_source_request(receipt, previous_ref=None):
    body = quality.in_scope(quality.transport.verified_source_request,
                            source_implementation=source_implementation)(receipt)
    record = receipt['fine_gram_producer']
    if record['entry']==self_ref():
        reg = expected_origin(record['physical_request'])
        source = receipt['outer_source']
        verify_link(source['k20_ancestry'],source['k20_ancestry_source'],reg)
        check(previous_ref is not None and signed(previous_ref)==receipt,
              'Bind the actual prior readback before opening its three source attachments')
        folder = (BASE/previous_ref[0]).resolve().parent
        for original in ORIGINAL_ARCHIVES:
            saved = source['original_archive_deliveries'][str(original['archive_id'])]
            name, size, signature = saved['source']
            check(name==delivery_name(original['archive_id']), 'Different source attachment path')
            attachment = (folder/name).read_bytes()
            check(len(attachment)==size and sha256(attachment).hexdigest()==signature,
                  'Different published prior archive-source attachment')
            check(verify_delivery(json.loads(attachment),saved['source'],reg,original),
                  'Prior solve did not reopen the complete registered parent archive')
    return body


def constructor(core, previous_ref):
    def from_previous(receipt):
        return verified_source_request(receipt,previous_ref)
    return quality.in_scope(quality.transport.continuation_constructor(core),verified_source_request=from_previous)


def run(a):
    ref = [str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    owner = expected_origin(ref)
    previous_ref = signed(owner['inner_request'])['continued_receipt']
    def for_actual_previous(core):
        return constructor(core,previous_ref)
    runner = quality.in_scope(quality.run,expected_origin=expected_origin,constructor=for_actual_previous)
    with original_parent_archives(a,owner), ancestry.at_k24_consumer(a.out,owner):
        return runner(a)


if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan','cache','grid-dir','out'):
        cli.add_argument('--'+key,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    cli.add_argument('--kernel-cache-mib',type=float,default=0.)
    args=cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True,exist_ok=True)
        quality.transport.save(args.out/'fine_gram_material_search_stop.json',
               dict(type=type(exc).__name__,error=str(exc),trace=traceback.format_exc()[-6000:],
                    outer_entry=self_ref()[0],outer_entry_sha256=self_ref()[1]))
        raise
