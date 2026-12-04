"""Read continuous circle maxima, their physical-height inverse, and the first actual two-jet restoration on the admitted wide hard pair."""
import argparse
import hashlib
import json
from pathlib import Path
import time
import numpy as np
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as prev
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as C
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as J

def test_chart(model,ends,L,n):
    u=S.tau*(np.arange(n)+.39)/n;out=[]
    for side in (0,1):
        _,_,y,_,_=prev.pull(model,np.full(n,side),u,None);h=S.sample(ends[side],u)
        normalized=y/np.array([1,L,1,L*L,L,1])[:,None,None]
        out.append([float(np.max(np.linalg.norm(v-w,axis=1))) for v,w in zip(normalized,h)])
    return out
def add_thin_spans(model,halfwidth,core,n):
    pts=np.r_[0.,core*np.array([.05,.2113248654,.5,.7886751346,.96,1.]),halfwidth*np.array([.12,.2113248654,.5,.7886751346,.96,1.])]
    vals=[];u=S.tau*(np.arange(n)+.17)/n
    for s in np.unique(np.r_[pts,1-pts]):
        _,_,(p,t,v,tt,tu,uu),_,_=prev.pull(model,np.full(n,s),u,None)
        c=np.cross(v,t);area=np.linalg.norm(c,axis=1);nn=c/np.maximum(area,1e-18)[:,None]
        E=S.dot(t,t);F=S.dot(t,v);G=S.dot(v,v);d=np.maximum(area**2,1e-32)
        A,M,B=[-S.dot(nn,q) for q in (tt,tu,uu)];h=(A*G-2*M*F+B*E)/(2*d);K=(A*B-M*M)/d
        vals.append([float(s),float(np.min(area)),float(np.max(abs(h)+np.sqrt(np.maximum(0.,h*h-K)))),
                    float(np.max(np.linalg.norm(p,axis=1))),float(np.min(p[:,2]-model.r*np.abs(nn[:,2])))])
    return vals
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    ap=ap.parse_args();cfg=json.loads(ap.config.read_bytes());o=cfg['operator'];out=ap.out;out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    doc=dict(status='entered',actual=[],previous_lp_repeats=0,old_support_trial_repeats=0,new_shape_fits=0,counts={})
    def save():
        doc['inner_ns']=time.perf_counter_ns()-t0;prev.write_json(out/'summary.json',doc)
    def read(group,key):
        pin=cfg[group][key];path=ap.input/group/pin['name'];b=path.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Changed parent member')
        if path.suffix=='.json':return json.loads(b)
        with np.load(path,allow_pickle=False) as N:return {z:N[z] for z in N.files}
    def file(name,**fields):
        p=out/name;np.savez_compressed(p,**fields);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=read('port','selected');old=read('direct','summary');seed=read('direct','state')
        z=next(s for s in old['stages'] if s['model']=='entropy' and s['height']==o['height'])
        if old['seed']!=cfg['port']['selected'] or z['controls']!=cfg['direct']['state'] or old['counts']!={'new_lp':12,'new_fractions':36,'new_exact_entropies':2}:raise ValueError('Different preceding exact spatial seed')
        r=old['auxiliary_radius'];L=o['material_length'];dh=o['height']-float(D['height']);D['height']=np.array(o['height'])
        D['rim'][1,0,0,2]+=dh;D['disk_nodes'][:,0,0,2]+=dh
        if not np.array_equal(seed['rim'],D['rim']):raise ValueError('Different retained hard secants')
        ends=D['rim'];hard=prev.cloud(D,o['hard_angles'])
        base=type('Base',(),dict(r=r,rims=[S.Rim(z,r,o['boundary_angles']) for z in ends]))()
        circles=[C.Circle(z,r,o['circle_nodes'],o['stationary_grid']) for z in ends]
        doc.update(parent_support=z['controls'],both_hard_rims=cfg['port']['selected'],height=o['height'],r=r,status='constructing')
        common=None
        for j,recipe in enumerate(o['recipes']):
            raw=C.Model(base,circles,recipe);level=C.LevelChart(raw)
            record=dict(recipe=recipe,fields=[],errors=[]);doc['actual'].append(record);save()
            def measure(name,model):
                nonlocal common
                section=dict(chart=name,held=[],control=(model.info if hasattr(model,'info') else {}))
                record['fields'].append(section);save()
                section['true_finite_boundary_six']=test_chart(model,ends,L,o['hard_angles'])
                for i,lay in enumerate(o['held']):
                    measured,field=prev.read(model,None,hard,lay,True,common)
                    if common is None:common=field['fraction'],field['reference_A'],field['reference_G']
                    measured['file']=file('wide-registered-circle-%d-%s-%d.npz'%(j,name,i),**field)
                    section['held'].append(measured);save()
                if isinstance(model,J.Splice):
                    section['independent_short_collar_curvature_rows']=add_thin_spans(model,model.width,model.width*model.ratio,o['thin_angles'])
                    section['final_traces']=file('wide-circle-splice-%d.npz'%j,hard=ends,width=model.width,relative_core=model.ratio,
                      angular_width=model.world.angle_width,L=L,radial_controls=np.stack([b.c for b in model.world.speed]),
                      twist_controls=np.stack([k.c for k in model.world.twist]),register_knots=model.world.twist[0].t,
                      trace_knots=model.diff[0][0].t,differences=np.asarray([[a.c for a in side] for side in model.diff]))
                doc['counts'][name]=doc['counts'].get(name,0)+1;save()
            measure('direct_normal',raw);measure('true_height',level)
            try:
                reg=J.Registered(level,ends,L,o['register_angles']);measure('registered_height',reg)
                splice=J.Splice(reg,ends,o['register_angles'],o['width'],o['relative_core']);measure('true_second_jet',splice)
            except ValueError as error:
                record['errors'].append(repr(error))
            record['stationary_branch_checks']=raw.stats;record['worst_numeric_height_inverse_residual']=level.error;save()
        doc.update(status='complete',scope='Every reported spline/compact maximum uses the retained finite hard fields and tracks the stationary maximizing branches on the sampled charts. A global uniqueness or tie-resolution verification is still required for the entire continuous realization. A height jump would invalidate the numerical inverse in that cell. All ordered finite ball penetrations include the hard lower circle and sampled disk, and exclude the full protected shoulder. The ring-RMS rotational clock is a new stand-alone numerical comparison.')
        save()
    except BaseException as exc:doc['status']='failure';doc['error']=repr(exc);save();raise
if __name__=='__main__':main()
