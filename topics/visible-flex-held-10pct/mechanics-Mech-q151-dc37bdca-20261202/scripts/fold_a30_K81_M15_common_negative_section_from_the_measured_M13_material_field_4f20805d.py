"""Correct one common negative section at h=.00365 mm in the 30-degree K81/M15 material space."""
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a30_K81_M15_native_frame_and_embedded_material_border_4f20805d as frame
import fold_a90_M17_connected_roots_at_the_measured_M15_pair_thickness_4f20805d as larger

original = frame.original
branch, radial, require = original.branch, original.radial, original.require


def read_middle(a, p, reg, evidence, small, setup, keep, added, tmp):
    """Load both complete M13 parent coordinate/gradient/H records from the same physical archive."""
    point = evidence['interior'][-1]
    cursor = original.checked(a,p['M13_middle_members'])
    require(reg['archive'] == evidence['archive'] and point['force_sign'] == -1
            and point['G5_state'] == p['M13_negative'] and point['parent'] == evidence['original_middle'],
            'Different original negative section')
    field = frame.adapt(larger.material_field,[
        ("(65,15,90,.00218,'section','solved',order)","(81,13,30,.00365,'section','solved',order)"),
        ('x.shape==(6084,)','x.shape==(6600,)')])
    parents, records = {}, {}
    with TemporaryDirectory(dir=tmp) as scratch:
        path=Path(scratch)/'original.zip'
        original.work.storage.prior.receiver.archive_source.archive_download(reg['archive'],path)
        with ZipFile(path) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original material member')
            doc=evidence['report']
            data=z.read(doc['member'])
            require(len(data)==doc['bytes'] and sha256(data).hexdigest()==doc['sha256'] and
                    json.loads(z.read('identity.json'))==evidence['identity'], 'Different K81/M13 physical archive')
            actual=json.loads(data)['shared_middle']
            require(actual['G5_state']==point['G5_state'] and actual['parent_state']==point['parent'],
                    'Different common section in original M13 report')
            for order in (3,5):
                tag='G'+str(order)
                row=point['by_rule'][tag]
                where=Path(row['state']).parent.parent
                observed=cursor['latest_states'][str(where/'progress.json')]
                integral=cursor['source_cursors'][str(where/'states/blocks/full_section/index.json')]
                require(observed['checkpoint_sha256']==row['state_sha256']==actual['measurement']['by_rule'][tag]['state_sha256']
                        and observed['x_sha256']==row['x_sha256'] and row['index']==integral['sha256']
                        and sha256(z.read(str(where/'progress.json'))).hexdigest()==observed['progress_sha256'],
                        'Changed embedded material field or source index')
                base=field(a,z,tmp/'retained_sources',small,point,order,evidence['contract'],reg['archive'])
                m=base['m']
                require(m['reference_seed_h_mm']==.05 and m['parent']==observed['parent'] and
                        m['parent']['state_sha256']==(point['parent'] if order==3 else parents['middle',3]['sha']),
                        'Changed source parent before angular extension')
                x=base['x']
                y,proof=original.work.angular.embed(small[0],setup[0],x,30.)
                require(np.array_equal(y[keep],x) and not np.any(y[added]) and
                        np.max(abs(setup[0].gauge@y))<1e-8 and
                        np.max(abs(setup[1]+setup[2]@y-[point['C_mm'],0.]))<1e-8,
                        'Changed the original material displacement, pose, or amplitude')
                parents['middle',order]=dict(base,x=y,embedding=proof)
                records[tag]=dict(state=base['sha'],parent=m['parent'],x_M13=radial.digest(x),x_M15=radial.digest(y),
                    source_index=row['index'],source_blocks=integral['completed'],C_mm=point['C_mm'],
                    source_observables=row['source_observables'],embedding=proof)
    return parents,records


def initial_limits(well, left, evidence):
    require(well['common_negative']==left['common_negative']==evidence['interior'][-1]['G5_state']
            and well['contract']==left['contract']==evidence['contract'] and
            left['well_G5_state']==well['accepted_minimum']['G5_state'],
            'Different original connected families')
    measured=left['latest_measured_fixed_section']
    lower=measured['by_rule']['G5']
    upper=well['accepted_minimum']['by_rule']['G5']
    require(lower['state']==measured['state']==left['corrected_sections'][-1]['state']
            and measured['continuation_accepted'] and lower['k_N_per_mm']<0<upper['k_N_per_mm']
            and measured['C_mm']<evidence['interior'][-1]['C_mm']<upper['C_mm'],
            'Different original signed range for the common-section predictor')
    return dict(roots=dict(saddle=dict(by_rule=dict(G5=dict(C_mm=measured['C_mm'],k_N_per_mm=lower['k_N_per_mm']))),
                           well=dict(by_rule=dict(G5=upper))))


def frame_files(a,identity,model,D,L):
    """Register the matrix and coordinates already written by the original native-frame constructor."""
    folder=a.out/'reference_matrices'
    coord=folder/identity/'K81_M15_physical_coordinates.json'
    rec=json.loads(coord.read_bytes())
    require(rec['contract']==identity and rec['natural_sha256']==radial.digest(model._reference)
            and radial.sha(coord.with_suffix('.npz'))==rec['sha256'], 'Different saved M15 fixed coordinates')
    return dict(coordinate_index=str(coord.relative_to(a.out)),coordinate_index_sha256=radial.sha(coord),
                coordinate_npz_sha256=rec['sha256'],matrix_sha256=rec['natural_sha256'],
                D_sha256=radial.digest(D),L_sha256=radial.digest(L))


def run(a,p,tmp):
    require(all(radial.sha(a.base/path)==digest for path,digest in p['operators'].items()),
            'Different registered 30-degree material operators')
    reg=original.checked(a,p['M13_physical_registration'])
    physics=original.checked(a,reg['producer_request'])
    evidence=original.checked(a,p['M13_negative_receipt'])
    well=original.checked(a,p['M13_well'])
    left=original.checked(a,p['M13_left_measured_section'])
    ident=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['M13_negative'],
                                   reg['archive']['archive_sha256'],physics['native_archive']['archive_sha256']])
    require(evidence['native_frame']==physics['native_M13'] and (evidence['degree'],evidence['h_mm'],evidence['K'],
            evidence['M'],evidence['physical'],evidence['fixed_C_S'])==(30,.00365,81,13,6600,6592),
            'Different registered M13 geometry or wall')
    bounds=initial_limits(well,left,evidence)
    branch.bound(branch.restore,__file__=__file__)(a,ident,tmp)
    radial.save(a.out/'identity.json',dict(contract=ident,request_sha256=a.request_sha))
    small=frame.original_frame(a,physics,tmp)
    setup,keep,added,proof=frame.build(a,ident,small)
    model,_,_,L,D,grid,_=setup
    nat=frame_files(a,ident,model,D,L)
    signature=branch.nested.signature(dict(run=ident,role='native_K81_M15_plus24',h_mm=model.h,
        original=proof['natural_reference']['old_sha256'],keep=radial.digest(keep),add=radial.digest(added)))
    mi=Path('reference_matrices')/signature/'index.json'
    nat['matrix']=dict(member=str(mi),sha256=radial.sha(a.out/mi),dimension=model.size,matrix_sha256=nat['matrix_sha256'])
    a.target_h_mm=.00365
    original.space.k81.fold.wall(small[0],a.target_h_mm)
    original.space.k81.fold.wall(model,a.target_h_mm)
    fields,records=read_middle(a,p,reg,evidence,small,setup,keep,added,tmp)
    del small
    a.preferred_inner_read_target=2e-11
    a.fast_inner_steps=0
    a.force_target_N=1e-7
    a.solve_section=frame.solver(fields,keep,added)
    section=frame.adapt(original.previous.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M15_x']"),
        ('The actual M13 fixed section is incomplete','The actual M15 fixed section is incomplete')])
    source=dict(study=ident,K=81,M=15,angle_deg=30,physical_h_mm=a.target_h_mm,grid=grid,source=a.source_kernels,
                reference=nat['matrix_sha256'],fixed_section=nat['D_sha256'],radial_lift=radial.digest(L[:,0]))
    report=dict(contract=ident,h_mm=a.target_h_mm,degree=30,K=81,M=15,physical=model.size,fixed_C_S=D.shape[1],
                original_negative=p['M13_negative'],original_fields=records,original_source=reg['archive'],
                actual_frame=nat,native_border=proof,retained_indices=radial.digest(keep),added_indices=radial.digest(added),
                accepted_common_negative=None)
    def save():
        radial.save(a.out/'a30_K81_M15_measured_common_negative_section.json',report)
    save()
    with original.measured_at_wall(a,model,a.target_h_mm,ident):
        mid=original.trained.negative_section(a,setup,source,ident,fields['middle',5],bounds,section,report,save)
        if mid is not None and mid['summary']['measured_reaction_sign']==-1:
            current={}
            for order,n in ((3,328),(5,556)):
                tag='G'+str(order)
                row=mid['summary']['by_rule'][tag]
                member=Path(row['state'])
                index=member.parent/'blocks/full_section/index.json'
                h=json.loads((a.out/index).read_bytes())
                require(member.name==row['state_sha256']+'.npz' and radial.sha(a.out/member)==row['state_sha256']
                        and h['completed']==h['total']==n and row['fixed_section_dimensions']==7564
                        and row['fixed_section_positive'], 'Incomplete saved M15 negative section')
                current[tag]=dict(row,index=radial.sha(a.out/index))
            require(current['G5']['state_sha256']==mid['sha'] and
                    report['shared_middle']['G5_solver_parent']['state_sha256']==current['G3']['state_sha256'],
                    'Different G3/G5 common M15 predecessor')
            derivative=Path('common_M15_relaxed_amplitude_derivative.npz')
            branch.sweeps.write_npz(a.out/derivative,w=mid['w'])
            report['relaxed_amplitude_derivative']=dict(member=str(derivative),sha256=radial.sha(a.out/derivative),
                w_sha256=radial.digest(mid['w']),state=mid['sha'],x=radial.digest(mid['x']),
                fixed_section=nat['D_sha256'],radial_lift=radial.digest(L[:,0]))
            report['accepted_common_negative']=dict(C_mm=mid['m']['C_mm'],G5_state=mid['sha'],by_rule=current,
                force_interval_N=mid['summary']['measured_force_interval_N'])
            report['status']='measured common negative M15 section'
        else:
            report['status']='common M15 section unresolved or force interval not negative'
        save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
