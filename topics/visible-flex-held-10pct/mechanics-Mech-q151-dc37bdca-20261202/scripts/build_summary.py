#!/usr/bin/env python3
"""Build the compact q151 engineering tables from the archived run. Python standard library only."""
import argparse
import csv
import hashlib
import io
import json
import math
import os
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[1]
RUN = '46709564962'
# Actual flat17 work/mechanics/smooth_phase_n288.json, 0.25 mm smoothing, H150/h0.6.
FLAT = dict(bending_barrier_J=.16782355887243617, peak_bending_torque_Nm=.317609601877491,
            initial_stiffness_Nm_per_rad=8.104941962012883, peak_strain_percent=3.355108917269146,
            peak_vm_MPa=47.66077359904051)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return [{k: float(v) for k,v in row.items()} for row in csv.DictReader(f)]


def orientation_barrier(cases, m):
    # U(alpha;phi) = U(0;phi-alpha) for the rotational natural reference.
    # In t=m*phi, h and h**3 give exactly Fourier orders 0,1,2,3.
    ordered = sorted(cases, key=lambda r:r['orientation_deg'])
    t = [math.radians(m*r['orientation_deg']) for r in ordered]
    if len(t)!=8 or max(abs(v-2*math.pi*k/8) for k,v in enumerate(t))>1e-12:
        raise ValueError('Expected 8 equally spaced thickness orientations')
    samples = [r['phase_zero_energy_Nmm']/1000 for r in ordered]
    A=[sum(val*math.cos(k*pos) for val,pos in zip(samples,t))/4 for k in (1,2,3)]
    B=[sum(val*math.sin(k*pos) for val,pos in zip(samples,t))/4 for k in (1,2,3)]
    def value(pos):
        return sum(samples)/8+sum(a*math.cos(k*pos)+b*math.sin(k*pos) for k,(a,b) in enumerate(zip(A,B),1))
    # 4096-point search followed by a bracketed golden-section refinement.
    step=2*math.pi/4096
    values=[value(i*step) for i in range(4096)]
    def extreme(sign):
        i=min(range(4096),key=lambda j:sign*values[j])
        l,r=i*step-step,i*step+step
        for _ in range(55):
            p=r-(r-l)/1.618033988749895
            q=l+(r-l)/1.618033988749895
            if sign*value(p)<=sign*value(q): r=q
            else: l=p
        return value((l+r)/2)
    lo,hi=extreme(1),extreme(-1)
    return hi-lo


def summarize_level(folder, tag, hashes):
    manifest=read_json(folder/'run.json')
    if str(manifest['run_id'])!=RUN: raise ValueError('Unexpected run')
    def input_file(name):
        p=folder/name
        h=digest(p)
        if h!=manifest['hashes'][name]: raise ValueError(f'Input changed: {p}')
        hashes[f'{folder.name}/{name}']=h
        return p
    summary=read_json(input_file('phase_summary_'+tag+'.json'))
    models={}
    for ref in ('q151','revolution'):
        model=dict(summary['models'][ref])
        raw=read_json(input_file(f'direct_{ref}_{tag}.json'))
        curve=read_csv(input_file(f'phase_{ref}_{tag}.csv'))
        lookup={round(r['alpha_deg'],7):r for r in curve}
        points=[]
        for p in raw:
            angle=p['alpha_deg']
            fr=lookup[round(angle,7)]
            points.append(dict(angle_deg=angle, membrane_J=p['Um_Nmm']/1000,
                bending_J=p['Ub_Nmm']/1000, external_torque_Nm=fr['dU_dalpha_Nm'],
                peak_strain_percent=100*p['max_surface_strain'], peak_vm_MPa=p['max_vm_MPa'],
                bending_dft_error_J=abs(p['Ub_Nmm']/1000-fr['Ub_J'])))
        model['direct']=points
        model['peak_to_peak_energy_J']=max(q['U_J'] for q in curve)-min(q['U_J'] for q in curve)
        model['max_direct_vs_dft_bending_J']=max(q['bending_dft_error_J'] for q in points)
        model['sampled_strain_percent']=max(q['peak_strain_percent'] for q in points)
        model['sampled_vm_MPa']=max(q['peak_vm_MPa'] for q in points)
        models[ref]=model
    harmonics=read_csv(input_file(f'harmonics_q151_{tag}.csv'))
    angular=read_json(input_file('thickness_'+tag+'.json'))
    ranges=[]
    for ref in ('q151','revolution'):
        for dh in (.02,.05,.1):
            for m in (2,4,6):
                cases=[v for v in angular if v['reference']==ref and v['delta_h_mm']==dh and v['mode']==m]
                if len(cases)!=8:raise ValueError('Missing angle-thickness case')
                row=dict(reference=ref, dh_mm=dh, mode=m, n_orientations=8,
                         min_peak_torque_Nm=min(v['torque_peak_Nm'] for v in cases), max_peak_torque_Nm=max(v['torque_peak_Nm'] for v in cases))
                if ref=='q151':
                    row['min_barrier_J']=min(v['energy_max_J'] for v in cases)
                    row['max_barrier_J']=max(v['energy_max_J'] for v in cases)
                else:row['phase_energy_span_J']=orientation_barrier(cases,m)
                ranges.append(row)
    return dict(n_angle=summary['n_angle'], gauss_per_span=summary['gauss_order_native'], models=models,
                scale_mm_per_model=summary['scale_mm_per_model'], areas_mm2=summary['area_mm2'],
                sampled_metric_error=summary['max_sampled_metric_error'], harmonics=harmonics, thickness=ranges)


def build(args):
    hashes={}
    c=summarize_level(args.coarse,'n256_g2',hashes)
    f=summarize_level(args.fine,'n512_g4',hashes)
    hot=read_json(args.hotspot); mats=read_json(args.materials)
    hashes['hotspot_audit.json']=digest(args.hotspot)
    hashes['material_sources.json']=digest(args.materials)
    base=mats['baseline']; delta=base['r153_target_metric_op_bound']; e0=delta/(1-delta)
    h0=base['q151_pole_height_model_used']; mod0=base['E_MPa']; nu=base['nu']
    fine=hot['levels'][-1]; strain=fine['strain']['polished_peak']; vm=fine['vm']['polished_peak']
    q=f['models']['q151']
    # Total and bending-only torques differ by at most the maximum membrane torque.
    # The raw bending-only maximum was sampled on a 0.1-degree grid.
    tb=q['torque_peak_Nm']; eb=q['bending_max_J']
    sizes=[]
    for H in base['height_grid_mm']:
        for h in base['wall_grid_mm']:
            r=h/.6; p=r*150/H
            band=abs(1-p)*e0
            bound=e0+h*base['r152_global_curvature_per_model_bound']/((H/h0)*(1-delta))
            estimate=p*strain
            sizes.append(dict(height_mm=H,wall_mm=h,peak_strain_percent=100*estimate,
                membrane_band_percent=100*band,peak_vm_MPa=p*vm,
                vm_membrane_band_MPa=abs(1-p)*e0*mod0*max(1/(1-nu),math.sqrt(3)/(1+nu)),
                meets_one_percent_in_evaluated_field=estimate+band<=.01,
                continuous_bound_percent=100*bound,continuous_bound_certifies=bound<=.01,
                peak_bending_energy_J=r**3*eb,peak_bending_torque_estimate_Nm=r**3*tb))
    elasticity=[dict(E_MPa=e,peak_vm_MPa=vm*e/mod0,peak_strain_percent=100*strain,
                     peak_bending_energy_J=eb*e/mod0,peak_bending_torque_estimate_Nm=tb*e/mod0)
                for e in base['E_sensitivity_MPa']]
    thickness_uniform=[dict(delta_h_mm=d,bending_min_factor=(1-d/.6)**3,bending_max_factor=(1+d/.6)**3,
                            thick_side_strain_percent=100*strain*(1+d/.6)) for d in (.02,.05,.10)]
    d=(2.9798748+2.98005629)/2/h0
    sizes_convention=dict(R154_D_model_interval=[2.9798748,2.98005629],q151_pole_height_model=h0,
                          H150_D_mm=150*d,D150_H_mm=150/d,D150_h06_strain_percent=100*d*strain,
                          D150_h06_vm_MPa=d*vm,D150_h06_bending_J=eb,D150_h06_bending_torque_estimate_Nm=tb)
    coupon=mats['tensile_specimens']
    directions=[dict(direction=l,yield_0p2_offset_MPa=y,baseline_VM_over_yield=vm/y)
                for l,y in zip(coupon['orientation'],coupon['yield_0p2pct_offset_MPa'])]
    meas=dict(bending_barrier_J=eb,peak_bending_torque_Nm=tb,initial_stiffness_Nm_per_rad=q['initial_stiffness_Nm_per_rad'],
              peak_strain_percent=100*strain,peak_vm_MPa=vm)
    flat=[dict(metric=k,q151=v,flat17=FLAT[k],ratio=v/FLAT[k]) for k,v in meas.items()]
    return dict(schema='q151-engineering-compact-v2',run_id=RUN, units='J, N m, N m/rad, MPa, mm; strain percent unless a raw hotspot fraction is explicitly named',
                scope='Prescribed q151 phase path. Off-path held, release, amplitude and transverse stability have separate numerical receipts.',
                input_sha256=hashes,coarse=c,fine=f, independent_hotspot=dict(strain=fine['strain'],vm=fine['vm'],
                cap_sampled_peak_strain_percent=100*fine['cap_sampled_peak_strain'],cap_sampled_peak_vm_MPa=fine['cap_sampled_peak_vm_MPa']),
                H_h_screen=sizes, moduli=elasticity,uniform_thickness=thickness_uniform,size_conventions=sizes_convention,
                margins=dict(h_mm_one_percent=.6*.01/strain, E_MPa_weakest_mean=mod0*min(coupon['yield_0p2pct_offset_MPa'])/vm,
                    h_mm_weakest_mean=.6*min(coupon['yield_0p2pct_offset_MPa'])/vm),orientation_coupons=directions,
                material_url=coupon['url'],packing=hot['packing'],wrinkles=[dict(amplitude_mm=.1,wavelength_mm=w,flattening_strain_percent=100*2*math.pi**2*.6*.1/w**2) for w in (2,5,10,20,40)],
                flat17=flat,flat17_source='User reproduction work/mechanics/smooth_phase_n288.json; smoothing sigma 0.25mm, 288 angular points, 13 direct phases. q151 maxima independently polished.',
                torque_note='Peak bending torque estimate uses optimized total torque, absolute difference bounded by 1.51e-13 N m at the base parameters.')


def tabulate(d):
    out=io.StringIO(newline=''); writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['section','case','quantity','value','unit'])
    def put(section,case,fields,units):
        for key,unit in units.items():
            if key in fields:writer.writerow([section,case,key,fields[key],unit])
    for lev in ('coarse','fine'):
        for ref,model in d[lev]['models'].items():
            put(lev,ref,model,dict(energy_max_J='J',peak_to_peak_energy_J='J',torque_peak_Nm='N m',
               initial_stiffness_Nm_per_rad='N m/rad',sampled_strain_percent='%',sampled_vm_MPa='MPa',max_direct_vs_dft_bending_J='J'))
    for row in d['fine']['models']['q151']['direct']:
        put('phase',row['angle_deg'],row,dict(membrane_J='J',bending_J='J',external_torque_Nm='N m',peak_strain_percent='%',peak_vm_MPa='MPa'))
    for row in d['fine']['harmonics']:
        put('harmonics',int(row['mode']),row,dict(cosine_J='J',sine_J='J',torque_amplitude_Nm='N m'))
    for row in d['fine']['thickness']:
        case=f"{row['reference']}, dh={row['dh_mm']} mm, m={row['mode']}"
        put('angular_thickness',case,row,dict(min_peak_torque_Nm='N m',max_peak_torque_Nm='N m',min_barrier_J='J',max_barrier_J='J',phase_energy_span_J='J'))
    for row in d['H_h_screen']:
        put('scale',f"H={row['height_mm']} h={row['wall_mm']} mm",row,dict(peak_strain_percent='%',continuous_bound_percent='%',meets_one_percent_in_evaluated_field='boolean',continuous_bound_certifies='boolean',peak_vm_MPa='MPa',peak_bending_energy_J='J',peak_bending_torque_estimate_Nm='N m'))
    for row in d['moduli']:
        put('modulus',row['E_MPa'],row,dict(peak_vm_MPa='MPa',peak_strain_percent='%',peak_bending_energy_J='J',peak_bending_torque_estimate_Nm='N m'))
    put('size_convention','height/diameter',d['size_conventions'],dict(H150_D_mm='mm',D150_H_mm='mm',D150_h06_strain_percent='%',D150_h06_vm_MPa='MPa',D150_h06_bending_J='J',D150_h06_bending_torque_estimate_Nm='N m'))
    for k,row in d['independent_hotspot'].items():
        if isinstance(row,dict):put('refined_hotspot',k,row,dict(polished_peak='strain fraction' if k=='strain' else 'MPa',s_model='model length',alpha_deg='deg'))
    for row in d['flat17']:
        unit={'peak_strain_percent':'%','peak_vm_MPa':'MPa','peak_bending_torque_Nm':'N m','initial_stiffness_Nm_per_rad':'N m/rad','bending_barrier_J':'J'}[row['metric']]
        put('flat17',row['metric'],row,dict(q151=unit,flat17=unit,ratio='ratio'))
    return out.getvalue()


def main():
    p=argparse.ArgumentParser(description=__doc__); inputs=ROOT/'results'/'runs'/RUN
    p.add_argument('--coarse',type=Path,default=inputs/'phase-coarse')
    p.add_argument('--fine',type=Path,default=inputs/'phase-fine')
    p.add_argument('--hotspot',type=Path,default=ROOT/'results'/'hotspot_audit.json')
    p.add_argument('--materials',type=Path,default=ROOT/'parameters'/'material_sources.json')
    p.add_argument('--out',type=Path,default=ROOT/'results');a=p.parse_args()
    summary=build(a); outputs={'engineering_summary.json':json.dumps(summary,indent=2,ensure_ascii=False,allow_nan=False)+'\n','engineering_tables.csv':tabulate(summary)}
    a.out.mkdir(parents=True,exist_ok=True); pending={}
    try:
        for name,content in outputs.items():
            with tempfile.NamedTemporaryFile(mode='w',dir=a.out,delete=False,encoding='utf-8',newline='') as f:
                pending[name]=Path(f.name); f.write(content)
        for name,src in pending.items():
            os.chmod(src,0o644);src.replace(a.out/name)
    finally:
        for f in pending.values():f.unlink(missing_ok=True)
    assert sum(r['meets_one_percent_in_evaluated_field'] for r in summary['H_h_screen'])==11
    assert sum(r['continuous_bound_certifies'] for r in summary['H_h_screen'])==4
    assert abs(summary['fine']['models']['q151']['torque_peak_Nm']-.16757516)<1e-7
    for name in outputs:print(name,digest(a.out/name))


if __name__=='__main__':
    main()
