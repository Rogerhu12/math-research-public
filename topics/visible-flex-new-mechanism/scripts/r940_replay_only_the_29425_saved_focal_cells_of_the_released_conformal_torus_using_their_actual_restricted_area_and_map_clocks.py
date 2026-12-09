"""Replay only the previously unresolved focal addresses with localized conformal parameters and physical area scales."""
from pathlib import Path
import io,zipfile
import subprocess
import numpy as np
from flint import ctx
from conformal_weighted_area import actual,DEN
from cover_released_conformal import source,edit
from restricted_conformal_area import refine_area,NB
from constant_area_parallel_repair import report

MAIN=r'''
long long ancestor,part;int ancestor_level,part_depth;
struct Target{long long rn,c[6];};Target bins[400][16];
void inside_bin(const Net&q,int t,int tile,int td,long long ti,int more,long long extra){
    if(td<4){
        Net l,h;bisect(q,l,h,2);inside_bin(l,t,tile,td+1,ti*2,more+1,extra*2);inside_bin(h,t,tile,td+1,ti*2+1,more+1,extra*2+1);return;
    }
    auto &bin=bins[t][ti>>(td-4)];if(bin.rn<=0)throw runtime_error("missing directed time-bin bound");
    r=I(ldexp(double(bin.rn),-42));
    for(int j=0;j<3;j++)par[j]=I(ldexp(double(bin.c[j]),-45),ldexp(double(bin.c[j+3]),-45));
    part=extra;part_depth=more;int dep[3]={0,0,0},fuel=0;stablechase(q,dep,t,tile,0,0,fuel);
}
int main(){
    setup();is_chart=false;
    ifstream b("subset-areas.txt");int t,bin;
    while(b>>t>>bin){
        auto &z=bins[t][bin];b>>z.rn;for(auto &v:z.c)b>>v;if(!b)throw runtime_error("truncated area bounds");
    }
    ifstream todo("open-old-addresses.txt");frem.open("world/remaining-two-clock-restricted-focal-cells.txt");
    ofstream stats("world/only-five-true-conformal-focal-slab-counts.txt");
    int i,lev,current=-1,prev_tile=-1,count=0;long long code;
    Net orig;
    auto flush=[&](){if(current>=0){stats<<current<<" "<<count<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<"\n";stats.flush();cout<<"true replayed conformal focal slab "<<current<<" "<<count<<" "<<fvisit<<" "<<fleft<<endl;}};
    while(todo>>t>>i>>lev>>code){
        if(t!=current){flush();early=loadphase(t);late=loadphase(t+1);current=t;prev_tile=-1;count=0;fvisit=affpass=fastpass=fleft=0;}
        if(i!=prev_tile){orig=net(early[i],late[i]);prev_tile=i;}
        Net q=orig;int td=0;long long ti=0;
        for(int j=lev-1;j>=0;j--){int dig=int((code>>(3*j))&7);if(dig>=6)throw runtime_error("bad original address");
            Net l,h;bisect(q,l,h,dig/2);q=dig%2?h:l;if(dig/2==2){td++;ti=2*ti+dig%2;}}
        ancestor=code;ancestor_level=lev;count++;
        inside_bin(q,t,i,td,ti,0,0);
    }
    flush();
}
'''
def main():
    ctx.prec=180;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual()
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        files=[s for s in ar.namelist() if Path(s).name=='remaining-full-step-focal.txt']
        if len(files)!=1:raise ArithmeticError('pinned remainder')
        data=ar.read(files[0]);old=np.loadtxt(io.BytesIO(data),dtype=np.int64,ndmin=2)
    ph=np.unique(old[:,0])
    if len(old)!=29425 or ph.tolist()!=[0,1,2,327,328]:raise ArithmeticError('incorrect parent addresses')
    cols=refine_area(K,ts,maps,proof,ph,o)
    np.savetxt('subset-areas.txt',cols,fmt='%d')
    np.savetxt(o/'actual_16_bin_area_scales_of_only_five_conformal_focal_slabs.txt',cols,fmt='%d')
    Path('open-old-addresses.txt').write_bytes(data)
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','extern long long ancestor,part;extern int ancestor_level,part_depth;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=16||fuel>=4500)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<phase<<" "<<tile<<" "<<ancestor_level<<" "<<ancestor<<" "<<part_depth<<" "<<part<<" "<<level<<" "<<addr')
    Path('focal-replay.cpp').write_text(pre+MAIN)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','focal-replay.cpp','-o','focal-replay'],check=True)
    bank=o/'world-time-spline-sites.bin';(K.astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./focal-replay'],check=True)
    finally:bank.unlink(missing_ok=True)
    rows=np.loadtxt(o/'only-five-true-conformal-focal-slab-counts.txt',dtype=np.int64,ndmin=2)
    if not np.array_equal(rows[:,0],ph) or rows[:,1].sum()!=len(old):raise ArithmeticError('replay coverage')
    report(o,'replayed_five_continuous_released_conformal_spline_focal_slabs_under_the_localized_area_and_clock_bounds.json',
           dict(from_cells=len(old),bins=NB,rows=rows.tolist(),new_visits=int(rows[:,2].sum()),remaining=int(rows[:,-1].sum())))
if __name__=='__main__':main()
