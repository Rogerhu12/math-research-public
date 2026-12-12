"""Compare a truly changed convolution movie with the same fully covered donor and its old certified material rays."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
import numpy as np
from flint import ctx
from integral_shift_physical_torus import new_array, UNIT, SHIFTS, initial_cap
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARTIAL,PARENT,ARCHIVE
from corrected_crossover_window import AUDIT,AUDIT_RUN,AUDIT_ZIP
from actual_selected_shift_controls import NEW_RUN,NEW_ZIP,NEW_REPORT,NEW_PARAMS
from exact_product_metric_window import complete_window
from prior_conformal_metric_rays import exact_site
OUT='complete_spatial_and_temporal_fixed_metric_windows_on_the_genuinely_changed_cartesian_shift_torus.json'
def main():
    ctx.prec=196;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    original=json.loads((p/REPORT).read_text());old=json.loads((p/PARTIAL).read_text());cert=json.loads((p/AUDIT).read_text());new=json.loads((p/NEW_REPORT).read_text())
    idx=new['selected']
    if idx is None or not new['finished'] or (new['source'],new['archive'],new['held_audit'],new['held_audit_zip'])!=(RUN,HASH,AUDIT_RUN,AUDIT_ZIP):raise ValueError('missing accepted integral physical shift')
    if not original['finished'] or original['selected']!=new['choice'] or (old['source'],old['zip'])!=(RUN,HASH) or old['curvature_remaining'] or (cert['source'],cert['archive'],cert['choice'])!=(PARENT,ARCHIVE,old['selected']) or cert['total_positive']!=271127410 or cert['remaining'] or cert['tolerance']!=[345,1024]:raise ValueError('unmatched original true fixed metric or leaf proof')
    row=new['trials'][idx];tube=row['tube']
    if not row['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('different whole physical cover')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEW_PARAMS,allow_pickle=False) as z:
        K=a['controls'];Y=z['controls'];ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);d=int(z['spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);prod=z['initial_product'];nodes=z['nodes'];field=z['coefficients']
        sha=hashlib.sha256(Y.tobytes(order='C')).hexdigest()
        if sha!=str(z['world_sha256'].item()) or int(z['choice'])!=idx or int(z['unit'])!=UNIT or d!=int(a['spatial_denominator'])*UNIT or not np.array_equal(field,row['coefficients']) or not np.array_equal(nodes,new['active_nodes']) or not np.array_equal(z['shifts'],SHIFTS):raise ValueError('actual physical integer control law changed')
        if any(not np.array_equal(a[k],z[k]) for k in ('clock','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')) or not np.array_equal(new_array(K,nodes,field),Y):raise ValueError('different frozen target or three-dimensional movie')
    equal=np.array([np.array_equal(K[k].astype(np.int64)*UNIT,Y[k]) for k in range(436)])
    unmodified=equal[:-1]&equal[1:]
    if set(np.flatnonzero(unmodified))!=set(map(int,tube['inherited'])) or sorted(np.flatnonzero(~equal))!=row['changed_nodes']:raise ValueError('wrong transferred physical time intervals')
    old_cap=F(*original['trials'][original['selected']]['ep']['D_rational'])
    hi,var=initial_cap(old_cap,field[0],list(map(F,new['chord_square_lower'])))
    if hi!=F(*row['endpoint']['D_rational']) or var!=F(row['initial_variance_lower']) or hi>old_cap:raise ValueError('wrong variance-based diameter')
    parent=max(F(float(a[0])) for a in old['changed_directed_points'])
    eps=[F((parent.numerator*8192-1)//parent.denominator,8192),F(171,512),F(345,1024)]
    if not 0<eps[0]<parent<eps[1]<eps[2]:raise ValueError('stored strict donor comparison has changed')
    w=F(int(prod[0]),8);c=F(int(prod[1]),int(prod[2]));np.savetxt('old-crossover-unchanged-time-intervals.txt',unmodified.astype(int),fmt='%d')
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    H=Path('frozen_product_tile.hpp');C=Path('joined_metric.cpp');held=H.read_text();base=C.read_text()
    def at(s,k):
        if s.count(k)!=1:raise ValueError('missing unique actual source '+k)
        return s.index(k)
    start=at(held,'bool pass(');pass_source=held[start:];a=at(pass_source,'    I lo=');b=at(pass_source,'    for(int z=0;z<2;z++){\n        base[z]=');b1=at(pass_source,'    for(int k=0;k<3;k++){L[k]=mv[k]-lo*ref[k]');contract_start=at(pass_source,'    // Contract');e=at(pass_source,'    for(int k=0;k<3;k++){\n        L[k]=both')
    code=held[:start]+'''
constexpr double requested[3]={VALUES_FOR_THREE_WINDOWS};
int classify(int i,int j,const Tile&t,int floor,int prior,bool*adverse=nullptr){
'''+pass_source[pass_source.index('    Tang v='):a].replace('return false;','return prior;')+pass_source[b:b1]+'''
    I conformal=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
    auto test=[&](int n,bool corrected){
        I lo=(I(1)-I(requested[n]))*I(factor)*conformal,hi=(I(1)+I(requested[n]))*I(factor)*conformal;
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
'''+pass_source[contract_start:e]+'''
    for(int n=floor;n<prior;n++)if(test(n,true))return n;
    return prior;
}
'''
    # This candidate uses its literal new three-dimensional integer array and the unscaled original metric.
    if code.count('I(factor)*conformal')!=2:raise ValueError('unrecognized pair of directional scalar bounds')

    H.write_text('#include "static_log_factor.hpp"\n'+code.replace('VALUES_FOR_THREE_WINDOWS',','.join(float(e).hex() for e in eps)))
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
    key='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if code.count(key)!=1:raise ValueError('unknown conformal factor initialization')
    root_anchor='''        for(int k=0;k<nt-1;k+=24){
            box_power_cache.clear();
            Tile t{0,1,0,1,k,min(nt-1,k+24),0,0,1};visit(i,j,t,c);
        }'''
    if code.count(root_anchor)!=1:raise ValueError('unrecognized old time-root partition')
    code=code.replace(root_anchor,'''        for(int k=0;k<nt-1;){
            int last=k+1;
            while(last<nt-1&&last<k+24&&unchanged[last]==unchanged[k])last++;
            box_power_cache.clear();
            Tile t{0,1,0,1,k,last,0,0,1};visit(i,j,t,c,unchanged[k]?2:3);
            k=last;
        }''')
    code=code.replace('std::atomic<int> global_floor{0};','vector<int> unchanged;std::atomic<int> global_floor{0};')
    C.write_text(code.replace(key,key+'''
    read_logfactor();ifstream old_slabs("old-crossover-unchanged-time-intervals.txt");unchanged.resize(nt-1);
    for(int& u:unchanged)if(!(old_slabs>>u)||(u!=0&&u!=1))return 72;
    string extra;if(old_slabs>>extra)return 73;'''))
    try:visits,good,left=complete_window(Y,ref,w,c,eps[0],net_den=d,reference_den=rd)
    finally:H.write_text(held);C.write_text(base)
    gg=np.loadtxt(o/'all-final-material-grade-counts.txt',dtype=np.int64,ndmin=2)
    if gg.shape!=(97*101,4) or (gg<0).any():raise ValueError('missing a material grade ledger')
    counts=list(map(int,gg.sum(axis=0)));residual=0
    with (o/'true-three-level-strain-boxes.txt').open() as f:
        for line in f:
            fields=line.split();grade=int(fields[0])
            if grade not in (1,2,3) or len(fields)!=12:raise ValueError('malformed true material cell')
            residual+=1
    if residual!=left or sum(counts)!=good+left:raise ArithmeticError('unmatched graded and material ledgers')
    tests=[dict(epsilon=[v.numerator,v.denominator],proven=sum(counts[k+1:])==0,unresolved=sum(counts[k+1:])) for k,v in enumerate(eps)]
    points=(o/'strict-physical-point-exclusions-at-three-levels.txt').read_text().splitlines()
    result=dict(finished=True,source=NEW_RUN,archive=NEW_ZIP,donor=RUN,old_audit=AUDIT_RUN,old_audit_zip=AUDIT_ZIP,source_sha=sha,changed_nodes=row['changed_nodes'],unchanged_slabs=int(unmodified.sum()),variance_lower=str(var),diameter_cap=str(hi),radius=str(hi/10),endpoint=row['endpoint'],old_ray_lower=float(parent),tests=tests,visits=visits,positive_grade_counts=counts,adverse_points=points)
    (o/OUT).write_text(json.dumps(result));print('whole torus against its unaltered comparison tensor',tests,counts,visits,points,flush=True)
if __name__=='__main__':main()
