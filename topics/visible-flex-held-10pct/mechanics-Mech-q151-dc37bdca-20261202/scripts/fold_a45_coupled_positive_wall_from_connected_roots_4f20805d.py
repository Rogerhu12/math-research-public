"""Use the measured 48-ring 45-degree pair and its own intermediate physical section to locate a local fold."""
import inspect
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import fold_a90_connected_pair_actual_center_4f20805d as core
import fold_a45_h00285_connected_root_inputs_4f20805d as material

section,branch,fold,cp,radial,require=material.section,material.branch,material.fold,material.cp,material.radial,material.require


def frame(a,p,tmp):
    original=material.checked(a,p['connected_minimum_plan'])
    require(original['role']=='minimum' and
            all(radial.sha(a.base/n)==s for n,s in original['operators'].items()),
            'Different registration of the 45-degree positive-wall branch')
    def recover_responses(index,state,setup):
        m=state['m']
        record=json.loads(index.read_bytes())
        require(m['order']==5 and record['phase']=='full_section' and record['total']==556 and
                m['latest_observation']['x_sha256']==radial.digest(state['x']),
                'Different 45-degree source field at the common starting amplitude')
        w,vh,proof=core.responses(index,state,setup)
        a.actual_45_responses=(w,vh,proof)
        return w,proof
    recover=branch.bound(material.recover,direction=recover_responses)
    setup,reg,middle,_=recover(a,original,tmp)
    model,_,_,_,D,_,_=setup
    require(model.size==3744 and D.shape==(3744,3736) and reg['natural_h_mm']==.034 and
            a.angle==45 and a.target_h_mm==.00285,'Different original 48-ring material chart')
    a.actual_45_middle=middle
    a.reference_whitening_error=reg['complete_natural_whitening_inf']
    return setup,reg


def seed(a,p,tmp,setup):
    pair=material.checked(a,p['pair'])
    middle=a.actual_45_middle
    model,off,A,L,D,raw,rules=setup
    sad,well=pair['roots']['saddle'],pair['roots']['minimum']
    m=middle['m']
    require(middle['sha']==p['seed_state'] and pair['angle_deg']==45 and pair['h_mm']==m['h_mm']==.00285 and
            sad['common_starting_checkpoint']==well['common_starting_checkpoint']==middle['sha'] and
            sad['common_starting_field']==well['common_starting_field']==m['x_sha256'] and
            sad['C_mm']<m['C_mm']<well['C_mm'] and sad['measured_relaxed_k_interval_N_per_mm'][1]<0<
            well['measured_relaxed_k_interval_N_per_mm'][0] and pair['barrier']['G5']['saddle_minus_well_J']>0,
            'The two 45-degree roots do not share this actual intermediate state')
    run,attempt,case,art,zipsha,member=middle['member'].split('/',5)
    index=tmp/(run+'-'+case)/Path(member).parents[1]/'states/blocks/full_section/index.json'
    coverage=m['source_block_coverage']['full_section']
    require(m['axes']==rules[5].meta and m['order']==5 and coverage['completed_blocks']==556 and
            radial.sha(index)==coverage['index_sha256'] and radial.digest(middle['x'])==m['x_sha256'] and
            np.max(abs(off+A@middle['x']-[m['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@middle['x']))<1e-8,
            'Different G5 middle tangent or physical controls')
    vec=a.actual_45_responses
    audit=json.loads((a.out/'connected_seed.json').read_bytes())
    require(vec[2]['H_sha256']==audit['actual_G5_full_tangent']['H_sha256'],
            'Different native 45-degree material tensor')
    return middle,vec,dict(source=middle['member'],point=m['latest_observation'],physical_witness=audit['witness'],
        saved_full_tangent=vec[2],field_hessian_recomputed=False,source_pair=p['pair'],
        measured_source_material=pair['material'])


def main():
    make=branch.bound(core.roots.make_section_solver,section=section,branch=branch)
    roots=SimpleNamespace(make_section_solver=make)
    text=inspect.getsource(core.run)
    marker='K=65,M=9,angle_deg=90,native_grid=raw'
    require(text.count(marker)==1,'The coupled source-identity declaration changed')
    text=text.replace(marker,'K=65,M=9,angle_deg=45,native_grid=raw')
    env=dict(core.run.__globals__,__file__=__file__,section=section,branch=branch,fold=fold,roots=roots,
             frame=frame,seed=seed)
    exec(compile(text,core.__file__+'::measured_45_wall','exec'),env)
    branch.bound(branch.main,__file__=__file__,run=env['run'])()


if __name__=='__main__':main()
