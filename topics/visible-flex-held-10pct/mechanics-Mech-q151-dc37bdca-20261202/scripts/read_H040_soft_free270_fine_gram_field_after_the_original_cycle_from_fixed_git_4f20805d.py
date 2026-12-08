"""Read the actual H040 wrapper archive and its signed native cycle and fine-Gram sources."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import contact_H040_soft_free270_fine_gram_with_the_original_cycle_from_fixed_git_4f20805d as transport
import read_held_surface_curvature_field_and_saved_fine_gram_search_4f20805d as original_reader

producer = original_reader.producer
files, h4, h8 = original_reader.files, original_reader.h4, original_reader.h8
check, compare, OUT = original_reader.check, original_reader.compare, original_reader.OUT
HERE = Path(__file__).resolve()
BASE = files.BASE
LEGACY = [str(Path(original_reader.__file__).resolve().relative_to(BASE)),
          '7ce77b5be3b3f9f6f3b43a211ac1c1cf7620edb4b238df098eb2c25bd92ba832']
SCHEMA = 'q151-read-h040-fine-gram-and-signed-git-cycle-v1'


def archive_binding(entry, request, job_ref, execution, arc):
    check(entry == [str(transport.HERE.relative_to(BASE)), producer.digest(transport.HERE)] and
          arc and [arc[k] for k in ('run_id','job_id','source_commit')] == execution,
          'Different actual wrapper entry or execution')
    registration = transport.expected_origin(request)
    job = producer.signed(job_ref)
    args = ['--plan', '{task}/'+request[0], '--plan-sha256', request[1], '--cache', '{cache}',
            '--grid-dir', '{grid}', '--out', '{out}', *registration['forwarded_numeric_args']]
    check(registration['entry'] == entry and job['script'] == Path(entry[0]).name and job['args'] == args and
          arc['archive_name'] == 'q151-extension-'+str(arc['run_id'])+'-1-'+job['name'],
          'Different wrapper request, job contract or archive name')
    return registration, job


def actual_producer(q):
    check(q['schema'] == SCHEMA and q['entry'] == [str(HERE.relative_to(BASE)), producer.digest(HERE)] and
          q['legacy_reader'] == LEGACY and producer.digest(Path(original_reader.__file__)) == LEGACY[1],
          'Different signed archive reader')
    arc = q['archive']
    reg, job = archive_binding(q['producer'], q['physical_request'], q['physical_job'], q['expected_execution'], arc)
    inner = producer.signed(reg['inner_request'])
    check(reg['inner_worker'] == [str(Path(producer.__file__).resolve().relative_to(BASE)),
          producer.digest(Path(producer.__file__))] and reg['inner_origin'] == producer.origin(inner) and
          inner['primary'] == inner['uniform_rule'] == 'g5t4096', 'Different original fine-Gram producer')
    for path, signature in [*q['readers'], inner['original_entry']]:
        check(producer.digest(BASE/path) == signature, 'Different registered reader or native source '+path)
    check(q['readers'] == [[str(Path(m.__file__).resolve().relative_to(BASE)), producer.digest(Path(m.__file__))]
                           for m in (h4, h8)], 'Different loaded original physical readers')
    return reg, inner, job, arc


def saved_identity(name, value):
    data = transport.canonical(value) + b'\n'
    return [name, len(data), sha256(data).hexdigest()]


def verify_evidence(evidence, reg, arc):
    mark, source = evidence['origin'], evidence['origin_source']
    if mark is None:
        check(source is None and evidence['cycle'] is None and evidence['cycle_source'] is None,
              'Cycle or origin identity without an outer origin')
        return False
    check(mark == dict(registration=reg, execution=dict(run_id=str(arc['run_id']),
          source_commit=arc['source_commit'], attempt='1')) and
          source == saved_identity(transport.ORIGIN, mark), 'Different signed outer origin')
    item, cycle_ref = evidence['cycle'], evidence['cycle_source']
    if item is None:
        check(cycle_ref is None, 'Unmatched cycle reference')
        return False
    native = reg['native_source']
    path = BASE/native['receipt_path']
    data = path.read_bytes()
    check(sha256(data).hexdigest() == native['receipt_sha256'], 'Different original native run receipt')
    info = json.loads(data)
    check([info[k] for k in ('run_id','case','source_sha','solver_step')] ==
          [str(native['run']), native['case'], native['source_sha'], 'success'], 'Different original native execution')
    spec = info['outputs']['cycle.json']
    count = item['member_read_count']
    how = item['read_from']
    check(type(count) is int and count >= 0 and how in ('working_tree_matching_the_fixed_git_blob','git_show_fixed_commit') and
          spec['bytes'] == reg['cycle_git']['bytes'], 'Different original cycle or read count')
    expected = dict(schema='q151-H040-exact-original-cycle-from-git-v1',
        registration_sha256=sha256(transport.canonical(reg)).hexdigest(), native_source=native,
        original_manifest=dict(path=native['receipt_path'], bytes=len(data), sha256=native['receipt_sha256']),
        original_output_spec=spec, immutable_member=dict(reg['cycle_git'],sha256=spec['sha256']),
        read_from=how, delivered_members=['cycle.json'] if count else [], member_read_count=count,
        old_zip_recovered=False, old_zip_hash_verified=False, new_integrations_in_transport=0, new_equilibria_in_transport=0)
    check(item == expected and cycle_ref == saved_identity(transport.CYCLE_RECEIPT, item),
          'Different measured Git cycle transport or its member bytes')
    return count > 0


def outer_evidence(book, reg, arc):
    origin, origin_ref = book.doc(transport.ORIGIN) if transport.ORIGIN in book.names else (None, None)
    cycle, cycle_ref = book.doc(transport.CYCLE_RECEIPT) if transport.CYCLE_RECEIPT in book.names else (None, None)
    evidence = dict(origin=origin, origin_source=origin_ref, cycle=cycle, cycle_source=cycle_ref)
    delivered = verify_evidence(evidence, reg, arc)
    return evidence, delivered


def validate_outer_producer(receipt):
    """Verify truthful outer job and inner request identities from a completed readback."""
    record, arc = receipt['fine_gram_producer'], receipt['archive']
    reg, _ = archive_binding(record['entry'], record['physical_request'], record['physical_job'], record['execution'], arc)
    check(receipt['restorable'] is True and record['original_source_members_verified'] is True and
          record['inner_request'] == reg['inner_request'] and record['inner_worker'] == reg['inner_worker'] and
          receipt['fine_gram_origin'] == reg['inner_origin'] and verify_evidence(receipt['outer_source'], reg, arc),
          'Different measured wrapper history or original fine-Gram source')
    return producer.signed(reg['inner_request'])


def read(a):
    q=producer.signed([str(a.plan),a.plan_sha256])
    outer,p,job,arc=actual_producer(q)
    before=producer.signed(p['continued_receipt'] if p.get('continued_archive') else p['actual_field'])
    marker=producer.origin(p);positive=p['primary']=='g5t512_rect8'
    original=producer.signed(p['original_plan']);registered=producer.signed(p['registered_frame_and_work'])
    physical=dict(original_entry=p['original_entry'],original_plan=p['original_plan'],reader_case=q['reader_case'],archive=arc)
    inherited=p.get('continued_archive') or p['archive']
    check(before['archive']==inherited,'Different predecessor measurement')
    a.grid_dir.mkdir(parents=True,exist_ok=True);a.out.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        file=Path(tmp)/'physical.zip'
        files.archive_download(arc,file)
        check(file.stat().st_size==arc['archive_bytes'] and producer.digest(file)==arc['archive_sha256'],'Different original archive')
        with ZipFile(file) as z:
            names=z.namelist()
            check(len(names)==len(set(names)),'Duplicate member in physical archive')
            b=files.Members(z)
            reason=b.doc('fine_gram_material_search_stop.json')[0] if 'fine_gram_material_search_stop.json' in b.names else None
            status=dict(archive=arc,original_stop=reason,fine_gram_origin=None,restorable=False)
            evidence,verified=outer_evidence(b,outer,arc)
            status['outer_source']=evidence
            if producer.MARKER in b.names:
                who,inner_ref=b.doc(producer.MARKER)
                check(who==marker,'Different proposal algorithm or original source')
                status.update(fine_gram_origin=who,fine_gram_origin_source=inner_ref)
            if not verified or status['fine_gram_origin'] is None:
                if 'fine_gram_direction_not_required.json' in b.names:
                    status['original_decision']=b.doc('fine_gram_direction_not_required.json')[0]
                files.save(a.out/OUT,status)
                return
            group=Path('new_material_work')/p['uniform_rule']
            required={n:ref for n,ref in registered['members'].items() if group in Path(n).parents or
                      Path('new_natural_frame') in Path(n).parents}
            check(len(required)==9,'Different original frozen frame')
            if not all(n in b.names for n in required) or (h8.REPORT if positive else h4.REPORT) not in b.names:
                status['available_frame_members']={n:b.read(n)[1] for n in required if n in b.names}
                files.save(a.out/OUT,status)
                return
            for name,ref in required.items():
                check(b.read(name)[1][1:]==[ref['bytes'],ref['sha256']],'Different source matrix '+name)
            native_report,_=b.doc(h8.REPORT if positive else h4.REPORT)
            if not native_report.get('initial') and 'accepted_material_field.npz' not in b.names:
                status['reported_stage']=native_report.get('stage')
                status['original_report']=b.read(h8.REPORT if positive else h4.REPORT)[1]
                files.save(a.out/OUT,status)
                return
            if positive:
                # The field, projected forces, original embedded rectangles, trial and material schemas
                # are still those of the original 654-coordinate physical solver.
                h8.read(a,b,physical,original,registered,job)
                raw=a.out/h8.OUT
                r=json.loads(raw.read_bytes());raw.unlink()
            else:
                r=h4.read(b,physical,original)
                reg={k:r[k] for k in ('entry','plan','endpoint','archive','members')}
                name='restore_2453_measured_field_and_material_sources.json'
                files.save(a.out/name,reg)
                del r['members']
                r['restore_receipt']=dict(file=name,sha256=files.digest(files.encoded(reg)))
            rec=r.get('restore_registration' if positive else 'restore_receipt')
            check(r['archive']==arc,'Different measured space or producer archive')
            status['restorable']=bool(r.get('current_point') and rec and p['primary'] in r['current_sources'])
            if status['restorable']:
                status['compared_to_previous']=compare(before,r,positive,b)
            status['fine_gram_producer']=dict(physical_request=q['physical_request'],physical_job=q['physical_job'],
                execution=q['expected_execution'],entry=q['producer'],inner_worker=outer['inner_worker'],
                inner_request=outer['inner_request'],original_source_members_verified=True)
            if 'fine_natural_gram_direction_model.json' in b.names:
                model,ref=b.doc('fine_natural_gram_direction_model.json')
                check(model['physical_frame']==p['frame'] and model['operator']==p['operator'] and
                      model['original_plan']==p['original_plan'][1] and model['source_archive']==inherited['archive_id'],
                      'Different direction-model geometry or immediate material source')
                status['actual_direction_model']=dict(document=ref,initial_shell=model['shell_direction_model'],
                                                 original_projected_H0=model['original_projected_H0'])
            files.save(a.out/OUT,dict(r,**{k:v for k,v in status.items() if k!='original_stop'},fine_gram_stop=reason))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        cli.add_argument('--'+name,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True)
    read(cli.parse_args())
