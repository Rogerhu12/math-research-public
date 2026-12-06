"""Extend the accepted K65/M13+24 material chart by the two next angular orders."""
import numpy as np
from fold_a90_M13_retained_M11_and_new_modes_4f20805d import relax_one_direction

import fold_90_actual_M9_plus24_to_M11_natural_border_4f20805d as natural
import fold_a45_M11_own_measured_source_border_4f20805d as adapters

require, radial = natural.require, natural.radial


def build(a, identity, prior):
    # Reuse the same construction, with the retained Fourier rows moved from 19 to 27.
    bind = adapters.translated
    shell = bind(natural.shell_at_M11, [
        ('base.M==9','base.M==13'),('base.size==3720','base.size==5280'),
        ('old.size==3744','old.size==5304'),('(19,65,3)','(27,65,3)'),
        ('angular.build(base,11)','angular.build(base,15)'),('model.M=11','model.M=15'),
        ('19*65*3,23*65*3','27*65*3,31*65*3'),
        ('model.size==4524 and len(kept)==3744','model.size==6084 and len(kept)==5304'),
        ('audit_new_jets(higher,9)','audit_new_jets(higher,13)')])
    border = bind(natural.native_border, [
        ('(3744,3744)','(5304,5304)'),("'native_M11_plus24'","'native_M15_plus24'"),
        ('rectangle(model,tensor,19)','rectangle(model,tensor,27)'),
        ('rectangle(model,tensor.swapaxes(-1,-2),19)','rectangle(model,tensor.swapaxes(-1,-2),27)'),
        ('retained=3744','retained=5304')])
    construct = bind(natural.build, [
        ("'M11_physical_coordinates.npz'","'M15_physical_coordinates.npz'"),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(6084,6076) and L.shape==(6084,2)'),
        ('D[added,:3736]','D[added,:5296]'),('D.shape==(4524,4516) and err','D.shape==(6084,6076) and err')],
        shell_at_M11=shell,native_border=border)
    setup, kept, added, proof = construct(a,identity,prior)
    require(np.array_equal(setup[4][kept,:5296],prior[4]) and
            not np.any(setup[4][added,:5296]) and len(added)==780,
            'The original complete M13 allowed section is not retained')
    return setup,kept,added,proof


def incremental_basis(basis):
    update = getattr(incremental_basis,'project',None)
    if update is None:
        update = adapters.translated(adapters.nested.incremental_basis, [
            ('(23,65,3)','(31,65,3)'),('[:,19:23,:]','[:,27:31,:]'),('[:,19:23]','[:,27:31]'),
            ('(9,32,1),(18,64,2)','(13,32,1),(26,64,2)'),('19*65*3+i','27*65*3+i')])
        incremental_basis.project = update
    return update(basis)
