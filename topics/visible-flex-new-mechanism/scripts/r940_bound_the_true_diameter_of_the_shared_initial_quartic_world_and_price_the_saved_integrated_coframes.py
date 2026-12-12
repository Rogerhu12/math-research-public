"""Certify a smaller diameter for the shared initial world before reusing the saved curvature and signed-chord values."""
from pathlib import Path
import json
import subprocess
import numpy as np
import spline
import directed_initial_diameter_and_two_endpoint_area_scales as endpoints
import bend_the_quartic_torus_nonconformally_in_disjoint_world_balls as base
import prior_returned_periodic_coframe_world as old

OUT='directed_diameter_and_returned_periodic_coframe_world_choices.json'
PAR='chosen_periodic_coframe_world_after_directed_initial_diameter.npz'
INPUT=48926835353
ZIP='44f142baea0a9be1376b8ae7b0f887afde3971d49373d115fb5fe7cd51a32db0'

CPP=r'''
#include <deque>
#include <omp.h>
struct Patch{
    P raw;V xyz,original;I denominator;int depth,child=-1;double size;
};
struct Branch{V xyz;int first,last,left=-1,right=-1;};
deque<Patch> patches;vector<int> permutation;vector<Branch> branches;
V pole;long long coarse_visits=0,fine_visits=0,corner_obstructions=0,exhausted=0;
int patch(P p,int depth){
    V z=p[0][0];for(auto &row:p)for(auto &x:row)cover(z,x);
    I w=denominator(z,pole);if(!(w.l>0))throw 100;
    V xyz=mobpos(z,pole);
    int i=patches.size();patches.push_back({p,xyz,z,w,depth,-1,upper(xyz,xyz)});return i;
}
int branch(int first,int last){
    V b=patches[permutation[first]].xyz;
    for(int k=first+1;k<last;k++)cover(b,patches[permutation[k]].xyz);
    int i=branches.size();branches.push_back({b,first,last});
    if(last-first<=4)return i;
    int k=0;for(int j=1;j<3;j++)if(b[j].h-b[j].l>b[k].h-b[k].l)k=j;
    int m=(first+last)/2;
    nth_element(permutation.begin()+first,permutation.begin()+m,permutation.begin()+last,
        [k](int x,int y){return mid(patches[x].xyz[k])<mid(patches[y].xyz[k]);});
    int l=branch(first,m),h=branch(m,last);branches[i].left=l;branches[i].right=h;return i;
}
void children(int k){
    auto &a=patches[k];if(a.child>=0)return;
    P l,h;divideP(a.raw,l,h,a.depth%2);
    a.child=patch(l,a.depth+1);int j=patch(h,a.depth+1);
    if(j!=a.child+1)throw 101;
}
bool precise(int i,int j,double budget){
    auto &a=patches[i];auto &b=patches[j];fine_visits++;
    if(upper(a.xyz,b.xyz)<=budget)return true;
    I dw=a.denominator*b.denominator;
    if((I(upper(a.original,b.original))/dw).h<=budget)return true;
    if(fine_visits>4000000||patches.size()>200000||a.depth+b.depth>=46){exhausted++;return false;}
    for(int u:{0,5})for(int v:{0,5})for(int s:{0,5})for(int t:{0,5}){
        V x=a.raw[u][v],y=b.raw[s][t];
        I ds=length_sq(subv(x,y))/(denominator(x,pole)*denominator(y,pole));
        if(ds.l>budget){corner_obstructions++;return false;}
    }
    if(i==j){children(i);int l=a.child;return precise(l,l,budget)&&precise(l,l+1,budget)&&precise(l+1,l+1,budget);}
    if(a.size>=b.size){children(i);return precise(a.child,j,budget)&&precise(a.child+1,j,budget);}
    children(j);return precise(i,b.child,budget)&&precise(i,b.child+1,budget);
}
bool search_pair(int i,int j,double budget){
    auto &a=branches[i];auto &b=branches[j];coarse_visits++;
    if(upper(a.xyz,b.xyz)<=budget)return true;
    if(a.left<0&&b.left<0){
        for(int k=a.first;k<a.last;k++)for(int h=b.first;h<b.last;h++)
            if((i!=j||k<=h)&&!precise(permutation[k],permutation[h],budget))return false;
        return true;
    }
    if(i==j)return search_pair(a.left,a.left,budget)&&search_pair(a.left,a.right,budget)&&search_pair(a.right,a.right,budget);
    if(a.left>=0&&(b.left<0||a.last-a.first>=b.last-b.first))return search_pair(a.left,j,budget)&&search_pair(a.right,j,budget);
    return search_pair(i,b.left,budget)&&search_pair(i,b.right,budget);
}
I correction(const P &p,int depth,int target){
    if(depth<target){P a,b;divideP(p,a,b,depth%2);return correction(a,depth+1,target)+correction(b,depth+1,target);}
    V pos=p[0][0],x=scalev(5,subv(p[1][0],p[0][0])),y=scalev(5,subv(p[0][1],p[0][0]));
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        cover(pos,p[i][j]);
        if(i<5)cover(x,scalev(5,subv(p[i+1][j],p[i][j])));
        if(j<5)cover(y,scalev(5,subv(p[i][j+1],p[i][j])));
    }
    I jj=length_sq(cross3(x,y)),w=denominator(pos,pole);
    if(w.l<=0)throw 102;
    I area(jj.l>0?root(I(jj.l)).l:0,root(I(jj.h)).h);
    return area*(I(1)/sq(w)-1);
}
int run_tight(){
    ifstream in("world/initial-diameter-input.txt");
    double al,au,sl,su,oldD;int nc;in>>al>>au>>sl>>su>>oldD;for(I &v:pole){double x;in>>x;v=I(x);}in>>nc;
    vector<double> caps(nc);for(auto &c:caps)in>>c;if(!in||!(al>0&&sl>0))throw 103;
    setup();is_chart=false;auto original=loadphase(0);int n0=original.size();
    for(auto &p:original)permutation.push_back(patch(p,0));branch(0,n0);
    ofstream out("world/initial-diameter-directed-cells.txt");out<<setprecision(17);
    double best=oldD;
    for(int lev:{4,6,8}){
        vector<I> each(n0);
        #pragma omp parallel for schedule(dynamic,8)
        for(int i=0;i<n0;i++)each[i]=correction(original[i],0,lev);
        I sum{};for(I e:each)sum=sum+e;
        I scale=I(1)/root(I(1)+sum/I(al,au));sl=max(sl,scale.l);su=min(su,scale.h);
        if(!(sl<=su&&sl>0))throw 104;
        out<<"scale "<<lev<<" "<<(long long)n0*(1LL<<lev)<<" "<<sl<<" "<<su<<endl;
        for(double cap:caps){
            if(cap>=best)continue;
            double budget=sq(I(cap)/I(su)).l;
            coarse_visits=fine_visits=corner_obstructions=exhausted=0;
            bool ok=search_pair(0,0,budget);
            if(ok)best=cap;
            out<<"test "<<lev<<" "<<cap<<" "<<budget<<" "<<ok<<" "<<coarse_visits<<" "<<fine_visits
               <<" "<<corner_obstructions<<" "<<exhausted<<" "<<patches.size()<<endl;
        }
        cout<<"diameter at area refinement "<<lev<<" certified "<<setprecision(17)<<best<<" initial "<<oldD<<endl;
        if(best<=caps.back())break;
    }
    out<<"result "<<best<<" "<<sl<<" "<<su<<endl;return 0;
}
int main(){try{return run_tight();}catch(int e){cerr<<"initial diameter proof stopped "<<e<<endl;return e;}}
'''


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    bank=json.loads((p/old.OUT).read_text());prev=json.loads((p/base.previous.OUT).read_text())
    with np.load(p/base.previous.PAR,allow_pickle=False) as z:
        coeff=z['coefficients'];den=int(z['denominator']);idx=base.select_row(prev,coeff);C=coeff[idx]
    with np.load(p/old.PAR,allow_pickle=False) as z:
        if int(z['source'])!=old.ID or int(z['denominator'])!=old.DEN:raise ValueError('wrong field bank')
        ctrl=z['control'];keys=z['keys'].tolist();nodes=z['nodes'];anchors=z['anchors'];shape=z['shape']
    if not bank['finished'] or keys!=bank['keys'] or np.any(ctrl[:,0]) or not prev['finished'] or den!=base.first.DEN:
        raise ValueError('incomplete coframe or a changed initial field')
    row=prev['measurements'][idx];D=float(row['D_upper'])
    full=old.restore(p);T,actual,controls,fam,*_=full[0][0][0][0]
    if not np.array_equal(actual,C) or any(x['D_upper']!=D or not x['initial_unchanged'] for x in bank['endpoint']):
        raise ValueError('another physical initial image')
    q=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz')
    old_pole=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')['coeff'][0]
    if np.any(old_pole) or not np.array_equal(q['predictors'][:,6:].reshape(-1,5,3,3)[0,0],np.eye(3)):
        raise ArithmeticError('canonical initial phase changed')
    ranges={}
    for path in p.glob('all-area-controls-*.txt'):
        for line in path.read_text().splitlines():
            v=list(map(float,line.split()));ranges[int(v[0])]=v
    sides=np.asarray(bank['spectra']);ratio=np.asarray(bank['geometry']);ids=bank['finalists']
    useful=[i for i in ids if i and any(sides[i,k].max()<sides[0,k].max()-1e-8 for k in (0,1))]
    cuts=[np.nextafter(D/max(1.,ratio[i].max())*(1.-2e-7),0.) for i in useful]
    caps=sorted(set([D*.99998,D*.9995,D*.999,D*.998,*[v for v in cuts if D*.992<v<D]]),reverse=True)
    with (out/'initial-diameter-input.txt').open('w') as f:
        print(*ranges[0][7:9],*row['scale_bounds'][:2],D,*(C[0]/den),len(caps),*caps,file=f)
    stem=spline.CPP.replace('int main(int argc,char**argv){','int inherited_space_main(int argc,char**argv){')
    stem=stem.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    part=endpoints.CPP.split('void coverleaf',1)[0]
    Path('certify_initial_diameter.cpp').write_text(stem+part+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off','-fno-fast-math','certify_initial_diameter.cpp','-o','certify_initial_diameter'],check=True)
    subprocess.run(['./certify_initial_diameter'],check=True)
    table=(out/'initial-diameter-directed-cells.txt').read_text().splitlines()
    last=table[-1].split();newD=float(last[1]);scale=list(map(float,last[2:]))
    if last[0]!='result' or newD>D or newD<bank['endpoint'][0]['D_lower']:raise ArithmeticError('inconsistent diameter')
    multiplier=np.nextafter(newD/D,np.inf)
    revised=np.nextafter(ratio*multiplier,np.inf)
    ok=[i for i in useful if revised[i].max()<1.]
    picked=[min((i for i in ok if sides[i,k].max()<sides[0,k].max()-1e-8),key=lambda i:sides[i,k].max(),default=None) for k in (0,1)]
    S=dict(finished=True,input=INPUT,zip=ZIP,initial_pole=C[0].tolist(),pole_denominator=den,scale=scale,
           old_D_upper=D,D_upper=newD,D_lower=bank['endpoint'][0]['D_lower'],certificate=table,
           grid=bank['grid'],finalists=ids,geometry=revised[ids].tolist(),spectra=sides[ids].tolist(),selected=picked,
           original_geometry=ratio[ids].tolist(),endpoint=[bank['endpoint'][i] for i in ids])
    (out/OUT).write_text(json.dumps(S))
    ps=list(dict.fromkeys([0]+[i for i in picked if i is not None]))
    fields=[np.zeros_like(ctrl[0]) if i==0 else np.rint(ctrl[keys[i][0]]/keys[i][1]).astype(np.int64) for i in ps]
    np.savez_compressed(out/PAR,source=INPUT,picks=ps,control=fields,denominator=old.DEN,nodes=nodes,shape=shape,anchors=anchors)
    print('shared true initial diameter and already attained coframe worlds',D,newD,scale,ps,[(i,keys[i],sides[i].tolist(),revised[i].tolist(),bank['endpoint'][i]) for i in ps],flush=True)


if __name__=='__main__':main()
