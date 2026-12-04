"""Finish only the two independent material-coordinate surfaces after the paid four-step fit."""
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.linalg import lstsq
import r938_vary_the_full_spindle_position_and_two_inverse_material_coordinates_on_one_fixed_metric as gauge
import r938_read_the_two_saved_mirror_layers_and_fit_a_complete_spindle_surface_with_both_interior_mirrors_free as parent

release=gauge.rel
prev=release.prev
Q=release.Q

def exact_bound(labels,z):
    # Deliberately use Python scalars throughout, including all padded zero coefficients.
    knots=[Fraction.from_float(float(t)) for t in labels.spline.t]
    nr,nm,_=labels.shape
    c=z.reshape(labels.shape)
    def at(i,m,col):
        return Fraction.from_float(float(c[i-3,m,col])) if 3<=i<3+nr else Fraction(0)
    result=[]
    for col in range(2):
        r=max(sum(abs(3*(at(i+1,m,col)-at(i,m,col))/(knots[i+4]-knots[i+1])) for m in range(nm))
              for i in range(nr+5))
        u=max(sum(abs(at(i,m,col))*int(labels.k[m,col]) for m in range(nm)) for i in range(nr+6))
        result.append(r+u)
    return max(result)

def new_sites(spec,op,old,detail):
    s,u=parent.sites(spec,op,old,detail)
    return np.unique(np.r_[s,op['world_targets_s']]),np.unique(np.r_[u,op['world_targets_u']])

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','parent','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['operator'];out=args.out
    out.mkdir(exist_ok=True,parents=True);start=time.perf_counter_ns()
    doc=dict(status='enter',old_axis_solves=0,repeated_old_LP=0,repeated_old_amplitudes=0,new_donor_solves=0,seeds=[],steps=[],held=[])
    def save():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False,default=prev.jsonvalue)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        loc=lambda i:args.parent/cfg['files'][i].get('as_name',cfg['files'][i]['name'])
        for i,pin in enumerate(cfg['files']):
            with loc(i).open('rb') as f:
                if loc(i).stat().st_size!=pin['bytes'] or hashlib.file_digest(f,'sha256').hexdigest()!=pin['sha256']:
                    raise ValueError('Stored input identity changed: '+pin['name'])
        with np.load(loc(2),allow_pickle=False) as z:axes={k:z[k].copy() for k in z.files}
        radius=prev.FixedRadius(json.loads(str(axes['rational_radius_definition'])))
        L=float(axes['L']);H=float(axes['height'])
        if radius.knots[-1]!=Fraction.from_float(L):raise ValueError('Different rational and physical endpoint')
        summary=json.loads(loc(3).read_bytes());rec=summary['fixed_input'];P=rec['final_radius'];R=rec['working_ball']
        oldrep=json.loads(loc(8).read_bytes())
        if (oldrep['fixed_input']!=rec or oldrep['status']!='complete_two_independent_world_reads'
                or oldrep['fixed_length_ray']!=op['frozen_ray'] or rec['length']!=L or rec['pole_height']!=H):
            raise ValueError('Different previous complete position or metric')
        with np.load(loc(5),allow_pickle=False) as z:
            coeff=z['control'].copy()
        old=[]
        for i in (6,7):
            with np.load(loc(i),allow_pickle=False) as z:row={k:z[k].copy() for k in z.files}
            if not np.array_equal(row['control'],coeff):raise ValueError('Mismatched physical holding state')
            old.append(row)
        doc.update(fixed_input=rec,spindle_trace_interval_read=oldrep['true_spindle_six'],
            previous_source_saved=True);save()
        with np.load(loc(0),allow_pickle=False) as z:
            cf=z['shoulder_primary_coefficients'][-1].copy();lower=z['six_at_labels'].transpose(1,0,2,3).copy()
        with np.load(loc(1),allow_pickle=False) as z:
            cap,ruled=prev.root.prior.receiver(z);upper=z['physical_covered_cap_six'].copy();labels=z['material_u'].copy()
        end=ruled.jet((P-cap.P)/cap.v,labels,arrival=True)[0]
        with np.load(loc(4),allow_pickle=False) as z:
            E=end.copy();E[0,0,:,2]+=H-cap.H
            if np.max(abs(E-z['nine']))>1e-10 or not np.array_equal(z['u'],labels):raise ValueError('Changed frozen receiving rim')
        keep=np.linspace(cap.P,.75,19)<P
        upper=np.concatenate((upper[:,:28],upper[:,28:][:,keep],prev.root.prior.parent.six(end)[:,None,::2]),axis=1)
        waist=prev.root.prior.parent.prev.relief.Waist(cfg['design'],160)
        body=prev.SelectedRim(P,prev.carrier.geom.lift.MirrorLift(axes),cf,waist,cap,ruled,(lower,upper),op,{})
        with np.load(loc(9),allow_pickle=False) as file:
            orig_control=file['control'].copy();pair=file['profile'].copy()
        saved=json.loads(loc(10).read_bytes())
        if saved['fixed_input']!=rec or saved['profile']!=pair.tolist() or saved['status']!='complete_two_independent_world_reads':
            raise ValueError('Different released shape')
        rims=release.TwoRims(body,L,op)
        restored_options=dict(op,radial_scales=[float(pair[1])])
        src=release.Return(old[1],rims,restored_options)
        old_spline=release.radial_space(L,op['release_breaks']);new_spline=release.radial_space(L,op['world_breaks'])
        lab=gauge.Labels(L,op['label_breaks'],op['label_modes'])
        fast=gauge.Radius(radius)
        if max(abs(float(fast(np.array([t]))[0][0])-radius(float(t))) for t in old[1]['s'])>3e-13:
            raise ValueError('Changed fixed meridian in coordinate reader')
        donors=[(lower,0.),(upper,H-cap.H)]
        short=release.real.FixedMaterial.donor_cloud([(w[:,::2,::3],a) for w,a in donors],H)
        full=release.real.FixedMaterial.donor_cloud(donors,H)
        def shape_at(s,u,hard):
            source=release.Released(s,u,fast(s)[0],src.position(s,u,*pair),old_spline,op['release_modes'],hard,H)
            return release.Released(s,u,fast(s)[0],source.surface(orig_control),new_spline,op['world_modes'],hard,H)
        def build(spec,detail,hard):
            a,b=new_sites(spec,op,old[1]['s'],detail)
            return gauge.Coupled(shape_at(a,b,hard),lab,fast)
        with np.load(loc(12),allow_pickle=False) as f:
            z=f['control'].copy();dw=int(f['shape_columns'])
            if not np.array_equal(f['profile'],pair) or float(f['length'])!=L or float(f['height'])!=H:
                raise ValueError('Different selected immersed annulus')
        saved_run=json.loads(loc(13).read_bytes())
        if (saved_run['status']!='failed' or len(saved_run['steps'])!=4 or len(saved_run['seeds'])!=4
                or sum(len(t['trials']) for t in saved_run['steps'])!=20 or 'OverflowError' not in saved_run['error']
                or dw!=saved_run['physical_columns'] or saved_run['label_columns']!=lab.n
                or not np.array_equal(z,np.asarray(saved_run['steps'][-1]['selected']))
                or len(z)!=dw+lab.n):
            raise ValueError('The saved final controls are not the paid four-step result')
        doc.update(inherited_run=47274797934,inherited_counts=dict(seeds=4,steps=4,trials=20),
            repeated_warm_solve=0,repeated_source_replay_grid=0,repeated_new_LP=0,repeated_new_trials=0,
            profile=pair.tolist(),fixed_input=rec,physical_columns=dw,label_columns=int(lab.n),
            inherited_merit=saved_run['steps'][-1]['merit'],inherited_replay_six=saved_run['replay_six']);save()
        exact=exact_bound(lab,z[dw:])
        fp_bound=float(lab.bound(z[dw:]))
        if abs(float(exact)-fp_bound)>2e-12:raise ValueError('Certificate failed to reproduce its floating diagnostic')
        doc['exact_global_register_derivative_bound']=str(exact);save()
        if exact>=1:raise ValueError('Final finite coordinate map fails global injectivity')
        # One set of original labels chosen independently of the optimized coordinates.
        fixed=np.array(op['fixed_material_points']);xt,xa,V=lab.invert(fixed[:,0],fixed[:,1],z[dw:])
        point=[]
        for i in range(len(fixed)):
            G=shape_at(xt[i:i+1],xa[i:i+1],short)
            point.append(G.surface(z[:dw])[:,0,0])
        fixedW=gauge.material_six(np.stack(point,axis=1),V)
        doc.update(exact_global_register_derivative_bound=str(exact),fixed_material_read=[
            dict(s=float(s),u=float(u),physical_t=float(t),physical_alpha=float(a),six=W.tolist())
            for (s,u),t,a,W in zip(fixed,xt,xa,fixedW.transpose(1,0,2),strict=True)]);save()
        for i,spec in enumerate(op['held']):
            g=build(spec,op['held_detail'][i],full);stat,_,W=g.inspect(z,R,False,op)
            V=lab.jet(g.s,g.u,z[dw:]);MW=gauge.material_six(W,V)
            end_diff=[np.max(np.linalg.norm(MW[:,idx]-prev.root.prior.parent.six(d),axis=-1),axis=1).tolist()
                      for idx,d in zip((0,-1),body.ends(g.u),strict=True)]
            err=float(max(map(max,end_diff)))
            if err>1e-7:raise ValueError('Full calculated material jets at a seam changed')
            reg=dict(seams=end_diff,radial=len(g.s),angles=len(g.u),maximum_seam_error=err)
            obj=prev.root.prior.archive(out/('new-spindle-world-and-material-%d.npz'%i),t=g.s,alpha=g.u,material_s=V[0,...,0],
                material_u=V[0,...,1],physical_six=W,material_six=MW,control=z,shape_columns=dw,length=L,height=H)
            doc['held'].append(dict(registered=reg,physical=stat,archive=obj));save()
        doc.update(status='complete_inverse_label_and_world_position',scope='One fixed meridian metric and two globally single-valued degree-one coordinate functions with exact identity boundary two-jets. World and material six-jets are derived from the same position. The two holding grids consist of registered material points. An additional set of prespecified original labels is inverted explicitly. Whole shape, rolling and metric scores are numerical partial samples.');save()
    except Exception as e:
        doc.update(status='failed',error=repr(e),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
