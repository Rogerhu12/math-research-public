"""Refine one complete front and physical meridian speed using the registered height, Gauss differential and rim area."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_construct_a_clock_and_a_positive_gauss_foliation_from_the_two_spherical_distance_fronts as front


def info(p):
    with p.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=sha)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);o=cfg['front'];out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',old_positive_clock_programs=0,old_hard_support_scans=0,old_Herglotz_reads=0,old_surface_fits=0,
        new_initial_lp=0,new_joint_lp=0,new_physical_amplitudes=0,accepted=0,steps=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(doc,allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        data={};save()
        for key,rec in cfg['input_objects'].items():
            path=tmp/rec['name']
            if info(path)!=rec:raise ValueError('Changed input '+key)
            with np.load(path,allow_pickle=False) as f:data[key]={k:f[k] for k in f.files}
        native,core,state,left=(data[k] for k in ('native','cap','state','left'))
        if abs(float(core['S'])-o['S'])>1e-14 or len(native['theta'])!=16384:raise ValueError('Unregistered cap or shoulder')
        ends=front.g.hard_rims(native,core,state,left);a,b=ends
        if abs(a['area'][2]-b['area'][2]-o['area'])>1e-12 or abs(b['center'][2]-a['center'][2]-o['height'])>1e-12:
            raise ValueError('Different geometric moments from the paid native boundaries')
        H,F,rep=front.front(ends,o);G=front.Field(ends,H,F,o['S'],o)
        work=[front.Grid(G,*layout) for layout in o['work']]
        c,init=G.initialize(work[0],o['desired_length']);doc.update(new_initial_lp=1,front=rep,initialization=init,
            targets=dict(area=work[0].A,height=work[0].height,PL=a['P'],PR=b['P'],tL=a['t'],tR=b['t']),
            base=[r.metrics(c)[1] for r in work]);print('NEW_SPHERICAL_FRONT_BASE',json.dumps(dict(geometry=rep,metrics=doc['base'],init=init)),flush=True);save()
        def save_state(x,name):
            p=out/name;np.savez_compressed(p,base_height_controls=H,free_angular_controls=F,parameters=x,final_height_controls=G.coefficients(x),
                physical_clock_coefficients=x[G.ng:],clock_knots=G.knots,scale_S=G.S,curvature_budget=G.B,positive_degree=G.q,phase_params=[work[0].dc,work[0].bump],
                end_c=[a['c'],b['c']],end_phases=[a['phase'],b['phase']],end_P=[a['P'],b['P']],new_cap=cfg['input_objects']['cap']['sha256'],
                native=cfg['input_objects']['native']['sha256']);return info(p)
        doc['initial_state']=save_state(c,'initial-spherical-front-and-physical-clock.npz');save()
        for it in range(o['iterations']):
            step,rec=front.exchange(G,work,c,o,it);doc['new_joint_lp']+=1
            row=dict(iteration=it,linear=rec,trials=[],accepted=False);doc['steps'].append(row);save()
            if step is None:break
            p=out/('joint-front-direction-%02d.npz'%it)
            np.savez_compressed(p,base=c,delta=step);row['direction']=info(p)
            merit=front.merit(rec['base_metrics'],o);best=merit;choice=None
            for factor in o['factors']:
                trial=c+factor*step;doc['new_physical_amplitudes']+=1
                count=float(np.min(np.diff(G.coefficients(trial),axis=1)))
                if count<=0:
                    row['trials'].append(dict(rate=factor,positive=False,minimum_height_increment=count));save();continue
                mats=[r.metrics(trial)[1] for r in work];score=front.merit(mats,o)
                row['trials'].append(dict(rate=factor,positive=True,score=score,metrics=mats))
                if score<best-o['gain']:
                    choice=factor,trial,mats;best=score
                save()
            if choice is None:
                print('NEW_SPHERICAL_FRONT_STEP',json.dumps(dict(it=it,accepted=False,base=merit,trial_merits=[q.get('score') for q in row['trials']])),flush=True);break
            factor,c,mats=choice;doc['accepted']+=1;row.update(accepted=True,rate=factor,merit=best,
                state=save_state(c,'accepted-spherical-front-%02d.npz'%it))
            print('NEW_SPHERICAL_FRONT_STEP',json.dumps(dict(it=it,rate=factor,base=merit,score=best,metrics=mats)),flush=True);save()
        doc['selected_object']=save_state(c,'selected-joint-spherical-front-and-physical-clock.npz');doc['independent']=[]
        for i,layout in enumerate(o['held']):
            grid=front.Grid(G,*layout);d,m=grid.metrics(c);ix=np.argmax(d['op'],axis=1);n=len(ix);I=np.arange(n)
            p=out/('joint-front-profile-%d.npz'%i)
            np.savez_compressed(p,x=grid.x,theta=grid.u[ix],P=d['p'],lambda_x=d['lam'],t=grid.t,K=grid.tx/(d['p']*d['lam']),
                angular_normal_speed=np.hypot(d['n1'],d['n2']).max(axis=1),largest_normal_speed=d['op'][I,ix],
                mean_Tz=d['Tz'],mean_Nz=d['mz'],mean_ez=d['period'],density_min=d['j'].min(axis=1),Nx=np.hypot(d['x1'],d['x2']).max(axis=1))
            m['profile']=info(p);doc['independent'].append(m);print('NEW_SPHERICAL_FRONT_HELD',json.dumps(m),flush=True);save()
        doc.update(status='complete',scope='The new fronts start from the spherical distances to both registered hard normal graphs. The complete finite interpolant, all angular controls and the physical meridian speed are recoverable. A positive Bernstein increment suffices for increasing material longitude on every circle. The right open collar of the material radius is spherical after terminal radius closure. New Gauss field, normal-speed, height, period and projected-area tests are finite physical quadratures on the same moving field and metric. The material frame and full two-jet of a spatial annulus have not been proved to agree with both hard donors.');save()
    except BaseException as e:
        doc.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('NEW_SPHERICAL_FRONT_FINAL',json.dumps({k:doc[k] for k in ('status','new_initial_lp','new_joint_lp','new_physical_amplitudes','accepted','selected_object','inner_ns') if k in doc}),flush=True)
if __name__=='__main__':main()
