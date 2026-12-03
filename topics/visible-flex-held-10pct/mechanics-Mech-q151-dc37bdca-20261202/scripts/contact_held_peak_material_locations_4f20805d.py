"""Locate archived global principal-strain peaks relative to the recorded pressure peaks on the same held field."""
import numpy as np

from contact_F15_30deg_fine_4f20805d import check,raw


def read_locations(shell,x,extrema,fingers,registered_x):
    check(raw(x)==registered_x and len(fingers)==2,'Wrong field or missing finger records')
    sample={}
    def midsurface(chart,side,q,u):
        key=(chart,int(side),float(q),float(u))
        if key not in sample:
            check(chart in ('cap','shoulder') and side in (-1,1),'Wrong material chart')
            f=shell.sample(chart,[q],[u],side)
            natural=f.grid.y0[0,0,0];actual=f.jets(x)[0,0,0]
            check(np.isfinite(actual).all() and np.isfinite(natural).all(),'Non-finite material point')
            sample[key]=(natural,actual)
        return sample[key]

    pads=[]
    for label,f in zip(('plus','minus'),fingers):
        record=dict(label=label,area_mm2=f['active_area_mm2'])
        if f['active_area_mm2']>0:
            material=f['peak_material']
            natural,cur=midsurface(material['chart'],material['side'],material['q'],material['u'])
            record.update(pressure_peak_material=material,reference_midsurface_body_mm=natural.tolist(),
                          current_midsurface_body_mm=cur.tolist(),current_exterior_body_mm=f['current_skin_body_mm'])
        pads.append(record)

    hits={}
    for face in ('middle','exterior','interior'):
        for suffix in ('min','max'):
            label=face+'_'+suffix
            v=extrema[label];natural,cur=midsurface(v['chart'],v['side'],v['q'],v['u_rad'])
            hits[label]=dict(v,reference_midsurface_body_mm=natural.tolist(),current_midsurface_body_mm=cur.tolist(),
                             current_midsurface_chord_to_pressure_peak_mm={
                                  p['label']:float(np.linalg.norm(cur-p['current_midsurface_body_mm']))
                                  for p in pads if p['area_mm2']>0})
    use={}
    for face in ('middle','exterior','interior'):
        labels=[face+'_min',face+'_max']
        peak=max(abs(hits[k]['strain']) for k in labels)
        use[face+'_max_abs']=[k for k in labels if abs(hits[k]['strain'])==peak]
    for suffix,f in [('min',min),('max',max)]:
        labels=['exterior_'+suffix,'interior_'+suffix]
        peak=f(hits[k]['strain'] for k in labels)
        use['surface_'+suffix]=[k for k in labels if hits[k]['strain']==peak]
    return dict(x_sha256=registered_x,K=shell.K,M=shell.M,h_mm=shell.h,
                fingers=pads,signed_principal_extrema=hits,controlling=use,
                distinct_material_position_reads=len(sample),new_field_integrals=0,new_equilibria=0,
                distance_definition='3-D chord between current midsurface points carrying the strain extremum and the maximum sampled pad penetration. Each pad area is reported separately in square millimetres.')
