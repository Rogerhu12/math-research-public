"""Read the four saved fields at each phase using the same measured H.1 natural basis."""
from copy import copy
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import read_H010_fixed45_iteration80_with_original_natural_blocks_and_physical_rows_4f20805d as fixed

original,shared,curve = fixed.original,fixed.shared,fixed.curve
radial,require = fixed.radial,fixed.require
original_read = original.run


def sixty(a,p,tmp,frame,first_request):
    idx=curve.inputs.document(a,p['index_60'])
    formal=curve.inputs.document(a,p['formal_60'])
    plan=curve.inputs.document(a,idx['curve_plan'])
    expected={0:80,2:80,3:80,4:19}
    require(idx['selected_controls']==[0,2,3,4,5,24] and idx['recovered_stationary_controls']==[] and
            idx['archive']==formal['original_physical_archive'] and formal['angle_deg']==60 and
            [(r['index'],r['saved_corrector']['iteration']) for r in formal['controls'] if r['saved_corrector']]==list(expected.items()) and
            plan['body']=='H010' and plan['h_mm']==.1 and plan['degree']==60 and
            plan['own_material_plan']==first_request['own_material_plan'],
            'Different own material, selected controls or actually saved iterations at 60 degrees')
    old,model,_,rules,_,_,D,W,_,record=frame
    off,A=model.projected_equator(np.deg2rad(60.))
    old_off,old_A=old.projected_equator(np.deg2rad(60.))
    zero,B=model.projected_equator(0.)
    angle=np.deg2rad(120.)
    R=np.array([[np.cos(angle),np.sin(angle)],[-np.sin(angle),np.cos(angle)]])
    require(D.shape==(3045,3037) and W.shape==(3045,3039) and np.max(abs(A[:,:3009]-old_A))<1e-9 and
            np.max(abs(off-old_off))<1e-9 and np.max(abs(A-R@B))<1e-9 and np.max(abs(off-R@zero))<1e-9 and
            np.max(abs(A@D))<1e-8, 'Different fixed physical section at 60 degrees')
    a.plan_dir=Path(p['index_60']['path']).parent
    spec=idx['sources']['G3']
    pack=tmp/'original_60.zip'
    shared.received.source.archive_download(idx['archive'],pack)
    result=dict(archive=idx['archive'],h_mm=.1,degree=60,controls={},original_accepted_steps=expected,
                original_contract=idx['contract'],fixed_basis_sha256=radial.digest(D),new_material_integrations=0,
                new_nonlinear_iterations=0)
    try:
        with ZipFile(pack) as z:
            reg=idx['original_identity']
            ident=json.loads(original.archive.raw(z,reg['member'],reg['sha256'])[0])
            sig=ident['inputs']
            require(ident['contract']==idx['contract']==original.archive.signature(sig) and
                    sig['old_reference']==idx['natural_reference']==radial.digest(old._reference) and
                    sig['midpoint_transform']==idx['midpoint_transform']==record['material_chart']['transformation_sha256'] and
                    sig['source_rules']==[rule.meta for rule in rules],'Different 60 degree source rules or checked reference')
            b,_=original.archive.arrays(z,spec['member'],spec['sha256'])
            with b:
                require(int(b['done'])==spec['total']==spec['completed']==328 and str(b['contract'])==spec['contract'] and
                        b['added_work'].shape==(6,60) and b['missing_old_g'].shape==(6,2985),
                        'Different six original G3 forces')
                bank={k:b[k].copy() for k in ('missing_old_g','added_work')}
            for i,steps in expected.items():
                history=fixed.physical.translate(original.history_rows,[
                    ('len(rows)==80','len(rows)==observed_steps')],observed_steps=steps)
                reader=fixed.physical.translate(original.read_control,[
                    ("current['iteration']==80","current['iteration']==observed_steps"),
                    ("int(b['iteration'])==80","int(b['iteration'])==observed_steps"),
                    ("rec['field']['iteration']==80","rec['field']['iteration']==observed_steps"),
                    ("r['iteration']==79","r['iteration']==observed_steps-1"),
                    ("sampled['80']","sampled[str(observed_steps)]")],observed_steps=steps,history_rows=history)
                result['controls'][str(i)]=reader(a,z,idx,i,idx['archive']['archive_sha256'],
                    bank,D,model,A,off,plan['C0_mm'])
                curve.save_summary(a.out/'four_saved_residuals_and_accepted_searches.json',result)
    finally:
        pack.unlink(missing_ok=True)


def run(a,p,tmp):
    require(radial.sha(Path(fixed.__file__))==p['row_reader_sha256'], 'Different physical frame reader')
    fortyfive=curve.inputs.document(a,p['request_45'])
    frame=[]
    original_model=curve.model_and_frames
    def keep(*args):
        value=original_model(*args)
        require(len(frame)==0 and args[-2:]==(45,.1),'Duplicate or different H.1 natural reference')
        frame.append(value)
        return value
    def both(args,request,root):
        b=copy(args);b.out=args.out/'45';b.out.mkdir(exist_ok=True)
        with patch.object(curve,'model_and_frames',keep):
            original_read(b,request,root)
        (root/'original_241.zip').unlink(missing_ok=True)
        reg=shared.document(args,request['original_reader_plan'])
        window=shared.document(args,reg['original_window'])
        curve_plan=curve.inputs.document(args,window['original_curve_plan'])
        b=copy(args);b.out=args.out/'60';b.out.mkdir(exist_ok=True)
        sixty(b,p,root,frame[0],curve_plan)
    with patch.object(original,'run',both):
        fixed.run(a,fortyfive,tmp)


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
