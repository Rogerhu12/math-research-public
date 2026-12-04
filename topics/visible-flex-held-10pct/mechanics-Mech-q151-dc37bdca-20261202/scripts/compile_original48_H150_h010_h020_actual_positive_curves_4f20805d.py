"""Compile measured fixed-amplitude H150 histories from the signed equilibria at their own thickness."""
import argparse
import csv
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path


def require(value, message):
    if not value:
        raise ValueError(message)


def checked(path,digest):
    data=path.read_bytes()
    require(hashlib.sha256(data).hexdigest()==digest,'Changed source '+str(path))
    return data


def document(path,digest):
    return json.loads(checked(path,digest))


def csv_rows(data):
    return list(csv.DictReader(data.decode('utf-8').splitlines()))


def from_table(a):
    return dict(C_mm=float(a['C_mm']),S_mm=float(a['S_mm']),U_J=float(a['total_J']),Um_J=float(a['membrane_J']),
        Ub_J=float(a['bending_J']),radial_force_N=float(a['C_reaction_N']),torque_Nm=float(a['torque_Nm']),
        mid_abs=float(a['quadrature_mid_abs']),exterior_abs=float(a['quadrature_exterior_abs']),
        interior_abs=float(a['quadrature_interior_abs']),surface_max_abs=float(a['maximum_surface_abs']),
        B_registered_rms_mm=float(a['B_registered_rms_mm']))


def source_points(base,request):
    def read(spec):
        return checked(base/spec['path'],spec['sha256'])
    levels=json.loads(read(request['full_anchors']))
    first=csv_rows(read(request['first_two']))
    anchors=csv_rows(read(request['free_anchors']))
    natural=next(row for row in csv_rows(read(request['natural_reference'])) if row['kind']=='analytic_natural_field' and
        int(row['angle_deg'])==0 and int(row['i_from_full'])==0)
    bounds=(.1,.2)
    states={}
    for a in levels['states']:
        h,degree=a['h_mm'],a['degree']
        if h not in bounds:continue
        require(a['G3']['stationarity_pass'] and a['G5']['stationarity_pass'],'Missing full-state source equilibrium')
        states[h,degree,0]=dict(**from_table(a['G5']),x_sha256=a['actual_L2_field']['x_sha256'],
            incoming_x_sha256=None,point_sha256=a['source_result_sha256'],G3_projected_inf=a['G3']['projected_inf'],
            G5_projected_inf=a['G5']['projected_inf'],energy_force_2pct=a['source_force_energy_and_amplitude_2pct'],
            mid_and_each_face_2pct=a['source_midsurface_and_maximum_face_2pct'] and all(a['source_each_physical_face_2pct'].values()))
    for h in bounds:
        zero=next(q for q in anchors if q['case']==f'H150_h{round(100*h):03d}-zero90')
        natural_row=dict(C_mm=float(zero['C0_mm']),S_mm=0.,U_J=0.,Um_J=0.,Ub_J=0.,radial_force_N=0.,torque_Nm=0.,
            mid_abs=0.,exterior_abs=0.,interior_abs=0.,surface_max_abs=0.,B_registered_rms_mm=None,
            G3_projected_inf=0.,G5_projected_inf=0.,energy_force_2pct=None,mid_and_each_face_2pct=None,
            x_sha256=natural['x_sha256'],incoming_x_sha256=None,point_sha256=request['natural_reference']['sha256'])
        require(float(natural['total_J'])==0 and abs(natural_row['C_mm']-float(natural['G5_C_mm']))<=1e-12,
                'Different same-body zero-displacement field')
        states[h,0,0]=natural_row
    for q in first:
        h,degree,i=float(q['h_mm']),int(q['degree']),int(q['index'])
        if h not in bounds:continue
        require(q['size']=='H150' and float(q['scale'])==1 and q['stationarity_both']=='true' and i in (1,2)
                and (h,degree,i) not in states,'Changed signed initial history')
        yes=lambda k:q[k]=='true'
        states[h,degree,i]=dict(**from_table(q),x_sha256=q['x_sha256'],incoming_x_sha256=q['incoming_x_sha256'],
            point_sha256=q['source_sha256'],G3_projected_inf=float(q['G3_full_inf']),G5_projected_inf=float(q['G5_full_inf']),
            energy_force_2pct=yes('energy_force_amplitude_2pct'),mid_and_each_face_2pct=all(yes(k) for k in ('mid_and_cross_face_2pct','exterior_2pct','interior_2pct')))
    for s in request['positive_groups']:
        directory=(base/s['summary_path']).parent
        source=document(directory/'source.json',s['source_sha256'])
        batch=document(base/s['summary_path'],s['summary_sha256'])
        require(batch['contract']==source['contract'] and source['native_grid']==[48,128] and
                source['parameter_sha256']==s['physical_sha256'] and len(batch['states'])==s['expected'],
                'Different source material layout or inventory')
        for label,state in batch['states'].items():
            d=document(directory/state['result'],state['result_sha256'])
            h,deg,i=d['h_mm'],d['degree'],d['index']
            require((h,deg,i) not in states and h in bounds and d['size']=='H150' and d['scale']==1 and d['label']==label and
                d['contract']==batch['contract'] and d['field']==state['field'] and state['chain_source_qualified'] and
                d['source_stationarity_both'] and d['chain_source_qualified'] and d['G5_source_blocks']==556 and
                d['n_coeff']==2985 and d['control']['target_mm'] is not None,
                'Wrong physical control, predecessor chain or source qualification '+label)
            ob=d['quadrature']
            states[h,deg,i]=dict(**from_table(d['G5']),x_sha256=d['field']['x_sha256'],
                incoming_x_sha256=d['actual_previous_parent']['field']['x_sha256'],point_sha256=state['result_sha256'],
                G3_projected_inf=d['G3']['projected_inf'],G5_projected_inf=d['G5']['projected_inf'],
                energy_force_2pct=ob['energy_force_amplitude_2pct'],
                mid_and_each_face_2pct=ob['membrane_and_cross_surface_peak_2pct'] and all(ob['each_physical_face_2pct'].values()))
    require(len(states)==240,'Two complete measured 120-point inventories were not recovered')
    return states,anchors


def one(out,h,states,anchors,source):
    prefix=f'H150_h{round(100*h):03d}'; name=prefix+'_L2_120_positive_fixed_amplitudes'
    zero=next(v for v in anchors if v['case']==prefix+'-zero90')
    well=next(v for v in anchors if v['case']==prefix+'-well30')
    C0=float(zero['C0_mm'])
    summaries={};flat=[]
    for degree in (0,30,45,60,90):
        part=[states[h,degree,i] for i in range(24)]
        for i,row in enumerate(part):
            require(i==0 or row['incoming_x_sha256']==part[i-1]['x_sha256'],'Changed actual parent '+str((h,degree,i)))
            require(all(math.isfinite(row[k]) for k in ('U_J','Um_J','Ub_J','C_mm','S_mm','radial_force_N','mid_abs','exterior_abs','interior_abs')) and
                abs(row['U_J']-row['Um_J']-row['Ub_J'])<=1e-11 and abs(row['C_mm']-(1-i/24)*C0)<1e-7,
                'Different energy split or amplitude '+str((h,degree,i)))
            flat.append(dict(degree=degree,i=i,C_over_C0=1-i/24,previous_field_link='true' if i else 'false',**row))
        U=[v['U_J'] for v in part];g=[v['radial_force_N'] for v in part]
        high=U.index(max(U));low=U.index(min(U))
        turns=[dict(i=i,C_over_C0=1-i/24,U_J=U[i],kind='sampled_minimum' if U[i]<U[i-1] else 'sampled_maximum')
               for i in range(1,23) if (U[i]-U[i-1])*(U[i+1]-U[i])<0]
        brackets=[dict(indices=[i,i+1],C_over_C0=[1-i/24,1-(i+1)/24],signed_radial_forces_N=g[i:i+2])
                  for i in range(23) if g[i]*g[i+1]<0 and min(abs(g[i]),abs(g[i+1]))>1.e-7]
        summaries[str(degree)]=dict(represented_controls=24,highest_sample_index=high,highest_sampled_energy_J=U[high],
            maximum_sampled_increase_above_full_J=U[high]-U[0],lowest_sample_index=low,lowest_sampled_energy_J=U[low],
            internal_sampled_turns=turns,internal_resolved_reaction_sign_brackets=brackets,
            sampled_peak_minus_neighboring_sampled_minimum_J=[dict(high=t['i'],low=v['i'],difference=U[t['i']]-U[v['i']])
                for j,t in enumerate(turns) if t['kind']=='sampled_maximum' for v in turns[max(0,j-1):j+2] if v['kind']=='sampled_minimum'],
            classified_interior_saddle_barrier_J=None,terminal_connected_to_reference_zero=None)
    table=out/(name+'.csv')
    with table.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(flat[0]),lineterminator='\n')
        w.writeheader();w.writerows(flat)
    data=dict(body='H150',h_mm=h,C0_mm=C0,full_counts=120,positive_amplitude_controls=120,terminal_controls_measured=0,
        original_material_grid=[48,128],displacement_space='L2 K57 meridian, M5, F15',source_rule='G5/128',
        source_plan_sha256=source,csv_sha256=hashlib.sha256(table.read_bytes()).hexdigest(),by_angle=summaries,
        separate_reference_zero_J=float(zero['U_J']),separate_reference_zero_Um_J=float(zero['Um_J']),
        separate_reference_zero_Ub_J=float(zero['Ub_J']),separate_reference_zero_x_sha256=zero['x_sha256'],
        free_30_low_well_to_separate_signed_zero_rise_J=float(zero['U_J'])-float(well['U_J']),
        low_well_C_mm=float(well['C_mm']),low_well_x_sha256=well['x_sha256'],new_equilibria=0,new_source_integrations=0,
        accepted_character_of_interior_turns=False,adjacent_displacement_space_closed_for_full_table=False)
    (out/(name+'.json')).write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--base',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--plan-sha',required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();request=document(a.base/a.plan,a.plan_sha)
    fields,anchors=source_points(a.base,request)
    a.out.mkdir(parents=True,exist_ok=True)
    plot=a.base/'scripts'/'plot_actual_original48_positive_curve_summary_4f20805d.py'
    require(hashlib.sha256(plot.read_bytes()).hexdigest()==request['plot_sha256'],'Different physical curve plot source')
    for h in (.1,.2):
        one(a.out,h,fields,anchors,a.plan_sha)
        prefix=f'H150_h{round(100*h):03d}_L2_120_positive_fixed_amplitudes'
        table=a.out/(prefix+'.csv');summary=a.out/(prefix+'.json')
        subprocess.run([sys.executable,str(plot),'--table',str(table),'--summary',str(summary),
            '--summary-sha',hashlib.sha256(summary.read_bytes()).hexdigest(),'--out',str(a.out)],check=True)


if __name__=='__main__':
    main()
