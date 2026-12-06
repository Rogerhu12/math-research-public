"""Preserve the 30-degree K81/M11 material field and add its M12/M13 displacement columns."""
import numpy as np

import fold_K81_and_affine60_measured_M11_frames_4f20805d as earlier
import fold_a30_K81_M11_endpoint_material_frame_4f20805d as k81
import fold_a90_M13_retained_source_at_an_embedded_M11_field_4f20805d as tangent

natural, adapt, require = k81.space, k81.adapter.translated, k81.require


def frames(a,p,contract,tmp):
    previous = k81.original.checked(a,p['old_frame_request'])
    retained = earlier.registered_frame(a,previous,tmp)['new']
    old = retained[0]
    k81.fold.wall(old,.05)
    require(old.M==11 and old.K==81 and old.size==5628 and retained[4].shape==(5628,5620) and
            k81.radial.digest(retained[4])==p['old_D'] and k81.radial.digest(retained[3][:,0])==p['old_C_lift'],
            'Different K81 natural matrix, eight physical rows or M11 fold coordinates')
    shell = adapt(natural.shell_at_M11,[
        ('base.M==9','base.M==11'),('base.size==3720','base.size==5604'),('old.size==3744','old.size==5628'),
        ('(19,65,3)','(23,81,3)'),('angular.build(base,11)','angular.build(base,13)'),('model.M=11','model.M=13'),
        ('19*65*3,23*65*3','23*81*3,27*81*3'),('model.size==4524 and len(kept)==3744','model.size==6600 and len(kept)==5628'),
        ('len(added)==780','len(added)==972'),('audit_new_jets(higher,9)','audit_new_jets(higher,11)'),
        ("jets['cartesian_coordinates']==780","jets['cartesian_coordinates']==972")])
    border = adapt(natural.native_border,[
        ('require(old.h==model.h==.024','k81.fold.wall(model,.05)\n    require(old.h==model.h==.05'),
        ('(3744,3744)','(5628,5628)'),('native 64-ring reference','native 48-ring K81 reference'),
        ("role='native_M11_plus24'","role='native_K81_M13_plus24'"),
        ('rectangle(model,tensor,19)','rectangle(model,tensor,23)'),
        ('rectangle(model,tensor.swapaxes(-1,-2),19)','rectangle(model,tensor.swapaxes(-1,-2),23)'),
        ('retained=3744,added=780','retained=5628,added=972')],k81=k81)
    builder=adapt(natural.build,[
        ('model.projected_equator(np.pi/2)','model.projected_equator(np.deg2rad(30.))'),
        ("'M11_physical_coordinates.npz'","'K81_M13_physical_coordinates.npz'"),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(6600,6592) and L.shape==(6600,2)'),
        ('D[added,:3736]','D[added,:5620]'),('D.shape==(4524,4516) and err','D.shape==(6600,6592) and err')],
        shell_at_M11=shell,native_border=border)
    setup,keep,add,proof=builder(a,contract,retained)
    require(setup[0].basis.shape==(27,81,3) and len(add)==972 and np.array_equal(setup[4][keep,:5620],retained[4]) and
            not np.any(setup[4][add,:5620]) and proof['natural_reference']['old_sha256']==k81.radial.digest(old._reference),
            'The added M12 and M13 rows changed the original K81/M11 displacement space')
    return retained,setup,keep,add,proof


def incremental(basis):
    fun=getattr(incremental,'project',None)
    if fun is None:
        fun=adapt(k81.adapter.nested.incremental_basis,[
            ('(23,65,3)','(27,81,3)'),('[:,19:23,:]','[:,23:27,:]'),('[:,19:23]','[:,23:27]'),
            ('(4,65,3)','(4,81,3)'),('new.size=780','new.size=972'),
            ('(9,32,1),(18,64,2)','(11,40,1),(22,80,2)'),
            ('19*65*3+i','23*81*3+i'),('(m*65+k)*3+j','(m*81+k)*3+j')])
        incremental.project=fun
    return fun(basis)


def solver(fields,keep,add):
    # At the two embedded source fields the old H/g are complete. Compute both rectangles and 972 missing forces.
    # An actual movement outside these two x/h records uses the ordinary full-section implementation.
    extended=adapt(tangent.bordered,[
        ('len(x)==5304 and D.shape==(5304,5296) and len(keep)==4524 and len(add)==780',
         'len(x)==6600 and D.shape==(6600,6592) and len(keep)==5628 and len(add)==972'),
        ("full_arrays(parent['index'],4524)","full_arrays(parent['index'],5628)"),
        ('23*65*3+i','23*81*3+i'),('(m*65+k)*3+j','(m*81+k)*3+j'),
        ('(11,32,1),(22,64,2)','(11,40,1),(22,80,2)'),
        ('prior.new.incremental_basis(view.basis)','incremental(view.basis)'),
        ("row['force'][add]+=fg[:780]","row['force'][add]+=fg[:972]"),
        ("row['witness_gradient'][0]+=fg[780:]","row['witness_gradient'][0]+=fg[972:]"),
        ("row['force_bend'][add]+=gb[:780]","row['force_bend'][add]+=gb[:972]"),
        ("row['witness_gradient'][1]+=gb[780:]","row['witness_gradient'][1]+=gb[972:]")],incremental=incremental)
    factory=adapt(tangent.make_solver,[
        ("'K=65,M=13,angle_deg=90'","'K=81,M=13,angle_deg=30'"),
        ("('M9/F15 plus 24 true F5 displacements'",
         "('reference_seed_h_mm=.024','reference_seed_h_mm=.05'),\n             ('M9/F15 plus 24 true F5 displacements'")],
        bordered=extended)
    return factory(fields,keep,add)
