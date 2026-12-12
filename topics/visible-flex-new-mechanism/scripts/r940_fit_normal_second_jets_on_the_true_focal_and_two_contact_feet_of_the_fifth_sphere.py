"""Fit normal two-jets at the actual focal and ordinary contact addresses of the eighth step."""
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

import r940_rebuild_each_fifth_sphere_inside_its_own_hull_while_solving_for_one_actual_initial_metric_across_all_times as hull


def patch_basis(q, design):
    # The circular material coordinate is unwrapped only within each compact patch.
    c, size, direction, is_quadratic = design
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
    h = np.where(is_quadratic, a*a, 1.)
    hy, hu = 2*a*sy*is_quadratic, 2*a*su*is_quadratic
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


def run(orig, winner, grid, contact, r, folder):
    design, labels = basis_for_contacts(orig, winner['rows'])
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
            normals[t] = raw[inverse]*np.minimum(t1,t2)[:,None]**2
        return normals[t]
    def change(t,W,co):
        return np.einsum('pkj,k,ka->pja',W,hull.temporal(t,knots)@co,directions(t),optimize=True)
    def candidates(t,q,co,g):
        return orig(t,q)+g*change(t,patch_basis(q,design),co)
    path=Path(folder)/'fifth-sphere-free-normal-jets-on-the-actual-ordered-foot-eighth-step.json'
    path.parent.mkdir(parents=True,exist_ok=True)
    doc=dict(parent_gain=winner['gain'],centers=centers.tolist(),widths=size.tolist(),
             material_axes=axes.tolist(),quadratic=quad.tolist(),knots=knots.tolist(),exchange=[])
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
        q=hull.sec.canonical(grid(17+4*turn,37+8*turn,.283+.381*turn,labels))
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
    fine=hull.sec.canonical(grid(29,63,.807,labels))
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
        print('ACTUAL FOCAL PATCHES WITH FIXED EIGHTH INITIAL METRIC',row['gain'],
              [max(a[k] for a in row['rows']) for k in hull.keys],flush=True)
    return doc
