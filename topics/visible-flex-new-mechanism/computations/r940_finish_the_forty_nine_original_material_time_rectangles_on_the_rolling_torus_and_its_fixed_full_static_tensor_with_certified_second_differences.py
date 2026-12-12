"""Enclose exactly the chosen full static tensor and the physical matrix field; compare the predecessor on the same tensor."""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from collections import Counter
import shutil
import json,subprocess
import numpy as np
from scipy.optimize import minimize
import physical_product_coframe_update as law
import joint_spatial_and_material_tensor as fit
import true_full_tensor_curvature as curvature
from full_static_tensor_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from completed_full_material_tensor_fit import PARENT,ARCHIVE,PRICE,TENSOR
from returned_whole_full_tensor_ellipsoids import PARTIAL,COVERRUN,COVERHASH
OUT='resolved_material_rectangles_of_the_spatially_deformed_torus_on_the_complete_static_three_component_tensor.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);hist=json.loads((p/PRICE).read_text());j=hist['selected']
    if not hist['finished'] or j is None:raise ValueError('no actual tensor-and-ellipsoid chosen')
    par=json.loads((p/REPORT).read_text());pj=par['selected'];cap=F(*par['trials'][pj]['endpoint']['D_rational'])
    r=hist['trials'][j]
    if not r['physical_change'] or not r['endpoint']['valid']:raise ValueError('actual endpoint and three-dimensional changes required')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if int(z['choice'])!=pj or not np.array_equal(z['reference_controls'],ref) or not np.array_equal(z['clock'],clock):raise ValueError('underlying physical net or metric changed')
    with np.load(p/TENSOR,allow_pickle=False) as z:
        P=z['matrices'];P0=z['original_matrices'];h=z['metric_integer'];hd=int(z['metric_denominator']);unit=int(z['matrix_denominator']);beta=int(z['initial_scalar']);u=z['coordinate_units']
        if int(z['choice'])!=j or int(z['source'])!=hist['original_terminal_run'] or not np.array_equal(clock,z['clock']) or not np.array_equal(h,r['tensor_integer']) or P.shape!=(1741,6) or np.array_equal(P,P0) or unit!=fit.U or hd!=fit.UNIT or h.shape!=(1+3*fit.C,) or not np.allclose(np.log2(u),np.rint(np.log2(u)),rtol=0,atol=0):raise ValueError('changed static or physical parameters')
    prior=json.loads((p/PARTIAL).read_text())
    if not prior['finished'] or prior['source']!=PARENT or prior['archive']!=ARCHIVE or prior['choice']!=j or (prior['visits'],prior['leaves'],prior['remaining'])!=(378186340,189186217,49) or prior['curvature']['remaining'] or prior['frozen_tolerance']!=[93,256] or prior['endpoint']!=r['endpoint']:raise ValueError('the actual static-tensor cover or endpoints changed')
    eps=F(*prior['frozen_tolerance'])
    coef=h[1:].reshape(3,*fit.SH).transpose(1,2,0).ravel()
    Path('full-static-metric.meta').write_text(' '.join(map(str,[*fit.SH,hd,int(h[0]),*np.rint(np.log2(u)).astype(int)]))+'\n'+' '.join(str(int(x)) for x in coef)+'\n')
    ledger=np.loadtxt(p/'original-three-component-ledger.txt',dtype=np.int64,ndmin=2);lines=(p/'original-three-component-boxes.txt').read_text().splitlines();nt=Counter(tuple(map(int,s.split()[:2])) for s in lines)
    if len(lines)!=49 or len(set(lines))!=49 or ledger.shape!=(9797,5) or set(map(tuple,ledger[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(prior['visits'],prior['leaves'],49) or any(nt[int(i),int(j)]!=n for i,j,_,_,n in ledger):raise ValueError('missing original material address')
    shutil.copyfile(p/'original-three-component-boxes.txt','revisit-scale-cells.txt')
    source=Path('joined_metric.cpp');whole=source.read_text()
    q=whole.replace('c.visits>=350000','c.visits>=800000').replace('if(t.level>=42)','if(t.level>=48)')
    start=q.index('    ofstream log("world/continuous-joined-material-tile-counts.txt")');end=q.index('    Count total;',start)
    q=q[:start]+'''
    ifstream records("revisit-scale-cells.txt");vector<vector<Tile>> cells(nx*ny);
    int i0,j0;Tile r0;
    while(records>>i0>>j0>>r0.x0>>r0.x1>>r0.y0>>r0.y1>>r0.k0>>r0.k1>>r0.level>>r0.a>>r0.b){
        if(i0<0||j0<0||i0>=nx||j0>=ny)return 12;
        r0.level=0;cells[i0*ny+j0].push_back(r0);
    }
    if(!records.eof())return 13;
    ofstream log("world/continuous-joined-material-tile-counts.txt");
    vector<Count> rows(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int ij=0;ij<nx*ny;ij++){
        int i=ij/ny,j=ij%ny;auto& c=rows[ij];
        for(const auto& t:cells[ij]){
            box_power_cache.clear();Count one;visit(i,j,t,one);
            c.visits+=one.visits;c.leaves+=one.leaves;c.left+=one.left;
        }
        #pragma omp critical(tile_counts)
        {log<<i<<" "<<j<<" "<<c.visits<<" "<<c.leaves<<" "<<c.left<<endl;}
    }
''' +q[end:]
    visit='    if(pass(i,j,t)){c.leaves++;return;}'
    if q.count(visit)!=1:raise ValueError('unknown leaf test')
    q=q.replace(visit,visit+'''
    bool negative=false;
    if(centered_minor_test(i,j,t,negative)){c.leaves++;return;}
    if(negative){
        remaining(i,j,t,c);
        #pragma omp critical(confirmed_violations)
        {ofstream witness("world/confirmed-central-violations.txt",ios::app);
         witness<<i<<" "<<j<<" "<<setprecision(17)<<(t.x0+t.x1)*.5<<" "<<(t.y0+t.y1)*.5<<" "<<t.k0<<" "<<(t.a+t.b)*.5<<endl;}
        return;
    }''')
    header=Path('frozen_product_tile.hpp');saved=header.read_text()
    header.write_text(saved+'\n#include "curved_tensor_material_time_minors.hpp"\n')
    source.write_text(q)
    try:v,n,left=complete_window(K,ref,w,c,eps,reciprocal=np.ones(len(P)),affine=P/unit)
    finally:source.write_text(whole);header.write_text(saved)
    negfile=o/'confirmed-central-violations.txt';neg=negfile.read_text().splitlines() if negfile.exists() else []
    if left==0 and neg:raise ArithmeticError('inconsistent finite witness and complete enclosure')
    out=dict(finished=True,source=COVERRUN,archive=COVERHASH,choice=j,threshold=[93,256],visited=v,positive=n,remaining=left,prior=prior['leaves'],total_positive=n+prior['leaves'],violations=neg,endpoint=r['endpoint'],old_points=prior['old_points'],new_points=prior['new_points'])
    (o/OUT).write_text(json.dumps(out));print('full static three-component tensor remaining rectangles',v,n,left,out['total_positive'],neg[:3],flush=True)
if __name__=='__main__':
    from verified_cardinal_second_differences import verified_second_differences
    with verified_second_differences():main()
