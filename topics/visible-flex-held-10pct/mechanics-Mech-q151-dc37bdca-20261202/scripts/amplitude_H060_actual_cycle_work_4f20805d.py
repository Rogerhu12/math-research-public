"""Tabulate the actual outgoing and returning H060 L2 samples and the five-degree work balance."""
import csv
import json
import math
from pathlib import Path

import amplitude_H060_three_phase_shape_meetings_4f20805d as common

radial=common.radial
require=common.require
KEYS=('C_mm','S_mm','total_J','membrane_J','bending_J','torque_Nm','quadrature_mid_abs',
      'quadrature_exterior_abs','quadrature_interior_abs')


def emit(a,p,earlier,outward,currents,meeting,complete):
    if not complete:
        return
    source=p['return_parent']
    run,att,case,_,_=source['producer'].split('/')
    upstream=a.base/'results'/'runs'/run/f'extension-{att}-{case}'/'output'
    curve={}
    def put(direction,degree,field,values):
        key=(direction,degree)
        require(key not in curve and all(math.isfinite(values[k]) for k in KEYS),'Different or nonfinite angular sample')
        curve[key]=dict(direction=direction,degree=degree,x_sha256=field['x_sha256'],**{k:values[k] for k in KEYS},
            maximum_surface_abs=max(values['quadrature_exterior_abs'],values['quadrature_interior_abs']))
    for degree,r in outward.items():
        put('outgoing',degree,r['field'],r['G5'])
    data=p['outward_180']
    doc=common.active.geo.load_signed(a.base,data['path'],data['sha256'])
    require(doc['L2_source_qualified'] and doc['field']==p['signed_180'] and doc['degree']==180,'Different turn-around state')
    for d in ('outgoing','returning'):
        put(d,180,doc['field'],doc['G5'])
    for r in earlier['states']:
        path=upstream/r['point']
        require(radial.sha(path)==r['sha256'],'Changed real return table')
        o=json.loads(path.read_bytes())
        require(o['source_qualified'] and o['degree']==r['degree'] and o['field']==r['field'],'Different real return table')
        put('returning',o['degree'],o['field'],o['G5'])
        if o['degree']>135:
            put('outgoing',o['degree'],o['outward_field'],{k:o['same_control_outward_differences'][k]['outward'] for k in KEYS})
    for r in currents:
        path=a.out/r['source_result']
        require(radial.sha(path)==r['sha256'],'Different current return sample')
        o=json.loads(path.read_bytes())
        put('returning',r['degree'],o['field'],o['G5'])
    joined=bool(meeting['all_three_sampled_meetings'])
    arrays={direction:[curve[direction,i] for i in angles] for direction,angles in
            [('outgoing',range(0,181,5)),('returning',range(180,-1,-5))]}
    parts={'returning':arrays['returning']}
    alternative=None
    if joined:
        parts['outgoing']=arrays['outgoing']
    else:
        witness=meeting['actual_source_points']['30']
        v=witness['available_source_values']['G5']
        alternative=dict(direction='outgoing_from_independent_well',degree=30,
           x_sha256=witness['independent_low_field']['x_sha256'],**{k:v[k]['from_low_well'] for k in v})
        alternative['maximum_surface_abs']=max(alternative['quadrature_exterior_abs'],alternative['quadrature_interior_abs'])
        parts['outgoing_from_A_to_30']=[r for r in arrays['outgoing'] if r['degree']<=30]
        parts['outgoing_from_low_30_to_180']=[alternative]+[r for r in arrays['outgoing'] if r['degree']>30]
    summary={}
    for name,rows in parts.items():
        work=math.fsum(.5*(l['torque_Nm']+h['torque_Nm'])*math.radians(h['degree']-l['degree']) for l,h in zip(rows,rows[1:]))
        du=rows[-1]['total_J']-rows[0]['total_J']
        summary[name]=dict(trapezoidal_work_J=work,last_minus_first_potential_J=du,
                           work_minus_potential_J=work-du)
    path=a.out/'actual_phase_cycle_5deg.csv'
    with path.open('w',newline='') as dest:
        writer=csv.DictWriter(dest,fieldnames=list(arrays['outgoing'][0]))
        writer.writeheader()
        for vals in arrays.values():
            writer.writerows(vals)
    w=summary['outgoing']['trapezoidal_work_J']+summary['returning']['trapezoidal_work_J'] if joined else None
    dr=arrays['returning'][-1]['total_J']-arrays['outgoing'][0]['total_J']
    comparison={k:max(abs(curve['outgoing',i][k]-curve['returning',i][k]) for i in range(0,181,5)) for k in KEYS}
    radial.save(a.out/'cycle_5deg_work.json',dict(G5_table_sha256=radial.sha(path),unique_angles_per_direction=37,
        signed_trapezoid_in_radians_by_direction=summary,complete_cycle_work_J=w,final_minus_initial_potential_J=dr,
        complete_sampled_work_path=joined,additional_outgoing_30_if_unjoined=alternative,
        full_cycle_work_minus_final_minus_initial_J=w-dr if joined else None,maximum_same_angle_absolute_differences=comparison,
        measured_three_outgoing_meetings=meeting['all_three_sampled_meetings'],
        all_deformed_stabilities_or_azimuth_step_convergence_verified=False))
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig,axes=plt.subplots(2,2,figsize=(9,6.4),layout='constrained',sharex=True)
        for key,ax,ylabel in zip(('C_mm','torque_Nm','total_J','maximum_surface_abs'),axes.ravel(),
                ('Lobe amplitude C (mm)','Torque (N m)','Potential energy (J)','Maximum surface strain')):
            for name,vals in parts.items():
                style='--' if name=='returning' else '-'
                ax.plot([r['degree'] for r in vals],[r[key] for r in vals],style,label=name.replace('_',' '))
            ax.set_ylabel(ylabel);ax.grid(alpha=.25);ax.set_xticks((0,45,90,135,180))
        for ax in axes[-1]:
            ax.set_xlabel('Azimuth (degrees)')
        axes[0,0].legend()
        fig.suptitle('H150, h = 0.6 mm, L2 / M5, G5')
        image=a.out/'actual_H060_L2_5deg_phase_cycle.png'
        fig.savefig(image,dpi=150)
        plt.close(fig)
        radial.save(a.out/'cycle_figure.json',dict(rendered=True,file=image.name,sha256=radial.sha(image)))
    except Exception as exc:
        radial.save(a.out/'cycle_figure.json',dict(rendered=False,exception=type(exc).__name__,reason=str(exc)))
