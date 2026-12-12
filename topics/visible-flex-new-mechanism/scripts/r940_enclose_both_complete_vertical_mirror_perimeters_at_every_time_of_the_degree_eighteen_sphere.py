"""Directed true arclengths and their degree-36 time energy on the T18 closed sphere."""
import json

from flint import arb as A, arb_mat as Matrix, ctx

import r940_118_physical_source as position
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc


def box_norm(x, y):
    """Euclidean norm with a nonnegative radicand even across both coordinate axes."""
    if not (x.is_finite() and y.is_finite()):
        raise ArithmeticError(f'nonfinite meridian coordinate difference {x}, {y}')
    bounds = []
    for v in (x, y):
        lo, hi = v.lower(), v.upper()
        lower_abs = lo if lo > 0 else (-hi if hi < 0 else A(0))
        bounds.append((lower_abs, abs(v).upper()))
    lower = (bounds[0][0]**2 + bounds[1][0]**2).sqrt()
    upper = (bounds[0][1]**2 + bounds[1][1]**2).sqrt()
    return lower.union(upper)


def velocity_length(steps, depth):
    # steps are the consecutive quintic Bernstein differences. Five times
    # their degree-four Bernstein polynomial is the interval velocity.
    if depth == 0:
        chord = box_norm(sum(v[0] for v in steps), sum(v[1] for v in steps))
        polygon = sum(box_norm(x, y) for x, y in steps)
        return chord.union(polygon)
    left, right, row = [], [], steps
    while row:
        left.append((row[0][0]/2, row[0][1]/2))
        right.append((row[-1][0]/2, row[-1][1]/2))
        row = [((x[0]+y[0])/2, (x[1]+y[1])/2) for x, y in zip(row, row[1:])]
    return velocity_length(left, depth-1) + velocity_length(right[::-1], depth-1)


def length_bounds(points, depth):
    return velocity_length([(q[0]-p[0],q[1]-p[1]) for p,q in zip(points,points[1:])], depth)


def time_range(values):
    # This half-circle represents one real mirror at all times. The time parameter
    # is theta; the integrable Q built from its initial speed has degree 36.
    top = len(values) - 1
    assert top == 108
    reference = values[0]
    middle = [v.mid() - reference.mid() for v in values]
    low_degree = 36
    cosine = [(A.pi()*j/top).cos() for j in range(top + 1)]
    coeffs = []
    for k in range(top):
        acc = middle[0] + middle[top] * (-1)**k
        for j in range(1, top):
            i = k*j % (2*top)
            acc += 2 * middle[j] * cosine[min(i, 2*top-i)]
        weight = min(top-low_degree, top-k)
        coeffs.append(acc * (2 if k else 1) * weight / (2*top*(top-low_degree)))
    grid = 8192
    cos_grid = [(A.pi()*j/grid).cos() for j in range(grid+1)]
    lo = A(0)
    hi = A(0)
    for i in range(grid+1):
        sample = coeffs[0]
        for k in range(1, len(coeffs)):
            j = k*i % (2*grid)
            sample += coeffs[k]*cos_grid[min(j, 2*grid-j)]
        if sample.lower() < lo:
            lo = sample.lower()
        if sample.upper() > hi:
            hi = sample.upper()
    derivative = sum(k*abs(c).upper() for k,c in enumerate(coeffs))
    error = derivative * A.pi()/(2*grid)
    e = A('.000610')
    length_ratio = ((1+e)/(1-e)).sqrt()
    energy_slack = (length_ratio-1)**2 * reference.upper() / 2
    # V=(108 F_108 - 36 F_36)/72 has discrete L1 norm <= 2.
    error += 3*energy_slack/2 + 2*max(v.rad().upper() for v in values) + reference.rad().upper()
    return [str((lo-error).lower()), str((hi+error).upper())]



def four_quantity_prices(root, out, data):
    """Use the saved physical integral table only. Each candidate changes the actual image."""
    import numpy as np
    records = {}
    guard = 1e-7
    for member in data['members']:
        with np.load(root/member, allow_pickle=False) as saved:
            half = saved['records'][:, :5]
            times = saved['time']
        assert half.shape == (325,5) and abs(times[0]) < 1e-14 and abs(times[-1]-.5) < 1e-14
        reflected = half[-2::-1].copy()
        reflected[:,[2,3]] = reflected[:,[3,2]]
        A0, M, px, py, pz = np.vstack((half,reflected)).T
        P = np.column_stack((px,py,pz))
        total = M/(2*np.pi)
        eta = np.column_stack((total-px/4, total-py/4, (px+py)/4-total))
        Z = P.sum(axis=1)-4*M/np.pi
        C = A0-2*(P*eta).sum(axis=1)+4*(total*total-(eta*eta).sum(axis=1))
        family = member.split('-')[0]
        D, R, gap, section_difference = {
            'T18':(2.98824,.29902,.897115241073,2.2569),
            'JT54':(2.98818,.298832,.897112540319,2.2549)
        }[family]
        terminal_transfer=(py[0]-px[0])/4
        best = None
        accepted = 0
        for bz in np.linspace(0,.003,1201):
            hz = bz+eta[0,2]
            target = C[0]+2*hz*Z[0]
            discriminant = hz*hz*Z*Z+C*target
            if np.min(discriminant)<=0 or target<=0:
                continue
            scale = target/(hz*Z+np.sqrt(discriminant))
            if min(scale)<=0 or np.max(np.abs(scale[[0,-1]]-1))>1e-10:
                continue
            shifts = eta[0]-scale[:,None]*eta
            if bz+np.min(shifts[:,2])<guard:
                continue
            base = np.maximum(guard,guard-np.min(shifts,axis=0))
            base[2] = bz
            # A fixed extra x or y strip keeps area and the other three quantities.
            # Select the cheaper sign that ensures a nonzero terminal volume witness.
            mismatch = base[0]+terminal_transfer-base[1]
            if abs(mismatch)<1e-6:
                alternative=base.copy()
                alternative[0]+=1e-6-mismatch
                other=base.copy()
                other[1]+=1e-6+mismatch
                base=alternative if np.dot(alternative,alternative)<np.dot(other,other) else other
            widths = base+shifts
            final_area = scale**2*A0+2*scale*(P*widths).sum(axis=1)
            final_area += 4*(widths.sum(axis=1)**2-(widths*widths).sum(axis=1))
            final_mean = scale*M+2*np.pi*widths.sum(axis=1)
            final_px = scale*px+4*(widths[:,1]+widths[:,2])
            final_py = scale*py+4*(widths[:,0]+widths[:,2])
            residual = max(np.ptp(q) for q in (final_area,final_mean,final_px,final_py))
            if residual>1e-10 or np.min(widths)<guard-1e-11:
                raise AssertionError('physical positive widths or four integral identities')
            diameter = D+2*np.linalg.norm(base)
            tube = R*np.min(scale)
            motion = gap-terminal_transfer
            volume = abs(base[0]+terminal_transfer-base[1])*(
                2*section_difference-12*abs(terminal_transfer)-12*bz-8*bz*abs(terminal_transfer))
            margin = min(tube-diameter/10, motion-.3*diameter)
            if margin>0:
                accepted+=1
            if best is None or margin>best['minimum_clearance']:
                best=dict(minimum_clearance=float(margin),own_diameter_upper=float(diameter),
                          minimum_transferred_radius=float(tube),terminal_marked_lower=float(motion),
                          terminal_volume_separation=float(volume),
                          initial_widths=base.tolist(),signed_width_ranges=np.column_stack((widths.min(axis=0),widths.max(axis=0))).tolist(),
                          scale_range=[float(np.min(scale)),float(np.max(scale))],
                          derivative_lower=float(2*np.min(C*scale+hz*Z)),four_errors_below=float(residual))
        if best is None:
            raise ValueError('no admissible positive four-quantity root')
        best.update(whole_clocks=649,positive_clearance_candidates=accepted,physical_reference=family,finite_quadrature=True)
        records[member] = best
        print('ACTUAL FOUR INTEGRALS BY POSITIVE SPATIAL WIDTHS AND SCALE',member,json.dumps(best),flush=True)
    (out/'four-constant-integrals-by-positive-widths-at-649-physical-times.json').write_text(json.dumps(records,indent=2)+'\n')



def true_waist_energy_matrix(root,out,cfg,raw):
    """Price the true horizontal waist by the scalar products of its 19 tangents."""
    poses, _, _, count = arc.controls(cfg,raw)
    if len(poses) != 19 or count < 1:
        raise ValueError('unexpected physical waist controls')
    turn = [row[:count] for row in poses]
    period = 2*A.pi()*A(str(cfg['perimeter_scale']))*position.exact(raw['x'][0]).exp()
    strip = A(1)/32
    samples = 2048
    growth = max(sum(abs(a-b)*(2*(k+1)*strip).sinh()/(2*(k+1))
                     for k,(a,b) in enumerate(zip(t0,t1))).upper() for t0 in turn for t1 in turn)
    remainder = (2*growth.exp()/((samples*strip).exp()-1)).upper()
    cs,sn = [],[]
    for j in range(samples):
        phi = 2*A.pi()*j/samples
        basis = [((2*(k+1))*phi).sin()/(2*(k+1)) for k in range(count)]
        alpha = [sum(a*b for a,b in zip(row,basis)) for row in turn]
        cs.append([a.cos() for a in alpha]);sn.append([a.sin() for a in alpha])
    cmat,smat=Matrix(cs),Matrix(sn)
    dots = (cmat.transpose()*cmat+smat.transpose()*smat)/samples
    for i in range(19):
        for j in range(19):
            dots[i,j] = (dots[i,j]+A(0,remainder)) if i!=j else A(1)
    values=[]
    for j in range(37):
        clock=A.pi()*j/36
        w=Matrix([[A(1 if i in (0,18) else 2)/18 *
                   sum((A('.5') if k in (0,18) else A(1))*(k*clock).cos()*
                       (A.pi()*k*i/18).cos() for k in range(19))] for i in range(19)])
        values.append(period*((w.transpose()*dots*w)[0,0]-1)/2)
    coeff=[]
    for k in range(37):
        coeff.append(A(1 if k in (0,36) else 2)/36 *
                     sum((A('.5') if j in (0,36) else A(1))*(A.pi()*k*j/36).cos()*v
                         for j,v in enumerate(values)))
    if not values[0].contains(0) or not (growth.is_finite() and remainder < A('1e-19')):
        raise ArithmeticError('waist energy reconstruction failed')
    # A symmetric tensor window at the waist bounds |speed_t/speed_0-1|.
    # At time zero its norm is exactly constant. Hence Q-P has one sign.
    e=A('.000610'); ratio=((1+e)/(1-e)).sqrt()
    slack=(period*(ratio-1)**2/2).upper()
    result=dict(period=str(period),q_minus_p_slack=str(slack),matrix_entry_error=str(remainder),
                cosine_coefficients=[str(x) for x in coeff])
    (out/'actual-horizontal-waist-energy-time-coefficients.json').write_text(json.dumps(result,indent=2)+'\\n')
    print('TRUE T18 HORIZONTAL WAIST ENERGY COSINE COEFFICIENTS',json.dumps(result),flush=True)

def run(options, root, out, cfg, raw):
    ctx.prec = options['precision']
    settings = options['joint_time_sections']['all_time_mirror_perimeters']
    if settings.get('true_waist_energy_matrix'):
        return true_waist_energy_matrix(root,out,cfg,raw)
    if settings.get('five_quantity_only'):
        return five_quantity_prices(root,out,options['joint_time_sections']['area_extrema_archive'])
    if 'area_extrema_archive' in options['joint_time_sections']:
        four_quantity_prices(root,out,options['joint_time_sections']['area_extrema_archive'])
    depth = int(settings['curve_subdivisions'])
    assert 4 <= depth <= 10
    poses, shared, curvature, waist_variables = arc.controls(cfg, raw)
    assert len(poses) == 19

    # Use the same Cartesian radial and angular jets as the independently
    # certified complete T18 disk quadrature, including both mirror endpoints.
    import importlib.util
    spec = importlib.util.spec_from_file_location('t18_mirror_cartesian_source', root/'joint-time-certified-source.py')
    disk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(disk)
    disk.waist_k = shared
    scale = position.exact(raw['x'][0]).exp()
    cfg.update(L=A(str(cfg['length'])), C=A(str(cfg['perimeter_scale'])), k0=A(1),
               mesh=[A(str(x)) for x in cfg['knots']],
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*waist_variables))
    cfg['fine'] = list(cfg['knots'])
    cells = len(cfg['mesh'])-1
    nt, order = options['quadrant'], options['angular_order']
    assert order % 2 == 1
    material = []
    for pose in poses:
        turn = pose[:waist_variables]
        _, panels = disk.angles(A(0), turn, cfg['top'], 2*nt, order, cfg['C'])
        basis = disk.bernstein(cfg, pose[waist_variables:], curvature)
        row = []
        for side in (0,1):
            angle = panels[nt-1 if side else 0]
            sign = 1 if side else -1
            angular = [sum(coef*sign**j for j,coef in enumerate(vec)) for vec in angle.tolist()]
            cart = basis * Matrix([[a] for a in angular])
            for j in range(cells):
                for b in range(6):
                    for coordinate in (side,2):
                        row.append(scale*cart[18*j+6*coordinate+b,0])
        if not all(v.is_finite() for v in row):
            raise ArithmeticError(f"nonfinite spatial controls at pose {len(material)}, side={side}, K={curvature}, scale={scale}")
        material.append(row)
    weights = []
    for j in range(55):
        if j % 6 == 0:
            weights.append([A(int(k==j//6)) for k in range(19)])
        else:
            weights.append([A(1 if k in (0,18) else 2)/18 *
                            sum((A('.5') if h in (0,18) else A(1)) *
                                (A.pi()*h*j/108).cos()*(A.pi()*h*k/18).cos()
                                for h in range(19)) for k in range(19)])
    clocks = (Matrix(weights) * Matrix(material)).tolist()
    values = [[], []]
    for j, clock in enumerate(clocks):
        row = []
        for side in (0,1):
            length = A(0)
            for k in range(cells):
                off = (side*cells+k)*12
                points = list(zip(clock[off:off+12:2], clock[off+1:off+12:2]))
                length += 4*length_bounds(points, depth)
            if not (length.is_finite() and length.lower() > 0):
                raise ArithmeticError(f"invalid mirror perimeter at time index {j}, side {side}: {length}")
            row.append(length)
            values[side].append(length)
        print('TWO TRUE MIRROR LENGTHS AT T18 ANGLE',j,*(str(a) for a in row),flush=True)
    # side 0 is the y=0 mirror containing the x intercept. The second
    # half of the physical movie exchanges the two vertical mirrors.
    quarter = values[0][-1].intersection(values[1][-1])
    values[0][-1] = quarter
    values[1][-1] = quarter
    perimeters = {}
    for side, name in ((0,'y'),(1,'x')):
        all_values = values[side] + values[1-side][-2::-1]
        change = time_range(all_values)
        if not all(A(v).is_finite() for v in change):
            raise ArithmeticError(f"nonfinite time enclosure for {name}: {change}")
        perimeters[name] = dict(initial=str(all_values[0]),change=change,
                                half_angle_nodes=[str(a) for a in values[side]])
    report = dict(physical_positions=19, material_cells=cells, curve_subdivisions=depth,
                  time_samples_on_half_movie=55, whole_time_result=perimeters)
    (out/'all-time-directed-t18-meridian-perimeters.json').write_text(json.dumps(report,indent=2)+'\n')
    print('T18 COMPLETE PHYSICAL MERIDIAN PERIMETERS THROUGHOUT TIME',
          json.dumps({k:(v['initial'],v['change']) for k,v in perimeters.items()}),flush=True)


def five_quantity_prices(root, out, settings):
    """Reuse the actual full-time integral tables with the certified signed T18 tube."""
    import numpy as np
    B = np.array([[4*np.pi,2*np.pi,2*np.pi,2*np.pi],
                  [2*np.pi,0,4,4],[2*np.pi,4,0,4],[2*np.pi,4,4,0]])
    result = {}
    for member in settings['members']:
        with np.load(root/member,allow_pickle=False) as body:
            rows = body['records'][:,:5]
        assert rows.shape==(325,5)
        dual = rows[-2::-1].copy()
        dual[:,[2,3]] = dual[:,[3,2]]
        rows = np.vstack((rows,dual))
        A = rows[:,0]
        a = rows[:,1:5]
        b = a@np.linalg.inv(B)
        J = A-np.sum(b*a,axis=1)
        if np.any(J*J[0]<=0):
            result[member] = dict(sign_change=True,invariant=[float(min(J)),float(max(J))])
            continue
        d = np.sqrt(J[0]/J)
        delta = b[0]-d[:,None]*b
        shift = (a[0,2]-a[0,1])/4
        D,Rin,Rout,G,section = {
            'T18':(2.98824,.30075,.302,.897115241073,2.2569),
            'JT54':(2.98818,.298832,.298832,.897112540319,2.2549)
        }[member.split('-')[0]]
        widths = np.maximum(1e-7,1e-7-np.min(delta[:,1:],axis=0))
        diff = widths[0]+shift-widths[1]
        if abs(diff)<1e-6:
            x,y = widths.copy(),widths.copy()
            x[0]+=1e-6-diff
            y[1]+=1e-6+diff
            widths = x if np.linalg.norm(x)<np.linalg.norm(y) else y
        # All three quantities entering the clearance are affine in the base parallel.
        raw_diameter = D+2*np.linalg.norm(widths)
        Bi = float(np.min(d*Rin+delta[:,0]))
        Co = float(np.min(d*Rout-delta[:,0]))
        marked = G-abs(shift)
        z0 = min((Co-Bi)/2,(marked-Bi-.2*raw_diameter)/1.4)
        controls = delta+np.r_[z0,widths]
        target = a[0]+B@controls[0]
        changed_a = d[:,None]*a+controls@B
        final_A = d*d*A+2*d*np.sum(a*controls,axis=1)+np.sum((controls@B)*controls,axis=1)
        D0 = raw_diameter+2*z0
        radius = min(Bi+z0,Co-z0)
        diff = abs(widths[0]+shift-widths[1])
        volume = diff*(2*(section-abs(z0*(a[0,2]-a[0,1])))
                    -4*(3+2*abs(z0))*(abs(shift)+widths[2])-8*widths[2]*abs(shift))
        error = max(np.max(abs(changed_a-target)),np.ptp(final_A))
        if error>1e-10 or np.min(controls[:,1:])<.999e-7:
            raise ArithmeticError('five exact observables or positive width test')
        row = dict(clocks=len(A),initial_invariant=float(J[0]),invariant_range=[float(min(J)),float(max(J))],
                   scale_range=[float(min(d)),float(max(d))],initial_controls=controls[0].tolist(),
                   control_ranges=np.column_stack((controls.min(axis=0),controls.max(axis=0))).tolist(),
                   diameter_upper=float(D0),signed_tube_lower=float(radius),
                   reach_margin=float(radius-D0/10),marked_margin=float(marked-.3*D0),
                   marked_lower=float(marked),volume_difference_lower=float(volume),
                   numerical_integral_error=float(error),initial_y_period=float(a[0,2]))
        result[member] = row
        print('FIVE TRUE T18 OR JT54 INTEGRALS AND BEST SIGNED PARALLEL',member,json.dumps(row),flush=True)
    (out/'all-five-with-the-actual-signed-radius-and-optimal-initial-parallel.json').write_text(
        json.dumps(result,indent=2)+'\n')
