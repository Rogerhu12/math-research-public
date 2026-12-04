"""Select one fully closed pair of mirror curves and a radius respecting their physical end curvatures."""
import json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_close_both_real_polar_axis_positions_before_solving_the_two_shared_metric_moments as m

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());tmp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    t0=time.perf_counter_ns();doc=dict(status='entered',new_speed_moment_programs=0,new_clock_moment_programs=0,
        old_nonlinear_fits=0,old_quarter_optimizations=0,old_height_length_searches=0,tests=[],held=[])
    def clean(z):return m.d.old.spatial.plain(z)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;p=out/'summary.tmp';p.write_text(json.dumps(clean(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    def emit(key,record):print(key,json.dumps(clean(record),allow_nan=False),flush=True)
    try:
        save();opt=cfg['closed_axes'];paths={k:tmp/v['name'] for k,v in cfg['input_objects'].items()}
        for key,p in paths.items():
            if m.paid.info(p)!=cfg['input_objects'][key]:raise ValueError('Changed native shoulder or chosen pole '+key)
        with np.load(paths['state']) as z:ruling=m.paid.NativeRuling.restore(z)
        with np.load(paths['newclock']) as z:
            F=m.d.Disk(ruling,cfg['disk'],z);source=z['parameters'].copy()
        with np.load(paths['native']) as z:cloud=(z['X'][::32],z['N'][::32])
        H=F.opt['initial_pole_height']+source[-1];R=float(F.clock(source,[0.])[0])
        if abs(H-opt['pole'])>2e-12 or abs(R+F.collar-opt['length'])>2e-9:raise ValueError('Wrong saved pole or actual common meridian length')
        end=F.true(F.collar,np.array([0.,np.pi/2]));normal=m.d.old.frame(end)[:,:,2];B=opt['B']
        E=np.eye(3)[:2];T=-m.prior.gates.unit(end[1,0]);angles=np.arctan2(-T[:,2],m.d.old.dot(T,E))%(2*np.pi)
        pos=np.column_stack((m.d.old.dot(end[0,0],E),H-end[0,0,:,2]));ell=-m.d.old.dot(normal,end[0,2])/F.pj**2
        if min(ell)<=0 or np.any(angles<=0) or np.any(angles>=np.pi):raise ValueError('This registration does not have the selected positive single turns')
        nodes=np.linspace(0,1,opt['speed_nodes']);curves=[m.Curve(nodes,float(a),B) for a in angles]
        doc['registration']=dict(H=H,R=R,L=R+F.collar,positions=pos,angles=angles,true_end_ell=ell,
            P=F.pj,P_s_in=F.v,budget=B,origin=F.O,necessary_curvature_ceiling=5/H)
        emit('CLOSED_AXIS_INPUT',doc['registration']);save();winner=None;best=None
        for i,setup in enumerate(opt['speed_designs']):
            b,rec=m.close_pair(curves,R,pos,ell,setup,opt['order']);doc['new_speed_moment_programs']+=1
            rec.update(case=i,design=setup);doc['tests'].append(rec)
            if b is None:emit('CLOSED_SPEED_FAILURE',rec);save();continue
            fn=out/('closed-physical-speed-%d.npz'%i);np.savez_compressed(fn,nodes=nodes,excess_speeds=b,
                R=R,H=H,B=B,angles=angles,positions=pos,terminal_ell=ell,origin=F.O)
            rec.update(speed=m.paid.info(fn),metric_programs=[]);emit('CLOSED_AXIS_MOMENTS',{k:v for k,v in rec.items() if k!='metric_programs'});save()
            for q in opt['radius_degrees']:
                work=np.linspace(0.,1.,opt['metric_stations'])
                k,rr=m.clock_program(q,R,F.pj,F.v,curves,b,ell,B,work,opt['order']);doc['new_clock_moment_programs']+=1
                rr.update(degree=q);rec['metric_programs'].append(rr)
                if k is None:emit('CLOSED_METRIC_FAILURE',rr);save();continue
                arrays,measured=m.read_pair(curves,b,R,k,H,F,B,ell,work,opt['order'],cloud)
                peak=max(np.max(measured['shape_maximum'])-B,np.max(measured['measured_quarter_max']))
                ball=max(measured['sampled_balls'][z]['signed_penetration'] for z in ('plus','minus')) if isinstance(measured['sampled_balls'],dict) and all(z in measured['sampled_balls'] and 'signed_penetration' in measured['sampled_balls'][z] for z in ('plus','minus')) else 0.
                score=(max(0.,peak,ball),peak,rr['scaled_shape_slack'])
                fn=out/('joint-physical-axes-and-metric-%d-%d.npz'%(i,q))
                np.savez_compressed(fn,nodes=nodes,excess_speeds=b,k_controls=k,R=R,H=H,B=B,positions=pos,angles=angles,terminal_ell=ell,
                    Pj=F.pj,shoulder_slope=F.v,origin=F.O,**arrays)
                rr.update(physical=measured,score=score,object=m.paid.info(fn));emit('CLOSED_AXIS_AND_METRIC',rr);save()
                if best is None or score<best:best=score;winner=(i,q,b.copy(),k.copy(),rr['object'])
                if score[0]<opt['early_tolerance']:break
            if best is not None and best[0]<opt['early_tolerance']:break
        if winner is not None:
            i,q,b,k,obj=winner;doc['selected']=dict(case=i,degree=q,object=obj,score=best)
            for j,(count,shift,order) in enumerate(opt['independent']):
                x=np.unique(np.r_[0.,(np.arange(count)+shift)/count,1.])
                arr,rec=m.read_pair(curves,b,R,k,H,F,B,ell,x,order,cloud)
                rec['real_terminal_error']=rec['source_axis_ends']-pos
                rec['curves_full_lengths']=[C.integrals([1.],v,order)[0,0] for C,v in zip(curves,b)]
                fn=out/('held-actual-meridians-common-radius-and-four-scalar-rim-jets-%d.npz'%j);np.savez_compressed(fn,
                    nodes=nodes,excess_speeds=b,k_controls=k,R=R,H=H,B=B,angles=angles,positions=pos,terminal_ell=ell,origin=F.O,**arr)
                rec.update(stations=len(x),gauss_order=order,object=m.paid.info(fn));doc['held'].append(rec);emit('CLOSED_AXIS_HELD',rec);save()
        doc['status']='complete';doc['scope']='Two independent smooth meridians are parameterized by their monotone headings and positive physical speeds. Both arc lengths, horizontal positions and vertical positions are closed by six linear moment equations, evaluated at two higher orders. The three ordered disjoint interior speed functions on each meridian define a unique exact real moment correction; the displayed coefficients, donor traces and trigonometric moments are numerical. Axis curvature bounds, the coupled quarter frames and ordered ball pairs are measured on physical samples. The third registered sector and complete disk are not constructed by these tests.'
        save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:emit('CLOSED_AXIS_FINAL',{k:doc[k] for k in ('status','inner_ns','new_speed_moment_programs','new_clock_moment_programs','selected','error') if k in doc})
if __name__=='__main__':main()
