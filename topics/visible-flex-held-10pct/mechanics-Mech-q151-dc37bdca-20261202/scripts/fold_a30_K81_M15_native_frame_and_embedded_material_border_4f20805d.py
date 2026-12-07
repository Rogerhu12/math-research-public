"""Extend the 30-degree K81 chart from M13 to M15 at its original natural wall."""
import inspect

import numpy as np

import fold_a30_K81_M13_actual_roots_from_original_fixed_section_sources_4f20805d as original

space = original.space
adapt, require, radial = space.adapt, space.require, original.radial


def original_frame(a, request, tmp):
    # Use the registered M13 native arrays; stop before the M11 endpoint-work calculation.
    src = inspect.getsource(original.prepare)
    end = '    fields=work.actual_fields('
    require(src.count(end) == 1, 'Different M13 frame and deformed-source boundary')
    scope = dict(original.prepare.__globals__)
    exec(compile(src[:src.index(end)]+'    return setup\n',original.__file__+'::native_M13', 'exec'),scope)
    return scope['prepare'](a,request,tmp)


def build(a, contract, prior):
    natural = space.natural
    old = prior[0]
    require(old.M == 13 and old.K == 81 and old.h == .05 and prior[4].shape == (6600,6592),
            'Different retained K81/M13 native frame')
    shell = adapt(natural.shell_at_M11,[
        ('base.M==9','base.M==13'),('base.size==3720','base.size==6576'),('old.size==3744','old.size==6600'),
        ('(19,65,3)','(27,81,3)'),('angular.build(base,11)','angular.build(base,15)'),('model.M=11','model.M=15'),
        ('19*65*3,23*65*3','27*81*3,31*81*3'),('model.size==4524 and len(kept)==3744','model.size==7572 and len(kept)==6600'),
        ('len(added)==780','len(added)==972'),('audit_new_jets(higher,9)','audit_new_jets(higher,13)'),
        ("jets['cartesian_coordinates']==780","jets['cartesian_coordinates']==972")])
    metric = adapt(natural.native_border,[
        ('require(old.h==model.h==.024','k81.fold.wall(model,.05)\n    require(old.h==model.h==.05'),
        ('(3744,3744)','(6600,6600)'),('native 64-ring reference','native 48-ring K81 reference'),
        ("role='native_M11_plus24'","role='native_K81_M15_plus24'"),
        ('rectangle(model,tensor,19)','rectangle(model,tensor,27)'),
        ('rectangle(model,tensor.swapaxes(-1,-2),19)','rectangle(model,tensor.swapaxes(-1,-2),27)'),
        ('retained=3744,added=780','retained=6600,added=972')],k81=space.k81)
    assemble = adapt(natural.build,[
        ('model.projected_equator(np.pi/2)','model.projected_equator(np.deg2rad(30.))'),
        ("'M11_physical_coordinates.npz'","'K81_M15_physical_coordinates.npz'"),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(7572,7564) and L.shape==(7572,2)'),
        ('D[added,:3736]','D[added,:6592]'),('D.shape==(4524,4516) and err','D.shape==(7572,7564) and err')],
        shell_at_M11=shell,native_border=metric)
    setup, keep, added, proof = assemble(a,contract,prior)
    require(setup[0].basis.shape == (31,81,3) and len(added) == 972 and
            np.array_equal(setup[4][keep,:6592],prior[4]) and not np.any(setup[4][added,:6592]) and
            proof['natural_reference']['old_sha256'] == radial.digest(old._reference),
            'The M15 extension changed the original M13 frame')
    return setup,keep,added,proof


def incremental_basis(basis):
    project = getattr(incremental_basis,'project',None)
    if project is None:
        project = adapt(space.k81.adapter.nested.incremental_basis,[
            ('(23,65,3)','(31,81,3)'),('[:,19:23,:]','[:,27:31,:]'),('[:,19:23]','[:,27:31]'),
            ('(4,65,3)','(4,81,3)'),('new.size=780','new.size=972'),
            ('(9,32,1),(18,64,2)','(13,40,1),(26,80,2)'),
            ('19*65*3+i','27*81*3+i'),('(m*65+k)*3+j','(m*81+k)*3+j')])
        incremental_basis.project = project
    return project(basis)


def solver(fields, keep, added):
    # Only embedded identical x/order/h use the retained H and g. A displaced field gets a full source evaluation.
    border = adapt(space.tangent.bordered,[
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524 and len(add)==780',
         'len(x)==7572 and D.shape==(7572,7564) and len(keep)==6600 and len(add)==972'),
        ("full_arrays(parent['index'],4524)","full_arrays(parent['index'],6600)"),
        ('23*65*3+i','27*81*3+i'),('(m*65+k)*3+j','(m*81+k)*3+j'),
        ('(11,32,1),(22,64,2)','(13,40,1),(26,80,2)'),
        ('prior.new.incremental_basis(view.basis)','incremental_basis(view.basis)'),
        ('cross.rectangle(view,t,23)','cross.rectangle(view,t,27)'),
        ('cross.rectangle(view,t.swapaxes(-1,-2),23)','cross.rectangle(view,t.swapaxes(-1,-2),27)'),
        ("row['force'][add]+=fg[:780]","row['force'][add]+=fg[:972]"),
        ("row['witness_gradient'][0]+=fg[780:]","row['witness_gradient'][0]+=fg[972:]"),
        ("row['force_bend'][add]+=gb[:780]","row['force_bend'][add]+=gb[:972]"),
        ("row['witness_gradient'][1]+=gb[780:]","row['witness_gradient'][1]+=gb[972:]"),
        ('proof.update(M11_source=', 'proof.update(M13_source='), ('M11_index=radial.sha','M13_index=radial.sha'),
        ('original M11 plus measured M13 columns','original M13 plus measured M15 columns'),
        ("answer[0]['retained_M11_block']=proof","answer[0]['retained_M13_block']=proof")],incremental_basis=incremental_basis)
    factory = adapt(space.tangent.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=81,M=15,angle_deg=30'"),
        ("('M9/F15 plus 24 true F5 displacements'",
         "('reference_seed_h_mm=.024','reference_seed_h_mm=.05'),\n             ('M9/F15 plus 24 true F5 displacements'"),
        ('M13/F15 retaining the 24 measured F5 displacements','M15/F15 retaining the 24 measured F5 displacements')],
        bordered=border)
    return factory(fields,keep,added)
