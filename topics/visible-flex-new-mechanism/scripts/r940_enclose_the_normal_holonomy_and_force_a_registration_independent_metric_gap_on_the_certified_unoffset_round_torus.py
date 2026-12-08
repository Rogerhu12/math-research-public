"""Reuse the proved polynomial radical branch. Integrate only the new normal connection at selected actual pitches."""
import json
from pathlib import Path
import subprocess
import numpy as np
cpp=r'''
#include "previous-kernel.hpp"
pair<I,I> one_integration(I v,int n){
    I dx=2*PI/n,omall=0,length=0;
    auto &st=poly(v);I S=st.st.S,om=root(S),w=sq(v);w.l=max(0.,w.l);
    for(int i=0;i<n;i++){
        I u=hull(dx*i,dx*(i+1));auto o=inputs<2>(u,true);auto m=rad(square(o.d)+square(o.w));auto r=(I(1)/om)*rad(square(o.f)-J<2>(w));
        auto eta=physical_eta(u,w,st,o);auto pu=v*(m*eta)/(r*o.f),zu=(-om)*(r*m*eta)/o.f;
        auto tau=pu+om*o.gp, dz=zu+v*o.gp;
        auto nr=I(-1)*eta,na=(v/S)*o.d/(r*m),nz=(I(-1)/om)*o.d/m;
        V3 normal={nr.a[0],na.a[0],nz.a[0]};
        V3 nprime={nr.a[1]-tau.a[0]*na.a[0],na.a[1]+tau.a[0]*nr.a[0],nz.a[1]};
        V3 tangent={r.a[1],r.a[0]*tau.a[0],dz.a[0]};
        I speed=root(sum2(tangent));
        for(I &x:tangent)x=x/speed;
        I connection=dot(cross3(tangent,normal),nprime);
        omall=omall+dx*connection;length=length+dx*speed;
    }
    return {omall,length};
}
int main(){
    ifstream f("parameters.txt");double v0,v1;int lo,hi;for(I&x:p){double z;f>>z;x=I(z);}f>>v0>>v1>>lo>>hi;if(!f)return 2;
    make_table();algebra();int n=16384;
    I v[2]={I(v0)+(I(v1)-I(v0))*lo/I(40),I(v0)+(I(v1)-I(v0))*hi/I(40)};
    auto a=one_integration(v[0],n),b=one_integration(v[1],n);
    I diff=b.first-a.first;if(diff.l<=0)return 3;
    I R=p[9],astar=I(586)/I(1000),cost=a.second*root(1+sq(R)/(2*sq(astar)));
    I shift=R*diff/cost,eps=sq(shift)/(2+sq(shift));
    ofstream out("world/directed-holonomy.txt");out<<setprecision(17);
    for(I x:{v[0],v[1],a.first,b.first,a.first/(2*PI),b.first/(2*PI),a.second,cost,diff,shift,eps})out<<x.l<<" "<<x.h<<"\n";
    cout<<setprecision(17)<<"true 2-phase holonomy /2pi ["<<(a.first/(2*PI)).l<<","<<(a.first/(2*PI)).h<<"] ["<<(b.first/(2*PI)).l<<","<<(b.first/(2*PI)).h<<"] register-independent common epsilon lower "<<eps.l<<" with common axis length upper "<<a.second.h<<endl;
    return eps.l>1e-6?0:4;
}
'''
def main():
    out=Path('world');out.mkdir(exist_ok=True);pr=Path('previous')
    original=json.loads((pr/'whole-new-unoffset-curve-directed.json').read_text());r=json.loads((pr/'normal-connection-transported-physical-sections.json').read_text())
    row=next(a for a in r['holonomy'] if not a['released']);values=np.array(row['values'])
    lo,hi=map(int,[np.argmin(values),np.argmax(values)])
    assert len(values)==41 and hi!=lo
    assert original['R']==original['parameters'][9] and original['totals'][2:5]==[0,0,0]
    Path('parameters.txt').write_text(' '.join(format(v,'.17g') for v in original['parameters']+original['pitches'])+f' {lo} {hi}\n')
    base=Path('remain.cpp').read_text();cut=base.rindex('int main(){');Path('previous-kernel.hpp').write_text(base[:cut]);Path('new-holonomy.cpp').write_text(cpp)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','new-holonomy.cpp','-o','new-holonomy'],check=True)
    subprocess.run(['./new-holonomy'],check=True)
    values=np.loadtxt(out/'directed-holonomy.txt').tolist()
    (out/'calibration-holonomy-common-metric-gap.json').write_text(json.dumps(dict(parameters=original['parameters'],pitches=original['pitches'],time_numerators=[lo,hi],time_denominator=40,quadrature_cells_per_circle=16384,directed=values),indent=1))
if __name__=='__main__':main()
