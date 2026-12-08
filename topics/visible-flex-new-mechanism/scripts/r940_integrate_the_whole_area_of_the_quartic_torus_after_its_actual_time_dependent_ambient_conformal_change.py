"""Bound the exact area scale of the physical conformal correction on each complete quartic time segment."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import subprocess
import directed_hodge,spline,quarticproof
EXTRA=r'''
I tlo,thi,stepw;V b0,b1;double xmax,bmax;long long leaves;
using Six=array<I,6>;
I sq0(I v){return sq(v);}Series sq0(Series v){return square(v);}
I sr0(I v){return root(v);}Series sr0(Series v){return rad(v);}
template<class B> B area(const array<B,3>&x,const array<B,3>&u,const array<B,3>&v,const array<B,3>&b){
 B bx{},x2{},b2{},j2{};for(int i=0;i<3;i++){
    bx=bx+b[i]*x[i];x2=x2+sq0(x[i]);b2=b2+sq0(b[i]);
    j2=j2+sq0(u[(i+1)%3]*v[(i+2)%3]-u[(i+2)%3]*v[(i+1)%3]);}
 B den=B(I(1))-bx-bx+b2*x2;return sr0(j2)/sq0(den);
}
JetVector timed(const Net&a,const Net&d){
    auto v=taylor_time(a,d);I ph=1;
    for(int h=1;h<=4;h++){ph=ph*stepw;for(int k=0;k<3;k++)v[k].a[h]=v[k].a[h]*ph;}return v;
}
M3 Bl[5][2];
void at5(){
    for(int j=0;j<5;j++)for(int h=0;h<2;h++)for(int u=0;u<3;u++)for(int v=0;v<3;v++){
        I s=tlo+(I(j)/4)*stepw;I w[5];for(int k=0;k<5;k++)w[k]=A[0][k][h][u][v];
        for(int n=4;n>0;n--)for(int k=0;k<n;k++)w[k]=w[k]*(1-s)+w[k+1]*s;
        Bl[j][h][u][v]=w[0];
    }
}
Six physical_area(const P&w,const P&d,int dep){
    Six ret{};int axis=dep%2;double score[2]{};
    try{
        Net ww(w),dd(d);auto x=timed(ww,dd),u=timed(ww.derivative(0),dd.derivative(0)),v=timed(ww.derivative(1),dd.derivative(1));
        JetVector bt{};I mm=0,bb=0;for(int k=0;k<3;k++){bt[k].a[0]=hull(b0[k],b1[k]);bt[k].a[1]=b1[k]-b0[k];mm=mm+sq(x[k].a[0]);bb=bb+sq(bt[k].a[0]);}
        xmax=max(xmax,mm.h>0?root(I(mm.h)).h:0.);bmax=max(bmax,bb.h>0?root(I(bb.h)).h:0.);
        auto at=area(x,u,v,bt);ret[5]=I(omega.h)*I(mag(at.a[5]));I peano=I(331776)/(I(9)*40320*40320);double mx=0.;
        for(int j=0;j<5;j++){
            P q;for(int i=0;i<6;i++)for(int k=0;k<6;k++)q[i][k]=map2(Bl[j][0],w[i][k],Bl[j][1],d[i][k]);
            Net f(q),fu=f.derivative(0),fv=f.derivative(1);V b;
            JetVector bs{};for(int k=0;k<3;k++){b[k]=b0[k]+(I(j)/4)*(b1[k]-b0[k]);bs[k].a[0]=b[k];}
            I err=0;for(int axis=0;axis<2;axis++){auto v=area(series(f,axis),series(fu,axis),series(fv,axis),bs);
                double e=mag(v.a[8]);score[axis]=max(score[axis],e);err=err+peano*I(e);}
            mx=max(mx,err.h);auto X=at_nodes(f),U=at_nodes(fu),Vv=at_nodes(fv);
            for(int i=0;i<4;i++)for(int k=0;k<4;k++)ret[j]=ret[j]+weights[i]*weights[k]*area(X[i][k],U[i][k],Vv[i][k],b);
            ret[j]=ret[j]+I(-err.h,err.h);
        }
        axis=score[0]>score[1]?0:1;
        if(mx<ldexp(3e-11,-dep)||dep>=10){leaves++;return ret;}
    }catch(int v){if(v!=1||dep>=12)throw;}
    P wl,wh,dl,dh;divideP(w,wl,wh,axis);divideP(d,dl,dh,axis);
    auto l=physical_area(wl,dl,dep+1),h=physical_area(wh,dh,dep+1);for(int k=0;k<6;k++)l[k]=l[k]+h[k];return l;
}
int run(int begin,int end){
 setup();gauss_setup();ifstream in("world/full-conformal-original-intervals.txt");if(!in)throw 61;
 ofstream o("world/all-area-controls-"+to_string(begin)+".txt");o<<setprecision(17);cout<<setprecision(17);
 vector<P>x,y;int old=-1,j,raw;double v;
 while(in>>j>>raw){
    double r0,r1,t0,t1;in>>r0>>r1>>t0>>t1;for(auto &q:L)for(auto &r:q)for(auto &s:r){in>>v;s=I(v);}
    for(auto &s:b0){in>>v;s=I(v);}for(auto &s:b1){in>>v;s=I(v);}if(!in)throw 64;if(j<begin||j>=end)continue;
    tlo=(I(t0)-I(r0))/(I(r1)-I(r0));thi=(I(t1)-I(r0))/(I(r1)-I(r0));stepw=(I(t1)-I(t0))/(I(r1)-I(r0));
    if(raw!=old){if(old+1==raw&&!y.empty())x.swap(y);else x=loadphase(raw);y=loadphase(raw+1);old=raw;}
    bern();at5();leaves=0;xmax=bmax=0;Six res{};
    for(int i=0;i<n*m;i++){P d;for(int h=0;h<6;h++)for(int k=0;k<6;k++)d[h][k]=subv(y[i][h][k],x[i][h][k]);
        auto a=physical_area(x[i],d,0);for(int k=0;k<6;k++)res[k]=res[k]+a[k];}
    o<<j<<" "<<raw<<" "<<t0<<" "<<t1<<" "<<leaves<<" "<<xmax<<" "<<bmax;
    for(I a:res)o<<" "<<a.l<<" "<<a.h;o<<"\n";o.flush();
    cout<<"complete actual conformal area of quartic slab "<<j<<" "<<res[0].l<<" "<<res[4].h<<" time remainder "<<res[5].h<<endl;
 }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::run(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"continuous area failure "<<e<<endl;return e;}}
'''
def prepare():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    q=np.load(p/'physical-quartic-predictor-and-intrinsic-period-data.npz');tm=q['times'];pred=q['predictors'][:,6:];b=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
    ts=b['times'];c=b['coeff'];assert np.all(np.isin(tm,ts))
    a=[]
    for j,(u,v) in enumerate(zip(ts[:-1],ts[1:])):
        k=np.searchsorted(tm,u,side='right')-1
        assert tm[k]<=u<v<=tm[k+1]
        a.append(np.r_[j,k,tm[k:k+2],u,v,pred[k],c[j,:3],c[j+1,:3]])
    np.savetxt(out/'full-conformal-original-intervals.txt',a,fmt='%.17g')
    return len(a)
def prefix():
    base=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin')
    base=base.replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
    src=directed_hodge.SOURCE
    return base+src[:src.index('array<Series,3> energy_series')]+src[src.index('I nodes[4]'):src.index('Measure gauss(')]+quarticproof.lag()+quarticproof.BODY[:quarticproof.BODY.index('template<class C>')]
def main():
    n=prepare();Path('canonicalarea.cpp').write_text(prefix()+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','canonicalarea.cpp','-o','canonicalarea'],check=True)
    with ThreadPoolExecutor(2) as ex:
       jobs=[ex.submit(subprocess.run,['./canonicalarea',str(a),str(b)],check=True) for a,b in [(0,(n+1)//2),((n+1)//2,n)]]
       for job in jobs:job.result()
    print('all continuous conformal area integrals completed',n,flush=True)
if __name__=='__main__':main()
