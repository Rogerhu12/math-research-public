"""Continue the original thicker fixed controls from their exact saved source states."""
from copy import copy
from io import BytesIO
import inspect
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile
import numpy as np

import amplitude_selected_positive_peak_fields_from_verified_source_shards_4f20805d as producer
import read_H010_45_selected_fixed_amplitude_material_sources_and_responses_4f20805d as thin

peak=producer.peak
require,digest=thin.require,thin.digest


def longer_physical_search():
    module=peak.shared.correct.krylov
    require(peak.radial.sha(Path(module.__file__))=='16750f91b382b8fdcd244b91505131a24d020ffe1f1fb4be4bf0042403313995',
            'Different original physical direction program')
    source=inspect.getsource(module.krylov)
    changes=(('for j in range(3):','for j in range(24):'),
             ('if j==2 or relative<=.25:','if j==23 or relative<=.25:'))
    for old,new in changes:
        require(source.count(old)==1,'Different original Krylov stopping rule')
        source=source.replace(old,new)
    namespace=dict(module.krylov.__globals__)
    exec(compile(source,module.__file__+'::24_original_physical_actions','exec'),namespace)
    return module,namespace['krylov']


def restore(a,p,tmp,index):
    inventory=peak.inputs.document(a,p['archive_members'])
    require(inventory['archive']==index['archive']==p['archive'],'Different signed original archive')
    archive=tmp/'actual_selected_control_archive.zip'
    thin.original.archived.archive_download(p['archive'],archive)
    copied={}
    with ZipFile(archive) as z:
        names=[n for n in z.namelist() if not n.endswith('/')]
        require(len(names)==len(set(names)) and set(names)==set(inventory['outputs']),
                'Different actual output members')
        for name in names:
            require(not Path(name).is_absolute() and '..' not in Path(name).parts and
                    Path(name).suffix in ('.json','.npz'),'Out-of-scope original source member')
            if name!='curve_identity.json' and not name.startswith(('curve_sources/','fields/')):
                continue
            data=z.read(name); meta=inventory['outputs'][name]
            require(len(data)==meta['bytes'] and thin.checksum(data)==meta['sha256'],
                    'Changed original saved source '+name)
            target=a.out/name
            require(not target.exists(),'Nonempty continuation output: use its own current archive')
            thin.store(target,data);copied[name]=meta
    archive.unlink()
    ident=json.loads((a.out/'curve_identity.json').read_bytes())
    require(ident['contract']==index['contract'] and ident['inputs']['plan']==p['original_plan']['sha256'] and
            ident['inputs']['body']==p['body'],'Different original fixed-control identity')
    for seq,entry in index['controls'].items():
        root=a.out/'fields'/('a%d_i%02d'%(entry['degree'],entry['index']))
        current=entry['current']
        if current is not None:
            raw=(root/'correction/progress.json').read_bytes()
            require(thin.checksum(raw)==current['progress']['sha256'],'Different original accepted history')
            state=json.loads(raw); field=state['field']; member=root/field['member']
            require(state['contract']==entry['contract'] and state['source']==current['source'] and
                    field['iteration']==current['iteration'] and field['x_sha256']==current['x'] and
                    field['g_sha256']==current['g'] and thin.checksum(member.read_bytes())==current['member']['sha256'],
                    'Different original current displacement or gradient')
            with np.load(member,allow_pickle=False) as bank:
                require(bank['x'].shape==bank['g'].shape==(3045,) and
                        digest(bank['x'])==current['x'] and digest(bank['g'])==current['g'] and
                        np.isfinite(bank['x']).all() and np.isfinite(bank['g']).all(),
                        'Different original physical vectors')
        if entry['qualified']:
            response=root/'material_midpoint_responses.json'
            require(thin.checksum(response.read_bytes())==entry['original_response']['sha256'] and
                    json.loads(response.read_bytes())['source_stationarity'],'Different accepted fixed-control response')
    for tag,source in index['sources'].items():
        require(source['completed']==source['total']==(328 if tag=='G3' else 556) and
                thin.checksum((a.out/source['member']).read_bytes())==source['sha256'],
                'Missing complete original source rows')
    return copied


def current_receipt(a,p,index,copied,completed):
    points={}
    for seq,old in index['controls'].items():
        folder=a.out/'fields'/('a%d_i%02d'%(old['degree'],old['index']))
        value=dict(degree=old['degree'],index=old['index'],contract=old['contract'],current=None,
                   original_qualified=old['qualified'],source_stationarity=False)
        state=folder/'correction/progress.json'
        if state.exists():
            raw=state.read_bytes();v=json.loads(raw)
            value['current']=dict(field=v['field'],source=v['source'],progress_sha256=thin.checksum(raw),
                accepted_history_rows=len(v.get('history',[])),last_history=v.get('history',[])[-3:],stop=v.get('stop'))
        response=folder/'material_midpoint_responses.json'
        if response.exists():
            raw=response.read_bytes();v=json.loads(raw)
            value.update(response_sha256=thin.checksum(raw),source_stationarity=v['source_stationarity'],
                         actual_x=v['actual_field']['x_sha256'])
        points[seq]=value
    peak.radial.save(a.out/'actual_selected_positive_saved_source_continuation.json',
        dict(body=p['body'],original_index=p['control_index'],original_plan=p['original_plan'],archive=p['archive'],
             original_contract=index['contract'],completed_call=completed,original_HVP_limit=3,current_HVP_limit=24,
             controls=points,restored_members=copied,
             scope='Original complete source rows and accepted fields are reused; only originally unfinished fixed controls are corrected.'))


def run(a,p,tmp):
    require(p['body'] in ('H040','H080') and p['original_actions']==3 and p['maximum_actions']==24 and
            all(peak.radial.sha(a.base/k)==v for k,v in p['operators'].items()),'Different original solver inputs')
    original=peak.inputs.document(a,p['original_plan'])
    index=peak.inputs.document(a,p['control_index'])
    require(index['body']==original['body']==p['body'] and
            index['original_producer_plan']['sha256']==p['original_plan']['sha256'] and
            index['remaining_controls']==p['remaining_controls'] and
            index['recovered_stationary_controls']==p['accepted_controls'],'Different actual remaining controls')
    require({seq:dict(x=v['current']['x'],g=v['current']['g'],iteration=v['current']['iteration'])
             for seq,v in index['controls'].items() if v['current'] is not None and not v['qualified']}==p['saved_current'],
            'Different registered current source')
    child=copy(a)
    child.resume=None
    child.plan=a.base/p['original_plan']['path']
    child.plan_sha=p['original_plan']['sha256']
    copied=restore(child,p,tmp,index)
    pending={('a%d_i%02d'%(v['degree'],v['index'])):v for i,v in index['controls'].items() if int(i) in p['remaining_controls']}
    ordinary=peak.shared.correct_field
    def correct(branch,*args,**kwargs):
        require(branch.out.name in pending,'An accepted fixed control must not be recomputed')
        return ordinary(branch,*args,**kwargs)
    module,krylov=longer_physical_search()
    completed=False
    try:
        with patch.object(module,'krylov',krylov),patch.object(peak.shared,'correct_field',correct):
            producer.run(child,original,tmp)
        completed=True
    finally:
        current_receipt(child,p,index,copied,completed)


if __name__=='__main__':
    peak.shared.held.native.bind(peak.shared.held.joint.main,run=run)()
