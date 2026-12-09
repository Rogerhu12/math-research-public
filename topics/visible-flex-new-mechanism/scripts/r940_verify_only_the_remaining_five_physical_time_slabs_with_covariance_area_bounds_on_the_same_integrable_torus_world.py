"""Continue the five unresolved slabs of the 429-control torus with actual matched clocks and covariance area integrals."""
from pathlib import Path
from fractions import Fraction
import json, subprocess, zipfile, shutil
import numpy as np
from flint import arb, ctx
from physical_clock_coupled_curvature_replay import DRIVER, rectangular
from conformal_weight_covariance import integrate
from telescoped_second_curvature_slab import segment_box
from registered_torus_changed_physical_proof import geometry
from cover_released_conformal import source, edit
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

GROUP = r'''
#include <cstdio>
#include <cstdlib>
#include <array>
#include <set>
#include <map>
using namespace std;
bool number(long long &v){
    int c=getchar_unlocked();
    while(c!=EOF && c<=32)c=getchar_unlocked();
    if(c==EOF)return false;
    v=0;
    do{if(c<48||c>57)abort();v=10*v+c-48;c=getchar_unlocked();}while(c>32 && c!=EOF);
    return true;
}
int main(){
    array<long long,8> v,prev{};prev[0]=-1;map<int,long long> counts;
    set<array<long long,8>> parents;
    while(number(v[0])){
        for(int j=1;j<8;++j)if(!number(v[j]))abort();
        ++counts[v[0]];
        if(v[6]>4){v[7]>>=3*(v[6]-4);v[6]=4;}
        if(v!=prev){parents.insert(v);prev=v;}
    }
    FILE*f=fopen("source-leaves-per-slab.txt","w");
    for(auto p:counts)fprintf(f,"%d %lld\n",p.first,p.second);
    fclose(f);
    for(auto &r:parents){for(auto a:r)printf("%lld ",a);putchar('\n');}
}
'''

def main():
    ctx.prec=192
    out=Path('world');out.mkdir(exist_ok=True)
    K,ts,maps,proof=geometry()
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','int current_rect=0,segment_depth=0;long long segment_index=0;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=10||fuel>=280)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_rect<<" "<<segment_depth<<" "<<segment_index<<" "<<level<<" "<<addr')
    for name,program in [('group',GROUP),('matched','#include <map>\n'+pre+DRIVER)]:
        Path(name+'.cpp').write_text(program)
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math',name+'.cpp','-o',name],check=True)
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        paths={Path(k).name:k for k in z.namelist()}
        rec=json.loads(z.read(paths['actual_selected_world_residual_focal_and_chord_covers_at_its_own_initial_diameter.json']))
        with z.open(paths['remaining-two-clock-restricted-focal-cells.txt']) as f,open('parent-supersets.txt','wb') as g:
            with subprocess.Popen(['./group'],stdin=subprocess.PIPE,stdout=g) as task:
                shutil.copyfileobj(f,task.stdin,length=4*1024*1024);task.stdin.close()
                if task.wait()!=0:raise ArithmeticError('invalid remaining cell stream')
    count=dict(np.loadtxt('source-leaves-per-slab.txt',ndmin=2,dtype=np.int64))
    expected={int(r[0]):int(r[-1]) for r in rec['focal'] if r[-1]}
    if count!=expected or list(sorted(count))!=[191,192,193,194,195]:raise ArithmeticError('unresolved leaf identity')
    fields=np.loadtxt('parent-supersets.txt',ndmin=2,dtype=np.int64)
    old=np.load(Path('previous')/'three_slab_physical_radii_and_path_replay.npz')['bins']
    rawcap=arb(rec['raw_cap']).upper();results=[];data={}
    for slab in sorted(count):
        rows=fields[fields[:,0]==slab]
        pieces=rectangular(rows,np.zeros((len(rows),5),np.int64)+np.column_stack((np.arange(len(rows)),np.zeros((len(rows),4),np.int64))))
        previous={int(r[1]):r for r in old if int(r[0])==slab}
        cache={}
        def box(d,i):
            if (d,i) not in cache:
                cache[d,i]=segment_box(ts,int(slab),Fraction(i,2**d),Fraction(i+1,2**d),maps)
            return cache[d,i]
        used=set()
        for d,i in pieces[:,5:7]:
            d=int(d);i=int(i)
            if d>=4:used.add(i>>(d-4))
            else:used.update(range(i<<(4-d),(i+1)<<(4-d)))
        def partition(tol):
            work=[(4,i) for i in sorted(used)];result=[]
            while work:
                d,i=work.pop();v=box(d,i)
                if d<6 or (d<19 and max(v[j+3]-v[j] for j in range(3))>tol*2**45):
                    work.extend(((d+1,2*i),(d+1,2*i+1)))
                else:result.append((d,i))
            return sorted(result)
        tol=.00016
        for k in range(14):
            intervals=partition(tol)
            if len(intervals)<=116:break
            tol*=1.6
        boxes={j:box(d,i) for j,(d,i) in enumerate(intervals)}
        limits={j:(i/2**d,(i+1)/2**d) for j,(d,i) in enumerate(intervals)}
        # integrate uses raw initial knot pair (K0,K0) and rows (K1,K2) for its requested physical slab.
        values=integrate(K[[0,slab,slab+1]],ts,maps,list(boxes),boxes,divisions=4,blend_intervals=limits)
        def asarb(v):return arb(float(v.l)).union(arb(float(v.h)))
        A0=asarb(values[-1]);entries=[]
        for j,(d,i) in enumerate(intervals):
            radius=(rawcap*(asarb(values[j])/A0).sqrt()/10).upper()
            n=int(np.ceil(float(radius)*2**42))+2
            if arb(n)/2**42<radius:raise ArithmeticError('unsigned upper enclosure')
            entries.append([d,i,min(n,int(previous[i>>(d-4)][2])),*boxes[j]])
        np.savetxt('joint-clock-rectangles.txt',pieces,fmt='%d')
        np.savetxt('joint-clock-area-bounds.txt',entries,fmt='%d')
        bank=out/'world-time-spline-sites.bin'
        (K[slab:slab+2].astype('<f8')/DEN).tofile(bank)
        try:subprocess.run(['./matched'],check=True)
        finally:bank.unlink(missing_ok=True)
        result=np.loadtxt(out/'final-clock-matched-interior-curvature-counts.txt',ndmin=1,dtype=np.int64)
        if result[0]!=len(pieces):raise ArithmeticError('incomplete ancestor coverage')
        tail=out/'remaining-clock-matched-rectangles.txt'
        if result[-1]:data['unresolved_'+str(slab)]=np.loadtxt(tail,ndmin=2,dtype=np.int64)
        tail.unlink(missing_ok=True)
        data['pieces_'+str(slab)]=pieces;data['bins_'+str(slab)]=np.asarray(entries)
        results.append(dict(slab=int(slab),original=int(count[slab]),parents=len(rows),rectangles=len(pieces),time_bins=len(entries),counts=result.tolist()))
        print('429 matched clock and directed area on the actual remaining contact cluster',results[-1],flush=True)
    np.savez_compressed(out/'matched_physical_clock_covariance_and_remaining_five_slab_rectangles.npz',**data)
    report(out,'five_actual_429_world_contact_slabs_after_covariance_area_and_matched_clock_refinement.json',dict(
        origin=48419427303,remaining_pairs=rec['remaining_pairs'],raw_diameter_cap=str(rawcap),slabs=results))
if __name__=='__main__':main()
