"""Fit normal two-jets at the actual focal and ordinary contact addresses of the eighth step."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

import r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times as hull


def patch_basis(q, design):
    # The circular material coordinate is unwrapped only within each compact patch.
    c, size, direction, powers = design
    powers = np.asarray(powers)
    if powers.dtype == np.bool_:
        powers = 2 * powers.astype(int)
    linear = powers == 1
    is_quadratic = powers == 2
    dx = (q[:, None, 0]-c[None, :, 0])/size[:, 0]
    du = ((q[:, None, 1]-c[None, :, 1]+.5) % 1.-.5)/size[:, 1]
    p = np.maximum(0., 1.-dx*dx-du*du)
    ry = -2*dx/size[:, 0]
    ru = -2*du/size[:, 1]
    b, by, bu = p**4, 4*p**3*ry, 4*p**3*ru
    byy = 12*p*p*ry*ry-8*p**3/size[:, 0]**2
    buu = 12*p*p*ru*ru-8*p**3/size[:, 1]**2
    byu = 12*p*p*ry*ru
    sy, su = direction.T/size.T
    a = dx*direction[:, 0]+du*direction[:, 1]
    h = np.where(is_quadratic, a*a, np.where(linear, a, 1.))
    slope = np.where(is_quadratic, 2*a, linear.astype(float))
    hy, hu = slope*sy, slope*su
    # At each true center, a quadratic load preserves position and its first jet.
    return np.stack((b*h, by*h+b*hy, bu*h+b*hu,
                     byy*h+2*by*hy+2*b*sy*sy*is_quadratic,
                     byu*h+by*hu+bu*hy+2*b*sy*su*is_quadratic,
                     buu*h+2*bu*hu+2*b*su*su*is_quadratic), axis=2)


def basis_for_contacts(orig, history):
    labels = []
    for row in history:
        labels.extend(hull.old.labels(row))
    selected = []
    for role, positions in [('focal', (1,)), ('ordinary', (2, 3)), ('cylinder', (5,))]:
        picked = []
        for row in sorted(history, key=lambda v: -v[role]):
            for column in positions:
                p = row['material_feet'][column]
                if np.shape(p)!=(2,):
                    continue
                y, u = p
                if not 1.e-4 < y < .9999:
                    continue
                dist = lambda a: np.hypot(a[0]-y, 2*abs((a[1]-u+.5)%1.-.5))
                if all(dist(a)>.025 for a in picked):
                    picked.append([y,u])
            if len(picked)>=10:
                break
        selected.extend(picked)
    centers, widths, axes, quad = [], [], [], []
    for y, u in sorted(set(map(tuple,selected))):
        for angular in (.065,.125):
            radial = min(1.2*angular, .83*y, .83*(1.-y))
            for a,b in [(1.,0.),(0.,1.),(.7071067811865476,.7071067811865476),(0.,0.)]:
                centers.append([y,u])
                widths.append([radial,angular])
                axes.append([a,b])
                quad.append(bool(a or b))
    if not centers:
        raise ArithmeticError('no interior physical addresses')
    return tuple(map(np.asarray, (centers,widths,axes,quad))), labels


def load_actual_quarter(orig, report):
    with Path(report).open() as handle:
        previous = json.load(handle)
    design = tuple(map(np.asarray, (previous['centers'], previous['widths'],
                                    previous['material_axes'], previous['quadratic'])))
    knots = np.asarray(previous['knots'])
    coefficients = np.asarray(previous['controls'])
    gains = [row for row in previous['independent'] if row['gain'] == .25]
    if len(gains) != 1 or not gains[0]['rows'] or np.any(coefficients[0] != 0):
        raise ValueError('the saved physical quarter is incomplete')
    winner = gains[0]
    peak = [max(row[key] for row in winner['rows']) for key in hull.keys]
    if abs(peak[0]-.5724301580277755)>1.e-10 or abs(peak[1]-1.070812061577779)>1.e-10:
        raise ValueError(('unexpected focal-corrected quarter', peak))
    centers, inverse = np.unique(design[0],axis=0,return_inverse=True)
    cache = {}
    def actual(t, q):
        z = orig(t, q)
        if t == 0:
            return z
        if t not in cache:
            jets = orig(t, centers)[inverse]
            normals = np.cross(jets[:,1], jets[:,2])
            normals /= np.linalg.norm(normals,axis=1)[:,None]
            lengths = np.linalg.norm(jets[:,1:3],axis=2)*design[1]
            cache[t] = normals*np.min(lengths,axis=1)[:,None]**2
        return z + .25*np.einsum('pkj,k,ka->pja',patch_basis(q,design),
                                hull.temporal(t,knots)@coefficients,cache[t], optimize=True)
    print('RESTORED TWO-FOOT AND NORMAL-HESSIAN QUARTER', peak, flush=True)
    return actual,winner


def add_metric_first_jets(design, history):
    # Two material directions times two tangent directions give arbitrary first-order
    # changes of the first form at a selected foot. Each field vanishes there.
    centers, widths, axes, quadratic = design
    points = []
    for row in sorted(history, key=lambda item: -item['gram']):
        p = np.asarray(row['material_feet'][0], dtype=float)
        if p.shape != (2,) or not 1.e-5 < p[0] < 1.-1.e-5:
            continue
        if any(np.hypot(q[0]-p[0],2*((q[1]-p[1]+.5)%1.-.5)) < .025 for q in points):
            continue
        points.append(p)
        if len(points) >= 14:
            break
    new_c, new_size, new_axes, mode = [], [], [], []
    for p in points:
        for angular in (.075,.145):
            radial = min(1.2*angular,.85*p[0],.85*(1.-p[0]))
            for tangent in (1,2):
                for material in np.eye(2):
                    new_c.append(p)
                    new_size.append((radial,angular))
                    new_axes.append(material)
                    mode.append(tangent)
    if not mode:
        raise ArithmeticError('no interior attained metric labels')
    powers = np.r_[2*quadratic.astype(int),np.ones(len(mode), dtype=int)]
    return (np.vstack((centers,new_c)), np.vstack((widths,new_size)),
            np.vstack((axes,new_axes)), powers), np.r_[np.zeros(len(centers), dtype=int),mode]

def run(orig, winner, grid, contact, r, folder):
    settings=Path(__file__).resolve().parents[1]/'computations'/'2026-12-11-fifth-sphere-actual-axes-and-induced-initial-ball.json'
    advanced=json.loads(settings.read_text()).get('continue_the_attained_normal_quarter_with_full_tangent_first_jets',False)
    if advanced:
        import os
        archive_root=Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary'
        members=list(archive_root.rglob('fifth-sphere-free-normal-jets-on-the-actual-ordered-foot-eighth-step.json'))
        if len(members)!=1:
            raise ValueError(('expected one archived focal quarter',members))
        orig,winner=load_actual_quarter(orig,members[0])
    design, labels = basis_for_contacts(orig, winner['rows'])
    if advanced:
        design, mode = add_metric_first_jets(design, winner['rows'])
    else:
        mode = np.zeros(len(design[0]),dtype=int)
    centers, size, axes, quad = design
    n = len(centers)
    knots = np.linspace(0,1,8)
    hot = [max(winner['rows'],key=lambda x:x[k]) for k in hull.keys]
    times = np.unique(np.r_[knots, .5*(knots[1:]+knots[:-1]), [v['t'] for v in hot]])
    normals = {}
    def directions(t):
        if t not in normals:
            c, inverse = np.unique(centers,axis=0,return_inverse=True)
            z = orig(t,c)
            raw = np.cross(z[:,1],z[:,2])
            raw /= np.linalg.norm(raw,axis=1)[:,None]
            # Normalize the physical Hessian scale of the compact quadratic loads.
            # The derivative scale is material-dependent, and the length is measured on the parent.
            t1 = np.linalg.norm(z[inverse,1],axis=1)*size[:,0]
            t2 = np.linalg.norm(z[inverse,2],axis=1)*size[:,1]
            scale = np.minimum(t1,t2)
            directions_t = raw[inverse]*scale[:,None]**2
            if advanced:
                first = z[:,1]/np.linalg.norm(z[:,1],axis=1)[:,None]
                other = np.cross(raw,first)
                for j, basis in enumerate((first,other),1):
                    active = mode == j
                    directions_t[active] = basis[inverse[active]]*scale[active,None]
            normals[t] = directions_t
        return normals[t]
    def change(t,W,co):
        return np.einsum('pkj,k,ka->pja',W,hull.temporal(t,knots)@co,directions(t),optimize=True)
    def candidates(t,q,co,g):
        return orig(t,q)+g*change(t,patch_basis(q,design),co)
    path=Path(folder)/'fifth-sphere-free-normal-jets-on-the-actual-ordered-foot-eighth-step.json'
    if advanced:
        path=Path(folder)/'fifth-sphere-with-full-tangential-metric-jets-after-the-normal-quarter.json'
    path.parent.mkdir(parents=True,exist_ok=True)
    doc=dict(parent_gain=winner['gain'],centers=centers.tolist(),widths=size.tolist(),
             material_axes=axes.tolist(),quadratic=quad.tolist(),knots=knots.tolist(),exchange=[])
    if advanced:
        doc['material_powers']=quad.tolist()
        doc['world_direction_index']=mode.tolist()
        doc['reference_initial_time']=0
    # A literal off-center derivative gate catches both the angular unwrap and the mixed product.
    probe=centers[0]+size[0]*[.14,-.21]
    vel=np.array([.21,-.17]);q=probe[None,:];h=2.e-5*min(size[0])
    jets=patch_basis(q,design)[0,0]
    def value(d):
        return patch_basis(q+d*vel,design)[0,0,0]
    first=vel@jets[1:3];second=np.array([vel[0]**2,2*np.prod(vel),vel[1]**2])@jets[3:]
    err=[abs((value(h)-value(-h))/(2*h)-first)/(1+abs(first)),
         abs((value(h)-2*value(0)+value(-h))/h**2-second)/(1+abs(second))]
    if max(err)>5.e-4:raise ArithmeticError(('physical normal patch derivative',err))
    doc['directional_jet_check']=err
    banks=[]
    rim=np.c_[np.zeros(377),np.arange(377)/377]
    for turn in range(2):
        q=hull.sec.canonical(grid(17+4*turn,37+8*turn,(.427+.291*turn) if advanced else (.283+.381*turn),labels))
        ref=orig(0.,q)
        W=patch_basis(q,design)
        for t in times:
            z=orig(t,q);hard=hull.mid.perimeter(orig(t,rim))
            _,aux=hull.old.measured(z,ref,q,t,orig,contact,r,hard)
            normal=directions(t)
            jets=lambda i:W[i,:,:,None]*normal[None,:,None,:]
            banks.append(hull.section_rows(z,ref,None,None,None,aux,hard,r,hull.temporal(t,knots),t,
                                           separate_feet=True,physical_columns=jets))
        A=vstack([v[0] for v in banks],format='csr'); k=np.concatenate([v[2] for v in banks])
        e=np.concatenate([v[1] for v in banks])
        scale=np.array([.015,.018,.016,.012])
        # One common normalized excess discourages trading the focal maximum for a lower cylinder value.
        limits=np.array([.5695,1.046,1.040,1.001])
        cap=.055
        if advanced:
            limits=np.array([.525,1.043,1.026,1.001])
            scale=np.array([.020,.014,.015,.010])
        M=hstack([A,-csr_matrix(scale[k,None])],format='csr')
        cost=np.r_[np.zeros(len(knots)*n),1.]
        bounds=[(0.,0.)]*n+[(-cap,cap)]*((len(knots)-1)*n)+[(0.,None)]
        sol=linprog(cost,A_ub=M,b_ub=limits[k]-e,bounds=bounds,method='highs')
        if not sol.success:raise ArithmeticError(sol.message)
        co=sol.x[:-1].reshape(-1,n)
        # Literal true trials add addresses to the next full fit; co[0] is exactly zero.
        q2=hull.sec.canonical(grid(21,47,.581,labels));ref2=orig(0.,q2)
        trial=[]
        for t in times:
            actual=lambda ti,p:candidates(ti,p,co,.25)
            y=actual(t,q2)
            rr,_=hull.old.measured(y,ref2,q2,t,actual,contact,r,hull.mid.perimeter(orig(t,rim)))
            labels.extend(hull.old.labels(rr));trial.append(rr)
        doc['exchange'].append(dict(peak=[max(a[k] for a in trial) for k in hull.keys],slack=float(sol.fun)))
        doc['controls']=co.tolist()
        hull.fields.loc.save(path,doc)
    fine=hull.sec.canonical(grid(31 if advanced else 29,67 if advanced else 63,.471 if advanced else .807,labels))
    ref=orig(0.,fine)
    W=patch_basis(fine,design)
    gains=(0.,.0625,.125,.25,.5,1.)
    doc['independent']=[dict(gain=g,rows=[]) for g in gains]
    for t in np.unique(np.r_[times,.29*times[:-1]+.71*times[1:],.73*times[:-1]+.27*times[1:]]):
        z=orig(t,fine);delta=change(t,W,co);hard=hull.mid.perimeter(orig(t,rim))
        for row in doc['independent']:
            g=row['gain']
            actual=lambda ti,p:candidates(ti,p,co,g)
            a,_=hull.old.measured(z+g*delta,ref,fine,t,actual,contact,r,hard)
            row['rows'].append(a)
        hull.fields.loc.save(path,doc)
    for row in doc['independent']:
        print('FULL TANGENT METRIC JETS AFTER THE ATTAINED NORMAL QUARTER' if advanced else 'ACTUAL FOCAL PATCHES WITH FIXED EIGHTH INITIAL METRIC',row['gain'],
              [max(a[k] for a in row['rows']) for k in hull.keys],flush=True)
    return doc
