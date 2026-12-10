"""Recompute free50 source, face-grid and mixed-space comparisons from the measured field.

Run this script without arguments to print the CSV or with --check to compare
it to the saved CSV. Relative changes use the magnitude of the finer value.
A blank relative change denotes a zero denominator. The mixed-space rows use
different material rules and cannot decide the same-rule space comparison.
"""
from decimal import Decimal, localcontext, ROUND_HALF_UP
from hashlib import sha256
import csv
import io
import json
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
SRC = ('results/runs/48547156476/extension-1-read-H080-free50-after-63step-170tile-spline-value-reuse/'
       'output/current_H080_free50_recent_total_gradient_field_and_preserved_searches.json')
SHA = 'aebc45420411080f01e673f8dfd3f72e6f478e3e783b1f6a5f1d3c3815d22db9'
CSV = BASE/'results/H080_free50_material_and_face_comparisons_4f20805d.csv'
SOURCE_FIELDS = ('membrane_J','bending_J','shell_J','total_potential_J',
                 'upper_drive_torque_Nm','lower_drive_torque_Nm','drive_torque_Nm')
X = '33fb31e8b1e5dc5a2c5b492dab2f4c87bf5a96fbbf718e35a2538c89368f9dff'
D = '374708fff7719dd5979ec875d56cd2286f6d3cf7ec317a3b25632aab28ec37bb'
OP = '5a7a1b3d6da5ccba85e92c181edf7c3c656bbca207f5206d55d98556b3b4268a'
OLD_X = '11712443c65a030050e2f02c737c054fe086c36857787854bc8c3a12804adf39'


def check(test, text):
    if not test:
        raise ValueError(text)


def fmt(x):
    if x is None:
        return ''
    if type(x) is bool:
        return str(x).lower()
    if x == 0:
        return '0'
    with localcontext() as context:
        context.rounding = ROUND_HALF_UP
        a, b = format(Decimal.from_float(float(x)), '.16e').split('e')
        return a + 'e' + str(int(b))


def produce():
    raw = (BASE/SRC).read_bytes()
    check(len(raw)==79599 and sha256(raw).hexdigest()==SHA, 'Different original free50 field')
    q = json.loads(raw)
    check(q['archive_read_complete'] and q['native_reference_verified'] and
          q['radius_policy_records_verified'] and q['ordinary_energy_difference_unchanged'] and
          q['current_x_d']==[X,D] and q['last_report_matches_accepted_field'] and
          q['material_frame']['shell_and_allowed']==[1875,1869] and
          q['material_frame']['operator']==OP and len(q['accepted_field']['history'])==67 and
          q['accepted_field']['state']['payload'][:2]==[X,D], 'Different free50 final field')
    current = {v['rule']:v for v in q['search']['current_or_pending_material'] if v['role']=='current'}
    rows = io.StringIO()
    writer = csv.writer(rows, lineterminator='\n')
    writer.writerow(['comparison','quantity','units','first','second','absolute_change',
                     'relative_to_second','within_two_percent','stationary'])

    def pair(group, name, units, first, second, original=None):
        change = abs(first-second)
        ratio = None if second==0 else change/abs(second)
        within = None if ratio is None else ratio <= .02
        if original is not None:
            check([first,second,change,ratio,within]==[original[k] for k in
                  ('parent','current','absolute_difference','relative_to_current','within_two_percent')],
                  'Different recorded comparison '+name)
        writer.writerow([group,name,units,fmt(first),fmt(second),fmt(change),fmt(ratio),fmt(within),''])

    def value(group, name, units, scalar, stationary=None):
        writer.writerow([group,name,units,'',fmt(scalar),'','','',fmt(stationary)])

    measured = {}
    for n, blocks in ((3,1308),(5,2218)):
        rule = 'g%dt1024'%n
        v = current[rule]
        check([v['x'],v['d']]==[X,D] and v['uniform']['done']==v['uniform']['total']==blocks and
              v['rectangles']['done']==v['rectangles']['total']==51, 'Incomplete current rule')
        for order in ('4','8'):
            r = q['current_measured_sources'][rule][order]
            a = r['actual']
            label = rule+'_rect'+order
            check(a['x_sha256']==X and a['d_sha256']==D and a['operator_identity']==OP and
                  a['source_rule']==label and a['finger_travel_mm']==[0.,0.] and
                  a['projected_inf']==v['residuals'][order], 'Different rule owner')
            allowed = a['proper_pose'] and a['constraint_residual']<1.e-7 and a['projected_inf']<=2.e-5
            check(allowed==r['stationary'], 'Different original stationarity classification')
            value(label,'projected_inf','original_allowed_scale',a['projected_inf'],allowed)
            value(label,'constraint_residual','normalized',a['constraint_residual'])
            measured[n,int(order)] = a
    high = measured[5,8]
    check(high==q['last_reported_response'], 'Different original high-rule response')
    for tag, old, new in (('G3_to_G5_rect8',measured[3,8],high),
                          ('G3_rect4_to_rect8',measured[3,4],measured[3,8]),
                          ('G5_rect4_to_rect8',measured[5,4],high)):
        for key in SOURCE_FIELDS:
            reference = q['adjacent_material_outputs'][key] if tag=='G3_to_G5_rect8' else None
            pair(tag,key,'N m' if key.endswith('_Nm') else 'J',old[key],new[key],reference)
    # contact_source_predict_correct.LoadedControl.read gives drive_torque_Nm = mo/1000
    # and finger_N = -gd. contact_waist.Band.contribution projects each finger
    # onto its signed y axis. These are not the integrals of scalar pressure.
    check(all(a['finger_N']==high['finger_N'] and a['drive_torque_Nm']==high['drive_torque_Nm']
              for a in measured.values()) and high['lower_drive_torque_Nm']==0 and
          high['upper_drive_torque_Nm']==high['drive_torque_Nm'], 'Different fixed-gap response')
    value('G5_rect8','drive_torque','N mm',1000.*high['drive_torque_Nm'])
    for finger, force in zip(('outward_plus_y','outward_minus_y'),high['finger_N'],strict=True):
        value('G5_rect8',finger,'N',force)
    value('G5_rect8','amplitude_ratio','1',high['amplitude_ratio'])
    low, fine = [q['face_grids']['48x'+n] for n in ('512','1024')]
    for key in sorted(fine['envelope']):
        unit = 'MPa' if key.endswith('_MPa') else 'J' if key.endswith('_J') else '1'
        pair('face_48x512_to_48x1024',key,unit,low['envelope'][key],fine['envelope'][key])
    for key in sorted(fine['coordinates']):
        pair('signed_face_48x512_to_48x1024',key,'1',
             low['coordinates'][key]['strain'],fine['coordinates'][key]['strain'])
    s = q['space_comparison']
    check(s['same_face_grid']==[48,512] and s['previous_space_x']==OLD_X and
          s['previous_space_rule']=='g5t512' and s['positive_field_x']==X,
          'Different original space comparison')
    for key, row in sorted(s['measured_expanded_field_minus_stored_1866'].items()):
        pair('mixed_rules_1866_G5t512_to_1869_positive',key,'1',row['parent'],low['envelope'][key],row)
    return rows.getvalue().encode('ascii')


if __name__=='__main__':
    data = produce()
    if sys.argv[1:]==['--check']:
        check(data==CSV.read_bytes(), 'Different saved free50 numerical table')
    elif len(sys.argv)==1:
        sys.stdout.buffer.write(data)
    else:
        raise SystemExit('Usage: '+Path(__file__).name+' [--check]')
