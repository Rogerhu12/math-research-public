"""Certify a strict diameter-based reach margin and rule out area-carrying active metric plateaus on the 435-slab torus."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,subprocess
import numpy as np
import physical_product_coframe_update as law
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from attained_strict_product_window import RECEIPT,PROOF_RUN,PROOF_HASH
OUT='strict_actual_rolling_margin_and_material_nullity_of_the_active_435_slab_fixed_tensor_peak.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    prior=json.loads((p/RECEIPT).read_text());parent=json.loads((p/REPORT).read_text());j=prior['choice'];r=parent['trials'][j]
    if not prior['complete'] or prior['left'] or prior['proposed']!=[7,16] or prior['source']!=RUN or prior['zip']!=HASH or j!=parent['selected'] or j!=3:raise ValueError('different actually certified tensor')
    if set(r['tube']['certified_slabs'])!=set(range(435)) or r['tube']['remaining_box_counts']!=[0,0] or not r['endpoint']['valid']:raise ValueError('different actually certified tube')
    cap=F(*r['endpoint']['D_rational']);cut=F(741,2000)
    lo,hi=[F(*map(int,q['rayleigh'])) for q in prior['new_points']]
    if max(1-lo,hi-1)<=cut or cap!=F(258686377,10**8):raise ValueError('no strict attained comparison')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];r0=z['reference_controls'];weight=F(int(z['weight_eighths']),8);scale=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if weight!=F(1,2) or scale!=F(1153413,1048576) or not np.array_equal(r0,ref) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=j or int(z['spatial_denominator'])!=2**28 or K.shape!=(436,97,101,3):raise ValueError('unsupported coframe or physical law')
        if hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(z['net_sha256'].item()):raise ValueError('actual physical controls changed')
    D=2**50;upper=F((cap*cap*D).__floor__(),D)
    margin=(cap*cap-upper)/(20*cap)
    if not 4<cap*cap<8 or not margin>0:raise ArithmeticError('initial binary diameter margin disappeared')
    for a in (K,ref):
        if a.dtype.kind not in 'iu' or a.max()>=2**31 or a.min()<-(2**31):raise ValueError('original integer net exceeds exact input contract')
    with open('null-peak-worlds.i32','wb') as f:ref.astype('<i4').tofile(f);K.astype('<i4').tofile(f)
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','actual_null_peak_cells.cpp','-o','actual_null_peak_cells'],check=True)
    # Check signed products, carries, comparisons and exact cancellation against independent Python integers.
    rng=np.random.default_rng(83671);tests=[tuple(map(int,x)) for x in rng.integers(-(1<<58),1<<58,size=(128,4))]
    tests.extend([(0,0,0,0),(1,-1,1,-1),(2**58,-2**58,2**58,2**58),(2**58-1,2**58-1,2**58-1,2**58-1)])
    lines=''.join(' '.join(map(str,x))+'\n' for x in tests)
    returned=subprocess.run(['./actual_null_peak_cells','--verify-arithmetic'],input=lines,text=True,capture_output=True,check=True).stdout.splitlines()
    if len(returned)!=len(tests):raise ArithmeticError('missing exact-integer tests')
    for (a,b,c,d),line in zip(tests,returned):
        m=a*b-c*d;n=a*c+b*d;v,l,g=line.split()
        if (int(v,16),int(l),int(g))!=((m*m-n*n)*(m*n),int(m>n),int(n>m)):raise ArithmeticError('signed integer arithmetic differs from Python')
    subprocess.run(['./actual_null_peak_cells'],check=True)
    a=np.loadtxt(o/'strict-interior-material-spectral-points-by-original-time-interval.txt',dtype=np.int64,ndmin=2)
    if a.shape!=(435,5) or list(a[:,0])!=list(range(435)) or np.min(a[:,1:])<0 or np.max(a[:,1])>97*101:raise ValueError('incomplete per-interval interior point ledger')
    c,l,rem=map(int,a[:,1:4].sum(axis=0));q=dict(finished=True,certified_object_run=RUN,source_archive=HASH,proved_strict_window=PROOF_RUN,window_archive=PROOF_HASH,material_cells_times=97*101*435,whole_intervals_by_one_corner=c,extra_subintervals=l,remaining=rem,maximum_time_bisection_depth=int(a[:,4].max()),cutoff=[741,2000],peak_witnesses=prior['new_points'],area_zero_at_every_extremal_time=rem==0,strict_rolling_slack_greater_than=[str(margin.numerator),str(margin.denominator)])
    (o/OUT).write_text(json.dumps(q));print('true complete material area of the active fixed tensor peak',c,l,rem,q['maximum_time_bisection_depth'],q['area_zero_at_every_extremal_time'],flush=True)
    print('strict geometric margin over the actual initial diameter requirement',float(margin),flush=True)
if __name__=='__main__':main()
