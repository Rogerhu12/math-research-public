"""Enclose first through third material derivatives on every full-time quartic patch for intrinsic reach transfer."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
import numpy as np
import spline,quarticproof

BODY=r'''
using MatPair=array<M3,2>;
using Clock=array<MatPair,5>;
V range_derivative(P p,int dx,int dy,I sx,I sy){
    int nu=6,nv=6;
    for(int h=0;h<dx;h++){
        for(int i=0;i<nu-1;i++)for(int j=0;j<nv;j++)
            p[i][j]=scalev(I(nu-1)*sx,subv(p[i+1][j],p[i][j]));
        nu--;
    }
    for(int h=0;h<dy;h++){
        for(int i=0;i<nu;i++)for(int j=0;j<nv-1;j++)
            p[i][j]=scalev(I(nv-1)*sy,subv(p[i][j+1],p[i][j]));
        nv--;
    }
    V v=p[0][0];for(int i=0;i<nu;i++)for(int j=0;j<nv;j++)cover(v,p[i][j]);return v;
}
V time_hull(const Clock& c,V x,V d){
    V a=map2(c[0][0],x,c[0][1],d);
    for(int k=1;k<5;k++)cover(a,map2(c[k][0],x,c[k][1],d));return a;
}
void half_clock(Clock c,Clock& lo,Clock& hi){
    for(int h=0;h<5;h++){
        lo[h]=c[0];hi[4-h]=c[4-h];
        for(int j=0;j<4-h;j++)for(int e=0;e<2;e++)for(int r=0;r<3;r++)for(int s=0;s<3;s++)
            c[j][e][r][s]=(c[j][e][r][s]+c[j+1][e][r][s])/2;
    }
}
double sqrt_upper(I q){return q.h>0?root(I(q.h)).h:0.;}
long long visits,openbox;double rawmu,crossmin,rawmax[4];
void piece(const P& x,const P& d,const Clock& c,int dx,int dy,int depth){
    visits++;I sx=I(n)*I(1<<dx),sy=I(m)*I(1<<dy);
    auto bound=[&](int i,int j){return time_hull(c,range_derivative(x,i,j,sx,sy),range_derivative(d,i,j,sx,sy));};
    V u=bound(1,0),v=bound(0,1);I cv=length_sq(cross3(u,v)), sum=length_sq(u)+length_sq(v);
    double clo=cv.l>0?root(I(cv.l)).l:0.;double thi=sum.h>0?root(I(sum.h)).h:0.;
    if(clo>.015 && thi>0){
        rawmu=min(rawmu,(I(clo)/I(thi)).l);crossmin=min(crossmin,clo);
        rawmax[1]=max(rawmax[1],thi);
        for(int total:{0,2,3})for(int a=0;a<=total;a++)rawmax[total]=max(rawmax[total],sqrt_upper(length_sq(bound(a,total-a))));
        return;
    }
    if(depth>=21){openbox++;return;}
    if(depth%3==2){Clock a,b;half_clock(c,a,b);piece(x,d,a,dx,dy,depth+1);piece(x,d,b,dx,dy,depth+1);return;}
    int dim=depth%3;P xl,xr,dl,dr;divideP(x,xl,xr,dim);divideP(d,dl,dr,dim);
    piece(xl,dl,c,dx+(dim==0),dy+(dim==1),depth+1);piece(xr,dr,c,dx+(dim==0),dy+(dim==1),depth+1);
}
int execute(int lo,int hi){
    setup();ifstream file("previous/canonical-period-world-slabs.txt");if(!file)throw 75;
    ofstream out("world/whole-third-order-quartic-chart-"+to_string(lo)+".txt");out<<setprecision(17);
    vector<P>x,y;int j,i1,i2;double z;
    while(file>>j>>i1>>i2){
        for(int i=0;i<3;i++)file>>z;
        for(auto &q:L)for(auto &r:q)for(auto &v:r){file>>z;v=I(z);}if(!file)throw 76;
        if(j<lo||j>=hi)continue;
        if(x.empty())x=loadphase(j);y=loadphase(j+1);bern();Clock c;
        for(int k=0;k<5;k++)c[k]=A[0][k];
        visits=openbox=0;rawmu=crossmin=1e300;for(double &a:rawmax)a=0.;
        for(int i=0;i<n*m;i++){
            P d;for(int a=0;a<6;a++)for(int b=0;b<6;b++)d[a][b]=subv(y[i][a][b],x[i][a][b]);
            piece(x[i],d,c,0,0,0);
        }
        out<<j<<" "<<visits<<" "<<openbox<<" "<<rawmu<<" "<<crossmin;
        for(auto a:rawmax)out<<" "<<a;out<<"\n";out.flush();x.swap(y);
    }
    return 0;
}
int main(int argc,char**argv){try{return execute(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"quartic third-order material bound "<<e<<endl;return e;}}
'''
def main():
    p=Path('world');p.mkdir(exist_ok=True)
    src=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin').replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
    src+=quarticproof.lag()+quarticproof.BODY[:quarticproof.BODY.index('JetVector taylor_time')]+BODY
    Path('third.cpp').write_text(src)
    subprocess.run(['g++','-std=c++17','-O3','-ffp-contract=off','-fno-fast-math','third.cpp','-o','third'],check=True)
    with ThreadPoolExecutor(2) as ex:
        jobs=[ex.submit(subprocess.run,['./third',str(a),str(b)],check=True) for a,b in ((0,38),(38,75))]
        for j in jobs:j.result()
    a=np.vstack([np.loadtxt(f) for f in sorted(p.glob('whole-third-order-quartic-chart-*.txt'))])
    assert sorted(a[:,0])==list(range(75))
    report=dict(slabs=len(a),visits=int(a[:,1].sum()),open=int(a[:,2].sum()),least_singular=float(a[:,3].min()),
                cross=float(a[:,4].min()),upper_by_order=a[:,5:].max(0).tolist())
    print('directed whole quartic third-order physical chart',report,flush=True)
    (p/'whole-quartic-third-order-physical-chart.json').write_text(json.dumps(report))
    if report['open']:raise ArithmeticError('material lower singular-value remainder')
if __name__=='__main__':main()
