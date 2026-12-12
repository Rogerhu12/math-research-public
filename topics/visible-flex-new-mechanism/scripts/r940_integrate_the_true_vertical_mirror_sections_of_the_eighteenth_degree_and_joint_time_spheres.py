"""Directed Green integrals on the original T18 and the actual JT54 initial meridians."""
import ast
import hashlib
import json
from math import comb
from pathlib import Path

import numpy as np
from flint import arb as A, arb_mat as Matrix, ctx
from scipy import sparse as sp

import r940_118_physical_source as src
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc


def basis_at(knots, span, x, degree):
    values = {span: A(1)}
    for level in range(1, degree + 1):
        following = {}
        for i, weight in values.items():
            denominator = knots[i + level] - knots[i]
            following[i] = following.get(i, A(0)) + weight * (x - knots[i]) / denominator
            following[i - 1] = following.get(i - 1, A(0)) + weight * (knots[i + level] - x) / denominator
        values = following
    return values


def bernstein_value(coefficients, q):
    a = list(coefficients)
    while len(a) > 1:
        a = [(1 - q) * x + q * y for x, y in zip(a, a[1:])]
    return a[0]


def unpack_mirrors(root, grid, m):
    code = (root / 'joint-time-position-source.py').read_text()
    definitions = [v for v in ast.parse(code).body if isinstance(v, ast.FunctionDef)
                   and v.name in ('eliminate', 'operators')]
    assert len(definitions) == 2
    env = dict(np=np, sp=sp)
    exec(compile(ast.Module(body=definitions, type_ignores=[]), '<pinned-joint-time-packing>', 'exec'), env)
    with np.load(root / 'tangent-0.npz', allow_pickle=False) as corrected:
        assert corrected['times'][0] == 0
        raw = corrected['coeff'][0].copy()
    ops = env['operators'](grid, m, False)
    traces = []
    for trace in ops:
        assert trace.shape[1] == len(raw)
        values = []
        for i in range(trace.shape[0]):
            start, end = trace.indptr[i:i+2]
            if start == end:
                values.append(A(0))
            else:
                assert end == start + 1 and abs(trace.data[start]) == 1
                values.append(int(trace.data[start]) * src.exact(raw[trace.indices[start]]))
        sides = []
        for side in range(2):
            j = side * m
            sides.append([(values[k+j] + 4*values[k+j+1] + values[k+j+2]) / 6
                          for k in range(0, len(values), m+3)])
        traces.append(sides)
    return traces


def run(options, root, out):
    ctx.prec = options['precision']
    cfg = json.loads((root/'controls.json').read_text())
    item = cfg['sources'][0]
    member = root / item['input']
    assert hashlib.sha256(member.read_bytes()).hexdigest() == item['sha']
    raw = np.load(member, allow_pickle=False)
    V, shared, K, n = src.bycontrol(cfg, raw)
    src.waist_k = shared
    pose = V[0]
    scale = src.exact(raw['x'][0]).exp()
    cfg.update(L=A(str(cfg['length'])), C=A(str(cfg['perimeter_scale'])), k0=A(1),
               mesh=[A(str(x)) for x in cfg['knots']],
               top=max(2*cfg['modes']+1, 4*cfg['seam_order'], 2*n))
    _, ax, ay = arc.angle_data(pose[:n], options['quadrant'], options['angular_order'], cfg['C'])
    coefficients = src.bernstein(cfg, pose[n:], K)
    joint = options['joint_time_sections']
    grid = sorted(set(cfg['knots'] + joint['radial_add']))
    U = [A(str(v)) for v in grid]
    ext = [2*U[0]-v for v in U[3:0:-1]] + U + [2*U[-1]-v for v in U[-2:-5:-1]]
    traces = unpack_mirrors(root, grid, joint['angular'])
    nodes = [A(2*i+1)/12 for i in range(6)]
    interpolation = Matrix([[comb(5,j)*x**j*(1-x)**(5-j) for j in range(6)] for x in nodes]).inv()
    areas = [[A(0), A(0)], [A(0), A(0)]]
    axes = [[A(0), A(0)], [A(0), A(0)]]
    for side in range(2):
        phi = arc.boundary_vector(pose[:n], shared, ax, ay, cfg['C'], cfg['top'], side)
        base = [row[0]*scale for row in (coefficients*Matrix([[a] for a in phi])).tolist()]
        for k,(left,right) in enumerate(zip(U,U[1:])):
            old = int(np.searchsorted(cfg['knots'], (grid[k]+grid[k+1])/2)-1)
            x = [left+(right-left)*node for node in nodes]
            basis = [basis_at(ext,k+3,v,3) for v in x]
            jets = []
            for axis in (side,2):
                control = base[18*old+6*axis:18*old+6*axis+6]
                world = [bernstein_value(control,(v-cfg['mesh'][old])/(cfg['mesh'][old+1]-cfg['mesh'][old])) for v in x]
                perturb = [sum(weight*traces[axis][side][i] for i,weight in B.items()) for B in basis]
                jets.append((interpolation*Matrix([[v,v+d] for v,d in zip(world,perturb)])).tolist())
            for changed in range(2):
                y,z = [[v[changed] for v in row] for row in jets]
                if k==0:
                    axes[changed][side] = y[0]
                product = src.times(y,[5*(b-a) for a,b in zip(z,z[1:])])
                areas[changed][side] += 4*sum(product)/len(product)
    result = {}
    for name,(ay,ax),(x,y) in zip(('T18','JT54'),areas,axes):
        delta=ay-ax
        result[name]=dict(x=str(x),y=str(y),axis_change=str(x-y),area_y=str(ay),area_x=str(ax),
                          difference=str(delta),volume_change_lower=str((2*A(joint['extra_width'])*abs(delta)).lower()))
    result['radial_cells']=len(grid)-1
    result['extra_width']=joint['extra_width']
    (out/'directed-true-mirror-sections-of-the-physical-parent-and-corrected-sphere.json').write_text(json.dumps(result,indent=2)+'\n')
    print('DIRECTED PHYSICAL INITIAL MIRROR SECTIONS ON THE TWO TIME FAMILIES',json.dumps(result),flush=True)
