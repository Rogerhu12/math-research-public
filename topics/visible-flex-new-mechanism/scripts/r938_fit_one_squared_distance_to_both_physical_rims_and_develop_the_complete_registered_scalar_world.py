"""Search in a single scalar and common metric, then develop one Cartesian annulus from its registered hard rims."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
import r938_fit_the_registered_squared_distance_and_the_physical_rotational_metric_on_the_whole_polar_annulus as s
import r938_develop_the_scalar_polar_annulus_from_both_complete_hard_frames_and_measure_its_single_world_position as develop


def info(p):
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=p.name,bytes=p.stat().st_size,sha256=h)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());tmp,out=map(Path,sys.argv[2:4]);opt=cfg['scalar'];out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',new_poisson=0,new_linear_programs=0,new_finite_steps=0,accepted=0,
        old_fronts=0,old_spatial_supports=0,old_metric_fits=0,old_native_pde=0,history=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=out/'summary.tmp';p.write_text(json.dumps(s.spatial.plain(doc),allow_nan=False)+'\n');p.replace(out/'summary.json')
    try:
        save();files={}
        for key,v in cfg['input_objects'].items():
            path=tmp/v['name']
            if info(path)!=v:raise ValueError('Different underlying hard object '+key)
            files[key]=path
        def read(key):
            with np.load(files[key],allow_pickle=False) as a:return {k:a[k] for k in a.files}
        core=read('cap');left=read('left');native=read('native')
        par={k:float(core[k]) for k in ('S','h','H','alpha','a','b','cut','P','t')}
        ports=s.spatial.Ports(files['state'],par,opt['length'],opt['distance'])
        F=s.Trial(ports,par,left,opt);c=np.zeros(F.nc)
        if np.max(abs(F.ends-np.asarray(opt['hard_metric_jets'])))>1e-12:raise ValueError('The physical hard intrinsic jets changed')
        def grid(layout):
            nr,nu,phase=layout
            pos=np.unique(np.r_[F.knots,(np.arange(nr)+phase)*F.L/nr,
                np.geomspace(.0001,.08,12),F.L-np.geomspace(.0001,.08,12)])
            return s.Grid(F,pos,s.TAU*(np.arange(nu)+phase)/nu)
        work=[grid(r) for r in opt['work']];terminal=[]
        for i,W in enumerate(F.primaries(work[0].u)):
            jets=s.scalar_rim(W,F.O);st=0. if i==0 else F.L;v=work[0].views
            val=F.evaluate(np.array([st]),work[0].u,v,c,s.ORD)
            p=F.ends[i,0];f=jets[0,0];fs=jets[1,0];fu=jets[0,1]
            n=s.frame(W)[:,:,2];h=s.dot(W[0,0]-F.O,n);h2=2*f-fs**2-(fu/p)**2
            terminal.append(dict(min_signed_support=float(min(h)),min_squared_support=float(min(h2)),
                max_metric_identity=float(np.max(abs(h*h-h2))),scalar_six_errors=[float(np.max(abs(val[k][0]-jets[k]))) for k in s.ORD]))
        reports=lambda z:[s.read_grid(q,z,opt) for q in work]
        def persist(z,name):
            p=out/name;F.save(p,z);return info(p)
        before=reports(c)
        rng=np.random.default_rng(opt['derivative_seed']);vec=rng.normal(size=F.nc);vec/=np.linalg.norm(vec)
        view=work[0];ix=np.linspace(2,len(view.s)-3,11).round().astype(int);iu=(7*ix+3)%len(view.u)
        mid=view.vals(c);jac=view.rows(mid,ix,iu);eps=1e-6;plus=view.vals(c+eps*vec);minus=view.vals(c-eps*vec)
        errors={}
        for key,column in zip(('E','h2','small','large','K'),jac):
            def take(q):return q[key][ix,0] if key=='K' else q[key][ix,iu]
            fd=(take(plus)-take(minus))/(2*eps);errors[key]=float(np.max(abs(fd-column@vec)))
        doc['directional_derivative_discrepancy']=errors
        doc.update(ends=F.ends.tolist(),scalar_boundary=terminal,baseline=before,
            scalar_basis=[F.nr,len(F.modes)],radius_basis=F.nr,initial_object=persist(c,'clamped-hard-scalar-before-the-poisson-step.npz'));save()
        direction=s.poisson(work[0],c);doc['new_poisson']=1
        p=out/'weak-poisson-direction.npz';np.savez_compressed(p,base=c,delta=direction)
        po=dict(direction=info(p),trials=[]);best=s.score(before);selected=None
        for a in opt['poisson_factors']:
            z=c+a*direction;re=reports(z);sc=s.score(re);po['trials'].append(dict(factor=a,merit=sc,metrics=re))
            if sc<best-opt['gain']:best=sc;selected=(a,z)
        if selected is not None:po['factor'],c=selected
        po['state']=persist(c,'selected-weak-poisson-scalar.npz');doc['poisson']=po;save()
        print('REGISTERED_SCALAR_INITIAL',json.dumps(s.spatial.plain(dict(ends=F.ends,hard=terminal,baseline=before,poisson_factor=po.get('factor',0),merits=[t['merit'] for t in po['trials']]))),flush=True)
        for i in range(opt['iterations']):
            d,rec=s.direction(F,work,c,opt);doc['new_linear_programs']+=1
            hist=dict(index=i,linear=rec,trials=[]);doc['history'].append(hist);save()
            if d is None:break
            p=out/('scalar-and-radius-direction-%02d.npz'%i);np.savez_compressed(p,base=c,delta=d);hist['direction']=info(p)
            best=s.score(rec['base']);initial=best;choice=None
            for a in opt['factors']:
                doc['new_finite_steps']+=1;z=c+a*d;re=reports(z);sc=s.score(re);hist['trials'].append(dict(factor=a,merit=sc,metrics=re))
                if sc<best-opt['gain']:choice=(a,z,re);best=sc
                save()
            if choice:
                a,c,re=choice;hist.update(accepted=True,factor=a,state=persist(c,'accepted-joint-scalar-%02d.npz'%i));doc['accepted']+=1
            else:hist['accepted']=False
            print('REGISTERED_SCALAR_STEP',json.dumps(s.spatial.plain(dict(index=i,accepted=hist['accepted'],factor=hist.get('factor'),base=initial,score=best,fields=choice[2] if choice else rec['base']))),flush=True);save()
            if not choice:break
        doc['selected']=persist(c,'selected-registered-squared-distance-and-metric.npz')
        bc,_=s.metric_bernstein(F,c);doc['floating_bernstein_lower_bounds_radius_negative_Pss_Bsquared_P_plus_Pss']=[float(v.min()) for v in bc]
        doc['scalar_held']=[]
        for layout in opt['scalar_held']:
            report=s.read_grid(grid(layout),c,opt);doc['scalar_held'].append(report);save()
        print('REGISTERED_SCALAR_HELD',json.dumps(s.spatial.plain(doc['scalar_held'])),flush=True)
        W=core['six_physical_jets'];cc=(W[0,::2,::8].reshape(-1,3),s.unit(np.cross(W[2,::2,::8],W[1,::2,::8]).reshape(-1,3)))
        lc=(native['X'][::96],native['N'][::96]);doc['developed']=[]
        for i,layout in enumerate(opt['development']):
            result,fields=develop.develop(F,c,*layout,cc,lc);p=out/('developed-registered-scalar-position-%02d.npz'%i)
            np.savez_compressed(p,**fields);result['field']=info(p);doc['developed'].append(result);save()
            print('REGISTERED_SCALAR_WORLD',json.dumps(s.spatial.plain(result)),flush=True)
        doc.update(status='complete',scope='One scalar and a shared peripheral-radius profile define a continuous radial frame development with two physical boundary frames. Both spatial layouts evaluate that same stored scalar by independent radial midpoint frames and nested angular difference stencils. True donor functions supply both scalar boundary jets. The squared-support regularization and the near-half-turn affine interpolation are measured separately. Radial midpoint quadrature, angular differences and ordered normal-ball tests are finite. These quantities do not certify the full metric, true curvature, global tube or refinement.');save()
    except BaseException as e:
        doc.update(status='partial',traceback=traceback.format_exc(),error=repr(e));save();raise
    finally:
        print('REGISTERED_SCALAR_FINAL',json.dumps(s.spatial.plain({k:doc[k] for k in ('status','new_poisson','new_linear_programs','new_finite_steps','accepted','selected','inner_ns') if k in doc})),flush=True)
if __name__=='__main__':main()
