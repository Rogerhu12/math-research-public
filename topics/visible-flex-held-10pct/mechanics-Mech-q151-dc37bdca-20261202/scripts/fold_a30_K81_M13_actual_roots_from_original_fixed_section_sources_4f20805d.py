"""Follow the two connected K81/M13 roots using the measured natural frame and original endpoint work."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np
import fold_a30_K81_M13_new_material_work_at_the_measured_M11_well_and_saddle_4f20805d as work
import fold_a90_M15_actual_connected_pair_from_measured_material_work_4f20805d as trained
import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as storage

space,branch,radial,require=work.next_space,work.branch,work.radial,work.require
previous=trained.previous
checked=work.native.original.checked


def prepare(a,p,tmp):
    req=checked(a,p['added_work_request'])
    frame=checked(a,req['original_M13_frame'])
    receipt=checked(a,req['measured_pair'])
    a.original_endpoint_contract=req['original_endpoint_contract']
    require(all(radial.sha(a.base/name)==v for spec in (req,frame) for name,v in spec['operators'].items())
            and receipt['measured_branch']['common_M11_middle']==req['negative_middle'],
            'Different physical material sources or retained 30-degree branch')
    op='scripts/fold_a30_K81_M13_local_fold_from_its_two_measured_M11_source_fields_4f20805d.py'
    frame_id=branch.nested.signature([req['original_M13_frame'][1],frame['operators'][op],frame['old_centers']])
    target=tmp/'measured_native'
    target.mkdir()
    native=p['native_M13']
    reg=p['native_archive']
    download=work.storage.prior.receiver.archive_source.archive_download
    def open_archive(metadata,folder):
        src=Path(folder)/'physical.zip'
        download(metadata,src)
        return ZipFile(src)
    with TemporaryDirectory(dir=tmp) as folder,open_archive(reg,folder) as z:
        storage.restore_native(z,target,native['matrix'])
        member=Path('reference_matrices')/frame_id/'K81_M13_physical_coordinates.json'
        coord=work.storage.extract(z,target,member,native['coordinate_index_sha256'])
        tab=json.loads(coord.read_bytes())
        require(tab['contract']==frame_id and tab['natural_sha256']==native['matrix']['matrix_sha256']
                and tab['sha256']==native['coordinate_npz_sha256'] and native['matrix']['dimension']==6600,
                'Different measured M13 natural matrix or fixed coordinates')
        work.storage.extract(z,target,member.with_suffix('.npz'),tab['sha256'])
    own=a.out
    take=branch.sweeps.take_metric
    def fetch(folder,signature,dimension):
        result=take(folder,signature,dimension)
        if dimension==6600:
            require(result is not None and str(native['matrix']['member'])=='reference_matrices/'+signature+'/index.json',
                    'The original completed M13 natural matrix is absent')
        return result
    try:
        a.out=target
        with patch.object(branch.sweeps,'take_metric',fetch):
            retained,setup,keep,added,proof=space.frames(a,frame,frame_id,tmp)
    finally:
        a.out=own
    model,_,_,L,D,_,_=setup
    require(D.shape==(6600,6592) and proof['natural_reference']['new_sha256']==native['matrix']['matrix_sha256']
            and radial.digest(D)==native['D_sha256'] and radial.digest(L)==native['L_sha256'],
            'Different measured K81 material tangent coordinates')
    fields=work.actual_fields(a,receipt,req['archives'],retained,model,keep,tmp,include_middle=True,all_arrays=True)
    del retained
    work_reg=p['actual_work_archive']
    with TemporaryDirectory(dir=tmp) as folder,open_archive(work_reg,folder) as z:
        src=work.storage.extract(z,tmp/'material_receipt',p['work_report'][0],p['work_report'][1])
        report=json.loads(src.read_bytes())
        require(report['stage']=='Two measured first variations at each connected M11 endpoint' and
                report['original_M11_pair']==req['measured_pair'] and report['original_common_middle']==req['negative_middle']
                and report['h_mm']==.00365 and report['keep_sha256']==radial.digest(keep) and
                report['added_sha256']==radial.digest(added),'Different signed 972-coordinate first variations')
        for order,n in ((3,328),(5,556)):
            tag='G'+str(order)
            fields['middle',order]['known']=None
            for role in work.ROLES:
                f=fields[role,order]
                m=report['sources'][tag]['endpoints'][role]
                require(m['source']['state']==f['sha'] and m['source']['source_index']==radial.sha(f['index']) and
                    m['source']['blocks']==n and m['source']['original_gradient']==radial.digest(f['old_force']),
                    'Different immutable endpoint gradient or parent')
                src=work.storage.extract(z,tmp/'material_receipt',m['member'],m['sha256'])
                with np.load(src,allow_pickle=False) as bank:
                    g=bank['physical_g'].copy()
                    require(np.array_equal(f['x'],bank['x']) and np.array_equal(g[keep],f['old_force']) and
                            g.shape==(6600,) and radial.digest(g)==m['complete_force'],'Different measured full force')
                f['known']=dict(g=g,force_sha256=m['sha256'])
    return setup,fields,keep,added,receipt,proof


def solver(parents,keep,added):
    translate=space.adapt
    anchor='        action_error=None\n        if known is not None:'
    after=("        action_error=None\n        if known is not None:\n"
           "            require(np.array_equal(result['force'],known['g']),'Different archived K81 M13 force')\n"
           "        if known is not None and 'trial' in known:")
    def with_work(fn,edits,**kw):
        if fn is space.tangent.bordered:
            edits=[*edits,(anchor,after)]
        return translate(fn,edits,**kw)
    with patch.object(space,'adapt',with_work):
        return space.solver(parents,keep,added)


def methods():
    section=previous.section
    template=previous.prior.prior.previous.trace
    before="""            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)"""
    after="""            predicted=(C-current['m']['C_mm'])*current['w']
            guess=choose_seed(archive_seed,current['x'],original_middle,predicted,parents[role,5][0]['known'],
                              C,off,A,L,norm)"""
    trace=space.adapt(template,[(before,after),("role+'-M11-'","role+'-M13-'"),
        ("from_same_M11_middle=middle['sha'],fixed_section=4516",
         "from_same_M13_middle=middle['sha'],fixed_section=6592")],section=section,choose_seed=trained.engine.choose_seed)
    negative=space.adapt(trained.negative_section,[('same_middle_M15','same_middle_M13'),
                                   ('shifted_middle_M15_','shifted_middle_M13_')])
    return section,trace,negative


def response(roots,old,history):
    data={}
    for tag in ('G3','G5'):
        new={name:point['summary']['by_rule'][tag] for name,point in roots.items()}
        delta={k:new['saddle']['source_observables'][k]-new['minimum']['source_observables'][k]
               for k in ('energy_J','membrane_J','bending_J')}
        previous=old['by_rule'][tag]
        baseline=previous['M11_saddle_minus_minimum']['energy_J']
        net=delta['energy_J']
        relative=abs(net-baseline)/abs(net) if net else None
        normalized=previous['normalized']
        quantities={}
        for name,row in new.items():
            before=old[name]['by_rule'][tag]
            now={**row['source_observables'],'C_mm':row['C_mm'],'k_N_per_mm':row['k_N_per_mm']}
            prior={**before['source_observables'],'C_mm':before['C_mm'],'k_N_per_mm':before['k_N_per_mm']}
            quantities[name]={}
            for k in ('C_mm','k_N_per_mm','energy_J','membrane_J','bending_J','mid_abs','exterior_abs','interior_abs'):
                v=now[k]
                err=abs(v-prior[k])
                quantities[name][k]=dict(M11=prior[k],M13=v,absolute=err,
                    relative_to_M13=err/abs(v) if v else None,passes_2pct=err<=.02*abs(v))
        scales={name:rec['accepted_root']['accuracy']['local_energy_correction_scales'][tag]
                for name,rec in history.items()}
        data[tag]=dict(M11_barrier_J=baseline,M13_saddle_minus_minimum_J=delta,relative_to_M13=relative,
            barrier_within_2pct=net>0 and relative is not None and relative<=.02,endpoint_comparisons=quantities,
            local_residual_scales=scales,combined_local_scale_J=sum(x['fixed_face_residual_J']+x['radial_residual_J'] for x in scales.values()),
            same_angle_R=net/normalized['same_angle_reference_J'],whole_family_R=net/normalized['whole_family_reference_J'],
            local_dR_family_dlnh=-2*delta['membrane_J']/normalized['whole_family_reference_J'])
    return data


def run(a,p,tmp):
    require(all(radial.sha(a.base/name)==sig for name,sig in p['operators'].items()),'Different connected-root operators')
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['actual_work_archive']['archive_sha256'],
                                   p['native_archive']['archive_sha256']])
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    setup,fields,keep,add,old,frame=prepare(a,p,tmp)
    model,_,_,L,D,grid,_=setup
    a.target_h_mm=.00365;a.fast_inner_steps=0;a.preferred_inner_read_target=2e-11;a.force_target_N=1e-7
    a.solve_section=solver(fields,keep,add)
    section,trace,negative=methods()
    src=dict(study=ident,K=81,M=13,angle_deg=30,physical_h_mm=.00365,grid=grid,source=a.source_kernels,
             reference=radial.digest(model._reference),fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    m11=fields['middle',5]
    require(m11['sha']==old['measured_branch']['common_M11_middle'],'Different original connected negative section')
    report=dict(contract=ident,h_mm=.00365,degree=30,K=81,M=13,physical=6600,fixed_C_S=6592,
                original_M11_middle=m11['sha'],native_frame=frame,branches={},accepted_pair=None)
    def save():
        radial.save(a.out/'a30_K81_M13_actual_well_and_saddle.json',report)
    save()
    with measured_at_wall(a,model,a.target_h_mm,ident):
        oldroots=dict(roots=dict(well=old['minimum'],saddle=old['saddle']))
        mid=negative(a,setup,src,ident,m11,oldroots,section,report,save)
        if mid is None or mid['summary']['measured_reaction_sign']!=-1:
            report['status']='common_negative_section_unresolved_or_moved';save();return
        sources={(key,order):(f,f['index']) for (key,order),f in fields.items()}
        roots={}
        oldpair=dict(roots={name:{'C_mm':old[name]['C_mm']} for name in work.ROLES})
        for role in work.ROLES:
            history=dict(common_M13_middle=mid['sha'],steps=[],accepted_root=None)
            report['branches'][role]=history
            point,status=trace(a,setup,src,ident,role,mid,sources,oldpair,history,save)
            history['status']=status
            if point is not None:
                acc=history['accepted_root']
                require(acc['fixed_section']==6592 and acc['from_same_M13_middle']==mid['sha'] and
                        acc['source_state']==point['sha'],'Different measured M13 connected root')
                roots[role]=point
            save()
        if len(roots)==2:
            require(roots['saddle']['m']['C_mm']<roots['minimum']['m']['C_mm'],'Reversed radial roots')
            report['accepted_pair']=dict(common_M13_middle=mid['sha'],by_rule=response(roots,old,report['branches']))
            report['status']='two_measured_connected_M13_roots'
        else:report['status']='incomplete_M13_connected_pair'
        save()


measured_at_wall=work.measured.center.at_wall
if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
