"""Change the scale of the actual harmonic-improving physical torus on its own overloaded intervals."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
import certified_interval_scales as repair
import joint_harmonic_area_rows as wave

RUN=48930546980
HASH='3fcb818dd12453ed330ba96af5f9e154bdb83196a34f24367a94fdf211d6de7a'
BASE=48926527880
REPORT='full_registered_tangent_and_harmonic_area_field_on_the_attained_quintic_torus.json'
NET='retained_world_lowering_both_the_harmonic_wave_and_own_metric_peak.npz'
GEO='continuous_focal_and_double_normal_check_on_the_selected_endpoint_released_world.json'
OUT='certified_temporal_scale_changes_of_the_harmonic_improving_world_with_its_normalized_harmonic_measure.json'
PAR='retained_scale_on_each_certified_time_interval_of_the_actual_harmonic_improving_world.npz'


def read(p):
    link=json.loads((p/'bound_complete_physical_parent.json').read_text())
    d=json.loads((p/REPORT).read_text());z=json.loads((p/GEO).read_text());i=12
    if (link['run'],link['sha256'])!=(RUN,HASH) or d['source']!=BASE or d['selected_joint']!=i or i not in d['evaluated']:
        raise ValueError('wrong physical harmonic return')
    if (z['source'],z['zip'],z['strict_failures'])!=(RUN,HASH,2) or not z['finished'] or z['selected']!=['selected_joint',i]:
        raise ValueError('wrong moving focal proof')
    with np.load(p/NET,allow_pickle=False) as bank:
        if int(bank['choice'])!=i or int(bank['source'])!=BASE or str(bank['ref'])!=d['reference']:
            raise ValueError('wrong harmonic-improving physical coefficients')
        K=bank['controls'].copy();tk=bank['times'].copy();den=int(bank['denominator'])
    if den<=0 or den&(den-1) or np.max(np.abs(K))>=2**53:raise ValueError('inexact dyadic controls')
    entry=d['trials'][i];ep=entry['endpoint'];cap=Fraction(*ep['D_rational']);low=Fraction(*ep['D_lower_rational'])
    if not ep['valid'] or Fraction(*z['radius_upper'])*10!=cap or Fraction(*z['radius_necessary'])*10!=low:
        raise ValueError('different initial normalization')
    g=d['reconstructed_end_witnesses']
    if sorted(int(v['sign']) for v in g)!=[-1,1]:raise ValueError('missing signed landmark sets')
    return K,tk,den,ep,z,cap,low,repair.parent.clock.Clock([],[]),np.array([0.,1.]),g


def main():
    repair.load=read;repair.RUN=RUN;repair.HASH=HASH;repair.CHART=0;repair.OUT=OUT;repair.PAR=PAR
    repair.main()
    p=Path('previous');o=Path('world');d=json.loads((o/OUT).read_text());original=json.loads((p/REPORT).read_text())
    if not d.get('continuous'):return
    K,tk,den,*_=read(p);shape=(35,39)
    points=repair.parent.core.parent.points(shape,.381);B=repair.parent.core.parent.geom.Basis(points,*repair.parent.core.SH,1)
    modes=np.asarray(original['selected_modes']);scale=repair.UNIT
    law={j:[] for j in range(len(tk)-1)}
    for j,n,dn,m,dm,a,b in d['law']:law[j].append([n/dn,m/dm,a,b])
    chosen=sorted(range(len(tk)-1),key=lambda j:-max(max(a,b) for _,_,a,b in law[j]))[:5]
    audit=[]
    for j in sorted({0,len(tk)-2,*chosen}):
        h=.375;u=repair.gain_on(law[j],h)
        c=((1-h)*K[j]+h*K[j+1])/den
        T=B.jets(c)[:,1:3].reshape(*shape,2,3);unscaled=wave.Section(T,points,modes);scaled=wave.Section(u*T,points,modes)
        audit.append([j,h,u,float(np.max(abs(unscaled.wave-scaled.wave))),float(np.max(abs(unscaled.h.H-scaled.h.H)))])
    d.update(harmonic_wave_price_exactly_preserved_as_a_spatially_constant_scale=original['trials'][12]['wave_peak'],
             numerical_audit_of_the_normalized_waves_and_period_matrix=audit)
    (o/OUT).write_text(json.dumps(d))
    print('unchanged normalized harmonic area waves and marked periods',d['harmonic_wave_price_exactly_preserved_as_a_spatially_constant_scale'],audit,flush=True)


if __name__=='__main__':main()
