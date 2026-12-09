"""Refine only the remaining first-slab focal subtrees using correlated true area change and a new conformal control-cage diameter."""
import io,json,zipfile,subprocess
from pathlib import Path
import numpy as np
from flint import arb,ctx
from cover_released_conformal import source,edit
from conformal_weighted_area import actual,DEN
from true_diameter_cage import radius_of_cage
from correlated_start_area import relative_area,cube_times,NSEG
from forward_bounds import I
from constant_area_parallel_repair import report

def compressed(R):
    groups={}
    for row in R:
        key=tuple(map(int,row[:6]));groups.setdefault(key,set()).add(tuple(map(int,row[6:])))
    total=[]
    for key,nodes in groups.items():
        for lev in range(max(l for l,_ in nodes),0,-1):
            for l,c in sorted(x for x in nodes if x[0]==lev and x[1]%2==0):
                if (l,c+1) in nodes:
                    nodes.remove((l,c));nodes.remove((l,c+1));nodes.add((l-1,c//8))
        total.extend((*key,l,c) for l,c in sorted(nodes))
    return np.asarray(sorted(total),dtype=np.int64)

CPP=r'''
int current_row=-1,extra_level=0;long long extra_code=0;
struct Target{long long rn,c[6];};Target bins[256];
void step(Net&q,int axis,int side,int&td,long long&ti){
    Net l,h;bisect(q,l,h,axis);q=side?h:l;if(axis==2){td++;ti=2*ti+side;}
}
void replay_path(Net&q,int level,long long code,int&td,long long&ti,bool only_time){
    for(int j=level-1;j>=0;j--){int digit=only_time?int((code>>j)&1):int((code>>(3*j))&7);
        if(digit>=6)throw runtime_error("wrong address");
        step(q,only_time?2:digit/2,digit%2,td,ti);}
}
void enter(const Net&q,int tile,int td,long long ti,int lev,long long addr){
    if(td<8){Net l,h;bisect(q,l,h,2);enter(l,tile,td+1,ti*2,lev+1,addr*2);enter(h,tile,td+1,ti*2+1,lev+1,addr*2+1);return;}
    const auto &b=bins[ti>>(td-8)];if(b.rn<=0)throw runtime_error("missing required correlated bin");
    for(int j=0;j<3;j++)par[j]=I(ldexp(double(b.c[j]),-45),ldexp(double(b.c[j+3]),-45));
    r=I(ldexp(double(b.rn),-42));extra_level=lev;extra_code=addr;int dep[3]={0,0,0},fuel=0;
    stablechase(q,dep,0,tile,0,0,fuel);
}
int main(){
    setup();is_chart=false;auto x=loadphase(0),y=loadphase(1);
    int k;ifstream cf("correl-bins.txt");
    while(cf>>k){cf>>bins[k].rn;for(auto &v:bins[k].c)cf>>v;if(!cf)throw runtime_error("incomplete bins");}
    ifstream f("compressed-open.txt");frem.open("world/focal-subtrees-after-relative-initial-area.txt");
    int phase,tile,l0,l1,l2,prev=-1,old_l0=-1,old_l1=-1;long long c0,c1,c2,old_c0=-1,old_c1=-1;
    Net initial,parent;int t0;long long ti0;
    while(f>>phase>>tile>>l0>>c0>>l1>>c1>>l2>>c2){
        current_row++;if(phase!=0)throw runtime_error("unexpected late slab");
        if(tile!=prev){initial=net(x[tile],y[tile]);prev=tile;old_l0=-1;}
        if(old_l0!=l0||old_c0!=c0||old_l1!=l1||old_c1!=c1){parent=initial;t0=0;ti0=0;
            replay_path(parent,l0,c0,t0,ti0,false);replay_path(parent,l1,c1,t0,ti0,true);
            old_l0=l0;old_l1=l1;old_c0=c0;old_c1=c1;}
        Net q=parent;int td=t0;long long ti=ti0;replay_path(q,l2,c2,td,ti,false);
        enter(q,tile,td,ti,0,0);
    }
    ofstream o("world/correlated-first-slab-final-numbers.txt");
    o<<current_row+1<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<"\n";
    cout<<"true correlated initial focal remainder "<<current_row+1<<" "<<fvisit<<" "<<fleft<<endl;
}
'''
def main():
    ctx.prec=188;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual()
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        files=[s for s in z.namelist() if Path(s).name=='remaining-two-clock-restricted-focal-cells.txt']
        if len(files)!=1:raise ValueError('parent archive member')
        R=np.loadtxt(io.BytesIO(z.read(files[0])),dtype=np.int64,ndmin=2)
    if R.shape!=(470914,8) or np.any(R[:,0]!=0):raise ValueError('wrong last focal remainder')
    cg=compressed(R);lo,hi=cube_times(cg);cover=np.zeros(NSEG+1,dtype=int)
    np.add.at(cover,np.floor(NSEG*lo).astype(int),1);np.add.at(cover,np.ceil(NSEG*hi).astype(int),-1)
    use=np.flatnonzero(np.cumsum(cover)[:-1])
    b=I(maps['centers'][0].astype(float)/int(maps['denominator']))
    cap,cages=radius_of_cage(K[0],b,DEN,proof['raw_diameter'])
    print('remaining subtrees and active physical time bins',len(cg),len(use),use.tolist(),flush=True)
    bins,relative=relative_area(K,ts,maps,proof,use,cap,o)
    np.savetxt('correl-bins.txt',bins,fmt='%d');np.savetxt('compressed-open.txt',cg,fmt='%d')
    np.savez_compressed(o/'actual_correlated_start_focal_cells_and_area_ratios.npz',
            merged=cg,time_bins=bins,relative=np.asarray(relative))
    before=json.loads((p/'actual_physical_point_curvatures_in_only_the_five_unresolved_conformal_torus_time_slabs.json').read_text())
    Dlo=arb(before['true_raw_diameter_lower'])
    test=[]
    for item in before['all_checked']:
        if int(item['phase'])!=0:continue
        from fractions import Fraction
        h=Fraction(item['blend']);idx=min(NSEG-1,int(h*NSEG));found=[v for v in relative if v[0]==idx]
        if not found:continue
        # Relative lower is written to binary64; include the adjacent lower
        # value before using it as a rigorous true-point obstruction.
        low=arb(np.nextafter(found[0][1],-np.inf))
        val=(Dlo*arb(item['raw_curvature'])*low.sqrt()/10).lower()
        test.append([item['time'],item['coordinates'],str(val)])
    fail=any(arb(a[-1])>1 for a in test)
    if not fail:
        pre=source().rsplit('int main(int argc,char**argv){',1)[0]
        pre=edit(pre,'ofstream frem;','extern int current_row,extra_level;extern long long extra_code;ofstream frem;')
        pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=15||fuel>=3200)')
        pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_row<<" "<<extra_level<<" "<<extra_code<<" "<<level<<" "<<addr')
        Path('relative-focal.cpp').write_text(pre+CPP)
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','relative-focal.cpp','-o','relative-focal'],check=True)
        bank=o/'world-time-spline-sites.bin';(K[:2].astype('<f8')/DEN).tofile(bank)
        try:subprocess.run(['./relative-focal'],check=True)
        finally:bank.unlink(missing_ok=True)
        nums=np.loadtxt(o/'correlated-first-slab-final-numbers.txt',dtype=np.int64).tolist()
        if nums[0]!=len(cg):raise ArithmeticError('incomplete reduced domain')
    else:nums=[]
    print('sharp conformal diameter, correlated point lower, directed residual',str(cap),max(test,key=lambda x:float(arb(x[-1]).mid())) if test else None,nums,flush=True)
    report(o,'tight_true_initial_conformal_diameter_and_correlated_area_focal_bounds_on_the_last_saved_torus_slab.json',
            dict(initial_cells=len(R),merged=len(cg),active_bins=use.tolist(),diameter=str(cap),cages=cages,
                 correlated_true_points=test,strict_counterexample=bool(fail),counts=nums))
if __name__=='__main__':main()
