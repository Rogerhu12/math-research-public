"""Exchange finite tangent bands with the actual physical middle surface as the deformed metric anchor."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r939_assemble_the_joint_finite_metric_bands_for_a_true_middle_deformation_and_two_actual_endpoint_spindle_fields as joint
import r939_exchange_the_closed_ring_and_center_displacements_on_fourteen_spindle_layouts_and_a_new_independent_world as closed

md,bd,ray=joint.md,closed.bd,closed.ray
tr=joint.tr


def regularity(nr,na,cfg):
    rows=[];cols=[];values=[];limits=[]
    def row(terms,limit):
        i=len(limits)
        for a,b,val in terms:
            if 0<=a<nr:
                rows.append(i);cols.append(a*na+b%na);values.append(val)
        limits.append(limit)
    for i in range(-1,nr+1):
        for j in range(na):
            row([(i-1,j,1),(i,j,-2),(i+1,j,1)],cfg['radial_second_difference'])
            if 0<=i<nr:
                row([(i,j-1,1),(i,j,-2),(i,j+1,1)],cfg['angular_second_difference'])
                row([(i,j,1),(i+1,j,-1),(i,j+1,-1),(i+1,j+1,1)],cfg['mixed_difference'])
    B=sparse.coo_matrix((values,(rows,cols)),shape=(len(limits),nr*na)).tocsr()
    A=sparse.kron(sparse.eye(9),B,format='csr')
    return sparse.vstack((A,-A),format='csr'),np.tile(limits,18)


def scan(groups,x,r,balls=False):
    rows=[]
    for g in groups:
        frames=[f.read(x,r,balls) for f in g]
        e=max(frames,key=lambda f:f['e'])
        k=max(frames,key=lambda f:f['k'])
        ds=[f['ball'] for f in frames if f['ball'] is not None]
        rows.append(dict(e=e['e'],signed_e=e['signed_e'],point=e['point'],k=k['k'],k_point=k['k_point'],
                         ball=max(ds) if ds else None))
    return rows


def solve(frames,cfg,report,out,save):
    q=frames[0].dim
    eps=report['band']
    box=np.repeat(np.repeat(np.asarray(cfg['component_limits']),3),q)
    bounds=list(zip(-box,box))+[(-.10,.3)]
    D,h=regularity(q//cfg['deform_angles'],cfg['deform_angles'],cfg)
    A=[sparse.hstack((D,sparse.csr_matrix((D.shape[0],1))),format='csr')]
    b=[h]
    for f in frames:
        rr,bounds_k=f.geometry(cfg['radius'],cfg)
        for r,w in zip(rr,bounds_k):
            A.append(sparse.hstack((r,sparse.csr_matrix((len(w),1))),format='csr'))
            b.append(w)
    x=np.zeros(9*q)
    for j in range(cfg['moving_cycles']):
        for f in frames:
            if f.t==.5:continue
            rows,offs=f.bands(x,eps,cfg['moving_rays'])
            for r,v in zip(rows,offs):
                A.append(sparse.hstack((r,-np.ones((len(v),1))),format='csr'))
                b.append(v)
        M=sparse.vstack(A,format='csr');rhs=np.concatenate(b)
        # Store every model before solving so the geometry data can be resumed unchanged.
        sparse.save_npz(out/f'moving-schur-matrix-{j}.npz', M)
        np.savez_compressed(out/f'moving-schur-data-{j}.npz',rhs=rhs,component_box=box,band=eps)
        lp=linprog(np.r_[np.zeros(len(x)),1.],A_ub=M,b_ub=rhs,bounds=bounds,method='highs',
                   options={'time_limit':cfg['model_seconds']})
        row=dict(cycle=j,status=int(lp.status),rows=int(M.shape[0]),columns=int(M.shape[1]),nonzero=int(M.nnz),
                 solver=lp.message)
        if lp.success:
            candidate=lp.x[:-1]
            row.update(slack=float(lp.x[-1]),max_step=float(np.max(abs(candidate-x))),
                 max_each=np.max(abs(candidate.reshape(3,-1)),axis=1).tolist())
            x=candidate
            np.savez_compressed(out/f'moving-schur-solution-{j}.npz',x=x,slack=lp.x[-1])
        report['models'].append(row);save()
        print('MOVING_TRUE_MIDDLE_FINITE_MODEL',json.dumps(row),flush=True)
        if not lp.success or row['max_step']<1e-7:
            break


def run(cfg,out):
    report=dict(source=cfg['source_run'],models=[],selected=None,restored=[],trials=[])
    def save():
        (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save()
    world=closed.rings.SavedWorld(cfg)
    with np.load('rings/closed-latitudes-and-centers.npz') as z:
        ring_model=(z['times'],z['knots'],z['coeff'])
    with np.load('rings/accepted-latitude-and-center-update.npz') as z:ring_x=z['x']
    parent=json.loads(Path('rings/summary.json').read_text())
    ca=cfg['deform_angles'];kn=joint.knots(cfg)
    def full_frames(z):
        B=joint.material_basis(z['s'],z['u'],kn,ca,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
        return [joint.Frame(world.world.model,cfg,t,z['s'],z['u'],y,m,j,g,p,n,B)
                for t,y,m,j,g,p,n in zip(z['times'],z['physical_world'],z['mapped_material'],
                         z['label_jac'],z['fixed_anchor_at_mapped_point'],z['poles'],z['pole_normals'])]
    groups=[];files=[]
    archive_paths=sorted(Path('rings').glob('closed-ring-spindle-*.npz'),key=lambda x:int(x.stem.split('-')[-1]))
    if len(archive_paths) not in (14,15):
        raise ValueError('incomplete physical input archive')
    for ix,path in enumerate(archive_paths):
        z=ray.patch.portable.arrays(path);g=full_frames(z)
        report['restored'].append(dict(i=ix,times=len(g),material_points=len(z['s']),
                    raw_anchor_error=max(f.anchor_res for f in g)))
        files.append(z);groups.append(g);save()
    whole=len(groups)
    for tag in ('known','south','north'):
        z=ray.patch.portable.arrays(f'rings/closed-ring-sector-{tag}.npz');group=[]
        for t in np.unique(z['t']):
            idx=np.flatnonzero(z['t']==t);s=z['s'][idx];u=z['u'][idx];y=z['physical_world'][:,idx]
            a,_=world.world.base.movie.base.chart(t,s,u)
            J=a[1:3].transpose(1,2,0);iv=np.linalg.inv(J)
            G=tr(iv)@z['fixed_metric'][idx]@iv
            B=joint.material_basis(s,u,kn,ca,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
            group.append(joint.Frame(world.world.model,cfg,t,s,u,y,a[0],J,G,None,None,B))
        groups.append(group)
    frames=[f for g in groups for f in g];q=9*frames[0].dim;zero=np.zeros(q)
    report['before']=parent['after'][:14]+([parent['new_after']] if whole==15 else [])+parent['after'][14:]
    largest=max(f['e'] for f in report['before']);report['band']=largest-cfg['requested_band_decrease'];save()
    solve(frames,cfg,report,out,save)
    selected=zero.copy()
    for model in reversed(report['models']):
        if model['status']!=0:continue
        with np.load(out/f"moving-schur-solution-{model['cycle']}.npz") as z:c=z['x']
        for a in cfg['moving_scales']:
            x=a*c
            rec=scan(groups,x,cfg['radius'])
            e=max(r['e'] for r in rec);k=max(r['k'] for r in rec)
            trial=dict(cycle=model['cycle'],scale=a,e=e,k=k);report['trials'].append(trial);save()
            if e>=largest-1e-7 or k>cfg['verify_k']:continue
            gap=max(float(md.core.prev.prev.pair_gap(f.moved(x,range(6)),f.p,f.n,cfg['radius']))
                    for f in frames if f.p is not None)
            trial['ball']=gap;save()
            if gap<=0:
                selected=x;report['selected']=trial;break
        if np.any(selected):break
    np.savez_compressed(out/'three-actual-time-section-controls.npz',controls=selected,knots=kn,angular=ca)
    report['after']=scan(groups,selected,cfg['radius'],True);save()
    print('JOINTLY_INDUCED_TRUE_MIDDLE_WORLDS',json.dumps({k:report[k] for k in ('before','after','trials')}),flush=True)
    def update(z,frames):
        z['physical_world']=np.stack([f.moved(selected,range(6)) for f in frames])
        # Save the new common-coordinate induced tensor, not its source pullback.
        p=[f.tangents(selected)[1]@np.linalg.inv(f.J) for f in frames]
        z['fixed_anchor_at_mapped_point']=np.stack([tr(v)@v for v in p])
    for i,(z,frames0) in enumerate(zip(files,groups)):
        update(z,frames0)
        np.savez_compressed(out/f'three-section-middle-spindle-{i}.npz',**z)
    for tag,g in zip(('known','south','north'),groups[whole:]):
        Q=[f.tangents(selected)[1] for f in g]
        np.savez_compressed(out/f'three-section-middle-sector-{tag}.npz',
                t=np.concatenate([np.full(len(f.s),f.t) for f in g]),s=np.concatenate([f.s for f in g]),
                u=np.concatenate([f.u for f in g]),mapped_material=np.concatenate([f.M for f in g]),
                label_jac=np.concatenate([f.J for f in g]),physical_world=np.concatenate([f.moved(selected,range(6)) for f in g],axis=1),
                fixed_metric=np.concatenate([tr(v)@v for v in Q]))
    from flint import arb,ctx
    ctx.prec=150
    c=selected.reshape(3,3,-1)
    h=(3*max(arb(float(v))**2 for v in c[0].flat)).sqrt()
    reachable=arb(float(cfg['initial_mask_stop']))+h
    if not reachable<arb('3.570956612'):
        raise ArithmeticError('diameter-safe initial field exceeded its support margin')
    report['endpoint']=dict(initial_change_bound=str(h),maximum_changed_destination_radius=str(reachable),
        D0=parent['endpoint']['D0'],D1_from_immutable_caps='8.04042075',registered='2.2889031645006488')
    if np.any(selected):
        z=bd.independent(world.world,cfg)
        H=tr(z['label_jac'])@z['fixed_anchor_at_mapped_point']@z['label_jac']
        for it,t in enumerate(z['times']):
            y=world.from_meridian(t,z['s'],z['u'],z['physical_world'][it],H[it])
            f=closed.Frame(t,z['s'],z['u'],y,H[it],None,None,ring_model,cfg)
            z['physical_world'][it]=f.change(ring_x)
        g=full_frames(z)
        report['new_before']=scan([g],zero,cfg['radius'],True)[0]
        report['new_after']=scan([g],selected,cfg['radius'],True)[0]
        update(z,g);np.savez_compressed(out/f'three-section-middle-spindle-{whole}.npz',**z)
    save();print('INDEPENDENT_JOINT_TRUE_ANCHOR',json.dumps({k:report[k] for k in ('endpoint','new_before','new_after') if k in report}),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
