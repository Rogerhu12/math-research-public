"""Recover physical quadrature points for boundary energies with a mass term on five accepted surfaces."""
import hashlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import r939_release_the_artificial_lower_donor_stopping_distance_while_preserving_both_real_meridians_and_the_full_material_registration as fix
import r939_apply_registered_shape_steps_to_both_direct_boundary_energy_ratios_with_true_material_and_principal_curvature_constraints as step

root = step.previous.parent
phys = step.phys
dn = step.energy.dn
BARY = np.array([[2/3, 1/6, 1/6], [1/6, 2/3, 1/6], [1/6, 1/6, 2/3]])


def quadrature(radial_grid, nangle):
    rr, aa = np.meshgrid(np.arange(len(radial_grid)-1), np.arange(nangle), indexing='ij')
    rr, aa = rr.ravel(), aa.ravel()
    hx = radial_grid[rr+1] - radial_grid[rr]
    x0 = radial_grid[rr]
    x1 = x0 + hx
    du = 2*np.pi/nangle
    u0 = aa*du
    u1 = u0 + du
    x = np.r_[np.c_[x0, x1, x1], np.c_[x0, x1, x0]]
    u = np.r_[np.c_[u0, u0, u1], np.c_[u0, u1, u1]]
    left, right = rr*nangle+aa, rr*nangle+(aa+1)%nangle
    triangles = np.r_[np.c_[left, left+nangle, right+nangle], np.c_[left, right+nangle, right]]
    return (x@BARY.T).ravel(), (u@BARY.T).ravel(), triangles


def read_points(inner, height, coefficients, phase, x, u):
    fields = []
    for j in range(0, len(x), 2048):
        subset = slice(j, j+2048)
        state = inner.eval(x[subset], u[subset], False)
        X, T = state['X'], state['frame']
        O, B, C, _, h = height.field(height.table(X[:, 2]), coefficients, phase)
        position = np.c_[phys.apply(O, phys.apply(B, X[:, :2])), X[:, 2]+h[0]]
        tangent = phys.apply(B, T[:, :, :2])+T[:, :, 2, None]*phys.apply(C, X[:, :2])[:, None, :]
        tangent = np.concatenate((phys.apply(O, tangent), (1+h[1])[:, None, None]*T[:, :, 2, None]), axis=2)
        fields.append((position, tangent, X, T, state['phi'], state['H'].T, state['chart']))
    return [np.concatenate([p[index] for p in fields]) for index in range(7)]


def check_fields(saved, P, na, A, weights, density):
    tri, grad = saved['triangle'], saved['gradient']
    primal, stream, period = saved['primal'], saved['stream'], saved['flux']
    m = primal.shape[1]
    a = np.einsum('tki,tkm->tim',grad,primal[tri])
    b = np.einsum('tki,tkm->tim',grad,stream[tri])
    b[:, 1, :] += period
    Aint = (weights[:,None,None]*A).reshape(-1, 3, 2, 2).sum(axis=1)
    upper = np.einsum('tir,tij,tjs->rs',a,Aint,a,optimize=True)
    dual_quadratic = np.einsum('tir,tij,tjs->rs',b,Aint,b,optimize=True)
    linear = np.zeros((m,m))
    for sign, trace, psi in ((-1,P[:na],stream[:na]),(1,P[na:],stream[-na:])):
        avg = (trace + np.roll(trace,-1,axis=0))/2
        linear += sign*((np.roll(avg,1,axis=0)-avg).T@psi)
    linear += (2*np.pi/na)*(P[na:].sum(axis=0)-P[:na].sum(axis=0))[:,None]*period
    lower = linear+linear.T-dual_quadratic
    values = np.einsum('jk,tkm->tjm',BARY,primal[tri]).reshape(-1,m)
    harmonic_mass = values.T@((weights*density)[:,None]*values)
    errors = dict(upper=float(abs(upper-saved['U']).max()),lower=float(abs(lower-saved['L']).max()),
                  trace=float(abs(np.r_[primal[:na],primal[-na:]]-P).max()))
    scale = max(1.,abs(upper).max(),abs(lower).max())
    if max(errors.values()) > 2e-9*scale:
        raise ArithmeticError(f'Quadrature replay changed the stored primal or dual field: {errors}')
    return upper,lower,harmonic_mass,errors


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text()); folder=Path(sys.argv[2]); out=Path(sys.argv[3])
    out.mkdir(exist_ok=True); rows=[];start=time.perf_counter()
    def emit(kind,row):
        rows.append(dict(kind=kind,**row))
        path=out/'summary.tmp';path.write_text(json.dumps(dict(rows=rows),default=root.scalar,allow_nan=False))
        path.replace(out/'summary.json');print('MASS_QUADRATURE',kind,json.dumps(row,default=root.scalar),flush=True)
    bodies, _ = root.restore(cfg,folder,emit)
    op=cfg['physical_yaw']
    height=phys.Height(op['lo'],op['hi'],op['knots'])
    for i,body in enumerate(bodies):
        with np.load(folder/f'actual-physical-definition-{i}.npz') as f:
            coefficients=f['shape'];phase=float(f['phase']);w=body.s.w
            release=fix.Released(w,cfg['source_repair'])
            release.weights=f['clock_weights'].copy()
            w.support=release.support
        for level in cfg['cache_levels']:
            with np.load(folder/f'new-direct-energy-{level}-{i}.npz') as f:
                if not np.array_equal(f['weights'],release.weights) or not np.array_equal(f['shape'],coefficients) or float(f['fixed_phase'])!=phase:
                    raise ArithmeticError('Saved energy and physical definition differ')
                native=f['base_pressure'];na=(len(native)//2)*(2**level)
                P=dn.prolong_boundary(native,len(native)//2,na)
                x,u,tri=quadrature(f['radial_grid'],na)
                if not np.array_equal(tri,f['triangle']):raise ArithmeticError('Parent triangle ordering changed')
                X,T,baseX,baseT,normal_angle,support,chart=read_points(body.s.inner,height,coefficients,phase,x,u)
                G=T@T.transpose(0,2,1);density=np.sqrt(np.linalg.det(G))
                if not np.isfinite(density).all() or density.min()<=0:raise ArithmeticError('Singular surface quadrature')
                A=density[:,None,None]*np.linalg.inv(G);weights=np.repeat(f['area']/3,3)
                U,L,M,errors=check_fields(f,P,na,A,weights,density)
                path=out/f'physical-dirichlet-quadrature-{level}-{i}.npz'
                np.savez_compressed(path,x=x,u=u,X=X,T=T,base_X=baseX,base_T=baseT,G=G,conductivity=A,sqrt_det_G=density,
                                    normal_angle=normal_angle,base_support=support,base_chart=chart,weights=weights,triangle=tri,gradient=f['gradient'],area=f['area'],barycentric=BARY,hard_trace=P,
                                    primal=f['primal'],stream=f['stream'],flux=f['flux'],upper=U,lower=L,harmonic_mass=M,
                                    radial_grid=f['radial_grid'],physical_shape=coefficients,clock_weights=release.weights,phase=phase)
                emit('field',dict(time=i/4,level=level,name=path.name,points=len(x),true_area=weights@density,checks=errors,
                                  positive_mass_product_spectrum=np.linalg.eigvalsh(M),bytes=path.stat().st_size,
                                  sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    emit('complete',dict(seconds=time.perf_counter()-start,pde_solves=0,shape_steps=0,fields=len(bodies)*len(cfg['cache_levels'])))


if __name__=='__main__':main()
