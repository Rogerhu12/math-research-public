"""Resolve ten measured H.1 zero-angle controls on their existing 3009-coefficient material space."""
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H010_fixed30_two_actual_intermediate_material_fields_4f20805d as previous

archive, curve, shared, require, radial = previous.archive, previous.curve, previous.shared, previous.require, previous.radial
IDS=(1,7,11,13,18,2,3,4,5,6)
TAGS=previous.TAGS


def inputs(a,p,tmp):
    idx=shared.document(a,p['index'])
    plan=shared.document(a,idx['producer_plan'])
    directory=Path(p['index'][0]).parent
    selected={i:shared.document(a,[str(directory/idx['control_files'][str(i)]['path']),
                    idx['control_files'][str(i)]['sha256']]) for i in IDS}
    sweep=tuple(idx['selected_controls'])
    require(idx['archive']==p['archive'] and idx['curve_plan']==idx['producer_plan'] and
            (plan['body'],plan['degree'],plan['h_mm'])==('H010',0,.1) and
            sweep==tuple(i for i in range(25) if i not in (0,12)) and
            set(idx['recovered_stationary_controls'])-set(IDS)=={23,24} and
            all(selected[i]['control']==i and selected[i]['state']['qualified'] for i in IDS),
            'Different 23-point source or requested completed fields')
    path=tmp/'original_H1_zero_240.zip'
    shared.received.source.archive_download(p['archive'],path)
    fields={}
    with ZipFile(path) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Duplicate original file')
        def read(ref):
            data,got=archive.raw(z,ref['member'],ref['sha256'])
            require(got['bytes']==ref['bytes'],'Different saved material member')
            return json.loads(data)
        axis=read(idx['original_identity'])
        base=axis['inputs'];contract=axis['contract']
        require(contract==idx['contract']==archive.signature(base) and base['plan']==idx['producer_plan'][1] and
                (base['body'],base['degree'],base['h_mm'],base['coarse_coefficients'],base['fine_coefficients'],
                 base['fine_fixed_directions'])==('H010',0,.1,2985,3045,3037),
                'Different H010 original joint-space calculation')
        records=json.loads(z.read('original_fixed_curve_fields.json'))['original_fields']
        require(set(records)==set(map(str,range(25))) and
                all(records[str(i)]['x_sha256']==base['original_fields'][str(i)] for i in range(25)) and
                all(records[str(i)]['preceding_csv_x_sha256']==records[str(i-1)]['x_sha256'] for i in range(1,25)),
                'Different measured coefficient chain')
        originals=archive.original_fields(plan,tmp,{i:records[str(i)] for i in IDS})
        for i in IDS:
            state=selected[i]['state'];row=records[str(i)];ref=state['original_response']
            fine=read(ref);end=state['current'];f=fine['actual_field']
            require(row['x_sha256']==state['original_x'] and state['original_predecessor_x']==row['preceding_csv_x_sha256']
                and fine['original_2985_parent']==row and fine['contract']==state['contract']==archive.signature([contract,i,row['x_sha256']])
                and fine['source_stationarity'] and (fine['degree'],fine['h_mm'],fine['physical_coefficients'],
                     fine['measured_fixed_directions'])==(0,.1,3045,3037) and
                abs(fine['target_C_mm']-plan['C0_mm']*(1-i/24.))<1e-10 and f['x_sha256']==end['x'] and f['g_sha256']==end['g']
                and all(v['qualified'] and v['x']==end['x'] and v['completed_blocks']==(328 if tag=='G3' else 556)
                        for tag,v in state['sources'].items()) and set(state['sources'])==set(TAGS),
                'Different measured source at the 3045 field')
            target=end['member'];b,_=archive.arrays(z,target['member'],f['sha256'])
            with b:
                require(f['sha256']==target['sha256'] and str(b['contract'])==state['contract'] and b['x'].shape==b['g'].shape==(3045,)
                        and radial.digest(b['x'])==end['x'] and radial.digest(b['g'])==end['g'],'Different numerical fine endpoint')
            fields[i]=dict(x=np.r_[originals[i][0],np.zeros(24)],g={},origin={},source={},row=row,fine=fine,
                           controls=dict(degree=0,target_mm=fine['target_C_mm']))
        for tag,rule in zip(TAGS,base['source_rules'],strict=True):
            registered=idx['sources'][tag]
            b,_=archive.arrays(z,registered['member'],registered['sha256'])
            complete=json.loads(z.read('curve_sources/'+tag+'_complete.json'))
            count=328 if tag=='G3' else 556
            source=archive.signature([contract,rule,[records[str(i)]['x_sha256'] for i in sweep],
                                       [records[str(i)][tag] for i in sweep]])
            with b:
                require(str(b['contract'])==registered['contract']==source==complete['contract'] and rule['order']==int(tag[1])
                        and int(b['done'])==registered['completed']==registered['total']==count and
                        b['added_work'].shape==(23,60) and b['missing_old_g'].shape==(23,2985),
                        'Different full G3/G5 material source at the 23 embedded fields')
                for i in IDS:
                    j=sweep.index(i);v=fields[i];row=v['row'];source_witness=selected[i][tag+'_initial_source']
                    owner=complete['sources'][str(i)]
                    old_g=originals[i][1].get(tag,b['missing_old_g'][j]);full=np.r_[old_g,b['added_work'][j]]
                    require(owner['original_field']==source_witness['original_x']==row['x_sha256'] and
                            radial.digest(old_g)==source_witness['old_g'] and
                            radial.digest(full)==source_witness['full_g']==owner['gradient_3045_sha256'] and
                            owner['original_source']==row[tag] and owner['original_source_document']==row['original_document'] and
                            owner['source_rule']==rule and owner['completed_blocks']==count and
                            owner['shared_source_sha256']==registered['sha256'] and owner['shared_source_member']==registered['member'] and
                            np.isfinite(full).all(),'Different full gradient of the embedded original field')
                    data={k:v['fine']['original_2985_to_3045'][tag][k]['first'] for k in curve.METRICS}
                    e=b['energy'][j]/1000.
                    require(np.allclose(e,[data['membrane_J'],data['bending_J']],rtol=1e-8,atol=1e-12) and
                            np.array_equal(e,source_witness['measured_same_field_energy_J']) and
                            np.array_equal(e,[owner['measured_same_field_energies_J'][k] for k in ('membrane_J','bending_J')])
                            and b['min_area'][j]>0,'Different original energy or area')
                    data.update(owner['measured_same_field_energies_J'],min_area_ratio=float(b['min_area'][j]))
                    v['g'][tag]=full[:3009].copy();v['source'][tag]=data
                    v['origin'][tag]=dict(original_published_field=row['x_sha256'],measured_original_source=owner,
                        embedded_3009_x=radial.digest(v['x']),embedded_3045_x=radial.digest(np.r_[v['x'],np.zeros(36)]),
                        retained_3009_gradient_sha256=radial.digest(v['g'][tag]))
    path.unlink()
    return fields,base,plan


def run(a,p,tmp):
    require(radial.sha(Path(previous.__file__))==p['intermediate_solver'],'Different intermediate material solver')
    def publish(child,small):
        file=child.out/'actual_intermediate_comparisons.json'
        curve.save_summary(file,small)
        return dict(control=small['control'],target_C_mm=small['target_C_mm'],contract=small['contract'],
            current=small['current'],current_source=small['current_source'],stationary=small['stationary'],stop=small['stop'],
            comparison_file=str(file.relative_to(a.out)),comparison_sha256=radial.sha(file))
    run_fixed=previous.translation.translated(previous.run,[
        ('off,A=model.projected_equator(np.deg2rad(30.));D=solver.control(30,True)[6]',
         'off,A=model.projected_equator(0.);D=solver.control(0,True)[6]'),
        ('degree=30,h_mm=.1','degree=0,h_mm=.1'),('summary[str(i)]=small','summary[str(i)]=publish(child,small)'),
        ("'H010_fixed30_two_intermediate_material_responses.json'","'H010_fixed0_actual_intermediate_material_responses.json'")],
        IDS=IDS, inputs=inputs, publish=publish,restore=shared.held.native.bind(previous.restore,__file__=__file__))
    return run_fixed(a,p,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
