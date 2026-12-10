"""Unrelaxed q151 at fixed phase. Read original G2 and G4 integrals only."""
from hashlib import sha256
import json
from math import pi
from pathlib import Path

# Execute from the engineering directory. Geometry and law: REPORT §§1–2.
run = '46709564962'
src = '330d45e32dd5148665a903919da37d2f45266dbc'
angles = (30, 45, 60, 90)
E, nu, h = 1300., .38, .6
delta = 5.590867e-7
d = delta/(1-delta)
c = delta + (1+delta)*(2*d+d*d)*(1+nu)/(1-nu)
# Model length units cancel in A/rho^2. R152 and R153, via REPORT §1.
D, rho = 3., .30
if not (2.98005629 < D and 2.9798748*.10325050 > rho):
    raise ValueError('tube dimensions')
norm = E*h**3/(24*(1-nu*nu)*1000)*2*(1+nu)*pi*((D+rho)/rho)**3
loss = 2*c/(1-c)*norm
mem_upper = 4 + 2*(1+nu)*(1+delta)/((1-nu)*(1-delta))

def read(job, level, lock):
    base = Path('results/runs') / run / job
    raw = (base/'run.json').read_bytes()
    info = json.loads(raw)
    if (sha256(raw).hexdigest(), info['run_id'], info['source_sha'], info['job']) != (lock, run, src, job):
        raise ValueError(job)
    name = 'direct_q151_'+level+'.json'
    raw = (base/name).read_bytes()
    if sha256(raw).hexdigest() != info['hashes'][name]:
        raise ValueError(name)
    data = json.loads(raw)
    rows = []
    for angle in (0,)+angles:
        p, = (r for r in data if r['alpha_deg'] == angle)
        m, b = p['Um_Nmm']/1000, p['Ub_Nmm']/1000
        if not angle:
            if m or b:
                raise ValueError('nonzero natural energy')
            continue
        rows.append([b, m, b-loss, b+loss+mem_upper*m])
    return dict(path=str(base/name), sha256=info['hashes'][name], rows=rows)

g2 = read('phase-coarse', 'n256_g2', '112425c464eff757f2f9438a2a68ab057f0e070b44ea25cb6b01d9f29b9563ff')
g4 = read('phase-fine', 'n512_g4', '5438f954a88af90f129cdb4be1e9b7678775a1cf47db92b22a4d67fd84f4ec2f')
pairs = list(zip(g2['rows'], g4['rows']))
percent = [max(100*abs(x[i]-y[i])/abs(y[i]) for x,y in pairs) for i in range(4)]
result = dict(source=src, run=run, h_mm=h, angles_deg=angles,
              status='continuum expressions evaluated with sampled integrals, no quadrature enclosure',
              relative_norm_allowance=c, natural_b_norm2_bound_J=norm, loss_J=loss,
              membrane_derivative_multiplier_upper=mem_upper,
              columns_J=['Ub', 'Um', 'Ub_minus_loss', 'upper_with_Um'],
              G2=g2, G4=g4, max_adjacent_percent_vs_G4=percent,
              passes_2pct=[v <= 2 for v in percent],
              max_Um_gap_J=max(abs(x[1]-y[1]) for x,y in pairs),
              G4_min_Ub_minus_loss_J_by_h_mm={
                  str(t): min(y[2] for x,y in pairs)*(t/h)**3 for t in (.1,.2,.4,.6,.8)})
print(json.dumps(result, allow_nan=False, indent=2))
