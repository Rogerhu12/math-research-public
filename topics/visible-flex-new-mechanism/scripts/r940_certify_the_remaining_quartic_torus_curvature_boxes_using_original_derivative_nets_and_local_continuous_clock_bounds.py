"""Continue just the open physical focal boxes with stable original derivative nets and local area bounds."""
from pathlib import Path
import json,subprocess
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
from math import comb
import numpy as np
import quarticarea,exact_focal
from quarticproof import inverse
from fullcheck import B,plusroot,split
from focal_tail import floorfloat

CPP=r'''
struct Stable {
    Deriv w[180];V pos[180],b0,b1;
    double lo=0.,hi=1.;
};
I local_bound[128];
long long tested=0,cleared=0,open_count=0;
ofstream pending;
Stable make_original(const P &x,const P &y,V b0,V b1){
    Stable p;p.b0=b0;p.b1=b1;
    for(int t=0;t<5;t++){
        P q;
        for(int a=0;a<6;a++)for(int b=0;b<6;b++){
            V xx=x[a][b],d=subv(y[a][b],xx);q[a][b]=map2(localmat[t][0],xx,localmat[t][1],d);
            p.pos[36*t+6*a+b]=q[a][b];
        }
        net6(q,p.w+36*t);
    }
    return p;
}
void split_stable(const Stable &p,Stable &l,Stable &h,int d){
    l.lo=h.lo=p.lo;l.hi=h.hi=p.hi;l.b0=h.b0=p.b0;l.b1=h.b1=p.b1;
    if(d==2){l.hi=h.lo=(p.lo+p.hi)*.5;l.b1=h.b0=scalev(.5,addv(p.b0,p.b1));}
    int step=d==2?36:(d==0?6:1),n=d==2?5:6;
    for(int i=0;i<180;i++){
        if((i/step)%n!=0)continue;
        for(int k=0;k<6;k++){V v[6];for(int j=0;j<n;j++)v[j]=k==5?p.pos[i+j*step]:p.w[i+j*step].v[k];
            for(int dep=0;dep<n;dep++){
                int a=i+dep*step,b=i+(n-1-dep)*step;
                if(k==5){l.pos[a]=v[0];h.pos[b]=v[n-1-dep];}
                else{l.w[a].v[k]=v[0];h.w[b].v[k]=v[n-1-dep];}
                for(int j=0;j+1<n-dep;j++)v[j]=scalev(.5,addv(v[j],v[j+1]));
            }
        }
    }
}
void verify(const Stable&p,int phase,int id,const string &addr,int depth,int &fuel){
    tested++;fuel++;
    int a=max(0,min(127,int(p.lo*128))),b=max(0,min(127,int(ceil(p.hi*128))-1));
    double minr=1e100,maxr=0;for(int j=a;j<=b;j++){minr=min(minr,local_bound[j].l);maxr=max(maxr,local_bound[j].h);}
    rgoal=I(minr);V xx=p.pos[0],bb=p.b0;cover(bb,p.b1);
    array<V,5> w;for(int k=0;k<5;k++)w[k]=p.w[0].v[k];
    for(int j=1;j<180;j++){cover(xx,p.pos[j]);for(int k=0;k<5;k++)cover(w[k],p.w[j].v[k]);}
    if(test_focal(w,xx,bb)){cleared++;return;}
    auto result=stable_correlated(p.w,xx,bb);if(result.pass){cleared++;return;}
    if(depth>=21||fuel>=1600){
        pending<<phase<<" "<<id<<" "<<addr<<" "<<minr<<" "<<result.lower<<"\n";open_count++;return;
    }
    int axis=result.split;
    if(p.hi-p.lo>1./64&&(maxr-minr>.0005||depth%4==1))axis=2;
    Stable l,h;split_stable(p,l,h,axis);
    verify(l,phase,id,addr+char(48+2*axis),depth+1,fuel);
    verify(h,phase,id,addr+char(49+2*axis),depth+1,fuel);
}
void follow(const Stable&p,int phase,int id,const vector<string>&v,int lo,int hi,int depth){
    if(lo>=hi)return;
    if(v[lo].size()==size_t(depth)){
        if(lo+1!=hi)throw 53;int fuel=0;verify(p,phase,id,v[lo],0,fuel);return;
    }
    int k=v[lo][depth]-48,axis=k/2;if(axis<0||axis>2)throw 54;
    int mid=lo;
    while(mid<hi&&(v[mid][depth]-48)==2*axis)mid++;
    for(int j=mid;j<hi;j++)if(v[j][depth]-48!=2*axis+1)throw 55;
    Stable l,h;split_stable(p,l,h,axis);
    if(lo<mid)follow(l,phase,id,v,lo,mid,depth+1);
    if(mid<hi)follow(h,phase,id,v,mid,hi,depth+1);
}
int run_remaining(int parity){
    setup();ifstream rows("world/world-local-focal-clock.txt"),s("world/only-open-original-roots.txt");if(!rows||!s)throw 51;
    map<int,map<int,vector<string>>> tickets;int ph,id;string addr;
    while(s>>ph>>id>>addr)if(ph%2==parity)tickets[ph][id].push_back(addr);
    ofstream stats("world/stable-focal-counts-"+to_string(parity)+".txt");pending.open("world/stable-focal-left-"+to_string(parity)+".txt");
    stats<<setprecision(17);pending<<setprecision(17);int raw,last=-1;double r0,r1,t0,t1,d;
    vector<P>x,y;
    while(rows>>ph>>raw>>r0>>r1>>t0>>t1){
        for(auto&q:L)for(auto&r:q)for(auto &v:r){rows>>d;v=I(d);}V b0,b1;for(auto&v:b0){rows>>d;v=I(d);}for(auto&v:b1){rows>>d;v=I(d);}
        for(auto &v:local_bound){rows>>d;v=I(d);}if(!rows)throw 52;
        if(!tickets.count(ph))continue;if(raw!=last){if(raw==last+1&&!y.empty())x.swap(y);else x=loadphase(raw);y=loadphase(raw+1);last=raw;}
        bern();local_coeff((I(t0)-I(r0))/(I(r1)-I(r0)),(I(t1)-I(r0))/(I(r1)-I(r0)));
        tested=cleared=open_count=0;int nold=0;
        for(auto &[tile,all]:tickets[ph]){sort(all.begin(),all.end());nold+=all.size();Stable orig=make_original(x[tile],y[tile],b0,b1);
            follow(orig,ph,tile,all,0,all.size(),1);}
        stats<<ph<<" "<<nold<<" "<<tested<<" "<<cleared<<" "<<open_count<<"\n";stats.flush();
        cout<<"original differential focal cover "<<ph<<" "<<nold<<" "<<tested<<" "<<cleared<<" "<<open_count<<endl;
    }return 0;
}}
int main(int argc,char**argv){try{return marked_energy::run_remaining(stoi(argv[1]));}catch(int i){cerr<<i<<endl;return i;}}
'''


def select_unfinished(p,w):
    original={}
    for f in p.glob('remaining-exact-period-focal-*.txt'):
        for line in f.read_text().splitlines():
            ph,i,addr=line.split();original.setdefault((ph,i),set()).add(addr)
    assert sum(map(len,original.values()))==34215
    retained=set();count=0
    for f in p.glob('still-open-corrected-focal-*.txt'):
        with f.open() as src:
            for line in src:
                ph,i,addr,kind=line.split();possible=original[(ph,i)]
                while addr not in possible:
                    addr=addr[:-1]
                    if not addr:raise ArithmeticError('unrecognized retained subdivision')
                retained.add((int(ph),int(i),addr));count+=1
    assert count==6252102+7714
    (w/'only-open-original-roots.txt').write_text(''.join(f'{t} {i} {a}\n' for t,i,a in sorted(retained)))
    return len(retained)


def main():
    quarticarea.prepare();w=Path('world');p=Path('previous');total=select_unfinished(p,w)
    A={int(x[0]):x for f in p.glob('all-area-controls-*.txt') for x in map(str.split,f.read_text().splitlines())}
    assert len(A)==107
    obj=json.loads((p/'every-physical-time-period-newton-ball-and-remaining-addresses.json').read_text());assert not obj[-1]
    radii={j:F(float(np.nextafter(r,np.inf)))/(2*(1-F(float(np.nextafter(q,np.inf))))) for j,k,d,nu,eta,r,q in obj[1] if k==d==0}
    inv=inverse([[comb(4,k)*F(i,4)**k*(1-F(i,4))**(4-k) for k in range(5)] for i in range(5)])
    A0=F(float(A[0][7]));lines=[]
    for line in (w/'full-conformal-original-intervals.txt').read_text().splitlines():
        j=int(float(line.split()[0]));row=A[j];a=[B(F(float(row[i])),F(float(row[i+1]))) for i in range(7,len(row),2)]
        co=[sum((v*aa for v,aa in zip(rr,a[:5])),B(0)) for rr in inv]
        m=F(float(row[5]));b=F(float(row[6]));delta=plusroot(5)*radii[int(row[1])];beta=b*m;e=beta*delta/(1-beta)
        cmax=(1+e)**2*(1+delta)/(1-delta)**2;cmin=(1-e)**2*(1-delta)/(1+delta)**2
        add=2*b*b*delta*m+2*b*(1+beta)*(2*delta/(1-delta)+max(cmax-1,1-cmin))
        intervals=[co]
        for _ in range(7):intervals=[v for x in intervals for v in split(x)]
        bounds=[]
        for y in intervals:
            area=max(q.hi for q in y)+a[5].hi
            scale=(1-e)**2/((1+delta)*plusroot(area/A0))
            bounds.append(format(floorfloat((scale/F(266501,10**6)-add)/cmax),'.17g'))
        lines.append(line+' '+' '.join(bounds))
    (w/'world-local-focal-clock.txt').write_text('\n'.join(lines)+'\n')
    head=exact_focal.EXTRA[:exact_focal.EXTRA.index('void chase_focal(')]
    original=head[head.index('Decision correlated('):]
    start=original.index('int choose[6]')
    stable='Decision stable_correlated(const Deriv *W,V pos,V bb_){Deriv z{};'+original[start:]
    cpp=w/'registered-stable-differentials.cpp';cpp.write_text(quarticarea.prefix()+head+stable+CPP)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math',str(cpp),'-I.','-o','stablefocal'],check=True)
    with ThreadPoolExecutor(2) as pool:
        jobs=[pool.submit(subprocess.run,['./stablefocal',str(k)],check=True) for k in (0,1)]
        for job in jobs:job.result()
    rows=np.vstack([np.atleast_2d(np.loadtxt(f)) for f in w.glob('stable-focal-counts-*.txt')])
    assert int(rows[:,1].sum())==total
    print('remaining addresses using original derivative nets and continuous local scale',rows[:,1:].sum(0).tolist(),flush=True)
if __name__=='__main__':main()
