"""Screen ordinary fixed-gap and compliant search scales in the original objective's N mm units.

For either Koiter tensor, let a,b be its two principal values relative to the
positive natural metric. The invariant per positive quadrature weight is
C * ((a + nu*b)**2 + (1-nu**2)*b**2). Positive membrane and bending moduli
therefore bound the full potential from below by the current candidate's
penalty contact energy plus its spring energy, which is zero for a fixed gap.
"""
from hashlib import sha256
import inspect
from pathlib import Path
from time import perf_counter
from weakref import WeakKeyDictionary

import numpy as np


SOURCES = {
    'free_shell_4f20805d.py': 'fd283fd75c3074ea49d5b8e2f29943662d89eab08002035a1597c6d6b724b8bd',
    'q151_ritz.py': '9d46ca7605d3bedaad7f45886dca3c4fa9500a250f7b30827ad0a7c8099ccf5e',
    'contact_parent_stream_rule_4f20805d.py': '20f6f365554c5360b4ee05ef6de8e1f6ef405e4f075c240bdc77de9bc9c8bd4e',
    'contact_source_predict_correct_4f20805d.py': '63fde1f4b2b64c24c1277cbde94dffcaf826dcf879f5e51b9025087ae676ce63',
    'contact_held_639_recent_material_search_4f20805d.py': '1f61f4c689676a5f630a6c1df490ff1a6b46ce6fea7ef5b2bbb9c42b9c802ad0',
    'contact_639_previous_accepted_G5_material_4f20805d.py': 'ce53d910fc058e14a5c025b76ae781423334eae7ed8ab1df36583eab53af8630',
}


def module_matches(module):
    path = Path(module.__file__)
    return path.name in SOURCES and sha256(path.read_bytes()).hexdigest() == SOURCES[path.name]


def certificate(control, fine):
    import contact_parent_stream_rule_4f20805d as kernel
    import contact_source_predict_correct_4f20805d as objective
    import free_shell_4f20805d as free
    import q151_ritz as constitutive

    from contact_F15_30deg_fine_4f20805d import raw
    if not all(module_matches(m) for m in (kernel,objective,free,constitutive)):
        return None
    s = fine.stream
    shell = control.shell
    if not (type(control) is objective.LoadedControl and type(fine) is objective.ShellRule and
            s.old is shell and getattr(shell.energy_gradient,'__func__',None) is free.FreeShell.energy_gradient and
            getattr(shell.s.invariant,'__func__',None) is constitutive.Ritz.invariant and
            getattr(s.evaluate,'__func__',None) is kernel.StreamedShell.evaluate and
            getattr(s.block,'__func__',None) is kernel.StreamedShell.block and
            s.rule['kind']=='source' and s.rule['source_aligned'] and s.rule['order']==5 and
            s.rule['nt']==len(s.u)==512 and fine.name=='g5t512' and control.p.gap in ('fixed','compliant') and
            (shell.K,shell.M,shell.size)==(12,8,639) and
            control.W.shape in ((639,632),(639,633)) and np.isfinite([shell.Cm,shell.Cb,constitutive.NU]).all()
            and shell.Cm > 0 and shell.Cb > 0 and -1. < constitutive.NU < 1.):
        return None
    # block() validates the natural Jacobian and multiplies these positive
    # radial weights by that Jacobian and the positive periodic angular weight.
    if not s.schedule or not all(len(q)==len(w)>0 and np.isfinite(w).all() and np.all(w>0.)
                                 for chart,side,q,w in s.schedule):
        return None
    return dict(rule=fine.name,radial_node_and_weight_hashes=s.rule['radial_node_and_weight_hashes'],
                angular_nodes=len(s.u),angular_sha256=raw(s.u),Cm=float(shell.Cm),Cb=float(shell.Cb),
                poisson_ratio=float(constitutive.NU),tiles=len(s.schedule),equation_source_sha256=SOURCES,
                natural_jacobian_condition='positive on every valid source tile')


def make_screen():
    from contact_F15_30deg_fine_4f20805d import raw
    from contact_source_predict_correct_4f20805d import LoadedControl
    caches = WeakKeyDictionary()

    def screen(control, fine, current, tx, td, alpha, slope):
        # The original reader is always cheaper for a shell field cached already.
        if (fine.name!='g5t512' or tx.shape!=(639,) or td.shape!=(2,) or
                not np.isfinite(tx).all() or not np.isfinite(td).all() or
                not np.isfinite([alpha,slope,current[0]]).all() or alpha<=0 or slope>=0 or
                raw(tx) in fine.values):
            return None
        observation = current[2]
        if (observation.get('source_rule')!=fine.name or observation.get('operator_identity')!=control.operator_identity or
                not observation.get('proper_pose') or not observation.get('min_area_ratio',0.)>0. or
                not observation.get('constraint_residual',np.inf)<1.e-7):
            return None
        if fine not in caches:
            try:
                proof = certificate(control,fine)
            except (AttributeError, KeyError, OSError, TypeError, ValueError, MemoryError):
                proof = None
            caches[fine]=(fine.stream,control.shell,proof)
        stream, shell, proof = caches[fine]
        if stream is not fine.stream or shell is not control.shell or proof is None:
            return None
        if type(control) is not LoadedControl or control.soft!=(control.p.gap=='compliant'):
            return None
        if control.soft:
            k=control.stiffness
            if k is None or not np.isfinite(k) or k<=0.:
                return None
        else:
            if control.p.gap!='fixed' or control.stiffness is not None or np.any(td):
                return None
            k=0.
        if not np.isfinite(control.p.penalty) or control.p.penalty<=0.:
            return None
        start=perf_counter()
        # This is exactly LoadedControl.read's contact call, with its candidate
        # field and travel at the current angle. Its total objective adds the
        # nonnegative membrane and bending source integrals to these two terms.
        before = fine.traversals
        try:
            contact = float(control.cp.value(tx,control.theta,td,control.p.penalty)[0])
        except (ArithmeticError, ValueError):
            return None
        spring = .5*k*float(td@td)
        lower = contact+spring
        upper = current[0]+1.e-4*alpha*slope
        if (fine.traversals!=before or not np.isfinite([contact,spring,lower,upper]).all() or
                min(contact,spring)<0.):
            return None
        scale = max(1.,abs(current[0]),abs(alpha*slope),abs(upper),abs(contact),abs(spring),abs(lower))
        # A bound close to the comparison goes through the original full reader.
        # Both terms in this conservative margin have units of N mm after scaling.
        margin = 1.e-7 + 1.e-8*scale
        reject=bool(lower>upper+margin)
        return proof, dict(kind='contact_and_spring_energy_lower_bound',alpha=float(alpha),certified_rejection=reject,
                    original_gap=control.p.gap,
                    rule=fine.name,operator=control.operator_identity,start_x=observation['x_sha256'],
                    start_d=observation['d_sha256'],candidate_x=raw(tx),candidate_d=raw(td),
                    angle_rad=float(control.theta),penalty=float(control.p.penalty),spring_N_per_mm=float(k),
                    contact_Nmm=contact,spring_Nmm=spring,lower_bound_Nmm=lower,
                    current_total_Nmm=float(current[0]),full_gradient_directional_work_Nmm=float(slope),
                    armijo_upper_Nmm=float(upper),margin_Nmm=margin,screen_seconds=perf_counter()-start,
                    material_traversals=0,total_evaluated_by_bound=False,gradient_evaluated_by_bound=False,
                    full_read_will_follow=not reject)

    return screen


def install(stack):
    """Use instead of the previous-G5 adapter's install, at the same post-freeze site."""
    import contact_639_previous_accepted_G5_material_4f20805d as carry
    import contact_held_639_recent_material_search_4f20805d as search
    if not (module_matches(search) and module_matches(carry)):
        return carry.install(stack)
    # Carry's existing selector first updates its four provenance expressions.
    # The edit below leaves the original solve, full G5 evaluation, contact
    # calibration, ordinary fallback and accepted-field bookkeeping in place.
    anchor = '                    tx, td = control.trial(x, d, v)\n                    try:\n                        trial = control.read(fine, tx, td)'
    change = """                    tx, td = control.trial(x, d, v)
                    decision = proposed_bound(control, fine, current, tx, td, alpha, slope)
                    if decision is not None:
                        proof, bound = decision
                        row.setdefault('energy_lower_bound_material', proof)
                        row.setdefault('energy_lower_bound_evaluations', []).append(bound)
                        if bound['certified_rejection']:
                            continue
                    try:
                        trial = control.read(fine, tx, td)"""
    source = inspect.getsource(carry.install)
    splice = '    namespace = dict(initial.__globals__, previous_label=previous_label)'
    if source.count(splice)!=1 or inspect.getsource(search.install).count(anchor)!=1:
        return carry.install(stack)
    edit = """    code = code.replace(bound_anchor,bound_change)
    namespace = dict(initial.__globals__, previous_label=previous_label, proposed_bound=proposed_bound)"""
    scope=dict(carry.install.__globals__,bound_anchor=anchor,bound_change=change,proposed_bound=make_screen())
    exec(compile(source.replace(splice,edit),str(Path(__file__).resolve())+'::eligible_search','exec'),scope)
    return scope['install'](stack)
