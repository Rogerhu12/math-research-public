"""Continue the actual 0.4 mm compliant synchronous field by one five-degree step to 120 degrees."""
import argparse
import inspect
import json
from pathlib import Path
from zipfile import ZipFile
from unittest.mock import patch

import contact_H040_soft_sync_and_H060_soft_free_to_their_measured_peak_windows_4f20805d as parent
import read_ten_actual_grip_prefixes_from_registered_fields_4f20805d as held

HERE=Path(__file__).resolve()
archive=parent.archived
check=parent.check


def run(a):
    req=held.signed([str(a.resume),a.resume_sha256])
    entry=archive.BASE/req['producer_entry'][0]
    check(a.through_index==144 and a.registration_sha256==req['source_registration_sha256']
          and entry.resolve()==Path(parent.__file__).resolve() and
          req['producer_entry'][1]==archive.digest(entry.read_bytes())=='cc0c123eaef7cd131634bed0d3569c24991d08864e96a9943824793b0c279e85'
          and req['single_control_index']==24 and req['physical_model']['fixture']=='compliant-sync'
          and (req['physical_model']['h_mm'],req['allowed_shell'],req['spring_coordinates'])==(.4,632,2),
          'Different accepted fixture or requested next control')
    registered=held.signed(req['producer_request'])
    job=held.signed(req['producer_job'])
    proof=held.signed(req['measured_115'])
    end=proof['last_accepted']
    check(proof['accepted_count']==24 and proof['previously_published_controls']==22 and end['index']==23 and
          abs(end['theta_deg']-115)<1e-10 and proof['original_pointer']['sha256']==req['accepted_pointer'] and
          proof['physical_archive']['archive_id']==req['archive_id'] and proof['physical_archive']['archive_sha256']==req['archive_sha256']
          and registered['physical_model']==req['physical_model'] and registered['source_registration_sha256']==a.registration_sha256
          and job['script']==entry.name and req['producer_request'][1] in job['args'] and req['archive_name']==
              'q151-extension-'+str(req['run_id'])+'-1-'+job['name'],'Different measured 115-degree source')
    a.grid_dir.mkdir(exist_ok=True,parents=True);a.out.mkdir(exist_ok=True,parents=True)
    before,before_sha,_=archive.archives.pointer(a,registered)
    current,current_sha,size=archive.archives.pointer(a,req)
    earlier,nodes=before['nodes'],current['nodes']
    check(len(earlier)==22 and len(nodes)==24 and current_sha==req['accepted_pointer'] and
          current['physical_model']==before['physical_model']==req['physical_model'] and
          all(nodes.get(k)==v for k,v in earlier.items()),'Different 105-to-115 chronological predecessors')
    zpath=a.grid_dir/('original_'+str(req['archive_id'])+'.zip')
    with ZipFile(zpath) as z:
        stored=json.loads(z.read('resolved_chronological_registration_from_two_measured_archives.json'))
        check(stored['pointer_sha256']==before_sha and stored['accepted_count']==22 and
              stored['archive_id']==registered['archive_id'] and stored['archive_sha256']==registered['archive_sha256'] and
              all(earlier.get(k)==v for k,v in stored['previous_nodes'].items()),'Different 105-degree incoming archive')
        owner=held.checksum(json.dumps(current['physical_model'],sort_keys=True).encode())
        row=None
        for i in (21,22,23):
            row=held.accepted(z,current,i,row,owner)
        check(all(row[k]==end[k] for k in ('index','endpoint','source_predecessor','x','d','operator','selected',
                  'material_gradient','source_step_sha256','observed')),'Different two spring displacements, full G5 or 115-degree loads')
    req.update(previous_nodes=earlier,accepted_count=len(nodes),pointer_sha256=current_sha,producer_output_bytes=size,
               previous_actual_pointer_sha256=before_sha)
    resolved=a.out/'resolved_115_degree_original_chronological_registration.json'
    resolved.write_text(json.dumps(req,indent=2,allow_nan=False)+'\n')
    a.resume=resolved;a.resume_sha256=archive.digest(resolved.read_bytes())
    four=inspect.getsource(parent.four_mm)
    check(four.count('a.through_index=23')==1,'Physical schedule anchor changed')
    env=dict(parent.four_mm.__globals__)
    exec(compile(four.replace('a.through_index=23','a.through_index=24'),str(HERE)+'::one_control','exec'),env)
    # This input finished its registered 95-to-115 degree interval at index 23.
    # The original archive reader expects interrupted 144-step runs.
    def completed_window(z,reg,h,deaths):
        check(not deaths and reg['archive_id']==req['archive_id']==16010467497 and
              reg['archive_sha256']==req['archive_sha256'] and registered['requested_window']['last_index']==23
              and h==current and sorted(map(int,h['nodes']))==list(range(24)),
              'Different archived completion of the registered 115-degree window')
        step=z.read('source_step_023.json')
        check(held.checksum(step)==end['source_step_sha256'] and json.loads(step)['endpoint']==end['endpoint'],
              'Different last load record in the completed window')
        if 'prefix_complete.json' in z.namelist():
            done=json.loads(z.read('prefix_complete.json'))
            check(done['through']==23 and done['accepted_indices']==list(range(24)) and
                  done['actual_end']==json.loads(step),'Different bounded completion marker')
        return True
    transport=parent.soft.measured.previous.archives
    translate=transport.changed
    def accept_completed(fn,edits,**bindings):
        if fn is transport.previous.restore_archive:
            gate="any(v.get('type')=='TimeoutError' for n,v in deaths)"
            edits=[*edits,(gate,'completed_window(z,reg,h,deaths)')]
            bindings['completed_window']=completed_window
        return translate(fn,edits,**bindings)
    with patch.object(transport,'changed',accept_completed):
        return env['four_mm'](a,entry,(.4,'compliant-sync'),len(earlier))


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for key in ('cache','grid-dir','out','registration','resume'):cli.add_argument('--'+key,type=Path,required=True)
    for key in ('registration','resume'):cli.add_argument('--'+key+'-sha256',required=True)
    cli.add_argument('--through-index',type=int,default=144,choices=range(145))
    cli.add_argument('--kernel-cache-mib',type=float,default=-1.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--minutes',type=float,default=270.)
    a=cli.parse_args();a.plan=None
    try:raise SystemExit(run(a))
    except Exception as e:
        import traceback
        a.out.mkdir(exist_ok=True,parents=True)
        held.save(a.out/'failure_real_115_to_120.json',dict(type=type(e).__name__,error=str(e),trace=traceback.format_exc()[-5000:]))
        raise
