"""Extract the separate grip, amplitude and phase measurements without solving a shell."""
from argparse import ArgumentParser
from pathlib import Path
from subprocess import check_output
import csv
import json
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
TAG = '_4f20805d'
PY = [sys.executable, '-B']
NODE = ['node']


def rows(stem):
    with (ROOT/'results'/(stem+TAG+'.csv')).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(stem, lang='py', args=()):
    program = 'scripts/'+stem+TAG+'.'+lang
    cmd = PY if lang == 'py' else NODE
    raw = check_output([*cmd, program, *args], cwd=ROOT, env={**os.environ, 'PYTHONOPTIMIZE': '0'})
    if lang != 'mjs':
        data = json.loads(raw)
        if data != json.loads((ROOT/'results'/(stem+TAG+'.json')).read_bytes()):
            raise ValueError('Different values in '+stem)
        return data


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('--original-tar', type=Path, help='original archive for the 55 retired H010 files')
    args = cli.parse_args()
    for name in ['H150_yaw_only_two_tangencies', 'hand_forces_from_the_604_sampled_controls',
                 'six_free_amplitude_sweeps_measured_extrema_and_subgrids',
                 'Q3_six_free_cycles_paired_angles_and_collapse_window']:
        check(name, 'mjs', ['--check'])
    for name in ['H150_two_tangencies_error_transfer', 'pressure_needs_opposed_normals', 'minimum_horizontal_travel',
                 'yaw_cycle_material_distance',
                 'isometric_scaling_direction', 'zero_ray_signs', 'free_phase_edge_slopes',
                 'reverse_AB_reference', 'H060_initial_amplitude_reactions']:
        check(name)
    phase = check('phase_steps_same_space')
    thickness = check('phase_thickness_envelope')
    folds = check('free_fold_H150_to_D150', 'cjs')
    if args.original_tar:
        check('fixed_C_same_field_checks', args=[str(args.original_tar.resolve(strict=True))])
    else:
        print('未加 --original-tar，略过固定场 G3/G5 原件逐量比较。')
    print('\n无预压、仅端角，两垫相切的刚体支路每指 0 N，矩、能、应变皆零。')
    print('h/mm    90°横移模/mm')
    for a in rows('H150_yaw_only_two_tangencies'):
        if float(a['theta_deg']) == 90:
            print(a['h_mm'], '   ', a['offset_mm'])
    print('\n另加腕支撑，端指各距轴 10 mm。各列分取已算段峰，峰角可不同。')
    print('h/mm  指距   下极   点数   整圈   腰每指/N  上端每指切力/N')
    names = {'fixed': '固定', 'compliant': '可让', 'synchronous': '同步',
             'free_yaw': '自由', 'True': '是', 'False': '否'}
    for a in rows('hand_forces_from_the_604_sampled_controls'):
        print(a['h_mm'], ' ', names[a['gap']], ' ', names[a['end']], '%5s' % a['n'],
              '  ', names[a['loop_completed']], '%10.5f %10.5f' %
              (float(a['waist_max_per_side_N']), float(a['upper_per_tip_N'])))
    print('\n折点在松弛近满瓣支上。D150 按相似律。相邻差据原表，60°该列为固定原弦。')
    print('角/°   H150/µm    D150/µm    原表厚度差/%')
    for a in folds:
        print('%3d %10.6f %10.6f %10.4f' % (a['alpha_deg'], 1e3*a['H150_hc_mm'],
                                             1e3*a['D150_hc_mm'], a['reported_hc_difference_percent']))
    print('\n0°取 L2/F15 满幅至零升能，分母为规定族弯能峰。另列 2.5°步只定方位的整圈值。')
    print('件号    升能/mJ    升能比/%    去30°幅/mm   矩绝峰/N·m    回零幅/mm   净功/J')
    sweep = rows('six_free_amplitude_sweeps_measured_extrema_and_subgrids')
    for a in rows('Q3_six_free_cycles_paired_angles_and_collapse_window'):
        s, = [x for x in sweep if x['body']==a['body'] and x['h_mm']==a['h_mm'] and x['alpha_deg']=='0']
        print('%s %10.6f %10.4f %12.6f %12.8f %12.6f %11.4g' %
              (a['key'], 1e3*float(s['sampled_rise_J']), 100*float(s['sampled_rise_over_iso']),
               float(a['out_C30_mm']), float(a['peak_abs_Nm']), float(a['return_C0_mm']), float(a['W_loop_J'])))
    print('方位相邻角步，过门、超差、零分母', list(map(sum,zip(*phase['by_angle_pass_over2_zero'].values()))))
    print('零幅相对指定 B 形的净节能/mJ，含换参考误差的说明见厚度附注')
    for k,x in thickness['zero'].items():
        print(k, '%.6f' % (x['G5_G4'][thickness['zero_columns'].index('net_saved_J')]*1000))


if __name__ == '__main__':
    main()
