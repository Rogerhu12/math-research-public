"""Compare the actual fully rolling Fourier torus at one fixed positive scale with its two previous conformal competitors."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from flint import ctx
import physical_product_coframe_update as law
from exact_product_metric_window import complete_window
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARTIAL
from prior_conformal_metric_rays import choose
from accepted_three_coordinate_periodic_world import RUN as NEWRUN,ZIP as NEWZIP,REPORT as NEWREPORT,PARAMETERS as NEWPAR
OUT='graded_complete_material_spectrum_of_the_fully_rolling_periodic_fourier_movie_at_one_explicit_world_scale.json'
def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    original=json.loads((p/REPORT).read_text());j=original['selected'];r0=original['trials'][j]
    hist=json.loads((p/NEWREPORT).read_text());k=hist['selected'];tr=hist['trials'][k];tube=tr['tube']
    if not hist['finished'] or k!=0 or hist['source']!=RUN or hist['archive']!=HASH or not tr['endpoint']['valid'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('actual complete contact proof for the selected patch world required')
    prior=json.loads((p/PARTIAL).read_text());hc=F(*tr['endpoint']['D_rational']);cap=F(*r0['ep']['D_rational'])
    if not original['finished'] or not prior['finished'] or prior['source']!=RUN or prior['zip']!=HASH or prior['selected']!=j or prior['curvature_remaining']:raise ValueError('different crossover or normalized target curvature')
    with np.load(p/PARAMETERS,allow_pickle=False) as old,np.load(p/NEWPAR,allow_pickle=False) as new,np.load(p/law.parent.PAR,allow_pickle=False) as start:
        Y=new['controls'];K=old['controls'];ref=old['reference_controls'];clock=old['clock'];f=old['log_metric'];fd=int(old['log_metric_denominator']);d=int(old['spatial_denominator']);rd=int(old['reference_spatial_denominator']);prod=tuple(map(int,old['initial_product']))
        if int(old['choice'])!=j or int(new['choice'])!=k or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(new['world_sha256'].item()) or hashlib.sha256(K.tobytes(order='C')).hexdigest()!=str(old['world_sha256'].item()) or not np.array_equal(ref,start['controls'][[0,-1]]) or not np.array_equal(clock,start['clock']):raise ValueError('physical arrays or product reference changed')
        for label in ['clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product']:
            if not np.array_equal(new[label],old[label]):raise ValueError(('changed held input',label))
        if hashlib.sha256(new['coefficients'].tobytes(order='C')).hexdigest()!=tr['coeff_sha256'] or len(clock)!=436 or not np.array_equal(f.ravel(),r0['f']):raise ValueError('different accepted controls or target')
    changed=np.where(np.any(Y!=K,axis=(1,2,3)))[0];same={i for i in range(435) if np.array_equal(K[i:i+2],Y[i:i+2])}
    if same or tube['inherited'] or set(tube['new']['certified_slabs'])!=set(range(435)) or tube['new']['remaining_box_counts']!=[0,0]:raise ValueError('all Fourier intervals were certified afresh')
    scale=F(min(2**20,(cap*2**20//hc)),2**20);scaled_limit=scale*hc
    if scale<=0 or scaled_limit>cap or scale!=F(1048543,1048576):raise ValueError('the audited initial diameter ratio has changed')
    raw_hi=hc;U=F((raw_hi*raw_hi*2**50).__floor__(),2**50)
    if not 4<raw_hi**2<8:raise ValueError('binary source diameter exponent changed')
    margin=scale*(raw_hi**2-U)/(20*raw_hi)
    if margin<=0 or int(np.abs(Y).max())*scale.numerator>=2**53:raise ValueError('positive geometric slack and exactly representable Cartesian controls required')
    from prior_conformal_metric_rays import exact_site
    saved=json.loads((p/'previous-scaled-fourier-endpoints-and-directed-rays.json').read_text())
    if saved['source']!=NEWRUN or saved['archive']!=NEWZIP or list(saved['global_scale'])!=[scale.numerator,scale.denominator] or saved['unscaled_endpoint']!=tr['endpoint'] or saved.get('finished'):raise ValueError('unmatched prior directed-point calculation')
    w=F(prod[0],8);c=F(prod[1],prod[2]);newr=saved['new_directed_points'];parent=max(F(float(z[0])) for z in prior['changed_directed_points'])
    if len(newr)!=2:raise ValueError('both existing exact directions required')
    for side,(bound,z) in enumerate(newr):
        val,_=exact_site(Y,d,ref,rd,w,c,f,fd,z['k'],z['u'],z['q'],z['v'])
        val=val*scale.numerator**2/scale.denominator**2
        if not ((2*side-1)*(val-1)>bound):raise ArithmeticError('stored signed exact direction does not return')

    eps=[F((parent.numerator*8192-1)//parent.denominator,8192),F(171,512),F(345,1024)]
    if not 0<eps[0]<eps[1]<eps[2]<min(max(rr[0] for rr in pair) for pair in prior['old_directed_points']):raise ValueError('dyadic thresholds or the donor point witnesses changed')
    ret=dict(finished=False,source=NEWRUN,archive=NEWZIP,choice=k,unscaled_endpoint=tr['endpoint'],global_scale=[scale.numerator,scale.denominator],scaled_diameter=[scaled_limit.numerator,scaled_limit.denominator],scaled_reach=[(scaled_limit/10).numerator,(scaled_limit/10).denominator],strict_tube_slack=[str(margin.numerator),str(margin.denominator)],changed_knots=changed.tolist(),old_points=prior['changed_directed_points'],older_donor_points=prior['old_directed_points'],new_directed_points=newr,curvature=[prior['normalized_curvature_bound'],prior['positive_curvature_mass']])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('positive global scale and true shape on the unchanged conformal target',scale,scaled_limit,float(margin),[z[0] for z in newr],tr['endpoint'],flush=True)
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
    # Compare the original exact dyadic Cartesian frames to g/scale^2. Both integers in the constant multiplier are individually exact in binary64.
    if code.count('I(factor)*conformal')!=2:raise ValueError('unrecognized pair of directional scalar bounds')
    code=code.replace('I(factor)*conformal',f'(I(factor)*sq(I({scale.denominator}.0))/sq(I({scale.numerator}.0)))*conformal')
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
    C.write_text(code.replace(key,key+'\n    read_logfactor();'))
    if not (isinstance(d,int) and d>0 and d&(d-1)==0 and isinstance(ref,np.ndarray) and ref.ndim==4 and ref.shape[0]==2 and ref.shape[1:]==Y.shape[1:]):raise ValueError('invalid physical denominator or frozen reference array at the verifier call')
    with np.load(p/NEWPAR,allow_pickle=False) as checked:
        if d!=int(checked['spatial_denominator']) or rd!=int(checked['reference_spatial_denominator']) or not np.array_equal(ref,checked['reference_controls']):raise ValueError('the final input differs from the retained physical movie')
    print('final dyadic verifier inputs',Y.shape,d,ref.shape,rd,flush=True)
    try:visits,good,left=complete_window(Y,ref,w,c,eps[0],net_den=d,reference_den=rd)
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
    ret.update(finished=True,tests=tests,grade_counts=counts,visits=visits,diagnostic_point_violations=points,strict_against_complete_crossover=tests[0]['proven'] and eps[0]<parent)
    save();print('three directed complete spectral windows on the scaled real Fourier movie',tests,counts,visits,points,flush=True)
if __name__=='__main__':main()
