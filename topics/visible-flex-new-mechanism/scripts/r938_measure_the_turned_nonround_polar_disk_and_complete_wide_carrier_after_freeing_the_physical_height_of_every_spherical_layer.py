"""Continue the physically bounded wide surface with radial-sphere shape fields and a moving polar pose."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_join_both_actual_wide_donors_by_new_nonconvex_fixed_height_meridians_and_test_the_full_material_and_world_charts as old
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as model
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
G=old.G;mat=old.mat

import r938_confine_the_high_angular_components_of_the_two_true_wide_rim_jets_to_short_physical_collars as cuttail
import r938_follow_the_true_perpendicular_meridians_and_their_jacobi_fields_between_both_wide_material_rims as geo
from r938_fit_the_actual_nonconvex_wide_world_with_just_two_equal_mirror_meridians_and_test_all_registered_offsets import meridians

import r938_register_the_wide_world_by_the_two_opposed_normal_fans_and_a_positive_physical_arclength_clock as dual
import r938_vary_the_true_cartesian_wide_surface_at_the_two_fan_labels_and_their_frozen_rotational_metric as metric
import r938_transport_both_wide_material_coordinates_and_the_world_tangents_on_the_frozen_two_fan_metric as relabel
import r938_differentiate_the_actual_reflected_wide_diameter_inside_the_curvature_and_both_rolling_ball_budgets as budget
import r938_differentiate_the_entire_registered_wide_normal_geodesic_and_its_jacobi_field_under_a_physical_shape_change as tangent
import r938_exchange_the_true_focal_width_against_curvature_and_two_moving_ball_contacts_of_the_wide_surface as exchange
import r938_vary_the_actual_nonround_wide_polar_disk_and_the_full_nonconvex_annulus_with_one_common_mirror_clock as joint

import r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims as shape
import r938_optimize_the_curvature_and_two_rolling_ball_contacts_of_a_bounded_wide_surface_on_the_registered_metric as solve
import r938_bound_wide_distances_to_an_entire_hard_rim_through_ordered_world_heights_and_actual_short_chord_chains as path

import r938_choose_the_inverse_radial_lapse_and_material_radius_under_two_separate_full_bernstein_gauss_cones as clocks
import r938_move_the_complete_wide_surface_inward_and_outward_independently_while_changing_its_two_material_labels as new

import r938_redistribute_the_latitudes_of_each_true_wide_radius_sphere_and_turn_its_entire_polar_disk_in_space as warp
import r938_fit_the_wide_spherical_latitude_map_and_moving_polar_pose_against_both_physical_contacts_and_material_labels as ops

class CapRays(joint.Physical):
    def __init__(self,space,p,n):
        self.space=space;self.coef=p;self.world=space.world;self.base_reader=joint.Physical(space.world,n)
    def field(self,x,phi):
        return self.space.field(x,phi,self.coef,self.base_reader)
    def single(self,x,phi):
        return self.field(np.full_like(phi,x),phi)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the moving disk and nonconvex annulus',stages=[],charts=[],old_LPs=0,old_line_trials=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;old.geom.write_json(out/'summary.json',d)
    def load(g,k):
        q=cfg[g][k];p=a.input/g/q['name'];b=p.read_bytes()
        assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        prev=load('equal_sections','summary');rec=prev['worlds'][2];assert rec['status']=='complete' and rec['proposal']['bump']==1
        D=load('port','selected')
        _,hard=old.parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        left=hard[0].hard;cc=load('shape','rim');S,H,cut=[float(cc[k]) for k in ('S','H','cut')];L=o['material_length'];r=o['design_reach'];o['necessary_reach']=H/5
        pick=rec['proposal'];h,axis=o['radial_graph_poles'][pick['port']]
        cap=(S,H,cut,h,int(axis),L);lo=o['true_material_strips'];hi=1-lo;P=G.Port(left,lo);Q=G.Port(None,hi,cap)
        b,w=np.polynomial.legendre.leggauss(o['hard_collar_order']);t=lo*(1+b)/2;w=lo*w/2
        edges=[(G.Port(left,x),a) for x,a in zip(t,w)]+[(G.Port(None,1-x,cap),a) for x,a in zip(t,w)]
        seed=G.World(P,Q,G.Bump(*o['controlled_accelerations'][pick['bump']]),False,pick['length'],o['section_order'],edges,pick['end_width'])
        prevnew=load('rim_tail','summary');assert prevnew['status']=='complete' and len(prevnew['stages'])==6
        sc=prevnew['selected_collar'];recipe=(sc['degree'],sc['width'],sc['amplitude_release'])
        factory=joint.Donors(seed,(S,H,cut,axis,L,lo),recipe,o)
        frozen=load('codesigned','controls');receipt=load('codesigned','summary')
        if receipt['status']!='complete' or not receipt['selected_metric_certificate']['passed']:raise ValueError('Missing the preceding complete wide body')
        h=float(frozen['h']);params=frozen['from_physical'];oldlabels=frozen['labels'];oldshape=frozen['shape']
        spec=frozen['recipe'];r=spec[0]/5;state=frozen['metric']
        space0=tangent.Interior(factory.family(h),o['additional_knots'],o['additional_degree'])
        world=tangent.World(space0,params);z=load('registered','clock');chart=relabel.restore(world,o,z)
        lab=ops.Marking(o['label_knots'],o['label_degree']);initial_labels=lab.embed(oldlabels)
        controls=shape.Controls(o['bounded_knots'],o['bounded_degree'])
        parent=new.Surface(world,controls,spec)
        edges=clocks.Edges(load('analytic_metric','selected'),load('analytic_metric','summary'),L,S,cut)
        profile=clocks.Profiles(edges,frozen['knots'],o['new_clock_curvature'])
        tab=joint.Physical(world,o['metric_step_angles'])
        c=load('codesigned','physical');px=c['x'][::17];pu=c['phi'][::23]
        replay=solve.Native(parent,px,pu).read(oldshape).reshape(6,len(px),len(pu),3)
        err=np.max(abs(replay-c['six'][:,::17,::23]),axis=(1,2,3));assert max(err)<1e-8
        loz,hiz,proof=ops.hard_window(left,lo,L,S,H,cut,hi,receipt['directed_end_domains']['round_comparison_error'])
        startz=loz;endz=min(1.23,hiz)
        knots=loz+np.array(o['shell_z_knots'])*(endz-loz);turn=(loz+.018,min(1.18,hiz))
        shell=warp.Shells(knots,o['shell_modes'],turn);space=ops.World(parent,oldshape,shell);zero=np.zeros(shell.size)
        if not(endz<=hiz and loz<turn[0]<turn[1]<=hiz):raise ValueError('The deformation touches a physical donor')
        mat0=load('codesigned','material');ts=mat0['t'][::11];us=mat0['u'][::15]
        news=new.Material(space,chart,lab,ts,us,None)
        FM=news.read(zero,initial_labels,profile,state)[3]
        er=np.max(abs(FM-mat0['six'][:,::11,::15]),axis=(1,2,3));assert max(er)<2e-7
        d.update(parent_physical=err.tolist(),parent_material=er.tolist(),physical_window=proof,knots=knots.tolist(),turn=turn,
                 fixed_metric_sha256=cfg['codesigned']['controls']['sha256'],recipes=[],branches=[],status='measuring true new cap poses and radial-sphere deformations');save()
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        mask=np.abs(Xn[:,2])<.325
        hx=joint.Experiment(factory,left,Xn[mask],Nn[mask],o['linear_spatial_check'],o).ports(h)[0];hard=ops.Hard(hx,int(mask.sum()))
        def native(spec,deep=False):
            nx,nu,sh=spec
            x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,space0.knots,world.end_width,1-world.end_width,
                              np.linspace(.015,.072,34 if deep else 15),.0392156862745098,.041666666666666664])
            p=2*np.pi*(np.arange(nu)+sh)/nu
            local=np.arange(4)[:,None,None]*np.pi/2+np.array([-1,1])[None,:,None]*np.array([.284,.329,.37230314597360487,.408,.473])[None,None,:]
            return x,np.unique(np.mod(np.r_[p,local.ravel(),0,np.pi/2,np.pi,1.5*np.pi],2*np.pi))
        def material(spec):
            nx,nu,sh=spec
            return np.unique(np.r_[lo+(hi-lo)*(1-np.cos(np.linspace(0,np.pi,nx)))/2,np.linspace(.008,.067,13),.020598082245931442,.02618364358175451]),2*np.pi*(np.arange(nu)+sh)/nu
        def sites(geo0,met0,chains):
            return (ops.Native(space,*native(geo0)),new.Material(space,chart,lab,*material(met0),tab),path.PathRows(space,chains))
        def read(grid,p,labels,diff=False):
            geo0,sp=ops.geometry(grid[0],p,hard,diff,o)
            met,v,J,_,_=grid[1].read(p,labels,profile,state,diff)
            # The working path radius is a fixed sufficient budget. Actual endpoint diameter moves in curvature and contacts.
            route,dp=grid[2].read(p,r,diff)
            return dict(geometry=geo0,material=met,paths=route),(sp,v,J,route,dp)
        def merit(rep,ws):
            a,b,hp=rep['geometry'],rep['material'],rep['paths'];rad=a['radius']
            return float(ws@np.array([rad*max(a['curvature'],o['fixed_shoulder_peak']),
                1+o['dynamic_ball_weight']*max(q['penetration'] for q in a['balls'])/rad,
                b['maximum']+.15*b['rms'],o['bounded_distance_weight']*hp['spread']]))
        weights=np.asarray(o['shell_select_weights']);paid=None;small=None
        if 'measured_seeds' in cfg:
            parent_receipt=load('measured_seeds','summary')
            paid=parent_receipt['recipes']
            if len(paid)!=len(o['shell_seeds']) or parent_receipt['physical_window']!=proof or parent_receipt['knots']!=knots.tolist() or parent_receipt['turn']!=list(turn):
                raise ValueError('Recovered physical pose seeds belong to another world')
            d['recovered_seed_readings']=len(paid)
        else:small=sites(o['shell_seed_grid'],o['shell_seed_material'],o['shell_seed_paths'])
        options=[]
        for j,(wx,wy,wz,shapeamp) in enumerate(o['shell_seeds']):
            p=zero.copy();p[-3:]=wx,wy,wz
            co=p[:-3].reshape(shell.n,-1);y=np.linspace(0,1,shell.n)
            co[:,0]=shapeamp*(np.sin(2*np.pi*y)-.45*np.sin(4*np.pi*y))
            co[:,1]=shapeamp*.65*np.cos(2*np.pi*y)
            domain=shell.chart_bound(p,spec[0])
            if not domain['passed']:raise ValueError('A pose seed lost its ambient diffeomorphism')
            if paid is None:info,_=read(small,p,initial_labels)
            else:
                row=paid[j]
                if row['index']!=j or row['domain']!=domain:raise ValueError('Seed domain or order changed')
                info=row['field']
            cost=merit(info,weights)
            options.append((cost,j,p.copy()));d['recipes'].append(dict(index=j,field=info,cost=cost,domain=domain));save()
        del small
        best=min(options,key=lambda x:x[0])
        other=min([q for q in options if q[1]!=best[1] and np.linalg.norm(q[2][-3:-1])>.015],key=lambda x:x[0])
        work=sites(o['shell_work_grid'],o['shell_work_material'],o['shell_work_paths'])
        held=sites(o['shell_check_grid'],o['shell_check_material'],o['shell_check_paths'])
        states=[]
        for branch,(_,seed,p0) in enumerate((best,other)):
            p=p0.copy();labels=initial_labels.copy();log=dict(index=branch,seed=seed,stages=[])
            d['branches'].append(log);save()
            for i,stage in enumerate(o['shell_steps'][branch]):
                ws=np.array(stage[3:]);w0,lin=read(work,p,labels,True);h0,_=read(held,p,labels)
                def checkpoint(ds,dl,epi):
                    log['last_linear_solution']=file('raw-physical-direction-%d-%d.npz'%(branch,i),p=p,l=labels,ds=ds,dl=dl,epigraph=epi)
                    save()
                ds,dl,direction=ops.proposal(p,labels,lab,shell,spec[0],*lin,ws,stage[:3],o,checkpoint=checkpoint)
                rec=dict(index=i,work=w0,check=h0,direction=direction,accepted=False,trials=[])
                log['stages'].append(rec);rec['direction_file']=file('shell-and-cap-direction-%d-%d.npz'%(branch,i),shape=p,labels=labels,ds=ds,dl=dl);save()
                if i==0:
                    # Check one mixed physical and marking direction on the exact same crown and metric.
                    eps=.00011
                    u0=work[1].read(p+eps*ds,labels+eps*dl,profile,state)[1]
                    u1=work[1].read(p-eps*ds,labels-eps*dl,profile,state)[1]
                    pred=lin[2]@np.r_[ds,dl];single=abs(lin[1][:,:,0]-lin[1][:,:,1])>2e-5
                    rec['material_column_error']=float(np.max(abs((u0-u1)/(2*eps)-pred)[single]))
                won=None
                for amp in o['shell_amplitudes']:
                    q=p+amp*ds;ll=labels+amp*dl;dom=shell.chart_bound(q,spec[0])
                    if not dom['passed'] or lab.bound(ll)[0]>o['label_operator_bound']+1e-12:raise ValueError('Physical or material domain lost')
                    wr,_=read(work,q,ll);hr,_=read(held,q,ll)
                    g0=merit(w0,ws)-merit(wr,ws);g1=merit(h0,ws)-merit(hr,ws)
                    rec['trials'].append(dict(amplitude=amp,work=wr,check=hr,gains=[g0,g1]))
                    if g0>2e-7 and g1>=-.00012 and g0+g1>2e-6 and (won is None or g0+g1>won[0]):won=(g0+g1,amp,q,ll)
                if won:
                    _,amp,p,labels=won;rec.update(accepted=True,amplitude=amp)
                rec['file']=file('shell-and-cap-accepted-%d-%d.npz'%(branch,i),shell=p,labels=labels,knots=knots,turn=turn,
                                 frozen_metric=state,metric_knots=profile.x,parent_shape=oldshape,recipe=spec,original_params=params,h=h)
                save()
            info,_=read(held,p,labels);log['final']=info;log['domain']=shell.chart_bound(p,spec[0])
            states.append((merit(info,weights),branch,p.copy(),labels.copy()));save()
        _,branch,p,labels=min(states,key=lambda q:q[0]);d['selected_branch']=branch
        d.update(status='measuring the selected whole closed carrier',physical=[],materials=[],files=[],rays=[],distance_screens=[],
                 physical_domain=shell.chart_bound(p,spec[0]),label_domain=lab.bound(labels),cap_rotation_vector=p[-3:].tolist());save()
        fields=[]
        for j,layout in enumerate(o['shell_final_grids']):
            x,phi=native(layout,True);rows=[]
            for block in range(0,len(x),5):
                y=x[block:block+5];S0=ops.Native(space,y,phi)
                rows.append(S0.read(p).reshape(6,len(y),len(phi),3))
            F=np.concatenate(rows,axis=1);fields.append(F.reshape(6,-1,3));xx,uu=np.meshgrid(x,phi,indexing='ij')
            info,_=old.table(F,xx.ravel(),uu.ravel(),r,len(phi))
            pickx=np.arange(0,len(x),9);picku=np.arange(0,len(phi),13)
            basecheck=solve.Native(parent,x[pickx],phi[picku]).read(oldshape)[0].reshape(len(pickx),len(picku),3)
            info['radial_norm_discrepancy']=float(np.max(abs(np.linalg.norm(basecheck,axis=-1)-np.linalg.norm(F[0][pickx][:,picku],axis=-1))))
            d['physical'].append(info);d['files'].append(file('shell-and-cap-physical-%d.npz'%j,x=x,phi=phi,six=F));save()
        allf=np.concatenate(fields,axis=1);bud=ops.Budget(allf,None,hard,p[-3:]);d['diameter']=bud.identity()
        d['balls']=[dict(radius=rv,ordered=bud.balls(rv)[0]) for rv in (bud.r,r,.30049,.29)]
        tip=ops.rigid(np.array([[0.,0.,H]]),p[-3:])[0];d['physical_pole']=tip.tolist()
        for j,m in enumerate(o['shell_final_material']):
            ts,u=material(m);site=new.Material(space,chart,lab,ts,u,None)
            reg,v,_,F,maps=site.read(p,labels,profile,state)
            t=G.const(np.full_like(u,ts[-1]));t[1,0]=1.;ud=G.const(u);ud[0,1]=1.;b=world.Q.raw(t,ud)
            right=ops.rigid(np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]]),p[-3:])
            left0=left(np.full_like(u,ts[0]),u)
            reg.update(first_six=np.max(abs(F[:,0]-left0),axis=(1,2)).tolist(),last_six=np.max(abs(F[:,-1]-right),axis=(1,2)).tolist())
            d['materials'].append(reg);d['files'].append(file('shell-and-cap-material-%d.npz'%j,t=ts,u=u,six=F,defects=v,maps=maps));save()
        for j,(nr,nu,nlayers,shift) in enumerate(o['shell_screens']):
            u=2*np.pi*(np.arange(nu)+shift)/nu
            a=world.P.material(u)[0][0,0];b=world.Q.material(u)[0][0,0]
            xs=np.linspace(0,1,nr)
            X=np.stack([space.field(np.full_like(u,x),a+x*np.angle(np.exp(1j*(b-a))),p,tab)[0] for x in xs])
            pends=profile.read(np.array([lo,hi]),state)[1]
            rep=path.screen(X,bud.r,*pends,float(tip[2]),nlayers,1.e-6)
            rep['vertices_file']=file('shell-and-cap-world-heights-%d.npz'%j,x=xs,u=u,X=X);d['distance_screens'].append(rep);save()
        for n,steps,count,shift in o['shell_rays']:
            reader=CapRays(space,p,count);rep,sts=geo.shoot(reader,n,steps,o['ray_arclength_limit'],shift)
            d['rays'].append(rep);save()
        d.update(status='complete',scope='Every candidate retains the same pointwise origin norm bound and the exact same prescribed radial metric from 47389762604. The stored lower finite shoulder and the complete nonround cap and its open join are outside all nonrigid windows. The upper donor has one measured rigid rotation applied also to all source normals and material jets. Physical chart inequalities apply to the entire ball; passing them gives no principal-curvature, metric or reach certificate. Both material reads and both independent physical samples measure the selected single world. The final distance comparison uses the measured attained diameter radius and the actual reflected pole height.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
