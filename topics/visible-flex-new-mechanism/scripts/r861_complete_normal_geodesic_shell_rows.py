"""All intrinsic and extrinsic equations on one spatially closed R861 trial."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r851_marked_closed_shell import sample
from r859_complete_existing_shell_geometry import prepared,labeled
from r861_fixed_arclength_reference_and_error import node_metric
from r861_normal_ray_shoot import shooting
from r861_full_hard_shell_chart import interpolate_path,tensor,orientation_bound,realize


def full_raw_grid(world,constraints,level):
    r=np.unique(np.r_[0.,1.,world.knots,.025,.63,.74,.78,world.cut,
                          .7870063867460947,.7884615384615384,
                          1-(1-world.cut)*2.**(-np.arange(1,level['tail_rings']+1)),
                          [1-(1-world.cut)*2.**(-u) for j in range(world.degree[2]+1)
                             for u in (j-1.3,j+1.3) if 0<1-(1-world.cut)*2.**(-u)<1]])
    if level['split']:
        # Include positive physical collar breaks that survive this floating input grid.
        depth=level['resolved_break_levels']
        edge=world.tail.A*(1-world.cut)*2.**(-depth)
        r=np.unique(np.r_[r,[float(1-a/world.tail.A) for a in world.tail.ends if a>=edge]])
    step=int(level['substeps'])
    return np.unique(np.r_[1.,np.concatenate([a+(b-a)*np.arange(step)/step for a,b in zip(r,r[1:])])])


class Model:
    def __init__(self,book,world,coef,q0,opt,level,reference):
        self.book=book;self.world=world;self.q0=q0;self.opt=opt;self.level=level
        self.reference=reference;self.raw=full_raw_grid(world,opt,level)
        self.angles=2*np.pi*np.arange(level['launch_angles'])/level['launch_angles']
        if len(self.angles)%2!=1:raise ValueError('odd complete actual launch grid required')
        nodes=reference['material_knots'];stride=level['target_stride']
        self.fit=np.unique(np.r_[nodes[::stride],nodes[-1],world.cut,.7870063867460947,.7884615384615384])
        offset=level['angular_offset'];n=level['measure_angles']
        self.phi=2*np.pi*(np.arange(n)+offset)/n
        self.times=np.unique(np.r_[0.,1.,world.cut,.7870063867460947,.7884615384615384,
                                   (np.arange(level['measure_r'])+offset)/level['measure_r']])
        self.gt=np.unique(np.r_[0.,1.,world.cut,.7870063867460947,.7884615384615384,
                                 np.linspace(0.,1.,level['shell_r'])])
        self.gs=2*np.pi*np.arange(level['shell_angles'])/level['shell_angles']
        self.mat=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind='R851'));self.coef=coef

    def target(self,t):
        bounds=node_metric(self.book,self.mat,self.coef,float(t))
        return np.mean(np.asarray(bounds),axis=1)

    def geometry(self,q):
        o=self.opt;state=prepared(self.book,self.world,q,self.gt,self.gs,self.level['rim_order'],o['radius'])
        valley=self.world.footprint.evaluate(self.book,q);state['valley']=valley
        state['report']=dict(state['report'],completed_valley={k:v for k,v in valley.items() if k!='all_raw_ratio_columns'})
        state['report']['sampled_physical_pass']=bool(state['report']['sampled_physical_pass']
                                                    and not valley['strict_ideal_inward_ball_violation'])
        return state

    def marks(self,q,cols,mode):
        band=None if mode=='direct' else self.opt['limited_angle']
        key=[aid(q),list(cols),aid(self.raw),aid(self.angles),mode]
        shot=self.book.unit('R861_all_actual_ray_traces_and_independent_Jacobi',key,
                lambda:shooting(self.book,self.world,q,cols,self.raw,self.angles,self.reference,
                                band,self.opt['minimum_raw_cosine']))
        if not shot['complete']:return key,shot,None
        v,p,error,peaks=self.book.unit('R861_actual_flat_ended_mark_on_all_physical_ray_sections',
                    [key,aid(self.fit)],lambda:interpolate_path(shot,self.raw,self.fit,self.angles,self.reference,self.book,self.world,q,cols,key))
        # The forward and derivative tensors are independently paid. Regrouping Fourier
        # coefficients never re-integrates the retained original geodesic or its columns.
        def transform():
            shape=tensor(self.fit,v,p)
            return [dict(base=np.asarray([[[[float(t.value) for t in pair] for pair in rt] for rt in order]
                                    for order in f.rows]),
                       columns=np.asarray([[[[np.broadcast_to(t.at(0,0,1),(len(cols),)) for t in pair]
                                              for pair in rt] for rt in order] for order in f.rows])) for f in shape]
        original=self.book.unit('R861_periodic_C2_tensor_of_actual_geodesic_coordinates',[key,aid(self.fit)],transform)
        from r859_true_material_flow_measurement import rehydrate_flow
        fields=[rehydrate_flow(self.fit,dict(base=one['base'],variation=one['columns'])) for one in original]
        return key,shot,(fields,error,peaks)

    def bound(self,q,mode,scale,fields):
        return self.book.unit('R861_full_domain_hard_strip_orientation_bound',
                [aid(q),aid(self.raw),aid(self.angles),aid(self.fit),mode,float(scale)],
                lambda:orientation_bound(fields,scale))

    def material(self,q,cols,key,mark,scale,angles,times):
        fields,error,peaks=mark;columns=len(cols);body=[];R=[];J=[];worst=0.;det=np.inf;seams=[]
        for phi in angles:
            def line():
                values=[]
                for t in times:
                    z=realize(self.world,q,cols,fields,float(t),float(phi),scale,self.target(t))
                    if columns and self.world.at_physical_knot(z['original_radius']):
                        z['other_actual_third_radial_trace']=realize(self.world,q,cols,fields,
                            float(t),float(phi),scale,self.target(t),side='left')['six_columns']
                    values.append(z)
                return values
            data=self.book.unit('R861_complete_realized_material_meridian_six_Gram_and_all_columns',
                                 [key,float(scale),float(phi),aid(np.asarray(times))],line)
            body.append([z['six'] for z in data])
            for t,z in zip(times,data,strict=True):
                R.append(z['gram']);J.append(z['gram_columns'])
                if z['eta']>worst:worst=z['eta'];peak=[float(t),float(phi),z['original_radius'],z['original_angle']]
                det=min(det,z['det'])
                if t==0 or t==1:
                    # Every numerical cap trace, including varying azimuthal velocities, is retained above.
                    seams.append([float(t),float(phi),z['hard_inverse_residual'],z['det']])
        return (np.asarray(R).reshape(-1),np.asarray(J).reshape(len(R)*3,columns),
                dict(worst_eta=worst,peak=peak if worst>0 else None,min_sampled_determinant=det,
                     inverse_length_error=error,unscaled_original_peak_readouts=peaks,actual_two_hard_edge_rows=seams),
                np.transpose(np.asarray(body),(2,1,0,3)))

    def evaluate(self,q,cols,mode,scale,geometry,tags):
        key=[aid(q),list(cols),mode,scale,aid(self.raw),aid(self.angles),aid(self.fit),
             aid(self.times),aid(self.phi),geometry['key'],tags]
        return self.book.unit('R861_full_intrinsic_extrinsic_and_hard_marked_equations',key,
                              lambda:self._evaluate(q,cols,mode,scale,geometry,tags))

    def _evaluate(self,q,cols,mode,scale,geometry,tags):
        cols=list(cols);key,shot,mark=self.marks(q,cols,mode)
        if not shot['complete']:raise ValueError(shot['reason'])
        bound=self.bound(q,mode,scale,mark[0])
        if not bound['sufficient_numerical_estimate']:raise ValueError('actual material chart loses the full-domain orientation estimate')
        R,M,details,_=self.material(q,cols,key,mark,scale,self.phi,self.times)
        if details['min_sampled_determinant']<=0:raise ValueError('observed nonpositive material Jacobian')
        y,d=labeled(self.book,self.world,q,self.gt,self.gs,geometry,self.level['rim_order'],self.opt['radius'],tags,cols)
        valley=geometry['valley'];z=24*(valley['conservative_ratio']+.015)
        yy=np.r_[y,np.logaddexp(0.,z)/24];dd=np.vstack([d,
                  np.exp(-np.logaddexp(0.,-z))*valley['all_raw_ratio_columns'][np.asarray(cols,int)]])
        factor=self.opt['Gram_weight']/np.sqrt(len(self.times)*len(self.phi))
        G=self.opt['geometry_weight']
        residual=np.r_[shot['R'],factor*R,G*yy]
        operator=np.vstack([shot['J'],factor*M,G*dd])
        outer=shot['all_outer_length_lift_and_angle'];circles=shot['circles']
        rec=dict(mode=mode,mark_fraction=scale,dense_coordinate_guard=bound,material=details,
                 L2=float(np.linalg.norm(residual)),all_outer_sup=np.max(abs(outer),axis=1).tolist(),
                 max_circumference_residual=max(abs(x['peak']) for x in circles),
                 minimum_signed_Jacobi=min(x['signed_circumferential_Jacobi'][0] for x in circles),
                 independent_Jacobi_difference=max(max(map(abs,x['independent_Jacobi_difference'])) for x in circles),
                 physical_reference_error=shot['reference_error'])
        return residual,operator,rec


def cross_grid_material(work,fine,q,mode,scale):
    wkey,_,wm=work.marks(q,[],mode)
    ikey,_,im=fine.marks(q,[],mode)
    key=[wkey,ikey,scale,aid(fine.times),aid(fine.phi)]
    def measure():
        r,_,a,Y=work.material(q,[],wkey,wm,scale,fine.phi,fine.times)
        _,_,b,Z=fine.material(q,[],ikey,im,scale,fine.phi,fine.times)
        norm=np.linalg.norm(Y-Z,axis=-1)
        result=dict(same_work_map_independent_eta=a['worst_eta'],
                    same_work_map_independent_rms=float(np.linalg.norm(r)/np.sqrt(len(r))),
                    independent_reconstructed_map_eta=b['worst_eta'],
                    independent_material_grid_change_in_six=np.max(norm,axis=(1,2)).tolist(),
                    true_material_coordinate_count=len(fine.phi)*len(fine.times),
                    finite_work_chart_positive=bool(a['min_sampled_determinant']>0),
                    finite_independent_chart_positive=bool(b['min_sampled_determinant']>0))
        return dict(report=result,work_six=Y,independent_six=Z,work_Gram=r,
                    reference_angles=fine.phi,reference_times=fine.times)
    return work.book.unit('R861_same_realized_work_chart_on_independent_labels_and_other_chart_change',key,measure)['report']


def choose_chart(work,fine,q):
    report={}
    for mode in ('direct','limited'):
        rows=[field.marks(q,[],mode) for field in (work,fine)]
        report[mode]=[dict(complete=z[1]['complete'],reason=z[1].get('reason'),
                           paid_until=z[1].get('last_stored_raw_v',1.)) for z in rows]
        if not all(z[1]['complete'] for z in rows):continue
        for p in range(23):
            scale=2.**(-p)
            if all(f.bound(q,mode,scale,z[2][0])['sufficient_numerical_estimate']
                   for f,z in zip((work,fine),rows,strict=True)):return mode,scale,report
    return None,None,report


def snapshots(model,q,mode,scale,phases,n):
    phi=2*np.pi*np.arange(n)/n
    key,shot,mark=model.marks(q,[],mode);ans=[]
    for alpha in phases:
        world_phi=np.mod(phi-alpha,2*np.pi)
        tag=[key,scale,float(alpha),aid(phi),aid(model.gt)]
        def real_pose():
            _,_,info,body=model.material(q,[],key,mark,scale,world_phi,model.gt)
            P,N,K,L,F=sample(SimpleNamespace(t=model.gt,s=world_phi),{'Y':body},model.level['rim_order'],
                             phase=float(alpha),static_angles=phi)
            return dict(P=P,N=N,K=K,L=L,F=F,phi=phi,t=model.gt,phase=float(alpha),material=info)
        row=model.book.unit('R861_complete_closed_shell_at_fixed_original_labels_and_phase',tag,real_pose)
        ans.append(dict(phase=float(alpha),points=aid(row['P']),faces=aid(row['F'])))
    return ans
