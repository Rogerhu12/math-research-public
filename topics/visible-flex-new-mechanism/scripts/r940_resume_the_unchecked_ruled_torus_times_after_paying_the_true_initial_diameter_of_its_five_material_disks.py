"""Resume only the untested quaternion times after the certified initial disk diameter replaces its displacement bound."""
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
    if B.bound['run'] != 48484101289 or B.bound['sha256'] != '92e1e1e02b2fbfb2c1943e0c11860fac529d8ef928b43d0cc6ffaab1b58b8632':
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
    first = json.loads((p/'missing_physical_geometry_of_the_saved_quaternion_path_gains_on_the_frozen_six_section_metric.json').read_text())
    focus = json.loads((p/'focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json').read_text())
    disk = json.loads((p/'compact_material_disks_and_the_complete_initial_torus_diameter_under_independent_physical_gains.json').read_text())
    if (disk['base'] != digest(B.K) or disk['original_run'] != 48468981660
            or not disk['same_initial_diameter_for_all_independent_library_choices'] or B.index != 5
            or first['tested'] != [len(tt), len(q)] or tt[0] != 0 or first['eligible'] != candidates
            or any(first['failed'][str(i)][0] != 0 for i in curves)):
        raise ArithmeticError('initial diameter or saved first-time test is unrelated')
    Dold = arb(old['endpoint']['diameter'])
    Dbase = arb(B.endpoint['initial_diameter'])
    upper_base = (arb(focus['upper'])*arb(B.proof['physical_s0'][1])).upper()
    Dnew = (Dold.upper()-Dbase.lower()+upper_base).upper()
    r = np.nextafter(float((Dnew/10).upper()), np.inf)
    scale = r/(float(Dold.upper())/10)
    costs = {i: np.asarray(first['maximum'][str(i)])*scale for i in curves}
    where = {i: np.asarray(first['locations'][str(i)]) for i in curves}; failed = {}
    if not all(x.max() < 1 for x in costs.values()):
        raise ArithmeticError('previous measured contact not resolved at the certified diameter')
    counts = {i:0 for i in curves}
    for t in tt[1:]:
        a = B.jets(t, q); b = rule.design(t, material)@coeff
        for i, c in curves.items():
            if i in failed: continue
            counts[i] += 1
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
               old_endpoint=old['endpoint'], certified_diameter=str(Dnew), new_times_count=counts, first_time_reused=True,
               signed_rescaled=[str((arb(x).lower()*Dold.lower()/Dnew).lower()) for x in old['endpoint']['signed']],
               unchanged_image=old['endpoint']['image'], fixed_six_section_peak=old['peak'], previous_product=old['prior_product_peaks'], marked_cost=old['periods'],
               maximum={str(i):v.tolist() for i,v in costs.items()}, locations={str(i):v.tolist() for i,v in where.items()}, failed=failed)
    report(out,'previously_unchecked_quaternion_geometry_after_the_certified_diameter_of_the_actual_input_surface.json',rec)
    print('remaining quaternion times at the true initial diameter bound',rec,flush=True)

if __name__=='__main__': main()
