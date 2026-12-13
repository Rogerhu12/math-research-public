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
    is_cubic = powers == 3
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
    h = np.where(is_cubic, a**3, np.where(is_quadratic, a*a, np.where(linear, a, 1.)))
    slope = np.where(is_cubic, 3*a*a, np.where(is_quadratic, 2*a, linear.astype(float)))
    second = np.where(is_cubic, 6*a, 2*is_quadratic.astype(float))
    hy, hu = slope*sy, slope*su
    # At each true center, a quadratic load preserves position and its first jet.
    return np.stack((b*h, by*h+b*hy, bu*h+b*hu,
                     byy*h+2*by*hy+b*sy*sy*second,
                     byu*h+by*hu+bu*hy+b*sy*su*second,
                     buu*h+2*bu*hu+b*su*su*second), axis=2)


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


def restore_tangent_eighth(parent, directory):
    members = list(directory.rglob('fifth-sphere-with-full-tangential-metric-jets-after-the-normal-quarter.json'))
    if len(members) != 1:
        raise ValueError(('expected the archived tangent movie', members))
    doc = json.loads(members[0].read_text())
    design = tuple(np.asarray(doc[key]) for key in
                   ('centers', 'widths', 'material_axes', 'material_powers'))
    mode = np.asarray(doc['world_direction_index'])
    knots = np.asarray(doc['knots'])
    controls = np.asarray(doc['controls'])
    winner, = [row for row in doc['independent'] if row['gain'] == .125]
    peak = [max(row[k] for row in winner['rows']) for k in hull.keys]
    if (max(abs(peak[i]-expected) for i, expected in enumerate(
            [.5697690722586182,1.0795856910090686,1.0531951366570158,1.0117570230779078]))>1.e-10
            or np.any(controls[0] != 0)):
        raise ValueError(('incorrect fixed-initial tangent movie', peak))
    points, inverse = np.unique(design[0], axis=0, return_inverse=True)
    cache = {}
    def physical(t, q):
        z = parent(t, q)
        if t == 0:
            return z
        if t not in cache:
            jets = parent(t, points)
            unit = jets[:,1] / np.linalg.norm(jets[:,1],axis=1)[:,None]
            normal = np.cross(jets[:,1],jets[:,2])
            normal /= np.linalg.norm(normal,axis=1)[:,None]
            scale = np.min(np.linalg.norm(jets[inverse,1:3],axis=2)*design[1],axis=1)
            axes = normal[inverse] * scale[:,None]**2
            for index, tang in enumerate((unit,np.cross(normal,unit)),1):
                active = mode==index
                axes[active] = tang[inverse[active]]*scale[active,None]
            cache[t] = axes
        return z + .125*np.einsum('pkj,k,ka->pja',patch_basis(q,design),
                                  hull.temporal(t,knots)@controls,cache[t],optimize=True)
    print('RESTORED ATTAINED TANGENTIAL EIGHTH ON ITS OWN INITIAL METRIC', peak, flush=True)
    return physical, winner


def release_cylinder_foot_values_and_slopes(design, mode, rows):
    centers, sizes, axes, powers = [v.tolist() for v in design]
    modes = mode.tolist()
    sites=[]
    for row in sorted(rows,key=lambda item:-item['cylinder']):
        p=np.asarray(row['material_feet'][5],dtype=float)
        if p.shape != (2,) or not 1.e-5<p[0]<.99999:
            continue
        if all(np.hypot(p[0]-q[0],2*((p[1]-q[1]+.5)%1.-.5))>.016 for q in sites):
            sites.append(p)
        if len(sites)>=12:
            break
    if not sites:
        raise ValueError('no movable cap foot of a cylinder contact')
    # Every chosen cylinder foot gets all three world value components and both
    # material derivatives in each component. All patches vanish on the rigid rim.
    for y,u in sites:
        for angular in (.085,.155):
            dy=min(1.35*angular,.86*y,.86*(1-y))
            for axis in range(3):
                for vector,power in (([0.,0.],0),([1.,0.],1),([0.,1.],1)):
                    centers.append([y,u]);sizes.append([dy,angular]);axes.append(vector)
                    powers.append(power);modes.append(3+axis)
    return tuple(map(np.asarray,(centers,sizes,axes,powers))),np.asarray(modes)


def restore_coupled_sixteenth(parent, directory, sparse_parent=False, cubic_parent=False):
    name = ('fifth-sphere-sparse-world-jet-correction-of-the-coupled-cylinder-sixteenth.json'
            if sparse_parent else 'fifth-sphere-finite-coupled-cylinder-foot-value-and-derivative-controls.json')
    if cubic_parent:
        name = 'fifth-sphere-cubic-neighbours-of-the-real-sparse-full-gain.json'
    members = list(directory.rglob(name))
    if len(members) != 1:
        raise ValueError(('expected one completed cylinder fit', members))
    report = json.loads(members[0].read_text())
    design = tuple(np.asarray(report[key]) for key in
                   ('centers', 'widths', 'material_axes', 'material_powers'))
    mode = np.asarray(report['world_direction_index'])
    knots = np.asarray(report['knots'])
    controls = np.asarray(report['controls'])
    gain = 1. if sparse_parent else .0625
    winner, = [test for test in report['independent'] if test['gain'] == gain and 'coefficients' not in test]
    if cubic_parent:
        controls = np.asarray(report['actual_centers_after_exchange'])
        rejected = winner
        winner, = [test for test in report['independent']
                   if test.get('coefficients') == 'actual_centers_after_exchange' and test['gain'] == 1.]
    elif sparse_parent:
        rejected, = [test for test in report['independent']
                     if test.get('coefficients') == 'actual_centers_after_exchange']
    else:
        rejected, = [test for test in report['independent'] if test['gain'] == .125]
    peak = [max(row[key] for row in winner['rows']) for key in hull.keys]
    expected = ([.568292280084087,1.0670033292935517,1.0520142159623103,1.0066817684616154]
                if sparse_parent else [.570216764520941,1.0744499755459351,1.0623466044478855,1.0111182927598363])
    if cubic_parent:
        expected = [.563023596594826,1.064171188533612,1.0466064668742487,1.002555030425965]
    if np.max(np.abs(np.asarray(peak[:4]) - expected)) > 1.e-10 or np.any(controls[0] != 0):
        raise ValueError(('changed accepted cylinder field or fixed initial', peak))
    points, inverse = np.unique(design[0], axis=0, return_inverse=True)
    cache = {}
    def actual(t, q):
        z = parent(t, q)
        if t == 0:
            return z
        if t not in cache:
            zc = parent(t, points)
            normal = np.cross(zc[:,1], zc[:,2])
            normal /= np.linalg.norm(normal, axis=1)[:,None]
            first = zc[:,1] / np.linalg.norm(zc[:,1], axis=1)[:,None]
            scale = np.min(np.linalg.norm(zc[inverse,1:3],axis=2)*design[1],axis=1)
            axes = normal[inverse]*scale[:,None]**2
            for j, tangent in enumerate((first,np.cross(normal,first)),1):
                active = mode == j
                axes[active] = tangent[inverse[active]]*scale[active,None]
            for k in range(3):
                active = mode == k+3
                axes[active] = np.eye(3)[k]*scale[active,None]
            cache[t] = axes
        return z + gain*np.einsum('pkj,k,ka->pja',patch_basis(q,design),
                     hull.temporal(t,knots)@controls,cache[t],optimize=True)
    print('RESTORED PLAIN SPARSE UNIT GAIN' if sparse_parent else 'RESTORED CYLINDER SIXTEENTH WITH ALL REJECTED EIGHTH CONTACTS',peak,flush=True)
    return actual, winner, rejected['rows']


def add_cubic_neighbours(design, modes, rows):
    """Add controls with a vanishing two-jet at each selected central foot."""
    centers, widths, axes, powers = design
    extra = []
    points = []
    for kind, positions in (('gram',(0,)),('focal',(1,)),('ordinary',(2,3)),('cylinder',(5,))):
        picked = 0
        for row in sorted(rows,key=lambda rec: -rec[kind]):
            for idx in positions:
                p = np.asarray(row['material_feet'][idx],dtype=float)
                if p.shape != (2,) or not .0001 < p[0] < .9999:
                    continue
                if any(np.hypot(p[0]-q[0],2*((p[1]-q[1]+.5)%1.-.5)) < .021 for q in points):
                    continue
                points.append(p)
                for angle in (.105,.18):
                    radius=min(.86*p[0],.86*(1.-p[0]),1.1*angle)
                    for direction in ((1.,0.),(0.,1.),(2**-.5,2**-.5)):
                        for axis in range(3,6):
                            extra.append((p,(radius,angle),direction,axis))
                picked += 1
                if picked >= 3:
                    break
            if picked >= 3:
                break
    if not extra:
        raise ValueError('missing full-gain hotspot')
    p,w,a,m = zip(*extra)
    return (np.vstack((centers,p)),np.vstack((widths,w)),np.vstack((axes,a)),
            np.r_[powers.astype(int),np.full(len(extra),3)]), np.r_[modes,m]


def add_measured_principal_curvature_columns(orig, design, modes, history):
    """Place a normal quadratic along the true principal *covector* at each bad foot."""
    centers, widths, axes, powers = [list(np.asarray(x)) for x in design]
    direction_indices = list(modes)
    used = []
    for row in sorted(history, key=lambda rec: -rec['focal']):
        p = np.asarray(row['material_feet'][1], dtype=float)
        if p.shape != (2,) or not .0001 < p[0] < .9999:
            continue
        t = float(row['t'])
        if any(abs(t-old_t)<.04 and np.hypot(p[0]-q[0],2*((p[1]-q[1]+.5)%1.-.5))<.017 for old_t,q in used):
            continue
        z = orig(t,p[None,:])[0]
        n = np.cross(z[1],z[2]); n /= np.linalg.norm(n)
        G = z[1:3] @ z[1:3].T
        B = np.array([[z[3]@n,z[4]@n],[z[4]@n,z[5]@n]])
        C = np.linalg.cholesky(G)
        frame = np.linalg.inv(C)
        ev, V = np.linalg.eigh(frame@B@frame.T)
        cov = C@V[:,int(np.argmax(np.abs(ev)))]
        for angular in (.085,.155):
            radius = min(1.3*angular,.85*p[0],.85*(1-p[0]))
            size = np.array([radius,angular])
            v = size*cov
            centers.append(p); widths.append(size); axes.append(v/np.linalg.norm(v))
            powers.append(2); direction_indices.append(0)
        used.append((t,p.copy()))
        if len(used)>=12:
            break
    if not used:
        raise ValueError('no true principal curvature foot on the returned recentered world')
    return tuple(map(np.asarray,(centers,widths,axes,powers))),np.asarray(direction_indices),used


def run(orig, winner, grid, contact, r, folder):
    settings=Path(__file__).resolve().parents[1]/'computations'/'2026-12-11-fifth-sphere-actual-axes-and-induced-initial-ball.json'
    advanced=json.loads(settings.read_text()).get('continue_the_attained_normal_quarter_with_full_tangent_first_jets',False)
    cylinder_release=json.loads(settings.read_text()).get('couple_all_cap_values_and_first_jets_at_the_fifth_sphere_cylinder_feet',False)
    sparse_correction=json.loads(settings.read_text()).get('use_attained_cylinder_sixteenth_and_sparse_bounded_world_jets',False)
    cubic_continuation = json.loads(settings.read_text()).get("continue_the_plain_sparse_full_gain_with_cubic_neighboring_world_jets",False)
    principal_stage = json.loads(settings.read_text()).get("continue_the_recentered_cubic_world_on_its_attained_principal_focal_covectors",False)
    rejected_rows=[]
    if advanced:
        import os
        archive_root=Path(os.environ['GITHUB_WORKSPACE'])/'auxiliary'
        members=list(archive_root.rglob('fifth-sphere-free-normal-jets-on-the-actual-ordered-foot-eighth-step.json'))
        if len(members)!=1:
            raise ValueError(('expected one archived focal quarter',members))
        orig,winner=load_actual_quarter(orig,members[0])
        if cylinder_release:
            orig,winner=restore_tangent_eighth(orig,archive_root)
        if sparse_correction:
            orig,winner,rejected_rows=restore_coupled_sixteenth(orig,archive_root)
            if cubic_continuation:
                orig,winner,rejected_rows=restore_coupled_sixteenth(orig,archive_root,sparse_parent=True)
                if principal_stage:
                    orig,winner,rejected_rows=restore_coupled_sixteenth(orig,archive_root,sparse_parent=True,cubic_parent=True)
    history=winner['rows']+rejected_rows
    design, labels = basis_for_contacts(orig, history)
    if advanced:
        design, mode = add_metric_first_jets(design, history)
        if cylinder_release:
            design,mode=release_cylinder_foot_values_and_slopes(design,mode,history)
    else:
        mode = np.zeros(len(design[0]),dtype=int)
    if cubic_continuation:
        design,mode=add_cubic_neighbours(design,mode,history)
    principal_anchors = []
    if principal_stage:
        design,mode,principal_anchors=add_measured_principal_curvature_columns(orig,design,mode,history)
    centers, size, axes, quad = design
    n = len(centers)
    knots = np.linspace(0,1,8)
    if principal_stage:
        for key in ("focal","ordinary","cylinder","gram"):
            point = float(max(winner["rows"],key=lambda row: row[key])["t"])
            if np.min(np.abs(knots-point)) > .018:
                knots = np.sort(np.r_[knots,point])
    hot = [max(winner['rows'],key=lambda x:x[k]) for k in hull.keys]
    if rejected_rows:
        hot.extend(max(rejected_rows,key=lambda x:x[k]) for k in hull.keys)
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
                for k in range(3):
                    active = mode==3+k
                    directions_t[active] = np.eye(3)[k]*scale[active,None]
            normals[t] = directions_t
        return normals[t]
    def change(t,W,co):
        return np.einsum('pkj,k,ka->pja',W,hull.temporal(t,knots)@co,directions(t),optimize=True)
    if json.loads(settings.read_text()).get('combine_the_two_attained_principal_worlds_with_independent_time_gains'):
        from r940_combine_the_two_attained_principal_covector_worlds_of_the_fifth_sphere_by_independent_time_gains import run as combine_time_gains
        return combine_time_gains(orig,grid,contact,r,folder,archive_root,design,mode,knots,times,labels,patch_basis,change)
    def candidates(t,q,co,g):
        return orig(t,q)+g*change(t,patch_basis(q,design),co)
    path=Path(folder)/'fifth-sphere-free-normal-jets-on-the-actual-ordered-foot-eighth-step.json'
    if advanced:
        path=Path(folder)/'fifth-sphere-with-full-tangential-metric-jets-after-the-normal-quarter.json'
    if cylinder_release:
        path=Path(folder)/'fifth-sphere-finite-coupled-cylinder-foot-value-and-derivative-controls.json'
    if sparse_correction:
        path=Path(folder)/'fifth-sphere-sparse-world-jet-correction-of-the-coupled-cylinder-sixteenth.json'
    if cubic_continuation:
        path=Path(folder)/'fifth-sphere-cubic-neighbours-of-the-real-sparse-full-gain.json'
    if principal_stage:
        path=Path(folder)/"fifth-sphere-principal-covector-controls-on-the-returned-cubic-center.json"
    path.parent.mkdir(parents=True,exist_ok=True)
    doc=dict(parent_gain=winner['gain'],centers=centers.tolist(),widths=size.tolist(),
             material_axes=axes.tolist(),quadratic=quad.tolist(),knots=knots.tolist(),exchange=[])
    if principal_stage:
        doc['physical_parent']='actual_centers_after_exchange'
        doc['principal_anchors']=[[a,p.tolist()] for a,p in principal_anchors]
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
    center=np.zeros((len(knots),n))
    restored_co=[]
    old_exchanges=[]
    if cylinder_release and json.loads(settings.read_text()).get('restore_two_completed_cylinder_foot_exchanges'):
        matches=list(archive_root.rglob(path.name))
        if len(matches)!=1:
            raise ValueError(('expected one partially completed cylinder exchange',matches))
        saved=json.loads(matches[0].read_text())
        for key in ('centers','widths','material_axes','material_powers','world_direction_index','knots'):
            if not np.array_equal(np.asarray(saved[key]),np.asarray(doc[key])):
                raise ValueError(('changed cylinder design',key))
        latest=np.asarray(saved['controls'],dtype=float)
        attained=np.asarray(saved['actual_centers_after_exchange'],dtype=float)
        old_exchanges=saved['exchange']
        if len(old_exchanges)==2:
            first_center=(attained-.125*latest)/.875
            restored_co=[8*first_center,latest]
        elif len(old_exchanges)==1:
            restored_co=[latest]
        else:
            raise ValueError(('unexpected completed exchanges',len(old_exchanges)))
        if any(v.shape!=center.shape or not np.all(np.isfinite(v)) or np.any(v[0]!=0) for v in restored_co):
            raise ValueError('invalid retained cylinder controls')
        print('RESTORED CYLINDER EXCHANGES',len(restored_co),[r['peak'] for r in old_exchanges],flush=True)
    for turn in range(3 if cubic_continuation else 2 if sparse_correction else 3 if cylinder_release else 2):
        phase=((.427+.291*turn) if advanced else (.283+.381*turn))%1.
        q=hull.sec.canonical(grid(17+4*turn,37+8*turn,phase,labels))
        if not np.all(np.isfinite(q)) or np.min(q[:,0])<0 or np.max(q[:,0])>1:
            raise ValueError(('outside the fixed spherical chart',turn,q[:,0].min(),q[:,0].max()))
        ref=orig(0.,q)
        W=patch_basis(q,design)
        for t in times:
            base=orig(t,q);hard=hull.mid.perimeter(orig(t,rim))
            z=base+change(t,W,center) if cylinder_release and turn else base
            evaluate=(lambda ti,p:candidates(ti,p,center,1.)) if cylinder_release and turn else orig
            _,aux=hull.old.measured(z,ref,q,t,evaluate,contact,r,hard)
            normal=directions(t)
            jets=lambda i:W[i,:,:,None]*normal[None,:,None,:]
            rows,values,kinds=hull.section_rows(z,ref,None,None,None,aux,hard,r,hull.temporal(t,knots),t,
                                           separate_feet=True,physical_columns=jets)
            banks.append((rows,values-rows@center.ravel(),kinds))
        A=vstack([v[0] for v in banks],format='csr'); k=np.concatenate([v[2] for v in banks])
        e=np.concatenate([v[1] for v in banks])
        scale=np.array([.015,.018,.016,.012])
        # One common normalized excess discourages trading the focal maximum for a lower cylinder value.
        limits=np.array([.5695,1.046,1.040,1.001])
        cap=.055
        if advanced:
            limits=np.array([.525,1.043,1.026,1.001])
            scale=np.array([.020,.014,.015,.010])
        if cylinder_release:
            limits=np.array([.556,1.062,1.037,1.0015]);scale=np.array([.029,.021,.015,.0038]);cap=.036
        M=hstack([A,-csr_matrix(scale[k,None])],format='csr')
        cost=np.r_[np.zeros(len(knots)*n),1.]
        bounds=[(0.,0.)]*n+[(-cap,cap)]*((len(knots)-1)*n)+[(0.,None)]
        if turn<len(restored_co):
            co=restored_co[turn]
            slack=float(old_exchanges[turn]['slack'])
        else:
            if sparse_correction:
                # Signed controls are represented by their positive and negative parts.
                # A small absolute-value cost suppresses large cancelling curvature loads.
                limits=np.array([.568,1.067,1.052,1.006])
                scale=np.array([.014,.012,.012,.004])
                cap=.006
                if cubic_continuation:
                    limits=np.array([.560,1.052,1.038,1.0025])
                    scale=np.array([.014,.013,.012,.004]);cap=.009
                if principal_stage:
                    limits=np.array([.558,1.046,1.034,1.0013])
                    scale=np.array([.013,.009,.010,.003]);cap=.010
                count=len(knots)*n
                M=hstack([A,-A,-csr_matrix(scale[k,None])],format='csr')
                one_side=[(0.,0.)]*n+[(0.,cap)]*(count-n)
                cost=np.r_[np.full(2*count,.018),1.]
                sol=linprog(cost,A_ub=M,b_ub=limits[k]-e,bounds=one_side*2+[(0.,None)],method='highs')
                if not sol.success:raise ArithmeticError(sol.message)
                co=(sol.x[:count]-sol.x[count:2*count]).reshape(-1,n)
                slack=float(sol.x[-1])
            else:
                sol=linprog(cost,A_ub=M,b_ub=limits[k]-e,bounds=bounds,method='highs')
                if not sol.success:raise ArithmeticError(sol.message)
                co=sol.x[:-1].reshape(-1,n)
                slack=float(sol.fun)
        if cylinder_release:
            center=center+(.5 if sparse_correction else .125)*(co-center)
        # Literal true trials add addresses to the next full fit; co[0] is exactly zero.
        q2=hull.sec.canonical(grid(21,47,.581,labels));ref2=orig(0.,q2)
        trial=[]
        for t in times:
            actual=(lambda ti,p:candidates(ti,p,center,1.)) if cylinder_release else (lambda ti,p:candidates(ti,p,co,.25))
            y=actual(t,q2)
            rr,_=hull.old.measured(y,ref2,q2,t,actual,contact,r,hull.mid.perimeter(orig(t,rim)))
            labels.extend(hull.old.labels(rr));trial.append(rr)
        peak=[max(a[k] for a in trial) for k in hull.keys]
        if turn<len(restored_co) and np.max(np.abs(np.asarray(peak)-old_exchanges[turn]['peak']))>1.e-8:
            raise ValueError(('restored exchange failed its independent contacts',turn,peak,old_exchanges[turn]['peak']))
        doc['exchange'].append(dict(peak=peak,slack=slack))
        print('PHYSICAL EXCHANGE',turn,peak,flush=True)
        doc['controls']=co.tolist()
        if cylinder_release:
            doc['actual_centers_after_exchange']=center.tolist()
            hull.fields.loc.save(path,doc)
        hull.fields.loc.save(path,doc)
    fine=hull.sec.canonical(grid(33 if cylinder_release else 31 if advanced else 29,71 if cylinder_release else 67 if advanced else 63,.719 if cylinder_release else .471 if advanced else .807,labels))
    ref=orig(0.,fine)
    W=patch_basis(fine,design)
    gains=(0.,.125,.25,.5,.75,1.) if sparse_correction else (0.,.0625,.125,.25,.5,1.)
    doc['independent']=[dict(gain=g,rows=[]) for g in gains]
    if cylinder_release:
        doc['independent'].append(dict(gain=1.,coefficients='actual_centers_after_exchange',rows=[]))
    for t in np.unique(np.r_[times,.29*times[:-1]+.71*times[1:],.73*times[:-1]+.27*times[1:]]):
        z=orig(t,fine);delta=change(t,W,co);hard=hull.mid.perimeter(orig(t,rim))
        recentered=change(t,W,center) if cylinder_release else None
        for row in doc['independent']:
            g=row['gain']
            is_center=row.get('coefficients')=='actual_centers_after_exchange'
            weight=center if is_center else co
            physical_delta=recentered if is_center else delta
            actual=lambda ti,p:candidates(ti,p,weight,g)
            a,_=hull.old.measured(z+g*physical_delta,ref,fine,t,actual,contact,r,hard)
            row['rows'].append(a)
        hull.fields.loc.save(path,doc)
    for row in doc['independent']:
        print('MEASURED PRINCIPAL COVECTORS ON THE ATTAINED RECENTERED CUBIC WORLD' if principal_stage else 'CUBIC NEIGHBOURING FIELDS ON THE TRUE SPARSE FULL GAIN' if cubic_continuation else 'SPARSE BOUNDED FULL-WORLD JETS AFTER THE CYLINDER SIXTEENTH' if sparse_correction else 'COUPLED ACTUAL CYLINDER FEET AFTER THE TANGENTIAL EIGHTH' if cylinder_release else 'FULL TANGENT METRIC JETS AFTER THE ATTAINED NORMAL QUARTER' if advanced else 'ACTUAL FOCAL PATCHES WITH FIXED EIGHTH INITIAL METRIC',row['gain'],
              [max(a[k] for a in row['rows']) for k in hull.keys],flush=True)
    return doc
