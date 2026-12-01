"""Continue the H42 spatial state with three-direction meridian closure on the original frozen sphere."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
from r935_free_rotational_profile_on_an_annulus_between_two_actual_planar_ports import signature
from scipy.optimize import linprog
from scipy.interpolate import PchipInterpolator
from r935_move_oblique_middle_lines_on_the_retained_rounded_annulus import FreeShell
from r935_positive_saved_latitude_arclength_and_fixed_metric_circumferences import length_reading
from r935_actual_clocked_shell_and_shapes_that_change_its_latitude_lengths import physical_grid,paired
from r935_compact_cartesian_patches_on_the_independent_static_annulus_peaks import sites
from r935_change_the_rounded_closed_annulus_on_its_budgeted_rotational_metric import MeasuredShell
from r935_static_annulus_physical_shell_and_all_relative_cap_angles import measure
from r935_shared_material_chords_across_all_observed_rotations import extremal
from r935_closed_space_tangent_primitives_on_a_saved_angular_registration import retained,CircleField
from r935_steer_the_full_set_of_material_meridians_and_close_their_endpoints import build
from r935_read_the_actual_frozen_annulus_boundary_modes import edge_read
from r935_short_chord_graph_for_the_radial_distance_on_the_frozen_shell import radial_primitive,graph_grid,path_observation
from r935_freeze_the_selected_static_rotor_metric_and_refine_the_complete_physical_family import Ledger,save,write_mesh,weld
from r935_separated_upright_disk_and_swept_circular_annulus import hard
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


def proposals(q,R,inputs,w):
    names=('metric','curvature','ball','material','chord','path')
    rows=[r for group in inputs for r in group];v=np.asarray([r[1] for r in rows]);ik=np.array([names.index(r[0]) for r in rows])
    J=np.stack([r[2] for r in rows]);cfg=R.options
    base=R.parent.parent.raw
    freq=np.tile(np.r_[0.,np.repeat(np.arange(1,R.cfg['modes']+1),2)],base.parent.nr)
    scale=np.r_[cfg['pose_trust'],np.repeat(cfg['spatial_trust']/(1+.15*freq),3),
                np.full(len(base.tables),.28),np.repeat([min(.1,1.8*s[2]**2) for s in base.sites],3),
                np.full(len(R.parent.tables),cfg['primitive_trust']),np.repeat([min(.1,1.8*s[2]**2) for s in R.parent.sites],3),
                np.full(len(R.tables),cfg['shoot_trust']),np.repeat([min(.1,1.8*s[2]**2) for s in R.sites],3)]
    n=len(q);S=J*scale;I=np.eye(n)
    limits=[(-1.,1.) for _ in range(n)]
    for i,(lo,hi) in enumerate(cfg['pose_ranges']):
        limits[i]=(max(-1.,(lo-q[i])/scale[i]),min(1.,(hi-q[i])/scale[i]))
    for i in range(R.first,R.start_local):
        limits[i]=(max(-1.,(-2-q[i])/scale[i]),min(1.,(2-q[i])/scale[i]))
    A=np.block([[S,-np.eye(6)[ik],np.zeros((len(v),n))],
                [I,np.zeros((n,6)),-I],[-I,np.zeros((n,6)),-I],[np.zeros((1,n+6)),np.ones((1,n))]])
    b=np.r_[-v,np.zeros(2*n),cfg['step_one_norm']]
    result=linprog(np.r_[np.zeros(n),w,np.full(n,.0005)],A_ub=A,b_ub=b,bounds=limits+[(0.,None)]*(n+6),
                   method='highs',options={'time_limit':14})
    directions=[]
    if result.x is not None:directions.append(('combined closed tangent primitives, real Cartesian fields and the tilted disk pose',scale*result.x[:n]))
    weight=np.sqrt(w[ik]/np.bincount(ik,minlength=6)[ik]);Z=S*weight[:,None]
    for tag,ids in [('closed curves with Cartesian compensation',np.arange(n)),('integrated closed 3D curves alone',np.arange(R.first,R.start_local))]:
        if not len(ids):continue
        L=Z[:,ids];u=np.linalg.solve(L.T@L+cfg['ridge']**2*np.eye(len(ids)),-L.T@(weight*np.maximum(v,0.)))
        x=np.zeros(n);u=np.clip(u,[limits[j][0] for j in ids],[limits[j][1] for j in ids])
        x[ids]=scale[ids]*u/max(1.,np.sum(abs(u))/cfg['step_one_norm']);directions.append((tag,x))
    return directions,dict(lp=result.message,slacks=None if result.x is None else result.x[n:n+6].tolist())


def with_parent_labels(g,C,parent):
    anchor=physical_grid(g,C,parent['parent_independent'])
    direct=parent['independent']
    def locate(label):
        name,y,v=label
        d=g.a-v
        if name!='base':d=(d+np.pi)%(2*np.pi)-np.pi
        hit=np.flatnonzero((g.kind==name)&(abs(g.x-y)<1e-10)&(abs(d)<1e-10))
        if len(hit):return int(hit[0])
        i=len(g.x);g.x=np.r_[g.x,y];g.a=np.r_[g.a,v];g.kind=np.r_[g.kind,np.repeat(name,1)];return i
    for lab in [direct['k_at']]+direct['ball_pair'][:2]:locate(lab)
    yy,pp,_,_,beta=direct['metric_peak'];locate(['bridge',yy,pp-beta])
    for z in direct['shared_chord']['witnesses'][:4]:
        labels=z['locations'];ids=[locate(lab) for lab in labels]
        if ids[0]!=ids[1]:
            anchor['same_material'].append(dict(ids=ids,labels=labels,old=z,anchor_phase='original H39 labels',
                                               times=[z['short_phase'],z['long_phase']]))
    g.mobile=np.isin(g.kind,['bridge','disk']);g.u=np.unique(np.r_[g.u,yy,direct['k_at'][1]])
    return anchor


def main(args):
    cfg=json.loads(args.config.read_text())
    parent=json.loads((args.parent/'summary.json').read_text())
    h39=json.loads((args.parent/'h39-summary.json').read_text())
    target=parent['fixed_material'];desc=parent['fixed_descriptor']
    if (signature(desc)!=target or target!=cfg['frozen_target'] or h39['fixed_material']!=target or
            parent['accepted_spatial']!=30 or parent['parent_spatial_count']!=36 or parent['parent_registration_count']!=1):
        raise ValueError('wrong H42 terminal body or changed fixed material')
    ref=np.array([float.fromhex(t) for t in desc['coefficients_hex']])
    out=args.output;out.mkdir(exist_ok=True,parents=True);book=Ledger();start_ns=time.monotonic_ns();io_ns=0
    def io(f):
        nonlocal io_ns
        t=time.monotonic_ns()
        try:return f()
        finally:io_ns+=time.monotonic_ns()-t
    reg,q39=book.call('rebuild the actual retained clock and the true frozen meridian table',lambda:retained(h39,ref))
    C=reg.clock;P=reg.raw.parent
    def take():
        with np.load(args.parent/'closed-tangent-fields.npz',allow_pickle=False) as z:
            return z['y'],z['coefficients'],float(z['width'])
    saved_y,saved_coeff,band=io(take)
    q0=np.asarray(parent['controls'])
    old=book.call('restore the actual 66-update shell from its saved circle tables and full coefficients',
                  lambda:FreeShell(reg,[CircleField(saved_y,v,band) for v in saved_coeff],parent['compact_fields'],ref))
    if len(q0)!=old.count or not np.array_equal(q39,np.asarray(parent['registered_parent_controls'])):
        raise ValueError('the public controls and the restored layers disagree')
    edge=book.call('exact third-order Bernstein coefficients, all material aliases, and stored/analytic endpoint comparison',
                   lambda:[edge_read(P,ref,end) for end in (True,False)])
    print('MERIDIAN_FIXED_BOUNDARY',[(t['side'],t['A']['decimal'],t['B']['decimal'],t['B_minus_max_A_zero']['decimal'],t['raw_table_boundary_difference']) for t in edge],flush=True)
    fields,info,table_data=book.call('shoot three signed angular moment parameters for each whole original meridian',
                                    lambda:build(old,q0,ref,cfg))
    io(lambda:np.savez_compressed(out/'new-meridian-fields.npz',**table_data))
    where=sites(parent['independent'],old.cfg);R=FreeShell(old,fields,where,ref);R.options=cfg
    q=np.r_[q0,np.zeros(R.count-len(q0))]
    phases=np.pi*np.array(cfg['phases']);holdph=np.pi*np.array(cfg['validation_phases'])
    meshes=[MeasuredShell(R,g) for g in cfg['training']];hold=MeasuredShell(R,cfg['validation'])
    anchors={id(g):with_parent_labels(g,C,dict(parent_independent=h39['parent_independent'],independent=parent['independent'])) for g in meshes+[hold]}
    pinfo=parent['radial_quadrature']
    primitive=book.call('rebuild the radial distance interpolant from the saved H42 integral values',
                         lambda:PchipInterpolator(pinfo['radial'],pinfo['primitive']))
    graphs={id(g):graph_grid(g,primitive,cfg) for g in meshes+[hold]}
    ys=np.linspace(0.,1.,cfg['length_measure_radii'])
    doc=dict(identity=cfg['identity'],parent_run=cfg['parent_run'],parent_spatial_count=66,parent_registration_count=1,
             parent_independent=parent['independent'],parent_exclusive_ns=parent['new_exclusive_ns'],
             fixed_material=target,fixed_descriptor=desc,registered_parent_controls=q0.tolist(),edge_coefficients=edge,compact_fields=where,
             meridian_shoot_modes=cfg['shoot_modes'],closure_rows=info,radial_quadrature=pinfo,
             accepted_spatial=0,history=[],qualified=False,continuous_qualification=False)
    def cp():
        outer='remaining numerical setup, trial scoring and selection'
        doc.update(controls=q.tolist())
        book.ns[outer]=max(0,time.monotonic_ns()-start_ns-io_ns-sum(v for k,v in book.ns.items() if k!=outer))
        book.counts[outer]=1
        doc.update(new_calls=book.counts,new_exclusive_ns=book.ns,excluded_local_io_ns=io_ns)
        io(lambda:save(out/'summary.json',doc))
    cp()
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
            graph,gr=path_observation(g,x,D,graphs[id(g)],np.unique(np.r_[0.,np.pi,ph[::cfg['graph_phase_stride']]]),cfg,der)
            v['radial_paths']=graph
            return v,rows+cr+ar+gr
        z=book.call('real two-dimensional geometry, two-handed registration, and both material partners and shortest radial chord paths',one)
        if len(book.cached)>24:book.cached.clear()
        book.cached[key]=z;return z
    def score(v,w):
        return np.dot(w,[v['eta'],max(0.,v['k_tau']-1),max(0.,-v['all_angle_squared_ball_min'])/(.1*v['D'])**2,
                            max(0.,1-v['registered_lower_over_sampled_D']/.3),max(0.,v['worst_shared_chord']),max(0.,v['radial_paths']['peak'])])
    for epoch in range(cfg['iterations']):
        if time.monotonic()-book.origin>cfg['seconds']-cfg['reserve']:break
        w=np.array(cfg['objectives'][epoch%len(cfg['objectives'])])
        cur=[read(q,g,phases,True) for g in meshes];before=[score(v,w) for v,_ in cur]
        dirs,model=book.call('combined length-changing space columns, all Cartesian fields and the original ports',
                             lambda:proposals(q,R,[r for _,r in cur],w))
        if epoch<2:
            # Independent coefficients combine the full integrated space fields with all old shape columns.
            trials=[]
            for j in range(len(fields)):
                dx=np.zeros(len(q));dx[R.first+j]=1.
                trials.append(('finite endpoint-closed radial field '+str(j),dx))
            dirs+=trials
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
                        and all(v['eta']<=a[0]['eta']+cfg['temporary_metric_room'] for v,a in zip(ret,cur)))
                rec['trials'].append(dict(method=name,scale=sc,actual=ret,scores=after,accepted=ok))
                if ok:q=cand;doc['accepted_spatial']+=1;rec['accepted_controls']=q.tolist();break
            if ok:break
        cp();print('MERIDIAN_SHOOT_SPACE_STEP',epoch,ok,[v[0]['eta'] for v in cur],[v[0]['k_tau'] for v in cur],flush=True)
        if not ok:break
    v=read(q,hold,holdph)[0];doc['independent']=v
    doc['final_length']=book.call('both quadratures of the final physical closed curves and the unchanged target',
                              lambda:length_reading(R,q,ref,ys,cfg['length_grids']))
    doc['seams']=book.call('registered endpoint full two-derivative interface',lambda:weld(R,q))
    for i,t in enumerate([0.,np.pi/2,np.pi]):
        V=book.call('compute actual retained vertices for the three material phases',lambda t=t:hold.evaluate(q,t)[:hold.mesh_vertices,0])
        def export():
            with (out/('phase-'+str(i)+'.ply')).open('w') as f:
                f.write('ply\nformat ascii 1.0\nelement vertex '+str(len(V))+'\nproperty double x\nproperty double y\nproperty double z\nelement face '+str(len(hold.faces))+'\nproperty list uchar int vertex_indices\nend_header\n')
                np.savetxt(f,V,fmt='%.15g');np.savetxt(f,hold.faces,fmt='3 %d %d %d')
        io(export)
    cp();print('MERIDIAN_SHOOT_FINAL',target,66,1,doc['accepted_spatial'],doc['final_length']['peak'],
        sum(book.counts.values()),sum(book.ns.values()),{k:v[k] for k in ('eta','D','k_tau','k_at','all_angle_squared_ball_min','ball_pair',
        'registered_lower_over_sampled_D','worst_shared_chord')},v['radial_paths'],doc['seams'],flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    for k in ('config','parent','output'):parser.add_argument('--'+k,type=Path,required=True)
    main(parser.parse_args())
