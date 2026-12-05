"""Continue the complete common-material sphere by real cap rolls and three-dimensional deformations."""
import json
import sys
from pathlib import Path
import numpy as np
import r939_repair_ordered_ball_contacts_by_independent_finite_polar_rotations_and_all_three_cartesian_bridge_displacements as pose
import r939_transfer_a_dyadic_three_dimensional_diameter_and_two_marked_endpoint_bounds_from_an_anchored_polar_triangle_net as anchor
import r939_restore_all_four_physical_tangent_layers_and_bound_the_rigid_registration_of_their_actual_endpoint_marks as saved
import r939_certify_the_two_orthogonal_marked_endpoint_fits_on_the_archived_spindle_sphere_vertex_clouds as mark


def objective(rows):
    return max(x['g']['max']+2*max(0.,x['geometry']['k']-1.36)+3.3*max(0.,*x['geometry']['ball']) for x in rows)


def markers(j,pp):
    x=np.vstack([j[0,0],pp[0]]);y=np.vstack([j[-1,0],pp[-1]])
    m=saved.registration(x,y)
    return dict(rational=mark.certify(x,y,m),finite=m)


def summary_file(out,result,layers):
    (out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda x:x.item())+'\n')
    np.savez_compressed(out/'recover.npz',**{f'layer_{i}':c for i,c in enumerate(layers)})


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    ar=Path('axial')
    source=json.loads((ar/'summary.json').read_text())
    paths=['final-six-0.npz','final-six-1.npz','independent-final-six.npz']
    init=json.loads((Path(__file__).parents[1]/cfg['original_configuration']).read_text())
    mov=saved.mod.native.NativeMovie('previous',init)
    dirs=[];z=[np.load(ar/f) for f in paths]
    for i in (0,1):
        dirs.append(np.load(ar/f'restored-six-{i}.npz')['pole_normals'])
    dirs.append(np.stack([mov.poles(t)[1] for t in z[2]['times']]))
    result=dict(source_anchor=[],directions=[],final=[],scope='new finite Cartesian layers; exact dyadic marked windows conditional on a true thick sphere with the retained hard polar disk')
    layers=[];summary_file(out,result,layers)
    for i,dat in enumerate(z):
        arr=dat['world'];pp=dat['poles'];bound=source['held'][i]['markers']['rational']['lower']
        receipt=anchor.transfer(arr[0,0],arr[-1,0],dat['s'],dat['u'],pp[[0,-1]],bound)
        result['source_anchor'].append(receipt);summary_file(out,result,layers)
        print('POSE_ANCHOR',i,json.dumps(receipt),flush=True)
        del arr
    blocks=[pose.Block(z[i],dirs[i],mov.S,saved.mod.native.b.POLE,cfg['radial_pieces'],cfg['angular_degree'],cfg['train_time_skip']) for i in [0,1]]
    for stage,targets in enumerate(cfg['targets']):
        gs=[b.rows(cfg['target_reach'],cfg['cuts']) for b in blocks]
        rows=np.vstack([g[0] for g in gs]);base=np.concatenate([g[1] for g in gs]);kind=np.concatenate([g[2] for g in gs])
        m=blocks[0].model.m;trust=np.tile(np.r_[np.full(6,cfg['rotation_box']),np.full(m-6,cfg['bridge_box'])],3)
        c,receipt=pose.direction(rows,base,kind,trust,targets,None);c=c.reshape(3,m)
        initial=[b.read(b.j,b.n) for b in blocks]
        best=objective(initial);step=None
        trial=[]
        for h in cfg['amplitudes']:
            r=[];trial_fields=[]
            for b in blocks:
                v,nn=b.changed(h*c);r.append(b.read(v,nn));trial_fields.append((v,nn))
            score=objective(r);trial.append(dict(h=h,score=score,rows=r))
            if score<best-1e-7 and all(x['g']['max']<cfg['metric_limit'] and x['geometry']['k']<cfg['bend_limit'] for x in r):
                step=(h,trial_fields);best=score
        rr=dict(program=receipt,active=[g[3] for g in gs],initial=initial,trials=trial,chosen=None if step is None else step[0])
        result['directions'].append(rr)
        if step is not None:
            layers.append(step[0]*c)
            for b,(J,N) in zip(blocks,step[1]):b.j=J;b.n=N
        summary_file(out,result,layers)
        peaks=[max((q for time in g[3] for q in time),key=lambda q:q['gap']) for g in gs]
        print('POSE_STEP',stage,json.dumps([receipt,rr['chosen'],peaks,[(a['h'],[round(max(d['g']['max'] for d in a['rows']),7),round(max(max(d['geometry']['ball']) for d in a['rows']),7),round(max(d['geometry']['k'] for d in a['rows']),7)]) for a in trial]]),flush=True)
        if step is None and stage+1<len(cfg['targets']) and targets==cfg['targets'][stage+1]:break
    del blocks
    for i,dat in enumerate(z):
        b=pose.Block(dat,dirs[i],mov.S,saved.mod.native.b.POLE,cfg['radial_pieces'],cfg['angular_degree'],1)
        for c in layers:b.j,b.n=b.changed(c)
        r=b.read(b.j,b.n);m=markers(b.j,b.p)
        d=anchor.transfer(b.j[0,0],b.j[-1,0],b.s,b.u,b.p[[0,-1]],m['rational']['lower'])
        result['final'].append(dict(**r,diameter_anchor=d,markers=m))
        np.savez_compressed(out/f'final-six-{i}.npz',world=b.j,poles=b.p,pole_normals=b.n,s=b.s,u=b.u,times=b.ts,one_reference=b.g)
        summary_file(out,result,layers)
        print('POSE_FINAL',i,json.dumps([r,d,m['rational']['lower'],m['finite']['upper']]),flush=True)
        del b


if __name__=='__main__':main()
