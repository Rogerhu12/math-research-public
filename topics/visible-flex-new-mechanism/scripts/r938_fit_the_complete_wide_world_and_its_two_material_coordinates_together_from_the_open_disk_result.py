"""Fit the complete Cartesian graph and both registered coordinates by their common relative metric."""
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
import r938_solve_the_wide_shell_and_both_material_coordinates_in_one_pulled_back_metric_tensor as joint
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,old_height_programs=0,old_material_solves=0,old_disk_comparisons=0,old_path_steps=0,stages=[],area_checks=[],separate_effects=[])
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
        prev=read('open_collar','summary');seed=read('open_collar','selected')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');base=read('canonical','summary')
        if prev['status']!='complete' or prev['selected']!=cfg['open_collar']['selected'] or prev['metric']!=cfg['new_metric']['selected']:
            raise ValueError('Wrong harmonic source or metric')
        if str(seed['reference'])!=prev['metric']['sha256'] or str(seed['original'])!=cfg['gauss']['selected']['sha256']:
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
        doc.update(metric=cfg['new_metric']['selected'],physical_seed=cfg['open_collar']['selected'],label_guard=guard);save()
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
        def measure(Y,i,register=None):
            x,u,p=lay[i];W=register.field(Y) if register else Y.field(x,u)
            g=angular.complete(fit.geometry(W,*p,hard,b),Y,R,lam)
            return g
        def compact(g):
            return dict(**fit.summary(g),azimuth=g['az'],flow=g['transverse'])
        def peak(gs):
            return np.array([max(g['metric'].max() for g in gs),b*max(g['curvature'].max() for g in gs),
                max(max(p[-1] for p in g['phase'])-1 for g in gs),
                *[max(q['penetration'] for g in gs for q in g['balls'] if q['sign']==s)/o['ball_scale'] for s in (-1,1)]])
        def objective(v,scale):return float(np.array(o['weights'])@(v/scale))


        stop=int(seed['shape_stop']);shape=arc.Shape(neutral,o['joint_shape_knots'],o['joint_frequency'],stop)
        cshape=np.zeros(len(shape.terms));startlabel=cz.copy()
        doc['open_disk_starts_at']=float(Y.x[stop])
        doc['current_position_gauge']='All proposals use the same canonical native Cartesian coordinates. Both target labels move only on the free annulus.'
        def state():
            f=out/'wide-coupled-cartesian-field-and-two-material-labels.npz'
            np.savez_compressed(f,x=Y.x,L=str(L),nodes=Y.nodes,labels=cz,reference=cfg['new_metric']['selected']['sha256'],
                original=cfg['open_collar']['selected']['sha256'],shape_controls=cshape,neutral_nodes=neutral.nodes,
                shape_stop=stop,shape_frequency=o['joint_frequency'],shape_indices=shape.indices,
                label_domain=seed['label_domain'],label_knots=seed['label_knots'],label_frequency=int(seed['label_frequency']),
                label_modes=int(seed['label_modes']),flow_lambda=str(seed['flow_lambda']))
            with f.open('rb') as fd:h=hashlib.file_digest(fd,'sha256').hexdigest()
            doc.update(selected=dict(name=f.name,bytes=f.stat().st_size,sha256=h),whole_graph=certificate,label_guard=guard);save()
        def views(field,coordinate):
            regs=[angular.Registered(x,u,shape,reg,coordinate) for x,u,_ in lay[:2]]
            marked=[measure(field,i,r) for i,r in enumerate(regs)]
            native=[measure(field,i) for i in range(2)]
            z=peak(marked);nv=peak(native);z[[1,3,4]]=np.maximum(z[[1,3,4]],nv[[1,3,4]])
            return z,marked,native,regs
        val,gm,gn,rr=views(Y,cz);sc=np.maximum(o['score_floors'],val)
        doc['initial']=dict(registered=[compact(g) for g in gm],physical=[compact(g) for g in gn],objectives=val.tolist())
        state()
        nxx,nuu=o['joint_tensor_grid']
        xwork=np.sort(np.unique(np.r_[0,1,(np.arange(nxx)+.377)/nxx,Y.x[stop]]))
        uwork=np.pi*(np.arange(nuu)+.5)/(2*nuu)
        for it in range(o['joint_steps']):
            score=objective(val,sc)
            systems=[body.active(g,*lay[i][:2],hard,R,b,lam,shape,o) for i,g in enumerate(gn)]
            paths,pathread=arc.path_rows(Y,shape,o['through_length'],o);systems.append(paths)
            schedule=o['joint_priorities'][it]
            changed=dict(o,joint_metric_weight=schedule[0],total_area_weight=schedule[1],family_weights=list(o['family_weights']))
            for key in (3,4):changed['family_weights'][key]*=schedule[2]
            for key in (9,10):changed['family_weights'][key]*=schedule[3]
            changed['family_weights'][14]*=schedule[4]
            dx,dl,diag=joint.direction(Y,shape,reg,cz,ref,systems,xwork,uwork,changed)
            diag['priority']=schedule
            diag['physical_paths']=pathread
            row=dict(stage=it,solve=diag,direction=dump('coupled-Cartesian-and-label-proposal-%d.json'%it,dict(shape=dx.tolist(),labels=dl.tolist())),
                trials=[],accepted=0);doc['stages'].append(row);save()
            candidates=[]
            # Retain the independent label and shape effects of the first direction at its smallest test scale.
            # Pure label changes leave the spatial image exactly fixed.
            if it==0:
                f0=min(o['joint_fractions'])
                for key,ns,nl in [('labels_alone',cshape,cz+f0*dl),('shape_alone',cshape+f0*dx,cz)]:
                    gg=reg.guard(nl);eff=dict(case=key,amplitude=f0,whole_label=gg)
                    if gg['passed']:
                        Z=Y if key=='labels_alone' else shape.field(ns)
                        q,_,_,_=views(Z,nl);eff['objectives']=q.tolist()
                    doc['separate_effects'].append(eff);save()
            for factor in o['joint_fractions']:
                cx=cshape+factor*dx;cl=cz+factor*dl
                gg=reg.guard(cl);tr=dict(fraction=factor,label_guard=gg);row['trials'].append(tr)
                if not gg['passed']:save();continue
                Z=shape.field(cx);z,ag,an,ar=views(Z,cl);cost=objective(z,sc)
                tr.update(score=cost,objectives=z.tolist(),registered_metrics=[float(np.max(g['metric'])) for g in ag],
                    native_curvatures=[float(np.max(g['curvature'])) for g in an])
                if cost<score-o['gain'] and np.all(z<=np.maximum(val,o['score_floors'])*o['slack']):
                    candidates.append((cost,factor,cx,cl,z,Z,gg,len(row['trials'])-1,ag,an,ar))
                save()
            accepted=False
            for _,factor,cx,cl,z,Z,gg,j,ag,an,ar in sorted(candidates,key=lambda d:d[0]):
                test=certify(Z);row['trials'][j]['physical_certificate']=test;save()
                if admissible(test):
                    Y,cshape,cz,guard,certificate=Z,cx,cl,gg,test
                    val,gm,gn,rr=z,ag,an,ar
                    row['accepted']=factor;accepted=True;break
            state()
            if not accepted:continue
        if np.any(cshape):
            doc['area_checks'].append(dict(tag='new_joint_physical_graph',**capacity.bounds(Y,metric,pr,F(o['area_epsilon']),o['directed_area'])));save()
        doc['held']=[]
        for i,(x,u,p) in enumerate(lay):
            r=angular.Registered(x,u,shape,reg,cz);W=r.field(Y);Z=Y.field(x,u)
            gm=angular.complete(fit.geometry(W,*p,hard,b),Y,R,lam);gn=angular.complete(fit.geometry(Z,*p,hard,b),Y,R,lam)
            f=parent.save_npz(out,'complete-coupled-wide-grid-%d.npz'%i,x=x,u=u,physical=Z,registered=W,preimage_x=r.tx,preimage_u=r.v,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,registered=compact(gm),physical=compact(gn),maximum_inverse_residual=r.error));save()
        doc['open_collar_node_gap']=float(np.max(abs(Y.nodes[stop:]-neutral.nodes[stop:])))
        doc['label_change']=float(np.max(abs(cz-startlabel)))
        doc.update(status='complete',scope='Target metric fixed on its material coordinates. The whole-graph origin-ball and orientation checks and the rational label contraction concern the finite canonical position and its smooth material reparameterization. The curvature, full metric and normal ball distances are finite spatial evaluations. The two artificial single-block changes are diagnostics.');state()
    except Exception as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
