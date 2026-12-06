"""Finish the upper flank of the original 45-degree M11 thinner neighbor wall."""
import json
from copy import copy
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import fold_a45_M11_two_positive_walls_from_own_measured_center_4f20805d as original
import fold_a90_minus_one_percent_original_G5_93_upper_wing_4f20805d as wing
import read_a45_M11_original_negative_neighbor_and_connected_flank_fields_4f20805d as observed

branch,center,radial,require=original.branch,original.center,original.radial,original.require
MID='force-minimum-1'
UPPER='section-021'


def copy_original(a,tmp,archive,proof):
    case=tmp/'original_thin_45.zip'
    wing.archives.archive_download(archive,case)
    try:
        with ZipFile(case) as z:
            names=z.namelist()
            require(len(names)==len(set(names)),'Repeated original numerical member')
            pointers=proof['original_physical_cursors']
            for member,info in dict(proof['original_documents'],**pointers).items():
                body=z.read(member)
                require(len(body)==info['bytes'] and wing.archives.digest(body)==info['sha256'],
                        'Different archived wall state or source index '+member)
            report=json.loads(z.read('measured_wall_side.json'))
            identity=json.loads(z.read('identity.json'))
            for name,info in pointers.items():
                rel=Path(name)
                require(len(rel.parts)>=4 and rel.parts[0]=='points' and rel.parts[2] in ('G3','G5') and
                        not rel.is_absolute() and '..' not in rel.parts,'Invalid original material directory')
                item=json.loads(original.extract(z,a.out,rel,info['sha256']).read_bytes())
                if rel.name=='progress.json':
                    path=Path(item['checkpoint_file'])
                    require(path.parts==('states',item['checkpoint_sha256']+'.npz') and
                            item['x_sha256']==info['x_sha256'] and item['parent']==info['parent'],
                            'Different accepted field or chronological predecessor')
                    original.extract(z,a.out,rel.parent/path,item['checkpoint_sha256'])
                else:
                    require(rel.name=='index.json' and item['completed']==info['completed'] and
                            item['total']==info['total'] and item['contract_sha256']==info['contract_sha256'],
                            'Different original source prefix')
                    for group in item['members'].values():
                        stop=0
                        for part in group:
                            require(part['start']==stop<=part['stop'] and part['file']==part['sha256']+'.npz',
                                    'Changed physical source shard')
                            original.extract(z,a.out,rel.parent/part['file'],part['sha256'])
                            stop=part['stop']
            return report,identity
    finally:
        case.unlink(missing_ok=True)


def run(a,p,tmp):
    require(all(radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Changed original M11 solver')
    archive=observed.wall.registered(p['archive_registration'])
    physical=observed.wall.registered(archive['producer_request'])
    proof=observed.previous.original_record(p['actual_readback'])
    formal=observed.previous.original_record(p['measured_walls'])
    require(proof['producer']['archive_sha256']==archive['archive_sha256'] and
            proof['controls']['h_mm']==physical['target_h_mm']==.99*formal['finite_space_fold_h_mm'] and
            proof['incomplete']['status']=='time_budget' and proof['measured_minimum']['measured_reaction_sign']==-1 and
            set(proof['flanks'])=={'lower_C'} and proof['flanks']['lower_C']['measured_reaction_sign']==1 and
            formal['thinner_wall']['upper_C']['remaining_G3_blocks']==98,
            'Different measured minimum, low flank or upper partial source')
    scientific=copy(a)
    scientific.request_sha=archive['producer_request'][1]
    scientific.request=a.base/archive['producer_request'][0]
    saved,identity=copy_original(scientific,tmp,archive,proof)
    contract=branch.nested.signature([scientific.request_sha,radial.sha(Path(original.__file__)),
                                      'thinner',physical['parent_state_sha256']])
    require(identity['contract']==saved['contract']==contract and identity['request_sha256']==scientific.request_sha and
            saved['minimum']==proof['measured_minimum'] and set(saved['positive_flanks'])=={'lower_C'} and
            saved['source']['angle_deg']==45 and saved['source']['M']==11 and saved['source']['K']==65 and
            saved['parent']==physical['parent_state_sha256'],'Different original target wall')
    if a.resume:
        run_id,attempt,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in mf['job']['args'],
                'Different resumed upper flank')
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',identity)
    radial.save(a.out/'upper_flank_execution.json',dict(request_sha256=a.request_sha,physical_contract=contract,
        original_physical_request=archive['producer_request'],original_producer_archive=archive['archive_sha256'],
        original_upper_checkpoint=formal['thinner_wall']['upper_C']))
    setup,registration=original.frame(scientific,physical,tmp)
    model,off,A,L,D,raw,rules=setup
    del scientific.recovered_45_M11
    source=saved['source']
    require(source['source']==scientific.source_kernels and radial.digest(D)==source['fixed_section']==proof['original_D_sha256']
            and radial.digest(L[:,0])==source['radial_lift']==proof['original_L_sha256'] and
            registration['reference_sha256']==saved['finite_space_registration']==radial.digest(model._reference) and
            D.shape==(4524,4516) and L.shape==(4524,2),'Different actual material frame or source')
    scientific.target_h_mm=physical['target_h_mm']
    scientific.preferred_inner_read_target=2e-11
    solver=original.local.make_solver({})
    def resume_section(args,setup,source,contract,role,order,mode,seed,target):
        count=args.fast_inner_steps
        if role==UPPER and order==3 and (args.out/'points'/UPPER/'G3/progress.json').is_file():
            args.fast_inner_steps=0
        try:
            return solver(args,setup,source,contract,role,order,mode,seed,target)
        finally:
            args.fast_inner_steps=count
    scientific.solve_section=resume_section
    with center.at_wall(scientific,model,scientific.target_h_mm,contract):
        middle,e=wing.field(scientific,proof,MID,5)
        center.fold.trusted_parent(middle['m'])
        mid=saved['local_minimum_steps'][-1]
        root=scientific.out/'points'/MID/'G5/states/blocks/full_section/index.json'
        require(middle['sha']==mid['by_rule']['G5']['state_sha256'] and radial.sha(root)==
                proof['local_sections'][-1]['by_rule']['G5']['source_index_sha256'],'Different negative middle')
        w,vh,audit=original.local.responses(root,middle,setup)
        upper,ev=wing.field(scientific,proof,UPPER,3)
        m=upper['m']
        require(m['profile_contract']==contract and m['axes']==rules[3].meta and m['source_sha256']==scientific.source_kernels and
                m['fixed_section_D_sha256']==source['fixed_section'] and m['one_mm_radial_lift_sha256']==source['radial_lift'] and
                m['parent']['state_sha256']==middle['sha'] and m['h_mm']==scientific.target_h_mm and
                (m['K'],m['M'],m['angle_deg'])==(65,11,45),'Different upper source owner')
        witness=branch.inputs.physical_witness(model,upper['x'],dict(m=m,e=ev),model._reference@center.cp.reference_probes(4524))
        folder=scientific.out/'points'/UPPER/'G3/states/blocks/full_section'
        idx=json.loads((folder/'index.json').read_bytes())
        if not a.resume:
            measured=proof['original_physical_cursors'][str((folder/'index.json').relative_to(scientific.out))]
            key=branch.nested.signature(dict(source=source,material=rules[3].meta,h_mm=model.h,
                x_sha256=radial.digest(upper['x']),directions=[source['fixed_section'],source['radial_lift']],
                phase='full_section',blocks=328))
            require(radial.sha(folder/'index.json')==measured['sha256'] and idx['contract_sha256']==key and
                    idx['completed']==230 and idx['total']==328 and upper['sha']==formal['thinner_wall']['upper_C']['checkpoint'],
                    'Different stored G3 material prefix')
        amplitude=np.sqrt(-2.*mid['by_rule']['G5']['relaxed_force_N']/mid['local_curvature']['G5']['k_C']['richardson'])
        target=float(np.clip(mid['C_mm']+1.35*amplitude,.38*model.natural_C,1.03*model.natural_C))
        first=mid['C_mm']+float(np.clip(target-mid['C_mm'],-.03*model.natural_C,.03*model.natural_C))
        require(first==m['C_mm']==formal['thinner_wall']['upper_C']['C_mm'],'Different chronological upper amplitude')
        radial.save(scientific.out/'upper_flank_retained_source.json',dict(original_middle=middle['sha'],replay=audit,
                    restored_upper=upper['sha'],physical_witness=witness,upper_G3_source=radial.sha(folder/'index.json'),
                    source_completed=idx['completed'],source_total=idx['total'],finite_difference_directions_reassembled=0))
        saved['flank_steps']['upper_C']=[]
        out=scientific.out/'measured_wall_side.json'
        def save():
            radial.save(out,saved)
        save()
        try:
            new=original.side.travel_to_flank(scientific,setup,middle,(w,vh),source,contract,target,'upper_C',saved,save)
            if new is not None:
                saved['positive_flanks']['upper_C']={k:new[k] for k in
                    ('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')}
                saved['status']='connected_negative_minimum_and_two_measured_positive_flanks'
        finally:
            save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
