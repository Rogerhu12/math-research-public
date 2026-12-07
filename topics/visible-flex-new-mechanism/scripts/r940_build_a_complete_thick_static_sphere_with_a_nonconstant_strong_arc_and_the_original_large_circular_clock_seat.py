"""Rebuild the whole closed carrier after changing its strong arc and preserving its moving circular seat."""
import ast
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

config_file, output_dir = map(Path, sys.argv[1:3])
config = json.loads(config_file.read_text())
output_dir.mkdir(parents=True, exist_ok=True)
seat_source = Path(config['seat_source']).read_text()
carrier_source = Path(config['parallel_source']).read_text()
g = dict(cfg={'angular_resolution': 2048, 'export_angles': 256}, np=np)
# The original ODE and the reconstruction by two mirrors are unchanged. Only kappa on its strong interval changes.
head = seat_source[seat_source.index('B=3.55'):seat_source.index('sol=solve_ivp')]
exec(compile('from scipy.special import expit\n'+head, config['seat_source'], 'exec'), g)
base_curvature = g['curvature']
first = g['sp0']
amplitude = float(config['tangent_angle_amplitude'])

def curved_strong(u):
    old, derivative = base_curvature(u)
    x = np.asarray(u) / first
    inside = (x >= 0) & (x <= 1)
    t = np.clip(x, 0, 1)
    power = 1 - t*t
    perturbation = power**5 * (1-13*t*t)
    slope = (-10*t*power**4*(1-13*t*t)-26*t*power**5) / first
    return old+amplitude*np.where(inside, perturbation, 0.), derivative+amplitude*np.where(inside, slope, 0.)

g['curvature'] = curved_strong
g['sol'] = solve_ivp(g['quarter_ode'], (0, g['qq']), [0, 0, 0], dense_output=True,
                     method='DOP853', rtol=2.3e-14, atol=2e-16, max_step=.008).sol
angle, negative_a, half_b = g['sol'](g['qq'])
g['A'], g['b'] = -negative_a, half_b
module = ast.parse(seat_source)
needed = {'profile', 'Jet', 'asjet', 'select', 'smoothstep', 'sphere_tri'}
for node in module.body:
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in needed:
        exec(compile(ast.Module(body=[node], type_ignores=[]), config['seat_source'], 'exec'), g)
assert abs(angle - np.pi/2) < 1e-10
period = float(g['P'])
s = np.arange(config['export_angles'])*period/config['export_angles']
xy, nn, tang, k, ks = g['profile'](s)
heights = np.unique(np.r_[np.linspace(0.,1.525,46),1.08,1.10])
wall = np.zeros((len(heights),len(s),6,3))
wall[:,:,0,0] = xy[None,:,0]
wall[:,:,0,1] = heights[:,None]
wall[:,:,0,2] = xy[None,:,1]
wall[:,:,1,0] = tang[None,:,0]
wall[:,:,1,2] = tang[None,:,1]
wall[:,:,2,1] = 1.
wall[:,:,3,0] = -k*nn[:,0]
wall[:,:,3,2] = -k*nn[:,1]
norm = np.zeros((len(heights),len(s),3))
norm[:,:,0] = nn[None,:,0]
norm[:,:,2] = nn[None,:,1]
two = np.concatenate((wall[:0:-1]*[1.,-1.,1.],wall))
two[:len(wall)-1,:,[2,4]] *= -1
reference = dict(upper_wall_y=heights,world_six_global_rows=two,world_normal=np.concatenate((norm[:0:-1],norm)),
                 material_s=s,period=period)
env = dict(config=config, out=output_dir, y0=1.526, A=g['A'], b=g['b'], P=period, ref=reference, g=g,
           np=np, quad=quad, brentq=brentq, leggauss=leggauss, json=json)
# Import the existing physical cap constructors and their arclength root and world-mesh exporter.
exec(compile(carrier_source[carrier_source.index('r=config['):carrier_source.rindex('save()')],
             config['parallel_source'], 'exec'),env)
env['wall_lengths'] = lambda: np.array([env['y0'],env['y0']])
env['save']()
name = 'complete-nonconvex-racetrack-carrier-with-returning-weak-axis-and-horizontal-offsets.npz'
(output_dir/name).rename(output_dir/'complete-nonconstant-strong-arc-carrier-with-unchanged-large-circular-seat.npz')
summary = json.loads((output_dir/'full-returning-shape-summary.json').read_text())
summary.update(strong_profile_amplitude=amplitude, mean_strong_turn=first, upper_wall_ends_at=float(heights[-1]),
               literal_hard_half_height=1.08, real_clock=4., marked_bound=g['A']-np.hypot(g['b'],g['qq']-4.),
               waist_half_axes=[g['A'],g['b']], all_four_waist_stations=s[::len(s)//4].tolist())
(output_dir/'new-complete-carrier.json').write_text(json.dumps(summary,indent=2))
print('new literal marked bound',summary['marked_bound'],'half axes',summary['waist_half_axes'],flush=True)
