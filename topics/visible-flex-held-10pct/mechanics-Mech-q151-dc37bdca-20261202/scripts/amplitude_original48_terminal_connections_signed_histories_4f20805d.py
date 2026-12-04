"""Continue sampled terminal connections from each declared positive path's signed i23 field."""
from hashlib import sha1, sha256
import json
from pathlib import Path

import amplitude_original48_actual_i23_to_zero_4f20805d as terminal


def run(a,p,tmp):
    require=terminal.require
    require(terminal.radial.sha(Path(terminal.__file__))==p['terminal_worker_sha256'],'Different endpoint solver')
    bound={}
    for spec in p['actual_producers']:
        producer=spec['producer']
        run_id,attempt,case,_,_=producer.split('/')
        folder=a.base/'results'/'runs'/run_id/f'extension-{attempt}-{case}'
        raw=(folder/'run.json').read_bytes()
        header=f'blob {len(raw)}\0'.encode('ascii')
        require(len(raw)==spec['manifest_bytes'] and sha1(header+raw,usedforsecurity=False).hexdigest()==spec['manifest_git_blob_sha1'],
                'Different official positive-path manifest')
        mf=json.loads(raw)
        require(mf['solver_step']=='success' and str(mf['run_id'])==run_id and mf['case']==case and
                str(mf['attempt'])==attempt and mf['source_sha']==spec['source_sha'],'Different parent producer')
        summary=folder/'output'/'path_summary.json'
        require(terminal.radial.sha(summary)==spec['summary_sha256']==mf['outputs']['path_summary.json']['sha256'],
                'Wrong positive-path source')
        states=json.loads(summary.read_bytes())['states']
        for label,item in p['incoming'].items():
            if item['producer']!=producer:
                continue
            field=item['field']
            state=states[label]
            require(label not in bound and state['chain_source_qualified'] and state['rule_2pct'] and
                    state['mid_and_both_2pct'] and all(state['each_surface_2pct'].values()) and
                    field==state['field'] and item['document']==state['result'] and
                    item['document_sha256']==state['result_sha256']==mf['outputs'][item['document']]['sha256'] and
                    field['npz_sha256']==mf['outputs'][field['member']]['sha256'] and
                    field['x_sha256']==mf['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy'],
                    'The terminal predictor or its physical path changed')
            item['manifest_sha256']=sha256(raw).hexdigest()
            bound[label]=item['manifest_sha256']
    require(set(bound)==set(p['incoming']) and len(bound)==len(p['degrees']), 'Incomplete signed terminal parents')
    terminal.radial.save(a.out/'positive_parent_manifests.json',dict(registered_manifests=bound,
        actual_producers=p['actual_producers'],original_worker_sha256=p['terminal_worker_sha256']))
    terminal.bound(terminal.run,__file__=__file__)(a,p,tmp)


if __name__=='__main__':
    terminal.bound(terminal.main,run=run)()
