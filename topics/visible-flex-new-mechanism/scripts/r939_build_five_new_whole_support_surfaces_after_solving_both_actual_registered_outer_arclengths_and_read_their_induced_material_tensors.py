"""Construct five new outer annuli after matching their actual opposite mirror lengths."""
import hashlib,json,sys,time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_close_the_actual_registered_outer_mirror_lengths_and_every_support_displacement_with_a_decreasing_tilt_between_two_admissible_normal_slope_envelopes as cut
import r939_move_all_five_restored_ordered_slope_worlds_and_both_outer_material_labels_against_their_moving_true_initial_tensor_and_actual_principal_bends as old

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    oldopt=cfg['bounded_slopes'];settings=cfg['turn'];clock=time.perf_counter();book={'rows':[]}
    def emit(tag,row):
        book['rows'].append(dict(kind=tag,**row));t=json.dumps(book,default=old.compare.old.convert,allow_nan=False)
        (out/'summary.tmp').write_text(t);(out/'summary.tmp').replace(out/'summary.json')
        print('PHYSICAL_MIRROR_MOMENTS',tag,json.dumps(row,default=old.compare.old.convert,allow_nan=False),flush=True)
    pairs=[];cloud=[]
    for i,inp in enumerate(cfg['hard_inputs']):
        with np.load(folder/inp['name']) as f:
            p=old.entry.broad.Pair(old.entry.broad.hard.NativeShoulder(f),i/4,dict(oldopt,cap=oldopt['cap_schedules'][5]))
            X,N,Y,M,_=old.entry.broad.hard_checks(p,f['hardX'],f['hardN']);pairs.append(p)
            cloud.append(SimpleNamespace(hardX=np.r_[X,Y],hardN=np.r_[N,M]))
    found=[]
    for k,op0 in enumerate(settings['controls']):
        op=dict(settings,**op0);f=[]
        try:
            for i,p in enumerate(pairs):
                v=cut.axis_window(p,op);f.append(v);emit('true_mirror_window',dict(control=k,time=i/4,**v[3]))
            tar,gap=cut.targets(f);angles=[];logs=[]
            for frame,d in zip(f,tar):
                a,b=cut.solve_axes(frame,d,op);angles.append(a);logs.append(b)
            # Prefer an overlap at both opposite pairs. Where an overlap exists minimize the strongest concentration.
            score=min(min(gap),.018)-.000035*np.max(angles)
            found.append((score,k,op,tar,angles,gap))
            emit('physical_closures',dict(control=k,interval_overlaps=gap,target=tar.tolist(),actual_roots=logs,score=score))
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:emit('control_domain',dict(control=k,error=str(e)))
    if not found:raise ArithmeticError('None of the new finite concentration families contains all support integrals')
    _,k,op,tar,angles,gaps=max(found,key=lambda v:v[0])
    emit('selected',dict(control=k,actual_length_targets=tar.tolist(),two_directed_overlap=gaps,concentrations=np.asarray(angles).tolist()))
    ws=[];fields=[]
    for i,(p,a) in enumerate(zip(pairs,angles)):
        w=cut.World(p,dict(oldopt,repair_modes=settings['repair_modes']))
        row=w.integrate(op,a)
        np.savez_compressed(out/f'physical-two-moment-controls-{i}.npz',envelopes=w.normal_controls,
             concentration_and_intercept=w.mix,radial_knots=w.raw_breaks,angular_knots=w.angular_knots,
             coeff=w.coeff,cap=oldopt['cap_schedules'][5],axis_target=tar[i],time=p.t)
        emit('all_angle_integrals',dict(time=p.t,**row))
        before=old.bend_rows(w,settings,False);ax0=old.compare.mirrors(w,11)
        history=w.repair(dict(oldopt,repair_steps=settings['repair_steps'],repair_z=settings['repair_z'],repair_angles=settings['repair_angles']))
        after=old.bend_rows(w,settings,False);ax=old.compare.mirrors(w,13)
        field=old.flow.Field(*oldopt['flow_size']);fields.append(field);ws.append(w)
        old.entry.save(out,i,w,field)
        emit('new_physical_world',dict(time=p.t,raw_geometry=before,geometry=after,
             raw_registered_mirrors=ax0,corrected_registered_mirrors=ax,position_target_error=[v['length']-d for v,d in zip(ax,tar[i])],
             actual_support_moves=history,area=old.compare.footprint(w,83,6)))
    samples=old.compare.old.layout(14,29,.53);ss,er=old.choose_charts(ws,fields,*samples)
    emit('coordinate_selection',dict(chart=type(ss[0]).__name__,gate=er))
    for j,layout in enumerate(settings['held']):
        x,u=old.compare.old.layout(*layout);base=None
        for i,(w,f,s) in enumerate(zip(ws,fields,ss)):
            z,ph=old.compare.angular_grid(w,*settings['held_geometry'][j]);F=old.direct.actual(w.support(z,ph),z,ph,w.p.r)
            row=dict(time=i/4,layout=j,geometry=old.bend_rows(w,dict(settings,bend_grid=settings['held_geometry'][j]),False),
                     cloud=old.compare.old.geometry_cloud(cloud[i],F),area=old.compare.footprint(w,103+j*24,6+j),
                     mirrors=old.compare.mirrors(w,13+2*j))
            try:
                V=old.bearing.material(s,f,x,u);base=V['g'] if i==0 else base
                if base is not None:row['relative_to_true_initial']=old.flow.measure(base,V['g'])
                np.savez_compressed(out/f'actual-two-moment-world-{j}-{i}.npz',x=x,u=u,X=V['X'],N=V['N'],I=V['g'],T=V['T'],K=V['K'],Z=V['Z'],phi=V['phi'])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['material_domain']=str(e)
            emit('held',row)
        ends=[out/f'actual-two-moment-world-{j}-{i}.npz' for i in (0,4)]
        if all(f.exists() for f in ends):
            gs=[old.compare.paths.load_graph(f,settings['r'],settings['neighbors']) for f in ends]
            for i in (0,1):emit('all_hard_chains',dict(layout=j,source=i,witnesses=old.compare.paths.compare(gs[i],gs[1-i],settings['r'])))
    emit('complete',dict(seconds=time.perf_counter()-clock,files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
