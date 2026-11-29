"""Public full-annulus fit against one common metric. Rebuild only the scientific fields used in this run."""
import argparse,hashlib,json,time
from collections import Counter,OrderedDict
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from r885_complete_named_scientific_operands import raw,sha,put,aid
from r925_nonrigid_mixed_harmonic_waist_and_asymmetric_cap import labels as spatial_labels
from r930_registered_cartesian_surface_and_full_orbit import metric,covariance
from r933_two_positive_area_inverses_and_physical_pullback import metric_rows
from r933_whole_area_world_and_shared_frozen_metric import controls

FAIL=(ArithmeticError,ValueError,np.linalg.LinAlgError)


class Budget(Exception):pass


def size(v):
    if isinstance(v,np.ndarray):return v.nbytes
    if isinstance(v,dict):return sum(size(x) for x in v.values())
    if isinstance(v,(tuple,list)):return sum(size(x) for x in v)
    return 96


class PublicRun:
    def __init__(self,seconds,cache_mb):
        self.start=time.monotonic();self.limit=seconds;self.cap=cache_mb*2**20
        self.cache=OrderedDict();self.bytes=0;self.calls=Counter();self.reuse=Counter();self.work=Counter()
        self.stack=[]
    def unit(self,kind,key,fn):
        token=(kind,sha(raw(key)))
        if token in self.cache:
            result,n=self.cache.pop(token);self.cache[token]=(result,n);self.reuse[kind]+=1;return result
        if time.monotonic()-self.start>self.limit:raise Budget(kind)
        begin=time.monotonic_ns();self.stack.append(0);self.calls[kind]+=1
        try:result=fn()
        finally:
            elapsed=time.monotonic_ns()-begin;child=self.stack.pop();self.work[kind]+=elapsed-child
            if self.stack:self.stack[-1]+=elapsed
        n=size(result)
        if n<=self.cap//3:
            while self.bytes+n>self.cap and self.cache:
                _,(_,nb)=self.cache.popitem(last=False);self.bytes-=nb
            self.cache[token]=(result,n);self.bytes+=n
        return result


def summary(raw_result):
    r=raw_result
    return dict(eta=r['eta'],rms=r['mean_square_merit'],geometry=r['peak_physical'],
        seams=r['peak_seam'],mu_over_nu=[float(np.min(r['actual_density_ratio'])),float(np.max(r['actual_density_ratio']))],
        min_jac=float(np.min(r['jacobian'])),fixed_target_spectrum_residual=float(r['identity_debits'][:,1].max()),
        area=r['area_rows'].tolist(),nonlinear_projection=r.get('projection',np.array([])).tolist(),
        shell=r['shell'])


def material_vector(W,O,phases):
    # y,alpha are the true orbit labels. Rotating a Cartesian surface by -beta
    # preserves its Gram, so the union of sampled alpha+beta measures every listed time.
    key=[W.tag(),O.id,list(phases)]
    def measure():
        t=O.y
        p=np.unique(np.remainder(np.concatenate([O.p+b for b in phases]),2*np.pi))
        r=W.orbit(t[:,None],p[None,:],0.)
        M=W.reference(t)
        cov,eigen=covariance(metric(r['six']),M['M'][:,None,:,:])
        real=metric_rows(r['six'],M['G'][:,None],M['F'][:,None],M['m'][:,None])
        v=O.measure_volume(W)
        ref=O.measure_volume(W.frozen)
        a=(v['actual_quadrature_area']-ref['actual_quadrature_area'])/ref['actual_quadrature_area']
        cols=[cov.ravel()/np.sqrt(cov.size),real['rows'].ravel()/np.sqrt(real['rows'].size),[a]]
        unprojected=v.get('unprojected',{}).get('difference',a)
        if 'independent_physical' in v:cols.append([v['independent_physical']['difference']])
        vec=np.concatenate(cols)
        if not np.isfinite(vec).all() or not np.isfinite(eigen).all() or not float(np.min(r['jacobian']))>0:
            raise ArithmeticError('invalid whole metric sample')
        peak=np.unravel_index(np.abs(eigen).argmax(),eigen.shape)
        return vec,float(unprojected),dict(eta=float(abs(eigen[peak])),signed=float(eigen[peak]),
            location=[float(t[peak[0]]),float(p[peak[1]])],rms=float(np.linalg.norm(vec)),
            jacobian=float(np.min(r['jacobian'])))
    return W.book.unit('public_annular_all_three_rows_of_this_fixed_metric',key,measure)


def signed(W,obs,phases,d,h,halvings):
    bad=[]
    for _ in range(halvings+1):
        try:
            up=W.shifted(d,h);lo=W.shifted(d,-h)
            a=[material_vector(up,O,phases) for O in obs];b=[material_vector(lo,O,phases) for O in obs]
            return np.concatenate([(x[0]-y[0])/(2*h) for x,y in zip(a,b,strict=True)]),float((a[0][1]-b[0][1])/(2*h)),h,bad
        except FAIL as ex:
            bad.append([h,str(ex)]);h*=.5
    raise ArithmeticError('two-sided field unavailable '+str(bad))


def step(J,r,gradient,base,method,weights):
    A=J*weights
    if method=='peak':
        i=np.argpartition(np.abs(r),-min(360,len(r)))[-min(360,len(r)):]
        P=A[i];t=r[i];ones=np.ones(len(i))
        z=linprog(np.r_[np.zeros(len(weights)),1.],A_ub=np.r_[np.c_[P,-ones],np.c_[-P,-ones]],
                  b_ub=np.r_[-t,t],bounds=[(-1.,1.)]*len(weights)+[(0,None)],method='highs')
        if not z.success:raise ArithmeticError(z.message)
        return weights*z.x[:-1]
    Aff=np.zeros(len(weights));N=np.eye(len(weights))
    if method=='area_tangent':
        g=gradient*weights;v=float(g@g)
        if v<=1.e-24:raise ArithmeticError('no measurable unconstrained physical-area derivative')
        Aff=-base*g/v;N-=np.outer(g,g)/v
    U,s,V=np.linalg.svd(A@N,full_matrices=False)
    if not np.isfinite(s).all() or s[0]<=0:raise ArithmeticError('degenerate current SVD')
    ridge=max(1.e-12,.01*s[0]);v=Aff-N@(V.T@((s/(s*s+ridge*ridge))*(U.T@(r+A@Aff))))
    return weights*v/max(1.,float(np.max(abs(v))))


def physical(W,obs,phases):
    return [summary(O.read(W,phases)) for O in obs]


def improves(after,before):
    return all(a['eta']<=b['eta']+1.e-12 and a['rms']<b['rms']-1.e-12 and
               a['geometry']<=max(1.e-10,b['geometry']) and a['seams']<=max(1.e-8,b['seams'])
               for a,b in zip(after,before,strict=True))


def write_meshes(W,O,phases,out,snapshot):
    folder=out/'meshes';folder.mkdir(exist_ok=True);result=[]
    for i,b in enumerate(phases):
        v=snapshot(W,O.y,O.p,b,O.order)
        X=np.ascontiguousarray(v['complete_six'][:,0,:],dtype='<f8')
        faces=np.zeros(len(v['triangles']),dtype=[('n','u1'),('idx','<i4',(3,))])
        faces['n']=3;faces['idx']=v['triangles']
        header=('ply\nformat binary_little_endian 1.0\nelement vertex '+str(len(X))+
            '\nproperty double x\nproperty double y\nproperty double z\nelement face '+str(len(faces))+
            '\nproperty list uchar int vertex_indices\nend_header\n').encode('ascii')
        payload=header+X.tobytes()+faces.tobytes()
        if len(payload)>=5_000_000:raise ValueError('mesh exceeds specified individual size')
        path=folder/('phase-'+str(i)+'.ply');path.write_bytes(payload)
        result.append(dict(phase=b,file=path.name,bytes=len(payload),sha256=hashlib.sha256(payload).hexdigest()))
    return result


def public_solver(cfg,path,model,observation,descriptor,certificate,snapshot,initial=None):
    book=PublicRun(cfg['seconds'],cfg['cache_mb']);out=Path(path);out.mkdir(exist_ok=True,parents=True)
    model_id=cfg['identity'];qmap={} if initial is None else dict(zip(map(tuple,initial['labels']),initial['q'],strict=True))
    area={};F=None;W=None;phases=None;obs=[]
    st=dict(model=model_id,seed=initial,mesh_eligible=False,stages=[],trials=[],accepted=[],operators=[],
            frames=[],continuous={},status='started',frozen=None,last=None)
    def save():put(out/'summary.json',st)
    def say(key,data):
        st[key].append(data);save()
    try:
        for i,lev in enumerate(cfg['levels']):
            rule=lev['fit_rule'];names=list(dict.fromkeys([*[k for k,v in qmap.items() if v],*spatial_labels(*lev['modes'])]))
            act=controls(rule['degrees'])
            d=descriptor(names,[qmap.get(k,0.) for k in names],[area.get(k,0.) for k in act],rule)
            if F is None:
                # Freeze at the explicit named unperturbed reference when a projected
                # third shape cannot bracket its physical area. Scientific errors stay visible.
                try:m=model(book,d);m.prepared()
                except FAIL as e:
                    st['initial_range_error']=str(e)
                    m=model(book,descriptor(names,np.zeros(len(names)),np.zeros(len(act)),rule));m.prepared()
                    d=m.desc
                F=m;st['frozen']=F.desc;st['frozen_sha256']=sha(raw(F.desc));save()
            W=model(book,d,F);obs=[observation(book,lev,h) for h in (False,True)]
            phases=np.linspace(0.,np.pi,lev['phase_count']).tolist()
            if phases[0]!=0. or phases[-1]!=np.pi:raise ValueError('incomplete physical phase interval')
            for it in range(lev['iterations']+1):
                before=physical(W,obs,phases);current=[material_vector(W,O,phases) for O in obs]
                st['last']=dict(level=i,it=it,d=W.desc,metrics=[z[2] for z in current],full=before);save()
                if it==lev['iterations'] or max(z['eta'] for z in before)<=lev['goal']:break
                r=np.concatenate([z[0] for z in current]);n=len(W.q)+len(W.area)
                cols=[];gradient=[];steps=[]
                for j,direction in enumerate(np.eye(n)):
                    if cfg.get('jacobian')=='analytic':
                        from r935_full_physical_coordinate_and_frozen_metric_linearization import full_column
                        col=full_column(W,obs,phases,direction)
                        v,g=col['column'],col['unprojected_area']
                        methods=dict(type='analytic',hard=col['hard'],physical_root_change=col['physical_root_change'],
                                     density_root_change=col['surrogate_root_change'])
                    else:
                        v,g,h,bad=signed(W,obs,phases,direction,cfg['column_step'],cfg['halvings'])
                        methods=dict(type='signed',step=h,failures=bad)
                    cols.append(v);gradient.append(g);steps.append(methods)
                J=np.stack(cols,axis=1);sv=np.linalg.svd(J,compute_uv=False)
                if not np.isfinite(sv).all() or not len(sv) or sv[0]<=0:raise ArithmeticError('invalid entire physical derivative')
                checks=[]
                for seed in cfg['seeds']:
                    d=np.random.default_rng(seed).normal(size=n);d/=np.linalg.norm(d)
                    h=cfg['check_step'];errs=[]
                    for k in range(3):
                        z,_,h,_=signed(W,obs,phases,d,h,cfg['halvings'])
                        delta=z-J@d
                        errs.append([float(h),float(np.linalg.norm(delta)/max(1.,np.linalg.norm(z))),float(np.max(abs(delta)))])
                        if errs[-1][1]<=cfg['direction_tol']:break
                        h*=.25
                    checks.append(errs)
                say('operators',dict(level=i,it=it,dim=list(J.shape),spectrum=sv.tolist(),two_grid_checks=checks,steps=steps))
                if not all(min(y[1] for y in x)<=cfg['direction_tol'] for x in checks):break
                weights=np.r_[np.full(len(W.q),lev['shape_width']),np.full(len(W.area),lev['coord_width'])]
                accepted=False
                for method in cfg['methods']:
                    try:v=step(J,r,np.asarray(gradient),current[0][1],method,weights)
                    except FAIL as e:say('trials',dict(level=i,it=it,method=method,error=str(e)));continue
                    for fraction in cfg['fractions']:
                        trial=W.shifted(v,float(fraction))
                        try:
                            scored=[material_vector(trial,O,phases)[2] for O in obs]
                            if any(z['rms']>=c[2]['rms'] or z['eta']>o['eta']+1.e-12 for z,c,o in zip(scored,current,before,strict=True)):
                                full=None;take=False
                            else:full=physical(trial,obs,phases);take=improves(full,before)
                            record=dict(level=i,it=it,method=method,fraction=fraction,metrics=scored,complete=full,accepted=take)
                        except FAIL as e:record=dict(level=i,it=it,method=method,fraction=fraction,error=str(e));take=False
                        say('trials',record)
                        if take:
                            W=trial;say('accepted',dict(level=i,it=it,method=method,fraction=fraction,d=W.desc));accepted=True;break
                    if accepted:break
                if not accepted:break
            before=physical(W,obs,phases)
            qmap=dict(zip(W.labels,W.q,strict=True));area=dict(zip(W.control,W.area,strict=True))
            qual=(all(o['eta']<=lev['goal'] and o['geometry']<=1.e-10 and o['seams']<=1.e-8 and
                      o['min_jac']>0 for o in before))
            st['mesh_eligible']=bool(qual)
            if qual or i==len(cfg['levels'])-1:
                st['frames']=write_meshes(W,obs[-1],phases,out,snapshot);save()
            say('stages',dict(level=i,score=before,material=st['frozen_sha256'],q=W.desc,goal=lev['goal']))
            if qual or i==len(cfg['levels'])-1:
                certificate(book,obs[-1],W,Q(str(lev['goal'])),st['continuous'].setdefault(str(i),{}),save,
                            cfg['interval_cells'],bool(qual))
        st['status']='completed specified finite search'
    except Budget as e:st['status']='public runtime budget reached at '+str(e)
    except FAIL as e:st['status']='scientific operand unresolved: '+str(e)
    finally:
        st['work_ns']=dict(book.work);st['evaluations']=dict(book.calls);st['cache_hits']=dict(book.reuse)
        st['seconds']=time.monotonic()-book.start
        st['exact_isometry_established']=False
        save();digest=hashlib.sha256((out/'summary.json').read_bytes()).hexdigest()
        print(model_id,st['status'],'output_sha256',digest,flush=True)
        if st['last']:
            print('current metrics',json.dumps(st['last']['metrics']),flush=True)
    return st


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True)
    ap.add_argument('--seed-json',type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes())
    from r933_whole_area_world_and_shared_frozen_metric import World,source_descriptor
    from r933_measured_area_and_three_gram_on_the_complete_physical_family import Observations
    from r933_complete_shared_area_metric_and_sphere_cover import run
    from r930_complete_marked_whole_sphere_and_contacts import snapshot
    initial=cfg.get('initial')
    if args.seed_json:
        z=json.loads(args.seed_json.read_bytes());initial=z['current']['candidate']
    public_solver(cfg,cfg['output'],World,Observations,source_descriptor,run,snapshot,initial)


if __name__=='__main__':main()
