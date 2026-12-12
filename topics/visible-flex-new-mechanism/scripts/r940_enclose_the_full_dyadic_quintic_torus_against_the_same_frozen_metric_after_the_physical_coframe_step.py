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
    orig=Path('original_registered_tensor.cpp').read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    Path('joined_cardinal_prefix.hpp').write_text(orig[:orig.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(orig,'I ip(const V3&','struct BadDirection{')+piece(orig,'void read_values(','void prepare_slopes('))
    cpp=Path('joined_metric.cpp').read_text()
    start=cpp.index('bool pass(');mid=cpp.index('void remaining(')
    cpp=cpp[:start]+Path('frozen_product_tile.hpp').read_text()+cpp[mid:]
    start=cpp.index('    ifstream meta(');mid=cpp.index('    rest.open(')
    cpp=cpp[:start]+r'''
    ifstream meta("product.meta");int nt,nx,ny;
    if(!(meta>>nt>>nx>>ny>>tolerance>>weight1>>factor)||nt!=436||nx!=97||ny!=101||!(0<tolerance&&tolerance<1&&0<=weight1&&weight1<=1&&factor>0))return 4;
    physical={5,nx,ny,3,nt,{}};ifstream raw("product-world.f64",ios::binary);
    read_values(raw,physical.c,size_t(nt)*nx*ny*3);
    for(int a=0;a<2;a++){
        Grid g{5,nx,ny,3,1,{}};read_values(raw,g.c,size_t(nx)*ny*3);shears.push_back(std::move(g));
    }
    if(raw.peek()!=ifstream::traits_type::eof())return 6;
    for(int a=0;a<2;a++){
        Grid d=physical;
        for(size_t i=0;i<d.c.size();i++){
            // All fields are signed integer multiples of 2^-28, widths <2^33 integer ulps.
            d.c[i]=physical.c[i]-shears[a].c[i%(size_t(nx)*ny*3)];
        }
        shears.push_back(std::move(d));
    }
''' + cpp[mid:]
    Path('frozen_product_metric.cpp').write_text(cpp)
    Path('product.meta').write_text(f'{len(Y)} {Y.shape[1]} {Y.shape[2]} {float(eps)} {float(w)} {float(c)}\n')
    raw=Path('product-world.f64')
    with raw.open('wb') as f:
        for grid in list(Y)+list(reference):(grid.astype('<f8')/law.DEN).tofile(f)
    D=dict(finished=False,source=RUN,zip=HASH,body=pick,reference_weight=[w.numerator,w.denominator],reference_scale=[c.numerator,c.denominator],
           proposed=[eps.numerator,eps.denominator],numerical=price)
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    try:
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','frozen_product_metric.cpp','-o','frozen_product_metric'],check=True)
        subprocess.run(['./frozen_product_metric',str(int(os.environ['BOUR_SCIENCE_START'])+300*60)],check=True)
    finally:raw.unlink(missing_ok=True)
    rows=np.loadtxt(o/'continuous-joined-material-tile-counts.txt',dtype=np.int64,ndmin=2)
    if set(map(tuple,rows[:,:2]))!={(i,j) for i in range(Y.shape[1]) for j in range(Y.shape[2])} or len(rows)!=Y.shape[1]*Y.shape[2] or (rows[:,2:]<0).any():raise ValueError('incomplete material cover')
    visits,leaves,left=map(int,rows[:,2:].sum(axis=0));D.update(finished=True,complete=left==0,visits=visits,leaves=leaves,left=left);save()
    print('full material and time product-metric comparison',pick,str(eps),visits,leaves,left,flush=True)

if __name__=='__main__':main()
