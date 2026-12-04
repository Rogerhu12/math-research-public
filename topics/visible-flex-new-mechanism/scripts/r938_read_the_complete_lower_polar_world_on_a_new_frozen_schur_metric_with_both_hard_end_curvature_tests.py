"""Read one complete spatial carrier on independently selected rotational metrics and recheck the hard circumference and turn conditions."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from flint import ctx
import r938_select_a_complete_rotational_lapse_and_squared_radius_from_the_schur_intervals_of_a_lower_polar_annulus as fit
import r938_enclose_the_gauss_budget_and_both_true_latitude_means_on_either_schur_fitted_polar_metric as cert
import r938_enclose_the_common_pole_height_of_the_extended_shoulder_from_registered_clairaut_lengths_and_both_spatial_end_turns as through


def main(cfg,src,out):
    op=cfg['operator'];ctx.prec=144
    def load(k):
        path=src/k['name']
        if path.stat().st_size!=k['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest()!=k['sha256']:
            raise ValueError('An original complete field changed')
        return np.load(path)
    with load(op['parent_world']) as z:
        d={k:z[k] for k in ['parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights']}
        extension,q,ret=(float(z[k]) for k in ('extension','hyperbolic_q','return_at'))
    old=through.extended.Radius(through.profiles.Model(d),extension,q,ret)
    b,q,h,H,L=d['parameters'][:5]
    metric=fit.Metric(old,op['knots']);sources=[];heights=[];xy=[]
    for spec in op['worlds']:
        with load(spec) as z:
            x=z['material_x_jet'][0];a=z['material_u_jet'][0];W=z['material_six']
            sources.append(fit.Sample(metric,x,W));heights.append(float(z['pole_height']))
            xy.append((x,a,W[0]))
    if heights[0]!=heights[1]:raise ValueError('The two layouts read different cap poses')
    doc=dict(old_height=float(H),height=heights[0],initial=[s.report(metric) for s in sources],steps=[],hard=[])
    doc['any_diagonal_metric_pointwise_floor']=[]
    for sample,(_,angle,_) in zip(sources,xy):
        sine_error=abs(sample.F)/np.sqrt(sample.E*sample.G)
        idx=int(np.argmax(sine_error))
        doc['any_diagonal_metric_pointwise_floor'].append(dict(relative_error=float(sine_error[idx]),
            material_x=float(sample.x[idx]),material_u=float(angle[idx])))
    def save():(out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def emit(name,z):print('SCHUR_ROTATIONAL_METRIC',name,json.dumps(z,allow_nan=False),flush=True)
    # Keep one layout entirely held while fitting both radial functions.
    doc['original_certificate']=cert.read(metric,(b,q,h),op['depth'])
    emit('original',dict(metric=doc['initial'],hard=doc['original_certificate'],diagonal_floor=doc['any_diagonal_metric_pointwise_floor']));save()
    chk=np.unique(np.r_[np.linspace(old.xh,1,311),old.rk])
    off0,C0=metric.curvature_rows(chk,0);off1,C1=metric.curvature_rows(chk,1)
    rng=np.random.default_rng(5321);direction=rng.normal(size=metric.n);direction/=np.linalg.norm(direction)
    err=[]
    for axis,C in enumerate((C0,C1)):
        eps=3e-7
        metric.co[axis]+=eps*direction;p=metric.fields(chk)[-1]
        metric.co[axis]-=2*eps*direction;m=metric.fields(chk)[-1];metric.co[axis]+=eps*direction
        err.append(float(np.max(abs((p-m)/(2*eps)-C@direction))))
    metric.co[:]=0;doc['curvature_columns']=err
    if max(err)>3e-6:raise ValueError('The actual reference curvature derivative did not reproduce its affine row')
    tried=set()
    for axis in op['stages']:
        key=(axis,metric.co.tobytes())
        if key in tried:continue
        tried.add(key)
        row=fit.stage(metric,sources[:1],axis,op)
        row['held']=sources[1].report(metric);doc['steps'].append(row);save();emit('step',row)
    doc['final_certificate']=cert.read(metric,(b,q,h),op['depth'])
    emit('certificate',doc['final_certificate'])
    x=np.unique(np.r_[np.linspace(0,1,1401),metric.rk]);j,ratio,P,lam,v,K=metric.fields(x)
    def archive(name,**values):
        f=out/name;np.savez_compressed(f,**values)
        return dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    doc['clock']=archive('complete-rotational-clock-of-the-lower-registered-polar-annulus.npz',
        knots=metric.knots,coefficients=metric.co,x=x,area_control=j,squared_radius_ratio=ratio,P=P,lapse=lam,
        radial_slope=v,gauss_curvature=K,pole_height=heights[0],parent_radius_sha256=op['parent_world']['sha256'],
        physical_sources=[w['sha256'] for w in op['worlds']])
    doc['final']=[s.report(metric) for s in sources]
    doc['total_free_arclength']=metric.travel(0,32)[0]
    emit('final',dict(measures=doc['final'],arc=doc['total_free_arclength'],clock=doc['clock']))
    # Both true curvature signs, each endpoint's actual position and frame, and the new nonconstant lapse are paid together.
    if np.max(abs(metric.co))<1e-13:
        doc['status']='original reference retained';save();return
    old_travel=through.travel
    try:
        through.travel=lambda obj,c,order:metric.travel(c,order)
        class Adapter:
            xh=old.xh
            def p(self,x):
                j,q,p,lam,v,K=metric.fields(np.asarray(x));return p,v,K*p
        rim=through.HardRim(src/op['ends'][-1]['name']);M=Adapter()
        pp=min(M.p(M.xh)[0],M.p(1.)[0])
        for radius in op['tube_radii']:
            ans=through.cut(M,b,h,heights[0],h*q,rim,np.asarray(op['slope_fractions'])*pp,1/radius,
                [heights[0],1.58,1.62,1.65],op['tilt_stride'],op['tilt_order'],out,str(len(doc['hard'])))
            doc['hard'].append(ans);save();emit('hard',ans)
    finally:through.travel=old_travel
    doc['status']='complete';save()

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
