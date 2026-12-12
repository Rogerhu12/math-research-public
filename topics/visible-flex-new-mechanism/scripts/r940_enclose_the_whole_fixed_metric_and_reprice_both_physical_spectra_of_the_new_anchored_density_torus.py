"""Direct all three material Gram entries of the selected anchored-density torus against its unchanged conformal target."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.optimize import minimize
from flint import ctx
from exact_product_metric_window import complete_window
from prior_conformal_metric_rays import exact_site
import actual_anchored_density_world as changed
from selected_anchor_torus import ANCHOR_RUN,ANCHOR_ZIP
from actual_conformal_crossover import RUN,HASH,REPORT,PARAMETERS
from attained_conformal_window import PARTIAL,PARENT,ARCHIVE
from corrected_crossover_window import AUDIT
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP
law=changed.law;NEWPAR=changed.PAR
OUT='three_directed_material_windows_and_exact_early_rays_of_the_anchored_flat_density_torus.json'
def ray(K,d,ref,rd,w,c,f,fd,k,u,q,side,scale):
    if k==435 and u==0:k=434;u=1.
    if not 0<=k<435 or not 0<=u<=1:raise ValueError('invalid actual time edge')
    T=((1-u)*K[k]+u*K[k+1])/d;sg=2*side-1
    def at(p):
        pt=(np.asarray(p)%1.).reshape(1,2);W=changed.previous.target(pt,ref,rd,float(w),float(c),f,fd)[0]
        Z=W@law.Basis(pt,*law.SH,1).jets(T)[0,1:3]
        h,V=np.linalg.eigh(Z@Z.T);return sg*(float(scale)**2*h[side]-1),V[:,side]@W
    fit=minimize(lambda p:-at(p)[0],q,method='Nelder-Mead',options=dict(maxiter=110,xatol=1e-10,fatol=1e-12,initial_simplex=np.array([q,q+[.001,0],q+[0,.001]])))
    q=(np.rint((fit.x%1.)*2**28)/2**28)%1;v=at(q)[1];v=np.rint(v/max(abs(v))*2**22).astype(int)
    val,rec=exact_site(K,d,ref,rd,w,c,f,fd,k,u,q,v);bound=sg*(val*scale.numerator**2/scale.denominator**2-1)
    return [math.nextafter(float(bound.lower()),-math.inf),rec]
def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    src=json.loads((p/changed.parent.OUT).read_text());dst=json.loads((p/changed.OUT).read_text());orig=json.loads((p/REPORT).read_text());prior=json.loads((p/PARTIAL).read_text());cert=json.loads((p/AUDIT).read_text())
    if dst['selected']!=1 or not dst['finished'] or (dst['parent'],dst['parent_zip'])!=(HARM_RUN,HARM_ZIP) or src['selected']!=1 or not src['finished']:raise ValueError('the two saved projected physical tori are required')
    j=orig['selected'];base=orig['trials'][j]
    if (prior['source'],prior['zip'],prior['selected'])!=(RUN,HASH,j) or (cert['source'],cert['archive'],cert['choice'])!=(PARENT,ARCHIVE,j) or not cert['finished'] or cert['remaining'] or cert['total_positive']!=271127410 or prior['curvature_remaining']:raise ValueError('different static curvature or crossover upper')
    rows=[src['trials'][src['selected']],dst['trials'][dst['selected']]]
    if any(not r['endpoint']['valid'] or r['tube']['remaining_box_counts']!=[0,0] or set(r['tube']['certified_slabs'])!=set(range(435)) for r in rows):raise ValueError('the complete rolling geometry of both donors is required')
    with np.load(p/changed.PAR,allow_pickle=False) as z,np.load(p/changed.parent.PAR,allow_pickle=False) as a,np.load(p/PARAMETERS,allow_pickle=False) as init:
        Y=z['controls'];X=a['controls'];ref=z['reference_controls'];f=z['log_metric'];fd=int(z['log_metric_denominator']);d=int(z['spatial_denominator']);rd=int(z['reference_spatial_denominator']);pr=z['initial_product']
        for key in ('clock','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(z[key],a[key]) or not np.array_equal(z[key],init[key]):raise ValueError(('changed reference data',key))
        if int(init['choice'])!=j or int(a['choice'])!=1 or int(z['choice'])!=1 or int(a['spatial_denominator'])!=d or len(z['clock'])!=436 or Y.shape!=X.shape or X.shape!=(436,97,101,3) or np.array_equal(X,Y):raise ValueError('incorrect distinct accepted worlds')
        ys=hashlib.sha256(Y.tobytes(order='C')).hexdigest();xs=hashlib.sha256(X.tobytes(order='C')).hexdigest()
        if ys!=str(z['world_sha256'].item()) or xs!=str(a['world_sha256'].item()) or xs!=dst['hash']:raise ValueError('world controls differ')
    cap=F(*base['ep']['D_rational']);caps=[F(*r['endpoint']['D_rational']) for r in rows];ds=[F(min(2**24,cap*2**24//v),2**24) for v in caps];scale=ds[1];w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    if any(s<=0 or s*v>cap for s,v in zip(ds,caps)) or c<=0 or F(float(c))!=c:raise ValueError('different physical or reference scales')
    sample=law.grid((71,73),.219)
    dense=np.vstack((sample,law.grid((53,59),.719),law.grid((37,41),.433)))
    marks=np.array([[.07113659381866455,.0384242981672287],[.5542705804109573,.3491900861263275],
                    [(3+.6800537109375)/97,(70+.2445068359375)/101]])
    ext=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in marks])
    fine=np.vstack((dense,ext,law.grid((47,43),.529),law.grid((49,51),.561)))
    reports=[dst['baseline'],rows[1]['independent']];rays=[]
    for net,s,stat in zip((X,Y),ds,reports):
        pts=[ray(net,d,ref,rd,w,c,f,fd,int(a[0]),float(a[1]),fine[int(a[2])],side,s) for side,a in enumerate(stat['arg'])]
        for side in (0,1):
            for q0 in [[(3+.74993896484375)/97,(70+.45989990234375)/101],[(3+.843231201171875)/97,(70+.48040771484375)/101]]:
                pts.append(ray(net,d,ref,rd,w,c,f,fd,0,.9998779296875,np.array(q0),side,s))
        rays.append(pts)
    parent=max(F(v[0]) for v in rays[0]);peak=max(F(v[0]) for v in rays[1]);threshold=F((parent.numerator*2**14-1)//parent.denominator,2**14)
    eps=sorted({F(329,1024),F(345,1024),threshold})
    if len(eps)==2:eps=sorted(eps+[threshold-F(1,2**14)])
    if len(eps)!=3 or not 0<eps[0]<eps[1]<eps[2]<1:raise ValueError('incorrect directed grade levels')
    ret=dict(finished=False,physical_source=ANCHOR_RUN,archive=ANCHOR_ZIP,physical_control=ys,original_control=xs,parent=HARM_RUN,parent_zip=HARM_ZIP,scales=[str(v) for v in ds],endpoint=rows[1]['endpoint'],scaled_diameter=str(caps[1]*scale),scaled_tube=str(caps[1]*scale/10),own_rays=rays,sampled=reports,band_derivative_error=dst['band_derivative_error'],independent_bands=rows[1]['independent_bands'],independent_parent=dst['independent_parent'])
    def save():(o/OUT).write_text(json.dumps(ret))
    save();print('two exactly bound physical tori and true directed signed peaks',ys,xs,ds,caps,float(parent),float(peak),eps,rows[1]['endpoint'],flush=True)
    result=covered_window(Y,ref,d,rd,w,c,f,fd,eps,scale,p/NEWPAR,o)
    ret.update(result,finished=True,strict_against_parent=any(v['proven'] and F(*v['epsilon'])<parent for v in result['tests']))
    save();print('three actual whole-metric windows of the marked-density torus',result,flush=True)

def covered_window(Y,ref,d,rd,w,c,f,fd,eps,scale,packet,o):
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
    with np.load(packet,allow_pickle=False) as checked:
        if not np.array_equal(checked['controls'],Y) or not np.array_equal(checked['log_metric'],f) or int(checked['log_metric_denominator'])!=fd or d!=int(checked['spatial_denominator']) or rd!=int(checked['reference_spatial_denominator']) or not np.array_equal(ref,checked['reference_controls']):raise ValueError('the final input differs from the retained physical movie')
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
    return dict(tests=tests,grade_counts=counts,visits=visits,diagnostic_point_violations=points)
if __name__=='__main__':main()
