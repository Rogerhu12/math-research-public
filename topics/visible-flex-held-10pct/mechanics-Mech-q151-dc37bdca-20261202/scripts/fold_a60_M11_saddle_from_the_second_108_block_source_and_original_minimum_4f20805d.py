"""Complete the saddle branch at 60 degrees with the previously measured affine M11 minimum."""
import inspect
import json
from copy import copy
from pathlib import Path
from zipfile import ZipFile

import fold_a60_M11_actual_connected_pair_at_the_measured_wall_4f20805d as physical
import read_a60_M11_affine_endpoints_from_measured_original_branches_4f20805d as reader

branch, radial, require = physical.branch, physical.radial, physical.require
read = reader.common.read_registered
NODES = ('same_middle_M11','saddle-M11-01','saddle-M11-02')


def recover(a,p,proof,registration,tmp):
    archive = tmp/'measured-affine-sections.zip'
    reader.archive.archive_download(registration,archive)
    restored = {}
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Repeated original archive member')
        def take(member,signature):
            if member not in restored:
                physical.archive.extract(z,a.out,Path(member),signature)
                restored[member] = signature
            require(restored[member] == signature, 'Different source member sharing the same name')
            return a.out/member
        for node in NODES:
            spec = p['nodes'][node]
            reference = proof['source_records'][node]
            require(spec[0].endswith('/'+reference['member']) and spec[1] == reference['sha256'],
                    'Different readback of original section '+node)
            rec = read(spec)
            tags = ('G3',) if node == NODES[-1] else ('G3','G5')
            for tag in tags:
                directory = 'points/'+node+'/'+tag+'/'
                name = directory+'states/blocks/full_section/index.json'
                ix = rec['source_cursors'][name]
                header = json.loads(take(name,ix['sha256']).read_bytes())
                total = 328 if tag == 'G3' else 556
                done = 108 if node == NODES[-1] else total
                require(header['phase'] == 'full_section' and header['total'] == ix['total'] == total and
                        header['completed'] == ix['completed'] == done and header['contract_sha256'] == ix['contract'],
                        'Different original source cursor for '+node+'/'+tag)
                for parts in header['members'].values():
                    stop = 0
                    for part in parts:
                        require(part['start'] == stop <= part['stop'] and part['file'] == part['sha256']+'.npz',
                                'Different original Cartesian source part')
                        take(str(Path(name).parent/part['file']),part['sha256'])
                        stop = part['stop']
                pointer = directory+'progress.json'
                state = rec['latest_states'][pointer]
                m = json.loads(take(pointer,state['progress_sha256']).read_bytes())
                require(m['checkpoint_sha256'] == state['checkpoint_sha256'] and m['x_sha256'] == state['x_sha256'] and
                        m['parent'] == state['parent'] and m['profile_contract'] == proof['contract'] and
                        (m['K'],m['M'],m['angle_deg'],m['h_mm'],m['order']) == (65,11,60,proof['h_mm'],int(tag[1])) and
                        state['member'] == directory+'states/'+state['checkpoint_sha256']+'.npz' and
                        directory+m['checkpoint_file'] == state['member'],'Different original affine state')
                take(state['member'],state['checkpoint_sha256'])
    archive.unlink()
    radial.save(a.out/'retained_source_sections.json',dict(source=registration['archive_sha256'],contract=proof['contract'],
        copied_member_count=len(restored),copied_members_sha256=branch.nested.signature(restored),source_nodes=NODES))


def run(a,p,tmp):
    registration = read(p['archive_registration'])
    proof = read(p['actual_readback'])
    accepted = read(p['prior_minimum'])
    original_request = registration['producer_request']
    source = read(original_request)
    require(radial.sha(Path(reader.__file__)) == p['reader_sha256'] and
            radial.sha(Path(physical.__file__)) == registration['producer_entry'][1] and
            proof['archive_id'] == registration['archive_id'] and proof['archive_sha256'] == registration['archive_sha256'] and
            proof['degree'] == 60 and (proof['physical'],proof['fixed_C_S']) == (4525,4516) and
            proof['h_mm'] == registration['h_mm'] == accepted['h_mm'] and
            proof['affine_chord_coordinate'] == accepted['current_space']['affine_chord'] and
            accepted['connected_pair'] is None and proof['accepted_pair'] is None and
            proof['incomplete']['status'] == 'time_budget','Different affine pair archive')
    middle = proof['interior'][-1]
    well = proof['branches']['minimum']['root']
    sad = proof['branches']['saddle']
    require(well == accepted['roots']['minimum'] and middle['force_sign'] == -1 and
            well['G5_state'] == p['accepted_minimum'] and sad['common_middle'] == middle['G5_state'] == p['middle'] and
            sad['root'] is None and len(sad['steps']) == 1 and sad['steps'][0]['accepted'] and
            sad['steps'][0]['state'] == p['first_saddle_section'] and sad['steps'][0]['parent'] == p['middle'],
            'Different accepted minimum or continuation from the negative middle')
    pending = read(p['nodes'][NODES[-1]])
    g = pending['latest_states']['points/saddle-M11-02/G3/progress.json']
    require(g['checkpoint_sha256'] == p['saved_G3_state'] and g['parent']['state_sha256'] == p['first_saddle_section'],
            'Different second saddle section')
    contract = branch.nested.signature([original_request[1],registration['producer_entry'][1],source['added_work']])
    require(proof['contract'] == contract,'Different original material contract')
    if a.resume:
        run_id,attempt,case,_,_ = a.resume.split('/')
        manifest=json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(manifest['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in manifest['job']['args'],
                'Different resumed saddle source')
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    else:
        recover(a,p,proof,registration,tmp)
    radial.save(a.out/'execution.json',dict(physical_contract=contract,request_sha256=a.request_sha,
        prior_minimum=p['prior_minimum'],original_readback=p['actual_readback'],source_archive=registration['archive_sha256']))
    body=inspect.getsource(physical.run)
    changes=[
        ('    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)',
         "    require(ident==original_contract,'Different restored physical source')"),
        ("        report['shared_middle']=detail",
         "        require(mid is not None and mid['sha']==actual_middle,'Different restored negative interior')\n"
         "        report['shared_middle']=detail\n"
         "        report['previously_accepted_minimum']=registered_minimum"),
        ("        roots={}\n        for role in names:",
         "        roots={'minimum':{'m':{'C_mm':measured_well['C_mm']},'summary':{'by_rule':measured_well['by_rule']}}}\n"
         "        for role in ('saddle',):")]
    for old,new in changes:
        require(body.count(old)==1,'Changed original affine-root continuation')
        body=body.replace(old,new)
    scope=dict(physical.run.__globals__,original_contract=contract,actual_middle=p['middle'],
               measured_well=well,registered_minimum=dict(source=p['prior_minimum'],G5_state=well['G5_state'],
                   source_archive=registration['archive_sha256'],C_mm=well['C_mm'],by_rule=well['by_rule']))
    exec(compile(body,physical.__file__+'::saved_affine_saddle','exec'),scope)
    args=copy(a)
    args.request_sha=original_request[1]
    return scope['run'](args,source,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
