"""Revisit exactly the remaining material-time cells of the six-dimensional-projection spatially affine rolling movie."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json,shutil
import numpy as np
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from completed_projected_body_window import PARENT,ARCHIVE,PRICE
from restricted_projected_body_window import COVERRUN,COVERHASH,PARTIAL
OUT='centered_full_world_strain_bounds_on_the_remaining_fifty_five_projected_torus_rectangles.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    h=json.loads((p/PRICE).read_text());j=h['choice'];ep=h['actual_endpoint']
    if not h['finished'] or not ep['valid'] or h['left']!=680 or h['leaves']!=141999345 or h['proposed']!=[53,128] or h['source']!=RUN or h['zip']!=HASH:raise ValueError('different orthogonal-projection metric cover')
    r=json.loads((p/REPORT).read_text());zrow=r['trials'][r['selected']];geo=zrow.get('tube',zrow.get('cover'))
    if j!=r['selected'] or geo['remaining_box_counts']!=[0,0] or set(geo['certified_slabs'])!=set(range(435)):raise ValueError('wrong covered six-dimensional projection')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']));yd=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator'])
        if yd!=h['world_denominator'] or rd!=h['fixed_reference_denominator'] or not np.array_equal(ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['choice'])!=j:raise ValueError('physical and reference denominator or clock changed')
    ledger=np.loadtxt(p/'old-projection-ledger.txt',dtype=np.int64,ndmin=2)
    bt=(p/'old-projection-boxes.txt').read_text().splitlines();cnt=Counter(tuple(map(int,x.split()[:2])) for x in bt)
    if ledger.shape!=(9797,5) or set(map(tuple,ledger[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(h['visits'],h['leaves'],h['left']) or len(bt)!=680 or any(cnt[int(i),int(j)]!=n for i,j,_,_,n in ledger):raise ValueError('incomplete original material-time ledger')
    last=json.loads((p/PARTIAL).read_text())
    prior=last['tests'][0];target=F(1699,4096)
    if not last['finished'] or last['source']!=PARENT or last['archive']!=ARCHIVE or prior['tolerance']!=[1699,4096] or (prior['visited'],prior['positive'],prior['remaining'])!=(69884681,34942653,55):raise ValueError('unmatched first refinement')
    def boxes(text):
        for row in text:
            i,j,x0,x1,y0,y1,k0,k1,level,a,b=row.split()
            yield int(i),int(j),float(x0),float(x1),float(y0),float(y1),int(k0),int(k1),float(a),float(b)
    roots=list(boxes(bt));pending=(p/'restricted-boxes.txt').read_text().splitlines();subs=list(boxes(pending))
    counts=np.loadtxt(p/'restricted-ledger.txt',dtype=np.int64,ndmin=2);nt=Counter(z[:2] for z in subs)
    if len(subs)!=55 or len(set(subs))!=55 or counts.shape!=(9797,5) or set(map(tuple,counts[:,:2]))!=set(map(tuple,ledger[:,:2])) or tuple(counts[:,2:].sum(axis=0))!=(prior['visited'],prior['positive'],55) or any(nt[int(i),int(j)]!=n for i,j,_,_,n in counts):raise ValueError('missing first refinement ledger')
    for i,j,x,X,y,Y,k,Kt,a,b in subs:
        if not (x<X and y<Y and k<Kt and 0<=a<b<=1 and any(r[:2]==(i,j) and r[2]<=x<X<=r[3] and r[4]<=y<Y<=r[5] and r[6]<=k<Kt<=r[7] and (r[7]>r[6]+1 or r[8]<=a<b<=r[9]) for r in roots)):raise ValueError('a saved address belongs to a different cover')
    shutil.copyfile(p/'restricted-boxes.txt','revisit-scale-cells.txt')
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
    header.write_text(saved+'\n#include "centered_material_time_minors.hpp"\n')
    source.write_text(q)
    old=F(*map(int,h['all_constant_scale_lower']))
    original=F(53,128);wider=F((old.numerator*4096-1)//old.denominator,4096)
    if not original<wider<old:raise ValueError('actual parent points do not bracket the two numerical thresholds')
    result=dict(finished=False,source=COVERRUN,archive=COVERHASH,accumulated=176941998,original_accepted=h['leaves'],old_rays=h['old_points'],endpoints=ep,old_lower=[str(old.numerator),str(old.denominator)],tests=[])
    def save():(o/OUT).write_text(json.dumps(result))
    print('six-dimensional-projection selected actual endpoint and parent comparison',ep,float(old),original,wider,flush=True);save()
    try:
        for tol in (wider,):
            v,n,left=complete_window(K,ref,w,c,tol,net_den=yd,reference_den=rd)
            tag=f'{tol.numerator}-{tol.denominator}'
            for file in ('continuous-joined-material-tile-counts.txt','continuous-joined-material-boxes-remaining.txt'):shutil.copyfile(o/file,o/(tag+'-'+file))
            fail=o/'confirmed-central-violations.txt'
            result['violations']=fail.read_text().splitlines() if fail.exists() else []
            result['tests'].append(dict(tolerance=[tol.numerator,tol.denominator],visited=v,positive=n,remaining=left,strict_improvement=left==0 and tol<old));save()
            print('restricted six-dimensional-projection full tensor',tag,v,n,left,left==0 and tol<old,flush=True)
            if not left:break
    finally:source.write_text(whole);header.write_text(saved)
    result['finished']=True;save()
if __name__=='__main__':
    from verified_cardinal_second_differences import verified_second_differences
    with verified_second_differences():main()
