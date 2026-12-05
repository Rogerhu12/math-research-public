"""Restore the actual biaxial bodies. Fit a finite change of all their complete immersions, using a genuine moving reference."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
import r939_advance_five_actual_polar_surfaces_with_two_controlled_physical_axes_and_positive_two_dimensional_material_maps as prior
import r939_transport_the_true_sectional_metric_and_second_form_through_an_ordered_affine_deformation_of_physical_height as deformation
import r939_exchange_two_finite_loewner_metric_bounds_while_moving_all_five_full_polar_surfaces_in_physical_space as joint

import r939_test_the_movably_registered_polar_rims_by_the_actual_reference_metric_and_short_chords_through_the_five_spatial_bodies as paths

old=prior.old;prev=prior.prev;arc=prior.parent.arc;flow=prior.flow

def restore(cfg,folder):
    gs=cfg['support_step'];world=[];maps=[];bodies=[];op=cfg['finite_sections']
    for i,meta in enumerate(cfg['hard_inputs']):
        with np.load(folder/meta['name']) as D:w=old.World(D,i/4,gs)
        o=w.sec;sec=prior.strong.StrongAxis.__new__(prior.strong.StrongAxis);sec.old=o
        for attr in ('left','right','lo','hi','tau','S','alpha'):setattr(sec,attr,getattr(o,attr))
        with np.load(folder/f'resolved-support-profile-{i}.npz') as q:
            sec.t=q['knots'];sec.coeff=q['coeff'];sec.m=q['modes'];sec.floor=float(q['positive_radius_lower']);sec.inherited_floor=sec.floor
            sec.rad=BSpline(sec.t,np.eye(len(sec.coeff)),5,extrapolate=False);sec.squeeze=float(q['squeeze']);sec.axis_x=None
            sec.ax=BSpline(q['axis_knots'],q['axis_coeff'],5) if 'axis_knots' in q else None
            a=arc.Arc.__new__(arc.Arc);a.field=sec;a.lo=sec.lo+.012;a.hi=sec.hi-.022
            a.rho=q['arc_density'];a.rad=BSpline(q['arc_knots'],np.eye(len(a.rho)),3);a.m=q['arc_modes']
        if i==0:
            with np.load(folder/'initial-long-axis-and-rebuilt-arclength.npz') as q:
                if len(q['axis_knots']):
                    sec.set_axis(BSpline(q['axis_knots'],q['axis_controls'],5),float(q['fraction']))
                a.rho=q['arc_density'];a.rad=BSpline(q['arc_knots'],np.eye(len(a.rho)),3);a.m=q['arc_modes']
        w.sec=sec;w.shape=prev.RadiusControls(w,gs)
        with np.load(folder/op['states'][i]) as d:
            w.c=d['coefficients'];w.amplitude=float(d['arclength']);ff=[]
            for j,(nr,na) in enumerate(d['dimensions']):
                f=flow.Field(int(nr),int(na));f.c=d[f'field_{j}'];ff.append(f)
        sec.chart=lambda x,u,w=w,a=a:a.chart(x,u,w.amplitude)
        world.append(w);maps.append(ff);bodies.append(deformation.Sections(sec.lo+.022,sec.hi-.057,op['knots']))
    return world,maps,bodies

def basic(F):
    return {k:F[k] for k in ('X','N','T','II')}

def coordinates(world,maps,cfg,physical=True):
    x,u=old.layout(*cfg);frames=[];spatial=[]
    for w,m in zip(world,maps):
        frames.append(joint.inherited(w,m,x,u))
        if physical:spatial.append(basic(prior.physical(w,x,u)))
    return x,u,frames,spatial

def evaluate(bodies,world,frames,geometry,balls=True):
    f=[d.read(q) for d,q in zip(bodies,frames)];G=f[0]['g'];out=[]
    for i,(b,w,g,F) in enumerate(zip(bodies,world,geometry,f)):
        c=b.read(g);k=np.argmax(abs(c['K']))//2
        row=dict(metric=flow.measure(G,F['g']),k=float(np.max(abs(c['K']))),peak=c['X'][k].tolist(),
                 support=float(c['horizontal_support'].min()))
        if balls:
            cloud=old.geometry_cloud(w,c)
            row.update(D=cloud['D'],width=cloud['width'],balls=[a[0] for a in cloud['signed_depth']])
        out.append(row)
    return f,out

def merit(rows):
    spec=[v['metric']['sup_log']+.28*v['metric']['rms_log']+.42*v['metric']['q995_log'] for v in rows[1:]]
    geo=np.array([max(0,.36*r['k']-1)+6*max(0,r['D']-3.60)+7*max(0.,max(r['balls'])) for r in rows])
    return max(spec)+.35*np.mean(spec)+.56*geo.max()+.36*geo.mean()

def gating(after,before):
    bad=[]
    for i,(a,b) in enumerate(zip(after,before)):
        if a['support']<=.36:bad.append([i,'horizontal support',a['support']])
        if a['D']>max(3.60,b['D']+.0015):bad.append([i,'diameter',a['D'],b['D']])
        if a['k']>max(1/.36+.015,b['k']*1.035):bad.append([i,'principal curvature',a['k'],b['k']])
        if np.any(np.asarray(a['balls'])>np.maximum(.0004,np.array(b['balls'])+.0016)):bad.append([i,'signed ball',a['balls'],b['balls']])
        if i==0 and a['width']>=.56:bad.append([0,'initial narrow width',a['width']])
    if merit(after)>=merit(before)-2e-6:bad.append(['objective',merit(after),merit(before)])
    return bad

def material_twojets(w,m,b):
    # Finite evaluation of the actual Cartesian tangents at independent interior labels.
    # Two spacings expose the error in their numerical derivative. The normal second form
    # and the differentiated finite spatial map use independent exact algebraic formulas.
    x=np.repeat(np.linspace(.015,.985,17),11);u=np.tile(2*np.pi*(np.arange(11)+.381)/11,17)
    work=lambda X,U:b.read(joint.inherited(w,m,X,U))
    a=work(x,u);values=[]
    for h in (2e-5,1e-5):
        d1=(work(x+h,u)['U']-work(x-h,u)['U'])/(2*h)
        d2=(work(x,u+h)['U']-work(x,u-h)['U'])/(2*h)
        W=np.stack((a['X'],a['U'][:,0],a['U'][:,1],d1[:,0],(d1[:,1]+d2[:,0])/2,d2[:,1]))
        values.append(W)
    C=joint.inherited(w,m,x,u)['material_C'];II=C@a['II']@C.transpose(0,2,1)
    normal=-np.einsum('pni,ni->pn',values[-1][3:],a['N'])
    target=np.stack((II[:,0,0],II[:,0,1],II[:,1,1]))
    return x,u,values[-1],dict(maximum_two_spacing_difference=float(np.max(abs(values[0]-values[1]))),
                               normal_second_form_difference=float(abs(normal-target).max()))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['finite_sections'];t0=time.perf_counter_ns();record=dict(status='starting',updates=[],held=[])
    def file(name,**data):
        p=out/name;np.savez_compressed(p,**data)
        with p.open('rb') as stream:return dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(stream,'sha256').hexdigest())
    def emit(k,v):print('MOVING_REFERENCE_SECTIONS',k,json.dumps(v,default=old.convert,allow_nan=False),flush=True)
    def write():
        p=out/'partial.json';p.write_text(json.dumps(record,default=old.convert,allow_nan=False)+'\n');p.replace(out/'summary.json')
    world,maps,bodies=restore(cfg,folder);hard=[(w.hardX,w.hardN) for w in world]
    _,_,work,_=coordinates(world,maps,opt['working'],False);checks=[coordinates(world,maps,z) for z in opt['check']]
    dif=[]
    for i,(b,f) in enumerate(zip(bodies,work)):
        ids=np.arange(8,len(f['X']),max(1,len(f['X'])//38));q=joint.subset(f,ids);v=b.read(q,derivative=True)
        rng=np.random.default_rng(583+i);d=rng.normal(size=b.n);d/=np.linalg.norm(d);h=2e-6
        p=b.read(q,h*d);m=b.read(q,-h*d)
        err={}
        for k,dk in (('X','dX'),('N','dN'),('U','dU'),('g','dg'),('K','dk')):
            predicted=v[dk]@d;actual=(p[k]-m[k])/(2*h)
            err[k]=float(np.max(abs(actual-predicted))/max(1.,abs(predicted).max()))
        err['tau']=i/4;dif.append(err)
        if max(err[k] for k in ('X','N','U','g'))>2e-5 or err['K']>.003:raise ArithmeticError(str(err))
    record['direction_check']=dif;emit('derivative',dict(worlds=dif));write()
    def held(stage):
        for j,layout in enumerate(opt['held']):
            x,u,frames,geo=coordinates(world,maps,layout)
            f,rows=evaluate(bodies,world,frames,geo)
            for i,a in enumerate(f):
                row=rows[i];C=frames[i]['material_C']
                row.update(time=i/4,stage=stage,layout=j,linear_control=bodies[i].controls(bodies[i].c),
                     field=file(f'physical-height-{stage}-{j}-{i}.npz',x=x,u=u,X=a['X'],Xx=a['U'][:,0],Xu=a['U'][:,1],
                                N=a['N'],I=a['g'],reference=f[0]['g'],material_second_form=C@a['II']@C.transpose(0,2,1),principal=a['K']))
                if stage=='final' and j==1:
                    tx,tu,W,checks=material_twojets(world[i],maps[i],bodies[i])
                    row.update(cartesian_jet_comparison=checks,twojets=file(f'independent-material-twojets-{i}.npz',x=tx,u=tu,six=W))
                record['held'].append(row);emit('held',row)
            write()
    held('initial')
    for sweep in range(opt['sweeps']):
        initial=[b.c.copy() for b in bodies]
        before=[evaluate(bodies,world,q[2],q[3])[1] for q in checks]
        master=joint.Master(bodies,work,hard,opt);d,trace=master.solve()
        solver=file(f'finite-loewner-master-{sweep}.npz',A=np.asarray(master.A),negative_rhs=np.asarray(master.B),delta=d,bases=initial)
        trials=[];best=None
        for kind,mask in [('all',np.ones(5)),('others',np.r_[0.,np.ones(4)]),('reference',np.r_[1.,np.zeros(4)])]:
            for amp in opt['amplitudes']:
                for j,b in enumerate(bodies):b.c=initial[j]+d[j]*amp*mask[j]
                guard=[b.controls(b.c) for b in bodies]
                if min(min(q['horizontal_lower'],q['vertical_lower']) for q in guard)<=0:
                    trials.append(dict(kind=kind,amp=amp,rejected='control loses global positive Jacobian'));continue
                scores=[evaluate(bodies,world,q[2],q[3])[1] for q in checks]
                reason=[gating(s,ref) for s,ref in zip(scores,before)]
                grade=max(merit(s)/merit(ref) for s,ref in zip(scores,before))
                trials.append(dict(kind=kind,amp=amp,ratio=grade,rejections=reason,
                         actual=[[dict(log=v['metric']['sup_log'],k=v['k'],D=v['D'],balls=v['balls'],width=v['width']) for v in s] for s in scores]))
                if not any(reason):
                    if best is None or grade<best[0]:best=(grade,kind,amp,[b.c.copy() for b in bodies])
                    break
        for j,b in enumerate(bodies):b.c=initial[j] if best is None else best[3][j]
        row=dict(sweep=sweep,starting=before,selected=None if best is None else best[:3],exchange=trace,trials=trials,master=solver,
                 state=file(f'five-height-layer-coefficients-{sweep}.npz',knots=bodies[0].t,coefficients=np.array([b.c for b in bodies]),
                            height_domains=np.array([[b.lo,b.hi] for b in bodies])))
        record['updates'].append(row);emit('step',row);write()
        if best is None:break
    held('final')
    callbacks=[]
    for i,w in enumerate(world):
        def read(x,u,w=w,b=bodies[i],layers=maps[i]):
            return b.read(joint.inherited(w,layers,x,u))
        callbacks.append((read,w.hardX))
    def reference(x,u):return callbacks[0][0](x,u)['g']
    arrays,tests,direct=paths.run(callbacks,*opt['donor_paths'],reference)
    cross=dict(direct=direct,by_time=tests,matrices=file('all-hard-mark-reference-and-reach-paths.npz',**arrays))
    record['original_donor_paths']=cross
    emit('path',dict(direct=direct,peaks=[max((v for v in tests if v['eta']==eta),key=lambda a:a['relative_error']) for eta in opt['donor_paths'][-1]],matrices=cross['matrices']))
    record.update(status='completed',inner_ns=time.perf_counter_ns()-t0);write();emit('complete',dict(inner_ns=record['inner_ns']))

if __name__=='__main__':main()
