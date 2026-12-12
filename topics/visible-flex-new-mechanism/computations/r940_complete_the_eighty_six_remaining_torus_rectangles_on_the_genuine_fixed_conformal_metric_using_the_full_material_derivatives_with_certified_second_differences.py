"""Complete the fixed conformal comparison only on its pending original rectangles."""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import json,shutil,hashlib
import numpy as np
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARENT,ARCHIVE,PARTIAL
OUT='positive_material_minors_and_directed_violations_on_the_last_conformal_crossover_rectangles.json'
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    d=json.loads((p/PARTIAL).read_text());proof=json.loads((p/REPORT).read_text());j=d['selected'];row=proof['trials'][j]
    if not d['finished'] or d['source']!=RUN or d['zip']!=HASH or proof['selected']!=j or not d['positive_mass_above_four_pi'] or d['curvature_remaining']!=0 or d['relative_tolerance']!=[345,1024] or (d['visits'],d['leaves'],d['remaining'])!=(542014213,271100135,86):raise ValueError('different conformal target cover')
    if row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)) or not row['ep']['valid']:raise ValueError('different physical cover')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:ref=z['controls'][[0,-1]];clock=z['clock']
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        Y=z['controls'];den=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);h=z['log_metric'];hd=int(z['log_metric_denominator']);prod=tuple(map(int,z['initial_product']))
        if hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()) or not np.array_equal(h.ravel(),row['f']) or int(z['choice'])!=j or not np.array_equal(clock,z['clock']) or not np.array_equal(ref,z['reference_controls']) or h.shape!=(9,11):raise ValueError('accepted physical or metric coefficient array changed')
    w,c=F(prod[0],8),F(prod[1],prod[2]);threshold=F(*d['relative_tolerance'])
    print('stored true directed errors on the selected world',[(e[0],e[1]['k'],e[1]['q'],e[1]['v']) for e in d['changed_directed_points']],flush=True)
    Path('static-log-factor.meta').write_text(f'{h.shape[0]} {h.shape[1]} {hd}\n'+' '.join(str(int(x)) for x in h.ravel())+'\n')
    ledger=np.loadtxt(p/'original-conformal-ledger.txt',dtype=np.int64,ndmin=2);lines=(p/'original-conformal-boxes.txt').read_text().splitlines();nt=Counter(tuple(map(int,s.split()[:2])) for s in lines)
    if len(lines)!=86 or len(set(lines))!=86 or ledger.shape!=(9797,5) or set(map(tuple,ledger[:,:2]))!={(i,j) for i in range(97) for j in range(101)} or tuple(ledger[:,2:].sum(axis=0))!=(d['visits'],d['leaves'],86) or any(nt[int(i),int(j)]!=n for i,j,_,_,n in ledger):raise ValueError('missing original material address')
    shutil.copyfile(p/'original-conformal-boxes.txt','revisit-scale-cells.txt')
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
    line='I lo=(I(1)-I(tolerance))*I(factor),hi=(I(1)+I(tolerance))*I(factor);'
    change='I fq=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0)); I lo=(I(1)-I(tolerance))*I(factor)*fq,hi=(I(1)+I(tolerance))*I(factor)*fq;'
    if saved.count(line)!=1:raise ValueError('unknown scalar factor insertion')
    header.write_text('#include "static_log_factor.hpp"\n'+saved.replace(line,change)+'\n#include "centered_conformal_minors.hpp"\n')
    anchor='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if q.count(anchor)!=1:raise ValueError('unknown frozen factor initialization')
    source.write_text(q.replace(anchor,anchor+'\n    read_logfactor();'))
    try:
        v,n,left=complete_window(Y,ref,w,c,threshold,net_den=den,reference_den=rd)
    finally:
        source.write_text(whole);header.write_text(saved)
    negfile=o/'confirmed-central-violations.txt';neg=negfile.read_text().splitlines() if negfile.exists() else []
    donor=[max(e[0] for e in pair) for pair in d['old_directed_points']]
    if left==0 and neg:raise ArithmeticError('contradictory point and covering boxes')
    result=dict(finished=True,source=PARENT,archive=ARCHIVE,choice=j,tolerance=d['relative_tolerance'],prior=d['leaves'],visited=v,positive=n,remaining=left,total_positive=d['leaves']+n,strict_vs_both=left==0 and threshold<min(donor),violations=neg,donor_directed=donor)
    (o/OUT).write_text(json.dumps(result));print('true corrected conformal material-time rectangles',v,n,left,result['total_positive'],len(neg),result['strict_vs_both'],flush=True)
if __name__=='__main__':
    from verified_cardinal_second_differences import verified_second_differences
    with verified_second_differences():main()
