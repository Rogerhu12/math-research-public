"""Summarize frozen physical-G4 fields and numerical acceptance for six control cases.

Run from the engineering directory. Optional --h45/--d45 point to a published
single-stage run directory only after it passes its numerical comparison.
All inputs are small JSON. No optional numerical packages or saved fields are read.
"""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def metrics(peak):
    u = peak['UNmm']
    um = peak['UmembraneNmm'] if 'UmembraneNmm' in peak else peak['UmNmm']
    ub = peak['UbendingNmm'] if 'UbendingNmm' in peak else peak['UbNmm']
    require(math.isclose(u, um + ub, rel_tol=1e-11), 'G4 membrane/bending energy mismatch')
    return dict(U_J=u / 1000, Um_J=um / 1000, Ub_J=ub / 1000)


def surface(row, value, vm, face):
    row[face + '_abs_strain_pct'] = value * 100
    row[face + '_VM_MPa'] = vm


def a_surfaces(row, peak):
    for face, data in peak['byPhysicalFace'].items():
        surface(row, max(abs(data['strainMin']), abs(data['strainMax'])), data['vmMaxMPa'], face)


def max_face_change(by_face):
    return max(r[region][metric] for r in by_face.values() for region in ('global', 'collar')
               for metric in ('relativeAbsStrain', 'relativeVM'))


class Evidence:
    def __init__(self, root):
        self.root = root
        self.inputs = {}

    def read(self, p, expected=None):
        p = Path(p)
        raw = (self.root / p).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if expected:
            require(expected == digest, 'Published SHA-256 differs for ' + str(p))
        self.inputs[str(p)] = digest
        return json.loads(raw)

    def published(self, directory, filename, receipt='run.json'):
        provenance = self.read(directory / receipt)
        require(str(provenance['run_id']) == directory.parent.name, 'Run ID differs from directory')
        return self.read(directory / filename, provenance['hashes'][filename])

    def provenance(self, directory, row):
        receipt = directory / 'run.json'
        data = self.read(receipt)
        row.update(run=int(data['run_id']), source_commit=data['source_sha'], run_receipt=str(receipt))


def pre_c1_face_changes(ev, size):
    pairs = []
    evidence = []
    for k in (80, 96):
        if size == 'H150':
            directory = Path('results/runs/46743470285') / f'held-polish-K{k}'
            filename = f'held_K{k}_G4.json'
        else:
            directory = Path('results/runs/46743470377/held-d150')
            filename = f'D150-K{k}-G4.json'
        values = ev.published(directory, filename)
        peak = next(v for v in values if v['input'].endswith('forward-90.npz'))
        pairs.append(peak['byPhysicalFace'])
        evidence.append(str(directory / filename))
    fields = [('global', 'strainMin', 'strainMax', 'vmMaxMPa'),
              ('collar', 'collarStrainMin', 'collarStrainMax', 'collarVmMaxMPa')]
    differences = {}
    for face in ('exterior', 'interior'):
        a,b = (x[face] for x in pairs)
        for region,lower,upper,vm in fields:
            old = max(abs(a[lower]),abs(a[upper]))
            new = max(abs(b[lower]),abs(b[upper]))
            differences[f'{region}/{face}/maxAbsStrain'] = abs(old-new)/new
            differences[f'{region}/{face}/VM'] = abs(a[vm]-b[vm])/b[vm]
    passed = {region: max(v for k,v in differences.items() if k.startswith(region+'/')) <= .02
              for region in ('global','collar')}
    return dict(differences=differences, within_two_percent=passed), evidence


def a90(ev, size):
    is_h = size == 'H150'
    stage = '46755455380/held-trace' if is_h else '46838663806/held-trace-E192'
    directory = Path('results/runs') / stage
    elements = 96 if is_h else 192
    peak_name = f'C1-E{elements}-peak.json'
    peak = ev.published(directory, peak_name)
    solve = ev.published(directory, f'solve-C1-E{elements}.json')
    decision = ev.published(directory, 'C1-controlled-comparison.json')
    level = decision['levels'][-1]
    require(level['elements'] == elements and decision['edgeTraceAccepted'] and solve['stationarityTargetMet'],
            'The accepted radial A90 levels do not match')
    require(level['projectedGradientInf'] == solve['final']['projectedGradientInf'], 'Projected residual mismatch')
    face_path = Path('results') / (f'controlled_{size.lower()}_e{elements}_faces.json')
    faces = ev.read(face_path)
    for src in faces['inputs']:
        ev.read(src['path'], src['sha256'])
    traces_path = Path('results') / ('controlled_physical_face_trace_audit.json' if is_h else 'D150_E192_physical_face_trace_audit.json')
    traces = next(c for c in ev.read(traces_path)['cases'] if c['size'] == size)
    require(traces['summarySHA256'] == ev.inputs[str(directory / 'C1-controlled-comparison.json')] and
            traces['combinedAccepted'] and traces['bothStationary'], 'Final A90 trace check missing')
    face_delta = max_face_change(faces['byPhysicalFace'])
    face_signed = max(max(r['signedAndVMDeltas'].values()) for r in faces['byPhysicalFace'].values())
    require(max(face_delta, face_signed, traces['maxNonzeroRelative']) <= .02, 'A90 physical faces fail')
    original_path = Path('results/held_stationarity_crosscheck.json')
    levels = ev.read(original_path)['cases'][size]
    global_row = levels[-1]
    keys = ('U90G4Nmm', 'faceMin90', 'faceMax90', 'vonMises90MPa')
    for key in keys:
        require(global_row['adjacentRelativeToFiner'][key] <= global_row['observedTargets'][key], key)
    require(all(next(x for x in q['states'] if x['angleDeg'] == 90)['stationarityTargetMet'] for q in levels),
            'A90 global residual gate')
    historical_faces, global_face_sources = pre_c1_face_changes(ev, size)
    require(historical_faces['within_two_percent']['global'], 'C2 whole-shell physical-face peaks')
    row = dict(case=f'{size}_A90', status='accepted', level=f'K96/E{elements}', **metrics(peak),
               residual=level['projectedGradientInf'], residual_kind='projected', G4=str(directory / peak_name),
               adjacent=dict(global_pair='K80 -> K96 before C1 edge enrichment',
                   global_U=global_row['adjacentRelativeToFiner'][keys[0]], pre_C1_K80_K96_faces=historical_faces,
                   global_signed_envelope_VM_max=max(global_row['adjacentRelativeToFiner'][k] for k in keys[1:]),
                   radial_pair=f'K96/E{elements//2} -> K96/E{elements}',
                   radial_U=level['adjacentRelativeToFiner']['G4UNmm'],
                   radial_per_face_abs_VM_max=face_delta, radial_per_face_signed_VM_max=face_signed,
                   radial_per_face_nonzero_trace_max=traces['maxNonzeroRelative']),
               evidence=[str(original_path),str(directory / 'C1-controlled-comparison.json'),str(face_path),str(traces_path)] + global_face_sources)
    a_surfaces(row, peak)
    ev.provenance(directory, row)
    return row


def b_fixed(ev, size):
    is_h = size == 'H150'
    stage = '46761461471/reference-held-radial' if is_h else '46840612420/reference-held-d150'
    directory = Path('results/runs') / stage
    g4 = 'E96/' + ('fixed-local-global104-G4.json' if is_h else 'physical-G4.json')
    receipt = 'run.json' if is_h else 'run-E96.json'
    peak = ev.published(directory, g4, receipt)
    solve = ev.published(directory, 'E96/solve-C1-K104.json', receipt)
    if is_h:
        gd = Path('results/runs/46749608839/reference-held-edge-check')
        gf = 'fixed-local-global-crosscheck.json'
        g = ev.published(gd, gf)
        rf = 'E96/radial-convergence.json'
        r = ev.published(directory, rf)
        require(g['bothResidualsBelowTarget'] and g['metricsWithinTargets'] and r['accepted'] and
                r['originalStationarityPassed'], 'H150 fixed-B original gates')
        radial = r['relativeToFiner']
        glob = g['relativeToFiner']
        global_trace_max = max(abs(v) for d in g['oneSidedRelativeToPrior'].values() for v in d.values())
        evidence = [str(gd / gf), str(directory / rf)]
    else:
        gf, rf = 'K104/stage.json', 'E96/stage.json'
        g = ev.published(directory, gf, receipt)['comparison']
        r = ev.published(directory, rf, receipt)['comparison']
        require(all(q['accepted'] and q['bothStationary'] and not q['failedMetrics'] for q in (g,r)),
                'D150 fixed-B original gates')
        glob, radial = g['relativeToFiner'], r['relativeToFiner']
        global_trace_max = max(abs(v) for k,v in glob.items() if 'Trace/' in k)
        evidence = [str(directory / gf), str(directory / rf)]
    face_dir = Path('results/fixed_b_faces')
    face_names = ('H72E48','H104E48','H104E96') if is_h else ('DK72','DK104','DE96')
    comparison = ev.read(face_dir / 'comparison.json')['comparison']
    deltas = []
    for coarse, fine in zip(face_names, face_names[1:]):
        c = comparison[f'{coarse}-to-{fine}']
        ev.read(face_dir / (coarse+'.json'), c['coarserReceiptsSHA256'])
        replay = ev.read(face_dir / (fine+'.json'), c['finerReceiptsSHA256'])
        require(c['requestedPerFaceWithinTwoPercent'] and c['allSignedAndVMWithinTwoPercent'] and
                replay['archivedAggregateReproduced'], 'Fixed-B physical-face replay failed')
        deltas.append((c['maximumForFaceAbsoluteStrainAndVM'], max(c['relativeToFiner'].values())))
    require(replay['archivedG4SHA256']==ev.inputs[str(directory / g4)], 'Replay source and solver G4 differ')
    residual = solve['final']['whitenedGradInf']
    require(0 <= residual <= 2e-6, 'Fixed-B residual gate')
    row = dict(case=f'{size}_B_fixed', status='accepted',level='K104/E96',**metrics(peak),
               residual=residual, residual_kind='whitened', G4=str(directory / g4),
               adjacent=dict(global_pair='K72/E48 -> K104/E48', global_U=glob['U'],
                   global_signed_envelope_VM_max=max(glob[k] for k in ('strainMin','strainMax','vmMPa')),
                   global_trace_max=global_trace_max, global_per_face_abs_VM_max=deltas[0][0],
                   global_per_face_signed_VM_max=deltas[0][1], radial_pair='K104/E48 -> K104/E96',
                   radial_U=radial['U'], radial_original_all_max=max(radial.values()),
                   radial_per_face_abs_VM_max=deltas[1][0],radial_per_face_signed_VM_max=deltas[1][1]),
               evidence=evidence+[str(face_dir/'comparison.json'),str(face_dir/(face_names[-1]+'.json'))])
    for face,data in replay['faces']['global'].items():
        surface(row,data['maxAbsStrain'],data['vmMPa']['value'],face)
    ev.provenance(directory,row)
    return row


def a45(ev, size, directory):
    if not directory:
        return dict(case=f'{size}_A45',status='pending',reason='No accepted adjacent physical-face and residual receipts selected.')
    if size=='H150':
        c = ev.published(directory,'comparison.json')
        k = c['fineK']
        require(c['allCheckedTargetsPassed'] and c['bothStationary'] and c['size']==size and c['phaseDeg']==45,
                'H150 A45 adjacent pair is not accepted')
        native = ev.published(directory, f'H150-K{k}-source.json')
        residual=native['projectedGradientInf']
        adjacent=dict(pair=f"K{c['coarseK']} -> K{k}", U=c['G4EnergyRelative'],
                      torque=c['nativeRelative']['torqueNmmPerRad'], per_face_abs_VM_max=max(c['perFaceRequiredRelative'].values()),
                      signed_envelope_VM_max=max(c['globalSignedAndVMRelative'].values()), native_U=c['nativeRelative']['nativeUNmm'],
                      per_face_signed_VM_max_diagnostic=c['maximumSignedDiagnostic'])
        evidence=['comparison.json',f'H150-K{k}-source.json']
    else:
        c = ev.published(directory,'D150-45-adjacent.json')
        lo,hi = c['levels'][-2:]
        k=hi['K']
        require(c['accepted'] and hi['accepted'] and hi['envelopeAccepted'] and hi['stationarityTargetMet']
                and lo['stationarityTargetMet'],'D150 A45 adjacent pair is not accepted')
        f=hi['physicalFaceComparison']
        require(f['requestedPerFaceWithinTwoPercent'],'D150 A45 physical faces fail')
        delta=hi['relativeToFiner']
        adjacent=dict(pair=f"K{lo['K']} -> K{k}", U=delta['G4UNmm'],torque=delta['torqueNmmPerRad'],
                      per_face_abs_VM_max=f['maximumRequestedRelative'],
                      signed_envelope_VM_max=max(delta[n] for n in ('surfaceMin','surfaceMax','vonMisesMPa')),
                      per_face_signed_VM_max_diagnostic=f['maximumSignedRelative'])
        evidence=['D150-45-adjacent.json']
        residual=hi['projectedGradientInf']
    name=f'{size}-K{k}-G4.json'
    peak=ev.published(directory,name)[0]
    require(peak['deg']==45 and 0<=residual<=2e-5 and adjacent['U']<=.01 and adjacent['torque']<=.01
            and max(adjacent['per_face_abs_VM_max'],adjacent['signed_envelope_VM_max'])<=.02,'A45 numerical gates')
    row=dict(case=f'{size}_A45',status='accepted',level=f'K{k}',**metrics(peak),G4=str(directory / name),
             residual=residual,residual_kind='projected',adjacent=adjacent,evidence=[str(directory / f) for f in evidence])
    a_surfaces(row,peak)
    ev.provenance(directory,row)
    return row


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path.cwd())
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--h45',type=Path,help='Run directory relative to --root, containing an accepted H150 comparison')
    p.add_argument('--d45',type=Path,help='Run directory relative to --root, containing an accepted D150 comparison')
    a=p.parse_args()
    ev=Evidence(a.root)
    rows=[a90(ev,'H150'),a90(ev,'D150'),b_fixed(ev,'H150'),b_fixed(ev,'D150'),a45(ev,'H150',a.h45),a45(ev,'D150',a.d45)]
    for row in rows:
        if row['status'] == 'accepted':
            row['G4_sha256'] = ev.inputs[row['G4']]
    output=dict(control_A90_scope='Separate pre-C1 global-K checks and local E checks at fixed K96. No coupled K/E convergence rate or continuum error bound.',
                A45_signed_diagnostic_scope='For A45, per_face_signed_VM_max_diagnostic is the largest relative change among all twelve signed-strain and VM values. The acceptance checks use the signed whole-shell envelope and the eight per-face absolute-strain and VM peaks.',
                scope='0.6 mm physical shell. A: fixed end patches, phase and full lobe amplitude prescribed. B: fixed patches with lobe amplitude free.',
                relative_difference='abs(fine-coarse)/abs(fine), dimensionless. U and both components use the same physical original-span G4.',
                rows=rows,input_file_sha256=ev.inputs)
    a.out.mkdir(parents=True,exist_ok=True)
    (a.out/'control_cases.json').write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
    fields=['case','status','level','U_J','Um_J','Ub_J','exterior_abs_strain_pct','exterior_VM_MPa',
            'interior_abs_strain_pct','interior_VM_MPa','residual','residual_kind','run','source_commit','G4','G4_sha256',
            'global_pair','global_U','pre_C1_K80_K96_faces','radial_pair','radial_U','radial_per_face_abs_VM_max',
            'radial_per_face_nonzero_trace_max','adjacent_differences_json']
    with (a.out/'control_cases.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore',lineterminator='\n')
        w.writeheader()
        for row in rows:
            item = dict(row)
            details = row.get('adjacent',{})
            item.update({k:v for k,v in details.items() if k in fields})
            if 'pre_C1_K80_K96_faces' in item:
                item['pre_C1_K80_K96_faces'] = json.dumps(item['pre_C1_K80_K96_faces'], separators=(',',':'))
            if details:
                item['adjacent_differences_json'] = json.dumps(details,separators=(',',':'))
            w.writerow(item)


if __name__=='__main__':
    main()

