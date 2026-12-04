"""Restore geometric phase columns without borrowing the donor shell, controls or loads."""
from types import MethodType
import numpy as np
from contact_F15_30deg_fine_4f20805d import check


def install_material_columns(old, phase, geom, labels, arrays):
    from contact_F15_append_direct_midphases_4f20805d import physical_delta
    n_regular = old.basis.size
    check(old.K == 24 and (old.M,old.h) in ((12,.4),(20,.8)) and n_regular == 3*old.K*(2*old.M+1)
          and phase.size == old.size == n_regular+15 and old.enrichment == labels[:15],
          'Different retained Cartesian or F15 material chart')
    check(labels[15:] == ['phase_'+format(a, 'g') for a in np.arange(7.5, 180., 15.)]
          and arrays['gauge'].shape == (6, 639) and arrays['observables'].shape == (2, 639),
          'The source capture does not contain the complete geometric phase rows')
    for shell, stop in ((old, 15), (phase, 27)):
        for name in ('weights','centroid','centered','rings','registration_weights','registration_template','natural_observables'):
            setattr(shell, name, arrays[name])
        shell.area = float(shell.weights.sum())
        shell.s.weights = shell.weights
        shell.natural_C = float(shell.natural_observables[0])
        shell.enrichment = list(labels[:stop])
        shell.enrichment_coeff = {name:arrays['triangle_'+name] for name in shell.enrichment}
        shell.basis.extra = [arrays['extra_'+str(i)] for i in range(stop)]
        # The capture used K12/M8; its final 27 geometric columns have the same material coordinates.
        for name in ('gauge', 'observables'):
            own = getattr(shell, name)
            setattr(shell, name, np.column_stack((own[:,:n_regular], arrays[name][:,612:612+stop])))
    phase.size = n_regular+27
    phase.s.size = phase.size+2
    phase.angles = tuple(np.arange(7.5, 180., 7.5))
    phase._geom = geom

    def sample(current, chart, q, u, side):
        field = old.sample(chart, q, u, side)
        natural = np.asarray(geom.jets(chart, np.asarray(q), np.asarray(u), alpha=0., side=side, markers=False))
        natural = natural*(current.scale*150/geom.height)
        for name in labels[15:]:
            delta = physical_delta(current, geom, chart, q, u, side, float(name[6:]), natural)
            coeff = current.enrichment_coeff[name]
            for i, col in enumerate(field.basis.extra):
                delta -= coeff[i]*col
            field.basis.extra.append(delta/coeff[-1])
        field.size = current.size
        return field
    phase.sample = MethodType(sample, phase)
