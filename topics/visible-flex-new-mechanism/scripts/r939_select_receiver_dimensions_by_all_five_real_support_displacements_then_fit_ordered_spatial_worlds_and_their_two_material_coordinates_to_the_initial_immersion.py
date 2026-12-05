"""Select a different complete polar family from its reachable hard supports and recover the actual two-coordinate metrics."""
from pathlib import Path
from types import SimpleNamespace
import hashlib,json,sys,time
import numpy as np
import r939_repair_horizontal_convexity_and_upper_rolling_center_turns_on_the_actual_integrated_slope_surface_with_clamped_global_spatial_controls as spatial
import r939_compare_five_enlarged_spindle_receivers_on_true_outer_height_and_bearing_and_jointly_move_the_spatial_and_material_tensors as previous
sl=spatial.slope;broad=sl.broad
compare=previous.compare;bearing=previous.bearing;flow=bearing.flow
PER=2*np.pi

def save(out,i,w,f):
    np.savez_compressed(out/f'bounded-slope-complete-frame-{i}.npz',normal_controls=w.normal_controls,mix=w.mix,angular_knots=w.angular_knots,
                        radial_breaks=w.raw_breaks,coeff=w.coeff,repair_knots=w.rk,repair_modes=w.ac,repair=w.delta,extra=w.extra,
                        material=f.c,cap=np.r_[w.p.raw.S,w.p.raw.alpha,w.p.raw.right.h,w.p.raw.right.H],smoothing=w.smooth,
                        capture=[w.width,w.p.lo,w.p.hi],stops=w.stops)

def geometric_cost(g,w,opt):
    return (15*max(0.,.003-g['rho'])+5*max(0.,g['turn']-1.38)+3*max(0.,g['curvature']-2.78)
           +11*max(0.,g['D']/2-((1-w.p.t)*opt['size0']+w.p.t*opt['size1'])))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());raw=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['bounded_slopes'];book=dict(rows=[],status='running');clock=time.perf_counter_ns()
    def emit(kind,row):
        book['rows'].append(dict(kind=kind,**row))
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(book,default=compare.old.convert,allow_nan=False));tmp.replace(out/'summary.json')
        print('BOUNDED_CENTER_SLOPES',kind,json.dumps(row,default=compare.old.convert,allow_nan=False),flush=True)
    shoulders=[];hard=[]
    for k in cfg['hard_inputs']:
        with np.load(raw/k['name']) as f:shoulders.append(broad.hard.NativeShoulder(f));hard.append((f['hardX'],f['hardN']))
    # A candidate must close its actual registered support displacement at every tested direction of every frame.
    tested=[];u=np.linspace(0,np.pi/2,opt['screen_angles'])
    for j,cap in enumerate(opt['cap_schedules']):
        pairs=[];stats=[]
        for i,sh in enumerate(shoulders):
            try:
                p=broad.Pair(sh,i/4,dict(opt,cap=cap));pairs.append(p)
                _,v=sl.solve(p,u,opt['slope_degree'],opt['positive'],opt['negative'],opt['vertical_limit'],opt['slope_temperature'],15,4)
                v['true_displacements']=[broad.axis_range(p,a,p.r) for a in (0,np.pi/2)]
                stats.append(v)
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                stats.append(dict(error=str(e)));break
        room=min(float(v.get('minimum_displacement_room',-50)) for v in stats) if len(stats)==5 else -100.
        score=cap[0]*np.sin(cap[1])+.7*min(.16,room)-8*max(0.,.016-room)
        emit('hard_schedule',dict(index=j,cap=cap,room=room,score=score,frames=stats))
        if room>0:tested.append((score,j,pairs))
    if not tested:raise ArithmeticError('No complete candidate passed all five directional closure screens')
    chosen=None
    for score,j,pairs in sorted(tested,reverse=True)[:opt['complete_schedules']]:
        worlds=[];summary=[];clouds=[]
        for i,p in enumerate(pairs):
            try:
                w=spatial.Corrected(p,opt);a=w.fit(opt)
                if w.coeff is None:raise ArithmeticError('Refined directional closure failed at '+str(a))
                rawg=compare.geometry(w,opt['coarse'])
                hist=w.repair(opt)
                X,N,Y,M,test=broad.hard_checks(p,*hard[i]);cloud=SimpleNamespace(hardX=np.r_[X,Y],hardN=np.r_[N,M]);clouds.append(cloud)
                g=compare.geometry(w,opt['coarse'],cloud)
                ax=compare.mirrors(w,6);ar=compare.footprint(w,49,4)
                summary.append(dict(time=i/4,slope=a,initial_geometry=rawg,physical_sweeps=hist,geometry=g,hard=test,
                                    meridians=ax,physical_area=ar))
                worlds.append(w)
                np.savez_compressed(out/f'schedule-{j}-frame-{i}-complete-center.npz',coeff=w.coeff,normal=w.normal_controls,angular_knots=w.angular_knots,
                        radial_breaks=w.raw_breaks,cap=opt['cap_schedules'][j],delta=w.delta,extra=w.extra,mid=w.z,width=w.width,stops=w.stops)
                emit('restored_world',dict(schedule=j,**summary[-1]))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                emit('rejected_world',dict(schedule=j,time=i/4,reason=str(e)));break
        if len(worlds)!=5:continue
        v=sum(geometric_cost(a['geometry'],w,opt) for a,w in zip(summary,worlds))
        for src,tar in ((summary[0],summary[-1]),(summary[-1],summary[0])):
            v+=5*sum(max(0.,(tar['meridians'][1-k]['chord']+tar['meridians'][1-k]['charge'])/src['meridians'][k]['length']-1) for k in (0,1))
        if chosen is None or v<chosen[0]:chosen=v,j,worlds,clouds
    if chosen is None:raise ArithmeticError('No complete physical profile survived the fine input checks')
    _,j,ws,clouds=chosen
    emit('selected',dict(schedule=j,cap=opt['cap_schedules'][j],merit=chosen[0]))
    fields=[flow.Field(*opt['flow_size']) for w in ws]
    sur=[]
    for i,w in enumerate(ws):
        save(out,i,w,fields[i])
        try:a=bearing.Outer(w)
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
            a=None;emit('outer_inverse_failure',dict(time=i/4,reason=str(e)))
        sur.append(a)
    x,u=compare.old.layout(*opt['work'])
    base=None
    if sur[0] is not None:
        try:base=bearing.material(sur[0],fields[0],x,u)['g']
        except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:emit('reference_inverse_failure',dict(reason=str(e)))
    if base is not None:
        for i in range(1,5):
            w=ws[i];s=sur[i];f=fields[i]
            if s is None:continue
            try:
                before_fd=w.extra.copy()
                try:fd=previous.verify(s,f)
                finally:w.extra=before_fd
                emit('physical_fd',dict(time=i/4,**fd))
                for iteration in range(opt['steps']):
                    V=bearing.material(s,f,x,u);mu=flow.measure(base,V['g']);geo=compare.geometry(w,opt['guard'])
                    dl,ds,row=bearing.increment(s,f,base,x,u,opt['flow'])
                    old=f.c.copy();ex=w.extra.copy();scale=min(1,.025/max(1e-12,np.max(abs(ds))))
                    dl*=scale;ds*=scale; trials=[];choice=(previous.merit(mu),0.)
                    for rate in opt['rates']:
                        f.c=old+rate*dl;w.extra=ex+rate*ds
                        if f.norm_bound()>=opt['flow']['jacobian_limit']:
                            trials.append(dict(rate=rate,material_bound=f.norm_bound()));continue
                        try:
                            g=compare.geometry(w,opt['guard']);v=flow.measure(base,bearing.material(s,f,x,u)['g'])
                            good=(geometric_cost(g,w,opt)<=geometric_cost(geo,w,opt)+.002 and previous.merit(v)<choice[0]-1e-7)
                            trials.append(dict(rate=rate,geometry=g,actual_metric=v,improved=good))
                            if good:choice=previous.merit(v),rate
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:trials.append(dict(rate=rate,error=str(e)))
                    f.c=old+choice[1]*dl;w.extra=ex+choice[1]*ds
                    emit('joint_step',dict(time=i/4,iteration=iteration,before=mu,proposal=row,trials=trials,rate=choice[1]))
                    if not choice[1]:break
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:emit('joint_failure',dict(time=i/4,error=str(e)))
    for i,w in enumerate(ws):save(out,i,w,fields[i])
    for k,layout in enumerate(opt['held']):
        x,u=compare.old.layout(*layout);G0=None;GC=None;names=[]
        for i,(w,f,s) in enumerate(zip(ws,fields,sur)):
            row=dict(time=i/4,layout=k,geometry=compare.geometry(w,opt['held_geometry'][k],clouds[i]),
                     area=compare.footprint(w,*opt['area_held'][k]),meridians=compare.mirrors(w,8+2*k),material_bound=f.norm_bound())
            try:
                F=compare.physical(w,x,u,[]);GC=F['g'] if i==0 else GC
                if GC is not None:row['center_material']=flow.measure(GC,F['g'])
                np.savez_compressed(out/f'center-material-{k}-{i}.npz',x=x,u=u,X=F['X'],N=F['N'],I=F['g'],T=F['material_frame'])
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['center_error']=str(e)
            name=None
            if s is not None:
                try:
                    G=bearing.material(s,f,x,u);G0=G['g'] if i==0 else G0
                    if G0 is not None:row['outer_material']=flow.measure(G0,G['g'])
                    name=f'outer-material-{k}-{i}.npz'
                    np.savez_compressed(out/name,x=x,u=u,X=G['X'],N=G['N'],I=G['g'],T=G['T'],K=G['K'],Z=G['Z'],phi=G['phi'])
                    row['outer_hard_six']=previous.cap_boundary(s,f);row['inverse_error']=s.maxerr
                except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['outer_error']=str(e)
            names.append(name);emit('held',row)
        if names[0] and names[-1]:
            gs=[compare.paths.load_graph(out/n,opt['r'],opt['neighbors']) for n in (names[0],names[-1])]
            for i in (0,1):emit('opposite_hard_paths',dict(layout=k,source=i,tests=compare.paths.compare(gs[i],gs[1-i],opt['r'])))
    book.update(status='completed',inner_ns=time.perf_counter_ns()-clock)
    emit('complete',dict(files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
