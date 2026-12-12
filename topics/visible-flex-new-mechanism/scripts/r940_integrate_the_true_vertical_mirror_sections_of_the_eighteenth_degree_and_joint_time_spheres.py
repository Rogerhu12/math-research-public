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
    joint=options['joint_time_sections']
    if joint.get('diagnostic_cases'):
        import copy
        import traceback
        failures = {}
        for case in joint['diagnostic_cases']:
            name = case['name']
            if not name.isidentifier():
                raise ValueError(f'invalid diagnostic name {name!r}')
            selected = copy.deepcopy(options)
            selected['joint_time_sections'].pop('diagnostic_cases')
            selected['joint_time_sections'].update(case['tasks'])
            selected.update(case.get('settings', {}))
            destination = out / name
            destination.mkdir(exist_ok=True)
            try:
                run(selected, root, destination)
            except Exception as error:
                traceback.print_exc()
                failures[name] = str(error)
            (out / 'diagnostic-suite-status.json').write_text(
                json.dumps(dict(last_case=name, failures=failures), indent=2) + '\n')
        if failures:
            raise RuntimeError(f'sphere diagnostics requiring recovery: {failures}')
        return
    if joint.get('joint_area_energy'):
        import r940_integrate_all_time_gram_energies_on_the_108_joint_cubic_sphere_spans as energy
        return energy.run(options,root,out)
    if joint.get('true_cartesian_area_loads'):
        import r940_price_the_equal_area_t18_harmonic_loads_from_its_actual_cartesian_first_derivatives as integrals
        return integrals.run(options,root,out,cfg,raw)
    if joint.get('canonical_area_shape'):
        import r940_change_nine_physical_fields_on_the_degree_eighteen_sphere_by_the_mixed_harmonic_area_moment_jacobian as areas
        return areas.run(options,root,out,cfg,raw)
    if joint.get('canonical_circle_lengths'):
        import r940_recover_the_canonical_round_directions_of_the_true_eighteenth_degree_spheres_by_two_harmonic_functions as circles
        return circles.run(options,root,out,cfg,raw)
    if joint.get('all_time_mirror_perimeters'):
        import r940_enclose_both_complete_vertical_mirror_perimeters_at_every_time_of_the_degree_eighteen_sphere as mirror
        return mirror.run(options,root,out,cfg,raw)
    if joint.get('area_control_nodes'):
        import copy
        schedule=joint['area_control_nodes']
        used=[]
        for index in schedule['knot_indices']:
            first=min(index,53)
            selected=copy.deepcopy(options)
            request=dict(schedule['disk'],family='T18',time_interval=first,time_fraction=[index-first,1])
            selected['joint_time_sections']['directed_full_disk']=request
            folder=out/f'physical-chebyshev-angle-{index}';folder.mkdir(exist_ok=True)
            directed_full_disk(selected,root,folder,copy.deepcopy(cfg),raw)
            record=json.loads((folder/'directed-area-and-integrated-mean-curvature-of-the-true-calibrated-sphere.json').read_text())
            assert record['angular_range']==[0,options['quadrant']]
            used.append(dict(angle_knot=index,area=record['area'],mean=record['integrated_mean_curvature'],leaves=record['leaves']))
            (out/'directed-selected-angle-areas-of-the-full-t18.json').write_text(json.dumps(used,indent=2)+'\n')
            print('TRUE T18 AREA FOR WHOLE-TIME BERNSTEIN BOUND',index,record['area'],flush=True)
        return
    if joint.get('intrinsic_point_witnesses'):
        import r940_certify_the_intrinsic_focal_resultant_on_the_analytic_radial_cells_of_the_actual_time_polynomial_sphere as focal
        import copy
        focal.run(options,root,out,copy.deepcopy(cfg),raw)
        if not joint.get('whole_time_moments'):
            return
    if joint.get('whole_time_moments'):
        return enclose_t18_moments_between_controls(options,root,out,cfg,raw)
    if joint.get('equal_moment_extrusion'):
        return exchanged_extrusion_prices(root,out,joint)
    if joint.get('higher_tube'):
        return higher_tube_on_certified_movie(root,out,cfg,joint['higher_tube'])
    if joint.get('area_extrema_archive'):
        import copy
        sample=joint['area_extrema_archive']
        count=sample['temporal_subdivisions']
        request=joint['directed_full_disk']
        with np.load(root/sample['member'],allow_pickle=False) as record:
            table=record['records'];times=record['time']
            assert len(table)==54*count+1 and np.all(np.diff(times)>0)
            indices=[int(np.argmin(table[:,0])),int(np.argmax(table[:,0]))]
            assert indices[0]!=indices[1]
            for label,index in zip(('minimum','maximum'),indices):
                first=min(index//count,53);num=index-count*first
                selected=copy.deepcopy(options)
                selected['joint_time_sections']['directed_full_disk'].update(
                    time_interval=first,time_fraction=[num,count])
                destination=out/label;destination.mkdir(exist_ok=True)
                print('PHYSICAL AREA CLOCK SELECTED',label,first,num,count,times[index],table[index,0],flush=True)
                directed_full_disk(selected,root,destination,copy.deepcopy(cfg),raw)
        return
    if joint.get('directed_full_disk'):
        return directed_full_disk(options,root,out,cfg,raw)
    if options['joint_time_sections'].get('physical_integrals'):
        return sampled_integrals(options,root,out,cfg,raw)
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



def exchanged_extrusion_prices(root, out, joint):
    """Evaluate the scale and both true mirror widths on the archived physical quadrature."""
    request = joint['equal_moment_extrusion']
    report = {}
    for member in joint['area_extrema_archive']['members']:
        family = member.split('-')[0]
        diameter, old_gap, section = request['initial_data'][family]
        with np.load(root/member, allow_pickle=False) as saved:
            original = saved['records']
            clock = saved['time']
            assert len(original)==325 and np.all(np.diff(clock)>0)
            assert abs(clock[0])<1e-14 and abs(clock[-1]-.5)<1e-14
        other = original[-2::-1].copy()
        other[:,[2,3]] = other[:,[3,2]]
        table = np.vstack([original,other])
        time = np.concatenate([clock,1-clock[-2::-1]])
        A,M,Px,Py = table[:,:4].T
        assert np.max(np.abs(np.array([A[-1]-A[0],M[-1]-M[0],Py[-1]-Px[0]])))<1e-11
        J = A-M*M/(4*np.pi)
        L = (2*Px[0]-M[0])/(2*np.pi)
        assert L > 0 and np.max(J)<0
        # Endpoint symmetry gives the stated material displacement even when the two old arcs differ.
        gap = old_gap+L
        results = []
        for path in ('linear', 'cubic'):
            lam = time if path=='linear' else time*time*(3-2*time)
            P = (1-lam)*Px+lam*Py
            C = np.pi-8*(1-lam)*lam
            for fraction in request['fraction_of_L']:
                difference = fraction*L
                assert 0<abs(difference)<L
                w = L+(2*lam-1)*difference
                B = w*(2*P-M)
                target_J = J[0]+B[0]-C[0]*w[0]**2
                constant = -(target_J+C*w*w)
                discriminant = B*B-4*J*constant
                assert np.min(discriminant)>0
                scale = (-B-np.sqrt(discriminant))/(2*J)
                assert np.min(scale)>0 and max(abs(scale[[0,-1]]-1))<1e-12
                M_base = M[0]+2*np.pi*(difference+w[0])
                shift = (M_base-scale*M-2*np.pi*w)/(4*np.pi)
                assert abs(shift[0]-.5*difference)<1e-12 and abs(shift[-1]+.5*difference)<1e-12
                m = scale*M+4*np.pi*shift+2*np.pi*w
                before_A = scale**2*A+2*scale*shift*M+4*np.pi*shift**2
                area = before_A+2*w*(scale*P+2*np.pi*shift)+8*lam*(1-lam)*w*w
                assert np.ptp(m)<1e-10 and np.ptp(area)<1e-10
                volume_difference = difference*(A[0]-4*section+2*L*Px[0]-2*np.pi*difference**2/3)
                width_diameter = diameter+difference+2*w[0]
                for I,O in request['assumed_signed_radii']:
                    a = np.min(scale*I+shift)
                    b = np.min(scale*O-shift)
                    best_center = min((b-a)/2,(gap/.3-width_diameter)/2-request['mark_clearance'])
                    R = min(a+best_center,b-best_center)
                    D = width_diameter+2*best_center
                    assert D>0 and gap>.3*D and R>0
                    results.append(dict(shape=path,ratio=float(fraction),inner=I,outer=O,mean_shift=float(best_center),
                        scale=[float(scale.min()),float(scale.max())],width=[float(w.min()),float(w.max())],
                        two_moment_roundoff=[float(np.ptp(area)),float(np.ptp(m))],
                        candidate_radius=float(R),initial_diameter_upper=float(D),tube_surplus=float(R-.1*D),
                        material_surplus=float(gap-.3*D),signed_terminal_volume=float(volume_difference)))
        best = []
        for I,O in request['assumed_signed_radii']:
            rr = [row for row in results if row['inner']==I and row['outer']==O]
            best.append(max(rr,key=lambda row:row['tube_surplus']))
        report[member]=dict(clocks=len(time),L=float(L),material_gap=float(gap),best=best)
        print('EXCHANGED PHYSICAL MIRROR STRIPS AT TWO FIXED MOMENTS',member,
              json.dumps(dict(L=float(L),material_gap=float(gap),best=best)),flush=True)
        (out/(member.replace('.npz','-exchanged-strips.json'))).write_text(json.dumps(results,indent=2)+'\n')
    (out/'physical-two-moment-mirror-exchange-summary.json').write_text(json.dumps(report,indent=2)+'\n')


def sampled_integrals(options, root, out, cfg, raw):
    """Re-evaluate the pinned Cartesian two-jets and the transferred metric at common physical times."""
    from scipy.interpolate import CubicSpline
    import gc

    joint = options['joint_time_sections']
    spec = joint['physical_integrals']
    source = (root/'joint-time-position-source.py').read_text()
    needed = {'spline','C0','waist','oval_points','waist_angles','drift','dot','cross','gram',
              'pencil','reflected','matrix_basis','eliminate','operators','interpolation',
              'Nodes','Image','Joint','Sheet','one_apply'}
    syntax = ast.parse(source)
    keep = [q for q in syntax.body if isinstance(q,(ast.ClassDef,ast.FunctionDef)) and q.name in needed]
    from scipy.interpolate import BSpline
    env = dict(np=np,sp=sp,BSpline=BSpline,comb=comb)
    exec(compile(ast.Module(body=keep,type_ignores=[]),'<published-353c95ca-position-maps>','exec'),env)
    assert len(keep)==len(needed)
    with np.load(root/'tangent-0.npz',allow_pickle=False) as saved:
        controls=saved['coeff'].copy()
        knots=saved['times'].copy()
    correction=CubicSpline(knots,controls)
    count=spec['temporal_subdivisions']
    assert count%3==0 and len(knots)==55
    offsets=np.arange(count)/count
    schedule=[(i,q) for i in range(54) for q in offsets]+[(53,1.)]
    clocks=np.array([knots[i]+q*(knots[i+1]-knots[i]) for i,q in schedule])
    four=np.arange(4)/3
    correction_grid = dict(angular=joint['angular'], add=joint['radial_add'])
    uses_correction = not any(key in spec for key in
                              ('area_registered_triples', 'intrinsic_focal_mass', 'normal_square_support'))
    if uses_correction:
        # The saved 55 world controls use their own cubic basis on 53 spans.
        # The T18 sampling cut alone does not specify that basis.
        profile = json.loads((root/'joint-area-energy-controls.json').read_text())
        expected = joint['correction']['sha']
        if profile['sources'][1]['sha'] != expected or list(profile['knots']) != list(cfg['knots']):
            raise ValueError('joint correction and published physical grid do not match')
        if hashlib.sha256((root/'tangent-0.npz').read_bytes()).hexdigest() != expected:
            raise ValueError('saved physical control checksum mismatch')
        correction_grid = profile['spatial']
    radial=sorted(set(cfg['knots']+correction_grid['add']))
    grid=dict(knots=radial,angular=correction_grid['angular'])
    results={}
    B=np.full((4,4),4.);np.fill_diagonal(B,0.)
    B[0,:]=2*np.pi;B[:,0]=2*np.pi;B[0,0]=4*np.pi
    def eig(cov,reference):
        a,b,c=cov
        A,F,C=reference
        q=F/A
        p=a/A
        h=(b-q*a)/np.sqrt(A*C-F*F)
        r=(c-2*q*b+q*q*a)/(C-q*F)
        mid=(p+r)/2
        rad=np.hypot((p-r)/2,h)
        return float(np.min(mid-rad)),float(np.max(mid+rad))
    def vertical_change(position, normal, gram, form, curvature, signed_trace, weight, target, A0, M0):
        """Choose a smooth vertical response from six global odd profiles, then solve both moments."""
        X,U,V=position
        g00,g01,g11=gram
        b00,b01,b11=form
        determinant=g00*g11-g01*g01
        z=X[2]
        nz=normal[2]
        u=U[2]
        v=V[2]
        vu=(g11*u-g01*v)/determinant
        vv=(g00*v-g01*u)/determinant
        tangent_sq=vu*u+vv*v
        beta=b00*vu**2+2*b01*vu*vv+b11*vv**2
        area=float(np.sum(weight))
        mean=float(np.sum(weight*signed_trace)/2)
        d0=np.sqrt(A0/area)
        length=float(spec['vertical_response']['length'])
        harmonics=int(spec['vertical_response']['harmonics'])
        derivatives=[]
        # Gradient of M sqrt(A0/A); squared coefficient norm penalizes high derivatives.
        for j in range(harmonics+1):
            k=j/length
            penalty=1/(1+k*k)
            first=penalty*np.cos(k*z)
            second=-penalty*k*np.sin(k*z)
            change_area=np.sum(weight*tangent_sq*first)
            change_mean=np.sum(weight*((signed_trace-2*beta)*first-nz*tangent_sq*second))/2
            derivatives.append(d0*(change_mean-mean*change_area/(2*area)))
        gradient=np.array(derivatives)
        norm=float(np.linalg.norm(gradient))
        if norm<1.e-7:raise ValueError('vertical correction loses first-order rank')
        coefs=gradient/norm**2
        first=np.zeros_like(z)
        second=np.zeros_like(z)
        amp1=amp2=0.
        for j,cj in enumerate(coefs):
            k=j/length
            value=cj/(1+k*k)
            first+=value*np.cos(k*z)
            second-=k*value*np.sin(k*z)
            amp1+=abs(value)
            amp2+=abs(value)*k
        h=0.
        for i in range(7):
            k=1+h*first
            delta=1+(k*k-1)*tangent_sq
            if np.min(k)<=0:raise ValueError('vertical map lost monotonicity')
            Dp=2*k*first*tangent_sq
            root=np.sqrt(delta)
            area_new=np.sum(weight*root)
            d=np.sqrt(A0/area_new)
            factor=k*(k*k-1)/delta
            mean_new=np.sum(weight*(k*signed_trace-factor*beta-h*second*nz*tangent_sq/delta))/2
            resid=d*mean_new-M0
            if abs(resid)<3.e-13:break
            derivative_factor=(3*k*k-1)*first/delta-factor*Dp/delta
            ma=np.sum(weight*Dp/(2*root))
            mm=np.sum(weight*(first*signed_trace-derivative_factor*beta
                       -second*nz*tangent_sq*(1-h*Dp/delta)/delta))/2
            derivative=d*(mm-mean_new*ma/(2*area_new))
            if derivative<.25:raise ValueError('vertical response root lost transversality')
            h-=resid/derivative
        else:raise ValueError('vertical two-integral solve did not converge')
        gain=k*k-1
        adjusted=eig((d*d*(g00+gain*u*u),d*d*(g01+gain*u*v),d*d*(g11+gain*v*v)),target)
        lo=d*(1-abs(h)*amp1)
        hi=d*(1+abs(h)*amp1)
        lip=d*abs(h)*amp2
        rb=float(spec['gauge_radius'])
        if lo<=0:raise ValueError('global axis map not certified monotone for this real parameter tuple')
        inherited=lo*lo/(hi/rb+lip)
        return [*adjusted,d,h,resid,lo,hi,lip,inherited,norm,*list(h*coefs)]
    def state(Y,target,radial_weight,angular_weight,area_weight,mesh,reference_integrals):
        F,U,V,P,Q,D=Y
        dot=env['dot']
        a,b,c=dot(U,U),dot(U,V),dot(V,V)
        cross=env['cross'](V,U);area=np.sqrt(dot(cross,cross));N=cross/area
        l,m,n=(-dot(N,T) for T in (P,Q,D))
        tr=(c*l-2*b*m+a*n)/area**2
        K=(l*n-m*m)/area**2
        kmax=np.abs(tr/2)+np.sqrt(np.maximum(0,(tr/2)**2-K))
        actualA=8*np.sum(area*area_weight)
        actualM=4*np.sum(tr*area*area_weight)
        Px=4*mesh.L*np.sum(radial_weight*np.sqrt(a[:,-1]))
        Py=4*mesh.L*np.sum(radial_weight*np.sqrt(a[:,0]))
        Pz=4*mesh.C*np.sum(angular_weight*np.sqrt(c[0]))
        moments=[actualA,actualM,Px,Py,Pz]
        A0,M0=reference_integrals[:2] if reference_integrals is not None else moments[:2]
        d=np.sqrt((A0-M0*M0/(4*np.pi))/(actualA-actualM*actualM/(4*np.pi)))
        z=(M0-d*actualM)/(4*np.pi)
        if not np.isfinite(d) or d<=abs(z)*np.max(kmax):raise ValueError('incorrect parallel branch')
        first=eig((a,b,c),target)
        # Cayley-Hamilton gives II I^-1 II = tr(S) II - K I.
        t=d*d-z*z*K;v=2*d*z+z*z*tr
        second=eig((t*a+v*l,t*b+v*m,t*c+v*n),target)
        record=[*moments,*first,d,z,*second,np.max(kmax),F[0,0,0]-F[1,0,-1]]
        if spec.get('vertical_response'):
            record.extend(vertical_change((F,U,V),N,(a,b,c),(l,m,n),K,tr,
                          8*area*area_weight,target,A0,M0))
        return record
    def bending_energy(field, area_weight, radius):
        _, du, dv, d11, d12, d22 = field
        dot = env['dot']
        a, b, c = dot(du, du), dot(du, dv), dot(dv, dv)
        cross = env['cross'](dv, du)
        jac = np.sqrt(dot(cross, cross))
        normal = cross / jac
        l, m, n = [-dot(normal, second) for second in (d11, d12, d22)]
        mean = (c * l - 2 * b * m + a * n) / (2 * jac**2)
        gaussian = (l * n - m**2) / jac**2
        measure = 8 * area_weight * jac
        area = np.sum(measure)
        energy = np.sum(measure * mean**2)
        saturated_lower = (area + 4 * np.pi * radius**2)**2 / (4 * radius**2 * area)
        saturated_exact = (area / radius**2 + 8 * np.pi
                           + radius**2 * np.sum(measure * gaussian**2)) / 4
        return [area, energy, saturated_lower, saturated_exact,
                np.sum(measure * np.maximum(-mean, 0)), np.min(mean), np.max(mean)]
    def geometry_threshold(Y,mesh,t):
        F,U,V,P,Q,D=Y
        dot=env['dot']
        a,b,c=dot(U,U),dot(U,V),dot(V,V)
        cross=env['cross'](V,U)
        area=np.sqrt(dot(cross,cross))
        n=cross/area
        l,m,g=(-dot(n,T) for T in (P,Q,D))
        trace=(c*l-2*b*m+a*g)/area**2
        K=(l*g-m*m)/area**2
        delta=np.sqrt(np.maximum(0,trace**2/4-K))
        kmax=trace/2+delta
        mink=trace/2-delta
        nz2=n[0]**2+n[1]**2
        if np.min(nz2)<=0:raise ValueError('horizontal normal vanishes at a sampled interior latitude')
        support=(F[0]*n[0]+F[1]*n[1])/nz2
        vert=U[2]/(1-mesh.v[:,None])
        def extremum(value,sign,reciprocal=False):
            ir,ia=np.unravel_index(np.argmin(sign*value),value.shape)
            y=float(value[ir,ia])
            return [1/y if reciprocal else y,t,float(mesh.v[ir]),float(mesh.phi[ia])]
        return [extremum(support,1),extremum(kmax,-1,True),extremum(-mink,-1,True),
                extremum(vert,1)]
    def round_jets(Y,mesh):
        # g = ds^2 + cos(s)^2 da^2 with s=pi*v/2 is the fixed unit round sphere.
        _,U,V,P,Q,D=Y
        rate=np.pi/2
        latitude=rate*mesh.v[:,None]
        if np.any(mesh.v>=1):raise ValueError('use interior radial quadrature or the analytic pole limit')
        linear=mesh.L/rate
        angular=mesh.C*(1-mesh.v[:,None])/np.cos(latitude)
        tangent=np.tan(latitude)
        S=linear*U
        T=angular*V
        H=linear**2*P
        J=linear*angular*Q+tangent*T
        K=angular**2*D-tangent*S
        return S,T,H,J,K

    def jet_norm(jets):
        S,T,H,J,K=jets
        dot=env['dot']
        a,b,c=dot(S,S),dot(S,T),dot(T,T)
        mid=(a+c)/2
        radius=np.hypot((a-c)/2,b)
        smallest=np.sqrt(max(0,float(np.min(mid-radius))))
        largest=np.sqrt(max(0,float(np.max(mid+radius))))
        hess=np.sqrt(float(np.max(dot(H,H)+2*dot(J,J)+dot(K,K))))
        return smallest,largest,hess

    def chord_prices(old,current):
        previous,alpha0,beta0,h0=old
        now,alpha1,beta1,h1=current
        _,delta,delta2=jet_norm([b-a for a,b in zip(previous,now)])
        alpha=min(alpha0,alpha1)
        beta=max(beta0,beta1)
        h=max(h0,h1)
        radius=float(spec['gauge_radius'])
        c=min(2*alpha/np.pi,2*radius/np.pi)
        m=alpha-delta/2
        if delta>=min(alpha,2*c):raise ValueError('full chord lacks a common oriented frame or chord gap')
        curvature=1/m**2+6*beta**2/m**4
        cost=(delta**2/radius+curvature*h*delta**2+np.sqrt(2)*delta*delta2/alpha)/(c-delta/2)**2
        bound=1/(1/radius+cost/4)
        # Relative to the physical endpoint tensors, additionally report the Gram Jensen loss in round units.
        return [delta,delta2,alpha,beta,h,c,delta**2/4,bound]
    for level,(order,az) in enumerate(spec['spatial']):
        # Uniform angle grid contains all correction knots and uses composite Simpson weights.
        assert az%2==0 and az%grid['angular']==0
        q,w=np.polynomial.legendre.leggauss(order)
        off=(q+1)/2 if spec.get('intrinsic_focal_mass') else np.r_[0.,(q+1)/2]
        radial_weight=(np.diff(radial)[:,None]*np.r_[0.,w/2]).ravel()
        angular_weight=np.ones(az+1);angular_weight[1:-1:2]=4;angular_weight[2:-1:2]=2
        angular_weight*=np.pi/(6*az)
        fit=env['Sheet'](cfg,raw,grid,dict(sites=radial,off=off,az=az))
        N=fit.N
        if spec.get('area_registered_triples'):
            import r940_register_the_true_degree_eighteen_spheres_by_area_and_price_all_equal_density_triples as registration
            registration.run(fit,raw,spec['area_registered_triples'],out,level)
            del fit,N
            gc.collect()
            continue
        if not spec.get('intrinsic_focal_mass'):
            area_weight=radial_weight[:,None]*angular_weight[None,:]*(N.L*N.C*(1-N.v[:,None]))
        if spec.get('intrinsic_focal_mass'):
            exact_weights=(np.diff(radial)[:,None]*(w/2)).ravel()
            intrinsic_focal_prices(fit,N,order,np.array(radial),exact_weights,angular_weight,
                                   spec['intrinsic_focal_mass'],out,str(level))
            del fit,N
            gc.collect()
            continue
        rows=[[],[]]
        normal_support_rows=[]
        mirror_rows={'T18':[],'JT54':[]}
        mirror_seeds={'T18':None,'JT54':None}
        previous=[None,None];links=[[],[]]
        active=-1
        for (i,q),t in zip(schedule,clocks):
            if active!=i:
                active=i
                samples=[fit.at(knots[i]+h*(knots[i+1]-knots[i])) for h in four]
            nearest=int(np.argmin(abs(four-q)))
            if abs(four[nearest]-q)<1.e-12:
                Y=samples[nearest]
                cubic=Y
            else:
                Y=fit.at(t)
                weights=[np.prod([(q-h)/(four[k]-h) for j,h in enumerate(four) if j!=k]) for k in range(4)]
                cubic=sum(w*y for w,y in zip(weights,samples))
            if spec.get('three_mirror_support'):
                from r940_price_the_complete_two_moment_normal_square_support_on_the_degree_eighteen_sphere import support_prices
                settings=dict(spec['three_mirror_support'],mirror_goals=True,physical_time=float(t),
                              mesh=N,radial_weights=radial_weight,angular_weights=angular_weight)
                changed=cubic+env['one_apply'](fit.maps[1],correction(t),fit.geometry)
                for label,field in [('T18',Y),('JT54',changed)]:
                    result,mirror_seeds[label]=support_prices(field,fit.ref,area_weight,N,settings,mirror_seeds[label])
                    mirror_rows[label].append(result)
                continue
            if spec.get('normal_square_support'):
                from r940_price_the_complete_two_moment_normal_square_support_on_the_degree_eighteen_sphere import support_prices
                previous_support = normal_support_rows[-1] if normal_support_rows else None
                normal_support_rows.append(support_prices(Y,fit.ref,area_weight,N,
                                            dict(spec['normal_square_support'],physical_time=float(t)),previous_support))
                continue
            # The corrected physical motion is the four-value cubic of the complete T18
            # position on each physical-time interval, plus its saved not-a-knot cubic.
            for name,field in enumerate((Y,cubic+env['one_apply'](fit.maps[1],correction(t),fit.geometry))):
                if spec.get('bending_energy'):
                    rows[name].append(bending_energy(field, area_weight, float(spec['gauge_radius'])))
                    continue
                if spec.get('geometry_prices'):
                    rows[name].append(geometry_threshold(field,N,t))
                    continue
                if spec.get('physical_chord_prices'):
                    jets=round_jets(field,N)
                    current=(jets,*jet_norm(jets))
                    if previous[name] is not None:
                        links[name].append(chord_prices(previous[name],current))
                    previous[name]=current
                    continue
                record=state(field,fit.ref,radial_weight,angular_weight,area_weight,N,
                             rows[name][0] if rows[name] else None)
                rows[name].append(record)
        if spec.get('three_mirror_support'):
            from r940_fit_three_mirror_lengths_area_and_integrated_mean_curvature_on_each_physical_sphere import report
            report(mirror_rows,clocks,out,level)
            del fit,N
            gc.collect()
            continue
        if spec.get('normal_square_support'):
            from r940_price_the_complete_two_moment_normal_square_support_on_the_degree_eighteen_sphere import summarize
            settings=spec['normal_square_support']
            result=summarize(clocks,normal_support_rows,settings['initial_supports'],
                             settings['initial_diameter_upper'],out,level,settings.get('free_axis_modes',False))
            results[f'T18-normal-support-{level}']=result
            print('T18 WAIST-PRESERVING NORMAL SUPPORT AT TWO FIXED MOMENTS',
                  order,az,json.dumps(result),flush=True)
            del fit,N
            gc.collect()
            continue
        if spec.get('bending_energy'):
            labels = ['area', 'willmore', 'saturated_lower', 'saturated_exact',
                      'negative_mean_mass', 'minimum_mean', 'maximum_mean']
            for name, table in zip(('T18', 'JT54'), rows):
                data = np.asarray(table)
                report = {key: [float(data[:, j].min()), float(data[:, j].max())]
                          for j, key in enumerate(labels)}
                report['minimum_pointwise_energy_gap'] = float(np.min(data[:, 2] - data[:, 1]))
                report['physical_clocks'] = 2 * len(table) - 1
                report['spatial'] = [order, az]
                report['sampled'] = True
                print('PHYSICAL WILLMORE AND SATURATED LOWER BUDGET', name, json.dumps(report), flush=True)
                np.savez_compressed(out / f'{name}-physical-bending-energy-{level}.npz',
                                    half_time=clocks, values=data, columns=labels)
            del fit, N
            gc.collect()
            continue
        if spec.get('geometry_prices'):
            for name,table in zip(('T18','JT54'),rows):
                pr=np.asarray(table)
                answer=dict(half_clocks=len(pr),spatial=[order,az],finite_material_and_time=True)
                for k,key in enumerate(('cylindrical_support_radius','positive_focal_radius','negative_focal_radius','minimum_regular_height_speed')):
                    ii=np.argmin(pr[:,k,0])
                    answer[key]=pr[ii,k].tolist()
                key=f'{name}-{level}'
                results[key]=answer
                np.savez_compressed(out/(key+'-signed-focal-and-cylinder-prices.npz'),times=clocks,prices=pr)
                print('TRUE CYLINDRICAL SUPPORT AND SIGNED FOCAL RADII',key,json.dumps(answer),flush=True)
            del fit,N
            gc.collect()
            continue
        if spec.get('physical_chord_prices'):
            for name,data in zip(('T18','JT54'),links):
                q=np.asarray(data)
                answer=dict(half_links=len(q),spatial=[order,az],largest_d=float(q[:,0].max()),
                    largest_second_difference=float(q[:,1].max()),minimum_round_singular=float(q[:,2].min()),
                    maximum_round_singular=float(q[:,3].max()),maximum_round_hessian=float(q[:,4].max()),
                    maximum_round_jensen_loss=float(q[:,6].max()),assumed_radius=spec['gauge_radius'],
                    minimum_inherited_radius_price=float(q[:,7].min()),finite_material_sampling=True)
                key=f'{name}-{level}';results[key]=answer
                np.savez_compressed(out/(key+'-cartesian-chord-jet-prices.npz'),times=clocks,rows=q)
                print('FULL PHYSICAL CHORD TWO-JET PRICES',key,json.dumps(answer),flush=True)
            del fit,N
            gc.collect()
            continue
        for name,table in zip(('T18','JT54'),rows):
            a=np.asarray(table)
            moments=a[:,1:5];duals=np.linalg.solve(B,moments.T).T
            J=a[:,0]-np.einsum('ij,ij->i',moments,duals)
            if np.min(J*J[0])<=0:raise ValueError('no five-quantity positive scale')
            d=np.sqrt(J[0]/J)
            shifts=np.linalg.solve(B,(moments[0]-d[:,None]*moments).T).T
            # The other half swaps the two vertical periods, keeping the initial targets fixed.
            ar=a[-2::-1].copy();ar[:,[2,3]]=ar[:,[3,2]]
            af=np.vstack([a,ar]);am=af[:,1:5];du=np.linalg.solve(B,am.T).T
            jf=af[:,0]-np.einsum('ij,ij->i',am,du)
            df=np.sqrt(jf[0]/jf)
            full_shift=np.linalg.solve(B,(am[0]-df[:,None]*am).T).T
            rb=float(spec['gauge_radius'])
            m1=float(np.min(df*rb-full_shift[:,0]));m2=float(np.min(df*rb+full_shift[:,0]))
            extrema=lambda x:[float(np.min(x)),float(np.max(x))]
            result=dict(spatial_level=[order,az],full_clocks=len(af),initial=a[0,:5].tolist(),
                full_moment_range=[extrema(col) for col in af[:,:5].T],
                input_metric=[float(np.min(a[:,5])),float(np.max(a[:,6]))],
                two_moment_true_scale=extrema(a[:,7]),two_moment_true_parallel=extrema(a[:,8]),
                two_moment_metric=[float(np.min(a[:,9])),float(np.max(a[:,10]))],
                maximum_sampled_curvature=float(np.max(a[:,11])),first_mark_gap=float(a[0,12]),
                two_moment_inherited_radius=float(np.min(a[:,7]*rb-abs(a[:,8]))),
                assumed_gauge_radius=rb,five_invariant=extrema(jf),five_scale=extrema(df),
                five_minimum_initial_width=np.maximum(0,-np.min(full_shift[:,1:],axis=0)).tolist(),
                five_best_parallel=(m1-m2)/2,five_allowable_expanded_diameter=10*(.4*m1+.6*m2),
                finite_time_and_material_quadrature=True)
            imin,imax=int(np.argmin(a[:,0])),int(np.argmax(a[:,0]))
            result['area_extreme_locations']=[(int(schedule[k][0]),int(round(schedule[k][1]*count)),count,float(clocks[k])) for k in (imin,imax)]
            if spec.get('vertical_response'):
                result['physical_vertical_two_moment']=dict(
                    metric=[float(np.min(a[:,13])),float(np.max(a[:,14]))],scale=extrema(a[:,15]),
                    scalar_root=extrema(a[:,16]),max_M_residual=float(np.max(abs(a[:,17]))),
                    minimum_monotone_slope=float(np.min(a[:,18])),maximum_lipschitz=float(np.max(a[:,19])),
                    maximum_derivative_lipschitz=float(np.max(a[:,20])),inherited_radius=float(np.min(a[:,21])),
                    response_norm=extrema(a[:,22]))
            key=f'{name}-{level}';results[key]=result
            np.savez_compressed(out/(key+'-true-moment-and-metric-prices.npz'),
                                time=clocks,records=a,full_scale=df,full_parallel_and_width=full_shift)
            print('PHYSICAL FIVE INTEGRALS AND TWO-MOMENT PARALLEL METRIC',key,json.dumps(result),flush=True)
        del fit,N
        gc.collect()
    filename='full-chord-two-jet-prices.json' if spec.get('physical_chord_prices') else 'two-integral-parallel-and-five-quantity-prices-on-both-time-families.json'
    if spec.get('geometry_prices'):filename='physical-signed-focal-and-cylindrical-thresholds.json'
    (out/filename).write_text(json.dumps(results,indent=2)+'\n')



def enclose_t18_moments_between_controls(options,root,out,cfg,raw):
    """Use the complete certified T18 spectrum and the actual time derivative of both integrals."""
    import copy
    from flint import arb as A
    spec=options['joint_time_sections']['whole_time_moments']
    trace=[]
    for pose in range(10):
        sel=copy.deepcopy(options)
        loc=dict(spec['disk'])
        first=min(6*pose,53)
        loc.update(family='T18',time_interval=first,time_fraction=[6*pose-first,1],mirror_perimeters=True)
        sel['joint_time_sections']['directed_full_disk']=loc
        destination=out/f'lobatto-{pose}';destination.mkdir(exist_ok=True)
        directed_full_disk(sel,root,destination,copy.deepcopy(cfg),raw)
        node=json.loads((destination/'directed-area-and-integrated-mean-curvature-of-the-true-calibrated-sphere.json').read_text())
        per=json.loads((destination/'two-true-meridian-perimeters.json').read_text())
        assert node['angular_range']==[0,options['quadrant']]
        trace.append([A(node['area']),A(node['integrated_mean_curvature']),A(per['x']),A(per['y'])])
    e=A('.000610');R=A('.298832')
    a0,m0,px0,py0=trace[0]
    ratio=(1+e)/(1-e)
    area_bound=a0.upper()*ratio
    step=A.pi()/36
    # In Chebyshev angle: fixed W, actual G has degree 36 and sup norm error e.
    mean_modulus=area_bound*18*e*step/(R*(1-e))
    area_modulus=area_bound*36*e*step/(1-e)
    area=a0/ratio
    area=area.union(a0*ratio)
    mean=trace[0][1]
    for row in trace[1:]:mean=mean.union(row[1])
    mean+=A(0,1)*mean_modulus
    j=area-mean**2/(4*A.pi())
    # The full-movie lower and upper metric bounds also give this clock-free length comparison.
    perimeter=px0.union(py0)
    perimeter=(perimeter/ratio.sqrt()).union(perimeter*ratio.sqrt())
    L=(2*px0-m0)/(2*A.pi());diff=A('.01')
    wc=L+ A(0,1)*diff
    j0=a0-m0**2/(4*A.pi());w0=L-diff
    target=j0+w0*(2*px0-m0)-A.pi()*w0**2
    c=(A.pi()-2).union(A.pi())
    b=wc*(2*perimeter-mean)
    const=-(target+c*wc**2)
    assert L>diff and j<0 and const>0 and (b*b-4*j*const)>0
    d=(-b-(b*b-4*j*const).sqrt())/(2*j)
    assert d>0
    rel=(2*px0-d*mean-2*A.pi()*wc)/(4*A.pi())
    report=dict(reference='18 physical position degrees; certified common metric +/-610 ppm across all time',
      nodes=[[str(v) for v in row] for row in trace],
      area=str(area),mean=str(mean),J=str(j),perimeter=str(perimeter),L=str(L),
      mean_temporal_remainder=str(mean_modulus),area_temporal_remainder=str(area_modulus),
      exchanged_scale=str(d),exchanged_parallel_before_common_shift=str(rel),quadratic_constant=str(const))
    (out/'directed-t18-whole-time-integrals-and-positive-scale.json').write_text(json.dumps(report,indent=2)+'\n')
    print('RIGOROUS WHOLE-TIME T18 INTEGRALS AND SIMPLE POSITIVE REAL ROOT',json.dumps(report),flush=True)


def enclose_mirror_perimeters(panel, nt, cells, scale, out):
    def length_box(line,depth):
        def euclidean(x,y):return sum((xx-yy)**2 for xx,yy in zip(x,y)).sqrt()
        if depth==0:
            low=euclidean(line[0],line[-1]);high=sum(euclidean(a,b) for a,b in zip(line,line[1:]))
            return low.union(high)
        left=[];right=[]
        while line:
            left.append(line[0]);right.append(line[-1])
            line=[[(x+y)/2 for x,y in zip(a,b)] for a,b in zip(line,line[1:])]
        return length_box(left,depth-1)+length_box(right[::-1],depth-1)
    result={}
    for name,j,sign in [('x',nt-1,A(1)),('y',0,A(-1))]:
        raw=panel(j)
        total=A(0)
        for k in range(cells):
            row=raw[18*k:18*k+18]
            curve=[[scale*sum(coef*sign**i for i,coef in enumerate(row[6*axis+a]))
                    for axis in range(3)] for a in range(6)]
            total+=length_box(curve,5)
        result[name]=str(4*total)
    (out/'two-true-meridian-perimeters.json').write_text(json.dumps(result,indent=2)+'\n')



def intrinsic_focal_prices(fit,mesh,order,radial,weight,angular_weight,radius,out,tag):
    """Gauss equation for the true frozen metric embedded diagonally in the 19 ambient factors."""
    nodes=mesh.v
    cosine=mesh.C*(1-nodes[:,None])
    L=mesh.L
    raw=fit.X
    weights=np.full(19,mesh.cfg['fraction']/18.)
    weights[[0,-1]]*=.5
    weights[9]+=1-mesh.cfg['fraction']
    def fields(i):
        if i<=9:
            y=raw[i]
        else:
            y=raw[18-i][:,[1,0,2],:,::-1].copy()
            y[[2,4]]*=-1
        _,v,a,vv,va,aa=y
        return (L*v,cosine*a,L*L*vv,L*cosine*va,cosine**2*aa)
    def angular_diff(f,n,parity=1):
        full=np.concatenate([f,parity*f[:,-2:0:-1]],axis=1)
        freq=2*np.arange(full.shape[1]//2+1)
        mult=(1j*freq)**n
        if n%2:mult[-1]=0
        return np.fft.irfft(np.fft.rfft(full,axis=1)*mult,n=full.shape[1],axis=1)[:,:f.shape[1]]
    sample,ww=np.polynomial.legendre.leggauss(order)
    bary=np.sqrt((1-sample**2)*ww)*(-1.)**np.arange(order)
    dif=sample[:,None]-sample[None,:]
    np.fill_diagonal(dif,1.)
    D=bary[None,:]/bary[:,None]/dif
    np.fill_diagonal(D,0.);np.fill_diagonal(D,-D.sum(axis=1))
    def radial_diff(f,n):
        x=f.reshape((len(radial)-1,order,f.shape[1]))
        deriv=np.einsum('ij,kjl->kil',D if n==1 else D@D,x)
        deriv*=((2/np.diff(radial))**n)[:,None,None]
        return deriv.reshape(f.shape)
    def prod(v,w):return np.einsum('ivw,ivw->vw',v,w)
    for name,coeff in [('degree-eighteen-frozen-W',weights),('degree-eighteen-physical-initial',np.eye(1,19,0)[0])]:
        metric=np.zeros((3,)+fit.geometry);c1=np.zeros((3,2)+fit.geometry)
        for i,w in enumerate(coeff):
            if w==0:continue
            y=fields(i)
            metric+=w*np.stack([prod(y[0],y[0]),prod(y[0],y[1]),prod(y[1],y[1])])
            c1+=w*np.stack([[prod(y[j],y[k]) for k in (0,1)] for j in (2,3,4)])
        A,B,C=metric;det=A*C-B*B
        if np.min(det)<=0:raise ValueError('degenerate actual metric')
        gammav=(C*c1[:,0]-B*c1[:,1])/det
        gammaa=(A*c1[:,1]-B*c1[:,0])/det
        gauss=np.zeros_like(A)
        for i,w in enumerate(coeff):
            if w==0:continue
            y=fields(i)
            normal=[y[2+j]-gammav[j]*y[0]-gammaa[j]*y[1] for j in range(3)]
            gauss+=w*(prod(normal[0],normal[2])-prod(normal[1],normal[1]))
        K=gauss/det
        kv=radial_diff(K,1);ka=angular_diff(K,1)
        second=np.stack([radial_diff(K,2),radial_diff(ka,1),angular_diff(K,2)])
        hc=second-gammav*kv-gammaa*ka
        density=np.sqrt(det)*weight[:,None]*angular_weight[None,:]*8.
        neg=float(np.sum(np.maximum(-K,0)*density))
        positive=float(np.sum(np.maximum(K,0)*density))
        result={}
        for r in radius:
            t=r*r;f=1-t*K
            h=t*f*hc+2*t*t*np.stack([kv**2,kv*ka,ka**2])+K*f*f*metric
            e=h[0]/A;g=(A*h[2]-2*B*h[1]+B*B/A*h[0])/det
            cross=(A*h[1]-B*h[0])/(A*np.sqrt(det))
            low=.5*(e+g)-np.hypot(.5*(e-g),cross)
            high=.5*(e+g)+np.hypot(.5*(e-g),cross)
            visible=(K>0)&(f>0)&((low>0)|(high<0))
            dv=np.stack([radial_diff(v,1) for v in h])
            da=np.stack([angular_diff(h[0],1),angular_diff(h[1],1,-1),angular_diff(h[2],1)])
            third=np.stack([
                dv[0]-2*(gammav[0]*h[0]+gammaa[0]*h[1]),
                da[0]+2*dv[1]-2*(2*gammav[1]*h[0]+2*gammaa[1]*h[1]+gammav[0]*h[1]+gammaa[0]*h[2]),
                2*da[1]+dv[2]-2*(gammav[2]*h[0]+gammaa[2]*h[1]+2*gammav[1]*h[1]+2*gammaa[1]*h[2]),
                da[2]-2*(gammav[2]*h[1]+gammaa[2]*h[2])])
            chord=1-nodes[:,None]
            hh=np.stack([h[0],2*h[1]/chord,h[2]/chord**2])
            cc=third/np.stack([chord**k for k in range(4)])
            hh/=np.maximum(1e-180,np.max(abs(hh),axis=0))
            cc/=np.maximum(1e-180,np.max(abs(cc),axis=0))
            sylvester=np.zeros((*K.shape,5,5))
            for row in range(3):sylvester[:,:,row,row:row+3]=np.moveaxis(hh,0,-1)
            for row in range(2):sylvester[:,:,row+3,row:row+4]=np.moveaxis(cc,0,-1)
            resultant=np.linalg.det(sylvester)
            witnesses=[]
            interior=(np.abs(sample)<.75)[:,None] & ((mesh.phi>.12)&(mesh.phi<1.45))[None,:]
            for cell in range(len(radial)-1):
                kr=slice(cell*order,(cell+1)*order)
                pick=np.where(interior,np.abs(resultant[kr]),-1.)
                ir,ia=np.unravel_index(np.argmax(pick),pick.shape)
                ii=cell*order+ir
                witnesses.append([cell,float(nodes[ii]),float(mesh.phi[ia]),float(resultant[ii,ia])])
            mass=float(np.sum(K*visible*density))
            safe=(K>.01)&(f>.01)&((low>.02)|(high<-.02))
            safe_mass=float(np.sum(K*safe*density))
            result[str(r)]=dict(definite_gauss=mass,safe_positive_gauss=safe_mass,excess_over_double_negative=mass-2*neg,
                 safe_excess=safe_mass-2*neg,minimum_per_cell_witness=min(abs(x[-1]) for x in witnesses),
                 witnesses=witnesses,max_radius_squared_positive_K=float(t*np.max(K)))
        report=dict(shape=tag,negative_gauss=neg,positive_gauss=positive,gauss_bonnet=positive-neg,
                    gaussian_range=[float(K.min()),float(K.max())],radii=result,sampled=True)
        print('INTRINSIC CONTACT AND FOCAL GAUSS MASS',name,json.dumps(report),flush=True)
        np.savez_compressed(out/(name+'-'+tag+'-intrinsic-focal-and-contact-prices.npz'),
             K=K,weights=density,coordinates=mesh.v,christoffel_v=gammav,christoffel_phi=gammaa,
             Kvv=hc[0],Kva=hc[1],Kaa=hc[2],Kv=kv,Ka=ka)
        (out/(name+'-'+tag+'-intrinsic-focal-mass.json')).write_text(json.dumps(report,indent=2)+'\n')


def directed_full_disk(options,root,out,cfg,raw):
    """Use the published four-point physical controls and the same directed integration as the three-arc sphere."""
    import importlib.util
    from flint import arb_poly as Poly
    import r940_integrate_the_area_and_total_mean_curvature_of_the_actual_calibrated_sphere_with_directed_gauss_remainders as integration

    joint=options['joint_time_sections'];request=joint['directed_full_disk']
    file=root/'joint-time-certified-source.py'
    module=importlib.util.spec_from_file_location('jt54_directed_evaluator',file)
    jt=importlib.util.module_from_spec(module);module.loader.exec_module(jt)
    ctx.prec=options['precision']
    V,shared,K,n=arc.controls(cfg,raw)
    jt.waist_k=shared
    scale=src.exact(raw['x'][0]).exp();ng=request['gauss_order'];nt=options['quadrant'];order=options['angular_order']
    assert order%2==1 and order>=2*ng+3 and nt%joint['angular']==0
    first=request['time_interval'];num,den=request['time_fraction'];q=A(num)/den
    assert 0<=first<54 and 0<=num<=den
    spatial={'angular':joint['angular'],'add':joint['radial_add']}
    cfg.update(fine=sorted(set(cfg['knots']+spatial['add'])),nt=54,first=first,last=first+1,
        quadrant=nt,order=order,spatial=spatial,R1=A('.29')/scale,
        L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),h=jt.pi/(4*nt),
        top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n))
    cfg['mesh']=[A(str(v)) for v in cfg['fine']];jt.cfg=cfg
    base=[]
    if request['family']=='JT54':
        jt.interpolate(V)
        b=[comb(3,j)*q**j*(1-q)**(3-j) for j in range(4)]
        weights=(Matrix([b])*jt.physical).tolist()[0]
        lifts=jt.timelift.tolist()[3*first:3*first+4]
        jt.timelift=Matrix([(Matrix([b])*Matrix(lifts)).tolist()[0]])
        cfg['first']=cfg['last']=0
        cfg['sources']=cfg['sources']+[dict(input=str(root/'tangent-0.npz'),sha=joint['correction']['sha'])]
        m,correction=jt.local_coefficients(cfg,scale)[0]
        controls=correction[0]
    elif request['family']=='T18':
        # Use the exact Lobatto weights at the requested physical time, including for interior samples.
        a=(1-(jt.pi*first/108).cos())/2
        end=(1-(jt.pi*(first+1)/108).cos())/2
        if first==0:a=A(0)
        if first==53:end=A('.5')
        x=1-2*((1-q)*a+q*end);cheb=[A(1),x]
        for _ in range(2,19):cheb.append(2*x*cheb[-1]-cheb[-2])
        if (first==0 and num==0) or (first==53 and num==den):
            pose=0 if (first==0 and num==0) else 9
            weights=[A(int(i==pose)) for i in range(19)]
        else:
            weights=[2*(A('.5') if j in (0,18) else A(1))/18*
                     sum((A('.5') if i in (0,18) else A(1))*ci*(jt.pi*i*j/18).cos() for i,ci in enumerate(cheb))
                     for j in range(19)]
        controls=None
    else:raise ValueError('unknown physical family')
    if (first==0 and num==0) or (first==53 and num==den):
        pose=0 if first==0 else 9
        weights=[A(int(i==pose)) for i in range(19)]
    if request['family']=='T18' and (num==0 or num==den):
        knot=first+int(num==den)
        if knot%6==0:
            weights=[A(int(i==knot//6)) for i in range(19)]
    for v,w in zip(V,weights):
        if w==0:continue
        base.append((jt.bernstein(cfg,v[n:],K)*w,jt.angles(A(0),v[:n],cfg['top'],2*nt,order,cfg['C'])[1]))
    def panel(j):
        mass=base[0][0]*base[0][1][j]
        for coeff,angle in base[1:]:mass+=coeff*angle[j]
        result=mass.tolist()
        if controls is not None:
            ii=j*m//nt;unit=Poly([A(2*j+1)/(2*nt),A(1)/(2*nt)])
            knots=[A(k)/m for k in range(-3,m+4)]
            wave=jt.basis3(unit,knots,ii)
            values=Matrix([[wave[ii+k][l] for l in range(4)] for k in range(4)])
            for field,inc in zip(result,(controls[ii]*values).tolist()):
                for k,x in enumerate(inc):field[k]+=x
        return result
    rule=integration.gauss_rule(ng)
    constant=A(4**ng)/((2*ng+1)*comb(2*ng,ng)**2)
    if request.get('mirror_perimeters'):
        enclose_mirror_perimeters(panel,nt,len(cfg['mesh'])-1,scale,out)
    print('DIRECTED TRUE FULL-DISK INPUT',request['family'],first,num,den,flush=True)
    integration.integrate_position_panels(request,out,cfg,nt,ng,rule,constant,[scale]*3,first,q,panel)



def higher_tube_on_certified_movie(root,out,cfg,spec):
    """Keep the certified world time polynomial; use its proven Gram lower bound at every point."""
    import subprocess
    import sys

    # The original R940 whole-movie proof bounds (1-e)W <= G <= (1+e)W with e=.000610.
    # For any SPD G here, sqrt(det G) G >= (1-e)^2 sqrt(det W) W.
    assert cfg['limit']==.000610 and cfg['time_count']==48 and cfg['order']%2==1
    original=(root/'t18-certified-source.py').read_text()
    start=original.index(' I a[3]={t.g[',original.index('int check(const D& d,const T& t){'))
    end=original.index(' I B[ncol];',start)
    assert original[start:end].count('return 1;')==1
    assert original[start:end].count('return 2;')==1
    fixed=''' I det=d.w[0]*d.w[2]-d.w[1]*d.w[1];
 if(det.l<=0)return 2;
 I lower=I(1.)-d.eps,area=lower*rt(det);
 I a[3]={lower*d.w[0],lower*d.w[1],lower*d.w[2]};
'''
    source=original[:start]+fixed+original[end:]
    assert source[source.index(' I B[ncol];',start):]==original[end:]
    # For outward-positive curvature the old dot(N,Yij) has the opposite sign.
    # The + term therefore tests the inward radius and the - term the outward radius.
    from fractions import Fraction
    outer=spec.get('outward_radius',spec['radius'])
    ratio=Fraction(outer)/Fraction(spec['radius'])
    if max(ratio.numerator,ratio.denominator)>2**52:
        raise ValueError('ratio integers must be exact binary64 values')
    old='for(double s:{-1.,1.})if(!pos(area*a[0]+s*p,area*a[1]+s*q,area*a[2]+s*r))return 5;'
    new=('I gain=I('+str(ratio.numerator)+'.)*reciprocal(I('+str(ratio.denominator)+'.));'
         'for(double s:{-1.,1.}){I k=s>0?I(1.):gain;'
         'if(!pos(area*a[0]+s*k*p,area*a[1]+s*k*q,area*a[2]+s*k*r))return 5;}')
    assert source.count(old)==1
    source=source.replace(old,new)
    cfg['R']=float(spec['radius'])
    if str(cfg['R'])!=spec['radius']:
        raise ValueError('store the requested physical radius as the exact decimal read by Arb')
    if 'time_count' in spec:
        cfg['time_count']=int(spec['time_count'])
    guarded=root/'degree-eighteen-with-certified-tensor-lower-bound.py'
    guarded.write_text(source)
    controls=root/'stronger-tube-controls.json';controls.write_text(json.dumps(cfg))
    subprocess.run([sys.executable,'-u',guarded.name,controls.name,str(out.resolve())],
                   cwd=root,check=True)
    result=json.loads((out/'disks.json').read_text())
    assert result['bad']==[] and result['stats']['angles']==cfg['quadrant'],result
    result.update(inward_radius=spec['radius'],outward_radius=outer,physical_time_slices=cfg['time_count'],
                  original_whole_metric_error=cfg['limit'],
                  original_source=hashlib.sha256(original.encode()).hexdigest(),
                  checked_source=hashlib.sha256(source.encode()).hexdigest())
    (out/'stronger-full-time-degree-eighteen-tube.json').write_text(json.dumps(result,indent=2)+'\n')
    print('STRONGER COMPLETE T18 TUBE',json.dumps(result),flush=True)
