"""Continue the H150, 0.2 mm shell at 90 degrees from its stored full-amplitude field."""
import amplitude_H020_fixed60_full_endpoint_from_its_measured_80th_field_4f20805d as endpoint_reader

search = endpoint_reader.search
require, radial = search.require, search.radial


def measured_endpoint(a, p, idx):
    measured = endpoint_reader.measured_endpoint(a, p, idx)
    measured['degree'] = p['degree']
    return measured


def run(a,p,tmp):
    require(p['priority']==[0] and p['degree']==90 and p['original_actions']==3 and p['maximum_actions']==24,
            'Different selected endpoint or material search')
    idx=search.curve.inputs.document(a,p['control_index'])
    earlier=search.shared.document(a,idx['producer_plan'])
    native=search.curve.inputs.document(a,idx['curve_plan'])
    require((earlier['body'],earlier['h_mm'],earlier['degree'])==('H020',.2,90) and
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
        ("('H010',.1,p['degree'])","('H020',.2,90)"),
        (output,output+"\n        doc['results']['24']=idx['controls']['24']['response']"),
        (handoff,"    return execute(child,plan,tmp)"),
    ],recover=recover,measured_searches=measured_endpoint)
    return runner(a,p,tmp)


if __name__=='__main__':
    search.bind(search.shared.held.joint.main,run=run)()
