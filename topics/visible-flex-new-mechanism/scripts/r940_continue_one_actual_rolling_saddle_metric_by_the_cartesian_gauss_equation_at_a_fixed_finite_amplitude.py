"""Refine one fixed negative-curvature disk source using the Cartesian position and its ruling velocity."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.fft import irfft, rfft, rfftfreq
from scipy.interpolate import CubicSpline, RectBivariateSpline

from r940_carry_a_two_dimensional_compact_curvature_source_through_a_real_cylindrical_rolling_port_with_nonzero_outgoing_height_and_slope import moments
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import load_single
from r940_evaluate_the_explicit_convex_parallel_body_behind_two_separately_moving_planar_rim_arcs import ClosedCarrier
from r940_move_the_entire_free_material_sphere_by_a_positive_flow_and_carry_the_physical_offsets import coordinate, rotating


def metric(x, y, source_radius, beta):
    u, v = x / source_radius, y / source_radius
    line, first = moments(u, v, 4)
    _, lower = moments(u, v, 3)
    a = 1 + beta * source_radius**2 * first / 2
    ax = -4 * beta * source_radius * u * lower
    ay = beta * source_radius * line / 2
    curvature_determinant = -beta * a * np.maximum(1-u*u-v*v, 0)**4 / 2
    return a, ax, ay, curvature_determinant


def derivative_in_frame(vector, ordinary_derivative, curvature):
    result = ordinary_derivative.copy()
    result[:, 0] += curvature * vector[:, 2]
    result[:, 2] -= curvature * vector[:, 0]
    return result


def integrate(phi, x, zcuts, steps, kernel):
    co, si = np.cos(phi), np.sin(phi)
    curvature = kernel['curvature']
    wave = (2j*np.pi*rfftfreq(len(x), x[1]-x[0]))[:, None]
    first_wave = wave.copy()
    first_wave[-1] = 0
    zhalf = np.linspace(zcuts[0], zcuts[-1], 2*steps+1)
    z = zhalf[:, None]
    a, ax, ay, kdet = metric(co*x + si*z, -si*x + co*z, kernel['w'], kernel['beta'])
    christoffel_x = (ax * si**2 + 2*ay*si*co) / a
    christoffel_y = -a * ay * si**2
    gamma_x = co*christoffel_x - si*christoffel_y
    gamma_z = si*christoffel_x + co*christoffel_y
    min_abs_bxx = np.inf
    min_area = np.inf

    def rhs(state, i):
        nonlocal min_abs_bxx, min_area
        position, speed = state
        coefficients = rfft(state, axis=1)
        derivatives = irfft(coefficients*first_wave, n=len(x), axis=1)
        dx, dx_speed = derivatives
        dxx = irfft(coefficients[0]*wave**2, n=len(x), axis=0)
        tangent = derivative_in_frame(position, dx, curvature)
        tangent[:, 0] += 1
        velocity = speed.copy()
        velocity[:, 1] += 1
        second = derivative_in_frame(dx, dxx, curvature)
        second = derivative_in_frame(tangent, second, curvature)
        mixed = derivative_in_frame(speed, dx_speed, curvature)
        normal = np.cross(tangent, velocity)
        area = np.linalg.norm(normal, axis=1)
        normal /= area[:, None]
        k = np.einsum('ij,ij->i', second, normal)
        m = np.einsum('ij,ij->i', mixed, normal)
        min_abs_bxx = min(min_abs_bxx, float(-k.max()))
        min_area = min(min_area, float(area.min()))
        if not (min_abs_bxx > .12 and min_area > .6):
            raise ArithmeticError((i, phi, min_abs_bxx, min_area))
        last = (kdet[i] + m*m)/k
        accel = gamma_x[i,:,None]*tangent + gamma_z[i,:,None]*velocity + last[:,None]*normal
        return np.stack((speed, accel))

    state = np.zeros((2,len(x),3))
    result = [state[0].copy()]
    step = (zcuts[-1]-zcuts[0]) / steps
    stride = steps // (len(zcuts)-1)
    assert stride*(len(zcuts)-1) == steps
    for j in range(steps):
        i = 2*j
        k1 = rhs(state, i)
        k2 = rhs(state + .5*step*k1, i+1)
        k3 = rhs(state + .5*step*k2, i+1)
        k4 = rhs(state + step*k3, i+2)
        state += (step/6)*(k1+2*k2+2*k3+k4)
        if (j+1)%stride==0:
            result.append(state[0].copy())
    return np.stack(result, axis=1), min_abs_bxx, min_area


def smooth(q):
    t = np.clip(q, 0, 1)
    return t**3*(10+t*(-15+6*t)), 30*t*t*(1-t)**2


def evaluate(m, phi, x, z, field, kernel, carrier, hardnormal):
    basis = rotating(phi)
    rel = m - kernel['center']
    xq, zq = (rel @ basis.T).T
    zs = np.maximum(zq, z[0])
    v = []; vx = []; vz = []
    for component in range(3):
        scalar = RectBivariateSpline(x, z, field[:,:,component], kx=5, ky=5, s=0)
        v.append(scalar.ev(xq, zs))
        vx.append(scalar.ev(xq, zs, dx=1))
        vz.append(scalar.ev(xq, zs, dy=1))
    v, vx, vz = [np.column_stack(i) for i in (v,vx,vz)]
    # Literal C2 gluing to the prescribed incoming rolling cylinder and the hard half-plane.
    inbound, dz = smooth((zq+.030)/.005)
    hard, dh = smooth((rel@hardnormal+.054)/.015)
    active = inbound*hard
    dn = basis@hardnormal
    vx = active[:,None]*vx + (inbound*dh*dn[0]/.015)[:,None]*v
    vz = active[:,None]*vz + (dz*hard/.005+inbound*dh*dn[1]/.015)[:,None]*v
    v = active[:,None]*v
    X, frame, k = coordinate(carrier, m @ basis.T)
    assert np.max(np.abs(k-kernel['curvature'])) < 1e-10
    px = derivative_in_frame(v, vx, kernel['curvature']); px[:,0] += 1
    pz = vz.copy(); pz[:,1] += 1
    D = np.stack((px,pz), axis=-1) @ basis
    a, _, _, _ = metric(rel[:,0], rel[:,1], kernel['w'], kernel['beta'])
    D[:,:,0] /= a[:,None]
    defect = D.transpose(0,2,1)@D - np.eye(2)
    err = np.max(abs(np.linalg.eigvalsh(defect)), axis=1)
    return X+(frame@v[:,:,None])[:,:,0], frame@np.stack((px,pz),axis=-1)@basis, err


def main():
    cfg = json.loads(Path(sys.argv[1]).read_text())
    previous = json.loads(Path(sys.argv[2]).read_text())
    waist = json.loads(Path(sys.argv[3]).read_text())['waists']
    pg = load_single(sys.argv[4])
    carrier = ClosedCarrier(waist[pg['waist']], pg)
    kernel = dict(center=np.array(previous['center']), w=previous['source_radius'],
                  beta=previous['amplitude'], curvature=.9995)
    poly = np.array(pg['material_vertices_ccw'])
    j = pg['bour_side_index']
    edge = poly[(j+1)%len(poly)] - poly[j]
    hardnormal = np.array([edge[1],-edge[0]]) / np.linalg.norm(edge)
    l,r,b,t = previous['rectangle']
    xg, yg = np.meshgrid(np.linspace(l,r,39),np.linspace(b,t,83))
    all_m = np.column_stack((xg.ravel(),yg.ravel()))
    rng = np.random.default_rng(197705)
    fixed = np.vstack((all_m, rng.uniform((l,b),(r,t),(1600,2))))
    out = Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    report=[]
    for n, layers, steps, phases in cfg['refinements']:
        x = np.linspace(-.36,.36,n,endpoint=False)
        z = np.linspace(-.03,.17,layers+1)
        angles = np.linspace(0,.86,phases)
        sections=[]; min_k=1.; min_j=1.
        for a in angles:
            field,klo,jlo=integrate(a,x,z,steps,kernel)
            min_k=min(klo,min_k);min_j=min(jlo,min_j);sections.append(field)
        sections=np.stack(sections)
        tested=np.unique(np.r_[angles,.5*(angles[:-1]+angles[1:]),.86*np.array([.0713,.3471,.6343,.9864])])
        weights=CubicSpline(angles,np.eye(phases),axis=0)(tested)
        peak=0.;on_grid=0.;worst=None;local=[]
        for a,coeff in zip(tested,weights):
            field=np.tensordot(coeff,sections,axes=1)
            m=np.vstack((fixed,kernel['center']+.045*np.array([np.sin(a),np.cos(a)])))
            Y,D,err=evaluate(m,a,x,z,field,kernel,carrier,hardnormal)
            idx=int(err.argmax()); v=float(err[idx])
            if v>peak:
                peak=v;worst=[float(a)]+m[idx].tolist()
            if np.min(abs(a-angles))<1e-11:
                on_grid=max(on_grid,v)
            local.append([float(a),v,Y[-1].tolist(),D[-1].tolist()])
        record=dict(x=n,z=layers,steps=steps,phases=phases,tested=int(len(tested)*len(m)),
                    max_relative=peak,max_at_phase_nodes=on_grid,worst=worst,
                    minimum_evolution_curvature=min_k,minimum_area=min_j,outlets=local)
        report.append(record)
        print('REFINED',json.dumps({k:v for k,v in record.items() if k!='outlets'}),flush=True)
        (out/'cartesian-continuation.json').write_text(json.dumps(report))
        np.savez_compressed(out/'actual-open-port-world-in-the-rolling-frame.npz',x=x,z=z,phi=angles,field=sections)
if __name__=='__main__':
    main()
