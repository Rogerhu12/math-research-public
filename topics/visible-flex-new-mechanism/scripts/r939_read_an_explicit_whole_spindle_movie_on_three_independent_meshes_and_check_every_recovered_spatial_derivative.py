"""Build and save the functions before inspecting proposed interpolants and a separately sampled full sphere."""
import json,sys
from pathlib import Path
import numpy as np
import r939_rebuild_a_single_twice_differentiable_spindle_movie_from_radial_acceleration_primitives_and_two_analytic_polar_caps as whole
import r939_refine_all_registered_spindle_spheres_against_their_frozen_midpoint_with_finite_strain_cones_and_opposite_rolling_balls as prev


def mesh(X,times,s,u):
    J=[];P=[];N=[]
    for t in times:
        j=X.read(float(t),s,u);p,n=X.pole_data(float(t))
        J.append(j.reshape(6,-1,3));P.append(p);N.append(n)
    return dict(world=np.stack(J),poles=np.stack(P),pole_normals=np.stack(N),times=np.asarray(times),
                s=np.repeat(s,len(u)),u=np.tile(u,len(s)))


def read(X,times,s,u,cfg,prior=None):
    z=mesh(X,times,s,u)
    b=prev.field.Block(z,cfg,1)
    r=cfg['target_reach']
    q=b.evaluate((b.j,b.p,b.n),.5)
    q['opposed_defect']=prev.all_gaps((b.j,b.p,b.n),r)
    q['x0_x1_distance_half_change']=float(abs(np.linalg.norm(b.p[0,1]-b.p[0,0])-np.linalg.norm(b.p[-1,1]-b.p[-1,0]))/2)
    q['native_cap_actual_error']=0.
    cap_mask=(X.pole-abs(b.s))/X.S<.61
    if cap_mask.any():
        ph=(X.pole-abs(b.s[cap_mask]))/X.S
        from_metric=prev.mod.metrics(b.j[:,:,cap_mask])
        radii=X.S*np.sin(ph)
        q['native_cap_actual_error']=float(max(np.max(abs(from_metric[...,0,0]-1)),
              np.max(abs(from_metric[...,0,1])/radii),np.max(abs(from_metric[...,1,1]/radii**2-1))))
    if prior is not None:
        err=np.linalg.norm(b.j-prior,axis=-1)
        q['archived_six_max']=[float(v) for v in err.max(axis=(0,2))]
    q['frame_metric_peaks']=[prev.mod.read(j[None],b.reference(.5))[0]['max'] for j in b.j]
    z['reference']=b.reference(.5);z['reference_time']=.5
    return q,z


def dump(out,rec):
    (out/'summary.json').write_text(json.dumps(rec,indent=2,default=lambda x:x.item())+'\n')


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    prev.mod.native.fit.f.wide.setup(.048)
    src=[np.load(Path('input')/f'final-six-{i}.npz') for i in range(3)]
    report=dict(parent=cfg['source_run'],final=[],comparisons=[],induced_reference_time=.5)
    dump(out,report)
    s,u,J=whole.tensor_grid(src[1]);t=src[1]['times']
    S=whole.cap.b.A/whole.cap.b.el.CAP_RAD;pole=whole.cap.b.POLE
    polar=[]
    for side in [-1,1]:
        model=whole.Polar(s,u,J,t,src[1]['poles'],src[1]['pole_normals'],side,S,pole)
        polar.append(model)
        report.setdefault('cap_recovery',[]).append(dict(guard=model.guard,
                                       worst=max(a['max_weighted_cap_residual'] for a in model.records),
                                       frames=model.records))
        dump(out,report);print('CONTINUOUS_CAP',side,json.dumps(report['cap_recovery'][-1]['guard']),report['cap_recovery'][-1]['worst'],flush=True)
    candidates=[]
    for i,plan in enumerate(cfg['interpolants']):
        X=whole.Movie(src[1],plan['macro_width'],plan['modes'],polar=polar)
        path=out/f'movie-{i}.npz';X.save(path);X=whole.Movie.load(path)
        reads=[]
        for j,z in enumerate(src[:2]):
            ss,uu=np.unique(z['s']),np.unique(z['u'])
            ti=np.unique(np.linspace(0,len(z['times'])-1,5).round().astype(int))
            q,_=read(X,z['times'][ti],ss,uu,cfg,z['world'][ti])
            reads.append(q)
        score=prev.old.prior.score(reads)+8*max(0.,*(a['opposed_defect'] for a in reads))
        report['comparisons'].append(dict(plan=plan,score=score,reads=reads))
        dump(out,report)
        print('CONTINUOUS_TRIAL',i,json.dumps([score,[[q['metric']['max'],q['geometry']['k'],q['opposed_defect'],q['archived_six_max']] for q in reads]]),flush=True)
        candidates.append(score)
    idx=int(np.argmin(candidates))
    report['selected']=idx;X=whole.Movie.load(out/f'movie-{idx}.npz')
    report['radial_moments']=X.body.moments
    for i,z in enumerate(src):
        s,u=np.unique(z['s']),np.unique(z['u'])
        q,data=read(X,z['times'],s,u,cfg,z['world'])
        np.savez_compressed(out/f'final-six-{i}.npz',**data)
        report['final'].append(q);dump(out,report)
        print('CONTINUOUS_GRID',i,json.dumps(q),flush=True)
    ps=cfg['offgrid']
    s=np.linspace(-X.pole+.035*X.S,X.pole-.035*X.S,ps['radial'])
    mids=(X.body.s[1:]+X.body.s[:-1])/2
    s=np.unique(np.r_[s,mids,X.body.macro]);u=(np.arange(ps['angular'])+.319)*whole.TAU/ps['angular']
    t=np.linspace(0,1,ps['times'])
    q,data=read(X,t,s,u,cfg)
    np.savez_compressed(out/'offgrid.npz',**data)
    report['offgrid']=q;dump(out,report)
    print('CONTINUOUS_OFFGRID',json.dumps(q),flush=True)


if __name__=='__main__':main()
