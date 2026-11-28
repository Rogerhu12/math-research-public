"""Directed radial consumer for the continuous R766 ODE or its actual two-cap Hermite position.

Input numerators and positive denominators are JSON integers or rational strings.
All cell bounds must already enclose the whole radial cell and material circle.
No scientific matrix, angular sample or old terminal observation is reconstructed.
"""
import argparse
import hashlib
import json
import math
import os
from fractions import Fraction
from pathlib import Path

Q = Fraction
PI_UP = Q(355, 113)
SQRT_BITS = 144
ORDERS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def exact(value):
    if type(value) not in (int, str):
        raise ValueError('Use an integer or a rational enclosure string.')
    return Q(value)


def positive(value):
    value = exact(value)
    if value < 0:
        raise ValueError('Negative magnitude in a directed bound.')
    return value


def upper_root(value):
    scale = 1 << SQRT_BITS
    top = value.numerator * scale * scale
    low = math.isqrt(top // value.denominator)
    return Q(low if low * low * value.denominator == top else low + 1, scale)


def triples(row, key):
    a = [positive(x) for x in row[key]]
    if len(a) != 3:
        raise ValueError('The zeroth, first and second material angle bounds are all required.')
    return a


def hashes(table):
    if not isinstance(table, dict) or not table:
        raise ValueError('A nonempty upstream enclosure identity is required.')
    for value in table.values():
        if not isinstance(value, str) or len(value) != 64 or any(ch not in '0123456789abcdef' for ch in value):
            raise ValueError('Physical and upstream proof identities must be SHA256 digests.')


def parse_cells(data):
    hashes(data['source_and_proof_sha256'])
    if data['bounds_scope'] != 'entire_radial_cells_and_material_circle':
        raise ValueError('A sampled angular/radial maximum does not enclose these integrals.')
    a, b = [exact(x) for x in data['material_endpoints']]
    constants = ('0.075','0.105','0.175','0.22')
    mode = data['coordinate_constants']
    if mode == 'declared_decimal':
        ra, low, high, rb = map(Q,constants)
    elif mode == 'literal_binary64':
        ra, low, high, rb = [Q.from_float(float(v)) for v in constants]
    else:
        raise ValueError('Declare the exact mathematical or actual binary64 radial constants.')
    if (a,b) != (ra,rb):
        raise ValueError('The complete R766 material from its own cap radii is required.')
    cells = []
    next_edge = a
    for row in data['cells']:
        l, u = [exact(x) for x in row['edges']]
        if l != next_edge or u <= l or u > b:
            raise ValueError('A repeated, missing or out-of-order material interval was supplied.')
        next_edge = u
        cell = {k:positive(row[k]) for k in ('m_lower','m_upper','mprime_abs','gamma_norm',
                                            'codazzi_norm','codazzi_phi_norm','design_shape_norm')}
        if not 0 < cell['m_lower'] <= cell['m_upper']:
            raise ValueError('A positive target metric lower bound is required.')
        cell.update(l=l, u=u, source=row, joining_band=(low,high))
        cells.append(cell)
    if not cells or next_edge != b:
        raise ValueError('The complete raw material interval must be present.')
    return a, b, cells


def codazzi(cells):
    # t measures distance from the outer face of this actual cell.
    e, ep, d, dp = [Q(0)] * 4
    for cell in reversed(cells):
        c, cp, g = (cell[k] for k in ('codazzi_norm','codazzi_phi_norm','gamma_norm'))
        m = cell['m_upper']
        h = cell['u'] - cell['l']
        v = cp + (g + e) * c
        # e(t)=e+c*t and ep(t)=ep+v*t+c^2*t^2/2 are exact polynomial majorants.
        dp += m * ((ep + (g+e)*e)*h + (v + (g+2*e)*c)*h*h/2 + c*c*h**3/2)
        d += m * (e*h + c*h*h/2)
        ep += v*h + c*c*h*h/2
        e += c*h
        cell.update(e=e, ep=ep, d=d, dp=dp)


def cutoff(l, u, inner, joining_band):
    low, high = joining_band
    if u <= low:
        return (Q(inner), Q(0), Q(0))
    if l >= high:
        return (Q(not inner), Q(0), Q(0))
    w = high - low
    return Q(1), Q(15)/(8*w), Q(6)/(w*w)


def hermite_bridge(data, cells):
    meta = data['hermite_bridge']
    hashes(meta['finite_coefficients_and_enclosure_sha256'])
    T = triples(meta, 'outer_frame_jet_errors')
    A0 = triples(meta, 'outer_position_jet_errors')
    outer_values = None
    for index in range(len(cells)-1, -1, -1):
        cell = cells[index]
        raw = cell['source']['bridge']
        S, Y, Yr, W = (triples(raw, key) for key in
                        ('matrix_defect','velocity_mismatch','radial_velocity_mismatch','omega'))
        m, mr, h = cell['m_upper'], cell['mprime_abs'], cell['u']-cell['l']
        def coupling(j, values, include_current):
            return sum(math.comb(j,i)*values[i]*W[j-i] for i in range(j+int(include_current)))
        # Right orthogonal flow removes the zeroth-generator amplification term.
        for j in range(3):
            T[j] += h*(S[j]+coupling(j,T,False))
        A1 = [Y[j]+m*T[j] for j in range(3)]
        A2 = [Yr[j]+mr*T[j]+m*(S[j]+coupling(j,T,True)) for j in range(3)]
        if outer_values is None:
            # This uses whole-cell derivative bounds on the two derivatives at b.
            outer_values = [A0.copy(), A1, A2]
        A0 = [A0[j]+h*A1[j] for j in range(3)]
        cell['bridge_raw'] = [A0, A1, A2]
    inner_values = cells[0]['bridge_raw']
    a, b = cells[0]['l'], cells[-1]['u']
    for cell in cells:
        l, u, raw = cell['l'], cell['u'], cell['bridge_raw']
        bridge = {(p,j):raw[p][j] for p,j in ORDERS}
        for inner, rad, values in ((True,a,inner_values),(False,b,outer_values)):
            x = max(abs(l-rad), abs(u-rad))
            c0,c1,c2 = cutoff(l,u,inner,cell['joining_band'])
            for p,j in ORDERS:
                a0,a1,a2 = (values[i][j] for i in range(3))
                v = a0+x*a1+x*x*a2/2
                vr = a1+x*a2
                bridge[p,j] += (c0*v,c1*v+c0*vr,c2*v+2*c1*vr+c0*a2)[p]
        rounding = [positive(v) for v in cell['source']['bridge']['stored_integral_and_lift_jet_roundoff']]
        if len(rounding) != len(ORDERS):
            raise ValueError('Stored integral, lift, and declared evaluation errors are required for all six jets.')
        for pair, err in zip(ORDERS, rounding):
            bridge[pair] += err
        cell['bridge_extra'] = bridge


def directed_report(data):
    a, b, cells = parse_cells(data)
    kind = data['representative']
    if kind not in ('continuous_SO3_development', 'finite_Hermite_position'):
        raise ValueError('Declare the physical position representative.')
    if kind == 'finite_Hermite_position':
        hermite_bridge(data,cells)
    codazzi(cells)
    edge = cells[0]
    e, ep, d, dp = (edge[k] for k in ('e','ep','d','dp'))
    anchor = positive(data['inner_frame_one_angle_operator_error'])
    jitter = min(Q(2), anchor+PI_UP*e)
    if 'inner_frame_all_angles_operator_error' in data:
        jitter = min(jitter, positive(data['inner_frame_all_angles_operator_error']))
    v = [jitter, jitter+e, jitter+2*e+ep+e*e]
    z1 = a*jitter+d
    z = [positive(data['inner_center_minus_developed_mean_norm'])+PI_UP*z1/2,
         z1,a*(jitter+e)+dp]
    answer = []
    for cell in cells:
        l,u = cell['l'],cell['u']
        m, ml, mr = cell['m_upper'],cell['m_lower'],cell['mprime_abs']
        c0,c1,c2 = cutoff(l,u,True,cell['joining_band'])
        L = {}
        x = u-a
        for p,j in ORDERS:
            base = z[j]+x*v[j]
            L[p,j] = (c0*base,c1*base+c0*v[j],c2*base+2*c1*v[j])[p]
            L[p,j] += cell.get('bridge_extra',{}).get((p,j),Q(0))
        e,ep,d,dp = (cell[k] for k in ('e','ep','d','dp'))
        U = upper_root((L[1,0]/ml)**2 + ((d+L[0,1])/l)**2)
        eta = 2*U+U*U
        A = (L[2,0]+mr*L[1,0]/ml)/ml**2
        H = (m*e+L[1,1]+(d+L[0,1])/l)/(ml*l)
        D = (u*e+dp+L[0,2]+u*L[1,0]/ml**2)/l**2
        curv = None if U>=1 else (cell['design_shape_norm']+max(A+H,D+H))/(1-U)**2
        answer.append(dict(edges=[str(l),str(u)],transport=[str(t) for t in (e,ep,d,dp)],
                           position_or_position_error_from_outer_development=str(L[0,0]),
                           tangent_perturbation=str(U),normalized_Gram_operator_upper=str(eta),
                           true_curvature_operator_upper=None if curv is None else str(curv),
                           oriented_normal_difference_upper=None if U>=1 else str(upper_root(Q(2))*U)))
    return dict(source_and_proof_sha256=data['source_and_proof_sha256'],representative=kind,
                coordinate_constants=data['coordinate_constants'],
                inner_frame_upper=str(jitter),all_cells=answer,
                bridge_identity=data['hermite_bridge']['finite_coefficients_and_enclosure_sha256']
                    if kind=='finite_Hermite_position' else None,
                curvature_available_on_all_cells=all(x['true_curvature_operator_upper'] is not None for x in answer),
                scope='bound from the supplied upstream continuous enclosures; reach, motion and exact isometry are separate')


def main():
    if (os.environ.get('GITHUB_ACTIONS')!='true' or not os.environ.get('GITHUB_RUN_ID','').isdigit()
            or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public'):
        raise SystemExit('Run the scientific consumer on the public research Actions runner.')
    parser = argparse.ArgumentParser()
    parser.add_argument('receipt')
    parser.add_argument('output')
    args = parser.parse_args()
    source = Path(args.receipt).read_bytes()
    value = directed_report(json.loads(source))
    value['input_sha256'] = hashlib.sha256(source).hexdigest()
    Path(args.output).write_text(json.dumps(value,sort_keys=True,separators=(',',':'))+'\n')


if __name__=='__main__':
    main()
