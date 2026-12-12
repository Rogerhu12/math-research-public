"""Check exact nonconstancy of the held log factor on every open spatial cell and identify the actual initial surface."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
import numpy as np
import physical_product_coframe_update as law
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from actual_peak_world_identity import REPORT as OLD_REPORT,PARAMETERS as OLD_PARAMETERS
from attained_conformal_window import PARENT,ARCHIVE,PARTIAL
OUT='exact_nonconstant_log_cells_and_strict_geometric_margin_of_the_selected_conformal_torus.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    res=json.loads((p/REPORT).read_text());j=res['selected'];item=res['trials'][j];proof=json.loads((p/PARTIAL).read_text())
    if not res['finished'] or not item['ep']['valid'] or set(item['tube']['certified_slabs'])!=set(range(435)) or item['tube']['remaining_box_counts']!=[0,0] or proof['source']!=RUN or proof['zip']!=HASH or proof['selected']!=j or not proof['finished'] or proof['curvature_remaining']!=0:raise ValueError('inconsistent crossover world, reference or curvature')
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        Y=z['controls'];f=z['log_metric'];den=int(z['spatial_denominator']);hd=int(z['log_metric_denominator']);clock=z['clock']
        if int(z['choice'])!=j or f.shape!=(9,11) or hd<=0 or not np.array_equal(f.ravel(),item['f']) or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('unmatched physical or log coefficients')
    old=json.loads((p/OLD_REPORT).read_text());k=old['selected']
    if k!=3 or old['trials'][k]['tube']['remaining_box_counts']!=[0,0]:raise ValueError('different former strictly rolling world')
    with np.load(p/OLD_PARAMETERS,allow_pickle=False) as z:
        oldden=int(z['spatial_denominator']);start=z['controls'][0];reference=z['reference_controls']
        if int(z['choice'])!=k or not np.array_equal(z['clock'],clock) or den%oldden:raise ValueError('different unit and time')
    same=np.array_equal(Y[0],(den//oldden)*start.astype(np.int64));cap=F(*item['ep']['D_rational'])
    if same:
        if F(*old['trials'][k]['endpoint']['D_rational'])!=cap:raise ValueError('different initial diameter cap')
        hi=cap
    else:
        cert=law.parent.certified;cert.DEN=den;cert.prepare();hi=cert.diameter(Y[0])
    if not 4<hi*hi<8 or hi>cap:raise ValueError('diameter comparison needs a different binary exponent or rolling radius')
    unit=2**50;U=F((hi*hi*unit).__floor__(),unit)
    margin=(cap*cap-U)/(20*cap)
    if margin<=0:raise ValueError('no strict diameter-normalized tube margin')
    nx,ny=f.shape;mk=law.parent.certified.marks;ext=[];constant=[]
    # All 36 interpolation sites are strictly inside each cell. Six distinct sites per axis determine its bidegree-five polynomial.
    ax=[[[*mk.cardinal(F(7*i+a,7*nx),nx)] for a in range(1,7)] for i in range(nx)]
    ay=[[[*mk.cardinal(F(7*j+b,7*ny),ny)] for b in range(1,7)] for j in range(ny)]
    for i in range(nx):
        for j in range(ny):
            samples=[sum(v*w*int(f[l,m]) for l,v in wx for m,w in wy)/hd for wx in ax[i] for wy in ay[j]]
            lo=min(samples);hi=max(samples);sep=hi-lo
            if sep==0:constant.append([i,j])
            else:ext.append([i,j,samples.index(lo),samples.index(hi),str(sep.numerator),str(sep.denominator)])
    m=min((F(int(e[-2]),int(e[-1])) for e in ext),default=F(0))
    out=dict(finished=True,world=RUN,archive=HASH,source_proof=PARENT,proof_archive=ARCHIVE,actual_initial_matches_stress_half_step=same,nonconstant=len(ext),constant=constant,all_positive_levels_null=not constant,
             checks=ext,smallest_certified_oscillation=[str(m.numerator),str(m.denominator)],strict_reach_excess=[str(margin.numerator),str(margin.denominator)],directed_errors=[v[0] for v in proof['changed_directed_points']])
    (o/OUT).write_text(json.dumps(out));print('actual nonconstant quintic cells and exact all-time level-set criterion',len(ext),constant,float(m),same,float(margin),out['directed_errors'],flush=True)
if __name__=='__main__':main()
