"""Bound one changed 435-slab world below every globally scaled version of the original using the same two fixed material sections."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_peak_world_identity import RUN,HASH,REPORT,PARAMETERS
from attained_strict_product_window import RECEIPT,PROOF_RUN,PROOF_HASH
OUT='simultaneous_stronger_global_strain_windows_on_the_certified_stress_half_step_and_all_original_similarities.json'
def enclose():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    prior=json.loads((p/RECEIPT).read_text());pr=json.loads((p/REPORT).read_text());j=prior['choice']
    if not prior['complete'] or prior['left'] or prior['leaves']!=75249576 or prior['proposed']!=[7,16] or prior['source']!=RUN or prior['zip']!=HASH or pr['selected']!=j or j!=3:raise ValueError('different completed strict comparison')
    trial=pr['trials'][j];geo=trial['tube']
    if geo['remaining_box_counts']!=[0,0] or set(geo['certified_slabs'])!=set(range(435)):raise ValueError('incomplete true physical tube')
    with np.load(p/law.parent.PAR,allow_pickle=False) as z:paired_ref=z['controls'][[0,-1]];clock=z['clock'].copy()
    with np.load(p/PARAMETERS,allow_pickle=False) as z:
        K=z['controls'];w=F(int(z['weight_eighths']),8);c=F(int(z['scalar_numerator']),int(z['scalar_denominator']))
        if not np.array_equal(paired_ref,z['reference_controls']) or not np.array_equal(clock,z['clock']) or int(z['spatial_denominator'])!=law.DEN or int(z['choice'])!=j:raise ValueError('different frozen support tensors or true movie')
    original=[F(*map(int,x['rayleigh'])) for x in prior['old_points']];const=(original[1]-original[0])/(original[1]+original[0])
    eps=[F(3,8),F(25,64),F(13,32)]
    if not eps[-1]<const:raise ArithmeticError('broadest new goal fails to separate every constant scale')
    H=Path('frozen_product_tile.hpp');C=Path('joined_metric.cpp');held=H.read_text();base=C.read_text()
    def at(s,k):
        if s.count(k)!=1:raise ValueError('missing unique actual source '+k)
        return s.index(k)
    start=at(held,'bool pass(');ref=held[start:];a=at(ref,'    I lo=');b=at(ref,'    for(int z=0;z<2;z++){\n        base[z]=');b1=at(ref,'    for(int k=0;k<3;k++){L[k]=mv[k]-lo*ref[k]');d=at(ref,'    // Contract');e=at(ref,'    for(int k=0;k<3;k++){\n        L[k]=both')
    code=held[:start]+'''
constexpr double requested[3]={.375,.390625,.40625};
int classify(int i,int j,const Tile&t,int floor,int prior,bool*adverse=nullptr){
'''+ref[ref.index('    Tang v='):a].replace('return false;','return prior;')+ref[b:b1]+'''
    auto test=[&](int n,bool corrected){
        I lo=(I(1)-I(requested[n]))*I(factor),hi=(I(1)+I(requested[n]))*I(factor);
        for(int k=0;k<3;k++){
            L[k]=mv[k]-lo*ref[k];U[k]=hi*ref[k]-mv[k];
            if(corrected){L[k]=both(L[k],(I(1)-lo)*ref[k]+delta[k]);U[k]=both(U[k],(hi-I(1))*ref[k]-delta[k]);}
        }
        auto neg=[](const array<I,3>&s){return s[0].h<0||s[2].h<0||(s[0]*s[2]-s[1]*s[1]).h<0;};
        if(adverse&&n==floor&&(neg(L)||neg(U)))*adverse=true;
        return pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]);
    };
    for(int n=floor;n<prior;n++)if(test(n,false)){prior=n;break;}
    if(prior<=floor)return prior;
'''+ref[d:e]+'''
    for(int n=floor;n<prior;n++)if(test(n,true))return n;
    return prior;
}
'''
    H.write_text(code)
    start=at(base,'void visit(');end=at(base,'int main(');orig=base[start:end];split=at(orig,'    Tile l=t,r=t;')
    adapt=orig[split:].replace('visit(i,j,l,c);visit(i,j,r,c);','visit(i,j,l,c,grade);visit(i,j,r,c,grade);')
    visit='''std::atomic<int> global_floor{0};ofstream grades,points;vector<array<long long,4>> grade_ledger;
void write_end(int i,int j,const Tile&t,Count&c,int grade){
    grade_ledger[i*physical.ny+j][grade]++;
    if(grade<=global_floor.load()){c.leaves++;return;}
    remaining(i,j,t,c);
    #pragma omp critical(grade_write)
    {grades<<grade<<" "<<i<<" "<<j<<" "<<setprecision(17)<<t.x0<<" "<<t.x1<<" "<<t.y0<<" "<<t.y1<<" "<<t.k0<<" "<<t.k1<<" "<<t.level<<" "<<t.a<<" "<<t.b<<"\\n";}
}
void visit(int i,int j,Tile t,Count&c,int grade=3){
    int floor=global_floor.load();
    if(grade<=floor||c.visits>=1400000||std::time(nullptr)>=deadline){write_end(i,j,t,c,grade);return;}
    c.visits++;grade=classify(i,j,t,floor,grade);
    if(grade<=floor){write_end(i,j,t,c,grade);return;}
    if(t.k1==t.k0+1&&t.level>=19&&t.level%4==3){
        double x=(t.x0+t.x1)/2,y=(t.y0+t.y1)/2,z=(t.a+t.b)/2;Tile p{x,x,y,y,t.k0,t.k1,0,z,z};bool bad=false;
        classify(i,j,p,floor,floor+1,&bad);
        if(bad){
            int f=floor;
            if(global_floor.compare_exchange_strong(f,floor+1)){
                #pragma omp critical(adverse_write)
                {points<<floor<<" "<<i<<" "<<j<<" "<<setprecision(17)<<x<<" "<<y<<" "<<t.k0<<" "<<z<<endl;}
            }
        }
    }
    if(t.level>=46||grade<=global_floor.load()){write_end(i,j,t,c,grade);return;}
'''
    code='#include <atomic>\n'+base[:start]+visit+adapt+base[end:]
    key='    ofstream log("world/continuous-joined-material-tile-counts.txt")'
    if code.count(key)!=1:raise ValueError('unidentified physical material ledger')
    code=code.replace(key,'    grade_ledger.resize(nx*ny,array<long long,4>{0,0,0,0});grades.open("world/true-three-level-strain-boxes.txt");points.open("world/strict-physical-point-exclusions-at-three-levels.txt");\n'+key)
    point='    Count total;for(const auto&c:rows)'
    if code.count(point)!=1:raise ValueError('lost final material ledger')
    code=code.replace(point,'''    ofstream done("world/all-final-material-grade-counts.txt");
    for(const auto&z:grade_ledger)done<<z[0]<<" "<<z[1]<<" "<<z[2]<<" "<<z[3]<<endl;
'''+point)
    C.write_text(code)
    try:visits,good,left=complete_window(K,paired_ref,w,c,eps[0])
    finally:H.write_text(held);C.write_text(base)
    gg=np.loadtxt(o/'all-final-material-grade-counts.txt',dtype=np.int64,ndmin=2)
    if gg.shape!=(97*101,4) or (gg<0).any():raise ValueError('missing a material grade ledger')
    counts=list(map(int,gg.sum(axis=0)));residual=0
    with (o/'true-three-level-strain-boxes.txt').open() as f:
        for line in f:
            row=line.split();grade=int(row[0])
            if grade not in (1,2,3) or len(row)!=12:raise ValueError('malformed true material cell')
            residual+=1
    if residual!=left or sum(counts)!=good+left:raise ArithmeticError('unmatched graded and material ledgers')
    tests=[dict(epsilon=[v.numerator,v.denominator],proven=sum(counts[k+1:])==0,unresolved=sum(counts[k+1:])) for k,v in enumerate(eps)]
    points=(o/'strict-physical-point-exclusions-at-three-levels.txt').read_text().splitlines()
    ret=dict(finished=True,source=RUN,archive=HASH,earlier_full_proof=PROOF_RUN,earlier_proof_sha256=PROOF_HASH,physical_proposal=j,tests=tests,dyadic_leaf_grades=counts,visits=visits,all_constant_lower=[str(const.numerator),str(const.denominator)],point_exclusions=points,endpoints=trial['endpoint'])
    (o/OUT).write_text(json.dumps(ret));print('true whole stress field compared with every constant scale',tests,counts,visits,points,float(const),flush=True)
if __name__=='__main__':enclose()
