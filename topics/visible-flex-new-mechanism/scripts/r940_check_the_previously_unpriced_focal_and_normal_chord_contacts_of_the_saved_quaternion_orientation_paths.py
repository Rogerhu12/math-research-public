"""Complete the previously unevaluated physical checks for the saved quaternion gains."""
from pathlib import Path
import json
import numpy as np
from flint import arb, ctx
from actual_whole_ruled_torus_step import PhysicalParent, DEN
from actual_integrable_bent_cylinder_torus_step import digest, report
from integrable_rotating_cylinder_world import quaternion_matrix, RotationTable
from common_ruled_auxiliary import RuledWorld
from finite_cylindrical_world_cones import shape

def main():
    ctx.prec = 175
    p = Path('previous'); out = Path('world'); out.mkdir(exist_ok=True)
    B = PhysicalParent(p)
    old = json.loads((p / 'real_whole_quaternion_orientations_and_the_immutable_ruled_quarter_metric.json').read_text())
    prior = json.loads((p / 'actual_geometry_and_centered_material_marks_of_the_saved_twenty_two_coordinate_ruled_worlds.json').read_text())
    raw = np.load(p / 'genuine_ruled_world_and_its_frozen_physical_section_mean_metric.npz')
    orientations = np.load(p / 'actual_quaternion_orientation_paths_of_the_accepted_whole_ruled_quarter.npz')
    held = np.load(p / 'independent_full_metric_peaks_and_marked_energies_of_the_actual_quaternion_orientation_paths.npz')
    if B.bound['run'] != 48478236802 or B.bound['sha256'] != 'be7714fa270b29d2e072245c1c034de09f96c8ae008e14068ce35c7834bd963d':
        raise ArithmeticError('incorrect quaternion return')
    if old['selected'] != 0 or old['full_geometry_tested'] or prior['selected'] != 3 or B.index != 5 or str(raw['old_world']) != digest(B.K):
        raise ArithmeticError('incorrect upstream peak decision or physical base')
    if str(orientations['source_world']) != digest(B.K) or not np.array_equal(orientations['ruled_ticks'], raw['ticks'][3]):
        raise ArithmeticError('different additive ruled field')
    if not np.array_equal(orientations['knots'], held['reference_time']) or str(held['prior_product_reference']) != B.oldref.sha:
        raise ArithmeticError('different static target')
    q = held['geometry_material']; tt = held['geometry_time']
    rotations = raw['rotation_quaternions']
    rule = RuledWorld(raw['rotation_time'], np.stack([quaternion_matrix(x) for x in rotations]), raw['waves'], raw['phase_shift'], raw['curvature'])
    rule.rotation.q = rotations.copy()
    if int(raw['denominator']) != DEN: raise ArithmeticError('ruled denominator')
    coeff = raw['ticks'][3]/DEN
    material = rule.material(q)
    peak = np.asarray(old['peak']).max(axis=1)
    hdist = np.asarray(old['periods'])[:, 0]
    candidates = [i for i in range(1, len(peak)) if peak[i] < peak[0]-1e-8 and hdist[i] <= hdist[0]+1e-8]
    curves = {}
    for i in [0, *candidates]:
        ticks = orientations['numerators'][i]
        curve = RotationTable(orientations['clock'], np.stack([quaternion_matrix(v) for v in ticks]))
        curve.q = ticks.copy(); curves[i] = curve
    r = float(arb(old['endpoint']['diameter']).upper())/10
    costs = {i: np.zeros(4) for i in curves}; where = {i: np.zeros((4,3)) for i in curves}; failed = {}
    for t in tt:
        a = B.jets(t, q); b = rule.design(t, material)@coeff
        for i, c in curves.items():
            if i in failed: continue
            try: v = shape(a+b@c.at(t).T, B.g['fun'], r)[0]
            except (ArithmeticError, np.linalg.LinAlgError) as exc:
                failed[i] = [float(t), str(exc)]; continue
            if not np.isfinite(v).all(): raise ArithmeticError('nonfinite physical evaluation')
            for k in range(4):
                j = int(v[:,k].argmax())
                if v[j,k] > costs[i][k]:
                    costs[i][k] = v[j,k]; where[i][k] = [t, *q[j]]
            if costs[i].max() >= 1: failed[i] = [float(t), float(costs[i].max())]
    ok = [i for i in candidates if i not in failed and costs[i].max()<1]
    selected = min(ok, key=lambda i: peak[i]) if ok else (None if 0 in failed else 0)
    rec = dict(origin=B.bound, original_selection=old['selected'], eligible=candidates, qualified=ok, selected=selected, tested=[len(tt),len(q)],
               endpoint=old['endpoint'], fixed_six_section_peak=old['peak'], previous_product=old['prior_product_peaks'], marked_cost=old['periods'],
               maximum={str(i):v.tolist() for i,v in costs.items()}, locations={str(i):v.tolist() for i,v in where.items()}, failed=failed)
    report(out,'missing_physical_geometry_of_the_saved_quaternion_path_gains_on_the_frozen_six_section_metric.json',rec)
    print('saved quaternion gains actual physical geometry',rec,flush=True)

if __name__=='__main__': main()
