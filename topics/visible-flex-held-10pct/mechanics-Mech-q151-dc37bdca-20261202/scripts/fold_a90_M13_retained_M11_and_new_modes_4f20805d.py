"""Extend the accepted K65/M11+24 material chart by the two next angular orders."""
import numpy as np
from scipy.linalg import cho_factor, cho_solve

import fold_90_actual_M9_plus24_to_M11_natural_border_4f20805d as natural
import fold_a45_M11_own_measured_source_border_4f20805d as adapters

require, radial = natural.require, natural.radial


def build(a, identity, prior):
    # Reuse the same construction, with the retained Fourier rows moved from 19 to 23.
    bind = adapters.translated
    shell = bind(natural.shell_at_M11, [
        ('base.M==9','base.M==11'),('base.size==3720','base.size==4500'),
        ('old.size==3744','old.size==4524'),('(19,65,3)','(23,65,3)'),
        ('angular.build(base,11)','angular.build(base,13)'),('model.M=11','model.M=13'),
        ('19*65*3,23*65*3','23*65*3,27*65*3'),
        ('model.size==4524 and len(kept)==3744','model.size==5304 and len(kept)==4524'),
        ('audit_new_jets(higher,9)','audit_new_jets(higher,11)')])
    border = bind(natural.native_border, [
        ('(3744,3744)','(4524,4524)'),("'native_M11_plus24'","'native_M13_plus24'"),
        ('rectangle(model,tensor,19)','rectangle(model,tensor,23)'),
        ('rectangle(model,tensor.swapaxes(-1,-2),19)','rectangle(model,tensor.swapaxes(-1,-2),23)'),
        ('retained=3744','retained=4524')])
    construct = bind(natural.build, [
        ("'M11_physical_coordinates.npz'","'M13_physical_coordinates.npz'"),
        ('D.shape==(4524,4516) and L.shape==(4524,2)','D.shape==(5304,5296) and L.shape==(5304,2)'),
        ('D[added,:3736]','D[added,:4516]'),('D.shape==(4524,4516) and err','D.shape==(5304,5296) and err')],
        shell_at_M11=shell,native_border=border)
    setup, kept, added, proof = construct(a,identity,prior)
    require(np.array_equal(setup[4][kept,:4516],prior[4]) and
            not np.any(setup[4][added,:4516]) and len(added)==780,
            'The original complete M11 allowed section is not retained')
    return setup,kept,added,proof


def incremental_basis(basis):
    update = getattr(incremental_basis,'project',None)
    if update is None:
        update = adapters.translated(adapters.nested.incremental_basis, [
            ('(23,65,3)','(27,65,3)'),('[:,19:23,:]','[:,23:27,:]'),('[:,19:23]','[:,23:27]'),
            ('(9,32,1),(18,64,2)','(11,32,1),(22,64,2)'),('19*65*3+i','23*65*3+i')])
        incremental_basis.project = update
    return update(basis)


def relax_one_direction(D, lift, old_H, original_g, keep, direction, action, gradient, expected_k):
    """Eliminate the original 4516 fixed coordinates, then the released amplitude."""
    H=(old_H+old_H.T)*.5
    HD=H@D
    fixed=D.T@HD
    factor=cho_factor((fixed+fixed.T)*.5,lower=True,overwrite_a=True,check_finite=False)
    del fixed
    radial_response=lift-D@cho_solve(factor,HD.T@lift,check_finite=False)
    k=float(radial_response@(H@radial_response))
    require(abs(k-expected_k)<1e-12*max(1.,abs(expected_k)) and k*expected_k>0,
            'Saved M11 matrix does not reproduce the original relaxed amplitude stiffness')
    mix=action[keep]
    fixed_shift=-D@cho_solve(factor,D.T@mix,check_finite=False)
    amp_shift=-float(radial_response@mix)/k
    old_shift=fixed_shift+amp_shift*radial_response
    projected=direction.copy()
    projected[keep]+=old_shift
    stiffness=float(direction@action+old_shift@mix)
    work=float(projected@gradient)
    require(np.isfinite([k,stiffness,work]).all(),'Nonfinite physical Schur contraction')
    # Each value is a local quadratic estimate; the scalar sign is recorded even at a saddle.
    step=None if stiffness==0 else -work/stiffness
    energy=None if step is None else .5*work*step/1000
    return projected,dict(old_k_N_per_mm=k,chosen_direction_raw_work=float(direction@gradient),
        fixed_correction_norm=float(np.linalg.norm(fixed_shift)),amplitude_correction_per_unit=amp_shift,
        old_residual_work=float(old_shift@original_g),relaxed_work=work,relaxed_stiffness=stiffness,
        quadratic_step=step,quadratic_energy_change_J=energy,
        relaxed_direction_sha256=radial.digest(projected),negative_curvature=stiffness<0)
