"""Continue the 30-degree thinner K81 wall from its measured upper section and partial next source."""
import inspect
import json
from copy import copy
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_a30_K81_actual_neighbor_walls_from_first_local_center_4f20805d as physical
import fold_a45_M11_original_thin_upper_flank_from_source_block_230_4f20805d as storage
import read_a30_K81_two_measured_neighbor_walls_and_conditional_flanks_4f20805d as read

branch, center, radial, require = physical.branch, physical.center, physical.radial, physical.require
SOURCE = 'section-022'
PREVIOUS = 'section-021'


def continued_travel():
    original = physical.side.travel_to_flank
    travel = branch.bound(physical.side.roots.travel, inputs=physical.measured.inputs, section=physical.measured.section)
    code = inspect.getsource(original)
    edits = [
        ('    current = dict(middle, w=vectors[0])', '    current = previous'),
        ('    target = Cgoal\n    for i in range(1, 13):',
         '''    if (Cgoal-current["m"]["C_mm"])*sign > 0:
        target = Cgoal
    else:
        extent = current["m"]["C_mm"]-middle["m"]["C_mm"]
        target = float(np.clip(middle["m"]["C_mm"]+1.35*extent, .38*model.natural_C, 1.03*model.natural_C))
    for i in range(2, 13):'''),
        ('def travel_to_flank(a, setup, middle, vectors,', 'def travel_to_flank(a, setup, middle, previous,'),
    ]
    for before,after in edits:
        require(code.count(before)==1,'Different original measured flank traversal')
        code=code.replace(before,after)
    env=dict(original.__globals__,roots=SimpleNamespace(travel=travel))
    exec(compile(code,physical.side.__file__+'::original_upper_from_second_step','exec'),env)
    return env['travel_to_flank']


def run(a,p,tmp):
    require(all(radial.sha(a.base/name)==v for name,v in p['operators'].items()),'Different K81 source operator')
    archive=read.wall.registered(p['archive_registration'])
    request=read.wall.registered(archive['producer_request'])
    measured=read.previous.original_record(p['actual_readback'])
    accepted=read.wall.registered(p['measured_walls'])
    upper=accepted['by_side']['thinner']['upper_flank']
    require(archive['archive_sha256']==measured['producer']['archive_sha256'] and
            measured['controls']['h_mm']==request['target_h_mm'] and request['relative_wall']==.99 and
            measured['measured_minimum']['measured_reaction_sign']==-1 and
            set(measured['flanks'])=={'lower_C'} and upper['G3_operator']['completed']==95 and
            upper['G3_operator']['total']==328 and upper['G5_operator'] is None,
            'Different negative minimum, accepted lower flank or original upper source')
    a0=copy(a)
    a0.request=a.base/archive['producer_request'][0]
    a0.request_sha=archive['producer_request'][1]
    # This archive restore copies complete Cartesian chunks and numerical checkpoints verbatim.
    saved,identity=storage.copy_original(a0,tmp,archive,measured)
    contract=branch.nested.signature([a0.request_sha,radial.sha(Path(physical.__file__)),request['side'],request['parent_state_sha256']])
    require(contract==saved['contract']==identity['contract'] and identity['request_sha256']==a0.request_sha and
            saved['minimum']==measured['measured_minimum'] and set(saved['positive_flanks'])=={'lower_C'} and
            saved['parent']==request['parent_state_sha256'],'Different original continuation')
    if a.resume:
        run,attempt,case,_,_=a.resume.split('/')
        mf=json.loads((a.base/'results/runs'/run/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        require(mf['script_sha256']==radial.sha(Path(__file__)) and a.request_sha in mf['job']['args'],
                'Different continuation request')
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',identity)
    setup,reg=physical.frame(a0,request,tmp)
    model,off,A,L,D,grid,rules=setup
    old=saved['source']
    require((old['K'],old['M'],old['angle_deg'])==(81,9,30) and old['source']==a0.source_kernels and
            old['fixed_section']==measured['current_D'] and old['radial_lift']==measured['current_L'] and
            reg['reference_sha256']==saved['finite_space_registration']==radial.digest(model._reference) and
            D.shape==(4656,4648) and L.shape==(4656,2),'Different K81 material chart or natural source')
    src=dict(old,native_grid=grid,fixed_section=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    a0.target_h_mm=request['target_h_mm']
    a0.preferred_inner_read_target=2e-11
    shared=physical.tracked.shared
    rebase=branch.bound(shared.partial,field=physical.tracked.field,HERE=Path(__file__))
    factory=branch.bound(physical.side.roots.make_section_solver,
                         section=physical.measured.section,branch=branch,adequate_section_read=center.section_read)
    solve=factory()
    def current_section(args,setup,source,contract,role,order,mode,parent,C):
        folder=args.out/'points'/role/('G'+str(order))
        pointer=folder/'progress.json'
        old_fast=args.fast_inner_steps
        try:
            if pointer.is_file():
                record=json.loads(pointer.read_bytes())
                if record['status']=='assembling_source_section':
                    expected=None
                    if role==SOURCE and order==3 and not a.resume and record['checkpoint_sha256']==upper['checkpoint_sha256']:
                        expected=upper['G3_operator']
                    rebase(args,setup,source,folder,role,order,record,expected)
                    args.fast_inner_steps=0
            return solve(args,setup,source,contract,role,order,mode,parent,C)
        finally:
            args.fast_inner_steps=old_fast
    a0.solve_section=current_section
    with center.at_wall(a0,model,a0.target_h_mm,contract):
        def source_field(role,tag):
            r=measured['original_physical_cursors'][f'points/{role}/{tag}/progress.json']
            path=f"points/{role}/{tag}/states/{r['checkpoint_sha256']}.npz"
            return physical.tracked.field(a0,path,r['checkpoint_sha256'],setup)
        mid=saved['local_minimum_steps'][-1]
        middle,_=source_field('force-minimum-1','G5')
        prev,witness=source_field(PREVIOUS,'G5')
        center.fold.trusted_parent(middle['m'])
        center.fold.trusted_parent(prev['m'])
        require(middle['sha']==mid['by_rule']['G5']['state_sha256'] and prev['sha']==upper['parent']['state_sha256']
                and mid['measured_reaction_sign']==-1,'Different measured source on the high flank')
        first=saved['flank_steps']['upper_C'][0]
        link=first['local_continuation']
        require(link['source_path']==PREVIOUS and link['parent_checkpoint']==middle['sha'] and
                link['oriented_actual_increment']>0 and link['correction_to_predictor_ratio']<=1. and
                first['continuation_accepted'] and
                first['measurement']['by_rule']['G5']['state_sha256']==prev['sha'],
                'The first upper step does not descend from the original negative minimum')
        index=a.out/'points'/PREVIOUS/'G5/states/blocks/full_section/index.json'
        w,vh,replay=center.responses(index,prev,setup)
        prev['w']=w
        if not a.resume:
            pending,pending_witness=source_field(SOURCE,'G3')
            idx=a.out/'points'/SOURCE/'G3/states/blocks/full_section/index.json'
            require(pending['sha']==upper['checkpoint_sha256'] and pending['m']['parent']==upper['parent'] and
                    pending['m']['C_mm']==upper['trial_C_mm'] and pending['m']['h_mm']==a0.target_h_mm and
                    pending['m']['profile_contract']==contract and pending['m']['status']=='assembling_source_section' and
                    radial.sha(idx)==upper['G3_operator']['sha256'],'Different original second upper step')
            radial.save(a.out/'K81_retained_upper_source.json',dict(original_first_upper=prev['sha'],
                first_witness=witness,original_H_response=replay,pending_state=pending['sha'],pending_witness=pending_witness,
                original_95_blocks=upper['G3_operator'],original_source=old,current_source=src))
        gamma=mid['local_curvature']['G5']['k_C']['richardson']
        amplitude=np.sqrt(-2.*mid['by_rule']['G5']['relaxed_force_N']/gamma)
        goal=float(np.clip(mid['C_mm']+1.35*amplitude,.38*model.natural_C,1.03*model.natural_C))
        target=goal if goal>prev['m']['C_mm'] else float(np.clip(mid['C_mm']+1.35*(prev['m']['C_mm']-mid['C_mm']),
                                                .38*model.natural_C,1.03*model.natural_C))
        next_C=prev['m']['C_mm']+float(np.clip(target-prev['m']['C_mm'],-.03*model.natural_C,.03*model.natural_C))
        require(next_C==upper['trial_C_mm'],'Different signed second step')
        saved['flank_steps']['upper_C']=[first]
        saved['upper_continuation_source']=src
        output=a.out/'measured_wall_side.json'
        def save():
            radial.save(output,saved)
        save()
        try:
            new=continued_travel()(a0,setup,middle,prev,src,contract,goal,'upper_C',saved,save)
            if new is not None:
                saved['positive_flanks']['upper_C']={k:new[k] for k in
                    ('h_mm','C_mm','measured_force_interval_N','measured_slope_interval_N_per_mm')}
                saved['status']='connected_negative_minimum_and_two_measured_positive_flanks'
        finally:
            save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
