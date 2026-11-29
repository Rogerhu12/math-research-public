"""R859 finite Galerkin observations on the one fixed R858 continuum target."""
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid
from r858_full_depth_trial_jets import lit
from r858_frozen_metric_and_all_material_jets import one_metric
from r859_two_ended_periodic_angular_transport import rescaled_flow
from r859_true_material_flow_measurement import (saved_flow,positive_angular_map,batch_meridians,
                                       physical_point,endpoint_residual)
from r859_complete_existing_shell_geometry import prepared,labeled


class Model:
    def __init__(self,book,world,src,q0,conf,radius,nphi,targets,reference,native,rays,gtime,gangles):
        self.book=book;self.world=world;self.q0=q0;self.conf=conf;self.src=src
        self.targets=targets;self.ref=reference
        self.profile=radius;self.angles=2*np.pi*np.arange(nphi)/nphi
        self.native=native;self.rays=rays;self.gt=gtime;self.gs=gangles

    def geometry(self,q):
        state=prepared(self.book,self.world,q,self.gt,self.gs,self.conf['rim_order'],self.conf['radius'])
        valley=self.world.footprint.evaluate(self.book,q)
        state['valley']=valley
        state['report']=dict(state['report'],completed_valley={k:v for k,v in valley.items() if k!='all_raw_ratio_columns'})
        state['report']['sampled_physical_pass']=bool(state['report']['sampled_physical_pass'] and
                                                  not valley['strict_ideal_inward_ball_violation'])
        return state

    def marks(self,q,cols,scale):
        c=self.conf;token=[aid(q),aid(self.native),aid(self.rays),c['rk_substeps'],list(cols)]
        base,drift=saved_flow(self.book,self.world,q,self.native,self.rays,cols,c['rk_substeps'])
        def guard(sc):
            key=[*token[:4],float(sc)]
            return self.book.unit('R859_global_angular_derivative_estimate',key,
                                  lambda:positive_angular_map(rescaled_flow(base,sc)))
        if scale is None:
            scale=1.;count=0
            while guard(scale)['lower']<=0:
                if count>=24:raise ValueError('no positive complete angular lift at this finite resolution')
                scale*=.5;count+=1
        check=guard(scale)
        if check['lower']<=0:raise ValueError('trial loses positive finite angular mark')
        return rescaled_flow(base,scale),[*token,scale],scale,dict(orientation=check,hard_ODE_residual=drift)

    def rows(self,q,cols,scale,shell,oldtags,extra_angles=None,times=None):
        c=self.conf;cols=list(cols)
        flow,token,scale,read=self.marks(q,cols,scale)
        outputs=[];jacs=[];worst=None;end_linf=0.;all_poses=[]
        max_clock_error=0.;min_det=float('inf');max_six=0.
        angles=self.angles if extra_angles is None else extra_angles
        radial=self.profile if times is None else times
        clocks=batch_meridians(self.book,self.world,q,flow,self.native,cols,angles,c['hard_strip'],self.ref,token)
        for x,clock in zip(angles,clocks,strict=True):
            xx=float(x)
            record,ecol=endpoint_residual(flow,xx,cols)
            end_linf=max(end_linf,abs(record));outputs.append(record*c['endpoint_weight'])
            jacs.append(ecol*c['endpoint_weight'])
            def evaluate():
                result=[]
                for v in radial:
                    fields=physical_point(self.world,q,cols,flow,clock,float(v),self.targets[float(v)])
                    if len(cols) and (fields['clock']['at_internal_knot'] or
                            self.world.at_physical_knot(fields['original_radius'])):
                        # Store the actual other third-radial trace if a q variation of the six-jet is requested.
                        fields['other_one_sided_six_columns']=physical_point(self.world,q,cols,flow,clock,
                                           float(v),self.targets[float(v)],side='left')['six_columns']
                    result.append(fields)
                return result
            data=self.book.unit('R859_full_material_meridian_six_Gram_and_columns',
                                [token,xx,aid(radial)],evaluate)
            native=[]
            for t,row in zip(radial,data,strict=True):
                outputs.extend(row['gram']);jacs.extend(row['gram_columns'])
                if worst is None or row['spectral']>worst[0]:
                    worst=[row['spectral'],float(t),xx,row['original_radius'],row['original_angle'],*row['gram']]
                max_clock_error=max(max_clock_error,row['clock']['residual'],row['clock']['normalizing_residual'])
                _,vt,vp,*_=row['map_six'][:,0];_,st,sp,*_=row['map_six'][:,1]
                min_det=min(min_det,vt*sp-st*vp);max_six=max(max_six,float(np.max(abs(row['six']))))
                native.append(row['six'])
            all_poses.append(np.asarray(native))
        y,d=labeled(self.book,self.world,q,self.gt,self.gs,shell,c['rim_order'],c['radius'],oldtags,cols)
        outputs.extend(c['geometry_weight']*y);jacs.extend(c['geometry_weight']*d)
        valley=shell['valley'];x=24*(valley['conservative_ratio']+.015)
        vv=c['geometry_weight']*np.logaddexp(0.,x)/24
        slope=c['geometry_weight']*np.exp(-np.logaddexp(0.,-x))
        outputs.append(vv);jacs.append(slope*np.asarray(valley['all_raw_ratio_columns'])[np.asarray(cols,int)])
        R=np.asarray(outputs);J=np.asarray(jacs,dtype=float).reshape(len(R),len(cols))
        if not np.isfinite(R).all() or not np.isfinite(J).all():raise ValueError('nonfinite realized residual or variation')
        read.update(fraction=float(scale),original_outer_lift_error=end_linf,
                    worst_marked_Gram=worst,clock_primitive_residual=max_clock_error,
                    minimum_evaluated_map_determinant=min_det,max_world_six=max_six,
                    residual_L2=float(np.linalg.norm(R)),all_active_columns=len(q)-10)
        if min_det<=0:raise ValueError('nonpositive realized radial and angular change')
        return R,J,read,np.transpose(all_poses,(2,1,0,3))


def setup(book,world,source,q0,opt,level):
    native=np.unique(np.r_[0.,1.,world.knots,opt['hard_strip'],1-opt['hard_strip'],
               [0.025,.63,.74,.78,world.cut,.7870063867460947,.7884615384615384],
               1-(1-world.cut)*.5**np.arange(0,opt['source_tail_rings']+1)])
    if level.get('refine_clock_radial'):
        native=np.unique(np.r_[native,(native[1:]+native[:-1])/2])
    opt=dict(opt,velocity_angles=level['velocity_angles'],rk_substeps=level['rk_substeps'])
    rays=2*np.pi*np.arange(opt['velocity_angles'])/opt['velocity_angles']
    shift=.31
    work=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,
           np.linspace(0.,1.,level['work_r']),world.cut])
    fine=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,world.cut,
           (np.arange(level['validation_r'])+shift)/level['validation_r']])
    gt=np.unique(np.r_[0.,1.,.7870063867460947,.7884615384615384,world.cut,
          np.linspace(0.,1.,level['shell_r'])])
    gs=2*np.pi*np.arange(level['shell_s'])/level['shell_s']
    w=SimpleNamespace(tail=SimpleNamespace(kind='R851'),design_degree=4,q=q0)
    times=np.unique(np.r_[native,work,fine,gt])
    def true_targets():
        out=[]
        for v in times:
            m,D=one_metric(w,source,lit(v),lit(v),'binary_source_lift')
            row=[[float(m.lo),float(m.hi)],[float(D.lo),float(D.hi)]]
            if min(row[0][0],row[1][0])<=0:raise ValueError('uncertified sign of the specified material at a required radius')
            out.append(row)
        return np.array(out)
    bound=book.unit('R859_primary_continuum_metric_at_real_material_labels',[aid(q0[-10:]),aid(times)],true_targets)
    target={float(t):np.mean(v,axis=1) for t,v in zip(times,bound,strict=True)}
    # Explicit C1 positive reference interpolant, held fixed across every trial.
    m=[target[float(t)][0] for t in native]
    reference=[[a,a,b,b] for a,b in zip(m,m[1:])]
    return [Model(book,world,source,q0,opt,t,n,target,reference,native,rays,gt,gs)
             for t,n in [(work,level['work_phi']),(fine,level['validation_phi'])]]
