"""Resume the exact-period focal cover at its retained addresses with a local contraction radius."""
from pathlib import Path
from fractions import Fraction as F
from concurrent.futures import ThreadPoolExecutor
import json,subprocess
import numpy as np
import quarticarea,exact_focal as base
from fullcheck import B,plusroot
from quarticproof import inverse
from math import comb
EXTRA=r'''
I r_reject;
I centre_focal_test(const DomainPatch&p,I threshold){
    int c5[6]={1,5,10,10,5,1},c4[5]={1,4,6,4,1};Deriv w[36],v{};V X{};
    for(int m=0;m<5;m++){net6(p.s[m],w);for(int i=0;i<36;i++){
        I a=I(c4[m]*c5[i/6]*c5[i%6])/16384;
        for(int j=0;j<5;j++)v.v[j]=addv(v.v[j],scalev(a,w[i].v[j]));
        X=addv(X,scalev(a,p.s[m][i/6][i%6]));
    }}
    V C=cross3(v.v[0],v.v[1]);I j=length_sq(C);if(j.l<=0)return I(-1,1);
    V N=scalev(I(1)/root(j),C),b=scalev(.5,addv(p.b0,p.b1)),wd=scalev(2,subv(scalev(length_sq(b),X),b));
    I ell=dot3(wd,N),D=1-2*dot3(X,b)+length_sq(X)*length_sq(b);
    I g0=length_sq(v.v[0]),g1=dot3(v.v[0],v.v[1]),g2=length_sq(v.v[1]);
    I determinant[2];
    for(int i=0;i<2;i++){
        I sign=i?-1:1,f=threshold+sign*ell;
        I u=f*g0+sign*D*dot3(N,v.v[2]),m=f*g1+sign*D*dot3(N,v.v[3]),z=f*g2+sign*D*dot3(N,v.v[4]);
        determinant[i]=(u*z-sq(m))/(g0*g2);
        if(u.h<0||z.h<0)return I(-1);
    }
    return I(min(determinant[0].l,determinant[1].l),min(determinant[0].h,determinant[1].h));
}
long long visited,yes,robust_midpoint,actual_midpoint,remaining;
ofstream partial;
void retry(const DomainPatch&p,int phase,int tile,string addr,int depth,int &fuel){
    visited++;fuel++;V X=p.s[0][0][0],b=p.b0;cover(b,p.b1);
    for(auto &w:p.s)for(auto &row:w)for(auto v:row)cover(X,v);
    auto q=correlated(p,X,b);if(q.pass){yes++;return;}
    if(centre_focal_test(p,rgoal).h<0){
        robust_midpoint++;bool exclude=centre_focal_test(p,r_reject).h<0;
        if(exclude)actual_midpoint++;
        partial<<phase<<" "<<tile<<" "<<addr<<" "<<(exclude?"violates_D0_lower":"needs_true_correction")<<"\n";return;
    }
    if(depth>=12||fuel>=450){remaining++;partial<<phase<<" "<<tile<<" "<<addr<<" refine\n";return;}
    DomainPatch l,h;divide_domain(p,l,h,q.split);retry(l,phase,tile,addr+char(48+2*q.split),depth+1,fuel);
    retry(h,phase,tile,addr+char(49+2*q.split),depth+1,fuel);
}
int continuation(int lo,int hi){
    setup();ifstream in("world/focal-local-clock.txt"),all("world/focal-original-addresses.txt");
    if(!in||!all)throw 111;
    using A=pair<int,string>;map<int,vector<A>> tickets;int ph,tile;string addr;
    while(all>>ph>>tile>>addr){if(ph>=lo&&ph<hi)tickets[ph].push_back({tile,addr});}
    ofstream log("world/resolved-corrected-focal-"+to_string(lo)+".txt");partial.open("world/still-open-corrected-focal-"+to_string(lo)+".txt");
    int raw,j,last=-1;double r0,r1,t0,t1,d;vector<P>x,y;long long nold=0;
    while(in>>j>>raw>>r0>>r1>>t0>>t1){
        for(auto &q:L)for(auto &r:q)for(auto &v:r){in>>d;v=I(d);}
        V b0,b1;for(auto&v:b0){in>>d;v=I(d);}for(auto&v:b1){in>>d;v=I(d);}
        in>>d;rgoal=I(d);in>>d;r_reject=I(d);if(!in)throw 112;
        if(tickets[j].empty())continue;
        if(last!=raw){if(last+1==raw&&!y.empty())x.swap(y);else x=loadphase(raw);y=loadphase(raw+1);last=raw;}
        bern();local_coeff((I(t0)-I(r0))/(I(r1)-I(r0)),(I(t1)-I(r0))/(I(r1)-I(r0)));
        int oldtile=-1;DomainPatch orig;visited=yes=robust_midpoint=actual_midpoint=remaining=0;
        for(const A &a:tickets[j]){
            int id=a.first;if(id!=oldtile){orig.b0=b0;orig.b1=b1;
                for(int i=0;i<6;i++)for(int k=0;k<6;k++){
                    V w=x[id][i][k],u=subv(y[id][i][k],w);
                    for(int t=0;t<5;t++)orig.s[t][i][k]=map2(localmat[t][0],w,localmat[t][1],u);
                }oldtile=id;
            }
            DomainPatch cut=orig;if(a.second[0]!='s')throw 123;
            for(char key:a.second.substr(1)){int v=key-48;if(v<0||v>=6)throw 124;
                DomainPatch l,h;divide_domain(cut,l,h,v/2);cut=v%2?h:l;
            }
            int fuel=0;retry(cut,j,id,a.second,0,fuel);nold++;
        }
        log<<j<<" "<<tickets[j].size()<<" "<<visited<<" "<<yes<<" "<<robust_midpoint<<" "<<actual_midpoint<<" "<<remaining<<"\n";log.flush();
        cout<<"remaining complete physical focal checks "<<j<<" "<<tickets[j].size()<<" "<<robust_midpoint<<" "<<actual_midpoint<<" "<<remaining<<endl;
    }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::continuation(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<e<<endl;return e;}}
'''
def floorfloat(x):
    a=float(x)
    return float(np.nextafter(a,-np.inf)) if F(a)>x else a
def ceilfloat(x):
    a=float(x)
    return float(np.nextafter(a,np.inf)) if F(a)<x else a
def prepare():
    n=quarticarea.prepare();out=Path('world');p=Path('previous')
    A={}
    for f in p.glob('all-area-controls-*.txt'):
        for l in f.read_text().splitlines():
            x=l.split();assert int(x[0]) not in A
            A[int(x[0])]=(x,[B(F(float(x[i])),F(float(x[i+1]))) for i in range(7,len(x),2)])
    h=json.loads((p/'every-physical-time-period-newton-ball-and-remaining-addresses.json').read_text());assert not h[-1]
    R={j: F(float(np.nextafter(r,np.inf)))/(2*(1-F(float(np.nextafter(q,np.inf))))) for j,k,d,nu,eta,r,q in h[1] if k==d==0}
    assert len(R)==75 and len(A)==n
    source=np.loadtxt(out/'full-conformal-original-intervals.txt');original=np.loadtxt(p/'full-focal-clock-controls.txt')
    inv=inverse([[comb(4,k)*F(i,4)**k*(1-F(i,4))**(4-k) for k in range(5)] for i in range(5)])
    A0=A[0][1][0];rows=[]
    for i,line in enumerate(source):
        x,y=A[i];co=[sum((j[k]*row for k,row in enumerate(y[:5])),B(0)) for j in inv]
        lo=min(a.lo for a in co)-y[-1].hi;hi=max(a.hi for a in co)+y[-1].hi
        delta=plusroot(5)*R[int(line[1])];b=F(float(x[6]));M=F(float(x[5]));beta=b*M;eps=beta*delta/(1-beta)
        cmax=(1+eps)**2*(1+delta)/(1-delta)**2;cmin=(1-eps)**2*(1-delta)/(1+delta)**2
        add=2*b*b*delta*M+2*b*(1+beta)*(2*delta/(1-delta)+max(cmax-1,1-cmin))
        sl=(1-eps)**2/((1+delta)*plusroot(hi/A0.lo));su=plusroot(A0.hi/lo)*(1+eps)**2/(1-delta)
        allow=(sl/F(266501,10**6)-add)/cmax
        # A separate exact initial material-pair lower bound gives D0>2.66362, independent of this chosen upper cap.
        reject=(su/F(266362,10**6)+add)/cmin
        rows.append(np.r_[line,max(original[i,-1],floorfloat(allow)),ceilfloat(reject)])
    np.savetxt(out/'focal-local-clock.txt',rows,fmt='%.17g')
    t=[l for f in p.glob('remaining-exact-period-focal-*.txt') for l in f.read_text().splitlines()]
    assert len(t)==34215 and len(set(t))==len(t)
    (out/'focal-original-addresses.txt').write_text('\n'.join(t)+'\n')
    return n
def main():
    n=prepare();Path('remainingfocal.cpp').write_text(quarticarea.prefix()+base.EXTRA[:base.EXTRA.index('int run(int lo,int hi)')]+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','remainingfocal.cpp','-o','remainingfocal'],check=True)
    with ThreadPoolExecutor(2) as ex:
        ff=[ex.submit(subprocess.run,['./remainingfocal',str(a),str(b)],check=True) for a,b in [(0,(n+1)//2),((n+1)//2,n)]]
        for x in ff:x.result()
    q=np.vstack([np.atleast_2d(np.loadtxt(f)) for f in Path('world').glob('resolved-corrected-focal-*.txt')]);assert q[:,1].sum()==34215
    print('entire retained focal cover with exact period-domain corrections',q[:,1:].sum(0).tolist(),flush=True)
if __name__=='__main__':main()
