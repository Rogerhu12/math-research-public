"""Price the signed curvature mass and the complete curvature range of the frozen two-section metric."""
from pathlib import Path
from fractions import Fraction as F
import json
import subprocess
import numpy as np
import physical_product_coframe_update as law
from actual_product_metric_receipt import RUN,HASH

OUT='integrated_gauss_connection_and_complete_curvature_cap_of_the_exact_two_section_torus_metric.json'
def piece(s,a,b):
    if s.count(a)!=1 or s.count(b)!=1:raise ValueError('pinned cardinal interface changed')
    return s[s.index(a):s.index(b)]
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    d=json.loads((p/law.OUT).read_text());raw=json.loads((p/law.parent.OUT).read_text())
    if not d['finished'] or d['parent']!=law.RUN or d['parent_sha256']!=law.HASH or not raw['entire_tube']:raise ValueError('unidentified fixed reference')
    w=d['weight_eighths'];c=d['scalar_numerator'];nx,ny=law.SH;r=F(*map(int,Path('upper-selected-required-radius.txt').read_text().split()))
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:
        K=z['controls'][[0,-1]]
        if int(z['spatial_denominator'])!=law.DEN or int(z['source'])!=law.parent.RUN:raise ValueError('incorrect endpoint controls')
    points=law.grid((nx,ny),.5);B=law.Basis(points,nx,ny,2);g,k=law.metric(B.jets(K[0]/law.DEN),B.jets(K[1]/law.DEN),w/8)
    domain=np.fromfile('new-static-positive-region.i8',dtype=np.int8);samples=float(Path('new-static-area-heuristic.txt').read_text());assert domain.shape==(nx*ny,) and set(domain).issubset({0,1})
    source=Path('original_registered_tensor.cpp').read_text();card=Path('certified_cardinal_power_and_affine_law.hpp').read_text()
    prefix=source[:source.index('V3 eval_cell(')]+piece(card,'struct PowerNet {','V3 eval_cell(')+piece(source,'I ip(const V3&','struct BadDirection{')+piece(source,'void read_values(','void prepare_slopes(')
    pin='I control(const Grid&g,int k,int i,int j,int c,int dx,int dy){'
    if prefix.count(pin)!=1:raise ValueError('unknown exact second derivative')
    prefix=prefix.replace(pin,pin+'''
    if(dx+dy==2){
        I a=ctrl(g,k,i,j,c);
        if(dx==2)return I(g.nx)*I(g.nx)*(a-2*I(ctrl(g,k,i-1,j,c))+I(ctrl(g,k,i-2,j,c)));
        if(dy==2)return I(g.ny)*I(g.ny)*(a-2*I(ctrl(g,k,i,j-1,c))+I(ctrl(g,k,i,j-2,c)));
        return I(g.nx)*I(g.ny)*(a-I(ctrl(g,k,i-1,j,c))-I(ctrl(g,k,i,j-1,c))+I(ctrl(g,k,i-1,j-1,c)));
    }''')
    Path('product_curvature_prefix.hpp').write_text(prefix);(K.astype('<f8')/law.DEN).tofile('reference-pair.f64')
    Path('reference-curvature.meta').write_text(f'{nx} {ny} {w} {c} {r.numerator} {r.denominator}\n'+' '.join(map(str,domain.tolist()))+'\n')
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','frozen_product_curvature.cpp','-o','frozen_product_curvature'],check=True)
    subprocess.run(['./frozen_product_curvature'],check=True)
    data=(o/'directed-signed-curvature-mass-and-pointwise-cap.txt').read_text().split()
    edge,lo,hi,n,passed,left,mx=int(data[0]),float(data[1]),float(data[2]),int(data[3]),int(data[4]),int(data[5]),float(data[6])
    from flint import arb,ctx
    ctx.prec=150
    D=dict(finished=True,parent=RUN,zip=HASH,weight_eighths=w,scale_numerator=c,area_quadrature=float(samples),pixel_count=int(domain.sum()),boundary_edges=edge,signed_integral_interval=[lo,hi],positive_mass_exceeds_four_pi=bool(arb(lo)>4*arb.pi()),pointwise_visits=n,passed=passed,remaining=left,complete_curvature_cap=left==0,normalized_max_on_certified_pieces=mx)
    (o/OUT).write_text(json.dumps(D));print('fixed product surface intrinsic Gaussian curvature mass and pointwise cap',D,flush=True)

if __name__=='__main__':main()
