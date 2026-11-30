"""Change the angular registration on real H37, then repair its circle lengths and complete spatial field on the same metric."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import signature
from r935_move_oblique_middle_lines_on_the_retained_rounded_annulus import restore,FreeShell,proposals
from r935_positive_saved_latitude_arclength_and_fixed_metric_circumferences import LatitudeArc,length_reading
from r935_actual_clocked_shell_and_shapes_that_change_its_latitude_lengths import Clocked,alignment_screens,physical_grid,paired,length_columns
from r935_compact_cartesian_patches_on_the_independent_static_annulus_peaks import sites
from r935_change_the_rounded_closed_annulus_on_its_budgeted_rotational_metric import MeasuredShell
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import measure
from r935_shared_material_chords_across_all_observed_rotations import extremal
from r935_round_sphere_trace_and_force_for_the_retained_tilted_annulus import force_step
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,write_mesh,weld
from r935_separated_upright_disk_and_swept_circular_annulus import hard
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


def main(args):
    cfg=json.loads(args.config.read_text());old=json.loads((args.parent/'summary.json').read_text())
    routes=json.loads((args.parent/'routes.json').read_text())['routes'];desc=old['reference']['descriptor'];target=old['reference']['sha256']
    if signature(desc)!=target or target!=cfg['frozen_target']:raise ValueError('mismatched frozen parent')
    q0=np.array(old['controls']);ref=np.array([float.fromhex(s) for s in desc['coefficients_hex']])
    book=Ledger();P=book.call('restore the ten-step physical surface and its fixed rotation metric',lambda:restore(desc['body'],routes))
    count=sum('accepted_controls' in a for k in ('design','fixed') for a in old[k])
    if count!=cfg['parent_steps'] or len(q0)!=P.count:raise ValueError('mismatched parent state')
    phases=np.pi*np.array(cfg['phases']);holdph=np.pi*np.array(cfg['validation_phases'])
    clocks=[];scans=[];best=None;out=args.output;out.mkdir(parents=True,exist_ok=True)
    ys=np.linspace(0.,1.,cfg['length_measure_radii'])
    initial_length=book.call('two numerical integrals of the actual initial closed latitude and fixed target circumference',
                             lambda:length_reading(P,q0,ref,ys,cfg['length_grids']))
    print('REAL_CIRCUMFERENCE_PARENT',initial_length['peak'],initial_length['maximum_nested_length_difference'],flush=True)
    for power in cfg['powers']:
        C=book.call('positive complete annular arclength clock with the original open collars and fitted mixed shift',
                    lambda:LatitudeArc(P,q0,ref,cfg,power));clocks.append(C)
        for blend in cfg['blends']:
            for twist in cfg['twists']:
                if blend==0 and (len(scans)>0 or twist!=0):continue
                C.blend=blend;C.twist_scale=twist
                result=book.call('all three fixed metric entries at both complete angular screen grids',
                                 lambda:alignment_screens(P,q0,ref,C,cfg['clock_grids'],[0.,.53,1.61,2.92,4.6]))
                score=max(r['eta']+.045*r['rms'] for r in result)
                rec=dict(power=power,blend=blend,twist=twist,readings=result,score=score);scans.append(rec)
                if best is None or score<best[0]:best=(score,len(clocks)-1,blend,twist)
        save(out/'clock-screen.json',dict(readings=scans,initial_length=initial_length,calls=book.counts,exclusive_ns=book.ns))
    _,j,blend,twist=best;C=clocks[j];C.blend=blend;C.twist_scale=twist
    fields,fields_doc=book.call('construct actual radial scale fields from the fixed circumferences and real parent curve lengths',
                                lambda:length_columns(P,q0,ref,cfg))
    where=sites(old['independent'],P.cfg)
    raw=FreeShell(P,fields,where,ref);raw.options=cfg;R=Clocked(raw,C)
    q=np.r_[q0,np.zeros(raw.count-P.count)]
    meshes=[MeasuredShell(R,g) for g in cfg['training']];hold=MeasuredShell(R,cfg['validation'])
    anchors={id(g):physical_grid(g,C,old['independent']) for g in meshes+[hold]}
    doc=dict(parent_accepted=count,fixed_material=target,fixed_descriptor=desc,original_controls=q0.tolist(),
        parent_independent=old['independent'],parent_length=initial_length,chart_selection=scans,selected=C.controls(),
        registration_changes=int(blend>0),accepted_spatial=0,length_fields=fields_doc,compact_fields=where,history=[],
        transported_locations=[anchors[id(g)] for g in meshes+[hold]],qualified=False,continuous_qualification=False)
    def cp():
        doc.update(controls=q.tolist(),new_calls=book.counts,new_exclusive_ns=book.ns);save(out/'summary.json',doc)
    cp();print('POSITIVE_LATITUDE_CLOCK_SELECTED',best,scans[0]['readings'],min(scans,key=lambda r:r['score']),flush=True)
    def read(x,g,ph,der=False):
        key=(x.tobytes(),id(g),tuple(ph),der)
        if key in book.cached:return book.cached[key]
        def one():
            v,rows=measure(g,x,ref,ph,cfg,der);H=hard(R,x);D=v['D'];lb=H['hard_registered_absolute_lower']
            v['original_registered_over_sampled_D']=v['registered_lower_over_sampled_D'];v['hard_ports']=H
            if lb/D>v['registered_lower_over_sampled_D']:
                v['registered_lower_over_sampled_D']=lb/D
                if der:
                    Y=g.evaluate(x)[:,0];ds,i,j=farthest(Y);_,J=g.evaluate(x,ids=[i,j],der=True)
                    dD=(Y[i]-Y[j])@(J[0,0]-J[1,0])/np.sqrt(ds);dH=np.zeros(len(x));a,b=P.a,P.b;ang=x[0];den=a*a+b*b+2*a*b*np.cos(ang)
                    if H['proper_lower']<=H['improper_lower']:
                        dH[0]=2*a*b*(np.cos(ang)/np.sqrt(den)+a*b*np.sin(ang)**2/den**1.5)
                    elif H['improper_lower']<b:dH[3]=1.
                    rows=[r for r in rows if r[0]!='material']+[('material',1-lb/(.3*D),-dH/(.3*D)+lb*dD/(.3*D**2))]
            ch,cr=extremal(g,x,ph,D,cfg,der)
            pa,ar=paired(g,x,D,anchors[id(g)],cfg['desired_eta'],der)
            v['shared_chord']=ch;v['carried_same_material_pairs']=pa
            v['worst_shared_chord']=max([ch['peak']]+[z['normalized_deficit'] for z in pa])
            return v,rows+cr+ar
        z=book.call('real two-dimensional geometry, two-handed registration, and both new-label anchors for old short/long legs',one)
        if len(book.cached)>24:book.cached.clear()
        book.cached[key]=z;return z
    def score(v,w):
        return np.dot(w,[v['eta'],max(0.,v['k_tau']-1),max(0.,-v['all_angle_squared_ball_min'])/(.1*v['D'])**2,
                            max(0.,1-v['registered_lower_over_sampled_D']/.3),max(0.,v['worst_shared_chord'])])
    # A pure clock changes material displacement while its image, diameter, reach and unlabelled discrepancy stay the same.
    first=read(q,hold,holdph)[0];doc['independent_after_registration_only']=first;cp()
    print('CLOCK_UNCHANGED_IMAGE',first['eta'],first['k_tau'],first['D'],first['all_angle_squared_ball_min'],
          first['registered_lower_over_sampled_D'],first['worst_shared_chord'],flush=True)
    for epoch in range(cfg['iterations']):
        if time.monotonic()-book.origin>cfg['seconds']-cfg['reserve']:break
        w=np.array(cfg['objectives'][epoch%len(cfg['objectives'])])
        cur=[read(q,g,phases,True) for g in meshes];before=[score(v,w) for v,_ in cur]
        dirs,model=book.call('combined length-changing space columns, all Cartesian fields and the original ports',
                             lambda:proposals(q,R,[r for _,r in cur],w))
        dirs=[(name.replace('oblique lines','circumference fields').replace('oblique fields','circumference fields').replace('physically oblique rays alone','physical circumference scales alone'),d) for name,d in dirs]
        force,info=book.call('true two-derivative round trace and force on the registered material',
                             lambda:force_step(R,q,cfg['force_grids'],cfg))
        dirs.insert(1,force);model['round_force']=info
        # A nonlinear full-shell trial explicitly tests the circumferential scale itself at the beginning.
        if epoch==0:
            for i in range(len(fields)):
                dx=np.zeros(len(q));dx[R.first+i]=1.;dirs.append(('actual finite circumference scale '+str(i),dx))
            dx=np.zeros(len(q));dx[R.first]=1.;dirs.insert(0,('first global circumference space scale',dx))
        rec=dict(base=[v for v,_ in cur],model=model,trials=[]);doc['history'].append(rec);ok=False
        for name,d in dirs:
            for sc in cfg['steps']:
                cand=q+sc*d
                if np.max(abs(cand-q))<=1e-12:continue
                try:ret=[read(cand,g,phases)[0] for g in meshes]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(method=name,scale=sc,exception=repr(ex)));continue
                after=[score(v,w) for v in ret]
                ok=bool(all(a<b-1e-6 for a,b in zip(after,before)) and all(v['duplicates']==0 for v in ret)
                        and all(v['eta']<=a[0]['eta']+.02 for v,a in zip(ret,cur)))
                rec['trials'].append(dict(method=name,scale=sc,actual=ret,scores=after,accepted=ok))
                if ok:q=cand;doc['accepted_spatial']+=1;rec['accepted_controls']=q.tolist();break
            if ok:break
        cp();print('CLOCK_REAL_SPACE_STEP',epoch,ok,[v[0]['eta'] for v in cur],[v[0]['k_tau'] for v in cur],flush=True)
        if not ok:break
    v=read(q,hold,holdph)[0];doc['independent']=v
    doc['final_length']=book.call('both quadratures of the final physical closed curves and the unchanged target',
                              lambda:length_reading(raw,q,ref,ys,cfg['length_grids']))
    doc['seams']=book.call('registered endpoint full two-derivative interface',lambda:weld(R,q))
    for i,t in enumerate([0.,np.pi/2,np.pi]):
        book.call('save real retained marked phase mesh',lambda i=i,t=t:write_mesh(out/('phase-'+str(i)+'.ply'),hold,q,t))
    cp();print('REGISTERED_LENGTH_FINAL',target,count,doc['registration_changes'],doc['accepted_spatial'],doc['final_length']['peak'],
        sum(book.counts.values()),sum(book.ns.values()),{k:v[k] for k in ('eta','D','k_tau','k_at','all_angle_squared_ball_min','ball_pair',
        'registered_lower_over_sampled_D','worst_shared_chord')},doc['seams'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','parent','output'):parser.add_argument('--'+k,type=Path,required=True)
    main(parser.parse_args())
