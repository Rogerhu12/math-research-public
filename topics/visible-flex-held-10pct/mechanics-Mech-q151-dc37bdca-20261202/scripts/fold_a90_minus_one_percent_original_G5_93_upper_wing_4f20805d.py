"""Continue only the high-amplitude flank of the measured ninety-degree 0.99 wall."""
import json
import shutil
import time
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import fold_a90_measured_neighbor_wall_sides_4f20805d as side
import fold_source_blocks_4f20805d as blocks
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives

branch, radial, center, cp, require = side.branch, side.radial, side.center, side.cp, side.require
ENTRY = Path(__file__)
REG = ['parameters/fold_a90_minus_one_percent_original_G5_93_upper_wing_4f20805d.json',
       '101e66adce49abfeb817794034c981a939d3f16f472b44ec3cf3aec6ce16987ad']
ROLE = 'section-021'
MINIMUM = 'force-minimum-1'


def copy_members(a, tmp, reg, read):
    archive = tmp/'thinner_wall.zip'
    archives.archive_download(reg, archive)
    cursors = read['latest_physical_states']
    with ZipFile(archive) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original numerical member')
        for name, row in dict(read['original_documents'], **cursors).items():
            raw = z.read(name)
            require(len(raw) == row['bytes'] and archives.digest(raw) == row['sha256'],
                    'Different original numerical record '+name)
        report = json.loads(z.read('measured_wall_side.json'))
        material = json.loads(z.read('material_registration.json'))
        identity = json.loads(z.read('identity.json'))
        require(identity['contract'] == report['contract'] and identity['request_sha256'] == a.request_sha,
                'Different original numerical source')
        for name in z.namelist():
            path = Path(name)
            point=(len(path.parts)>=3 and path.parts[0]=='points' and path.parts[1] in (MINIMUM,ROLE))
            reference=(len(path.parts)>1 and path.parts[0]=='reference_matrices')
            if name.endswith('/') or not (point or reference):
                continue
            require('..' not in path.parts and not path.is_absolute(), 'Unexpected numerical member')
            dest = a.out/path
            dest.parent.mkdir(exist_ok=True, parents=True)
            with z.open(name) as inp, dest.open('wb') as out:
                shutil.copyfileobj(inp,out,4*1024*1024)
            if dest.suffix=='.npz' and len(dest.stem)==64:
                require(radial.sha(dest)==dest.stem,'Different archived numerical array '+name)
    archive.unlink()
    return report, material, identity


def field(a, read, role, order):
    folder = a.out/'points'/role/('G'+str(order))
    pointer = json.loads((folder/'progress.json').read_bytes())
    file = folder/pointer['checkpoint_file']
    x, m, evidence = cp.load_state(file, pointer['checkpoint_sha256'], side.fold.SCHEMA, a.plan_sha)
    require(m['x_sha256']==pointer['x_sha256']==radial.digest(x) and m['order']==order and
            m['status']==pointer['status'] and m['C_mm']==pointer['C_mm'] and m['h_mm']==read['controls']['h_mm'],
            'Incompatible fixed-wall field')
    return dict(x=x, m=m, sha=pointer['checkpoint_sha256'], member=str(file.relative_to(a.out))), evidence


def check_frame(a, setup, material, state, evidence, original_source):
    model, off, A, L, D, _, rules = setup
    m = state['m']
    require(m['axes']==rules[m['order']].meta and m['source_sha256']==a.source_kernels and
            m['profile_contract']==original_source['study'] and model.size==3744 and D.shape==(3744,3736),
            'Changed physical chart, wall operator or integration rule')
    old_rows = np.vstack((evidence['gauge'],evidence['control_rows']))
    new_rows = np.vstack((model.gauge,A))
    require(old_rows.shape == new_rows.shape == (8,3744), 'Different physical rows')
    oldQ, oldT = np.linalg.qr((old_rows/np.linalg.norm(old_rows,axis=1)[:,None]).T,mode='reduced')
    newQ, newT = np.linalg.qr((new_rows/np.linalg.norm(new_rows,axis=1)[:,None]).T,mode='reduced')
    error = max(np.linalg.norm(oldQ-newQ@(newQ.T@oldQ),ord=2),np.linalg.norm(newQ-oldQ@(oldQ.T@newQ),ord=2))
    current=json.loads((a.out/'material_registration.json').read_bytes())
    keys=('retained','active_indices','added_physical_labels','old_seed_labels','natural_h_mm','natural_source','reference_sha256')
    require(all(material[k]==current[k] for k in keys) and
            current['reference_sha256']==radial.digest(model._reference) and
            np.linalg.matrix_rank(oldT)==np.linalg.matrix_rank(newT)==8 and error<=1e-9 and
            np.max(abs(old_rows@D))<1e-8 and np.max(abs(old_rows@L-np.vstack((np.zeros((6,2)),np.eye(2)))))<1e-8 and
            cp.max_relative(evidence['control_rows'],A)<=1e-10 and cp.max_relative(evidence['gauge'],model.gauge)<=1e-9,
            'Different controls, pose, native material basis or physical reference matrix')
    witness = branch.inputs.physical_witness(model,state['x'],dict(m=m,e=evidence),model._reference@cp.reference_probes(model.size))
    return dict(common_row_projector_error=float(error),reference_sha256=current['reference_sha256'],physical_witness=witness)


def partial_probe(a, setup, state, original_source, current_source, expected):
    model, _, _, L, D, _, rules=setup
    folder=a.out/'points'/ROLE/'G5'/'states/blocks/full_section'
    pointer=folder/'index.json'
    doc=json.loads(pointer.read_bytes())
    x=state['x']
    m=state['m']
    directions=[m['fixed_section_D_sha256'],m['one_mm_radial_lift_sha256']]
    rule=rules[5]
    terms=blocks.spans(rule)
    make=lambda source,ids: branch.nested.signature(dict(source=source,material=rule.meta,h_mm=model.h,
                        x_sha256=radial.digest(x),directions=ids,phase='full_section',blocks=len(terms)))
    current_ids=[radial.digest(D),radial.digest(L[:,0])]
    previous=doc['contract_sha256']
    target=make(current_source,current_ids)
    require(doc['phase']=='full_section' and doc['total']==len(terms)==556 and
            0<doc['completed']<=556 and previous==make(original_source,directions),
            'Field, numerical prefix or original integration contract changed')
    if expected is not None:
        require(radial.sha(pointer)==expected['sha256'] and doc['completed']==expected['completed']==93,
                'The actual 93-block source prefix was not restored')
    audit=dict(original_contract=previous,current_contract=target,original_D_L=directions,current_D_L=current_ids,
               retained_cartesian_blocks=doc['completed'],recomputed_validation_probe_blocks=0)
    if target==previous:
        return audit
    # The accumulated Cartesian H, forces, energies, extrema and past analytic-HVP
    # error remain in their original basis. Only the two FD products depend on D.
    cp.atomic_json(folder/'original_prefix.json',doc)
    members=dict(doc['members'])
    if directions[0]!=current_ids[0]:
        v=np.arange(1,D.shape[1]+1)
        Z=np.column_stack((np.sin(v*.713),np.cos(v*.439)))
        Z/=np.linalg.norm(Z,axis=0)
        probes=D@Z
        fd=np.zeros((len(x),2))
        for chart,side_id,part in terms[:doc['completed']]:
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Original physical prefix retained during finite-difference replay')
            q=radial.SplitQuadrature(model,blocks.ChartBlock(rule,chart,side_id,part),False)
            (shell,j0,sign),=q.blocks()
            for j,d in enumerate(probes.T):
                fd[:,j]+=(shell.energy_gradient(x+1e-4*d)[1]-shell.energy_gradient(x-1e-4*d)[1])/(2e-4)
        temp=folder/'current_coordinate_fd.tmp.npz'
        np.savez_compressed(temp,values=fd.ravel())
        h=radial.sha(temp)
        temp.replace(folder/(h+'.npz'))
        members['probe_fd']=[dict(file=h+'.npz',sha256=h,start=0,stop=fd.size)]
        audit['recomputed_validation_probe_blocks']=doc['completed']
    cp.atomic_json(pointer,dict(doc,contract_sha256=target,members=members,previous_members=doc['members']))
    audit['derived_index_sha256']=radial.sha(pointer)
    return audit


def run(a, plan, tmp):
    reg=center.physical.verified(a,REG)
    require(reg['physical_request'][1]==a.request_sha and Path(reg['physical_request'][0]).name==a.request.name and
            all(radial.sha(a.base/n)==h for n,h in {**reg['operators'],**plan['operators']}.items()),
            'Changed fixed-wall source')
    read=center.physical.verified(a,reg['measured_read'])
    require(reg['archive_sha256']==read['producer']['archive_sha256'] and read['controls']['ratio']==.99 and
            read['measured_minimum']['measured_reaction_sign']==-1 and set(read['flanks'])=={'lower_C'} and
            read['flanks']['lower_C']['measured_reaction_sign']==1, 'Different negative minimum or connected low wing')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(side.__file__)),'thinner',plan['parent_state_sha256']])
    report, material, identity=copy_members(a,tmp,reg,read)
    require(report['contract']==contract, 'Different original target wall')
    original=dict(report['source'])
    first=True
    if a.resume:
        branch.bound(branch.restore,__file__=str(ENTRY))(a,contract,tmp)
        run_id,attempt,case,_,_=a.resume.split('/')
        parent=a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)
        mf=json.loads((parent/'run.json').read_bytes())
        extra=['upper_wing_live_source.json']
        root,_=branch.inputs.fetch.fetch_members(a,a.resume,extra,tmp)
        f=root/extra[0]
        require(radial.sha(f)==mf['outputs'][extra[0]]['sha256'],'Different execution source checkpoint')
        live=json.loads(f.read_bytes())
        require(live['study']==contract,'Different resumed wall')
        original=live
        first=False
    radial.save(a.out/'identity.json',identity)
    setup, registration=center.frame(a,plan,tmp)
    model,off,A,L,D,raw,rules=setup
    a.target_h_mm=plan['target_h_mm']
    require(a.target_h_mm==report['target_h_mm']==read['controls']['h_mm'] and
            report['minimum']==read['measured_minimum'] and original['source']==a.source_kernels and
            original['angle_deg']==90 and original['K']==65 and original['M']==9,
            'The fixed-wall model identity changed')
    current=dict(original,fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    radial.save(a.out/'upper_wing_live_source.json',original)
    middle,e_middle=field(a,read,MINIMUM,5)
    side.fold.trusted_parent(middle['m'])
    middle_idx=a.out/'points'/MINIMUM/'G5/states/blocks/full_section/index.json'
    mid=report['local_minimum_steps'][-1]
    require(middle['sha']==mid['by_rule']['G5']['state_sha256'] and
            radial.sha(middle_idx)==read['local_sections'][-1]['by_rule']['G5']['source_index_sha256'],
            'Different measured central field or full Hessian')
    a.preferred_inner_read_target=2e-11
    solver=branch.bound(side.roots.make_section_solver,adequate_section_read=center.section_read)()
    def resume_section(args,setup,source,contract,role,order,mode,seed,target):
        fixed=args.fast_inner_steps
        if role==ROLE and order==5 and (args.out/'points'/role/'G5/progress.json').exists():
            args.fast_inner_steps=0
        try:
            return solver(args,setup,source,contract,role,order,mode,seed,target)
        finally:
            args.fast_inner_steps=fixed
    a.solve_section=resume_section
    dest=a.out/'measured_wall_side.json'
    save=lambda:radial.save(dest,report)
    report['flank_steps']['upper_C']=[]
    with center.at_wall(a,model,a.target_h_mm,contract):
        fcheck=check_frame(a,setup,material,middle,e_middle,report['source'])
        w,vh,proof=center.responses(middle_idx,middle,setup)
        stage,e=field(a,read,ROLE,5)
        fcheck['upper_state']=check_frame(a,setup,material,stage,e,original)
        if stage['m']['status']=='assembling_source_section':
            # A later checkpoint can have moved to another x. In that case a previous
            # accumulator at another x must never be promoted to its new source.
            idx=a.out/'points'/ROLE/'G5/states/blocks/full_section/index.json'
            if idx.exists():
                hdr=json.loads(idx.read_bytes())
                m=stage['m']
                physical_ids=[m['fixed_section_D_sha256'],m['one_mm_radial_lift_sha256']]
                requested=branch.nested.signature(dict(source=original,material=rules[5].meta,h_mm=model.h,
                    x_sha256=m['x_sha256'],directions=physical_ids,phase='full_section',blocks=556))
                require(hdr['contract_sha256']==requested,'Previous accumulator is not for the actual field and source')
                expected=read['latest_physical_states'][str(idx.relative_to(a.out))] if first else None
                fcheck['partial_source']=partial_probe(a,setup,stage,original,current,expected)
        radial.save(a.out/'upper_wing_live_source.json',current)
        radial.save(a.out/'original_negative_minimum_and_upper_wing_resume.json',
                    dict(archive_sha256=reg['archive_sha256'],frame=fcheck,measured_center_replay=proof,
                         absent_G5_at_original_cursor=463))
        amplitude=np.sqrt(-2.*mid['by_rule']['G5']['relaxed_force_N']/mid['local_curvature']['G5']['k_C']['richardson'])
        goal=float(np.clip(mid['C_mm']+1.35*amplitude,.38*model.natural_C,1.03*model.natural_C))
        first_C=mid['C_mm']+float(np.clip(goal-mid['C_mm'],-.03*model.natural_C,.03*model.natural_C))
        require(first_C==read['latest_physical_states']['points/section-021/G5/progress.json']['C_mm'],
                'Different high-amplitude flank predictor')
        save()
        try:
            flank=side.travel_to_flank(a,setup,middle,(w,vh),current,contract,goal,'upper_C',report,save)
            if flank is not None:
                report['positive_flanks']['upper_C']={k:flank[k] for k in ('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')}
                report['status']='connected_negative_minimum_and_two_measured_positive_flanks'
        finally:
            save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
