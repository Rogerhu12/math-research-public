"""Continue the selected changed physical pair with hard diameter, two endpoint moments and a true signed chamber."""
import argparse
import json
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r938_fit_two_released_wide_mirror_curves_and_one_common_radius_against_their_joint_position_and_frame as old
import r938_parameterize_a_signed_wide_radius_by_two_nonnegative_fields_on_changed_cartesian_mirrors as chamber
import r938_measure_the_two_changed_wide_meridians_against_the_full_spatial_frame_and_chord as space
import r938_measure_the_full_rotation_and_position_between_two_registered_rims_at_every_material_angle as rim
from r938_reconstruct_the_physical_length_and_gauss_signs_of_a_returned_wide_mirror_pair_without_refitting import curvature_numerator,product,split
from r938_read_the_meridian_rotation_and_displacement_of_the_two_full_hard_rims_on_the_three_new_wide_pairs import plain


def precompute_rims(folder,cfg):
    with np.load(folder/'hard'/cfg['hard']['field']['name'],allow_pickle=False) as z:
        return z['hard_left'][:3].copy(),z['hard_right_rotated'][:3].copy()


def reference_rows(shape,B,edge,E,budget):
    M=shape['physical'];s=np.linspace(0.,shape['length'],len(M))
    fa,fb=shape['meridians']
    def ev(x):return [np.interp(x,s,row) for row in (M[:,0],M[:,2],fa['curvature'],fb['curvature'])]
    out={};reports={}
    # On this working/selection grid the within-cell traces are linearly interpolated.
    # Two finer independent reads later measure sensitivity to this numerical choice.
    for mode in (False,True):
        if M[:,0].min()<=.02:
            out['meridian_four_columns_'+str(mode)]=np.array([1.e3]);continue
        ref=rim.clock(ev,s,3,B,mode)
        first,last,u=edge
        rep=rim.compare(ref,first,last,u,E[[0,3]],E[[1,4]],B)
        k='definite' if mode else 'general'
        for name in ('same_label_chord_excess','full_frame_and_displacement_excess','ordinary_SO3_excess'):
            out[k+'_meridian_'+name]=np.array([rep[name]['maximum']])
        out[k+'_meridian_common_Spin']=np.array([min(a['maximum'] for a in rep['signed_common_choice_excess'])])
        reports[k]={**ref,**rep}
    return out,reports


HARD={'nonpositive_radius','positive_mirror_radius0','positive_mirror_radius1','slope_axis0','slope_axis1',
      'angular_curvature_axis0','angular_curvature_axis1','gauss_curvature','positive_circle_sign',
      'inward_sampled_normal_balls','outward_sampled_normal_balls','complete_mirror_control_radii',
      'protected_curvature_and_actual_diameter'}


class Stage:
    def __init__(self,model,hard,rims,opt,grid,angular_stride):
        self.model=model;self.hard=hard;self.opt=opt;self.grid=grid
        self.B0=5/opt['origin_bound'];self.r0=1/self.B0
        self.left,self.raw_right=[j[:,::angular_stride].copy() for j in rims]
        self.u=np.arange(self.left.shape[1])*2*np.pi/self.left.shape[1]
        self.ngeom=0;self.nstates=0
    def geometry(self,y):
        self.ngeom+=1;return self.model.prepare(y,self.grid)
    def evaluate(self,g,z):
        self.nstates+=1;s=self.model.state(g,z);yshift=g['height']
        if min(s['physical'][:,0])<.03:
            # All diagnostic families must still have the same dimensions during linearization.
            ss=s.copy();ss['physical']=s['physical'].copy();ss['physical'][:,0]=np.maximum(ss['physical'][:,0],.03)
        else:ss=s
        rows,detail=space.rows(s,self.hard,yshift,self.r0)
        k=self.hard['fixed_prefix_peak'];D=detail['diameter_sample_lower']
        rows['complete_mirror_control_radii']=g['radius_control_maxima']/self.opt['origin_bound']-1
        rows['protected_curvature_and_actual_diameter']=np.array([k*D/10.-1])
        right=self.raw_right.copy();right[0,:,2]+=yshift-self.hard['old_shift']
        rc,report=reference_rows(ss,detail['B'],(self.left,right,self.u),self.model.E,self.opt)
        rows.update(rc);detail['end_rims']=report
        detail['spatial_subset_radius_upper_float']=float(g['radius_control_maxima'].max())
        detail['hard_origin_prefix_excess']=max(0.,float(np.max(rows['complete_mirror_control_radii'])),float(rows['protected_curvature_and_actual_diameter'][0]))
        detail['endpoint_moment_error']=s['moment_gap'].tolist();detail['physical_cap_vertical_shift']=yshift
        detail['positive_field_coefficient_lower']=[float(min(s['W'])),float(min(s['Q']))]
        hard=max([0.,*map(abs,s['moment_gap']),*[np.max(v) for k,v in rows.items() if k in HARD]])
        soft=max([0.,*[np.max(v) for k,v in rows.items() if k not in HARD]])
        detail.update(hard_error=float(hard),remaining_frame_error=float(soft))
        return s,rows,detail


def key(detail):
    # Restoration has priority until the declared hard targets are attained.
    hard=detail['hard_error'];soft=detail['remaining_frame_error']
    if hard<=3e-7:return 0.,soft,hard
    return 1.,hard+min(soft,2.)*.004,soft


def compact(rows,d):
    return dict(**d,families={k:dict(maximum=float(np.max(v)),index=int(np.argmax(v))) for k,v in rows.items()})


def matrix_rows(rows):
    ids={}
    for name,val in rows.items():
        if name in ('slope_axis0','slope_axis1','angular_curvature_axis0','angular_curvature_axis1','complete_mirror_control_radii'):
            ids[name]=np.arange(len(val));continue
        # Nonlinear candidates subsequently revisit every source, not just the active set.
        take=16 if name in HARD else 7
        ids[name]=np.unique(np.r_[np.argsort(val)[-take:],np.arange(0,len(val),max(1,len(val)//8))])
    return ids


def rows_vector(rows,indices):return np.concatenate([rows[k][v] for k,v in indices.items()])


def derivatives(op,y,z,g,rows,settings):
    selection=matrix_rows(rows);base=rows_vector(rows,selection);hard=np.concatenate([np.full(len(val),k in HARD) for k,val in selection.items()])
    n=len(y)+len(z);A=np.zeros((len(base),n));E=np.zeros((2,n));N=len(y)
    for i in range(n):
        dy=np.zeros_like(y);dz=np.zeros_like(z)
        step=settings['stepsize_geo'] if i<N else settings['stepsize_rad']
        if i<N:dy[i]=step
        else:dz[i-N]=step
        gp=op.geometry(y+dy) if i<N else g
        gm=op.geometry(y-dy) if i<N else g
        sp,rp,_=op.evaluate(gp,z+dz);sm,rm,_=op.evaluate(gm,z-dz)
        A[:,i]=(rows_vector(rp,selection)-rows_vector(rm,selection))/(2*step)
        E[:,i]=(sp['moment_gap']-sm['moment_gap'])/(2*step)
    return base,A,hard,E,selection


def proposal(y,z,op,g,s,rows,detail,settings,trust):
    val,A,hmask,E,idx=derivatives(op,y,z,g,rows,settings)
    m=op.model;oh=op.opt
    low=np.r_[np.full(m.ng-2,-oh['cartesian_limit']),oh['height_shift_range'][0]-m.original_height,
              oh['extra_range'][0]-m.original_extra,np.zeros(m.nr)]
    high=np.r_[np.full(m.ng-2,oh['cartesian_limit']),oh['height_shift_range'][1]-m.original_height,
               oh['extra_range'][1]-m.original_extra,np.full(m.nr,oh['multiplier_max'])]
    center=np.r_[y,z];scale=np.r_[np.full(m.ng-2,oh['cartesian_trust']),oh['height_trust'],oh['extra_trust'],np.full(m.nr,oh['radial_trust'])]*trust
    bound=list(zip(np.maximum(low-center,-scale),np.minimum(high-center,scale),strict=True))+[(0,None),(0,None)]
    if min(b-a for a,b in bound[:-2])<0:raise ValueError('The chosen center lies outside its declared control register')
    J=np.column_stack((A,-hmask.astype(float),-(~hmask).astype(float)))
    radius_mask=np.concatenate([np.full(len(v),k in ('complete_mirror_control_radii','protected_curvature_and_actual_diameter')) for k,v in idx.items()])
    rigid_rows=np.column_stack((A[radius_mask],np.zeros((int(radius_mask.sum()),2))))
    radius_ceiling=detail['hard_origin_prefix_excess']*.60
    rhs=np.r_[-val,radius_ceiling-val[radius_mask]];J=np.vstack((J,rigid_rows))
    Eq=np.column_stack((E,np.zeros((2,2))));rEq=-s['moment_gap']
    obj=np.r_[np.zeros(len(y)+len(z)),1.,.002]
    p=linprog(obj,A_ub=J,b_ub=rhs,A_eq=Eq,b_eq=rEq,bounds=bound,method='highs')
    meta=dict(first_success=bool(p.success),first_message=p.message,active_counts={k:len(v) for k,v in idx.items()})
    if not p.success:
        rhs[-int(radius_mask.sum()):]=detail['hard_origin_prefix_excess']-val[radius_mask]
        p=linprog(obj,A_ub=J,b_ub=rhs,A_eq=Eq,b_eq=rEq,bounds=bound,method='highs')
        meta.update(radius_held_retry=bool(p.success),retry_status=p.message)
    if not p.success:return None,meta
    meta['first_epigraph']=p.x[-2:].tolist()
    # Search the frame objective within the attainable hard restoration on this step.
    hard_cap=max(oh['master_hard_floor'],float(p.x[-2])+min(.0002,.08*detail['hard_error']))
    bound[-2]=(0,hard_cap)
    q=linprog(np.r_[np.zeros(len(y)+len(z)),.05,1.],A_ub=J,b_ub=rhs,A_eq=Eq,b_eq=rEq,bounds=bound,method='highs')
    meta.update(second_success=bool(q.success),second_message=q.message)
    if q.success:meta['second_epigraph']=q.x[-2:].tolist()
    return [(label,res.x[:-2]) for label,res in [('hard',p),('frame',q)] if res.success],meta


def rational_axis(controls,B0,R,depth):
    BB=Q.from_float(float(B0));RR=Q.from_float(float(R))
    def split_pairs(rows,n):
        parts=[rows]
        for _ in range(n):
            fresh=[]
            for cell in parts:
                sx=split([v[0] for v in cell]);sy=split([v[1] for v in cell])
                for i in (0,1):fresh.append(list(zip(sx[i],sy[i],strict=True)))
            parts=fresh
        return parts
    result=[]
    for c in controls:
        pts=[tuple(Q.from_float(float(t)) for t in p) for p in c]
        pieces=split_pairs(pts,depth);margin=min(RR*RR-r*r-z*z for pp in pieces for r,z in pp)
        degree=len(pts)-1;vel=[[degree*(b-a) for a,b in zip(u,v,strict=True)] for u,v in zip(pts[:-1],pts[1:],strict=True)]
        r,z=map(list,zip(*vel,strict=True));sq=[a+b for a,b in zip(product(r,r),product(z,z),strict=True)]
        # The highest-degree elevation is required before subtracting the squared curvature numerator.
        N=curvature_numerator(c);cube=product(product(sq,sq),sq);det2=product(N,N)
        det2=product(det2,[Q(1)]*(len(cube)-len(det2)+1))
        pol=[BB**2*a-b for a,b in zip(cube,det2,strict=True)]
        cc=[pol]
        for _ in range(depth):cc=[v for x in cc for v in split(x)]
        lower=min(min(row) for row in cc)
        result.append(dict(origin_squared_control_margin=str(margin),origin_whole_strict=margin>0,
            curvature_polynomial_coefficient_lower=str(lower),curvature_whole_strict=lower>0,
            subdivision_depth=depth,B=str(BB),R=str(RR)))
    return result


def archive(out,name,y,z,s,detail,model):
    path=out/name
    np.savez_compressed(path,geometry=y,interior_fields=z,W=s['W'],Q=s['Q'],radial_knots=model.knots,
        length=s['length'],height_shift=detail['physical_cap_vertical_shift'],controls=s['controls'],
        meridian_parameter=np.stack([a['original_parameter'] for a in s['meridians']]),
        positions=np.stack([a['position'] for a in s['meridians']]),curvatures=np.stack([a['curvature'] for a in s['meridians']]),
        physical=s['physical'],signed_multiplier=s['z_on_nodes'],reference_budget=detail['B'])
    return old.digest(path)



def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns();doc=dict(status='entered',steps=[],held=[],previous_residual_evaluations_repeated=0,
            new_stage_line_candidates=0,old_fixed_radius_optimizations=0,new_full_surface_solves=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        path=out/'summary.tmp';path.write_text(json.dumps(plain(doc),allow_nan=False)+'\n');path.replace(out/'summary.json')
    save()
    try:
        _,_,E,hard,previous,bd=old.inputs(cfg,args.input)
        op=cfg['chamber'];doc['boundary']=bd
        source=args.input/'moved';pi=cfg['moved']
        paid=json.loads((source/pi['summary']['name']).read_bytes())
        if old.digest(source/pi['summary']['name'])!=pi['summary'] or paid['selected_seed']!=3:raise ValueError('Different former selection')
        last=paid['layers'][-1];pin=pi['states'][-1];path=source/pin['name']
        if old.digest(path)!=pin or last['file']!=pin:raise ValueError('Different physical anchor')
        with np.load(path,allow_pickle=False) as z:
            old_c=z['controls'].copy();pars=z['parameters'].copy();ray=z['ray_sign'].copy();old_z=z['z'].copy()
        roots=[v['root'] for v in last['canonical_formula_quadrature']['roots']]
        model=chamber.ChangingPair(old_c,pars,roots,ray,E,op)
        y=np.zeros(model.ng);rims=precompute_rims(args.input,cfg)
        if not (0<op['origin_bound']<5/hard['fixed_prefix_peak']):raise ValueError('Origin target exceeds the fixed shoulder focal budget')
        g0=model.prepare(y,op['seed_grid']);compare=np.max(abs(chamber.plane.elevate(old_c[0],model.degree)-g0['controls'][0]))
        compare=max(compare,np.max(abs(chamber.plane.elevate(old_c[1],model.degree)-g0['controls'][1])))
        if compare>3e-5:raise ValueError('New curve dictionary did not recover the accepted physical geometry')
        old_profile=chamber.plane.bernstein(np.arange(g0['n']+1)/g0['n'],len(old_z)-1)@old_z
        z,proj=model.moment_projection(g0,np.zeros(model.nr),target_z=old_profile)
        if z is None:z,proj=model.moment_projection(g0,np.zeros(model.nr),relax=True,target_z=old_profile)
        if z is None:raise ValueError('No nonnegative seed even with a free endpoint error')
        doc.update(source=pin,source_geometry_replay=float(compare),seed_projection=proj,design_origin_bound=op['origin_bound'],
               canonical_positive_fields='z=W*(f0*f1)/hypot(f0*f1,sign_scale)-Q with W,Q nonnegative cubic splines')
        save();last_trust=None
        for k,settings in enumerate(op['stages']):
            stage=Stage(model,hard,rims,op,settings['grid'],settings['rim_stride']);g=stage.geometry(y)
            zr,pj=model.moment_projection(g,z)
            if zr is not None:z=zr
            s,rows,center=stage.evaluate(g,z)
            stage_entry=dict(grid=settings['grid'],initial=compact(rows,center),projection=pj,iterations=[])
            doc['steps'].append(stage_entry);save()
            for niter,trust in enumerate(settings['trusts']):
                proposed,meta=proposal(y,z,stage,g,s,rows,center,settings,trust)
                rec=dict(index=niter,trust=trust,master=meta,trials=[]);stage_entry['iterations'].append(rec);save()
                if proposed is None:continue
                best=(key(center),y.copy(),z.copy(),g,s,rows,center)
                for label,d in proposed:
                    for amp in settings['amplitudes']:
                        cy=y+amp*d[:model.ng];pre=z+amp*d[model.ng:]
                        doc['new_stage_line_candidates']+=1
                        try:
                            cg=stage.geometry(cy);cz,repair=model.moment_projection(cg,pre)
                            if cz is None:cz,repair=model.moment_projection(cg,pre,relax=True)
                            if cz is None:raise ValueError('Two endpoint moments could not be restored')
                            cs,cr,cd=stage.evaluate(cg,cz)
                            origin_ok=cd['hard_origin_prefix_excess']<=max(5e-10,center['hard_origin_prefix_excess']+1e-10)
                            candidate=key(cd);rec['trials'].append(dict(master=label,amplitude=amp,hard=cd['hard_error'],
                                frame=cd['remaining_frame_error'],hard_origin_prefix_excess=cd['hard_origin_prefix_excess'],
                                origin_admitted=origin_ok,moment_projection=repair))
                            if origin_ok and candidate<best[0]:best=(candidate,cy,cz,cg,cs,cr,cd)
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                            rec['trials'].append(dict(master=label,amplitude=amp,error=repr(ex)))
                        save()
                isnew=not np.array_equal(best[1],y) or not np.array_equal(best[2],z)
                _,y,z,g,s,rows,center=best
                rec.update(changed=isnew,actual=compact(rows,center),hard_working_admitted=center['hard_error']<=3e-7,
                           file=archive(out,'actual-positive-chamber-%d-%d.npz'%(k,niter),y,z,s,center,model));save()
            stage_entry.update(geometry_evaluations=stage.ngeom,whole_state_evaluations=stage.nstates);save()
        original_z=z.copy()
        for k,layout in enumerate(op['held']):
            stage=Stage(model,hard,rims,op,layout,op['held_rim_stride'][k]);g=stage.geometry(y)
            s,rows,rep=stage.evaluate(g,z)
            measured=dict(independent_grid=layout,actual=compact(rows,rep),source_controls_frozen=True,
                exact_finite_axes=rational_axis(s['controls'],stage.B0,op['origin_bound'],op['certificate_depth']),
                actual_mirror_difference_from_former_excluded_pair=old.changes(s,previous),
                file=archive(out,'whole-held-positive-chamber-%d.npz'%k,y,z,s,rep,model))
            proj,pj=model.moment_projection(g,original_z);measured['fine_numerical_moment_projection']=pj
            if proj is not None:
                ss,rr,dd=stage.evaluate(g,proj)
                measured['corrected_on_this_rule']=dict(maximum_coefficient_change=np.max(abs(proj-original_z)),
                    actual=compact(rr,dd),file=archive(out,'moment-corrected-positive-chamber-%d.npz'%k,y,proj,ss,dd,model))
            doc['held'].append(measured);save()
        doc.update(status='complete',scope='The sign chamber is enforced on the mathematical curves by nonnegative W,Q and a positive normalizing denominator. Measures on a finite arclength grid approximate the ordinary and signed endpoints and the complete quarter tests. The independent origin/curvature Bernstein checks concern the stored finite dyadic mirror curves. Their high-order exact common arclength and radius moments still require validation. Protected prefix and portion-of-disk evidence are the stated previous retained pieces. These two curves and two fixed rims do not develop the intervening surface.')
        save()
    except Exception as e:
        doc.update(status='partial',exception=repr(e),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
