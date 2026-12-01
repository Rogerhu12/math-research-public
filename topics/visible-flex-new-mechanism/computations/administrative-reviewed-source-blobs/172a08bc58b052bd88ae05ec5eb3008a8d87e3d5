"""True finite-ring fifth work on three same-width refinements, with the pole and its complement stored separately."""
import argparse
import json
from pathlib import Path
from time import monotonic_ns

import mpmath as mp
import numpy as np

from r935_analytic_scaled_ring_and_the_two_primary_meridian_controls import RingGrid
from r935_real_fifth_projection_and_deflated_secondary_mode_on_the_scaled_ring import Fifth


def precise_eigen(grid,j,idx,bits):
    # Sturm bisection of exactly the binary tridiagonal used for this measured shape.
    with mp.workprec(bits):
        diag=list(map(lambda a:mp.mpf(float(a)),grid.diagonal(j)))
        b=mp.mpf(float(grid.off[0]))**2
        def count(x):
            a=diag[0]-x;cnt=int(a<0)
            for d in diag[1:]:
                if a==0:a=-mp.power(2,-bits+12)
                a=d-x-b/a;cnt+=a<0
            return cnt
        val=mp.mpf(float(grid.mode(j,idx)[0]));h=mp.mpf('0.00001')
        while count(val-h)>idx or count(val+h)<=idx:h*=2
        lo=val-h;hi=val+h
        for _ in range(bits-20):
            mid=(lo+hi)/2
            if count(mid)<=idx:lo=mid
            else:hi=mid
        return [mp.nstr(lo,35),mp.nstr(hi,35)]


def measure(g,par,idx,pair,eps,which,opt,axis,held_ray=None):
    g.apply_ring(par,pair,eps,opt['sharpness'],True)
    f=Fifth(g,opt['angles'],[3,13,5],idx);works=f.data([5])
    ev={str(j):precise_eigen(g,j,i,opt['precision']) for j,i in zip((3,13,5),idx)}
    base=dict(parameters=par.tolist(),mode_indices=idx,center_columns=pair,
              measured_discrete_eigenvalues=ev,mean=works['mean'],traceless=works['traceless'],
              reciprocity=works['quartic_reciprocity'],roots=[(r['x'],r['s']) for r in works['roots']])
    if held_ray is not None:
        xx,qq=held_ray
        base['same_physical_affine_metric_and_mixed_ratio']=f.on_ray(dict(x=xx,s=qq*qq),axis,float(ev['5'][0]),fixed_q=qq)
    if not works['roots']:return dict(**base,unresolved='no admissible mixed ray')
    if which is None:
        ray=min(works['roots'],key=lambda r:abs(r['x']))
    else:
        ray=min(works['roots'],key=lambda r:abs(r['x']-which[0])/(1+abs(which[0]))+
                                            abs(r['s']-which[1])/max(which[1],.002))
    v=f.on_ray(ray,axis,float(ev['5'][0]))
    return dict(**base,actual_ray=v)


def run(cfg,old,eps,axis,out):
    begin=monotonic_ns();excluded=0;opt=cfg['ring']
    doc=dict(identity=cfg['identity'],eps=eps,axis=axis,static=cfg['static'],grids=[],status='restoring')
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def save():
        doc['exclusive_science_ns']=monotonic_ns()-begin-excluded
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,separators=(',',':'),allow_nan=False)+'\n')
            p.replace(out/'summary.json')
        io(write)
    def emit(kind,v):io(lambda:print('OCTIC_RING_FIFTH',eps,axis,kind,v,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True))
    prev=None;ids=pair=None;which=None;freeze=None
    try:
        for n,L in opt['levels']:
            g=RingGrid(old,cfg,n,L)
            if ids is None:ids,pair=g.base_indices()
            datum=dict(count=n,length=L,states=[],same_side_brackets=[])
            doc['grids'].append(datum)
            if freeze is not None:
                parent=measure(g,np.array(freeze['parameters']),ids,pair,eps,which,opt,axis,held_ray=freeze['signed_ray'])
                datum['previous_level_input']=freeze
                datum['unchanged_circular_profile_recomputed_quartic_and_separate_held_affine_metric']=parent
                emit('unchanged coefficients reread',dict(n=n,lambda5=parent['measured_discrete_eigenvalues']['5'],
                     recomputed_fifth=parent.get('actual_ray',{}).get('fifth'),
                     unchanged_physical_metric_fifth=parent.get('same_physical_affine_metric_and_mixed_ratio',{}).get('fifth')))
            epar=np.array([0.,0.,np.pi/(2*np.sqrt(24.))]) if prev is None else prev.copy()
            def point(target,seed):
                par,fit=g.solve_ring(ids,pair,eps,target,seed.copy(),opt)
                rec=dict(fit=fit)
                if fit['norm']<opt['measurement_tolerance']:
                    rec['measured']=measure(g,par,ids,pair,eps,which,opt,axis)
                datum['states'].append(rec);save()
                r=rec.get('measured',{}).get('actual_ray',{})
                emit('one actual fixed shape',dict(n=n,target=target,parameters=par.tolist(),x=r.get('x'),
                     norm=fit['norm'],lambda5=r.get('eigenvalue'),fifth=r.get('fifth'),
                     cubic5=r.get('projections',{}).get('5')))
                return par,r
            p0,v=point(0.,epar);prev=p0.copy()
            if not v:
                freeze=dict(parameters=p0.tolist(),signed_ray=None,origin='same level zero target without admissible ray')
                datum['preferred_for_next_grid']=freeze
                save();continue
            which=(v['x'],v['q']**2)
            work=v['fifth'];reg=work['regular']
            prediction=None if abs(reg)<1.e-25 else -work['numerator']/reg
            datum['projected_detuning']=prediction
            targets=[-opt['outer'],opt['outer']]
            if prediction is not None and np.isfinite(prediction) and prediction!=0:
                for h in (.1,1.,10.):
                    t=np.sign(prediction)*min(abs(prediction)*h,opt['outer'])
                    if all(abs(t-u)>1.e-15 for u in targets):targets.append(float(t))
            freeze=dict(parameters=p0.tolist(),signed_ray=[v['x'],v['q']],origin='same level zero target')
            states=[]
            for tar in targets:
                pp,r=point(tar,p0)
                if r:states.append((r['eigenvalue'],r['fifth']['pole_subtracted_product'],pp,r))
            for a,b in zip(sorted(states,key=lambda u:u[0]),sorted(states,key=lambda u:u[0])[1:]):
                if a[0]*b[0]<=0 or a[1]*b[1]>=0:continue
                iv=dict(measured_eigenvalues=[a[0],b[0]],product_faces=[a[1],b[1]],
                        physical_parameters=[a[2].tolist(),b[2].tolist()])
                datum['same_side_brackets'].append(iv)
                if abs(a[1])+abs(b[1])>0:
                    tar=(a[0]*abs(b[1])+b[0]*abs(a[1]))/(abs(a[1])+abs(b[1]))
                    pp,r=point(tar,(a[2]+b[2])/2)
                    if r:
                        iv['interpolated_actual_state']=r
                        freeze=dict(parameters=pp.tolist(),signed_ray=[r['x'],r['q']],origin='same level interpolated state')
            if not datum['same_side_brackets']:
                pool=[a for a in states if a[3]['fifth']['full'] is not None]
                if pool:
                    picked=min(pool,key=lambda x:abs(x[3]['fifth']['full']))
                    freeze=dict(parameters=picked[2].tolist(),signed_ray=[picked[3]['x'],picked[3]['q']],
                                origin='same level smallest finite absolute work')
            datum['preferred_for_next_grid']=freeze
            emit('same-side data',dict(n=n,prediction=prediction,brackets=datum['same_side_brackets']))
            save()
        doc['status']='all assigned scale-preserving grid comparisons returned'
    finally:
        save();io(lambda:print('OCTIC_RING_FIFTH_EXCLUSIVE_NS',eps,axis,doc['exclusive_science_ns'],flush=True))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('config','static','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--eps',type=float,required=True);p.add_argument('--axis',type=int,choices=(-1,1),required=True)
    a=p.parse_args();run(json.loads(a.config.read_text()),json.loads(a.static.read_text()),a.eps,a.axis,a.out)
