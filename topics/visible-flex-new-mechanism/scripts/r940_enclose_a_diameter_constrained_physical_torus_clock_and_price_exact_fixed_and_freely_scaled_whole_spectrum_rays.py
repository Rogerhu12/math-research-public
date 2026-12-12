"""Enclose a physically rescaled rolling quintic torus against its original single conformal target."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import numpy as np
from scipy.optimize import minimize
from flint import ctx
from exact_product_metric_window import complete_window
from prior_conformal_metric_rays import af,exact_site
from actual_diameter_and_scale_selection import SCALE_RUN,SCALE_ZIP,MODE
from selected_diameter_physical_scales import OUT as SCALE_REPORT,UNIT,base_spectrum
from recovered_two_rolling_cores import CORE_RUN,CORE_ZIP,CORE_REPORT,CORE_PARAMS
from localized_focal_scale_repairs import law,target

OUT='complete_three_gram_windows_and_exact_constant_and_independent_time_scale_comparisons.json'

def outward(value,upper):
    endpoint=value.upper() if upper else value.lower()
    return F(math.nextafter(float(endpoint), math.inf if upper else -math.inf))

def total_gain(t,rho):
    return 1+(rho-1)*max(F(0),min(F(1),t-429,433-t))

def exact_rays(K,d,ref,rd,w,c,f,fd,times,rho,z,common):
    qs=np.vstack([law.grid((67,71),.347),law.grid((53,59),.719),law.grid((37,41),.433),
        law.grid((73,79),.113),law.grid((47,51),.819),law.grid((31,37),.339),
        [[(3+.843231201171875)/97,(70+.48040771484375)/101]]])
    def white(q):return target(q,ref,rd,float(w),float(c),f,fd)
    bank=base_spectrum(K,d,qs,white(qs),times,rho)
    output=[]
    for t,grid in zip(times,bank):
        tf=F(float(t));k=min(int(tf),434);u=tf-k
        base=total_gain(tf,rho)**2
        new=common*((1-u)*int(z[k])+u*int(z[k+1]))/UNIT
        rec=[]
        for side in (0,1):
            def numeric(q):
                q=(np.asarray(q)%1).reshape(1,2);b=law.Basis(q,*law.SH,1)
                T=white(q)[0]@((1-float(u))*b.jets(K[k]/d)+float(u)*b.jets(K[k+1]/d))[0,1:3]
                ev,V=np.linalg.eigh(T@T.T)
                return ev[side],V[:,side]@white(q)[0]
            q0=qs[int(grid[2+side])]
            fit=minimize(lambda q:(1 if side==0 else -1)*numeric(q)[0],q0,method='Nelder-Mead',
                options=dict(maxiter=95,xatol=2.e-11,fatol=1.e-12,
                    initial_simplex=np.array([q0,q0+[.002,0],q0+[0,.002]])))
            q=(np.rint((fit.x%1)*(1<<26))/(1<<26))%1
            v=numeric(q)[1];iv=np.rint(v/np.max(np.abs(v))*(1<<22)).astype(int)
            ray,identifier=exact_site(K,d,ref,rd,w,c,f,fd,k,float(u),q,iv)
            value=af(base)*ray
            if not value>0:raise ArithmeticError('nonpositive material Rayleigh quotient')
            rec.append(dict(identifier=identifier,original_lower=str(outward(value,False)),
                original_upper=str(outward(value,True)),new_lower=str(outward(af(new)*value,False)),
                new_upper=str(outward(af(new)*value,True))))
        output.append(dict(t=str(tf),rays=rec))
    def lower_ratio(lo,hi):
        return max(F(0),(hi-lo)/(hi+lo))
    low=min(F(a['rays'][0]['original_upper']) for a in output)
    high=max(F(a['rays'][1]['original_lower']) for a in output)
    uniform=lower_ratio(low,high)
    all_scales=max(lower_ratio(F(a['rays'][0]['original_upper']),F(a['rays'][1]['original_lower'])) for a in output)
    fixed=max(max(1-F(a['rays'][0]['new_upper']),F(a['rays'][1]['new_lower'])-1) for a in output)
    return output,uniform,all_scales,fixed

def coverage(o,Y,d,ref,rd,w,c,f,fd,z,common,rho,eps):
    values=[rho,common]+[F(int(n),UNIT) for n in z]
    if any(F(float(q))!=q for q in values):raise ArithmeticError('temporal labels must be exact dyadics')
    Path('actual-squared-knot-scales.meta').write_text(' '.join(repr(float(q)) for q in values)+'\n')
    Path('static-log-factor.meta').write_text(f'{f.shape[0]} {f.shape[1]} {fd}\n'+' '.join(str(int(x)) for x in f.ravel())+'\n')
    H=Path('frozen_product_tile.hpp');C=Path('joined_metric.cpp');held=H.read_text();base=C.read_text()
    def at(s,k):
        if s.count(k)!=1:raise ValueError('missing unique actual source '+k)
        return s.index(k)
    start=at(held,'bool pass(');pass_source=held[start:];a=at(pass_source,'    I lo=');b=at(pass_source,'    for(int z=0;z<2;z++){\n        base[z]=');b1=at(pass_source,'    for(int k=0;k<3;k++){L[k]=mv[k]-lo*ref[k]');contract_start=at(pass_source,'    // Contract');e=at(pass_source,'    for(int k=0;k<3;k++){\n        L[k]=both')
    code=held[:start]+'''
constexpr double requested[3]={VALUES_FOR_THREE_WINDOWS};
array<double,436> squared_node;
double late_gain, common_square;
void load_real_scales(){
    ifstream in("actual-squared-knot-scales.meta");
    if(!(in>>late_gain>>common_square)||!(late_gain>=1&&common_square>0))throw runtime_error("invalid endpoint factors");
    for(auto& z:squared_node)if(!(in>>z)||!(z>0))throw runtime_error("invalid physical scale");
    string extra;if(in>>extra)throw runtime_error("unexpected extra knot");
}
I complete_scale(const Tile&t){
    // The base quintic tangents are linear on each original time interval.
    // The physical map is rho(t) sqrt(common_square*z(t)) times that same point.
    double lower=numeric_limits<double>::infinity(),upper=0.;
    for(int k=t.k0;k<t.k1;++k){
        I u=(t.k1==t.k0+1)?I(t.a,t.b):I(0.,1.);
        I z=lerp(I(squared_node[k]),I(squared_node[k+1]),u);
        auto endpoint_gain=[](int j){return j>=430&&j<=432?late_gain:1.;};
        I rho=lerp(I(endpoint_gain(k)),I(endpoint_gain(k+1)),u);
        I factor=I(common_square)*z*sq(rho);
        lower=min(lower,factor.l);upper=max(upper,factor.h);
    }
    return I(lower,upper);
}
int classify(int i,int j,const Tile&t,int floor,int prior,bool*adverse=nullptr){
'''+pass_source[pass_source.index('    Tang v='):a].replace('return false;','return prior;')+pass_source[b:b1]+'''
    I conformal=exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
    I scaling=complete_scale(t);
    auto test=[&](int n,bool corrected){
        I lo=(I(1)-I(requested[n]))*I(factor)*conformal,hi=(I(1)+I(requested[n]))*I(factor)*conformal;
        for(int k=0;k<3;k++){
            L[k]=scaling*mv[k]-lo*ref[k];U[k]=hi*ref[k]-scaling*mv[k];
            if(corrected){L[k]=both(L[k],(scaling-lo)*ref[k]+scaling*delta[k]);U[k]=both(U[k],(hi-scaling)*ref[k]-scaling*delta[k]);}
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
    C.write_text(code.replace(key,key+'\n    read_logfactor();load_real_scales();'))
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
    return dict(tests=tests,positive_grade_counts=counts,visits=visits,adverse_points=points)

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=210
    source=json.loads((p/SCALE_REPORT).read_text());core=json.loads((p/CORE_REPORT).read_text())
    old=core['cases'][MODE];case=source['cases'][MODE];idx=case['selected']
    if not source['finished'] or not core['finished'] or (source['source'],source['archive'])!=(CORE_RUN,CORE_ZIP) or idx is None:raise ValueError('require a retained actual physical clock')
    rho,expected=(F(4097,4096),172) if MODE=='matrix' else (F(1025,1024),265)
    if MODE not in ('matrix','harmonic') or F(*old['selected_core_gain'])!=rho or not old['all_435_slabs_complete'] or old['unchanged_rolling_slabs']!=433 or old['original_focal_boxes']!=expected or not old['endpoints']['valid']:raise ValueError('physical precursor mismatch')
    a=case['candidates'][idx]
    if not a['endpoint']['valid']:raise ValueError('both signed endpoint witnesses are required')
    with np.load(p/(MODE+'-'+CORE_PARAMS),allow_pickle=False) as base,np.load(p/(MODE+'-true_diameter_and_rolling_scale_selection.npz'),allow_pickle=False) as selected:
        K=base['controls'];d=int(base['spatial_denominator']);ref=base['reference_controls'];rd=int(base['reference_spatial_denominator']);f=base['log_metric'];fd=int(base['log_metric_denominator']);pr=base['initial_product'];z=selected['squared_scale_numerators'];clock=base['clock']
        sha=hashlib.sha256(K.tobytes()).hexdigest();cap=F(int(selected['diameter_numerator']),int(selected['diameter_denominator']))
        if not (sha==str(base['world_sha256'].item())==str(selected['source_world'].item())==old['base_control_sha256']):raise ValueError('different physical input')
        if F(int(base['gain_numerator']),int(base['gain_denominator']))!=rho or not np.array_equal(base['scale_ramp'],[429,430,432,433]) or not np.array_equal(selected['original_late_gain'],[rho.numerator,rho.denominator]):raise ValueError('different late scale')
        if int(selected['source'])!=CORE_RUN or str(selected['archive'].item())!=CORE_ZIP or str(selected['mode'].item())!=MODE or int(selected['choice'])!=idx or int(selected['squared_scale_denominator'])!=UNIT:raise ValueError('different scale selection')
        if not np.array_equal(selected['nodes'],np.arange(436)) or not np.array_equal(selected['clock'],clock) or not np.array_equal(z,a['squared_scale_numerators']) or z.shape!=(436,) or not np.any(z!=z[0]):raise ValueError('different actual squared scale function')
    oldcap=F(*old['endpoints']['D_rational']);z0=F(int(z[0]),UNIT)
    if cap!=F(case['diameter']['directed_upper']) or not 0<cap<=oldcap or min(map(int,z))<z0*UNIT*(cap/oldcap)**2:raise ValueError('whole tube does not transfer')
    # Optional common positive similarity minimizes the independent two-sided peak while retaining
    # the target's already validated curvature radius. All normalized motion and reach bounds transfer.
    original_target_cap=F(258686377,100000000)
    limit=original_target_cap**2/(z0*cap**2)
    fit=min(limit,F(float(2/(a['fine']['lower']+a['fine']['upper']))))
    common=F((fit.numerator*UNIT)//fit.denominator,UNIT)
    if not 0<common<=limit:raise ArithmeticError('target curvature allowance is negative')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));law.parent.certified.DEN=d
    times=sorted({0.,435.,.9998779296875,430.,431.,*[float(x[0]) for x in case['rounded_uniform_fine']['arg']],*[float(x[0]) for x in a['fine']['arg']]})
    rays,uniform,anytime,fixed=exact_rays(K,d,ref,rd,w,c,f,fd,times,rho,z,common)
    fine=max(1-float(common)*a['fine']['lower'],float(common)*a['fine']['upper']-1)
    first=F(math.ceil(max(fine,float(fixed))*2048),2048)
    below=F((uniform.numerator*8192-1)//uniform.denominator,8192)
    eps=sorted(set([first,below,max(first+F(1,256),F(345,1024),below+F(1,256))]))
    if len(eps)==2:eps.append(eps[-1]+F(1,1024))
    if not 0<min(eps)<max(eps)<1 or len(eps)!=3:raise ArithmeticError('invalid full fixed-target thresholds')
    report=dict(finished=False,source=SCALE_RUN,archive=SCALE_ZIP,mode=MODE,source_world=sha,choice=idx,
        total_squared_scale=str(common),initial_diameter_squared_upper=str(common*z0*cap**2),original_radius=str(oldcap/10),
        signed_and_unmarked=a['endpoint'],rays=rays,any_constant_scale_lower=str(uniform),
        any_time_dependent_scale_lower=str(anytime),specific_new_world_lower=str(fixed),finite_peak=fine)
    path=o/OUT;path.write_text(json.dumps(report))
    print('actual retained physical scale; exact constant, all time scales and frozen choice lower bounds', MODE,idx,float(uniform),float(anytime),float(fixed),fine,flush=True)
    report.update(coverage(o,K,d,ref,rd,w,c,f,fd,z,common,rho,eps))
    report['finished']=True;path.write_text(json.dumps(report))
    print('directed whole moving torus on the fixed log product',report['tests'],report['positive_grade_counts'],report['visits'],flush=True)
if __name__=='__main__':main()
