"""Move one area-root world using the active shoulder band, free rim-to-rim paths and both moving normal balls."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import ctx
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent
import r938_recover_one_cartesian_green_position_from_all_primary_fields_of_the_two_wide_hard_rims as green
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as bound
import r938_pull_the_physical_wide_cartesian_variations_back_to_the_actual_harmonic_latitudes as angular
import r938_enclose_the_area_and_radial_occupancy_of_a_complete_wide_world_before_any_material_relabeling as capacity
import r938_fit_the_physical_wide_tangent_planes_and_gauss_curvatures_with_their_registered_band_areas as project
import r938_extend_the_registered_smyth_disk_into_the_actual_thin_receiving_layer_and_measure_its_canonical_acceleration as seam
import r938_control_the_actual_short_paths_between_the_two_wide_rims_while_fixing_an_open_polar_collar as arc
import r938_shoot_every_native_wide_meridian_at_the_speed_of_its_actual_registered_target_tangent as shoot
import r938_rebuild_each_closed_wide_latitude_from_its_pulled_back_world_tangent_and_true_radial_jets as latitude
import r938_enclose_the_whole_cartesian_interpolation_while_solving_one_target_area_on_the_two_rim_annulus as path
import r938_match_the_two_wide_area_densities_by_positive_radial_and_angular_primitives_fixing_both_open_collars as mass
import r938_find_free_end_shortcuts_on_the_whole_wide_annulus_and_enclose_their_true_cartesian_lengths as shortcut
import r938_transfer_physical_area_to_the_shoulder_band_while_varying_free_endpoint_shortcuts_and_both_normal_contacts as band
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,old_height_programs=0,old_material_solves=0,old_disk_comparisons=0,old_path_steps=0,stages=[],area_checks=[],branches=[],old_closed_latitudes=0,old_meridian_roots=0,old_meridian_amplitudes=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'partial.tmp';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def read(group,key):
        p=cfg[group][key];f=a.input/group/p['name'];s=f.read_bytes()
        if len(s)!=p['bytes'] or hashlib.sha256(s).hexdigest()!=p['sha256']:raise ValueError('Changed input '+key)
        if f.suffix=='.json':return json.loads(s)
        with np.load(f,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def dump(name,state):
        f=out/name;f.write_text(json.dumps(state,separators=(',',':'),allow_nan=False)+'\n')
        v=f.read_bytes();return dict(name=name,bytes=len(v),sha256=hashlib.sha256(v).hexdigest())


    try:
        ctx.prec=144;save()
        prev=read('area_root','summary');seed=read('area_root','selected');labels=read('area_root','material')
        parent_held=read('area_root','held');fast=read('meridians','radial');low=read('meridians','selected')
        metric=read('new_metric','selected');pr=read('new_metric','summary');edge=read('chart','definition');base=read('canonical','summary')
        if (prev['status']!='complete' or prev['selected']!=cfg['area_root']['selected'] or prev['material']!=cfg['area_root']['material']
                or prev['metric']!=cfg['new_metric']['selected'] or prev['held'][0]['file']!=cfg['area_root']['held']
                or prev['chosen_branch']!=0 or prev['chosen_density_fraction']!=0 or float(labels['fraction'])!=0):
            raise ValueError('Different nonidentity density map or Cartesian source')
        if (str(seed['source_low'])!=cfg['meridians']['selected']['sha256'] or str(seed['source_high'])!=cfg['meridians']['radial']['sha256']
                or str(seed['reference'])!=prev['metric']['sha256'] or not np.array_equal(seed['labels'],labels['original_labels'])):
            raise ValueError('The pre-existing area reserve and the material chart must be restored together')
        L=F(metric['length']);Rq=F(base['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        ref=green.Metric(metric,pr);hard,_,_=parent.endpoints(edge,base['pole_height'],o['boundary_samples'])
        Y=bound.Position(seed['x'],L,seed['nodes']);reserve=bound.Position(Y.x,L,fast['nodes']-low['nodes'])
        if np.max(abs(reserve.nodes[[0,-1]]))!=0 or not np.array_equal(seed['x'],fast['x']) or not np.array_equal(seed['x'],low['x']):
            raise ValueError('The scalar area reserve changed a hard end or the radial knots')
        if max(np.max(abs(Y.nodes[i,:,:edge[side].shape[1]]-edge[side])) for i,side in ((0,'original_left'),(-1,'original_right')))>1e-14:
            raise ValueError('Changed finite original hard rims')
        labelbase=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),complex))
        bs=body.Basis(labelbase,seed['label_knots'],int(seed['label_frequency']));reg=core.Labels(bs,int(seed['label_modes']))
        cz=seed['labels'];guard=reg.guard(cz)
        if guard!=prev['label_guard'] or not guard['passed']:raise ValueError('Inherited hard label guard failed')
        stop=int(seed['shape_stop']);layout=[]
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=arc.radial_watch(Y.x,np.unique(np.r_[0.,1.,(np.arange(nx)+dx)/nx]),o['watch_levels'][i])
            if i==2:u=np.unique(np.r_[o['witness_u'],2*np.pi*(np.arange(nu)+du)/nu])
            else:u=np.unique(np.r_[0.,np.pi/2,abs(np.pi-o['witness_u']),(np.arange(nu)+du)*np.pi/(2*nu)])
            layout.append((x,u,parent.model(metric,pr,x)))
        def space(Z):return arc.Shape(Z,o['free_shape_knots'],o['free_frequency'],stop)
        registers=[angular.Registered(x,u,space(Y),reg,cz) for x,u,_ in layout]
        x,u,_=layout[0]
        ab=registers[0].field(Y);err=float(np.max(abs(ab-parent_held['registered'])))
        if not np.array_equal(x,parent_held['x']) or not np.array_equal(u,parent_held['u']) or err>3e-10:
            raise ValueError('The saved zero density chart / original material six-jet grid failed to restore')
        scale=float(o['ball_scale']);goal=prev['target_quadrature'][1];floor=prev['area_checks'][0]['physical_meridian_lengths'][0]
        doc.update(metric=cfg['new_metric']['selected'],physical_seed=cfg['area_root']['selected'],material_seed=cfg['area_root']['material'],
            old_area_root_fits=0,old_density_trials=0,restored_six_jet_error=err,through_length_lower=floor,
            hard_origin_radius=base['radius'],normal_ball_radius=b,held=[],paths=[],new_directions=0,new_candidates=0)
        tab=[bound.TrigTable(n,len(Y.modes)) for n in o['certificate_angles']];save()
        def cert(Z):
            for t in tab:
                proof=bound.proof(Z,t,lam,Rq)
                if proof['graph'] and proof['within_ball']:break
            return proof
        def measure(Z,i,register):
            x,u,p=layout[i];W=register.field(Z) if register else Z.field(x,u)
            return angular.complete(fit.geometry(W,*p,hard,b),Z,R,lam)
        def summary(g):return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def metrics(Z,ids=(0,1)):
            rg=[measure(Z,i,registers[i]) for i in ids];ng=[measure(Z,i,None) for i in ids]
            allg=rg+ng
            cost=np.array([max(g['metric'].max() for g in rg),b*max(g['curvature'].max() for g in allg)-1,
                max(p[-1]-1 for g in rg for p in g['phase']),
                *[max(q['penetration'] for g in allg for q in g['balls'] if q['sign']==s)/scale for s in (-1,1)]])
            return rg,ng,cost
        def archive(Z,tag):
            c=dict(seed);c.update(nodes=Z.nodes,spatial_parent=cfg['area_root']['selected']['sha256'],area_target=goal)
            return parent.save_npz(out,tag+'.npz',**c)
        def choose_curves(rows,n):
            found=[]
            for v in rows:
                a=np.array(v['angle'])
                if all(np.linalg.norm(a-np.array(w['angle']))/np.sqrt(len(a))>o['distinct_path'] for w in found):
                    found.append(v)
                if len(found)==n:break
            return found
        def pathcert(Z,folder):
            P=shortcut.Paths(Z,o['free_breaks'],o['path_orders'][1]);v=P.locate(o['held_starts'],o['held_iterations'])
            records=[]
            for w in choose_curves(v,o['certified_paths']):
                upper=shortcut.length_upper(Z,P.breaks,w['angle'],o['path_subdivisions'])
                records.append(dict(**w,**upper,excludes_fixed_world=bool(upper['upper']<floor*(1-1e-6))))
            doc['paths'].append(dict(tag=folder,knot_indices=P.breaks.tolist(),target_lower=floor,all_reads=v,certificates=records));save()
        def medstats(Z,angles,P):
            new=shortcut.Paths(Z,o['free_breaks'],o['path_orders'][0])
            return np.array([new.read(a)[0] for a in angles])
        pathcert(Y,'initial')
        exact=lambda Z:capacity.bounds(Z,metric,pr,F(o['area_epsilon']),o['directed_area'])
        initial=Y;doc['initial_band']=prev['area_checks'][0];save()
        for k,weights in enumerate(o['new_priorities']):
            spl=space(Y);capa=band.integrate(spl,reserve,ref,o,True);val,targ,C=capa
            P=shortcut.Paths(Y,o['free_breaks'],o['path_orders'][0]);found=P.locate(o['work_starts'],o['path_iterations'])
            keep=choose_curves(found,o['active_paths']);angles=[a['angle'] for a in keep]
            lens=np.array([w['length'] for w in keep])
            pairs=[P.slopes(spl,a,reserve) for a in angles];G=np.array([np.r_[a,c] for a,c in pairs])
            pathgap=np.minimum(lens-floor-o['path_buffer'],0.)
            rg,ng,old=metrics(Y);systems=[]
            for i in (0,1):
                x,u,_=layout[i];src=band.Columns(spl,reserve,registers[i])
                systems.append(body.active(rg[i],x,u,hard,R,b,lam,src,o))
                x,u,_=layout[i];src=band.Columns(spl,reserve)
                systems.append(body.active(ng[i],x,u,hard,R,b,lam,src,o))
            coeff,report=band.direction(systems,capa,(G,pathgap),o,weights[:3]);doc['new_directions']+=1
            node=spl.field(coeff[:-1]).nodes-Y.nodes+coeff[-1]*reserve.nodes
            plan=parent.save_npz(out,'area-band-direction-%d.npz'%k,control=coeff,nodes=node,path_angles=np.array(angles),
                    path_gradient=G,area_gradient=C,bands=val,target=targ)
            def objective(v,lengths,physical):
                deficits=np.maximum(0.,targ[1:]-v[1:])/targ[1:]
                return float(np.dot(o['metric_weights'],physical)+weights[3]*np.mean(deficits)+weights[4]*max(0.,floor-min(lengths)))
            record=dict(stage=k,weights=weights,solve=report,direction=plan,bands=val.tolist(),targets=targ.tolist(),
                initial_physical=old.tolist(),chosen_free_paths=keep,accepted=False,trials=[])
            doc['stages'].append(record);save();baseline=objective(val,lens,old);winner=None
            for rate in o['new_amplitudes']:
                D=bound.Position(Y.x,L,Y.nodes+rate*node)
                Z,ar=band.close_area(D,reserve,goal,*o['area_correct'],o['reserve_radius'])
                z=dict(fraction=rate,area=ar);record['trials'].append(z);doc['new_candidates']+=1;save()
                if Z is None:continue
                lp=medstats(Z,angles,P);cv,_,_=band.integrate(space(Z),reserve,ref,o,False)
                gm,gn,obj=metrics(Z);score=objective(cv,lp,obj)
                z.update(bands=cv.tolist(),lengths=lp.tolist(),physical=obj.tolist(),score=score,
                         material=[summary(g) for g in gm],world=[summary(g) for g in gn]);save()
                if score>=baseline-o['gain'] or (winner is not None and score>=winner[0]):continue
                proof=cert(Z);z['whole_graph']=proof
                if proof['graph'] and proof['within_ball']:winner=(score,Z,z)
                save()
            if winner is not None:
                _,Y,z=winner;record.update(accepted=True,fraction=z['fraction'],position=archive(Y,'accepted-area-band-%d'%k))
            save()
        doc['selected']=archive(Y,'complete-wide-shoulder-capacity-and-free-path-position')
        doc['actual_area_bands']=exact(Y)
        doc['coarse_area']=pencil_value=path.Area(Y,Y,*o['area_correct']).value(0)
        doc['fine_area']=path.Area(Y,Y,*o['area_root_orders'][1]).value(0);doc['quadrature_difference']=pencil_value-doc['fine_area']
        doc['endpoint_jet_bounds']=[]
        diff=Y.nodes[[0,-1]]-initial.nodes[[0,-1]]
        for dj,du in bound.ORD:
            doc['endpoint_jet_bounds'].append(float(np.max(np.sum(abs(diff[:,dj])*Y.modes[None,:,None]**du,axis=1))))
        doc['whole_graph']=cert(Y);save()
        if doc['new_directions'] and any(v['accepted'] for v in doc['stages']):pathcert(Y,'selected')
        for i,(x,u,p) in enumerate(layout):
            gm,gn,cost=metrics(Y,(i,))
            f=parent.save_npz(out,'complete-area-band-six-jet-grid-%d.npz'%i,x=x,u=u,
                    registered=registers[i].field(Y),physical=Y.field(x,u),A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,registered=summary(gm[0]),physical=summary(gn[0]),cost=cost.tolist()));save()
        doc.update(status='complete',scope='The optimized paths are actual competitors. Only the directed independent upper bound establishes a short path. The three smooth area proxies select new shapes. The directed final band test applies to the saved spatial state. All trials solve one quadrature area equation; the corrected physical area, registered Gram, curvature, and ordered normal balls are separately checked.');save()
    except Exception as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
