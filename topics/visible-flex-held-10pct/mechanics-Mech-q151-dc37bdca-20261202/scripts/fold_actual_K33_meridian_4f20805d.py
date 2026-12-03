"""Locate strain and the recovered critical radial direction at the actual K33/G5 thin-shell fold."""
import argparse
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

import amplitude_G5_meridian_profiles_4f20805d as profiles
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
from amplitude_local_meridian_basis_4f20805d import physical_trace
from amplitude_radial_profile_4f20805d import RemainingRule
import fold_source_center_4f20805d as fold
from fold_saved_section_recovery_4f20805d import restore
from q151_ritz import R

require=fold.require
MEASURES=('mid_abs','both_surfaces_abs','exterior_abs','interior_abs',
          'radial_displacement_mm_per_mm','radial_mid_strain_per_mm',
          'radial_exterior_strain_per_mm','radial_interior_strain_per_mm')
ENERGIES=('membrane_J','bending_J','radial_positive_membrane_J_per_mm2','radial_positive_bending_J_per_mm2')


def directional(block,x,w,sign,steps):
    y=block.jets(x)
    dy=block.basis.apply(w)
    gradients=[]
    for step in steps:
        _,jp,ep,kp=block.forms_at(y+step*dy)
        _,jm,em,km=block.forms_at(y-step*dy)
        require(min(np.min(jp),np.min(jm))>0,'Singular directional material chart')
        gradients.append(((ep-em)/(2*step),(kp-km)/(2*step)))
    ec,kc=gradients[0]
    ef,kf=gradients[1]
    de,dk=(4*ef-ec)/3,(4*kf-kc)/3
    ref=block.s
    metrics=np.stack((np.linalg.norm(dy[0],axis=-1),profiles.strain_abs(ref,de),
        profiles.strain_abs(ref,de-sign*block.h*dk/2),profiles.strain_abs(ref,de+sign*block.h*dk/2)))
    energies=np.stack((ref.invariant(de,block.Cm)[0].sum(axis=1),
                       ref.invariant(dk,block.Cb)[0].sum(axis=1)))/1000
    # Positive tensor-variation norms omit geometric-prestress terms. They are
    # used only to locate a mode and are not the second variation of total energy.
    error=np.array([np.max(abs(ef-ec)),np.max(abs(kf-kc))])
    reference=np.array([np.max(abs(de)),np.max(abs(dk))])
    stiffness=float(w@block.hessian_action(x)(w))
    return metrics,energies,error,reference,stiffness


def direction_trace(shell,x,w,azimuth,steps):
    """Trace the actual radial direction at both equator sides and original controlled rings."""
    from q151_ritz import forms
    u=np.arange(azimuth)*2*np.pi/azimuth
    rows=[]
    for side in (1,-1):
        ids=shell.rings[shell.grid.side[shell.rings]==side]
        require(len(ids)==1,'Expected one original material ring per hemisphere')
        q=np.array([0.,shell.grid.q[ids[0]]])
        view=shell.sample('shoulder',q,u,side)
        A,B,_,j0=forms(view.grid.y0)
        y=view.jets(x)
        dy=view.basis.apply(w)
        inverse=1/j0**2
        ai=(A[2]*inverse,-A[1]*inverse,A[0]*inverse)
        fields=[]
        for step in steps:
            ap,bp,_,jp=forms(y+step*dy)
            am,bm,_,jm=forms(y-step*dy)
            require(min(np.min(jp),np.min(jm),np.min(j0))>0,'Singular radial-direction trace')
            fields.append(((np.asarray(ap)-np.asarray(am))/(4*step),
                           (np.asarray(bp)-np.asarray(bm))/(2*step)))
        ec,kc=fields[0]
        ef,kf=fields[1]
        de,dk=(4*ef-ec)/3,(4*kf-kc)/3
        def principal(v):
            a,b,c=v
            mean=.5*(ai[0]*a+2*ai[1]*b+ai[2]*c)
            return abs(mean)+np.sqrt(np.maximum(0.,mean**2-inverse*(a*c-b*b)))
        sign=-side
        values=dict(radial_displacement_mm_per_mm=np.linalg.norm(dy[0],axis=-1),
                    radial_mid_strain_per_mm=principal(de),
                    radial_exterior_strain_per_mm=principal(de-sign*shell.h*dk/2),
                    radial_interior_strain_per_mm=principal(de+sign*shell.h*dk/2))
        for ir,label in enumerate(('equator','original_ring')):
            peaks={}
            for name,val in values.items():
                j=int(np.argmax(val[ir]))
                peaks[name]=dict(value=float(val[ir,j]),azimuth_deg=float(np.rad2deg(u[j])))
            error=[float(np.max(abs((ef-ec)[:,ir]))),float(np.max(abs((kf-kc)[:,ir])))]
            reference=[float(np.max(abs(de[:,ir]))),float(np.max(abs(dk[:,ir])))]
            rows.append(dict(trace=label,source_q=float(q[ir]),side=side,angular_points=azimuth,
                peaks=peaks,tensor_step_difference=error,tensor_reference=reference,
                tensor_step_relative=[e/max(r,np.finfo(float).tiny) for e,r in zip(error,reference)]))
    return rows


def attach_arc_locations(report,shell):
    """Natural unmarked meridian arc in mm; all sampled cap locations lie outside the tiny markers."""
    from scipy.integrate import quad
    from q151_ritz import L
    scale=shell.scale*150/shell._geom.height
    shoulder_length=float(shell._geom.meridian.coordinate(np.array([L]))[0][0])
    def arc(chart,q,side):
        if chart=='shoulder':
            length=float(shell._geom.meridian.coordinate(np.array([q]))[0][0])
        else:
            require(q>1e-9,'A marked polar microdisk needs its actual local metric')
            length=shoulder_length+quad(lambda t:float(np.sqrt(shell._geom.target('cap',np.array([t]))[0][0])),
                                         q,R,epsabs=1e-12,epsrel=1e-12)[0]
        return float(side*scale*length)
    for row in report.get('peak_locations',[]):
        for loc in [row['location'],*row['chart_side_maxima']]:
            loc['natural_meridian_arc_from_equator_mm']=arc(loc['chart'],loc['source_q'],loc['side'])
        location=row['location']
        for band in row['connected_peak_bands']:
            band['natural_arc_endpoints_mm']=[arc(location['chart'],v,location['side'])
                                              if location['chart']=='shoulder' or v>1e-9 else None
                                              for v in (band['source_q_min'],band['source_q_max'])]
    for key in ('two_sided_equator_and_original_ring','radial_direction_equator_and_original_ring'):
        for group in report.get(key,[]):
            for row in group:
                row['natural_meridian_arc_from_equator_mm']=arc('shoulder',row['source_q'],row['side'])
    report['arc_location_convention']='Signed natural reference meridian length from the equator; shoulder uses the actual q-to-arc map. Reported cap peaks are outside the polar microdisks.'



def peak_summary(values,qhit,uhit,edges):
    out=[]
    for im,name in enumerate(MEASURES):
        field=values[im]
        index=int(np.argmax(field))
        loc=profiles.loc(edges,index,qhit[im,index],uhit[im,index])
        chart,side=edges[index][:2]
        regions=[]
        for hemisphere in (1,-1):
            for name_chart in ('shoulder','cap'):
                ids=np.flatnonzero([row[:2]==(name_chart,hemisphere) for row in edges])
                j=int(ids[np.argmax(field[ids])])
                regions.append(dict(value=float(field[j]),**profiles.loc(edges,j,qhit[im,j],uhit[im,j])))
        bands=[]
        for fraction in (.95,.99):
            available=np.array([row[:2]==(chart,side) for row in edges]) & (field>=fraction*field[index])
            low=high=index
            while low>0 and available[low-1]:
                low-=1
            while high+1<len(field) and available[high+1]:
                high+=1
            bands.append(dict(peak_fraction=fraction,source_q_min=float(edges[low][2]),
                source_q_max=float(edges[high][3]),panel_start=edges[low][4],panel_stop_inclusive=edges[high][4]))
        out.append(dict(measure=name,value=float(field[index]),location=loc,connected_peak_bands=bands,
                        chart_side_maxima=regions))
    return out


def energy_summary(values,edges):
    out=[]
    for im,name in enumerate(ENERGIES):
        v=values[im]
        total=float(v.sum())
        require(np.isfinite(total) and np.min(v)>=-1e-20,'Invalid positive material energy')
        regions=[]
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                ids=np.flatnonzero([r[:2]==(chart,side) for r in edges])
                mass=v[ids]
                z=float(mass.sum())
                cumulative=np.cumsum(mass)
                bounds=[]
                for fraction in (.5,.9,.99):
                    if z>0:
                        k=min(len(ids)-1,int(np.searchsorted(cumulative,fraction*z)))
                        bounds.append(dict(cumulative_fraction=fraction,from_source_q=float(edges[ids[0]][2]),
                                           to_source_q=float(edges[ids[k]][3])))
                peak=int(ids[np.argmax(mass)])
                regions.append(dict(chart=chart,side=side,total=float(z),fraction_of_whole=z/total if total>0 else None,
                    maximum_panel=edges[peak][4],maximum_panel_q=[float(edges[peak][2]),float(edges[peak][3])],
                    cumulative_from_chart_origin=bounds))
        out.append(dict(quantity=name,total=total,regions=regions))
    return out


def assemble(a,shell,rule,x,w,metadata,request):
    edges=[]
    starts={}
    boundaries={'shoulder':np.asarray(shell._geom.data['knots']),'cap':np.linspace(0.,R,33)}
    for side in (1,-1):
        for chart in ('shoulder','cap'):
            starts[chart,side]=len(edges)
            edge=boundaries[chart]
            edges.extend((chart,side,l,r,i) for i,(l,r) in enumerate(zip(edge[:-1],edge[1:])))
    shape=(len(MEASURES),len(edges))
    peak=np.zeros(shape)
    qhit=np.zeros(shape)
    uhit=np.zeros(shape)
    energy=np.zeros((len(ENERGIES),len(edges)))
    derivative_error=np.zeros(2)
    derivative_reference=np.zeros(2)
    block_stiffness=np.zeros((556,8))
    steps=np.asarray(request['directional_steps_C_mm'])
    require(len(steps)==2 and steps[0]>0 and steps[1]==steps[0]/2,'Expected step and half-step')
    identity=nested.signature(dict(request=a.request_sha,code=radial.sha(Path(__file__)),
        field=radial.digest(x),direction=radial.digest(w),rule=rule.meta))
    file=a.out/'fold_meridian_panels.npz'
    done=0
    if file.exists():
        with np.load(file,allow_pickle=False) as z:
            require(str(z['contract'])==identity,'Saved diagnostic belongs to another actual field')
            done=int(z['completed_blocks'])
            for name,dest in (('peak',peak),('q',qhit),('u',uhit),('energy',energy),
                              ('derivative_error',derivative_error),('derivative_reference',derivative_reference),
                              ('block_stiffness',block_stiffness)):
                value=z[name]
                require(value.shape==dest.shape and value.dtype==dest.dtype and np.isfinite(value).all(),
                        'Saved diagnostic array shape or payload differs')
                dest[:]=value
    require(0<=done<=556,'Invalid saved diagnostic progress')
    def persist():
        profiles.save_npz(file,contract=identity,completed_blocks=done,peak=peak,q=qhit,u=uhit,energy=energy,
            derivative_error=derivative_error,derivative_reference=derivative_reference,block_stiffness=block_stiffness)
    for block,j0,sign in radial.SplitQuadrature(shell,RemainingRule(rule,done),False).blocks():
        if time.monotonic()>a.deadline:
            persist()
            return dict(status='time_budget',complete=False,completed_blocks=done,array_sha256=radial.sha(file))
        grid=block.grid
        chart='shoulder' if grid.dq[0]<0 else 'cap'
        side=int(grid.side[0])
        labels=np.searchsorted(boundaries[chart],grid.q,side='right')-1
        require(np.all((labels>=0)&(labels<len(boundaries[chart])-1)),'Source point outside a material span')
        ids=starts[chart,side]+labels
        physical,base_energy=profiles.point_fields(block,x,sign)
        mode,mode_energy,error,reference,stiffness=directional(block,x,w,sign,steps)
        all_values=np.concatenate((physical,mode),axis=0)
        all_energy=np.concatenate((base_energy,mode_energy),axis=0)
        derivative_error=np.maximum(derivative_error,error)
        derivative_reference=np.maximum(derivative_reference,reference)
        for im,vec in enumerate(all_energy):
            np.add.at(energy[im],ids,vec)
        for im,arr in enumerate(all_values):
            angles=np.argmax(arr,axis=1)
            maxima=arr[np.arange(len(angles)),angles]
            for panel in np.unique(ids):
                local=np.flatnonzero(ids==panel)
                row=local[np.argmax(maxima[local])]
                if maxima[row]>peak[im,panel]:
                    peak[im,panel]=maxima[row]
                    qhit[im,panel]=grid.q[row]
                    uhit[im,panel]=grid.u[angles[row]]
        block_stiffness[done]=[0 if chart=='shoulder' else 1,side,int(labels[0]),int(labels[-1]),
                               float(grid.q[0]),float(grid.q[-1]),stiffness,float(np.linalg.norm(mode_energy))]
        done+=1
        if done%32==0 or done==556:
            persist()
    require(done==556,'Source diagnostic is incomplete')
    old=metadata['latest_observation']
    pairs={'membrane_J':float(energy[0].sum()),'bending_J':float(energy[1].sum()),
           'mid_abs':float(peak[0].max()),'exterior_abs':float(peak[2].max()),'interior_abs':float(peak[3].max())}
    replay={}
    for name,value in pairs.items():
        rel=abs(value-old[name])/max(abs(old[name]),1e-30)
        require(rel<=1e-7,'Frozen actual center failed source replay: '+name)
        replay[name]=dict(value=value,stored=old[name],relative_difference=rel)
    stiff=float(block_stiffness[:,6].sum())
    require(abs(stiff-old['k_N_per_mm'])<=1e-8,'Block HVP sum differs from saved full critical tangent')
    signed=[]
    for index in np.argsort(-abs(block_stiffness[:,6]))[:20]:
        row=block_stiffness[index]
        signed.append(dict(block=int(index),chart='shoulder' if row[0]==0 else 'cap',side=int(row[1]),
            first_panel=int(row[2]),last_panel=int(row[3]),source_q_min=row[4],source_q_max=row[5],
            signed_radial_stiffness_N_per_mm=row[6]))
    traces=[physical_trace(shell,x,n) for n in request['trace_azimuths']]
    ratio=derivative_error/np.maximum(derivative_reference,np.finfo(float).tiny)
    return dict(status='evaluated',complete=True,completed_blocks=done,contract_sha256=identity,
        actual_field_replay=replay,peak_locations=peak_summary(peak,qhit,uhit,edges),
        energy_distributions=energy_summary(energy,edges),two_sided_equator_and_original_ring=traces,
        radial_direction_equator_and_original_ring=[direction_trace(shell,x,w,n,steps) for n in request['trace_azimuths']],
        directional_step_audit=dict(steps_C_mm=steps.tolist(),tensor_maximum_error=derivative_error.tolist(),
            tensor_maximum_reference=derivative_reference.tolist(),relative_error=ratio.tolist(),
            below_two_percent=bool(np.max(ratio)<=.02)),
        signed_critical_tangent=dict(recovered_complete_matrix_N_per_mm=old['k_N_per_mm'],
            sum_of_556_independent_HVP_blocks_N_per_mm=stiff,
            absolute_sum_N_per_mm=float(abs(block_stiffness[:,6]).sum()),
            positive_sum_N_per_mm=float(np.maximum(block_stiffness[:,6],0).sum()),
            negative_sum_N_per_mm=float(np.minimum(block_stiffness[:,6],0).sum()),
            absolute_replay_difference_N_per_mm=abs(stiff-old['k_N_per_mm']),largest_absolute_blocks=signed),
        artifact_only=dict(name=file.name,sha256=radial.sha(file),bytes=file.stat().st_size,
            panels=len(edges),peak_quantities=list(MEASURES),energy_quantities=list(ENERGIES),
            block_columns=['chart_0shoulder_1cap','side','first_panel','last_panel','q_first','q_last',
                           'signed_critical_stiffness_N_per_mm','mode_energy_vector_norm']),
        scope='Same actual K33/G5 fold, no new equilibrium and no displacement-space convergence assertion. Positive mode norms omit prestress; signed block HVPs include it. Sampled peaks and step checks are finite-precision evidence.')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cache','grid-dir','out','request'):
        p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--request-sha',required=True)
    p.add_argument('--returned-plan',type=Path)
    p.add_argument('--returned-plan-sha')
    p.add_argument('--minutes',type=float,default=240.)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    if not a.request.is_absolute():
        a.request=a.base/a.request
    require(radial.sha(a.request)==a.request_sha,'Diagnostic request differs')
    request=json.loads(a.request.read_bytes())
    a.out.mkdir(parents=True,exist_ok=True)
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    require(np.isfinite(a.minutes) and a.minutes>0,'Positive finite diagnostic budget required')
    if a.returned_plan:
        proof=dict(new_equilibria=0,stage='receive-original-a60-K21',status='started')
        try:
            if not a.returned_plan.is_absolute():
                a.returned_plan=a.base/a.returned_plan
            worker=Path(__file__).with_name('receive_D150_K25_and_new_native_folds_4f20805d.py')
            require(radial.sha(worker)=='76387760a5d79278b3ee6b9582f2874c25e43d72d6151032785c43cadc0ae8aa' and
                    radial.sha(a.returned_plan)==a.returned_plan_sha,'Original-archive receiver or plan changed')
            result=subprocess.run([sys.executable,str(worker),'--out',str(a.out/'native_a60'),
                '--plan',str(a.returned_plan),'--plan-sha',a.returned_plan_sha],cwd=a.base)
            proof.update(status='completed' if result.returncode==0 else 'failed',exit_code=result.returncode,
                         plan_sha256=a.returned_plan_sha)
        except Exception as error:
            proof.update(status='failed',exception=type(error).__name__,message=str(error))
        radial.save(a.out/'original_a60_reception_stage.json',proof)
    a.deadline=time.monotonic()+a.minutes*60.
    a.plan_sha=request['fold_plan_sha256']
    planfile=a.base/request['fold_plan']
    require(radial.sha(planfile)==a.plan_sha,'Original fold model differs')
    a.fold_plan=json.loads(planfile.read_bytes())
    a.angle,a.K,a.order,a.mode=90,33,5,'fold'
    a.from_block_index=a.from_block_sha=a.h_mm=a.c_fraction=None
    a.inner_target,a.force_target_N,a.curvature_target=1e-8,1e-7,3e-6
    try:
        with tempfile.TemporaryDirectory(dir=a.grid_dir) as temp:
            work=Path(temp)
            a.fresh_native_grid=work/'native'
            a.fresh_native_grid.mkdir()
            model,q,off,rows,D,x,w,vh,metadata,recovery=restore(a,request,work)
            radial.save(a.out/'saved_source_tangent_recovery.json',recovery)
            vectors=a.out/'recovered_physical_directions.npz'
            profiles.save_npz(vectors,x=x,radial_direction=w,wall_direction=vh)
            rule=radial.RadialRule(model._geom,5,128,32)
            report=assemble(a,model,rule,x,w,metadata,request)
            attach_arc_locations(report,model)
            report.update(schema='q151-actual-thin-K33-fold-meridian-and-critical-direction-v1',
                request_sha256=a.request_sha,parent=request['parent'],h_mm=model.h,
                C_mm=metadata['C_mm'],C_over_C0=metadata['C_over_C0'],
                original_ring_q=model.grid.q[model.rings].tolist(),
                recovered_vector_file=vectors.name,recovered_vector_sha256=radial.sha(vectors),
                operator_sha256={name:radial.sha(Path(__file__).with_name(name)) for name in
                  (Path(__file__).name,'fold_saved_section_recovery_4f20805d.py',
                   'amplitude_G5_meridian_profiles_4f20805d.py','amplitude_local_meridian_basis_4f20805d.py')})
            radial.save(a.out/'thin_fold_meridian.json',report)
    except Exception as error:
        radial.save(a.out/'incomplete.json',dict(status='incomplete',exception=type(error).__name__,message=str(error)))
        raise


if __name__=='__main__':
    main()
