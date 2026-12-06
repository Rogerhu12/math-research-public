"""Receive one spring-held free-pole first-return archive and publish its compact measured response."""
import argparse
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED,ZipFile

import numpy as np

import read_H080_soft_sync_actual_246_outgoing_and_returning_held_states_4f20805d as previous
import read_compact_H080_and_H060_completed_path_receipts_from_256_4f20805d as compact

source=previous.held
checked=compact.received
require=previous.require
CASE='H080_soft_free'


def collect(z,a,p,tmp):
    reg=previous.signed(p['incoming'])
    physical=previous.signed(p['registration'])
    request=previous.signed(p['producer_job'])
    historical=previous.signed(p['published_loads'])
    earlier=next(v for v in historical['cases'] if (v['thickness_mm'],v['waist'],v['lower_pole'])==(.8,'compliant','free_yaw'))
    argv=request['args']
    require(request['script']==Path(p['worker'][0]).name and request['name']==p['case'] and
            source.checksum((previous.BASE/p['worker'][0]).read_bytes())==p['worker'][1] and
            argv[argv.index('--resume-sha256')+1]==p['incoming'][1] and
            argv[argv.index('--registration-sha256')+1]==p['registration'][1] and argv[argv.index('--through-index')+1]=='144' and
            physical['end']=='free' and physical['physical_rules']['allowed_dimension']==635 and
            physical['physical_rules']['finger_stiffness_N_per_mm']==1. and
            physical['physical_rules']['fingertip']==[96,3072,128] and
            reg['allowed_shell']==633 and reg['source_registration_sha256']==p['registration'][1] and
            earlier['accepted_controls']==21,'Different spring-held control or existing history')
    names=set(z.namelist());require(len(names)==len(z.namelist()),'Duplicate original archive member')
    h,pointer=checked.recorded(z,'source_path_progress.json')
    incoming,registration=checked.recorded(z,'resolved_230_own_compliant_registration.json')
    model=h['physical_model'];accepted=previous.full_schedule_reader();n=len(h['nodes'])
    require(h['schema']=='q151-held-source-path-progress-v1' and h['request_sha256']==p['registration'][1] and
        incoming['original_archive_request_sha256']==p['incoming'][1] and incoming['archive_id']==reg['archive_id'] and
        incoming['archive_sha256']==reg['archive_sha256'] and incoming['physical_model']==model==reg['physical_model'] and
        (model['fixture'],model['source_rule'],model['shape_dimension'],model['allowed_shell'],model['spring_coordinates'])==
            ('H080-compliant-free','g5t512',639,633,2) and model['pad']==[96,3072,128,1] and
        len(reg['previous_nodes'])==21 and 21<=incoming['accepted_count']<=n<=145 and
        sorted(map(int,h['nodes']))==list(range(n)) and all(h['nodes'].get(k)==v for k,v in reg['previous_nodes'].items()),
        'Different signed source owner or predecessor history')
    owner=source.checksum(json.dumps(model,sort_keys=True).encode())
    rows=[];field0=None
    for i in range(n):
        r=accepted(z,h,i,rows[-1] if rows else None,owner)
        ob_doc,_=checked.recorded(z,'source_step_%03d.json'%i)
        ob=ob_doc['actual']
        r.update(amplitude_ratio=ob['amplitude_ratio'],projected_inf=ob['projected_inf'],
                 membrane_J=ob['membrane_J'],bending_J=ob['bending_J'],total_potential_J=ob['total_potential_J'],
                 C_mm=ob['projected_C_mm'],S_mm=ob['projected_S_mm'],source_quadrature_peaks=ob['quadrature_strain_extrema'],
                 spectrum_classification=ob_doc.get('selected_spectrum_classification'))
        if i==20:require(r['endpoint']==earlier['current_endpoint'],'Different previously published last control')
        if i in (0,36,72,108,144,n-1):
            with np.load(BytesIO(z.read(r['endpoint'])),allow_pickle=False) as data:
                x=data['x'].copy();d=data['d'].copy()
            if i==0:field0=x
            r['comparison_to_first_coefficients']=dict(identical=np.array_equal(x,field0),
                max_abs_coefficient_change=float(np.max(abs(x-field0))),finger_travel_mm=d.tolist())
        rows.append(r)
    stats=checked.extrema(rows)
    selected={e['index'] for e in stats.values()}|{i for i in (0,36,72,108,144,n-1) if i<n}
    folder=tmp/CASE;folder.mkdir(exist_ok=True)
    observed={}
    for i in sorted(selected):
        name='physical_%03d.json'%i
        if name not in names:continue
        doc,ref=checked.recorded(z,name)
        require(doc['index']==i and doc['endpoint']==rows[i]['endpoint'] and
            (doc['actual']['x_sha256'],doc['actual']['d_sha256'])==(rows[i]['x'],rows[i]['d']),'Different registered physical shape')
        observed[str(i)]=ref
        dest=folder/'original_physical'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(name))
    parts=checked.parts(rows,folder)
    pending={k:{name:c[name] for name in ('index','name','rule','seed_x','seed_d','completed','state',
        'x_sha256','d_sha256','operator_identity') if name in c} for k,c in h['candidates'].items() if c['index']==n}
    stops=checked.preserve_stops(z,names,folder)
    head=dict(archive=p['archive'],original_pointer=pointer,physical_archive=p['archive'],physical_model=model,
        previously_published_controls=21,received_input_controls=incoming['accepted_count'],accepted_count=n,
        first_return_reached=n==145 and rows[-1]['theta_deg']==0.,last_accepted=rows[-1],interval_extrema=stats,
        accepted_parts=parts,next_candidates=pending,observed_stops=stops,measured_physical_members=observed,
        incoming_registration=registration,new_equilibria=0,new_source_integrations=0)
    checked.save(folder/'chronological_readback.json',head)
    # The signed source member references in the compact receipt identify deterministic checked subsets.
    # Keep these originals alongside the summary in the numerical artifact, without the large first-return archive.
    proof=a.out/'verified_held_sources.zip'
    with ZipFile(proof,'w',compression=ZIP_DEFLATED) as audit:
        for f in sorted(folder.rglob('*')):
            if f.is_file():audit.write(f,f.relative_to(tmp).as_posix())
    with ZipFile(proof) as audit:
        brief=compact.one(audit,set(audit.namelist()),CASE,{CASE:{'archive':p['archive']}},a.out)
    summary=dict(physical_model_sha256=owner,chronological_pointer=pointer,original_incoming_registration=registration,
        compact_audit=dict(member=proof.name,bytes=proof.stat().st_size,sha256=source.checksum(proof.read_bytes())),
        **brief)
    compact.compact(a.out/'accepted_controls_and_first_return.json',summary)
    print(CASE,json.dumps(brief,separators=(',',':')),flush=True)


def main(a):
    p=previous.signed([str(a.plan),a.plan_sha256])
    require(all(source.checksum((previous.BASE/k).read_bytes())==v for k,v in p['operators'].items()) and
        p['archive']['archive_name']=='q151-extension-'+str(p['archive']['run_id'])+'-1-'+p['case'],
        'Different archive or chronological readback')
    a.out.mkdir(parents=True,exist_ok=True);a.grid_dir.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=a.grid_dir) as folder:
        tmp=Path(folder);path=tmp/'held.zip'
        source.archive.archive_download(p['archive'],path)
        with ZipFile(path) as z:collect(z,a,p,tmp)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','grid-dir','out'):parser.add_argument('--'+k,type=Path,required=True)
    parser.add_argument('--plan-sha256',required=True)
    main(parser.parse_args())
