"""Impose equal physical area at every real time and certify the required new normal-tube radius of this different family."""
from pathlib import Path
import subprocess
import numpy as np
import endpoint_energy
import registered_bounds
import union_world
import union_pairs
import finite_cov
import pairs
import path_region

AREAS=r'''
I normmax(V v){return I(root(I(max(1e-280,length_sq(v).h))).h);}
pair<I,I> variation(const P&x,const P&y){
    P d;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)d[i][j]=subv(y[i][j],x[i][j]);
    Net p(x),q(d);V a=p.derivative(0).range(),b=p.derivative(1).range(),
        c=q.derivative(0).range(),e=q.derivative(1).range();
    V w=cross3(c,e);
    return {normmax(w),normmax(addv(addv(cross3(a,e),cross3(c,b)),w))};
}
I endpoint_area(const vector<P>&X,int t){
    if(t==0||t==50){
        ifstream f("previous/unalterable-physical-areas-of-two-metric-witness-phases.txt");
        for(int i=0;i<2;i++){int k=0,numerator=0,denominator=0,leaves=0;double l=0,h=0;
            if(!(f>>k>>numerator>>denominator>>l>>h>>leaves))throw 502;
            if(k==t){
                if(numerator!=joint_knot::T.num[t]||denominator!=192)throw 503;
                return I(l,h)+I(-2.e-12,2.e-12);
            }
        }throw 504;
    }
    I s;for(auto &p:X)s=s+world_area(p,0);return s;
}
int whole_area(){
    setup();gauss_setup();is_chart=false;auto last=loadphase(0);I A0=endpoint_area(last,0),prev=A0,global=A0;
    ofstream log("world/equal-area-all-slab-area-and-scaling-prices.txt");log<<setprecision(17);
    for(int t=0;t<68;t++){
        auto next=loadphase(t+1);I end=endpoint_area(next,t+1),C,L;
        for(int p=0;p<n*m;p++){auto v=variation(last[p],next[p]);C=C+v.first;L=L+v.second;}
        I segment=I((I(min(prev.l,end.l))-L/2-C/4).l,(I(max(prev.h,end.h))+C/4).h);
        global=hull(global,segment);
        log<<t<<" "<<end.l<<" "<<end.h<<" "<<C.h<<" "<<L.h<<" "<<segment.l<<" "<<segment.h<<"\n";
        prev=end;last=move(next);
    }
    I scale=root(A0/global),s1=root(A0/prev),original=I(266478)/1000000;
    I required=original/I(scale.l);
    int code=ceil(required.h*1.e6)+1;
    if((I(code)/1000000).l<=required.h||code<266478||code>280000)throw 505;
    double B=0;
    for(auto&p:last)for(auto&v:p)for(auto&z:v)B=max(B,normmax(z).h);
    I loss=I(mag(s1-1))*I(B);
    I plus=I(8224209974.)/I(1e10)-loss,minus=I(11989629974.)/I(1e10)-loss;
    I diameter=s1*I(28051089082.)/I(1e10);
    I im=(diameter-I(266478)/100000)/2;
    ofstream r("world/stronger-radius-for-the-true-equal-area-scaling.txt");r<<code<<"\n";r.close();
    cout<<setprecision(17)<<"every continuous equal-area scale "<<scale.l<<" "<<scale.h<<" terminal scaling "<<s1.l<<" "<<s1.h<<" origin radius "<<B
        <<" plus minus lower "<<plus.l<<" "<<minus.l<<" initial D unchanged, image separation "<<im.l
        <<" actual raw radius requirement "<<required.h<<" use "<<code<<"/1000000"<<endl;
    log<<"initial "<<A0.l<<" "<<A0.h<<" all "<<global.l<<" "<<global.h<<" scale "<<scale.l<<" "<<scale.h
       <<" terminal "<<s1.l<<" "<<s1.h<<" marked "<<plus.l<<" "<<minus.l<<" image "<<im.l<<" radius "<<code<<"\n";
    return 0;
}
}
int main(){return marked_energy::whole_area();}
'''
FOCAL=r'''
int main(){
    using namespace altered_geometry;
    setup();is_chart=false;int num;if(!(ifstream("world/stronger-radius-for-the-true-equal-area-scaling.txt")>>num))throw 510;
    r=I(num)/1000000;lower_r=r;auto old=loadphase(0);
    oc.open("world/stronger-equal-area-open-focal-leaves.txt");fc.open("world/stronger-equal-area-focal-counts.txt");
    for(int t=0;t<68;t++){
        auto next=loadphase(t+1);n_try=n_ok=n_open=n_lowerfail=n_upperfail=0;least=1e99;
        for(int j=0;j<n*m;j++){starting=n_try;inspect(Slab{{old[j],next[j]}},t,j,0,0);}
        fc<<t<<" "<<n_ok<<" "<<n_open<<" "<<n_lowerfail<<" "<<n_upperfail<<" "<<setprecision(17)<<least<<"\n";fc.flush();
        cout<<"stronger equal area geometry slab "<<t<<" leaves "<<n_ok<<" pending "<<n_open<<" adverse "<<n_lowerfail+n_upperfail<<endl;
        old=move(next);
    }
    return 0;
}
'''
def execute(name,source):
    Path(name+'.cpp').write_text(source)
    subprocess.run(['g++','-O3','-ffp-contract=off','-fno-fast-math','-std=c++17',name+'.cpp','-o',name],check=True)
    subprocess.run(['./'+name],check=True)
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    union_world.dump_controls(p/'actual-diameter-torus-shape-registration-and-target.npz')
    base=union_world.base_cpp()
    q=endpoint_energy.SOURCE.split('Measure gauss(')[0]+'}\n'+registered_bounds.AREA.split('int areas(')[0]+AREAS
    execute('wholearea',base+q)
    work=union_world.DRIVER.split('int main(){return altered_geometry::run();}')[0]
    execute('newfocal',base+finite_cov.SOURCE.split('long long active_count')[0]+work+FOCAL)
    rows=np.loadtxt(o/'stronger-equal-area-focal-counts.txt')
    if rows.shape[0]!=68 or (rows[:,2:5]!=0).any():
        print('The stronger focal threshold is not yet certified on the whole physical family.',flush=True);return
    num=int((o/'stronger-radius-for-the-true-equal-area-scaling.txt').read_text())
    reg=path_region.SOURCE.split('void halve(')[0]+'\n}\n'
    extra=pairs.EXTRA.replace('void search_pair(int a,int b,int t){',union_pairs.INSERT+'\nvoid search_pair(int a,int b,int t){')
    extra=extra.replace('if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(short_material_block(A,B)){solved_by_true_path++;return;}')
    extra=extra.replace('if(!(ifstream("previous/certified-spline-radius.txt")>>radius_upper))throw 77;',
            f'r=I({num})/1000000;radius_upper=r.h;true_path_threshold=(PI*r).l;')
    extra=extra.replace('for(int t=0;t<64;t++)','for(int t=0;t<68;t++)')
    extra=extra.replace('window_table();hierarchy','solved_by_true_path=0;spline_path_bounds::table(early,late);window_table();hierarchy')
    extra=extra.replace('<<" fine "<<finevis','<<" true short paths "<<solved_by_true_path<<" fine "<<finevis')
    execute('newpairs',base+reg+extra)
if __name__=='__main__':main()
