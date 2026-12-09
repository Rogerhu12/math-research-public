"""Refine the true b-clock where its smoothstep image clusters and retain only the actual boxes left by the covariance pass."""
from fractions import Fraction as F
from pathlib import Path
import io,json,subprocess,zipfile
import numpy as np
from flint import ctx,arb
from conformal_weight_covariance import integrate
from telescoping_second_slab import segment_box
from covariance_slab_verdict import centers
from cover_released_conformal import source,edit
from verify_selected_anisotropic_world import actual_selected
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

def rectangular(rows,tail):
    """The last two pure-time segments have binary addresses; general segments use axis/side octal digits."""
    r=rows[tail[:,0]];n=len(r);out=np.zeros((n,7),np.int64);out[:,0]=r[:,1]
    for level,code,time_only in [(r[:,2],r[:,3],False),(r[:,4],r[:,5],True),(r[:,6],r[:,7],False),
                                  (tail[:,1],tail[:,2],True),(tail[:,3],tail[:,4],False)]:
        for j in range(int(max(level))):
            active=level>j;d=(code>>((1 if time_only else 3)*np.maximum(0,level-1-j)))&(1 if time_only else 7)
            if not time_only and np.any(d[active]>5):raise ValueError('invalid residual spatial code')
            for axis in ((2,) if time_only else (0,1,2)):
                pick=active if time_only else active&(d//2==axis);k=1+2*axis
                out[pick,k]+=1;out[pick,k+1]=2*out[pick,k+1]+(d[pick]&1)
    pieces={tuple(map(int,v)) for v in out}
    if len(pieces)!=len(out):raise ValueError('duplicate input contact boxes')
    den=int((out[:,1]+out[:,3]+out[:,5]).max())
    def volume(P):return sum(1<<(den-z[1]-z[3]-z[5]) for z in P)
    old=volume(pieces)
    while True:
        count=len(pieces)
        for k in (1,3,5):
            for z in sorted(pieces,key=lambda x:-x[k]):
                if z not in pieces or z[k]==0 or z[k+1]&1:continue
                oth=list(z);oth[k+1]+=1;oth=tuple(oth)
                if oth in pieces:
                    pieces.remove(z);pieces.remove(oth)
                    par=list(z);par[k]-=1;par[k+1]//=2;par=tuple(par)
                    if par in pieces:raise ArithmeticError('overlapping input')
                    pieces.add(par)
        if len(pieces)==count:break
    if volume(pieces)!=old:raise ArithmeticError('material-time volume')
    return np.asarray(sorted(pieces),dtype=np.int64)

DRIVER=r'''
struct Entry{long long rn,c[6];};map<pair<int,long long>,Entry> boxes;
void cutdir(Net&q,int a,int lev,long long z){
    for(int j=lev-1;j>=0;j--){Net lo,hi;bisect(q,lo,hi,a);q=((z>>j)&1)?hi:lo;}
}
void price_piece(const Net&q,int tile,int td,long long ti){
    int d=td;long long i=ti;
    while(d>=0){
        auto v=boxes.find({d,i});
        if(v!=boxes.end()){
            const auto&b=v->second;for(int j=0;j<3;j++)par[j]=I(ldexp(double(b.c[j]),-45),ldexp(double(b.c[j+3]),-45));
            r=I(ldexp(double(b.rn),-42));int dep[3]={0,0,0},fuel=0;segment_depth=td;segment_index=ti;
            stablechase(q,dep,0,tile,0,0,fuel);return;
        }
        --d;i>>=1;
    }
    if(td>=22)throw runtime_error("missing actual clock segment");
    Net a,b;bisect(q,a,b,2);price_piece(a,tile,td+1,2*ti);price_piece(b,tile,td+1,2*ti+1);
}
int main(){
    setup();is_chart=false;auto x=loadphase(0),y=loadphase(1);
    ifstream t("joint-clock-area-bounds.txt");int d;long long i;
    while(t>>d>>i){Entry b;t>>b.rn;for(auto&v:b.c)t>>v;if(!t||b.rn<=0)throw runtime_error("clock area");boxes[{d,i}]=b;}
    ifstream f("joint-clock-rectangles.txt");frem.open("world/remaining-clock-matched-rectangles.txt");
    int tile,dx,dy,dt,prev=-1;long long ix,iy,it;Net initial;
    while(f>>tile>>dx>>ix>>dy>>iy>>dt>>it){if(tile!=prev){initial=net(x[tile],y[tile]);prev=tile;}
        Net q=initial;cutdir(q,0,dx,ix);cutdir(q,1,dy,iy);cutdir(q,2,dt,it);
        price_piece(q,tile,dt,it);++current_rect;
    }
    if(!f.eof())throw runtime_error("rectangle stream");
    ofstream o("world/final-clock-matched-interior-curvature-counts.txt");
    o<<current_rect<<" "<<fvisit<<" "<<fastpass<<" "<<affpass<<" "<<fleft<<"\n";
}
'''

def main():
    ctx.prec=192;o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    K,ts,maps,proof=actual_selected()
    z=np.load(p/'fresh_weighted_area_covariance_bins_and_unchanged_subtrees.npz')
    r0=z['merged'];previous={int(v[0]):v for v in z['bins']}
    with zipfile.ZipFile(Path('..')/'saved.zip') as ar:
        names={Path(v).name:v for v in ar.namelist()}
        tail=np.loadtxt(io.BytesIO(ar.read(names['focal-subtrees-after-relative-initial-area.txt'])),dtype=np.int64,ndmin=2)
        rec=json.loads(ar.read(names['actual_second_slab_weighted_area_covariance_and_separate_true_focal_verdict.json']))
    if len(tail)!=rec['counts'][-1] or rec['counts'][0]!=len(r0) or np.any(r0[:,0]!=1):raise ValueError('incorrect incoming contact set')
    pieces=rectangular(r0,tail)
    used=set()
    for dt,it in pieces[:,5:7]:
        d,j=int(dt),int(it)
        if d>=8:used.add(j>>(d-8))
        else:used.update(range(j<<(8-d),(j+1)<<(8-d)))
    if not used.issubset(previous):raise ArithmeticError('received parent area bins')
    cache={}
    def box(d,i):
        if (d,i) not in cache:
            cache[d,i]=segment_box(ts,1,F(i,2**d),F(i+1,2**d),maps)
        return cache[d,i]
    def partition(tol):
        pending=[(8,i) for i in sorted(used)];out=[]
        while pending:
            d,i=pending.pop();v=box(d,i);w=max(v[j+3]-v[j] for j in range(3))/2**45
            if d<10 or (w>tol and d<21):pending.extend(((d+1,2*i),(d+1,2*i+1)))
            else:out.append((d,i))
        return sorted(out)
    tol=.00018
    for _ in range(9):
        times=partition(tol)
        if len(times)<=224:break
        tol*=1.55
    print('true unresolved box compression and matched clock partition',len(tail),len(pieces),len(times),max(d for d,i in times),tol,flush=True)
    boxes={j:box(d,i) for j,(d,i) in enumerate(times)}
    pairs={j:(i/2**d,(i+1)/2**d) for j,(d,i) in enumerate(times)}
    volumes=integrate(K,ts,maps,list(boxes),boxes,divisions=4,blend_intervals=pairs)
    def av(v):return arb(float(v.l)).union(arb(float(v.h)))
    reference=av(volumes[-1]);cap=arb(rec['raw_cap']).upper();entries=[]
    for j,(d,i) in enumerate(times):
        a=av(volumes[j])/reference;v=(cap*a.upper().sqrt()/10).upper();n=int(np.ceil(float(v)*2**42))+2
        if arb(n)/2**42<v:raise ArithmeticError('upward integer radius')
        entries.append([d,i,min(n,int(previous[i>>(d-8)][1])),*boxes[j]])
    np.savetxt('joint-clock-area-bounds.txt',entries,fmt='%d');np.savetxt('joint-clock-rectangles.txt',pieces,fmt='%d')
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','int current_rect=0,segment_depth=0;long long segment_index=0;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=13||fuel>=1800)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_rect<<" "<<segment_depth<<" "<<segment_index<<" "<<level<<" "<<addr')
    Path('matched.cpp').write_text('#include <map>\n'+pre+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','matched.cpp','-o','matched'],check=True)
    bank=o/'world-time-spline-sites.bin';(K[1:3].astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./matched'],check=True)
    finally:bank.unlink(missing_ok=True)
    counts=np.loadtxt(o/'final-clock-matched-interior-curvature-counts.txt',ndmin=1,dtype=np.int64)
    if counts[0]!=len(pieces):raise ArithmeticError('incomplete residual replay')
    np.savez_compressed(o/'clock_matched_last_quadratic_torus_focal_contact_rectangles.npz',pieces=pieces,entries=np.asarray(entries))
    print('actual second slab after physical-clock adaptation',counts.tolist(),flush=True)
    report(o,'actual_quadratic_torus_final_curvature_contacts_with_adaptive_physical_clock.json',
           dict(input=len(tail),merged=len(pieces),times=len(times),max_blend_depth=max(d for d,i in times),counts=counts.tolist(),initial_area=str(reference)))
if __name__=='__main__':main()
