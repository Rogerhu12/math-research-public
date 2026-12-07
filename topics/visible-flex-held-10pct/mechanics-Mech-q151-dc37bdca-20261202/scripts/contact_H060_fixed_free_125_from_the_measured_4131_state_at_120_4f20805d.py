"""Advance the fixed-gap 4131-coordinate measured history by one control, from 120 to 125 degrees."""
from hashlib import sha256
import inspect
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import contact_H060_fixed_free_4131_from_measured_95_candidate_through_120_4f20805d as bounded

# Import the original numerical dispatch before any separate numerical library.
outer = bounded.measured.previous
source = outer.source
HERE = Path(__file__).resolve()
PARENT = 'bbd7e2d3dcdfc14216b21540b9522c7779db0b7922b7803b3cb07eb15b44dbee'
single, check = outer.single, bounded.check


def pointer_120(raw, req, proof):
    ref = proof['raw_pointer']
    h = json.loads(raw)
    check((len(raw),sha256(raw).hexdigest()) == (ref['bytes'],ref['sha256']) and
          proof['archive'] == req['source_archive'] and proof['completed_through_120'] and
          proof['accepted_count'] == 25 and sorted(map(int,h['nodes'])) == list(range(25)) and
          h['physical_model'] == req['physical_model'] == proof['physical_model'] and
          h['request_sha256'] == req['physical_plan_sha256'] and
          proof['coordinates']['shell'] == 4131 and proof['coordinates']['allowed_shell'] == 4125 and
          proof['coordinates']['polar_gauge_rows'] == 6 and proof['coordinates']['equatorial_finger_travel'] == 0,
          'Different measured fixed-gap history at 120 degrees')
    end = proof['added_controls'][-1]
    c = h['candidates']['24/'+h['nodes']['24']['selected']]
    check(end['index'] == proof['last_accepted_index'] == 24 and c['completed'] and
          end['endpoint'] == proof['last_accepted_endpoint'] == 'path_objects/'+c['state'] and
          (end['x'],end['d'],end['operator']) == (c['x_sha256'],c['d_sha256'],c['operator_identity']) and
          end['material_member'] == 'path_objects/'+h['same_field_material']['g5t512'][end['x']],
          'Different physical endpoint or G5 source at 120 degrees')
    return True


def publish_observations(a, z, req, proof):
    h = json.loads(z.read(proof['raw_pointer']['member']))
    rows = []
    def compact(axis):
        values={}
        for k,v in axis['items'].items():
            delta=v['absolute_difference'] if 'absolute_difference' in v else v['abs_difference']
            values[k]=[v['coarse'],v['fine'],delta,v['relative_to_fine']]
        return dict({k:v for k,v in axis.items() if k!='items'},items=values)
    for r in proof['added_controls']:
        key='-'.join((r['operator'],r['x'],r['d']))
        ref=r['additional_field_readbacks']['complete']
        check(ref['member']=='path_objects/'+h['physical_field_reads'][key], 'Different completed field readback')
        data=z.read(ref['member'])
        check((len(data),sha256(data).hexdigest())==(ref['bytes'],ref['sha256']), 'Changed original face/source file')
        doc=json.loads(data)
        check((doc['index'],doc['x_sha256'],doc['d_sha256'],doc['operator_identity'])==
              (r['index'],r['x'],r['d'],r['operator']), 'Different field for the measured material axes')
        rules={}
        for tag,v in doc['separate_source_axes'].items():
            signed=r['additional_field_readbacks']['sources'][tag]
            check(all(v[k]==value for k,value in signed.items()), 'Changed original source gradient')
            rules[tag]=dict(signed,comparison=compact(v['quantities']))
        meshes={k:compact(v) for k,v in doc['face_sampling'].items()}
        rows.append(dict(index=r['index'],degree=r['theta_deg'],endpoint=r['endpoint'],member=ref,
                         primary_rule=r['source_rule'],primary_projected_inf=r['projected_inf'],
                         primary_gradient=r['material_gradient'],material_axes=rules,grid=doc['grid'],
                         initial_grid=doc['initial_grid'],face_axes=meshes,fine_envelope=doc['fine_envelope']))
    check([r['index'] for r in rows]==[22,23,24],'Different three accepted controls')
    record=dict(measured_120=req['measured_120'],archive=proof['archive'],new_integrations=0,
                item_columns=['coarse','fine','absolute_difference','relative_to_fine'],controls=rows)
    (a.out/'H060_110_115_120_original_material_and_surface_differences.json').write_text(
        json.dumps(record,separators=(',',':'),allow_nan=False)+'\n',encoding='utf-8')


def main():
    check(bounded.measured.digest(bounded.__file__)==PARENT and
          bounded.measured.digest(outer.__file__)==bounded.measured.PARENT, 'Changed bounded physical solver')
    standard = source.source_registration
    scope = dict(standard.__globals__, previous_entry=Path(bounded.__file__).name,previous_sha=PARENT)
    body = single(inspect.getsource(standard),"args[args.index('--through-index')+1] == '144'",
                  "args[args.index('--through-index')+1] == '24'")
    body = single(body,"entry.name == req['entry_name'] or bindings['entry'][1] == '90782036882c941a27c7aa8becdde0320b46da9710a2d0c2fa3b729e5ee3e01d'",
                  "entry.name == previous_entry and bindings['entry'][1] == previous_sha")
    exec(compile(body,str(HERE)+'::parent_registration','exec'),scope)
    original_registration = scope['source_registration']
    original_read = source.from_archive
    def registered(a,req):
        check(a.through_index == req['through_index'] == 25, 'This measured window ends at 125 degrees')
        original,path = original_registration(a,req)
        name,digest = req['measured_120']
        payload = (source.owner.BASE/name).read_bytes()
        check(sha256(payload).hexdigest()==digest,'Different 120-degree evidence')
        proof = json.loads(payload)
        with ZipFile(path) as z:
            raw=z.read('source_path_progress.json')
            pointer_120(raw,req,proof)
            count=json.loads(z.read('received_4131_archive_count.json'))
            prev=json.loads(z.read('original_4131_archive_prefix_and_search.json'))
            check(original['count_from_signed_source_pointer'] and count['registration_sha256']==req['producer']['registration'][1]
                  and count['archive']==original['source_archive']==prev['archive'] and
                  count['pointer_sha256']==prev['pointer_sha256'] and count['node_objects']==prev['completed_node_objects_sha256']
                  and count['accepted_count']==len(prev['accepted'])==22,'Different bounded incoming archive')
            publish_observations(a,z,req,proof)
        req['accepted_count']=25
        return dict(original,accepted_count=22),path

    def read(a,req):
        name,digest=req['measured_120']
        raw=(source.owner.BASE/name).read_bytes()
        check(sha256(raw).hexdigest()==digest,'Different registered window')
        proof=json.loads(raw)
        # The incoming archive ended at its requested control; authenticate that exact pointer and physical endpoint.
        source_text=single(inspect.getsource(original_read),
            "json.loads(take('failure_small.json')).get('type')=='TimeoutError'","pointer_120(pointer_raw,req,proof)")
        ns=dict(original_read.__globals__,source_registration=registered,pointer_120=pointer_120,proof=proof)
        exec(compile(source_text,str(HERE)+'::completed_120_archive','exec'),ns)
        out=ns['from_archive'](a,req)
        end=proof['added_controls'][-1]
        actual=req['actual_parent']
        check(req['last_completed_index']==24 and actual['endpoint']==end['endpoint'] and
              (actual['x_sha256'],actual['d_sha256'],actual['raw_material_g'])==
              (end['x'],end['d'],end['material_gradient']) and req['pointer_sha256']==proof['raw_pointer']['sha256'],
              'Different restored 120-degree state or material array')
        source.owner.save(a.out/'received_4131_archive_count.json',dict(registration_sha256=a.resume_sha256,
            archive=req['source_archive'],pointer_sha256=req['pointer_sha256'],node_objects=req['completed_node_objects_sha256'],
            accepted_count=25))
        source.owner.save(a.out/'actual_120_parent_for_single_125_control.json',dict(measured=req['measured_120'],
            archive=proof['archive'],through_index=25,parent=actual,pointer=proof['raw_pointer']))
        return out

    with patch.object(outer,'HERE',HERE),patch.object(source,'from_archive',read):
        outer.main()


if __name__=='__main__':
    main()
