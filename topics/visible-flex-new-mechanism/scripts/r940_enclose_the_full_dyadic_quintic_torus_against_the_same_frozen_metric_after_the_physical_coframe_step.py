"""Use directed, correlated cardinal jets for the entire new movie against its frozen product metric."""
from fractions import Fraction as F
from pathlib import Path
import json
import os
import subprocess
import numpy as np
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN,HASH

OUT='universal_two_sided_tensor_window_on_the_physical_product_metric_quintic_torus.json'
def piece(s,a,b):
    if s.count(a)!=1 or s.count(b)!=1:raise ValueError((a,b))
    return s[s.index(a):s.index(b)]

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    src=json.loads((p/law.OUT).read_text())
    if not src['finished'] or src['parent']!=law.RUN or src['parent_sha256']!=law.HASH:raise ValueError('new physical coframe/metric choice unavailable')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:
        K=z['controls'].copy();clock=z['clock'].copy()
        if int(z['spatial_denominator'])!=law.DEN or int(z['clock_denominator'])!=law.parent.TD:raise ValueError('wrong physical spline coordinates')
    pick=src['selected'];w=F(src['weight_eighths'],8);c=F(src['scalar_numerator'],src['scalar_denominator']);reference=K[[0,-1]].copy()
    if pick is None:Y=K;price=src['independent_parent']
    else:
        rec=src['proposals'][pick];price=rec['actual']
        if len(rec['cover']['certified_slabs'])!=len(K)-1 or rec['cover']['remaining_box_counts']!=[0,0]:raise ValueError('incomplete new geometry')
        with np.load(p/law.PAR,allow_pickle=False) as z:
            Y=z['controls'].copy()
            if int(z['parent'])!=law.RUN or str(z['artifact_sha256'])!=law.HASH or not np.array_equal(z['clock'],clock) or not np.array_equal(z['reference_controls'],reference) or F(int(z['reference_weight_eighths']),8)!=w or F(int(z['reference_scalar_numerator']),int(z['reference_scalar_denominator']))!=c:raise ValueError('different physical or reference controls')
    if len(Y)!=len(clock) or np.any(np.diff(clock)<=0) or clock[0]!=0 or clock[-1]!=law.parent.TD or Y.shape!=K.shape:raise ValueError('uncovered physical clock')
    print('attained two-section target, complete working grid and actual physical proposals',src['reference_sections'],float(w),float(c),src['independent_phases'],src['independent_sites'],price,[(i,z['bank'],z['amplitude'],z['coarse']['peak'],z.get('actual',{}).get('peak'),z.get('endpoint',{}).get('valid'),z.get('cover',{}).get('remaining_box_counts')) for i,z in enumerate(src['proposals'])],flush=True)
    # Dyadic tolerance is selected once, before the directed proof.
    eps=F(int(np.ceil(32*(price['peak']+.045))),32)
    if not 0<eps<1:raise ValueError('numerical tensor already outside required positive two-sided window')
    D=dict(finished=False,source=RUN,zip=HASH,body=pick,reference_weight=[w.numerator,w.denominator],reference_scale=[c.numerator,c.denominator],
           proposed=[eps.numerator,eps.denominator],numerical=price)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    from exact_product_metric_window import complete_window
    visits,leaves,left=complete_window(Y,reference,w,c,eps);D.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left);save()
    print('full material and time product-metric comparison',pick,str(eps),visits,leaves,left,flush=True)

if __name__=='__main__':main()
