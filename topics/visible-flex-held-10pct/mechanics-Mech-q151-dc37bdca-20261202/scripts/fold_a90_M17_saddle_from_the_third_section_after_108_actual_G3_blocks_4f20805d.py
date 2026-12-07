"""Resume the third connected M17 saddle section at the measured M15 wall."""
from pathlib import Path

import fold_a90_M17_saddle_after_155_original_G3_blocks_with_the_measured_well_4f20805d as previous

physical, branch, radial, require = previous.physical, previous.branch, previous.radial, previous.require
translate = physical.extended.translate
SADDLE = 'points/saddle-M17-'
THIRD = SADDLE+'03/G3'
MARKER = 'restored_M17_saddle_from_the_third_measured_G3_source.json'


def indexed_fields(previous_receipt, actual):
    states = actual['latest_states']
    indexes = actual['source_cursors']
    expected = {SADDLE+n+'/'+g for n,gs in (('01',('G3','G5')),('02',('G3','G5')),('03',('G3',))) for g in gs}
    require(set(states)=={entry+'/progress.json' for entry in expected}
            and set(indexes)=={entry+'/states/blocks/full_section/index.json' for entry in expected},
            'Different measured M17 saddle sections')
    steps = actual['saddle_trace']['steps']
    middle = actual['common_M17_middle']
    require(len(steps)==2 and actual['saddle_trace']['common_middle']==middle and
            steps[0]['parent']==middle and steps[1]['parent']==steps[0]['state'] and
            all(step['accepted'] is True and step['slope_interval_N_per_mm'][1]<0 for step in steps) and
            steps[0]['force_interval_N'][1]<0<steps[1]['force_interval_N'][0],
            'Different two connected sections or force bracket')
    for i, step in enumerate(steps,1):
        parent = step['parent']
        for tag, total in (('G3',328),('G5',556)):
            prefix = SADDLE+str(i).zfill(2)+'/'+tag
            state = states[prefix+'/progress.json']
            index = indexes[prefix+'/states/blocks/full_section/index.json']
            require(state['status']=='solved' and state['C_mm']==step['C_mm']
                    and state['parent']['state_sha256']==parent and index['completed']==index['total']==total,
                    'Different completed M17 source or fixed-section parent')
            parent = state['checkpoint_sha256']
        require(parent==step['state'], 'Different accepted fixed section')
    third = states[THIRD+'/progress.json']
    current = indexes[THIRD+'/states/blocks/full_section/index.json']
    require(third['status']=='assembling_source_section' and third['parent']['state_sha256']==steps[0]['state']
            and third['C_mm']==(steps[0]['C_mm']+steps[1]['C_mm'])/2
            and (current['completed'],current['total'])==(108,328), 'Different M17 third source or trial control')
    def merge(name):
        # The pure reader published only saddle cursors. Keep the six original well/middle fields separately.
        keep = {k:v for k,v in previous_receipt[name].items() if not k.startswith(SADDLE)}
        require(len(keep)==6, 'Missing measured M17 well or shared middle fields')
        return dict(keep,**actual[name])
    receipt = dict(previous_receipt, archive=actual['archive'], original_report=actual['original_report'],
                   latest_states=merge('latest_states'), source_cursors=merge('source_cursors'),
                   original_stops=actual['original_stops'])
    return receipt, third, current, steps[0]['state']


def descending_members(archive, path):
    # The entire ZIP has already passed the official digest check. Free its copied suffix to limit disk use.
    with path.open('r+b') as temporary:
        for entry in sorted(archive.infolist(),key=lambda v:v.header_offset,reverse=True):
            yield entry.filename
            temporary.truncate(entry.header_offset)


def verify_previous_marker(z,request):
    import json
    from hashlib import sha256
    spec = request['previous_restoration']
    payload = z.read(spec['member'])
    require(len(payload)==spec['bytes'] and sha256(payload).hexdigest()==spec['sha256'],
            'Different incoming 155-block restoration')
    marker = json.loads(payload)
    require(marker['minimum']==request['minimum_state'] and marker['middle']==request['middle_state']
            and marker['contract']==request['original_contract'] and marker['archive']==request['previous_archive']
            and marker['source_index']==request['previous_index'] and marker['original_completed']==155,
            'Different original M17 source path')


def restore(a,request,measured,tmp):
    # Reuse the signed index/member streaming and all physical field/shape checks from the first continuation.
    copy_source = translate(previous.restore_source,[
        ("first['parent']['state_sha256'] == parent","first['parent']['state_sha256'] == p['third_parent']"),
        ('== (155,328)','== (108,328)'),
        ('len(states) == len(indices) == 7','len(states) == len(indices) == 11'),
        ('report = z.read(REPORT)','verify_previous_marker(z,p)\n            report = z.read(REPORT)'),
        ('for name in sorted(names):','for name in descending_members(z,full):')],
        SADDLE=THIRD,verify_previous_marker=verify_previous_marker,descending_members=descending_members)
    return copy_source(a,request,measured,tmp)


def run(a,p,tmp):
    read = lambda spec: physical.center.physical.verified(a,spec)
    registration = read(p['previous_request'])
    require(radial.sha(Path(previous.__file__))==p['previous_entry'][1], 'Different M17 continuation producer')
    actual = read(p['measured_source'])
    old = read(registration['measured_source'])
    require(actual['archive']==p['archive'] and actual['continuation_source']==registration['measured_source']
            and actual['incoming_saddle_source']['sha256']==registration['saddle_index']
            and actual['incoming_saddle_state']==registration['saddle_state']
            and actual['original_request']==old['producer_request']==registration['original_request']
            and actual['original_M15_pair']==old['original_M15_pair']
            and actual['contract']==old['contract']==registration['original_contract']
            and actual['accepted_minimum']==old['branches']['minimum']['root']
            and actual['common_M17_middle']==old['interior'][-1]['G5_state']==registration['middle_state']
            and actual['accepted_saddle'] is None and actual['accepted_pair'] is None
            and (actual['degree'],actual['K'],actual['M'],actual['physical'],actual['fixed_C_S'],actual['h_mm'])
                ==(90,65,17,6864,6856,.00218),
            'Different same-thickness common section, accepted well, or measured saddle continuation')
    checked, third, index, parent = indexed_fields(old,actual)
    req = dict(registration,archive=p['archive'],measured_source=p['measured_source'],
               saddle_state=third['checkpoint_sha256'],saddle_x=third['x_sha256'],saddle_index=index['sha256'],
               third_parent=parent,previous_restoration=actual['restoration'],previous_archive=registration['archive'],
               previous_index=registration['saddle_index'])
    # The original runner replays the accepted well and calls the unchanged safeguarded trace only for saddle.
    resumed = translate(previous.run,[
        ("prior = read(p['measured_source'])","prior = checked_record"),
        ("'restored_M17_saddle_from_the_first_measured_G3_source.json'","MARKER"),
        ('original_completed=155','original_completed=108')],
        checked_record=checked,restore_source=restore,MARKER=MARKER,__file__=__file__)
    resumed(a,req,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
