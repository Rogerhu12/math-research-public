"""Keep the 6084-coordinate M15 model and add the complete angular orders 16 and 17."""
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

import fold_a90_M15_actual_connected_pair_from_measured_material_work_4f20805d as old
import fold_a90_M15_retained_M13_and_new_modes_4f20805d as m15

translate=m15.adapters.translated
native=m15.natural
require,radial,branch=old.require,old.radial,old.branch


def m15_frame(a,p,tmp,expected):
    read=lambda pair:old.center.physical.verified(a,pair)
    registration=read(p['M15_request'])
    work=old.material.work
    work_plan=read(registration['M15_work_request'])
    original=read(work_plan['original_physics'])
    m13_pair=read(work_plan['measured_M13_pair'])
    require(all(radial.sha(a.base/k)==v for k,v in original['operators'].items()) and
            all(radial.sha(a.base/k)==v for k,v in registration['operators'].items()) and
            all(radial.sha(a.base/k)==v for k,v in work_plan['operators'].items()),
            'Different source operators for the original angular spaces')
    ident=branch.nested.signature([registration['M15_work_request'][1],radial.sha(Path(work.__file__)),work_plan['measured_M13_pair']])
    outer=a.out
    with TemporaryDirectory(dir=tmp) as directory:
        local=Path(directory);a.out=local/'original_frame';a.out.mkdir()
        try:
            small=old.previous.data.inputs(a,original,local)[5]
            require(small[4].shape==(5304,5296),'Different M13 native section')
            work.fold.wall(small[0],.024)
            measured,_=old.material.read_work(a,registration,local,small[0],m13_pair,ident)
            setup,keep,add,proof=m15.build(a,ident,small)
            require(proof['fixed_basis_sha256']==expected['fixed_basis_sha256']==radial.digest(setup[4])
                    and proof['lift_sha256']==expected['lift_sha256']==radial.digest(setup[3])
                    and proof['natural_reference']['new_sha256']==expected['natural_reference']['new_sha256']==radial.digest(setup[0]._reference)
                    and measured['native']['retained_indices_sha256']==expected['retained_indices_sha256']==radial.digest(keep)
                    and len(add)==780 and setup[4].shape==(6084,6076),'Different measured M15 natural frame')
            return setup
        finally:
            a.out=outer


def build(a,identity,prior):
    shell=translate(native.shell_at_M11,[
        ('base.M==9','base.M==15'),('base.size==3720','base.size==6060'),
        ('old.size==3744','old.size==6084'),('(19,65,3)','(31,65,3)'),
        ('angular.build(base,11)','angular.build(base,17)'),('model.M=11','model.M=17'),
        ('19*65*3,23*65*3','31*65*3,35*65*3'),
        ('model.size==4524 and len(kept)==3744','model.size==6864 and len(kept)==6084'),
        ('audit_new_jets(higher,9)','audit_new_jets(higher,15)')])
    metric=translate(native.native_border,[
        ('(3744,3744)','(6084,6084)'),("'native_M11_plus24'","'native_M17_plus24'"),
        ('rectangle(model,tensor,19)','rectangle(model,tensor,31)'),
        ('rectangle(model,tensor.swapaxes(-1,-2),19)','rectangle(model,tensor.swapaxes(-1,-2),31)'),
        ('retained=3744','retained=6084')])
    produce=translate(native.build,[
        ("'M11_physical_coordinates.npz'","'M17_physical_coordinates.npz'"),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(6864,6856) and L.shape==(6864,2)'),
        ('D[added,:3736]','D[added,:6076]'),('D.shape==(4524,4516) and err','D.shape==(6864,6856) and err')],
        shell_at_M11=shell,native_border=metric)
    setup,keep,add,proof=produce(a,identity,prior)
    require(np.array_equal(setup[4][keep,:6076],prior[4]) and not np.any(setup[4][add,:6076])
            and len(add)==780,'The retained M15 fixed section changed')
    return setup,keep,add,proof


def incremental_basis(basis):
    run=getattr(incremental_basis,'project',None)
    if run is None:
        run=translate(m15.adapters.nested.incremental_basis,[
            ('(23,65,3)','(35,65,3)'),('[:,19:23,:]','[:,31:35,:]'),('[:,19:23]','[:,31:35]'),
            ('(9,32,1),(18,64,2)','(15,32,1),(30,64,2)'),('19*65*3+i','31*65*3+i')])
        incremental_basis.project=run
    return run(basis)


def solver(fields,keep,added):
    from types import SimpleNamespace
    border=old.previous.border
    before=('expected_ids=np.array([23*65*3+i for i in (0,14,15,38)]+\n'
            '                          [(m*65+k)*3+j for m,k,j in ((0,0,0),(11,32,1),(22,64,2))])')
    after=before.replace('23*65','31*65').replace('11,32','15,32').replace('22,64','30,64')
    full=translate(border.bordered,[
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524',
         'len(x)==6864 and D.shape==(6864,6856) and len(keep)==6084'),
        ("full_arrays(parent['index'],4524)", "full_arrays(parent['index'],6084)"),
        (before,after),('prior.new.incremental_basis(view.basis)','larger.incremental_basis(view.basis)'),
        ('cross.rectangle(view,t,23)','cross.rectangle(view,t,31)'),
        ('cross.rectangle(view,t.swapaxes(-1,-2),23)','cross.rectangle(view,t.swapaxes(-1,-2),31)'),
        ("proof.update(M11_source=parent['sha'],M11_index=radial.sha(parent['index'])",
         "proof.update(M15_source=parent['sha'],M15_index=radial.sha(parent['index'])"),
        ('original M11 plus measured M13 columns','original M15 plus measured M17 columns'),
        ('selected_M13_action_relative=action_error','selected_M17_action_relative=action_error'),
        ("answer[0]['retained_M11_block']=proof","answer[0]['retained_M15_block']=proof")],
        larger=SimpleNamespace(incremental_basis=incremental_basis))
    factory=translate(border.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=65,M=17,angle_deg=90'"),
        ('M13/F15 retaining the 24 measured F5 displacements','M17/F15 retaining the 24 measured F5 displacements')],
        bordered=full)
    return factory(fields,keep,added)


def methods():
    m=old.engine
    section=translate(old.previous.section,[
        ("record['transported_initial_M13_x']","record['transported_initial_M17_x']"),
        ('The actual M13 fixed section is incomplete','The actual M17 fixed section is incomplete')])
    first="""            if np.array_equal(current['x'],original_middle):
                guess=archive_seed.copy()
            else:
                guess=archive_seed+(current['x']-original_middle)"""
    trial="""            predicted=(C-current['m']['C_mm'])*current['w']
            guess=choose_seed(archive_seed,current['x'],original_middle,predicted,parents[role,5][0]['known'],
                              C,off,A,L,norm)"""
    trace=translate(old.previous.prior.prior.previous.trace,[
        (first,trial),("role+'-M11-'","role+'-M17-'"),('Repeated M11 amplitude control','Repeated M17 amplitude control'),
        ("from_same_M11_middle=middle['sha'],fixed_section=4516",
         "from_same_M17_middle=middle['sha'],fixed_section=6856")],section=section,choose_seed=m.choose_seed)
    middle=translate(old.negative_section,[("'same_middle_M15'","'same_middle_M17'"),
        ("'shifted_middle_M15_'","'shifted_middle_M17_'")])
    return section,trace,middle
