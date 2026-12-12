"""Revisit exactly the remaining material-time cells of the free-terminal spatially affine rolling movie."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json,shutil
import numpy as np
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from completed_free_terminal_matrix import PARENT,ARCHIVE,PRICE,MATRIX
OUT='remaining_true_material_time_cells_of_the_spatially_affine_stress_world_and_its_directed_parent_comparison.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    h=json.loads((p/PRICE).read_text());j=h['selected'];ep=h['candidates'][j]['endpoint']
    if not h['finished'] or not ep['valid'] or h['unresolved']!=1079 or h['leaf_count']!=191682692 or h['proposed']!=[47,128] or h['source']!=RUN or h['source_sha256']!=HASH:raise ValueError('different original terminal-matrix cover')
    r=json.loads((p/REPORT).read_text());zrow=r['trials'][r['selected']]
    if zrow['tube']['remaining_box_counts']!=[0,0] or set(zrow['tube']['certified_slabs'])!=set(range(435)):raise ValueError('wrong underlying real torus')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=r['selected']:raise ValueError('physical world changed')
    with np.load(p/MATRIX,allow_pickle=False) as z:
        Q=z['matrices'];unit=int(z['matrix_denominator']);beta=int(z['initial_scalar_numerator'])
        if int(z['choice'])!=j or int(z['source'])!=RUN or not np.array_equal(clock,z['clock']) or Q.shape!=(1741,6) or beta<=0 or unit<=0 or unit&(unit-1):raise ValueError('affine physical identity changed')
    ledger=np.loadtxt(p/'old-affine-ledger.txt',dtype=np.int64,ndmin=2)
    bt=(p/'old-affine-boxes.txt').read_text().splitlines();cnt=Counter(tuple(map(int,x.split()[:2])) for x in bt)
    if ledger.shape!=(9797,5) or set(map(tuple,ledger[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(h['visits'],h['leaf_count'],h['unresolved']) or len(bt)!=1079 or any(cnt[int(i),int(j)]!=n for i,j,_,_,n in ledger):raise ValueError('incomplete original material-time ledger')
    shutil.copyfile(p/'old-affine-boxes.txt','revisit-scale-cells.txt')
    source=Path('joined_metric.cpp');whole=source.read_text()
    q=whole.replace('c.visits>=350000','c.visits>=3500000').replace('if(t.level>=42)','if(t.level>=48)')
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
    source.write_text(q)
    vals=[F(*map(int,x['rayleigh'])) for x in h['exact_parent']];old=max(1-vals[0],vals[1]-1)
    original=F(47,128);wider=F((old.numerator*2048-1)//old.denominator,2048)
    if not original<wider<old:raise ValueError('actual parent points do not bracket the two numerical thresholds')
    result=dict(finished=False,source=PARENT,archive=ARCHIVE,original_accepted=h['leaf_count'],old_rays=h['exact_parent'],endpoints=ep,old_lower=[str(old.numerator),str(old.denominator)],tests=[])
    def save():(o/OUT).write_text(json.dumps(result))
    print('free-terminal selected actual endpoint and parent comparison',ep,float(old),original,wider,flush=True);save()
    try:
        for tol in (original,wider):
            v,n,left=complete_window(K,ref,w,c,tol,reciprocal=np.ones(1741),affine=Q/unit)
            tag=f'{tol.numerator}-{tol.denominator}'
            for file in ('continuous-joined-material-tile-counts.txt','continuous-joined-material-boxes-remaining.txt'):shutil.copyfile(o/file,o/(tag+'-'+file))
            result['tests'].append(dict(tolerance=[tol.numerator,tol.denominator],visited=v,positive=n,remaining=left,strict_improvement=left==0 and tol<old));save()
            print('restricted free-terminal full tensor',tag,v,n,left,left==0 and tol<old,flush=True)
            if not left:break
    finally:source.write_text(whole)
    result['finished']=True;save()
if __name__=='__main__':main()
