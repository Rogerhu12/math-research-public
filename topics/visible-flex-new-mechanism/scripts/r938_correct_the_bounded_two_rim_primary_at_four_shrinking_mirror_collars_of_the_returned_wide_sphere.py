"""Continue the archived quarter-turn mirror pair through full-span constraints and a new physical longitude graph."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from types import SimpleNamespace
import time
import traceback
import numpy as np
import r938_fit_independent_mirror_meridians_and_evaluate_a_complete_quarter_turned_wide_sphere as prior
import r938_build_a_bounded_two_rim_primary_and_close_the_four_mirror_jet_corrections_at_its_ends as whit
import r938_lift_the_admissible_two_mirror_radius_in_a_positive_longitude_chart_and_restore_all_three_rim_traces as physical


def main():
    cli=argparse.ArgumentParser()
    for k in ('config','input','out'):cli.add_argument('--'+k,type=Path,required=True)
    args=cli.parse_args();cfg=json.loads(args.config.read_bytes());op=cfg['model'];out=args.out
    out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='entered',previous_least_squares_stages_repeated=0,previous_PDEs_repeated=0,previous_hard_radius_linear_programs_repeated=0,
           new_complete_maps=[])
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;tmp=out/'partial-summary.tmp'
        tmp.write_text(json.dumps(d,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    def file(group,key):
        return prior.old.checked(args.input/group,cfg[group][key])
    save()
    try:
        stopped=json.loads(file('failed','summary').read_bytes())
        if (stopped['status']!='partial' or stopped.get('new_complete_maps')!=[] or
            stopped['exception']!="ArithmeticError('Nonfinite interval for a physical control radius')" or
            stopped['parent']!=cfg['hard']['field'] or stopped['registered_original_turn_state']!=cfg['winner']['field']):
            raise ValueError('Different previously stopped control-circle evaluation')
        d['restored_zero_map_run']=cfg['failed']['run']
        d['first_control_bounds_complete']=False
        save()
        paid=json.loads(file('winner','summary').read_bytes());base=json.loads(file('parent','summary').read_bytes())
        if (paid['status']!='complete' or paid['field']!=cfg['winner']['field'] or
            paid['old_registered_state']!=base['parent_state'] or paid['rational_curve_radius']['passed'] or
            paid['rational_curve_radius']['positive_full_circle_sign_spans']!=cfg['winner']['old_signs']):
            raise ValueError('Different returned mirror/radius parent')
        with np.load(file('winner','field'),allow_pickle=False) as z:
            w=z['w'].copy();K=z['knots'].copy();C=json.loads(str(z['certificate']));native=z['starting_native_u'].copy()
            if not bool(z['quarter_turn']):raise ValueError('The chosen donor must be quarter-turned')
        with np.load(file('parent','rims'),allow_pickle=False) as z:
            u=z['u'].copy();left=z['left_six'].copy();right=z['right_six'].copy();E=z['radius_two_jets'].copy()
        if not np.array_equal(u,native):raise ValueError('Changed material labels')
        M=prior.axes.Axes(u,left,right,E,op,True,op['held_order'])
        L,H,f,z=M.decode(w)
        if (str(Q.from_float(float(L)))!=C['exact_length'] or C['height_shift']!=float(H) or
            C['rational_f']!=[[str(Q.from_float(float(v))) for v in ff] for ff in f] or
            M.A!=paid['physical_left'] or M.C!=paid['physical_right_rotated']):
            raise ValueError('The exact original turn functions or physical frames changed')
        hard_doc=json.loads(file('hard','summary').read_bytes())
        if (hard_doc['new_reference']!=cfg['hard']['field'] or hard_doc['parent']!=cfg['winner']['field'] or
            hard_doc['radial_constraints'][-1]['hard_inequalities']!=18892 or
            min(hard_doc['radial_constraints'][-1]['physical_minima'].values())<=0):
            raise ValueError('Missing certified full-latitude radius at the selected turns')
        with np.load(file('hard','field'),allow_pickle=False) as z:
            cert=json.loads(str(z['certificate']))
            if (not cert['passed'] or not np.array_equal(z['original_turn_state'],w) or
                not np.array_equal(z['hard_left'],left) or
                not np.array_equal(z['hard_right_rotated'],prior.axes.reoriented(right,True,H)) or
                cert['original_f']!=C['rational_f'] or cert['exact_length']!=C['exact_length']):
                raise ValueError('Different hard turns, radius or boundary labels')
        d.update(parent=cfg['hard']['field'],registered_original_turn_state=cfg['winner']['field'],
                 previous_winning_spatial_field=hard_doc['new_complete_maps'][-1]['full_bridge_file'],
                 physical_length=L,cap_height_shift=H,
                 fixed_poles_diameter_lower=hard_doc['fixed_poles_diameter_lower'],
                 waist_diameter_strict_lower=hard_doc['waist_diameter_strict_lower'],
                 inherited_fixed_disk_sample_chord=hard_doc['inherited_fixed_disk_sample_chord'],
                 inherited_fixed_shoulder_sample_chord=hard_doc['inherited_fixed_shoulder_sample_chord'],
                 stored_certified_radial_minima=hard_doc['radial_constraints'][-1]['exact_minima'])
        save()
        with np.load(file('prefix','field'),allow_pickle=False) as z:
            pt=z['t'][:69].copy();pu=z['u'].copy();P=z['jets'][:69].transpose(1,0,2,3).copy()
        if not np.array_equal(pu,u) or not np.array_equal(P[:,-1],left):raise ValueError('Changed negative prefix')
        with np.load(file('disk','field'),allow_pickle=False) as z:
            zm={k:z[k].copy() for k in ('arc','coefficients','rim','ext_linear','clip_start','series','c','P','W')}
        diff=np.linalg.norm(prior.parent.original_disk(zm,op['B'],u,op['T'])-right,axis=-1).max(axis=1)
        if diff.max()>3.e-11:raise ValueError('Changed unrotated complete positive donor')
        H0=prior.parent.prof.HardData(zm,op);anchor=prior.axes.reoriented(right,True,H)
        model=SimpleNamespace(s=SimpleNamespace(x=np.unique([float(Q(t)) for t in cert['z_knots']])))
        # The two axial quintics and exact p are evaluated from the paid controls.
        # No displaced full-latitude surface of the previous search is reevaluated.
        Z=physical.PhysicalGraph(M,cert,w,u,left,anchor,dict(op,seam_length=.22,axis_localization_order=5))
        def assess(W,j,grid):
            outrow=prior.full(op,model,cert,w,W,pt,pu,P,zm,H0,grid,out,j)
            sg=np.unique(np.r_[np.linspace(0,W.L,grid[1]),W.knots,W.cut,W.L-W.cut])
            ug=2*np.pi*np.arange(grid[0])/grid[0]
            rad=W.axis.p(sg)
            outrow['primary_without_mirror_correction']=prior.read(W.last_base,np.column_stack((np.ones(len(sg)),rad)),sg,ug,op['r'])
            outrow['mirror_readout']=W.readout
            axis_jets=W.jets(sg,np.array([0.,np.pi/2]))
            target_K=-W.axis.p(sg,nu=2)/rad
            band=(sg<W.cut)|(sg>W.L-W.cut)
            axis_report={}
            for label,T in [('raw',axis_jets),('compressed',prior.clip(axis_jets,op['clip_start'],float(Q(op['D_upper']))/2)[0])]:
                N=np.cross(T[2],T[1]);area=np.linalg.norm(N,axis=-1);N/=np.maximum(area,1.e-100)[...,None]
                first=np.stack([np.sum(T[i]*T[j],axis=-1) for i,j in ((1,1),(1,2),(2,1),(2,2))],axis=-1).reshape(len(sg),2,2,2)
                h=np.stack([np.sum(T[i]*N,axis=-1) for i in (3,4,4,5)],axis=-1).reshape(len(sg),2,2,2)
                Kact=np.linalg.det(h)/np.maximum(area**2,1.e-100)
                mer=h[:,:,0,0]/np.maximum(first[:,:,0,0],1.e-100)
                scale=np.column_stack([np.ones(len(sg)),rad])
                norm=first/scale[:,None,:,None]/scale[:,None,None,:]
                error=np.max(abs(np.linalg.eigvalsh(norm)-1),axis=-1)
                axis_report[label]={}
                for tag,ix in [('two_corner_bands',band),('central_mirrors',~band)]:
                    axis_report[label][tag]=dict(stations=int(np.sum(ix)),
                        maximum_relative_Gram_by_axis=error[ix].max(axis=0).tolist(),
                        maximum_Gauss_minus_fixed_K_by_axis=np.abs(Kact[ix]-target_K[ix,None]).max(axis=0).tolist(),
                        incompatible_axial_signs_when_target_K_positive=int(np.sum((target_K[ix]>1.e-6)&(mer[ix,0]*mer[ix,1]<0))),
                        minimum_axis_area=float(np.min(area[ix])))
            outrow['actual_axial_geometry_after_corner_compatibility']=axis_report

            peaks=[]
            for name,compressed in [('raw_middle',False),('bounded_middle',True)]:
                item=outrow[name]['curvature']
                if item is None:continue
                station,angle=item[1];sg1=np.array([station]);u1=np.array([angle])
                raw=W.jets(sg1,u1);base=W.base(sg1,u1)
                order=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
                base=np.stack([base[a,b,0,0] for a,b in order])
                geom=(prior.clip(raw,op['clip_start'],float(Q(op['D_upper']))/2)[0] if compressed else raw)[:,0,0]
                raw=raw[:,0,0];N=np.cross(geom[2],geom[1]);N/=np.linalg.norm(N)
                A=np.stack((geom[1],geom[2]),axis=1);G=A.T@A;inv=np.linalg.inv(np.linalg.cholesky(G))
                def second(J):return (J[[3,4,4,5]]@N).reshape(2,2)
                lam,V=np.linalg.eigh(inv@second(geom)@inv.T);k=np.argmax(abs(lam));v=inv.T@V[:,k]
                contributions=[float(v@second(X)@v) for X in (base,raw-base,geom-raw)]
                peaks.append(dict(field=name,s=station,u=angle,signed_curvature=float(lam[k]),
                    unit_material_direction=v.tolist(),base_mirror_compression=contributions,
                    decomposition_residual=float(sum(contributions)-lam[k])))
            outrow['physical_curvature_peaks']=peaks
            return outrow
        choices=[];rows=[]
        for j,(width,ramp) in enumerate(cfg['whitney']['charts']):
            opt=dict(op,**cfg['whitney']['base'],angular_width=width,corner_radius=ramp)
            W=whit.Primary(Z,left,anchor,opt,rows[0] if rows else None);rows.append(W)
            if j==0:
                d['first_control_bounds_complete']=True
                d['shared_control_circle_certificate']=W.chart_certificate
                save()
            row=assess(W,j,cfg['whitney']['layouts'][0]);row.update(angular_width=width,corner_radius=ramp)
            d['new_complete_maps'].append(row);save()
            mid=row['bounded_middle'];k=mid['curvature'];err=mid['fixed_g'];ph=mid['ordered_phase']
            score=max(err[0],ph[0],op['r']*k[0]-1) if k is not None and mid['invalid_shape_locations']==0 else 1.e12
            choices.append((score,j))
        score,j=min(choices)
        final=assess(rows[j],len(choices),cfg['whitney']['layouts'][1]);final.update(source_chart=j)
        d['new_complete_maps'].append(final)
        d.update(status='complete',selected_working_chart=j,coarse_selection_score=score,
            scope='One canonical rational knot-and-weight two-rim primary and its six dyadic Fourier boundary traces. The 3/2/1 vanishing orders for the mirror differences give a C2 map on both closed collars. Frozen mathematical turning integrals are sampled by one radial Hermite representation, the finite primary fits its own three traces, and analytic donor differences remain distinct. The canonical and binary64-weight control norms both have rigorous direct Fourier enclosures, evaluated once for the common base. The fully corrected field is read before and after its global radius compression. Complete spatial Gram, phase, curvature, normal and seam values are finite checks. The positive shared metric is the same fd36893 definition throughout.')
        save()
    except Exception as exc:
        d.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
