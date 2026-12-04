"""Restore the measured Smyth collar and change the short physical rim-to-rim paths of the wide surface."""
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
core=angular.core;body=core.body;fit=parent.fit;sphere=parent.sphere
def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='enter',old_green_integrations=0,old_spatial_directions=0,old_world_amplitudes=0,old_height_programs=0,old_material_solves=0,stages=[],area_checks=[],collar_trials=[],cubic_witnesses=[])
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
        prev=read('gauss','summary');seed=read('gauss','selected');earlier=read('harmonic','selected')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');base=read('canonical','summary')
        if prev['status']!='complete' or prev['selected']!=cfg['gauss']['selected'] or prev['metric']!=cfg['new_metric']['selected']:
            raise ValueError('Wrong harmonic source or metric')
        if str(seed['reference'])!=prev['metric']['sha256'] or str(seed['original'])!=cfg['harmonic']['selected']['sha256']:
            raise ValueError('Changed geometry ancestry')
        L=F(metric['length']);Rq=F(base['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        ref=green.Metric(metric,pr);hard,_,_=parent.endpoints(edge,base['pole_height'],o['boundary_samples'])
        neutral=bound.Position(seed['x'],L,seed['nodes']);Y=neutral
        if max(np.max(abs(Y.nodes[i,:,:edge[side].shape[1]]-edge[side])) for i,side in ((0,'original_left'),(-1,'original_right')))>1e-14:
            raise ValueError('Finite registered hard primary triples changed')
        labelspace=body.Basis(Y,seed['label_knots'],int(seed['label_frequency']))
        reg=core.Labels(labelspace,int(seed['label_modes']));cz=seed['labels'];guard=reg.guard(cz)
        if guard!=prev['label_guard'] or not guard['passed']:raise ValueError('Harmonic labels changed')
        certificate=prev['whole_graph']
        if not (certificate[-1]['within_ball'] and certificate[-1]['graph']):raise ValueError('Uncertified starting graph')
        doc.update(metric=cfg['new_metric']['selected'],physical_seed=cfg['gauss']['selected'],label_guard=guard);save()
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

        witness=(o['witness_x'],o['witness_u'])
        D=read('disk','state');disk=seam.Disk(D,Y,o['disk_arc'],base['pole_height'])
        doc['archived_disk']=dict(identity=cfg['disk']['state'],arc=o['disk_arc'],current_height=base['pole_height'],
            original_height=float(D['height']),raw_pose_comparison=disk.paid_pose_read,quarter=disk.pose,
            full_primary_sup_correction=disk.primary_gap,admitted=disk.registered);save()
        G=read('green','position');raw=bound.reconstruct(G,L,edge)
        for tag,field in [('full_cartesian_Green',raw),('older_height_and_harmonic_labels',bound.Position(earlier['x'],L,earlier['nodes'])),('accepted_area_and_Gauss_field',Y)]:
            w=seam.exact_acceleration(field,*witness)
            doc['cubic_witnesses'].append(dict(tag=tag,**w));save()
        def systems(field,space):
            rr=[angular.Registered(x,u,space,reg,cz) for x,u,_ in lay[:2]]
            gm=[measure(field,i,r) for i,r in enumerate(rr)]
            gn=[measure(field,i) for i in (0,1)]
            z=peak(gm);v=peak(gn);z[[1,3,4]]=np.maximum(z[[1,3,4]],v[[1,3,4]])
            return z,gm,gn,rr
        def area_test(field,tag):
            d=capacity.bounds(field,metric,pr,F(o['area_epsilon']),o['directed_area'])
            doc['area_checks'].append(dict(tag=tag,**d));save()
        native0=Y;stop=len(native0.x)-1
        shape=arc.Shape(Y,o['shape_knots'],o['frequency'],stop)
        val,gm,gn,registered=systems(Y,shape);sc=np.maximum(o['score_floors'],val);best=objective(val,sc)
        doc['initial']=dict(registered=[compact(g) for g in gm],physical=[compact(g) for g in gn],score=best);save()
        # Preserve the prior accepted object separately. Explore the new
        # continuous-disk family as its own branch whenever its graph is certified.
        best=np.inf
        if disk.registered:
            for a,q,modes in o['disk_joins']:
                i0=int(abs(native0.x-a).argmin());i1=int(abs(native0.x-q).argmin())
                Q=seam.replace_field(native0,disk,i0,i1,modes);newstop=int(np.searchsorted(Q.x,native0.x[i1]))
                B=arc.Shape(Q,o['shape_knots'],o['frequency'],newstop)
                z,mg,ng,r=systems(Q,B);cost=objective(z,sc)
                ch=certify(Q);cap_arc=disk.terminal+float(L)*(1-Q.x[newstop])
                row=dict(wanted=[a,q,modes],join=[float(native0.x[i0]),float(native0.x[i1])],
                    modulus=modes,nodes=len(Q.x),largest_original_disk_distance=cap_arc,score=cost,objectives=z.tolist(),
                    true_chart=ch,actual_cubic_witness=seam.exact_acceleration(Q,*witness),registered=[compact(g) for g in mg],physical=[compact(g) for g in ng])
                doc['collar_trials'].append(row);save()
                if admissible(ch) and cost<best:
                    best=cost;Y,shape,registered,stop,certificate=Q,B,r,newstop,ch;doc['chosen_disk_join']=row['wanted']
        neutral=Y;cshape=np.zeros(len(shape.terms))
        doc['opened_disk_starts_at']=float(Y.x[stop]);save()
        target_length=float(np.mean(prev['area_checks'][-1]['physical_meridian_lengths']))
        def state():
            f=out/'complete-wide-open-receiving-collar-and-short-path-changes.npz'
            np.savez_compressed(f,x=Y.x,L=str(L),nodes=Y.nodes,labels=cz,reference=cfg['new_metric']['selected']['sha256'],
                original=cfg['gauss']['selected']['sha256'],shape_controls=cshape,neutral_nodes=neutral.nodes,shape_indices=shape.indices,
                shape_stop=stop,shape_frequency=o['frequency'],label_domain=seed['x'],label_knots=seed['label_knots'],
                label_frequency=int(seed['label_frequency']),label_modes=int(seed['label_modes']),flow_lambda=str(seed['flow_lambda']))
            with f.open('rb') as fd:sha=hashlib.file_digest(fd,'sha256').hexdigest()
            doc.update(selected=dict(name=f.name,bytes=f.stat().st_size,sha256=sha),whole_graph=certificate);save()
        state()
        for it in range(o['shape_steps']):
            native=[measure(Y,i) for i in (0,1)];marked=[measure(Y,i,r) for i,r in enumerate(registered)]
            vals=peak(marked);with_native=peak(native);vals[[1,3,4]]=np.maximum(vals[[1,3,4]],with_native[[1,3,4]])
            score=objective(vals,sc)
            rows=[body.active(g,*lay[i][:2],hard,R,b,lam,r,o) for i,(g,r) in enumerate(zip(marked,registered,strict=True))]
            # The physical source/target contacts of the unchanged working
            # grids contribute even after their new material labels move.
            for i,g in enumerate(native):
                A,f,k,T=body.active(g,*lay[i][:2],hard,R,b,lam,shape,o);take=np.isin(k,[3,4,5,6,7,9,10])
                rows.append((A[take],f[take],k[take],T))
            constraints=[];extra=dict(o,curvature_budget=1/b)
            for i,r in enumerate(registered):
                sys,details=project.area_rows(marked[i],*lay[i][:2],ref,r,extra)
                rows.append(sys);constraints.append(details)
            pathsys,path_read=arc.path_rows(Y,shape,target_length,o);rows.append(pathsys)
            d,diag=project.choose(rows,o);diag['rim_path_supports']=path_read;diag['projected_curvatures_and_band_rows']=constraints;srow=dict(stage=it,solve=diag,direction=dump('registered-wide-spatial-direction-%d.json'%it,d.tolist()),trials=[],accepted=0)
            doc['stages'].append(srow);save();cand=[]
            for fraction in o['fractions']:
                cc=cshape+fraction*d;Z=shape.field(cc)
                g=[measure(Z,i,r) for i,r in enumerate(registered)];n=[measure(Z,i) for i in (0,1)]
                z=peak(g);native_peaks=peak(n);z[[1,3,4]]=np.maximum(z[[1,3,4]],native_peaks[[1,3,4]])
                cost=objective(z,sc);srow['trials'].append(dict(fraction=fraction,score=cost,objectives=z.tolist(),native=native_peaks.tolist()));save()
                if cost<score-o['gain'] and np.all(z<=np.maximum(vals,o['score_floors'])*o['slack']):
                    cand.append((cost,fraction,cc,Z,len(srow['trials'])-1))
            selected=False
            for _,fraction,cc,Z,j in sorted(cand,key=lambda v:v[0]):
                ch=certify(Z);srow['trials'][j]['whole_curve']=ch;save()
                if admissible(ch):Y,cshape,certificate=Z,cc,ch;srow['accepted']=fraction;selected=True;break
            state()
            if not selected:break

        if np.any(cshape) or doc.get('chosen_disk_join'):area_test(Y,'accepted_collar_and_rim_paths')
        doc['final_cubic_at_previous_peak']=seam.exact_acceleration(Y,*witness);save()
        doc['held']=[]
        for i,(x,u,p) in enumerate(lay):
            r=angular.Registered(x,u,shape,reg,cz);W=r.field(Y);Z=Y.field(x,u)
            gm=angular.complete(fit.geometry(W,*p,hard,b),Y,R,lam);gn=angular.complete(fit.geometry(Z,*p,hard,b),Y,R,lam)
            f=parent.save_npz(out,'wide-physical-collar-and-path-grid-%d.npz'%i,x=x,u=u,physical=Z,registered=W,preimage_x=r.tx,preimage_u=r.v,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=f,registered=compact(gm),physical=compact(gn),maximum_inverse_residual=r.error));save()
        doc.update(status='complete',scope='The directed area intervals and radial band capacity restrictions apply to arbitrary degree-one reparameterizations that preserve the two given physical rims. A failure excludes only that fixed world on the given tolerance and reference. The spatial fits change that world, keeping the archived harmonic registration as a diffeomorphism. The Gauss branch projections are sampled local proposals. All curvature, registered metric and contact evaluations are physical finite reads. The continuous graph and origin-ball certificates do not establish the complete reach or the analytic hard-rim errors.');state()
    except Exception as err:
        doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
