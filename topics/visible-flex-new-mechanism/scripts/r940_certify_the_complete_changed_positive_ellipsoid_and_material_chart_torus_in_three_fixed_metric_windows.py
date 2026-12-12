"""Prove the complete fixed-tensor spectrum of a saved genuine anisotropic and re-registered closed rolling torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import numpy as np
from exact_product_metric_window import complete_window
OUT='whole_ellipsoid_and_material_chart_torus_three_signed_fixed_metric_windows.json'
def certify_chart(K,ref,w,c,d,rd,f,fd,chart_header):
    o=Path('world');o.mkdir(exist_ok=True)
    Path('static-log-factor.meta').write_text(' '.join(map(str,[*f.shape,fd]))+'\n'+' '.join(str(int(v)) for v in f.ravel())+'\n')
    H=Path('frozen_product_tile.hpp');C=Path('joined_metric.cpp');held=H.read_text();base=C.read_text()
    def at(s,k):
        if s.count(k)!=1:raise ValueError('unrecognized actual integration source '+k)
        return s.index(k)
    a=at(held,'bool pass(')
    H.write_text(held[:a]+Path(chart_header).read_text())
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
    marker='    rest.open("world/continuous-joined-material-boxes-remaining.txt");'
    if code.count(marker)!=1:raise ValueError('missing exact log and physical chart startup anchor')
    C.write_text(code.replace(marker,marker+'\n    read_chart_ellipsoids();'))
    eps=[F(41,128),F(43,128),F(45,128)]
    try:visits,good,left=complete_window(K,ref,w,c,eps[0],net_den=d,reference_den=rd)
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
    return dict(tests=tests,counts=counts,visits=visits,point_exclusions=points)
def main():
    from physical_ellipsoid_material_chart import proof, NODES, SHAPE, UNIT, AXES
    from actual_two_new_physical_tori import RUN, ZIP, REPORT, PARAMETERS
    from selected_ellipsoid_movie import SELECTED_RUN, SELECTED_ZIP, MOVE_REPORT, MOVE_PARAMETERS
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    old=json.loads((p/REPORT).read_text());true=json.loads((p/MOVE_REPORT).read_text());selected=true['selected']
    row=old['trials'][old['selected']]
    if not old['finished'] or not true['finished'] or old['selected']!=0 or selected is None:
        raise ValueError('actual changed movie and its full rolling donor are required')
    if (true['parent'],true['archive'])!=(RUN,ZIP) or not row['endpoint']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0]:
        raise ValueError('different actual input or incomplete geometry')
    with np.load(p/PARAMETERS,allow_pickle=False) as base,np.load(p/MOVE_PARAMETERS,allow_pickle=False) as new:
        K=base['controls'];d=int(base['spatial_denominator']);ref=base['reference_controls'];rd=int(base['reference_spatial_denominator']);f=base['log_metric'];fd=int(base['log_metric_denominator']);pr=base['initial_product'];tau=base['clock'];u=new['coefficients']
        sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if (str(base['world_sha256'].item()),true['physical_control_sha'],str(new['base_control_sha'].item()))!=(sha,)*3 or int(base['choice'])!=0 or int(new['choice'])!=selected or int(new['base_run'])!=RUN or str(new['base_zip'].item())!=ZIP:
            raise ValueError('different underlying Cartesian surface')
        if not np.array_equal(new['nodes'],NODES) or not np.array_equal(new['material_shape'],SHAPE) or not np.array_equal(new['physical_axes'],AXES) or not np.array_equal(tau,new['clock']) or len(tau)!=436 or int(new['unit'])!=UNIT or u.dtype.kind!='i' or u.shape!=(19,121):
            raise ValueError('the actual continuous material chart or positive ellipsoid was changed')
        lip=proof(u)
        if [lip,UNIT]!=true['positive_chart_exact'] or lip>=UNIT or not np.any(u[:,112:]) or np.max(abs(u))>=UNIT:raise ValueError('the interval input must be an accepted nonzero physical change')
    alpha=F(262137,262144);cap=F(*row['endpoint']['D_rational'])
    if cap*alpha>F(258686377,100000000):raise ArithmeticError('donor radius exceeds the certified fixed-target curvature allowance')
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    if (d&(d-1)) or (rd&(rd-1)) or not (0<=w<=1 and c>0) or F(float(c))!=c:raise ArithmeticError('static product constants must be exactly enclosed')
    txt=Path('true-positive-chart-and-ellipsoids.meta')
    def line(values):return ' '.join(str(int(v)) for v in values)+'\n'
    txt.write_text(line([len(NODES),*SHAPE,UNIT])+''.join(line([k,*z]) for k,z in zip(NODES,u)))
    print("saved anisotropy and selected independent spectral values",true["image_anisotropy_on_knots"],true["fine_donor"],true["accepted"][selected],flush=True)
    result=certify_chart(K,ref,w,c,d,rd,f,fd,'frozen_positive_chart_ellipsoids.hpp')
    report=dict(finished=True,donor=RUN,donor_archive=ZIP,candidate_run=SELECTED_RUN,candidate_archive=SELECTED_ZIP,choice=selected,material_lip=[lip,UNIT],moving_ellipsoid=True,simultaneous_physical_scales=[[1,1],[alpha.numerator,alpha.denominator]],unscaled_cap=str(cap),unscaled_radius=str(cap/10),static_product=list(map(int,pr)),physical_scale=[alpha.numerator,alpha.denominator],diameter_cap=str(alpha*cap),tube_radius=str(alpha*cap/10),signed=row['endpoint']['signed'],image=row['endpoint']['image'],**result)
    (o/OUT).write_text(json.dumps(report))
    print('all actual rolling ellipsoid metric windows',result,flush=True)
if __name__=='__main__':main()
