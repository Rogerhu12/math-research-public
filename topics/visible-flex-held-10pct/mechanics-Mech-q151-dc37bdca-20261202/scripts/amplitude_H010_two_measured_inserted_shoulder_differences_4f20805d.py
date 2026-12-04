"""Measure the remaining 0.1-mm full and zero meridian differences at signed material coordinates."""
from types import SimpleNamespace
from unittest.mock import patch
import numpy as np

import amplitude_measured_meridian_pair_distributions_4f20805d as reader
import amplitude_measured_shoulder_second_space_4f20805d as inserted

data=reader.data
prior,radial,require=data.prior,data.radial,data.require
earlier_spaces=data.broad_fields


def paired(a,p,tmp):
    cfg=prior.signed(a.base,*p['actual_solver_plan'])
    population=prior.signed(a.base,*cfg['survey_plan'])
    wanted=p['labels']
    require(len(wanted)==2 and set(wanted)=={'H150_h010-a90-i00','H150_h010-zero90'} and
            all(v in cfg['fields'] for v in wanted),'Changed original two physical histories')
    # The original four-field locator uses its per-case roster to load numerical members.
    # Restrict that roster to the two requested W1 parents before opening their witnesses.
    selection=dict(population,labels=wanted)
    old,(even,odd),before=earlier_spaces(a,selection,tmp)
    old_root,old_members=data.manifest(a,population['source'])
    new_root,new_members=data.manifest(a,p['source'])
    def old_doc(n):
        return prior.signed(old_root,n,old_members[n]['sha256'])
    def new_doc(n):
        return prior.signed(new_root,n,new_members[n]['sha256'])
    old_summary=old_doc('summary.json')
    structure=new_doc('source.json')
    summary=new_doc('summary.json')
    require(new_members['summary.json']['sha256']==p['summary_sha256'] and
            structure['contract']==summary['contract'] and summary['all_requested_returned'],
            'Different accepted 3975-coordinate calculation')
    model,tr=inserted.build(old,cfg['target_positive_band_knots'],cfg['maximum_knot_offset'])
    require(old.size==3711 and model.size==3975 and
            tr['physical_parent_index_sha256']==structure['space']['physical_parent_index_sha256'] and
            [v['actual_q'] for v in tr['bands']]==[v['actual_q'] for v in structure['space']['bands']] and
            model.grid.q[model.rings].tolist()==structure['material_rings'] and
            even.meta==structure['radial_rules'][1],'Changed material support, angular axes or control ring')
    gather={};members=[]
    for name in wanted:
        pre=before[name];link=structure['parents'][name];target=p['actual_fields'][name]
        os=old_summary['final'][name];ns=summary['final'][name]
        nd=new_doc(ns['result']);st=new_doc('points/'+name+'/progress.json')
        f=st['field'];w=st['sample_witness']
        require(ns['sha256']==target['result_sha256']==new_members[ns['result']]['sha256'] and
                nd['parent_point_sha256']==os['sha256']==link['point']==cfg['fields'][name]['point_sha256'] and
                nd['parent']==link['original']==os['field'] and pre['source'][1]==nd['parent']['x_sha256'] and
                nd['h_mm']==pre['h']==.1 and nd['control']==pre['row'] and
                f==ns['field']==nd['actual_field'] and f['x_sha256']==target['x_sha256']==w['x_sha256'] and
                new_members[f['member']]['npy_raw_payload_sha256']['x.npy']==f['x_sha256'] and
                new_members[f['member']]['sha256']==f['npz_sha256'] and new_members[w['file']]['sha256']==w['sha256'] and
                st['contract']==nd['contract'] and st['G3_valid'] and all(nd['complete_and_retained_stationarity'].values()),
                'Wrong parent, material constraints, source equilibrium or corrected coefficients '+name)
        members.extend((f['member'],w['file']));gather[name]=(nd,st)
    folder,proof=data.archives.fetch_members(a,p['source']['producer'],members,tmp)
    require(all(proof['members'][n]==new_members[n]['sha256'] for n in members),'Different archived fields')
    records={}
    for name,(doc,st) in gather.items():
        pre=before[name];field=st['field']
        x=data.nested.checked_x(folder/field['member'],field['x_sha256'],st['contract'])
        prior.paths.corrector.verify_witness(SimpleNamespace(out=folder),st,model,pre['row'],x)
        y,_=prior.original.local.mer.embed(model,pre['xs'][1],pre['row']['degree'])
        require(radial.digest(y)==structure['parents'][name]['x'],'Retained W1 state changed')
        records[name]=dict(xs=(y,x),h=pre['h'],row=pre['row'],levels=('wide_3711','inserted_3975'),
            source=[pre['source'][1],field['x_sha256']],embedded=radial.digest(y),
            even=(pre['even'][1],doc['source_G5_128']),combined=(pre['combined'][1],doc['source_G5_256']))
    return model,(even,odd),records


if __name__=='__main__':
    with patch.object(reader.data,'broad_fields',paired),patch.object(reader,'__file__',__file__):
        reader.main()
