"""Continue the official nonzero transport world with the original material carrier and full frozen g."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from c9e73f4a_material_companion import Companion
from c9e73f4a_transport_parent import reopen
from c9e73f4a_transport_solve import STATE,FROZEN,MATERIAL,phases,enrich_chart,checkpoint_bound
from c9e73f4a_true_core_joint import check,Shoulder,full_geometry,survey,iterate,save,emit
from c9e73f4a_core_metric_bound import certify
from c9e73f4a_hierarchical_step import Strategy,full_knot_geometry

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for f in ('source','warm','collar','anchor','state','frozen','guide','harmonic','carrier','manifest','out'):
        ap.add_argument(f,type=Path)
    ap.add_argument('--state-sha',required=True);ap.add_argument('--carrier-sha',required=True)
    ap.add_argument('--manifest-sha',required=True);ap.add_argument('--parent-peak',type=float,required=True)
    ap.add_argument('--steps',type=int,default=4);ap.add_argument('--refine',type=int,default=2)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    g,ch,c,_,rad,bound=reopen(a.source,a.warm,a.collar,a.state,a.state_sha,a.guide,a.harmonic)
    old=json.loads(check(a.anchor,STATE));raw=json.loads(check(a.state,a.state_sha));frozen=json.loads(check(a.frozen,FROZEN))
    car=check(a.carrier,a.carrier_sha);d=json.loads(car);meta=check(a.manifest,a.manifest_sha);m=json.loads(meta)
    if m!={'anchor':STATE,'guide':MATERIAL,'frozen_reference':FROZEN,'material_transport_sha256':a.carrier_sha,
           'material_transport_file':'material-transport.json','mix':1.}:raise ValueError('different parent material map')
    if (d['anchor'],d['original_guide'],d['frozen'],d['mix'])!=(STATE,MATERIAL,FROZEN,1.):
        raise ValueError('wrong material carrier anchor')
    for k in ('physical_collar','base','warm','guide','collar_native','return_native','fixed_flat_reference',
              'gate_end','meridian_scale','cap_rho','physical_arclength_radius_approximation','metric','metric_knots'):
        if raw[k]!=frozen[k]:raise ValueError('frozen reference component differs '+k)
    target=c[ch.nv+ch.nq:].copy()
    if not np.array_equal(frozen['coordinates_and_fixed_metric'][-len(target):],target):raise ValueError('changed A/R coefficients')
    if old['shape_knots']!=raw['shape_knots'] or old['patch_fourier']!=raw['patch_fourier'] or old['shape_modes']!=raw['shape_modes']:
        raise ValueError('unreproducible original carrier coordinates')
    parent=Shoulder(g.base,old['shape_modes'],np.unique(old['shape_knots']),old['shape'])
    ch.transport=Companion(parent,d['t'],d['coefficients']);ch.transport_mix=d['mix']
    (a.out/'material-transport.json').write_bytes(car);(a.out/'state-model.json').write_bytes(meta)
    # Reproduce the training survey enrichment applied to the recorded transported final state.
    if raw['coordinate_modes']>=10:
        t=ch.guide.t;ch.guide.t=np.unique(np.r_[t,t[:-1]+.5*np.diff(t)])
    m,pairs=survey(g,ch,c);shifted,_=survey(g,ch,c,True);geo=full_knot_geometry(g)
    if abs(shifted['peak']-a.parent_peak)>3e-8:raise ValueError('wrong actual antecedent metric peak')
    emit('restored_complete_nonzero_transport',state=a.state_sha,anchor=STATE,reference=FROZEN,
         carrier=a.carrier_sha,Gram=m,shifted=shifted,geometry=geo,metric_curvature=bound,coordinate_modes=raw['coordinate_modes'])
    ch.shape_strategy=Strategy()
    g,c,m,geo,pairs=iterate(g,ch,c,m,geo,pairs,rad,a.steps,a.out,MATERIAL,'wide',True)
    checkpoint_bound(ch,c,target)
    emit('actual_wide_stage',Gram=m,world=geo,phases=phases(g,ch,c,12))
    ch,c=enrich_chart(g,ch,c);ch.shape_strategy=Strategy()
    checkpoint_bound(ch,c,target)
    m,pairs=survey(g,ch,c);geo=full_knot_geometry(g)
    g,c,m,geo,pairs=iterate(g,ch,c,m,geo,pairs,rad,a.refine,a.out,MATERIAL,'wide-refined',True)
    checkpoint_bound(ch,c,target);fine,_=survey(g,ch,c,True)
    emit('fixed_metric_wide_refinement',actual=save(a.out,'wide-final',g,ch,c,MATERIAL),Gram=m,shifted=fine,
         frozen=FROZEN,carrier=a.carrier_sha,geometry=geo,phases=phases(g,ch,c,24),reference=certify(ch,c,rad))
if __name__=='__main__':main()
