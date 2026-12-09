"""Continue the retained focal addresses with a blend-local physical radius.

Every retained address is a prefix in the directed binary splitting tree.
The two old time intervals are the only ones loaded. Previously accepted
curvature leaves and all distinct-foot pairs receive no new test.
"""
from pathlib import Path
import subprocess
import numpy as np
from flint import arb,ctx
from reprice_specific_failed_trial_contacts_and_area import known,ab
from certify_dynamic_full_step import strings,NET
from direct_positive_harmonic_torus import DEN,direct_diameter
from constant_area_parallel_repair import report

PART=r'''
struct Tail{int depth;long long address;};
int phase_id,tile_id,original_depth,extra_budget;
long long original_address,visits,accepted,remaining;
long long bins[2][128];
double rnum,rden;
ofstream residual;
void restrict_radius(double a,double b){
    int l=max(0,min(127,int(floor(a*128))));
    int h=max(l,min(127,int(ceil(b*128))-1));
    long long lo=bins[phase_id][l];for(int i=l+1;i<=h;i++)lo=min(lo,bins[phase_id][i]);
    r=I(rnum)*I(4294967296.)/(I(rden)*I(10)*I(double(lo)));radius_upper=r.h;
}
void boundary(const Net&p,double a,double b,int dep,int local,long long address){
    visits++;extra_budget++;restrict_radius(a,b);array<V,5> w=p.z[0][0][0];double span[3]={0,0,0};
    for(int e=0;e<2;e++)for(int i=0;i<=5;i++)for(int j=0;j<=5;j++)for(int k=0;k<5;k++){
        auto &v=p.z[e][i][j][k];cover(w[k],v);
        for(int l=0;l<3;l++){
            double m=k<2?1.:12.;
            if(i==0)span[0]=max(span[0],m*abs(mid(v[l])-mid(p.z[e][5][j][k][l])));
            if(j==0)span[1]=max(span[1],m*abs(mid(v[l])-mid(p.z[e][i][5][k][l])));
            if(e==0)span[2]=max(span[2],m*abs(mid(v[l])-mid(p.z[1][i][j][k][l])));
        }
    }
    if(positive(w)||affine_positive(p,w)){accepted++;return;}
    if(local>=14||extra_budget>=8000||visits>850000){
        remaining++;residual<<phase_id<<" "<<tile_id<<" "<<original_depth<<" "<<original_address<<" "<<local<<" "<<address<<"\n";return;
    }
    int d=int(max_element(span,span+3)-span);
    if(b-a>=1./16&&local%3==0)d=2;
    Net l,h;bisect(p,l,h,d);double m=.5*(a+b);
    boundary(l,a,d==2?m:b,dep+1,local+1,address*8+2*d);
    boundary(h,d==2?m:a,b,dep+1,local+1,address*8+2*d+1);
}
void replay(const Net&p,const vector<Tail>&group,int level,double a,double b){
    vector<Tail> child[6];
    for(auto w:group){
        if(w.depth==level){
            if(group.size()!=1)throw runtime_error("overlapping or duplicate retained addresses");
            original_depth=w.depth;original_address=w.address;extra_budget=0;
            boundary(p,a,b,level,0,0);return;
        }
        int code=int((w.address>>(3*(w.depth-level-1)))&7);
        if(code>=6)throw runtime_error("invalid original split");
        child[code].push_back(w);
    }
    int count=0;
    for(int d=0;d<3;d++)if(!child[2*d].empty()||!child[2*d+1].empty()){
        count++;Net lo,hi;bisect(p,lo,hi,d);double m=.5*(a+b);
        if(!child[2*d].empty())replay(lo,child[2*d],level+1,a,d==2?m:b);
        if(!child[2*d+1].empty())replay(hi,child[2*d+1],level+1,d==2?m:a,b);
    }
    if(count!=1)throw runtime_error("inconsistent old split tree");
}
int main(int argc,char**argv){
    setup();is_chart=false;rnum=stoll(argv[1]);rden=stoll(argv[2]);
    ifstream sc("phase-local-scale.txt");for(auto &row:bins)for(auto &v:row){sc>>v;if(v<=0)throw runtime_error("missing scale");}
    ifstream input("previous/remaining-full-step-focal.txt");
    map<pair<int,int>,vector<Tail>> jobs;int t,tile,level;long long address,total=0;
    while(input>>t>>tile>>level>>address){
        if(t<0||t>1||tile<0||tile>=n*m||level<0||level>16)throw runtime_error("invalid old focal domain");
        jobs[{t,tile}].push_back({level,address});total++;
    }
    if(total!=12739)throw runtime_error("different physical certificate");
    residual.open("world/remaining-blend-refined-focal-addresses.txt");ofstream cnt("world/retained-focal-refinement-counts.txt");
    for(phase_id=0;phase_id<2;phase_id++){
        early=loadphase(phase_id);late=loadphase(phase_id+1);visits=accepted=remaining=0;int saved=0;
        for(auto &kv:jobs)if(kv.first.first==phase_id){
            tile_id=kv.first.second;auto both=net(early[tile_id],late[tile_id]);
            replay(both,kv.second,0,0.,1.);saved+=kv.second.size();
        }
        cnt<<phase_id<<" "<<saved<<" "<<visits<<" "<<accepted<<" "<<remaining<<"\n";cnt.flush();residual.flush();
        cout<<"retained real focal slabs with restricted area "<<phase_id<<" "<<saved<<" "<<visits<<" "<<accepted<<" "<<remaining<<endl;
    }
}
'''
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    v=np.load(p/'full_direct_harmonic_world_simplex_with_same_certified_initial_surface_and_common_positive_tensor.npz')
    b=np.load(p/'released_initial_world_tori_and_their_exact_area_normalized_tails.npz')
    a=np.load(p/'all_world_mode_updates_of_the_changed_start_equal_area_movie_against_its_initial_metric.npz')
    h=np.load(p/'free_initial_and_terminal_world_spline_update_on_the_actual_positive_material_map.npz')
    S=np.load(p/'complete_raw_area_and_scale_of_the_selected_free_initial_world.npz')
    K,sel=known(f,v,b,a,h);dn,dd=direct_diameter(K[0]);base=arb(str(S['initial_bounds'][0]))
    old=np.loadtxt(p/'continuous-new-full-step-slab-counts.txt',ndmin=2,dtype=np.int64)
    if [dn,dd]!=S['D'].tolist() or not np.array_equal(np.flatnonzero(old[:,5]),[0,1]) or old[:,-1].sum()!=0:raise ArithmeticError('input receipts')
    vals=[]
    for j in range(2):
        A,B,C=[ab(x) for x in S['area'][j,2::2]]
        def blossom(x,y):return (1-x)*(1-y)*A+(x*(1-y)+y*(1-x))*B+x*y*C
        for m in range(128):
            x=arb(m)/128;y=arb(m+1)/128
            bound=max(z.upper() for z in (blossom(x,x),blossom(x,y),blossom(y,y)))
            local=int(((base/bound).sqrt()*2**32).lower().floor().unique_fmpz())
            vals.append(max(local,int(S['lower'][j])))
    Path('phase-local-scale.txt').write_text('\n'.join(map(str,vals))+'\n')
    (o/'world-time-spline-sites.bin').write_bytes((K[:3].astype('<f8')/DEN).tobytes())
    Path('retained.cpp').write_text('#include <map>\n'+''.join(strings())+NET+PART)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','retained.cpp','-o','retained'],check=True)
    try:subprocess.run(['./retained',str(dn),str(dd)],check=True)
    finally:(o/'world-time-spline-sites.bin').unlink(missing_ok=True)
    counts=np.loadtxt(o/'retained-focal-refinement-counts.txt',ndmin=2,dtype=np.int64)
    print('complete restricted-area replay',sel,[dn,dd],counts.tolist(),flush=True)
    report(o,'actual_two_retained_focal_slabs_with_restricted_area_scale.json',dict(step=sel,D=[dn,dd],counts=counts.tolist()))
if __name__=='__main__':main()
