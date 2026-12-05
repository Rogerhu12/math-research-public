import json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_replay_the_entire_changed_reference_spindle_with_a_quadratic_intrinsic_cap_cover_and_both_motion_and_material_sources as physical


def collect(movie, t, x, u, chunk=2800):
    jets = []
    normals = []
    for start in range(0, len(x), chunk):
        end = start + chunk
        value = movie.eval(t, x[start:end], u[start:end], True)
        jets.append(physical.change.jets(value))
        normals.append(value['N'])
    W = np.concatenate(jets, axis=1)
    N = np.concatenate(normals, axis=0)
    T = W[1:3].transpose(1,0,2)
    G = T @ T.transpose(0,2,1)
    entries = -np.einsum('aij,ij->ia', W[3:], N)
    II = entries[:,[0,1,1,2]].reshape(-1,2,2)
    L = np.linalg.inv(np.linalg.cholesky(G))
    B = L @ II @ L.transpose(0,2,1)
    K = np.linalg.eigvalsh(B)
    if not np.all(np.isfinite(W)) or not np.all(np.isfinite(K)):
        raise ArithmeticError('Nonfinite physical jets or principal curvatures')
    return dict(x=x,u=u,W=W,N=N,G=G,II=II,K=K)


def quadratic(X, N, radius):
    # An axis-preserving diagonal positive definite quadratic is fitted on a bounded subsample.
    # The minimizer value is recomputed on all source points and their horizontal-plane reflections.
    a = N * (X - radius * N)
    seed = np.unique(np.concatenate([np.arange(0,len(a),13), np.argmin(a,axis=0)]))
    for _ in range(8):
        A = np.column_stack((-a[seed], np.ones(len(seed))))
        res = linprog([0.,0.,0.,-1.], A_ub=A, b_ub=np.zeros(len(A)), A_eq=[[1.,1.,1.,0.]],
                      b_eq=[1.], bounds=[(.015,1.)]*3+[(None,None)], method='highs')
        if not res.success:
            raise ArithmeticError(res.message)
        coeff = res.x[:3]
        values = a @ coeff
        bad = np.flatnonzero(values < res.x[3]-1.e-10)
        if not len(bad): break
        ids = bad[np.argsort(values[bad])[:100]]
        seed = np.union1d(seed,ids)
    i = int(np.argmin(values))
    return coeff, values, i


def registered_error(F, initial):
    Li = np.linalg.inv(np.linalg.cholesky(initial['G']))
    M = Li @ F['G'] @ Li.transpose(0,2,1)
    return np.max(abs(np.linalg.eigvalsh(M)-1.),axis=1)


def select_sites(F, number=24):
    order = np.argsort(-np.max(np.abs(F['K']),axis=1))
    sites=[]
    for i in order:
        x,u=F['x'][i], F['u'][i]
        if all(((x-F['x'][j])/.02)**2 + (np.angle(np.exp(1j*(u-F['u'][j])))/.10)**2>1 for j in sites):
            sites.append(int(i))
            if len(sites)==number:break
    return np.array(sites)


def run_audit(cfg, folder, out):
    op=cfg['early_audit']
    M=physical.Movie(cfg,folder)
    x1=np.linspace(.00073,.99911,int(op['radial']))
    u1=2*np.pi*(np.arange(int(op['angular']))+.314159)/int(op['angular'])
    XX,UU=np.meshgrid(x1,u1,indexing='ij')
    x,u=XX.ravel(),UU.ravel()
    times=op['times']
    summary=[]
    source_count=0
    for it,t in enumerate(times):
        F=collect(M,t,x,u)
        source_count+=len(x)
        if it==0: initial=F
        err=registered_error(F,initial)
        hi,nh=M.hard(t)[:2]
        X=np.concatenate((F['W'][0],hi))
        N=np.concatenate((F['N'],nh))
        coef,values,iw=quadratic(X,N,op['radius'])
        peak=np.max(np.abs(F['K']),axis=1)
        ids=select_sites(F)
        dx=np.linspace(-.8,.8,7)/(len(x1)-1)
        du=np.linspace(-.8,.8,9)*(2*np.pi/len(u1))
        ix,iu=np.meshgrid(dx,du,indexing='ij')
        nonzero=(ix!=0)|(iu!=0)
        xx=F['x'][ids,None]+ix[nonzero]
        uu=F['u'][ids,None]+iu[nonzero]
        ok=(xx>=0)&(xx<=1)
        near=collect(M,t,xx[ok],np.mod(uu[ok],2*np.pi))
        source_count+=int(ok.sum())
        j=np.unravel_index(np.abs(near['K']).argmax(),near['K'].shape)[0]
        geom=M.weight(t)
        row=dict(t=t,grid=int(len(x)),new_near=int(len(near['x'])),time_weight=geom,
                 cap_factor=physical.cap_guard(M.parent.hard(t),cfg['early_polar_protection']),
                 support_matrix_diagonal=coef.tolist(),smallest_support=float(values[iw]),
                 support_point=X[iw].tolist(),base_grid_k=float(np.max(peak)),
                 near_k=float(np.abs(near['K'][j]).max()),near_xy=[float(near['x'][j]),float(near['u'][j])],
                 reflected_diameter_z_lower=2*float(np.max(X[:,2])),
                 hausdorff_modulo_rigid_diameter_lower=max(0.,float(np.max(X[:,2]))-1.780275),
                 gram=float(np.max(err)),gram_xy=[float(x[err.argmax()]),float(u[err.argmax()])])
        np.savez_compressed(out/f'early-motion-new-complete-material-field-{it}.npz',
                           **F,relative_gram_error=err,quadratic_values=values,quadratic_diagonal=coef)
        np.savez_compressed(out/f'early-motion-new-local-curvature-fields-{it}.npz',**near)
        summary.append(row)
        (out/'summary.json').write_text(json.dumps(dict(stages=summary,new_spatial_point_evaluations=source_count),allow_nan=False))
        print('REGISTERED_EARLY_SPINDLE',json.dumps(row,allow_nan=False),flush=True)
    return dict(stages=summary,new_spatial_point_evaluations=source_count,
                common_reference='47568014074 four accepted physical initial fields',
                complete_movie='47567509001 late fields, with physical polar protection in the early interval')

if __name__=='__main__':
    import sys,time
    cfg=json.loads(Path(sys.argv[1]).read_text())
    start=time.perf_counter()
    out=Path(sys.argv[3])
    record=run_audit(cfg,Path(sys.argv[2]),out)
    record['scientific_seconds']=time.perf_counter()-start
    (out/'summary.json').write_text(json.dumps(record,allow_nan=False))
    print('REGISTERED_EARLY_SPINDLE final',json.dumps(record,allow_nan=False),flush=True)
