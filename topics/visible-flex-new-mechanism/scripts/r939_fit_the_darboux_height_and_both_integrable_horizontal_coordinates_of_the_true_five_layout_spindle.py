"""Fit a height to the initial Darboux equation and integrate its two horizontal differential components on the entire spindle movie."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.linalg import solve

import r939_exchange_the_finite_metric_bending_and_separated_chord_constraints_on_the_actual_pole_separated_spindle as space

lie, lib, des, tr = space.lie, space.lib, space.des, space.tr


def mul(matrix, scalars):
    return matrix.multiply(np.asarray(scalars)[:, None]).tocsr()


def matvec(A, x):
    return (A @ x[..., None])[..., 0]


def det2(x, y):
    return x[:, 0] * y[:, 1] - x[:, 1] * y[:, 0]


def square(packed):
    H = np.empty((len(packed), 2, 2))
    H[:, 0, 0], H[:, 0, 1], H[:, 1, 1] = packed.T
    H[:, 1, 0] = H[:, 0, 1]
    return H


class System:
    """Accumulate the actual sparse basis rows by frames, including original time weights."""
    def __init__(self, count, outputs):
        self.normal = np.zeros((count,count))
        self.rhs = np.zeros((count,outputs))
        self.rows = 0

    def add(self, matrix, target, clock, weight):
        M = mul(matrix, np.broadcast_to(weight, matrix.shape[0]))
        target = target.reshape(matrix.shape[0], -1) * np.broadcast_to(weight, matrix.shape[0])[:, None]
        spatial = (M.T @ M).toarray()
        r = M.T @ target
        self.normal += np.kron(np.outer(clock, clock), spatial)
        self.rhs += np.vstack([t*r for t in clock])
        self.rows += matrix.shape[0]

    def finish(self, damp, folder, name):
        diagonal = np.maximum(np.diag(self.normal), 1.)
        matrix = self.normal + np.diag(diagonal * damp**2)
        coeff = solve(matrix, self.rhs, assume_a='pos')
        np.savez_compressed(folder/(name+'.npz'), normal=self.normal, rhs=self.rhs, damping=damp,
                            rows=self.rows, coefficients=coeff, equation_residual=np.linalg.norm(matrix @ coeff-self.rhs))
        return coeff


def setup(z):
    Y = z['jets'][0]
    P = lib.cap.tangent(Y)
    z['whiten'] = des.whiten(Y)
    W = z['whiten']
    metric = tr(P) @ P
    z['initial_metric'] = metric
    z['initial_inverse'] = W @ tr(W)
    z['area'] = np.sqrt(np.linalg.det(metric))
    hess = Y[[3,4,5]].transpose(1,2,0)
    connection = z['initial_inverse'] @ tr(P) @ hess
    z['connection'] = connection
    normal = np.cross(P[:,:,0], P[:,:,1]) / z['area'][:, None]
    b = np.einsum('nij,ni->nj',hess,normal)
    z['gauss'] = (b[:,0]*b[:,2]-b[:,1]**2)/z['area']**2


def bundle(z):
    B = z['basis']
    connection = z['connection']
    return [B[j+3]-mul(B[1],connection[:,0,j])-mul(B[2],connection[:,1,j]) for j in range(3)]


def height_terms(z, jet):
    d = jet[[1,2]].T
    H = square(jet[[3,4,5]].T - np.einsum('ni,nik->nk',d,z['connection']))
    W = z['whiten']
    gradient = matvec(z['initial_inverse'], d)
    v2 = (gradient*d).sum(axis=1)
    hw = tr(W) @ H @ W
    defect = np.linalg.det(hw)-z['gauss']*(1-v2)
    return d, H, gradient, v2, hw, defect


def scalar_jet(z, coeff, it):
    values = lie.temporal(z['times'][it]) @ coeff.reshape(3,-1)
    return np.stack([B @ values for B in z['basis']])


def reference_height_fit(zs, n, cfg, out, stage):
    system = System(3*zs[0]['basis'][0].shape[1],1)
    metrics = []
    for zi in cfg['plane_training']:
        z = zs[zi]
        hessian_basis = bundle(z)
        W = z['whiten']
        B = z['basis']
        active = np.flatnonzero(abs(z['s'])<cfg['plane_extent'])
        for it in lie.select_times(z, cfg['plane_times']):
            time = lie.temporal(z['times'][it])
            Y = z['jets'][it]
            d,H,gradient,v2,hw,F = height_terms(z, Y @ n)
            cof = np.empty_like(hw)
            cof[:,0,0],cof[:,1,1] = hw[:,1,1],hw[:,0,0]
            cof[:,0,1] = cof[:,1,0] = -hw[:,1,0]
            coef = W @ cof @ tr(W)
            deriv = mul(hessian_basis[0],coef[:,0,0])+mul(hessian_basis[1],2*coef[:,0,1])+mul(hessian_basis[2],coef[:,1,1])
            grad_basis = mul(B[1],gradient[:,0])+mul(B[2],gradient[:,1])
            deriv += mul(grad_basis,2*z['gauss'])
            weight = .7/(.35+np.linalg.norm(hw,axis=(1,2))+.35*abs(z['gauss']))
            system.add(deriv[active],-F[active],time,weight[active])
            bad = active[v2[active]>.995]
            if len(bad):
                system.add(grad_basis[bad],-.5*np.maximum(0,v2[bad]-.995),time,2.5)
            for j,reg in enumerate((.38,.28,.28,.16,.12,.16)):
                system.add(B[j][active],np.zeros(len(active)),time,reg)
            metrics.append([zi,it,float(np.max(abs(F[active]))),float(np.mean(F[active]**2)**.5),
                            float(np.max(v2[active])),int(len(bad))])
    return system.finish(cfg['plane_damp'],out,'new-height-'+str(stage))[:,0], metrics


def ortho(axis):
    seed = np.eye(3)[np.argmin(abs(axis))]
    i = np.cross(axis,seed); i /= np.linalg.norm(i)
    return np.stack([i,np.cross(axis,i)],axis=1)


def phase_data(z, it, delta, axis, Bplane):
    Y = z['jets'][it]
    jet = Y @ axis + scalar_jet(z,delta,it)
    xy = Y @ Bplane
    d,H,gradient,v2,hw,F = height_terms(z,jet)
    k = np.sqrt(np.maximum(v2,1e-14))
    level = np.stack((-d[:,1],d[:,0]),axis=1)
    E2 = level/(z['area']*k)[:,None]
    P = np.stack([xy[1],xy[2]],axis=-1)
    direction = matvec(P,level)
    speed = np.maximum(np.linalg.norm(direction,axis=1),1e-9)
    U = direction/speed[:,None]
    T = np.stack([U[:,1],-U[:,0]],axis=1)
    dpsi = []
    for i,ix in enumerate(((3,4),(4,5))):
        hh = np.stack([xy[ix[0]],xy[ix[1]]],axis=-1)
        dlevel = np.stack([-jet[ix[1]],jet[ix[0]]],axis=1)
        du = matvec(hh,level)+matvec(P,dlevel)
        dpsi.append(det2(U,du)/speed)
    old_angle = np.stack(dpsi,axis=1)
    w = np.where(np.linalg.det(P)<0,-1.,1.) * np.sqrt(np.maximum(0,1-v2))
    target = matvec(H,E2) - (k*w)[:,None]*old_angle
    theta1 = d/k[:,None]
    theta2 = matvec(z['initial_metric'],E2)
    return dict(k=k,w=w,xy=xy,T=T,U=U,target=target,theta1=theta1,theta2=theta2,projected=P,
                valid=(k>.09)&(speed>.06)&(v2<1.01),scale=k*w,defect=F)


def horizontal_fit(zs,axis,delta,cfg,out,stage):
    Bplane=ortho(axis)
    size=3*zs[0]['basis'][0].shape[1]
    phase=System(size,1)
    reports=[]
    for zi in cfg['plane_training']:
        z=zs[zi];B=z['basis']
        for it in lie.select_times(z,cfg['plane_times']):
            D=phase_data(z,it,delta,axis,Bplane)
            ids=np.flatnonzero(D['valid']&(abs(z['s'])<cfg['plane_extent'])&(abs(D['w'])>.045))
            if not len(ids):continue
            ts=lie.temporal(z['times'][it])
            for j in range(2):
                phase.add(mul(B[j+1][ids],D['scale'][ids]),D['target'][ids,j],ts,1.)
            phase.add(B[0][ids],np.zeros(len(ids)),ts,.17)
            reports.append([zi,it,len(ids),float(np.sqrt(np.mean(D['target'][ids]**2)))])
    angle=phase.finish(cfg['plane_damp'],out,'new-phase-'+str(stage))[:,0]
    horizontal=System(size,2)
    for zi in cfg['plane_training']:
        z=zs[zi];B=z['basis']
        for it in lie.select_times(z,cfg['plane_times']):
            D=phase_data(z,it,delta,axis,Bplane);ts=lie.temporal(z['times'][it])
            ids=np.flatnonzero(D['valid']&(abs(z['s'])<cfg['plane_extent']))
            if not len(ids):continue
            a=np.clip(scalar_jet(z,angle,it)[0],-.45,.45)
            T=np.cos(a)[:,None]*D['T']+np.sin(a)[:,None]*D['U']
            U=-np.sin(a)[:,None]*D['T']+np.cos(a)[:,None]*D['U']
            target=D['w'][:,None,None]*T[:,:,None]*D['theta1'][:,None,:]+U[:,:,None]*D['theta2'][:,None,:]-D['projected']
            for j in range(2):
                horizontal.add(B[j+1][ids],target[ids,:,j],ts,1.)
            for j,weight in ((0,.14),(3,.15),(4,.12),(5,.15)):
                horizontal.add(B[j][ids],np.zeros((len(ids),2)),ts,weight)
    h=horizontal.finish(cfg['plane_damp'],out,'new-plane-'+str(stage))
    return delta[:,None]*axis[None,:]+h@Bplane.T,reports


def changed(z,c,scale):
    Y=z['jets'].copy()
    for it,t in enumerate(z['times']):
        coeff=np.einsum('t,tnk->nk',lie.temporal(t),c.reshape(3,-1,3))
        for j,B in enumerate(z['basis']):Y[it,j]+=scale*(B@coeff)
    if not np.array_equal(Y[0],z['jets'][0]):raise ArithmeticError('initial surface changed')
    if not np.array_equal(Y[:,:,abs(z['s'])>6.30211],z['jets'][:,:,abs(z['s'])>6.30211]):
        raise ArithmeticError('a hard disk changed')
    return {**z,'jets':Y}


def short(z):return {k:z[k] for k in ('e','k','ball','k0')}


def run(cfg,out):
    worlds=[des.arrays(cfg['physical_file_template'].format(i=i)) for i in range(5)]
    for z in worlds:
        z['basis']=lie.basis(z,cfg)
        setup(z)
    rep=dict(parent=cfg['darboux_parent'],initial=cfg['restored_accepted_statistics'],stages=[])
    def save():(out/'summary.json').write_text(json.dumps(rep,indent=2,default=lambda value:value.item())+'\n')
    save()
    for i,axis in enumerate(cfg['plane_directions']):
        axis=np.asarray(axis,dtype=float);axis/=np.linalg.norm(axis)
        if i==0 and cfg.get('resume_stage_zero'):
            old_path=Path(cfg['resume_stage_zero'])
            restored={}
            for name in ('new-height','new-phase','new-plane'):
                path=old_path/(name+'-0.npz')
                with np.load(path) as archive:
                    restored[name]=archive['coefficients'].copy()
                (out/path.name).write_bytes(path.read_bytes())
            height=cfg['plane_height_fraction']*restored['new-height'][:,0]
            coeff=height[:,None]*axis[None,:]+restored['new-plane']@ortho(axis).T
            hd,ph=[],[]
        else:
            height,hd=reference_height_fit(worlds,axis,cfg,out,i)
            coeff,ph=horizontal_fit(worlds,axis,cfg['plane_height_fraction']*height,cfg,out,i)
        item=dict(axis=axis.tolist(),height=hd,phase=ph,trials=[])
        rep['stages'].append(item);save()
        old=rep['initial'] if i==0 else [short(v) for v in space.aggregate(worlds,cfg)]
        def objective(v):return max(d['e']+.22*d['k']+2.3*d['ball'] for d in v)
        best=objective(old);winner=None
        for a in cfg['plane_scales']:
            trial=[changed(z,coeff,a) for z in worlds]
            st=[short(v) for v in space.aggregate(trial,cfg)]
            item['trials'].append(dict(scale=a,statistics=st));save()
            if max(v['e'] for v in st)<=max(v['e'] for v in old)+.00005 and objective(st)<best-1.e-6:
                best=objective(st);winner=a
        item['accepted']=winner
        if winner is not None:worlds=[changed(z,coeff,winner) for z in worlds]
        np.savez_compressed(out/f'three-cartesian-coefficients-{i}.npz',coeff=coeff,scale=0 if winner is None else winner)
        save();print('SIGNED_SPINDLE_HEIGHT_AND_PLANE',json.dumps(dict(stage=i,axis=item['axis'],accepted=winner,
            phase_rows=sum(x[2] for x in ph),restored_linear_systems=3 if i==0 and cfg.get('resume_stage_zero') else 0,peak_initial_Darboux=max((x[2] for x in hd), default=None),
            ranges=[(v['scale'],max(row['e'] for row in v['statistics'])) for v in item['trials']])),flush=True)
    rep['final']=[short(v) for v in space.aggregate(worlds,cfg)]
    for i,z in enumerate(worlds):np.savez_compressed(out/f'darboux-spindle-{i}.npz',**{k:z[k] for k in ('jets','s','u','times','poles','pole_normals','G')})
    save();print('SIGNED_SPINDLE_FINAL',json.dumps(rep['final']),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
