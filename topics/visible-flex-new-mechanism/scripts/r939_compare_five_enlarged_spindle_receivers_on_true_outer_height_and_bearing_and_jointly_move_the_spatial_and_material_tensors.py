"""Five genuinely enlarged hard cap rims and an outer-bearing material comparison with spatial and two-label updates."""
from pathlib import Path
from types import SimpleNamespace
import hashlib,json,sys,time
import numpy as np
import r939_select_new_polar_heights_by_both_actual_mirror_paths_and_two_annular_areas_then_move_all_five_spatial_fields_against_one_true_metric as compare
import r939_recover_outer_height_and_bearing_by_two_ordered_inverses_and_differentiate_the_same_cartesian_jets_in_both_material_and_shape_variables as bearing
broad=bearing.broad
flow=bearing.flow
old=compare.old

def merit(a):
    return a['sup_log']+.65*a['rms_log']

def verify(surface,f):
    x=np.array([.118,.231,.381,.477,.556,.681,.836])
    u=np.array([.714,1.061,1.439,2.081,2.810,3.590,5.455])
    base=bearing.material(surface,f,x,u,True)
    step=2.5e-5
    w=surface.w;original=w.extra.copy();v=np.cos(np.arange(w.extra.size)*1.874).reshape(w.extra.shape)*.009
    w.extra=original+step*v;plus=bearing.material(surface,f,x,u)
    w.extra=original-step*v;minus=bearing.material(surface,f,x,u);w.extra=original
    real=(plus['T']-minus['T'])/(2*step);d=base['D']@v.ravel();pred=base['Jm']@d
    pos=surface.eval(x,u,True)
    dd=[]
    for j in (0,1):
        dx=step if j==0 else 0;du=step if j==1 else 0
        a=surface.eval(x+dx,u+du,False);b=surface.eval(x-dx,u-du,False)
        dd.append(float(np.max(abs((a['frame']-b['frame'])/(2*step)-pos['acc'][:,:,j]))))
    return dict(shape_tangent_max_error=float(np.max(abs(real-pred))),shape_tangent_scale=float(np.max(abs(pred))),
                coordinate_hessian_max_error=dd,applied_original_points=list(zip(x,u)))

def cap_boundary(surface,f):
    n=111;u=2*np.pi*(np.arange(n)+.701)/n;p=surface.p;rows=[]
    for side in (0,1):
        x=np.full(n,float(side));F=bearing.material(surface,f,x,u,True);ang=u+p.t*np.pi/2
        W=p.raw.left.raw(0*u+p.lower_material,ang) if side==0 else p.raw.right.intrinsic(0*u,ang)
        raw=np.stack((F['X'],F['T'][:,0]/1.18,F['T'][:,1],F['acc'][:,0,0]/1.18**2,F['acc'][:,0,1]/1.18,F['acc'][:,1,1]))
        rows.append(np.max(abs(raw-W),axis=(1,2)).tolist())
    return rows

def shape_cost(row,p):
    return (6*max(0.,row['turn']-1.37)+8*max(0.,row['curvature']-2.77)+45*max(0.,row['D']-2*(1.775+.022*p.t))
            +60*max(0.,.0008-row['rho']))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    opt=cfg['expanded'];book=dict(status='started',rows=[]);started=time.perf_counter_ns()
    def emit(kind,row):
        book['rows'].append(dict(kind=kind,**row))
        (out/'summary.tmp').write_text(json.dumps(book,default=old.convert,allow_nan=False)+'\n')
        (out/'summary.tmp').replace(out/'summary.json')
        print('LARGE_REAL_CAPS',kind,json.dumps(row,default=old.convert,allow_nan=False),flush=True)
    candidates=[];clouds=[]
    for i,meta in enumerate(cfg['hard_inputs']):
        t=i/4
        with np.load(folder/meta['name']) as d:
            p=broad.Pair(broad.hard.NativeShoulder(d),t,opt)
            X,N,Y,M,ports=broad.hard_checks(p,d['hardX'],d['hardN'])
        cloud=SimpleNamespace(hardX=np.r_[X,Y],hardN=np.r_[N,M]);clouds.append(cloud)
        emit('hard',dict(time=t,ports=ports,anchor=p.anchor))
        entries=[]
        for j,mode in enumerate(opt['profiles']):
            w=broad.Section(p,opt,opt['stops']);history=w.fit_local(opt,mode)
            name=f'enlarged-cap-shape-{i}-{j}.npz';compare.save_state(w,[],out,name)
            try:
                geom=compare.geometry(w,opt['coarse'],cloud);axis=compare.mirrors(w,10);area=compare.footprint(w,*opt['area_select'])
                row=dict(time=t,mode=j,raw_shape=name,lp=history,geometry=geom,meridians=axis,area=area)
                emit('physical_candidate',row);entries.append((w,row))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                emit('physical_candidate_failed',dict(time=t,mode=j,raw_shape=name,error=str(err)))
        if not entries:raise ArithmeticError(f'No finite candidate assessment at frame {i}')
        candidates.append(entries)
    best=None;pairscan=[]
    for ia,(wa,a) in enumerate(candidates[0]):
        for ib,(wb,b) in enumerate(candidates[-1]):
            ratios=[]
            for s,t in ((a,b),(b,a)):
                ratios.append(max((t['meridians'][1-j]['chord']+t['meridians'][1-j]['charge'])/s['meridians'][j]['length'] for j in range(2)))
            lens=max(abs(np.log(a['meridians'][j]['length']/b['meridians'][1-j]['length'])) for j in range(2))
            area=abs(np.log(a['area']['total']/b['area']['total']))
            geom=shape_cost(a['geometry'],wa.p)+shape_cost(b['geometry'],wb.p)
            cost=geom+7*max(0.,max(ratios)-1)+2.5*area+1.3*lens
            pairscan.append(dict(choices=[ia,ib],ratios=ratios,length_mismatch=lens,area_mismatch=area,geometric_cost=geom,cost=cost))
            if best is None or cost<best[0]:best=(cost,ia,ib)
    emit('pair_choice',dict(selected=best[1:],comparisons=pairscan))
    w0,a=candidates[0][best[1]];w1,b=candidates[-1][best[2]]
    worlds=[w0]
    for i in range(1,4):
        t=i/4;goal=(1-t)*a['area']['total']+t*b['area']['total']
        w,row=min(candidates[i],key=lambda pair:shape_cost(pair[1]['geometry'],pair[0].p)+2.5*abs(np.log(pair[1]['area']['total']/goal)))
        worlds.append(w);emit('intermediate_choice',dict(time=t,mode=row['mode'],target_area=goal))
    worlds.append(w1)
    sur=[];fields=[]
    for i,w in enumerate(worlds):
        f=flow.Field(*opt['flow_size']);fields.append(f)
        try:s=bearing.Outer(w)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
            emit('inverse_unavailable',dict(time=i/4,error=str(err)));s=None
        sur.append(s)
    x,u=old.layout(*opt['work']);G=None
    if sur[0] is not None:
        try:G=bearing.material(sur[0],fields[0],x,u)['g']
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:emit('reference_unavailable',dict(error=str(err)))
    if G is not None:
        for i in range(1,5):
            if sur[i] is None:continue
            s=sur[i];w=s.w;f=fields[i]
            try:before_fd=verify(s,f);emit('finite_differences',dict(time=i/4,**before_fd))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                emit('differential_unavailable',dict(time=i/4,error=str(err)));continue
            for sweep in range(opt['steps']):
                try:
                    before=flow.measure(G,bearing.material(s,f,x,u)['g']);geo=compare.geometry(w,opt['guard'])
                    lab,shape,proposal=bearing.increment(s,f,G,x,u,opt['flow'])
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                    emit('proposal_failed',dict(time=i/4,sweep=sweep,error=str(err)));break
                orig=f.c.copy();phys=w.extra.copy()
                bound=min(1.,.025/max(1e-12,np.max(abs(shape))))
                lab*=bound;shape*=bound
                trials=[];choice=(merit(before),0.)
                for rate in opt['rates']:
                    f.c=orig+rate*lab;w.extra=phys+rate*shape
                    if f.norm_bound()>=opt['flow']['jacobian_limit']:
                        trials.append(dict(rate=rate,material_lipschitz=f.norm_bound()));continue
                    try:
                        ge=compare.geometry(w,opt['guard'])
                        if shape_cost(ge,w.p)>shape_cost(geo,w.p)+.001:
                            trials.append(dict(rate=rate,geometry=ge,accepted=False));continue
                        z=flow.measure(G,bearing.material(s,f,x,u)['g']);m=merit(z);good=m<choice[0]-1e-7
                        trials.append(dict(rate=rate,geometry=ge,metric=z,accepted=good))
                        if good:choice=m,rate
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:trials.append(dict(rate=rate,error=str(err)))
                rate=choice[1];f.c=orig+rate*lab;w.extra=phys+rate*shape
                emit('physical_step',dict(time=i/4,sweep=sweep,initial=before,initial_geometry=geo,proposal=proposal,trials=trials,accepted_rate=rate))
                if rate==0:break
    for i,(w,f) in enumerate(zip(worlds,fields)):compare.save_state(w,[f],out,f'enlarged-selected-{i}.npz')
    for j,layout in enumerate(opt['held']):
        x,u=old.layout(*layout);gg=None;names={}
        for i,(w,f,s) in enumerate(zip(worlds,fields,sur)):
            ge=compare.geometry(w,opt['held_geometry'][j],clouds[i]);ar=compare.footprint(w,*opt['area_held'][j]);ms=compare.mirrors(w,9+2*j)
            row=dict(time=i/4,layout=j,geometry=ge,area=ar,meridians=ms)
            if s is not None:
                try:
                    F=bearing.material(s,f,x,u)
                    if i==0:gg=F['g'];emit('reference_curvature',dict(layout=j,maximum=float(abs(F['K']).max())))
                    row.update(metric=flow.measure(gg,F['g']) if gg is not None else None,material_bound=f.norm_bound(),hard_jets=cap_boundary(s,f),
                               position_residuals=s.maxerr.tolist(),minimum_chart=np.linalg.det(F['chart']).min())
                    name=f'enlarged-outer-bearing-{j}-{i}.npz'
                    np.savez_compressed(out/name,x=x,u=u,X=F['X'],N=F['N'],center=F['center'],T=F['T'],I=F['g'],I0=gg if gg is not None else np.empty((0,2,2)),
                                        K=F['K'],Z=F['Z'],phi=F['phi'],center_support=F['C'],outer_support=F['H'])
                    row['field']=name;names[i]=name
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:row['inverse_error']=str(err)
            emit('held',row)
        if 0 in names and 4 in names:
            graphs=[compare.paths.load_graph(out/names[k],opt['r'],opt['neighbors']) for k in (0,4)]
            for k in (0,1):emit('registered_hard_paths',dict(source=k,layout=j,tests=compare.paths.compare(graphs[k],graphs[1-k],opt['r'])))
    book.update(status='completed',inner_ns=time.perf_counter_ns()-started)
    emit('complete',dict(files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in sorted(out.glob('*.npz'))]))

if __name__=='__main__':main()
