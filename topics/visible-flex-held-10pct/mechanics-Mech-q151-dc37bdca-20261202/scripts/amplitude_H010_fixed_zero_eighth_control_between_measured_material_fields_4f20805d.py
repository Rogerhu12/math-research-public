"""Measure the intermediate H010 material field at the eighth zero-degree amplitude only."""
import inspect
from pathlib import Path

import numpy as np
import amplitude_H010_zero_ten_measured_material_fields_at_the_intermediate_level_4f20805d as ten

archive,radial,require,shared=ten.archive,ten.radial,ten.require,ten.shared
translate=ten.previous.translation.translated
IDS=(8,)


def endpoint(a,p,z,item,row,base,contract):
    state=item['state']
    fine=shared.document(a,p['measured_eighth_control'])
    _,proof=archive.raw(z,'fields/i08/material_midpoint_responses.json',p['measured_eighth_control'][1])
    require(proof['bytes']==21640 and item['control']==8 and not state['qualified'] and fine['source_stationarity']
            and fine['original_2985_parent']==row and fine['contract']==state['contract']==archive.signature([contract,8,row['x_sha256']])
            and (fine['degree'],fine['h_mm'],fine['physical_coefficients'],fine['measured_fixed_directions'])==(0,.1,3045,3037)
            and row['x_sha256']==state['original_x'] and row['preceding_csv_x_sha256']==state['original_predecessor_x'],
            'Different original or refined eighth control')
    current=state['current']
    f=fine['actual_field']
    require(f['x_sha256']==current['x']==p['fine_x'] and f['g_sha256']==current['g']
            and f['sha256']==current['member']['sha256'] and f['iteration']==current['iteration']==fine['correction_iterations']==7,
            'Different saved seventh iterate')
    b,_=archive.arrays(z,current['member']['member'],f['sha256'])
    with b:
        require(str(b['contract'])==fine['contract'] and b['x'].shape==b['g'].shape==(3045,) and
                radial.digest(b['x'])==f['x_sha256'] and radial.digest(b['g'])==f['g_sha256'],
                'Different measured refined coefficients')
    for rule in base['source_rules']:
        order=rule['order'];tag='G'+str(order)
        obs=fine['measured_sources'][tag]
        pr=obs['current_force_provenance']
        b,_=archive.arrays(z,'fields/i08/'+pr['member'],pr['sha256'])
        with b:
            require(obs['qualified'] and obs['stationarity_pass'] and int(b['done'])==pr['coverage']['blocks']=={3:328,5:556}[order]
                    and str(b['contract'])==pr['coverage']['contract'] and pr['coverage']['rule']==rule
                    and radial.digest(b['gradient'])==pr['gradient_sha256'] and b['gradient'].shape==(3045,),
                    'Incomplete terminal quadrature on the measured 3045 field')
    return fine


def inputs(a,p,tmp):
    src=inspect.getsource(ten.inputs)
    start="            state=selected[i]['state'];row=records[str(i)];ref=state['original_response']"
    end='            fields[i]=dict(x=np.r_[originals[i][0],np.zeros(24)]'
    require(src.count(start)==src.count(end)==1,'Changed intermediate endpoint input')
    old=src[src.index(start):src.index(end)]
    measured=("            row=records[str(i)]\n"
              "            fine=endpoint(a,p,z,selected[i],row,base,contract)\n"
              "            require(abs(fine['target_C_mm']-plan['C0_mm']*(1-i/24.))<1e-10,'Different original C target')\n")
    changes=[("idx['archive']==p['archive']","idx['archive']==p['initial_archive']"),
             ("set(idx['recovered_stationary_controls'])-set(IDS)=={23,24}","8 not in idx['recovered_stationary_controls']"),
             ("and selected[i]['state']['qualified'] for i in IDS","and not selected[i]['state']['qualified'] for i in IDS"),
             (old,measured)]
    return translate(ten.inputs,changes,IDS=IDS,endpoint=endpoint)(a,p,tmp)


def run(a,p,tmp):
    require(p['controls']==[8],'Different selected material control')
    return shared.held.native.bind(ten.run,__file__=__file__,IDS=IDS,inputs=inputs)(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
