"""Certify a full all-time tensor bound in the new single forward material chart on the proved equal-area physical image."""
from pathlib import Path
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import subprocess
import numpy as np
import union_world
import finite_cov
import prior_metric

FIELDS=r'''
V transformed(V v,I h){
    return {v[0],v[1]-h*v[0],v[2]-2*h*v[1]+sq(h)*v[0]};
}
Values transform_values(const Values&z,I h){
    Values a;a.value=transformed(z.value,h);a.ds=transformed(z.ds,h);a.du=transformed(z.du,h);
    for(int k=0;k<3;k++)a.second[k]=transformed(z.second[k],h);return a;
}
bool local_fields(const Slab&U,double,double,Bound&out){
    V q=range(U);auto x=pieces(q[0],A),y=pieces(q[1],B);
    if(x.empty()||y.empty())return false;
    Locus l=snap(mid(q[0]),mid(q[1]));
    V g=evalval(target[l.i*m+l.j],displacement(l.x,A,l.i),displacement(l.y,B,l.j));
    out.shear=mid(g[1])/mid(g[0]);if(!isfinite(out.shear))return false;
    bool first=true;
    for(auto &a:x)for(auto &b:y){
        Values v=transform_values(target[a.i*m+b.i],I(out.shear));
        V box=evalval(v,a.dx,b.dx);if(first)out.g=box;else cover(out.g,box);first=false;
    }return true;
}
'''
END=r'''
    double shear=v.shear;
    V e=tang[0],f=subv(tang[1],scalev(I(shear),tang[0]));
    // s(t)=sqrt(A0/At) has this directed bound from the original complete area integrals.
    static const I factor=sq(I(99902958.,101005172.)/I(100000000));
    pair.g=v.g;pair.G={factor*length_sq(e),factor*dot3(e,f),factor*length_sq(f)};
    pair.ready=true;return fits(pair,eps);
}
'''
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    receipt=json.loads((p/'one-forward-registered-torus-and-one-explicit-common-tensor.json').read_text())
    for name,sha in receipt['sha'].items():
        if hashlib.sha256((p/name).read_bytes()).hexdigest()!=sha:raise ArithmeticError('different forward chart or common metric')
    union_world.dump_controls(p/'actual-diameter-torus-shape-registration-and-target.npz')
    g=np.fromfile(p/'static-positive-tensor-in-the-forward-area-shear-chart.bin','<f8').reshape(81,73,3)
    for v in g.reshape(-1,3):
        a,b,c=(F(float(x)) for x in v)
        if min(a,c,a*c-b*b)<=0:raise ArithmeticError('static target loses positivity')
    np.stack((g,g)).astype('<f8').tofile(o/'target-control-two.bin')
    base=union_world.base_cpp();old='I f=rational(t*segments-left*T.denom,T.denom);'
    assert old in base
    base=base.replace(old,old+'if(segments==68){left=min(idx,67);f=I(idx==68);}')
    c=prior_metric.CHECK.replace('struct Bound {V g;Row b[2];};','struct Bound {V g;Row b[2];double shear;};')
    a=c.index('bool local_fields(');b=c.index('D firsts(',a);c=c[:a]+FIELDS+c[b:]
    a=c.index('    double shear=mid(v.g[1])');b=c.index('long long ok,pending',a)
    c=c[:a]+END+c[b:]
    a=c.index('    Bank atlas(');b=c.index('    auto gg=',a)
    c=c[:a]+'''    Bank atlas("previous/complete-forward-area-shear-material-charts.bin",81,73,68),G("world/target-control-two.bin",81,73,1);
'''+c[b:]
    c=c.replace(',C0=chi.evaluate(begin)','').replace(',C1=chi.evaluate(t+1)','')
    a=c.index('        for(int p=0;p<n*m;p++){small[p].e[0]')
    c=c[:a]+c[c.index('        ok=pending',a):]
    c=c.replace('C0=move(C1);','').replace('int price=650;','int price=480;').replace('{675,700,725,750,775,800,850,900,950,990,1001,1200,1600,2400,4000,8000,16000,32000}','{490,500,510,525,550,575,600,625,650,700,800,900,990,1001,1200,2000,4000,8000}')
    c=c.replace('level>=13||calls-start>=480','level>=15||calls-start>=780')
    primitive=finite_cov.SOURCE.split('void net6(')[0]
    Path('forward_gram.cpp').write_text(base+primitive+c)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','forward_gram.cpp','-o','forward_gram'],check=True)
    def check(t):
        subprocess.run(['./forward_gram',str(t),str(min(t+17,68)),'480'],check=True)
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(check,range(0,68,17)))
    rows=[]
    for path in o.glob('proved-common-metric-*.txt'):
        rows.extend(list(map(int,line.split())) for line in path.read_text().splitlines())
    if len(rows)!=68 or len({v[0] for v in rows})!=68:raise ArithmeticError('incomplete all-time cover')
    print('complete new forward-chart explicit tensor proof summary',dict(accepted=sum(v[2] for v in rows),
          remaining=sum(v[3] for v in rows),visits=sum(v[4] for v in rows),worst=max(v[5] for v in rows)),flush=True)
if __name__=='__main__':main()
