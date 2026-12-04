"""Bracket the fixed target area in actual registered annuli and compare positive density coordinates on each root."""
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
        prev=read('meridians','summary');seed=read('meridians','selected');fast=read('meridians','radial')
        previous_lat=read('latitudes','summary');other=read('latitudes','selected')
        metric=read('new_metric','selected');pr=read('new_metric','summary')
        edge=read('chart','definition');base=read('canonical','summary')
        if prev['status']!='complete' or prev['selected']!=cfg['meridians']['selected'] or prev['metric']!=cfg['new_metric']['selected']:
            raise ValueError('Wrong harmonic source or metric')
        if str(seed['reference'])!=prev['metric']['sha256'] or str(seed['original'])!=cfg['coupled']['selected']['sha256']:
            raise ValueError('Changed geometry ancestry')
        L=F(metric['length']);Rq=F(base['radius']);R=float(Rq);b=R/5;lam=float(F(str(seed['flow_lambda'])))
        ref=green.Metric(metric,pr);hard,_,_=parent.endpoints(edge,base['pole_height'],o['boundary_samples'])
        if (prev['chosen_index']!=0 or prev['lowest_speed_error_index']!=3 or
                prev['shots'][3]['position']!=cfg['meridians']['radial'] or float(seed['translation'])!=0
                or float(fast['translation'])!=0 or str(fast['reference'])!=str(seed['reference'])):
            raise ValueError('The two paid shot states are not the selected distinct fields')
        for k in ('x','labels','label_domain','label_knots','shape_stop','flow_lambda'):
            if not np.array_equal(seed[k],fast[k]):raise ValueError('Paid charts disagree on '+k)
        neutral=bound.Position(seed['x'],L,seed['nodes']);Y=neutral
        Yfast=bound.Position(fast['x'],L,fast['nodes'])
        if (previous_lat['selected']!=cfg['latitudes']['selected'] or previous_lat['physical_seed']!=cfg['meridians']['selected']
                or previous_lat['metric']!=prev['metric'] or str(other['angular_parent'])!=cfg['meridians']['selected']['sha256']
                or not np.array_equal(other['labels'],seed['labels'])):
            raise ValueError('The actual closed-latitude state changed')
        Ylat=bound.Position(other['x'],L,other['nodes'])
        if not np.array_equal(Ylat.nodes[[0,-1]],Y.nodes[[0,-1]]):raise ValueError('The latitude branch changed a hard rim')
        if not np.array_equal(Y.nodes[[0,-1]],Yfast.nodes[[0,-1]]):raise ValueError('Hard rims differ')
        if max(np.max(abs(Y.nodes[i,:,:edge[side].shape[1]]-edge[side])) for i,side in ((0,'original_left'),(-1,'original_right')))>1e-14:
            raise ValueError('Finite registered hard primary triples changed')
        labelshape=bound.Position(seed['label_domain'],L,np.zeros((len(seed['label_domain']),3,1,3),dtype=complex))
        labelspace=body.Basis(labelshape,seed['label_knots'],int(seed['label_frequency']))
        reg=core.Labels(labelspace,int(seed['label_modes']));cz=seed['labels'];guard=reg.guard(cz)
        if guard!=prev['label_guard'] or not guard['passed']:raise ValueError('Harmonic labels changed')
        certificate=prev['whole_graph']
        if not (certificate[-1]['within_ball'] and certificate[-1]['graph']):raise ValueError('Uncertified starting graph')
        doc.update(metric=cfg['new_metric']['selected'],physical_seed=cfg['meridians']['selected'],radial_seed=cfg['meridians']['radial'],label_guard=guard);save()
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
        # The two baseline comparison grids were already read on these exact states.
        goal=path.physical_target(ref,60);goal2=path.physical_target(ref,90)
        A0=prev['area_checks'][-1];A1=previous_lat['area_checks'][-1]
        target_range=A0['whole_target_area'];doc.update(
            target_quadrature=[goal,goal2],new_density_trials=0,known_low_areas=[A0['whole_physical_area'],A1['whole_physical_area']]);save()
        def enclose_area(Z):
            return capacity.bounds(Z,metric,pr,F(o['area_epsilon']),o['directed_area'])
        high=Yfast;hid=cfg['meridians']['radial']['sha256'];upper=enclose_area(high)
        doc['high_endpoint_area']=upper;save()
        inputs=[('meridian',Y,A0,cfg['meridians']['selected']['sha256']),
                ('latitude',Ylat,A1,cfg['latitudes']['selected']['sha256'])]
        def membership(Z):
            tab=bound.TrigTable(o['certificate_angles'][0],len(Z.modes))
            z=bound.proof(Z,tab,lam,Rq)
            return z
        # These auxiliary shapes are tried only if the existing high endpoint is below the true target.
        if upper['whole_physical_area'][0]<=target_range[1]:
            for step in o['fallback_extensions']:
                H=path.interpolate(Y,Yfast,step);gc=membership(H);rec=dict(fraction=step,whole_graph=gc)
                doc.setdefault('fallback_shapes',[]).append(rec);save()
                if not (gc['graph'] and gc['within_ball']):continue
                u1=enclose_area(H);rec['area']=u1;save()
                if u1['whole_physical_area'][0]>target_range[1]:
                    upper=u1;high=H;hid='affine extension '+str(step);break
        def state(Z,tag,lo,fraction):
            f=out/(tag+'.npz')
            np.savez_compressed(f,x=Z.x,L=str(L),nodes=Z.nodes,labels=cz,source_low=lo,source_high=hid,fraction=fraction,
                    reference=cfg['new_metric']['selected']['sha256'],pole_height=base['pole_height'],translation=0.,shape_stop=stop,
                    label_domain=seed['label_domain'],label_knots=seed['label_knots'],label_frequency=int(seed['label_frequency']),
                    label_modes=int(seed['label_modes']),flow_lambda=str(seed['flow_lambda']))
            with f.open('rb') as fd:s=hashlib.file_digest(fd,'sha256').hexdigest()
            return dict(name=f.name,bytes=f.stat().st_size,sha256=s)
        def parameters(fam,rate,tag):
            return parent.save_npz(out,tag+'.npz',knots=fam.knots,omega=fam.background,delta=fam.difference,
                                  h_num=np.array([str(v.numerator) for v in fam.h]),h_den=np.array([str(v.denominator) for v in fam.h]),
                                  fraction=rate,original_labels=cz)
        def grstat(W,p):
            T,U=W[1:3];A=p[0][:,None];Q=p[1][:,None];det=np.linalg.norm(np.cross(U,T),axis=-1)/np.sqrt(A*Q)
            trace=shoot.dot(T,T)/A+shoot.dot(U,U)/Q
            return dict(area_ratio=[float(det.min()),float(det.max())],maximum_area_error=float(np.max(abs(det-1))),
                tracefree_excess=float(np.max(trace/det-2)),mean_absolute_area_error=float(np.mean(abs(det-1))))
        best=None;best_range=None
        if upper['whole_physical_area'][0]<=target_range[1]:
            doc.update(status='complete_without_strict_upper_area',selected=None);save();return
        for idx,(name,low,lower,lohash) in enumerate(inputs):
            br=dict(source_low=lohash,source_high=hid,low_area=lower['whole_physical_area'],high_area=upper['whole_physical_area']);doc['branches'].append(br);save()
            if lower['whole_physical_area'][1]>=target_range[0]:raise ValueError('Left area is not strictly below')
            proofs=[]
            for nang in o['path_angles']:
                proof=path.path_graph(low,high,bound.TrigTable(nang,len(low.modes)),lam,Rq,o['path_depth'])
                proofs.append(proof)
                if proof['whole_graph'] and proof['within_ball']:break
            br['path_certificates']=proofs;br['existence_bracket']=bool(proof['whole_graph'] and proof['within_ball']);save()
            order,n0=tuple(o['area_root_orders'][0]);c0=path.Area(low,high,order,n0).root(goal)
            order,n1=tuple(o['area_root_orders'][1]);fine=path.Area(low,high,order,n1);c1=fine.root(goal2)
            br['coarse_root']=c0;br['fine_root']=c1;save()
            if c0 is None or c1 is None:continue
            aa=c1['fraction'];Z=path.interpolate(low,high,aa);proof=membership(Z)
            br.update(independent_fraction_difference=abs(aa-c0['fraction']),fine_at_coarse_residual=fine.value(c0['fraction'])-goal2,
                      actual_root_graph=proof,endpoint_bounds=ends(Z,0.))
            if np.max(br['endpoint_bounds'])>1e-12:raise ValueError('Both hard rims must be fixed')
            if not(proof['graph'] and proof['within_ball']):save();continue
            br['position']=state(Z,'wide-area-root-'+name,lohash,aa)
            cap=enclose_area(Z);doc['area_checks'].append(dict(tag=name,**cap));save()
            z,gm,gn=views(Z,0.);br.update(old_register_objectives=z.tolist(),old_register=gm,fixed_world=gn)
            fam=mass.Family(Z,reg,cz,ref,o['density_chart'])
            br['changes']=[]
            for rate in o['density_fractions']:
                row=dict(fraction=rate);br['changes'].append(row);C,guard=fam.make(rate);row['guard']=guard;doc['new_density_trials']+=1;save()
                if C is None:continue
                rec=[];registration=[]
                for lid,(x,u,p) in enumerate(lay[:2]):
                    W,xn,un,iv=C.field(Z,rr[lid]);g=angular.complete(fit.geometry(W,*p,shifted(0.),b),Z,R,lam)
                    rec.append(g);registration.append(dict(inverse=iv,metrics=compact(g),determinant=grstat(W,p)))
                row['grids']=registration;score=max(g['metric'].max() for g in rec)+o['area_weight']*max(v['determinant']['maximum_area_error'] for v in registration)
                row['score']=float(score);row['chart']=parameters(fam,rate,'two-clamped-material-maps-%s-%s'%(name,rate));save()
                if best is None or score<best[0]:best=(score,idx,rate,Z,C,br['position'],row['chart'])
        if best is None:
            doc.update(status='complete_without_admitted_chart',selected=None);save();return
        _,i,rate,Z,C,pos,params=best;doc.update(chosen_branch=i,chosen_density_fraction=rate,selected=pos,material= params,held=[]);save()
        for lid,(x,u,p) in enumerate(lay):
            W,xn,un,iv=C.field(Z,rr[lid]);V=Z.field(x,u)
            gm=angular.complete(fit.geometry(W,*p,hard,b),Z,R,lam);gn=angular.complete(fit.geometry(V,*p,hard,b),Z,R,lam)
            file=parent.save_npz(out,'wide-area-registered-six-jet-grid-%d.npz'%lid,x=x,u=u,registered=W,physical=V,
                preimage_x=xn,preimage_u=un,A=p[0],Q=p[1],K=p[2])
            doc['held'].append(dict(file=file,registered=compact(gm),physical=compact(gn),inverse=iv,determinant=grstat(W,p)));save()
        doc.update(status='complete',scope='Strict areas on both ends and the continuous affine graph proof give an exact area-attaining member of each admitted pencil. A numerical root has independent quadrature and its own directed area interval. The positive cubics are exact rational definitions evaluated in binary64. Their mass matches those finite densities. The resulting material maps are tested against the actual physical and target six-jets. The full tangential metric, analytic donor gluing, total reach and refinement require their own proofs.');save()
    except Exception as err:doc.update(status='partial',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
