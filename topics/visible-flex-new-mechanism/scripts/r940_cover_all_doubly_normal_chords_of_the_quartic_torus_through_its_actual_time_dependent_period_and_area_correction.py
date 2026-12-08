"""Check remote double normals of the same corrected and scaled physical quartic family."""
from pathlib import Path
import numpy as np
import json,subprocess
from fractions import Fraction as F
from math import comb
from concurrent.futures import ThreadPoolExecutor
import quarticarea,quarticproof,exact_focal as cf,pairs,inject
from fullcheck import B,plusroot
from quarticproof import inverse
EXTRA=r'''
V cb;I delta,sc_lo,sc_hi,rho,bi;
long long visited,faraway,notnormal,nearby,openleft,finevisits;
struct Region{double xmin,xmax,ymin,ymax;};
double size_up(V v){I q=length_sq(v);return q.h<=0?0:root(I(q.h)).h;}
I fat(I c,double e){return c+I(-e,e);}
V fatten(V x,double e){for(I &v:x)v=fat(v,e);return x;}
I scalar_den(V x){return 1-2*dot3(cb,x)+length_sq(cb)*length_sq(x);}
double s_upper(V x,V t){return (I(size_up(x))*I(size_up(t))).h;}
bool side(V x,V dx,V t,I dd){
    // dx=y-x. This is minus half the true squared chord derivative, after positive factors are removed.
    V ax=fatten(x,(delta*size_up(x)).h),at=fatten(t,(delta*size_up(t)).h);
    I den=scalar_den(ax);
    I av=fat(dot3(dx,t),((2+delta)*delta*s_upper(dx,t)).h);
    I dv=dot3(subv(scalev(length_sq(cb),ax),cb),at);
    I q=den*av+dd*dv;return q.l>0||q.h<0;
}
int exclude(const SpatialBounds&a,const SpatialBounds&b){
    V d=subv(b.x,a.x);
    I dd=length_sq(d)*I(sq(1-delta).l,sq(1+delta).h);
    V ax=fatten(a.x,(delta*size_up(a.x)).h),ay=fatten(b.x,(delta*size_up(b.x)).h);
    I as=scalar_den(ax),bs=scalar_den(ay);
    if((sq(sc_lo)*dd).l>(sq(2*rho)*as*bs).h)return 1;
    if(side(a.x,d,a.u,dd)||side(a.x,d,a.v,dd))return 2;
    V e=scalev(-1,d);if(side(b.x,e,b.u,dd)||side(b.x,e,b.v,dd))return 2;
    return 0;
}
bool short_path(const Block&a,const Block&b){
    auto [x,w]=shortest(a.i,a.ni,b.i,b.ni,n);auto [y,h]=shortest(a.j,a.nj,b.j,b.nj,m);
    if(w>16||h>16)return false;
    int i=0,j=0;while((2<<i)<=w)i++;while((2<<j)<=h)j++;
    UV v=tab[i][j][x*m+y];
    for(int s:{x,wrap(x+w-(1<<i),n)})for(int t:{y,wrap(y+h-(1<<j),m)})v=uvunion(v,tab[i][j][s*m+t]);
    // Absolute increments of the straight lifted material segment are <=w,h.
    // The positive scalar bi is the proved global upper bound |b| sup|A Y| on this time slab.
    I upper=sc_hi*(1+delta)*(w*I(size_up(v[0]))+h*I(size_up(v[1])))/sq(1-bi);
    return upper.h<(I(3141592653589793LL/1.e15-2e-15)*rho).l;
}
ofstream leftovers;
void deep_pair(const Tile&a,const Tile&b,int phase,int ia,int ib,int depth,string addr,int&work){
    finevisits++;work++;auto A=enclosure(a),B=enclosure(b);int sign=exclude(A,B);
    if(sign){if(sign==1)faraway++;else notnormal++;return;}
    if(depth>=14||work>=420){openleft++;leftovers<<phase<<" "<<ia<<" "<<ib<<" "<<addr<<"\n";return;}
    double ds[5]={component_width(A.u),component_width(A.v),component_width(B.u),component_width(B.v),max(clocksize(a),clocksize(b))};
    int k=max_element(ds,ds+5)-ds;
    Tile l,h,L,H;
    if(k==4){cut(a,l,h,2);cut(b,L,H,2);deep_pair(l,L,phase,ia,ib,depth+1,addr+"8",work);deep_pair(h,H,phase,ia,ib,depth+1,addr+"9",work);}
    else if(k<2){cut(a,l,h,k);deep_pair(l,b,phase,ia,ib,depth+1,addr+char(48+2*k),work);deep_pair(h,b,phase,ia,ib,depth+1,addr+char(49+2*k),work);}
    else{cut(b,l,h,k-2);deep_pair(a,l,phase,ia,ib,depth+1,addr+char(48+2*k),work);deep_pair(a,h,phase,ia,ib,depth+1,addr+char(49+2*k),work);}
}
void visit_pair(int i,int j,int t){
    visited++;auto &A=hier[i],&B=hier[j];
    if(i!=j){int s=exclude(A.a,B.a);if(s){if(s==1)faraway++;else notnormal++;return;}}
    if(short_path(A,B)){nearby++;return;}
    if(A.left<0&&B.left<0){int p=A.i*m+A.j,q=B.i*m+B.j,steps=0;deep_pair(all[p],all[q],t,p,q,0,"s",steps);return;}
    if(i==j){visit_pair(A.left,A.left,t);visit_pair(A.left,A.right,t);visit_pair(A.right,A.right,t);return;}
    auto width=[](V x){double d=0.;for(I a:x)d=max(d,a.h-a.l);return d;};
    if(A.left>=0&&(B.left<0||width(A.a.x)>=width(B.a.x))){visit_pair(A.left,j,t);visit_pair(A.right,j,t);}
    else{visit_pair(i,B.left,t);visit_pair(i,B.right,t);}
}
int double_normals(int lo,int hi){
    setup();ifstream in("world/actual-normal-clock.txt");if(!in)throw 76;
    ofstream out("world/full-double-normal-slab-"+to_string(lo)+".txt");leftovers.open("world/open-double-normal-"+to_string(lo)+".txt");
    int phase,slab,last=-1;double s0,s1,t0,t1,d;vector<P>xx,yy;
    rho=I(266501)/1000000;
    while(in>>phase>>slab>>s0>>s1>>t0>>t1){
        for(auto &q:L)for(auto &r:q)for(auto &v:r){in>>d;v=I(d);}
        V b0,b1;for(auto&v:b0){in>>d;v=I(d);}for(auto&v:b1){in>>d;v=I(d);}
        in>>d;delta=I(d);in>>d;sc_lo=I(d);in>>d;sc_hi=I(d);in>>d;bi=I(d);
        if(!in)throw 77;if(phase<lo||phase>=hi)continue;
        cb=b0;cover(cb,b1);
        if(slab!=last){if(last+1==slab&&!yy.empty())xx.swap(yy);else xx=loadphase(slab);yy=loadphase(slab+1);last=slab;}
        bern();local_coeff((I(t0)-I(s0))/(I(s1)-I(s0)),(I(t1)-I(s0))/(I(s1)-I(s0)));
        visited=faraway=notnormal=nearby=openleft=finevisits=0;
        tiles.resize(n*m);all.resize(n*m);hier.clear();
        for(int i=0;i<n*m;i++){for(int u=0;u<6;u++)for(int v=0;v<6;v++){
            V X=xx[i][u][v],D=subv(yy[i][u][v],X);
            for(int k=0;k<5;k++)all[i].time[k][u][v]=map2(localmat[k][0],X,localmat[k][1],D);}
            tiles[i]=enclosure(all[i]);}
        window_table();hierarchy(0,0,n,m);visit_pair(0,0,phase);
        out<<phase<<" "<<visited<<" "<<faraway<<" "<<notnormal<<" "<<nearby<<" "<<finevisits<<" "<<openleft<<"\n";out.flush();
        cout<<"new quartic double normal bound "<<phase<<" "<<visited<<" "<<nearby<<" "<<openleft<<endl;
    }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::double_normals(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<e<<endl;return e;}}
'''
def outward(a,side):
    x=float(a)
    return float(np.nextafter(x,np.inf if side>0 else -np.inf)) if side*(F(x)-a)<0 else x
def setup_data():
    n=quarticarea.prepare();p=Path('previous');w=Path('world');A={}
    for f in p.glob('all-area-controls-*.txt'):
        for line in f.read_text().splitlines():
            x=line.split();A[int(x[0])]=[x,[B(F(float(x[k])),F(float(x[k+1]))) for k in range(7,len(x),2)]]
    h=json.loads((p/'every-physical-time-period-newton-ball-and-remaining-addresses.json').read_text())
    R={j:F(float(np.nextafter(r,np.inf)))/(2*(1-F(float(np.nextafter(q,np.inf))))) for j,k,d,nu,eta,r,q in h[1] if k==d==0}
    assert len(R)==75 and len(A)==n
    src=np.loadtxt(w/'full-conformal-original-intervals.txt');inv=inverse([[comb(4,k)*F(i,4)**k*(1-F(i,4))**(4-k) for k in range(5)] for i in range(5)])
    A0=A[0][1][0];rows=[]
    for i,line in enumerate(src):
        x,ys=A[i];co=[sum((w*a for w,a in zip(j,ys[:5])),B(0)) for j in inv]
        lo=min(a.lo for a in co)-ys[-1].hi;hi=max(a.hi for a in co)+ys[-1].hi
        delta=plusroot(5)*R[int(line[1])];beta=F(float(x[5]))*F(float(x[6]));eps=beta*delta/(1-beta)
        sl=(1-eps)**2/((1+delta)*plusroot(hi/A0.lo));su=plusroot(A0.hi/lo)*(1+eps)**2/(1-delta)
        rows.append(np.r_[line,outward(delta,1),outward(sl,-1),outward(su,1),outward(beta*(1+delta),1)])
    np.savetxt(w/'actual-normal-clock.txt',rows,fmt='%.17g');return n
def main():
    n=setup_data()
    helper=pairs.EXTRA[pairs.EXTRA.index('struct SpatialBounds'):pairs.EXTRA.index('bool near_pair(')]
    tiles=inject.BODY[:inject.BODY.index('ofstream leftover;')].replace('long long localok,boxok,unresolved_hits,nodes,fines;double worldbound;','')
    clock=cf.EXTRA[cf.EXTRA.index('M3 localmat'):cf.EXTRA.index('void divide_domain(')]
    Path('truepairs.cpp').write_text(quarticarea.prefix()+helper+tiles+clock+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','truepairs.cpp','-o','truepairs'],check=True)
    with ThreadPoolExecutor(2) as ex:
        ff=[ex.submit(subprocess.run,['./truepairs',str(a),str(b)],check=True) for a,b in [(0,(n+1)//2),((n+1)//2,n)]]
        for z in ff:z.result()
    a=np.vstack([np.atleast_2d(np.loadtxt(f)) for f in Path('world').glob('full-double-normal-slab-*.txt')]);assert len(a)==n
    print('all space and time double-normal constraints with the true isoperiodic correction',a[:,1:].sum(0).tolist(),flush=True)
if __name__=='__main__':main()
