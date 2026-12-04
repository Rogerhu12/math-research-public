"""Move both excluded physical meridians before fitting a new shared radius to their complete frames."""
import argparse
import hashlib
import json
import platform
import time
import traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import least_squares
import r938_replace_both_excluded_wide_mirror_meridians_by_cartesian_curves_with_one_true_common_arclength as moving
import r938_measure_the_two_changed_wide_meridians_against_the_full_spatial_frame_and_chord as measure


def digest(path):
    with path.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    return dict(name=path.name,bytes=path.stat().st_size,sha256=h)


def vector(v):return [float(Q(k)) for k in v]


def inputs(cfg,folder):
    def read(k,field):
        pin=cfg[k][field];path=folder/k/pin['name']
        if digest(path)!=pin:raise ValueError('A paid input changed: '+str(path))
        return path
    old=json.loads(read('winner','summary').read_bytes())
    exclusion=json.loads(read('exclusion','summary').read_bytes())
    if not any(v['gauge']=='ordinary relative rotation' and v['all_radii_excluded'] for v in exclusion['versions']):
        raise ValueError('The parent ordinary frame obstruction was not present')
    with np.load(read('hard','field'),allow_pickle=False) as z:
        cert=json.loads(str(z['certificate']))
        E=vector(cert['radius_jets'])
        rim_jets=[z['hard_left'].copy(),z['hard_right_rotated'].copy()]
    l=old['physical_left'];r=old['physical_right_rotated']
    if len(E)!=6 or any([int(j['angular_sign']) for j in edge]!=[1,-1] for edge in (l,r)):
        raise ValueError('The hard material orientation or radial traces changed')
    J=[];Jhalf=[];normal_match=[]
    for k,field in enumerate(rim_jets):
        X,Xs,Xu,Xss,Xsu,Xuu=field
        nh=np.cross(Xu,Xs);nh/=np.linalg.norm(nh,axis=1)[:,None]
        ell=np.sum(nh*Xuu,axis=1)/np.sum(Xu**2,axis=1)
        J.append(float(E[3*k]*np.mean(ell)));Jhalf.append(float(E[3*k]*np.mean(ell[::2])))
        edge=(l,r)[k];err=max(abs(float(ell[j*len(ell)//4])-edge[j]['ell']) for j in range(2))
        normal_match.append(float(err))
        if err>2e-7:raise ValueError('Inconsistent two-sided curvature orientation on a hard rim')
    currents=cfg['current'];rims=[];rerr=[]
    for rec in currents['rims']:
        f=folder/'current'/rec['name']
        if digest(f)!=rec:raise ValueError('A fixed rim or its normals changed')
        rows=json.loads(f.read_bytes())
        x,n,ex,en=[np.array([vector(row[j]) for row in rows]) for j in range(4)]
        if len(x)!=192 or np.max(abs(np.linalg.norm(n,axis=1)-1))>1e-7:
            raise ValueError('Incorrect original rim circle or normal length')
        rims.append((x,n));rerr.append([float(np.max(ex)),float(np.max(en))])
    data=json.loads(read('current','field').read_bytes())
    previous=[np.array([vector(row[0]) for row in axis]) for axis in data['curves']]
    if any(len(x)!=513 for x in previous):raise ValueError('Expected 513 published original mirror stations')
    held=old['complete'][-1]
    hard=dict(rims=rims,old_shift=float(cert['height_shift']),nominal_pole=cfg['model']['pole_height'],
        prefix_diameter=float(held['waist_and_original_prefix']['centered_diameter_lower'][0]),
        old_disk_diameter=float(held['whole_disk_without_its_pole']['centered_diameter_lower'][0]),
        fixed_prefix_peak=float(held['waist_and_original_prefix']['curvature'][0]),
        angular_curvature_moments=J)
    doc=dict(physical_ends=[l,r],radius_jets=E,old_height_shift=hard['old_shift'],fixed_prefix_peak=hard['fixed_prefix_peak'],
             rim_center_errors=rerr,full_rim_curvature_moments=J,half_rim_curvature_moments=Jhalf,
             signed_curvature_axis_check=normal_match,old_mirror_points_per_axis=513)
    return l,r,E,hard,previous,doc


def compact(issues,detail):
    result={}
    for name,row in issues.items():
        j=int(np.argmax(row));result[name]=dict(maximum=float(row[j]),index=j)
    maxima=sorted([max(0.,v['maximum']) for v in result.values()],reverse=True)
    return dict(**detail,families=result,maximum_violation=maxima[0],
                six_worst_rms=float(np.sqrt(np.mean(np.square(maxima[:6])))))


def energy(issues,scale):
    residual=[]
    for name,source in issues.items():
        x=np.maximum(0.,source)
        # All stations enter the merit. The four largest errors receive additional weight.
        xs=np.sort(x)[::-1][:4]
        residual.extend((x/np.sqrt(len(x))).tolist());residual.extend(xs.tolist())
    return np.asarray(residual)*scale


def bounds(pair,settings):
    n=4*pair.nfree;z=pair.nz-2
    lo=np.r_[np.full(n,-settings['cart_bound']),settings['height_range'][0],settings['extra_range'][0],np.full(z,-settings['z_limit'])]
    hi=np.r_[np.full(n,settings['cart_bound']),settings['height_range'][1],settings['extra_range'][1],np.full(z,settings['z_limit'])]
    return lo,hi


def family_score(rep):
    return (float(rep['maximum_violation']),float(rep['six_worst_rms']))


def inverse_data(shape):
    return dict(L=float(shape['length']),roots=[dict(x) for x in shape['roots']],
        z=shape['z'].tolist(),inverse_arclength_residuals=[a['max_arc_residual'] for a in shape['meridians']],
        independent_integrated_curve_lengths=[a['computed_length'] for a in shape['meridians']],
        endpoint_moment_error=shape['endpoint_moment_error'],end_radius_slope=shape['end_radius_slope'],
        projection_condition=float(shape['moment_condition']))


def changes(shape,old):
    gr=measure.physical(shape)
    source=np.linspace(0,1,len(old[0]));x=np.arange(shape['n']+1)/shape['n']
    return [float(np.max(np.linalg.norm(v-np.column_stack([np.interp(x,source,o[:,i]) for i in range(3)]),axis=1)))
            for v,o in zip(gr['X'],old,strict=True)]


def exact_working_velocity(shape,detail):
    out=[]
    for c,pin in zip(shape['controls'],detail['velocity_halfplanes'],strict=True):
        control=np.array([[Q.from_float(float(t)) for t in row] for row in c],dtype=object)
        pieces=measure.velocity_on_dyadic_cells(control,pin['levels']);floors=[]
        for row in pieces:
            floors.append(max(max(min(row[:,k]),-max(row[:,k])) for k in range(2)))
        lo=min(floors)
        if lo<=0:raise ValueError('No strict orientation for the dyadic control group')
        out.append(dict(dyadic_levels=pin['levels'],minimum_component=str(lo),
                        sampled_figure_uses_exact_binary64_controls=True))
    return out


def write_state(out,name,shape,c,sign):
    path=out/name
    np.savez_compressed(path,parameters=c,ray_sign=sign,length=shape['length'],z=shape['z'],controls=shape['controls'],
        profile=shape['physical'],z_on_nodes=shape['z_on_nodes'],
        positions=np.stack([m['position'] for m in shape['meridians']]),
        tangents=np.stack([m['tangent'] for m in shape['meridians']]),
        normals=np.stack([m['normal'] for m in shape['meridians']]),
        curvature=np.stack([m['curvature'] for m in shape['meridians']]),
        original_parameter=np.stack([m['original_parameter'] for m in shape['meridians']]))
    return digest(path)


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','input','out'):ap.add_argument('--'+name,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    start=time.perf_counter_ns()
    doc=dict(status='entered',new_seeds=[],steps=[],layers=[],repeated_old_mirror_steps=0,
             repeated_fixed_radius_searches=0,new_full_surface_solves=0,
             versions=[platform.python_version(),np.__version__,scipy.__version__])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        temp=out/'next-summary.tmp';temp.write_text(json.dumps(doc,allow_nan=False)+'\n');temp.replace(out/'summary.json')
    save()
    try:
        l,r,E,hard,old,doc['boundary_data']=inputs(cfg,args.input)
        opt=cfg['model'];pair=moving.Pair(l,r,E,opt);lo,hi=bounds(pair,opt);allseeds=[]
        def assess(c,sign,layer,locked=None):
            s=pair.shape(c,sign,*layer,locked=locked)
            shift=float(c[4*pair.nfree]);rows,detail=measure.rows(s,hard,shift)
            detail['hard_prefix_curvature_over_budget']=hard['fixed_prefix_peak']/detail['B']-1.
            rows['inherited_fixed_prefix_curvature']=np.array([detail['hard_prefix_curvature_over_budget']])
            return s,rows,compact(rows,detail)
        current_grid=opt['work_grid']
        for j,seed in enumerate(opt['seeds']):
            c=np.zeros(pair.size)
            c[4*pair.nfree:4*pair.nfree+2]=seed['height_extra'];sign=seed['ray_sign']
            try:
                s,rows,rep=assess(c,sign,current_grid)
                fp=write_state(out,'new-geometry-seed-%d.npz'%j,s,c,sign)
                doc['new_seeds'].append(dict(index=j,ray_sign=sign,diagnostics=rep,quadrature=inverse_data(s),file=fp))
                allseeds.append((family_score(rep),j,c,sign))
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as err:
                doc['new_seeds'].append(dict(index=j,ray_sign=sign,error=repr(err)))
            save()
        if not allseeds:raise ValueError('None of the genuinely moved Cartesian initial pairs were regular')
        allseeds.sort(key=lambda row:row[0]);winners=[]
        for _,j,seed,sign in allseeds[:opt['starts']]:
            c=seed.copy()
            for it,stage in enumerate(opt['stages']):
                grid=stage['grid'];base,allrows,parent=assess(c,sign,grid)
                init=c.copy();scale=hi-lo
                nres=len(energy(allrows,1))+len(c);record=[];evals=0;invalid=0
                best=(family_score(parent),c.copy(),base,parent)
                def fun(x):
                    nonlocal evals,invalid,best
                    evals+=1
                    try:
                        geo,rows,val=assess(x,sign,grid);score=family_score(val)
                        if score<best[0]:best=(score,x.copy(),geo,val)
                        return np.r_[energy(rows,1.),stage['damping']*(x-init)/scale]
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError):
                        invalid+=1
                        return np.full(nres,1e3*(1+np.linalg.norm((x-init)/scale)))
                iter_file=out/('seed%d-stage%d-example.npz'%(j,it))
                def callback(x):
                    xx=x.x if hasattr(x,'x') else x
                    try:
                        ss,rr,mm=assess(xx,sign,grid)
                        record.append(dict(maximum=mm['maximum_violation'],six=mm['six_worst_rms'],parameters=xx.tolist()))
                        np.savez_compressed(iter_file,parameters=xx,best_parameters=best[1],current_maximum=mm['maximum_violation'])
                    except (ValueError,ArithmeticError,np.linalg.LinAlgError):pass
                res=least_squares(fun,init,bounds=(lo,hi),x_scale=scale,method='trf',max_nfev=stage['iterations'],
                                  ftol=2e-7,xtol=1e-8,gtol=2e-8,callback=callback)
                # The best fully measured iterate is also compared with the center and all requested line trials.
                choices=[('initial',init),('best real query',best[1]),('full solution',res.x)]
                choices += [('actual step '+str(fr),init+fr*(res.x-init)) for fr in stage['fractions']]
                trials=[];states=[]
                for name,test in choices:
                    ss,rr,rep=assess(test,sign,grid)
                    trials.append(dict(name=name,maximum=rep['maximum_violation'],six=rep['six_worst_rms'],
                                       changed_from_old=changes(ss,old)))
                    states.append((family_score(rep),name,test.copy(),ss,rep))
                states.sort(key=lambda t:t[0]);score,name,c,s,rep=states[0]
                file=write_state(out,'new-two-mirror-%d-stage-%d.npz'%(j,it),s,c,sign)
                doc['steps'].append(dict(seed=j,stage=it,grid=grid,parent=parent,selected=name,actual=rep,
                    solver=dict(nfev=int(res.nfev),status=int(res.status),message=str(res.message),total_queries=evals,
                                invalid_queries=invalid,cost=float(res.cost),optimality=float(res.optimality)),
                    iterates=record,trials=trials,file=file,quadrature=inverse_data(s)));save()
            winners.append((family_score(rep),j,c.copy(),sign))
        # Choose across final training states using a fresh, denser selection panel.
        decisions=[]
        for _,j,c,sign in winners:
            s,rr,rep=assess(c,sign,opt['selection_grid']);decisions.append((family_score(rep),j,c,sign,rep))
        decisions.sort(key=lambda row:row[0]);_,j,c,sign,choice=decisions[0]
        doc['selection']=[dict(seed=a[1],maximum=a[0][0],six=a[0][1]) for a in decisions];save()
        coarse=None
        for k,layer in enumerate(opt['held_grids']):
            s,rows,rep=assess(c,sign,layer)
            piece=dict(grid=layer,canonical_formula_quadrature=inverse_data(s),actual=rep,
                       parameter_motion=changes(s,old),exact_dyadic_velocity_cover=exact_working_velocity(s,rep),
                       file=write_state(out,'separately-evaluated-selected-physical-meridians-%d.npz'%k,s,c,sign))
            if coarse is not None:
                frozen,rr,control=assess(c,sign,layer,locked=coarse)
                sample_index=np.arange(0,s['n']+1,s['n']//coarse['n'])
                if len(sample_index)!=coarse['n']+1:raise ValueError('Held evaluations must share original arclength fractions')
                piece['coarse_frozen_coefficients_on_fine_rule']=dict(actual=control,quadrature=inverse_data(frozen),
                    file=write_state(out,'frozen-coarse-physical-control-on-fine-grid.npz',frozen,c,sign))
                piece['same_definition_quadrature_change']=dict(length=float(s['length']-coarse['length']),
                    roots=[a['root']-b['root'] for a,b in zip(s['roots'],coarse['roots'],strict=True)],
                    z_max=float(np.max(abs(s['z']-coarse['z']))),controls_max=float(np.max(abs(s['controls']-coarse['controls']))),
                    axis_position_max=max(float(np.max(np.linalg.norm(v['position'][sample_index]-w['position'],axis=1)))
                        for v,w in zip(s['meridians'],coarse['meridians'],strict=True)),
                    axis_curvature_max=max(float(np.max(abs(v['curvature'][sample_index]-w['curvature'])))
                        for v,w in zip(s['meridians'],coarse['meridians'],strict=True)),
                    p_v_acc_max=np.max(abs(s['physical'][sample_index]-coarse['physical']),axis=0).tolist())
            doc['layers'].append(piece);coarse=s;save()
        doc.update(status='completed',selected_seed=j,scope='The fixed-coordinate meridians have changed. Quadrature comparisons approximate one arclength-root and radius-moment definition; the extra locked-control layer evaluates exactly the same stored control values. Necessary spatial tests refer to the new measured physical pair with finite hard rim data and its ordinary and Cartesian-signed polar hypotheses. The two rim Codazzi averages are numerical. None of the finite station screens establish the whole circle metric, an interpolation between the mirrors, global reach, or a full shell.')
        save()
    except Exception as err:
        doc.update(status='partial',exception=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
