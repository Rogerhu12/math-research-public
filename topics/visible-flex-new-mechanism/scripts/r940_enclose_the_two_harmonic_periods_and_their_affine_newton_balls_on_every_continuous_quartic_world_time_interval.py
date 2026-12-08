"""Certify all-time affine Newton corrections to a single marked conformal class on a physical quintic torus."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import spline,directed_hodge,continuum_response
def inverse(a):
    n=len(a);a=[row+[F(i==j) for j in range(n)] for i,row in enumerate(a)]
    for i in range(n):
        k=next(k for k in range(i,n) if a[k][i]);a[i],a[k]=a[k],a[i]
        t=a[i][i];a[i]=[v/t for v in a[i]]
        for k in range(n):
            if k!=i:
                t=a[k][i];a[k]=[v-t*w for v,w in zip(a[k],a[i])]
    return [row[n:] for row in a]
def lag():
    x=[F(j,4) for j in range(5)]
    mat=inverse([[comb(4,k)*u**k*(1-u)**(4-k) for k in range(5)] for u in x])
    row=lambda a:'{'+','.join('I(%d)/%d'%(v.numerator,v.denominator) for v in a)+'}'
    return 'I cvt[5][5]={'+','.join(map(row,mat))+'};'
BODY=r'''
using M3=array<array<I,3>,3>;using TB=array<array<M3,2>,5>;
M3 L[5]; TB A[5]; I omega;
V map2(const M3&a,const V&x,const M3&b,const V&y){
 V z{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)z[i]=z[i]+a[i][j]*x[j]+b[i][j]*y[j];return z;
}
void bern(){
 const int bin[5]={1,4,6,4,1};omega=0;
 for(int i=0;i<256;i++){
    I u=I(i,i+1)/256,p=1;for(int j=0;j<5;j++)p=p*(u-I(j)/4);
    omega=I(max(omega.h,mag(p)));
 }
 for(int h=0;h<=4;h++)for(int k=0;k<=4;k++)for(int i=0;i<2;i++)for(auto &v:A[h][k][i])v={};
 // The two arguments to map2 are the first surface and the difference of endpoint surfaces.
 for(int k=0;k<5;k++)for(int j=0;j<5;j++)for(int u=0;u<3;u++)for(int v=0;v<3;v++){
   A[0][k][0][u][v]=A[0][k][0][u][v]+cvt[k][j]*L[j][u][v];
   A[0][k][1][u][v]=A[0][k][1][u][v]+cvt[k][j]*(I(j)/4)*L[j][u][v];
 }
 for(int h=1;h<=4;h++)for(int k=0;k<=4-h;k++)for(int b=0;b<2;b++)for(int u=0;u<3;u++)for(int v=0;v<3;v++)
   A[h][k][b][u][v]=I(5-h)/h*(A[h-1][k+1][b][u][v]-A[h-1][k][b][u][v]);
}
JetVector taylor_time(const Net&a,const Net&d){
    V x=a.range(),y=d.range();JetVector out{};
    for(int h=0;h<=4;h++){
       V v=map2(A[h][0][0],x,A[h][0][1],y);
       for(int k=1;k<=4-h;k++)cover(v,map2(A[h][k][0],x,A[h][k][1],y));
       for(int k=0;k<3;k++)out[k].a[h]=v[k];
    }return out;
}
template<class C> array<C,11> compute(const array<C,3>&x,const array<C,3>&y,I dx,I dy){
    array<C,3> a{},b{};a[0]=C(dx);b[1]=C(dy);return evaluate(x,y,a,b);
}
using Output=array<Eleven,6>;
Output piece(const P&w,const P&d,I dx,I dy,int dep){
    Output ret{};int axis=dep%2;
    try{
       Net ww(w),dd(d),wx=ww.derivative(0),wy=ww.derivative(1),ddx=dd.derivative(0),ddy=dd.derivative(1);
       auto tm=compute(taylor_time(wx,ddx),taylor_time(wy,ddy),dx,dy);
       for(int k=0;k<11;k++)ret[5][k]=I(omega.h)*I(mag(tm[k].a[5]));
       I peano=I(331776)/(I(9)*40320*40320); double biggest=0,score[2]{};
       for(int j=0;j<5;j++){
          P p;M3 B=L[j];for(auto&r:B)for(auto&v:r)v=v*(I(j)/4);
          for(int h=0;h<6;h++)for(int k=0;k<6;k++)p[h][k]=map2(L[j],w[h][k],B,d[h][k]);
          Net pp(p),x=pp.derivative(0),y=pp.derivative(1);
          auto gx=compute(series(x,0),series(y,0),dx,dy),gy=compute(series(x,1),series(y,1),dx,dy);
          auto X=at_nodes(x),Y=at_nodes(y); Eleven err{};
          for(int k=0;k<11;k++){double ex=mag(gx[k].a[8]),ey=mag(gy[k].a[8]);
             score[0]=max(score[0],ex);score[1]=max(score[1],ey);err[k]=peano*(I(ex)+I(ey));biggest=max(biggest,err[k].h);}
          for(int u=0;u<4;u++)for(int v=0;v<4;v++){
             auto z=compute(X[u][v],Y[u][v],dx,dy);
             for(int k=0;k<11;k++)ret[j][k]=ret[j][k]+weights[u]*weights[v]*z[k];
          }
          for(int k=0;k<11;k++)ret[j][k]=ret[j][k]+I(-err[k].h,err[k].h);
       }
       axis=score[0]>score[1]?0:1;
       if(biggest<ldexp(2.e-11,-dep)||dep>=10){leaves++;return ret;}
    }catch(int v){if(v!=1||dep>=12)throw;}
    P wl,wh,dl,dh;divideP(w,wl,wh,axis);divideP(d,dl,dh,axis);
    if(axis==0)dx=dx/2;else dy=dy/2;
    auto lo=piece(wl,dl,dx,dy,dep+1),hi=piece(wh,dh,dx,dy,dep+1);
    for(int j=0;j<6;j++)for(int k=0;k<11;k++)lo[j][k]=lo[j][k]+hi[j][k];return lo;
}
int run(int first,int last){
    setup();gauss_setup();ifstream in("previous/canonical-period-world-slabs.txt");if(!in)throw 72;
    ofstream out("world/quartic-period-integrals-"+to_string(first)+".txt");out<<setprecision(17);cout<<setprecision(17);
    vector<P>x,w;int j;double z;
    while(in>>j){
       in>>indices[0]>>indices[1];in>>z;proxy[0][0]=I(z);in>>z;proxy[0][1]=proxy[1][0]=I(z);in>>z;proxy[1][1]=I(z);
       for(auto &q:L)for(auto &r:q)for(auto &v:r){in>>z;v=I(z);}if(!in)throw 70;
       if(j<first||j>=last)continue;
       if(x.empty())x=loadphase(j);w=loadphase(j+1);bern();Output sum{};leaves=0;
       for(int i=0;i<n*m;i++){P d;for(int a=0;a<6;a++)for(int b=0;b<6;b++)d[a][b]=subv(w[i][a][b],x[i][a][b]);
            auto r=piece(x[i],d,I(1)/n,I(1)/m,0);
            for(int l=0;l<6;l++)for(int k=0;k<11;k++)sum[l][k]=sum[l][k]+r[l][k];}
       out<<j<<" "<<leaves<<" "<<indices[0]<<" "<<indices[1];
       for(auto &t:sum)for(auto v:t)out<<" "<<v.l<<" "<<v.h;out<<"\n";out.flush();
       cout<<"complete continuous quartic physical integral "<<j<<" "<<leaves<<" maximum temporal energy remainders "<<sum[5][0].h<<" "<<sum[5][1].h<<" "<<sum[5][9].h<<endl;
       x.swap(w);
    }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::run(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"quartic interval failure "<<e<<endl;return e;}}
'''
def main():
    o=Path('world');o.mkdir(exist_ok=True)
    base=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89')
    base=base.replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    base=base.replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
    a=directed_hodge.SOURCE
    b=a[:a.index('array<Series,3> energy_series')]+a[a.index('I nodes[4]'):a.index('Measure gauss(')]
    q=continuum_response.BODY;q=q[:q.index('using N4=')]
    Path('quarticproof.cpp').write_text(base+b+q+lag()+BODY)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','quarticproof.cpp','-o','quarticproof'],check=True)
    k=len(np.loadtxt('previous/canonical-period-world-slabs.txt'));half=(k+1)//2
    with ThreadPoolExecutor(2) as ex:
        jobs=[ex.submit(subprocess.run,['./quarticproof',str(lo),str(hi)],check=True) for lo,hi in [(0,half),(half,k)]]
        for job in jobs:job.result()
    print('complete continuous physical quartics directed',k,'natural knot intervals',flush=True)
if __name__=='__main__':main()
