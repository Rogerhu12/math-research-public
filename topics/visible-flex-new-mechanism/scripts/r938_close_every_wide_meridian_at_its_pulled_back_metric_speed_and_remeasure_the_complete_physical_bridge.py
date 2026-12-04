"""Shoot the actual curved wide meridians between their two complete physical rims at the requested target speed."""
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
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,old_height_programs=0,old_material_solves=0,old_disk_comparisons=0,old_path_steps=0,stages=[],area_checks=[],shots=[])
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
        prev=read('coupled','summary');seed=read('coupled','selected')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');base=read('canonical','summary')
        if prev['status']!='complete' or prev['selected']!=cfg['coupled']['selected'] or prev['metric']!=cfg['new_metric']['selected']:
            raise ValueError('Wrong harmonic source or metric')
        if str(seed['reference'])!=prev['metric']['sha256'] or str(seed['original'])!=cfg['open_collar']['selected']['sha256']:
            raise ValueError('Changed geometry ancestry')
        L=F(metric['length']);Rq=F(base['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        ref=green.Metric(metric,pr);hard,_,_=parent.endpoints(edge,base['pole_height'],o['boundary_samples'])
        neutral=bound.Position(seed['x'],L,seed['nodes']);Y=neutral
        if max(np.max(abs(Y.nodes[i,:,:edge[side].shape[1]]-edge[side])) for i,side in ((0,'original_left'),(-1,'original_right')))>1e-14:
            raise ValueError('Finite registered hard primary triples changed')
        labelshape=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),dtype=complex))
        labelspace=body.Basis(labelshape,seed['label_knots'],int(seed['label_frequency']))
        reg=core.Labels(labelspace,int(seed['label_modes']));cz=seed['labels'];guard=reg.guard(cz)
        if guard!=prev['label_guard'] or not guard['passed']:raise ValueError('Harmonic labels changed')
        certificate=prev['whole_graph']
        if not (certificate[-1]['within_ball'] and certificate[-1]['graph']):raise ValueError('Uncertified starting graph')
        doc.update(metric=cfg['new_metric']['selected'],physical_seed=cfg['coupled']['selected'],label_guard=guard);save()
        tab=[bound.TrigTable(n,len(neutral.modes)) for n in o['certificate_angles']]
        def certify(Y):
            ch=[]
            for t in tab:
                z=bound.proof(Y,t,lam,Rq);ch.append(z)
                if z['graph'] and z['within_ball']:break
            return ch
        def admissible(ch):return ch[-1]['graph'] and ch[-1]['within_ball']
        lay=[]
        for i,(nx,nu,dx,du) in enumerate(o['grids']):
            x=np.unique(np.r_[0,1,(np.arange(nx)+dx)/nx])
            if i in (0,1,2):x=arc.radial_watch(neutral.x,x,o['watch_levels'][i])
            if i==2:u=np.unique(np.r_[o['witness_u'],2*np.pi*(np.arange(nu)+du)/nu])
            else:u=np.unique(np.r_[0,np.pi/2,abs(np.pi-o['witness_u']),(np.arange(nu)+du)*np.pi/(2*nu)])
            lay.append((x,u,parent.model(metric,pr,x)))
        fixed={0.:hard}
        def shifted(dh):
            if dh not in fixed:
                E=dict(edge);E['original_right']=edge['original_right'].copy();E['original_right'][0,0,2]+=dh
                fixed[dh]=parent.endpoints(E,base['pole_height']+dh,o['boundary_samples'])[0]
            return fixed[dh]
        def measure(Y,i,register=None,dh=0.):
            x,u,p=lay[i];W=register.field(Y) if register else Y.field(x,u)
            g=angular.complete(fit.geometry(W,*p,shifted(dh),b),Y,R,lam)
            return g
        def compact(g):
            return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def peak(gs):
            return np.array([max(g['metric'].max() for g in gs),b*max(g['curvature'].max() for g in gs),
                max(max(p[-1] for p in g['phase'])-1 for g in gs),
                *[max(q['penetration'] for g in gs for q in g['balls'] if q['sign']==s)/o['ball_scale'] for s in (-1,1)]])
        def objective(v,scale):return float(np.array(o['weights'])@(v/scale))


        stop=int(seed['shape_stop']);ctl=arc.Shape(Y,o['joint_shape_knots'],o['joint_frequency'],stop)
        rr=[angular.Registered(x,u,ctl,reg,cz) for x,u,_ in lay]
        def views(f,dh,all_grids=False):
            ng=3 if all_grids else 2;gm=[measure(f,i,rr[i],dh) for i in range(ng)];gn=[measure(f,i,None,dh) for i in range(ng)]
            q=peak(gm);v=peak(gn);q[[1,3,4]]=np.maximum(q[[1,3,4]],v[[1,3,4]])
            return q,[compact(g) for g in gm],[compact(g) for g in gn]
        def speed_data(f):
            nx,nu=o['speed_read'];x=np.unique(np.r_[0.,1.,(np.arange(nx)+.333)/nx]);u=2*np.pi*(np.arange(nu)+.431)/nu
            x0,u0=np.meshgrid(x,u,indexing='ij');t,v=reg.jets(x0,u0,cz);A,Q,_,_=ref.read(t[0]/reg.L);W=f.field(x,u)
            aa=A*t[1]**2+Q*v[1]**2;cc=A*t[1]*t[2]+Q*v[1]*v[2];bb=A*t[2]**2+Q*v[2]**2
            h=shoot.norm(W[1]);hu=shoot.norm(W[2]);rv=h/np.sqrt(aa)-1
            angular=hu/np.sqrt(bb)-1;cs=shoot.dot(W[1],W[2])/(h*hu)-cc/np.sqrt(aa*bb)
            turn=shoot.norm(np.cross(W[1],W[3]))/(h*h)
            n=np.cross(W[2],W[1]);n/=shoot.norm(n)[...,None]
            normal_curvature=shoot.dot(n,W[3])/(h*h)
            total=float(L)*np.trapezoid(turn,x,axis=0)
            return dict(maximum_meridian_curvature=float(np.max(turn/h)),maximum_absolute_meridian_normal_curvature=float(np.max(abs(normal_curvature))),
                radial_total_turn=[float(total.min()),float(total.max())],minimum_signed=float(rv.min()),maximum_signed=float(rv.max()),rms=float(np.sqrt(np.mean(rv**2))),
                angular_speed_rms=float(np.sqrt(np.mean(angular**2))),angular_cosine_rms=float(np.sqrt(np.mean(cs**2))))
        def ends(f,dh):
            dif=f.nodes[[0,-1]]-Y.nodes[[0,-1]];dif[1,0,0,2]-=dh
            g=[]
            for du,da in bound.ORD:
                g.append(np.max(np.sum(abs(dif[:,du])*f.modes[None,:,None]**da,axis=1),axis=1))
            return np.stack(g,axis=1).tolist()
        initial,gm,gn=views(Y,0.);sc=np.maximum(o['score_floors'],initial)
        S0=speed_data(Y);doc['initial']=dict(registered=gm,physical=gn,objectives=initial.tolist(),speed=S0);save()
        # Use actual source breaks at all four transition edges, including the open receiving collar.
        window=Y.x[[min(stop-1,int(abs(Y.x-f).argmin())) for f in o['velocity_window'][:3]]+[stop]]
        doc['target_window']=window.tolist();save()
        family=shoot.Paths(Y,reg,cz,ref,window,o['shoot_angles'],o['shoot_order'])
        best=None;lowest=None;rejected=[]
        def save_field(Z,dh,tag):
            f=out/(tag+'.npz')
            np.savez_compressed(f,x=Z.x,L=str(L),nodes=Z.nodes,labels=cz,reference=cfg['new_metric']['selected']['sha256'],
                original=cfg['coupled']['selected']['sha256'],from_pole_height=base['pole_height'],pole_height=base['pole_height']+dh,
                translation=dh,shape_stop=stop,label_domain=seed['label_domain'],label_knots=seed['label_knots'],
                label_frequency=int(seed['label_frequency']),label_modes=int(seed['label_modes']),flow_lambda=str(seed['flow_lambda']))
            with f.open('rb') as fd:h=hashlib.file_digest(fd,'sha256').hexdigest()
            return dict(name=f.name,bytes=f.stat().st_size,sha256=h)
        for i,(amp,align,dh) in enumerate(o['shots']):
            trial=dict(index=i,amplitude=amp,align=align,translation=dh);doc['shots'].append(trial);save()
            try:Z,info=family.construct(amp,align,dh,o['shoot_frequency'])
            except (ArithmeticError,np.linalg.LinAlgError) as ex:
                trial.update(error=str(ex));save();continue
            trial['root']=info;save()
            if Z is None:continue
            trial['parameters']=parent.save_npz(out,'convex-world-endpoint-parameters-%02d.npz'%i,u=family.u,parameters=family.last_parameters)
            h=ends(Z,dh);trial['two_full_angle_endpoint_jet_bounds']=h
            if np.max(h)>1e-10:raise ArithmeticError('A hard physical rim changed')
            z,gm,gn=views(Z,dh);speed=speed_data(Z)
            trial.update(objectives=z.tolist(),registered=gm,physical=gn,speed=speed)
            trial['analytic_disk_origin_bound']=float(np.sqrt(.486**2+(base['pole_height']+dh-.097*.486**2)**2))
            ch=certify(Z);trial['whole_graph']=ch
            if admissible(ch):
                k=objective(z,sc);trial['score']=k;trial['position']=save_field(Z,dh,'physical-speed-shot-%02d'%i)
                if best is None or k<best[0]:best=(k,i,Z,dh,ch)
                if lowest is None or speed['rms']<lowest[0]:lowest=(speed['rms'],i)
            else:rejected.append((objective(z,sc),i,Z,dh))
            save()
        doc['bounded_partial_shots']=[]
        for _,i,Z,d0 in sorted(rejected,key=lambda row:row[0])[:o['mixed_shots']]:
            for f0 in o['partial_fractions']:
                part=bound.Position(Y.x,Y.L,Y.nodes+f0*(Z.nodes-Y.nodes));dh=f0*d0
                ch=certify(part);item=dict(source_shot=i,physical_fraction=f0,whole_graph=ch);doc['bounded_partial_shots'].append(item);save()
                if not admissible(ch):continue
                z,gm,gn=views(part,dh);speed=speed_data(part);k=objective(z,sc)
                j=len(o['shots'])+len(doc['bounded_partial_shots'])-1
                item.update(index=j,objectives=z.tolist(),score=k,speed=speed,two_full_angle_endpoint_jet_bounds=ends(part,dh),
                    position=save_field(part,dh,'bounded-partial-physical-shot-%02d'%j));save()
                if best is None or k<best[0]:best=(k,j,part,dh,ch)
                if lowest is None or speed['rms']<lowest[0]:lowest=(speed['rms'],j)
        if best is None:
            field=Y;dh=0.;doc.update(retained_parent=True,chosen_index=None,lowest_speed_error_index=None)
        else:
            _,idx,field,dh,certificate=best;doc.update(retained_parent=False,chosen_index=idx,lowest_speed_error_index=lowest[1])
        doc['selected']=save_field(field,dh,'complete-wide-world-after-meridian-speed-shooting');doc['whole_graph']=certificate;doc['translation']=dh;save()
        if best is not None:
            doc['area_checks'].append(dict(tag='admitted_new_shot',**capacity.bounds(field,metric,pr,F(o['area_epsilon']),o['directed_area'])));save()
        doc['held']=[]
        for i,(x,u,p) in enumerate(lay):
            W=rr[i].field(field);Z=field.field(x,u)
            gm=angular.complete(fit.geometry(W,*p,shifted(dh),b),field,R,lam)
            gn=angular.complete(fit.geometry(Z,*p,shifted(dh),b),field,R,lam)
            f=parent.save_npz(out,'wide-physical-speed-shot-grid-%d.npz'%i,x=x,u=u,physical=Z,registered=W,preimage_x=rr[i].tx,
                preimage_u=rr[i].v,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,registered=compact(gm),physical=compact(gn),maximum_inverse_residual=rr[i].error));save()
        doc.update(status='complete',scope='Each convex solve is numerical at the stated angles and quadrature order, and its whole boundary displacement is independently re-integrated. The retained canonical Cartesian surface has its own measured angular and radial speed errors after finite angular projection and radial interpolation. The finite hard-position and all angularly registered derivatives are checked separately. The graph and bounding ball apply to the actual canonical surface. Whole curve speeds, exact attachment to the analytic donors, complete reach and convergence to the same target require further estimates.');save()
    except Exception as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
