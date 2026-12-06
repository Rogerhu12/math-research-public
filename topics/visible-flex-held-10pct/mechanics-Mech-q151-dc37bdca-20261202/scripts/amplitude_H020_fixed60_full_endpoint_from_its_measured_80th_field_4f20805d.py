"""Continue H150/0.2 mm at 60 degrees and full amplitude from the accepted eightieth iterate."""
import amplitude_H010_fixed_peak_fields_from_measured_gradients_with_longer_krylov_search_4f20805d as search

require,radial=search.require,search.radial


def measured_endpoint(a,p,idx):
    endpoint=idx['controls']['0']
    current=endpoint['current']
    zero=idx['controls']['24']
    require(idx['archive']==p['physical_archive'] and idx['contract']==p['curve_contract'] and
            idx['selected_controls']==[0,24] and idx['recovered_stationary_controls']==[24] and
            idx['remaining_controls']==[0] and zero['qualified'] and zero['response']['stationary'] and
            idx['reused_midpoint_result']['stationary'] and idx['natural_reference']==p['natural_reference'] and
            idx['midpoint_transform']==p['midpoint_transform'],'Different source curve or completed responses')
    require(not endpoint['qualified'] and current['source']=='G3' and current['iteration']==80 and
            (current['x'],current['g'],current['member']['sha256'],current['progress']['sha256'])==
            (p['current_x'],p['current_g'],p['current_npz_sha256'],p['progress_sha256']) and
            endpoint['original_x']==p['original_x'] and all(
                idx['sources'][tag]['fields']['0']['original_x']==p['original_x'] and
                idx['sources'][tag]['fields']['0']['full_g']==p['initial_gradient'][tag] for tag in ('G3','G5')),
            'Different original gradient bank or current full-amplitude field')
    state=dict(contract=endpoint['contract'],source=current['source'],x_sha256=current['x'],g_sha256=current['g'],
        original_field=endpoint['original_x'],energy_J=current['energy_J'],
        physical_field=current['member'],original_progress=current['progress'],
        source_archive_sha256=idx['archive']['archive_sha256'])
    return dict(original_contract=idx['contract'],archive=idx['archive'],degree=60,controls={'0':state})


def run(a,p,tmp):
    require(p['priority']==[0] and p['degree']==60 and p['original_actions']==3 and p['maximum_actions']==24,
            'Different selected endpoint or material search')
    idx=search.curve.inputs.document(a,p['control_index'])
    earlier=search.shared.document(a,idx['producer_plan'])
    native=search.curve.inputs.document(a,idx['curve_plan'])
    require((earlier['body'],earlier['h_mm'],earlier['degree'])==('H020',.2,60) and
            earlier['selected_controls']==[0,24] and native['own_material_plan']==p['own_material_plan'] and
            native['accepted_midpoint']==idx['reused_midpoint'] and all(
                radial.sha(a.base/name)==value for name,value in earlier['operators'].items()),
            'Different original wall, half-amplitude field or H020 material operator')
    recover=search.bind(search.recover,__file__=__file__)
    # The original H020 operator uses its own measured natural border. Both rows stay in the source bank.
    handoff=("    with patch.object(physical.original,'run',with_original_rows):\n"
             "        return physical.run(a,curve.inputs.document(a,p['row_replay']),tmp)")
    output="        doc['original_full_curve_contract']=idx['contract']"
    runner=search.translate(search.run,[
        ("('H010',.1,p['degree'])","('H020',.2,60)"),
        (output,output+"\n        doc['results']['24']=idx['controls']['24']['response']"),
        (handoff,"    return execute(child,plan,tmp)"),
    ],recover=recover,measured_searches=measured_endpoint)
    return runner(a,p,tmp)


if __name__=='__main__':
    search.bind(search.shared.held.joint.main,run=run)()
