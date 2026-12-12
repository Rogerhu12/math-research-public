"""Examine the actual 1,646 remaining material-time boxes of the certified physical splice."""
from pathlib import Path
import shutil
import json
import numpy as np
import first_actual_splice_tensor_cover as splice

PRIOR=48941567455
HASH='ade390dd20ce7411ae1cad37c7e60e0686c6f7ecbaeec8151ce58461bbabdbf0'


def patch():
    p=Path('actual_registered_full_tensor.cpp');s=p.read_text()
    def replace(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError(('different retained verifier',old))
        s=s.replace(old,new)
    replace('int classify(Box3 b){',Path('score_loewner_splits.hpp').read_text()+'\nint classify(Box3 b){\n    quality=-1.e100;')
    replace('if(pd(lo[0],lo[1],lo[2])&&pd(hi[0],hi[1],hi[2]))return 1;',
            'quality=min(margin2(lo[0],lo[1],lo[2]),margin2(hi[0],hi[1],hi[2]));\n    if(pd(lo[0],lo[1],lo[2])&&pd(hi[0],hi[1],hi[2]))return 1;')
    a=s.index('bool visit(Box3 b');b=s.index('void audit()',a)
    s=s[:a]+Path('continue_the_actual_registered_boxes.hpp').read_text()+'\n'+s[b:]
    replace('if(resume&&seed.peek()!=ifstream::traits_type::eof())throw 33;', '''if(resume&&seed.peek()!=ifstream::traits_type::eof())throw 33;
    int prebad=-1;Box3 point{};Price mark{};Counter probes{};
    for(int j=0;j<nslab&&prebad<0;j++)for(auto b:prior[j]){
        for(double u:{.5,0.,1.})for(double v:{.5,0.,1.})for(double t:{.5,0.,1.}){
            double x=std::fma(b.xh-b.xl,u,b.xl),y=std::fma(b.yh-b.yl,v,b.yl),w=std::fma(b.th-b.tl,t,b.tl);
            x=max(b.xl,min(b.xh,x));y=max(b.yl,min(b.yh,y));w=max(b.tl,min(b.th,w));
            Box3 z{x,x,y,y,w,w};auto val=price(z,probes);
            if(val.state<0){prebad=j;point=z;mark=val;}
        }if(prebad>=0)break;
    }
    if(prebad>=0)counterexample.store(true);
    cout<<"direct interval tests at actual remainder endpoints and centers "<<probes.visits<<" "<<prebad<<endl;''')
    replace('ofstream summary("world/registered-metric-cover-counts.txt");','''if(prebad>=0){
        auto&c=total[prebad];ofstream bad("world/metric-cover-"+to_string(prebad)+"-violations.txt",ios::app);
        write_negative(point,mark,c,bad);c.visits+=probes.visits;
    }
    ofstream summary("world/registered-metric-cover-counts.txt");''')
    p.write_text(s)


def main():
    p=Path('previous');m=splice.old;original=m.main
    def last_boxes_only():
        d=json.loads((p/'actual-splice-first-cover.json').read_text())
        if d['world']!=splice.RUN or d['world_sha']!=splice.HASH or d['chart']!=m.CHART_RUN or d['threshold']!=[15,16] or d['complete'] or d['counterexample'] or d['unresolved']!=1646 or d['positive_boxes']!=156799233:
            raise ValueError('different material partition or physical shape')
        with np.load(p/'actual-splice-final-boxes.npz',allow_pickle=False) as z:
            if z['boxes'].shape!=(1646,6) or z['offsets'][-1]!=1646:raise ValueError('wrong remainder file')
        shutil.copyfile(p/'actual-splice-final-boxes.npz',p/'uncertified_registered_material_time_boxes.npz')
        (p/'previous_registered_metric_cover_summary.json').write_text(json.dumps(d))
        patch();original()
        q=Path('world')/splice.OUT;out=json.loads(q.read_text());out['previous_complete_box_run']=PRIOR;out['previous_complete_box_sha256']=HASH
        q.write_text(json.dumps(out))
    m.main=last_boxes_only;splice.main()


if __name__=='__main__':main()
