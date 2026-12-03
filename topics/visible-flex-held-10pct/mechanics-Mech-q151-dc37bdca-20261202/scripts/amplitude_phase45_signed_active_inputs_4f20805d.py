"""Recover both signed L2 field collections and their already integrated complete G5 gradients."""
import json
from pathlib import Path

import numpy as np

import amplitude_nested_equilibria_4f20805d as nested
import amplitude_nested_spectrum_4f20805d as spectrum
import amplitude_radial_equilibrium_4f20805d as radial

def require(value,message):
    if not value:
        raise ValueError(message)


def archive(a,record,names,tmp):
    run,att,case,_,_=record['producer'].split('/')
    receipt=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'run.json'
    require(radial.sha(receipt)==record['receipt_sha256'],'Different signed physical group')
    folder,proof=spectrum.fetch_members(a,record['producer'],names,tmp)
    manifest=json.loads(receipt.read_bytes())
    require(all(proof['members'][k]==v for k,v in record['documents'].items()),'A signed physical member differs')
    return folder,proof,manifest


def inputs(a,p,tmp):
    rec=p['zero']
    names=list(rec['documents'])
    folder,zproof,zm=archive(a,rec,names,tmp)
    doc=json.loads((folder/'zero90_local_result.json').read_bytes())
    field=doc['field']
    zero=nested.checked_x(folder/field['member'],field['x_sha256'],field['contract'])
    require(doc['two_complete_space_gradient_gates'] and field['x_sha256']==rec['x_sha256'] and
            zm['outputs'][field['member']]['npy_raw_payload_sha256']['x.npy']==rec['x_sha256'],
            'The accepted common zero is not the signed field')
    lplan=json.loads((a.base/p['basis_plan']).read_bytes())
    ordered=[v['name'] for v in lplan['cases']]
    signed=json.loads((a.base/p['L2_reception']).read_bytes())
    require(radial.sha(a.base/p['L2_reception'])==p['L2_reception_sha256'] and
            set(ordered)=={'full90','well30','zero90'},'Wrong original three-state order')
    hashes=[signed['states'][name]['corrected']['x_sha256'] for name in ordered]
    index=ordered.index('zero90')
    fine=json.loads((folder/'fine_bank.json').read_bytes())
    want=nested.signature(dict(source=signed['contract'],fields=hashes))
    with np.load(folder/'states/fine_read.npz',allow_pickle=False) as f:
        require(fine['contract']==str(f['contract'])==want and fine['completed']==int(f['completed'])==556 and
                fine['sha256']==rec['documents']['states/fine_read.npz'],'Different complete signed zero-field G5 bank')
        gz=f['gradients'][index].copy()
        energy=f['totals'][index].copy()
    require(max(abs(energy-[doc['G5']['membrane_J'],doc['G5']['bending_J']]))<=1.e-12 and
            len(gz)==len(zero)==2985,'Extracted zero-field G5 data differ')
    result={'zero':dict(x=zero,g=gz,doc=doc,field=field)}
    rec=p['path']
    names=list(rec['documents'])
    folder,pproof,pm=archive(a,rec,names,tmp)
    s=json.loads((folder/'path_segment_summary.json').read_bytes())
    order=sorted({point['state']['x_sha256'] for point in s['points'].values()})
    bank=json.loads((folder/'G5_corrected/bank.json').read_bytes())
    require(bank['completed_blocks']==556 and len(bank['shards'])==1 and len(order)==11,
            'Different source gradient order in the 11-field phase and amplitude bank')
    shard=bank['shards'][0]
    member='G5_corrected/'+shard['file']
    require(shard['start']==0 and shard['stop']==len(order) and rec['documents'][member]==shard['sha256'],
            'Signed field bank and partition differ')
    for key,label in [('previous40','phase_from30_increasing_a40'),('stalled45','phase_from30_increasing_a45')]:
        ref=s['points'][label]
        obj=json.loads((folder/ref['result']).read_bytes())
        ff=obj['field']
        require(ff==ref['state'] and obj['L2_source_qualified']==(key=='previous40') and
                pm['outputs'][ff['member']]['npy_raw_payload_sha256']['x.npy']==ff['x_sha256'] and
                obj['G5']['identity']==ff['x_sha256'],'Different source history point')
        xx=nested.checked_x(folder/ff['member'],ff['x_sha256'],obj['node_contract'])
        i=order.index(ff['x_sha256'])
        with np.load(folder/member,allow_pickle=False) as f:
            g=f['gradient'][i].copy()
            e=f['energies'][i].copy()
        require(g.shape==(2985,) and np.isfinite(g).all() and
                max(abs(e-[obj['G5']['membrane_J'],obj['G5']['bending_J']]))<=1.e-12,
                'Incorrect gradient index for '+key)
        result[key]=dict(x=xx,g=g,doc=obj,field=ff)
    stall=result['stalled45']['doc']
    failure=json.loads((folder/'points/phase_from30_increasing_a45/progress.json').read_bytes())
    require(stall['actual_previous_parent']['x_sha256']==result['previous40']['field']['x_sha256'] and
            failure['history'][-1]['stop']=='source line search exhausted' and
            stall['G3']['active_C_nonnegative'] and stall['G5']['active_C_nonnegative'],
            'The original 40-to-45 active boundary step or its true failure differs')
    return result,dict(zero=zproof,actual_points=pproof,source_gradients_reused=True)


if __name__=='__main__':
    raise SystemExit('Import this reader through the signed active-set driver.')
