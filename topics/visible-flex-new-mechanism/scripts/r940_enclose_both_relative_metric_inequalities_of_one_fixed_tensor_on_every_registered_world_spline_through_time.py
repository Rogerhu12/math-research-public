"""Prove both relative Gram inequalities for one fixed tensor on the previously certified composite torus."""
from pathlib import Path
import hashlib
import subprocess
import numpy as np
import union_world
import finite_cov

CHECK=r'''
namespace registered_metric {
using joint_knot::Partition;using joint_knot::Bank;
const auto &A=joint_knot::S,&B=joint_knot::U;
struct Values {V value,ds,du; array<V,3> second;};
struct Record {Values e[2];};
using Row=array<I,2>;
struct D {V col[2];};
struct Bound {V g;Row b[2];};
vector<Values> target;vector<Record> small;
I eps;
I clipcenter(I x){return I(max(x.l,min(x.h,mid(x))));}
I unite(I a,I b,double t0,double t1){return hull((1-I(t0))*a+I(t0)*b,(1-I(t1))*a+I(t1)*b);}
V mix(V a,V b,double t0,double t1){for(int k=0;k<3;k++)a[k]=unite(a[k],b[k],t0,t1);return a;}
I width(const Partition&z,int i){return I(z.num[i+1]-z.num[i])/I(z.denom);}
I midpoint(const Partition&z,int i){return I(z.num[i]+z.num[i+1])/I(2*z.denom);}
I scalarpoint(const Partition& z,int i,int k){return I((5-k)*z.num[i]+k*z.num[i+1])/I(5*z.denom);}
void add_identity(vector<P>&p){
    for(int i=0;i<n;i++)for(int j=0;j<m;j++)for(int a=0;a<6;a++)for(int b=0;b<6;b++){
        auto &v=p[i*m+j][a][b];v[0]=v[0]+scalarpoint(A,i,a);v[1]=v[1]+scalarpoint(B,j,b);
    }
}
V central(const P&p){
    const int choose[6]={1,5,10,10,5,1}; V y{};
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)
        y=addv(y,scalev(I(choose[i]*choose[j])/1024,p[i][j]));
    return y;
}
Values record(const P&p,int i,int j){
    Values z;I s=1/width(A,i),u=1/width(B,j);z.value=central(p);
    z.ds=scalev(s,central(diffnet(p,0)));z.du=scalev(u,central(diffnet(p,1)));
    auto f=jets(p);
    z.second={scalev(s*s,f[2]),scalev(s*u,f[3]),scalev(u*u,f[4])};return z;
}
V evalval(const Values&z,I x,I y){
    V lin=addv(addv(z.value,scalev(x,z.ds)),scalev(y,z.du));
    return addv(lin,addv(addv(scalev(sq(x)/2,z.second[0]),scalev(x*y,z.second[1])),scalev(sq(y)/2,z.second[2])));
}
D evalgrad(const Values&z,I x,I y){
    return {{addv(z.ds,addv(scalev(x,z.second[0]),scalev(y,z.second[1]))),
             addv(z.du,addv(scalev(x,z.second[1]),scalev(y,z.second[2])))}};
}
// Locate using inequalities on exactly representable integers. At boundaries both neighboring records agree.
int locate_dyadic(const Partition&z,int numerator){
    static constexpr int scale=1<<22;
    long long x=numerator%scale;if(x<0)x+=scale;
    int l=0,h=z.num.size()-1;
    while(h-l>1){int j=(l+h)/2;if(x*z.denom>=(long long)z.num[j]*scale)l=j;else h=j;}
    return l;
}
struct Locus {int i,j;I x,y;};
Locus snap(double x,double y){
    static constexpr int K=1<<22;
    int a=lround(K*x),b=lround(K*y);int i=locate_dyadic(A,a),j=locate_dyadic(B,b);
    return {i,j,I(ldexp(double(a),-22)),I(ldexp(double(b),-22))};
}
I displacement(I x,const Partition&z,int i){return x-I(floor(mid(x)))-midpoint(z,i);}
V chi_at(const Locus&v,double lo,double hi){
    int k=v.i*m+v.j;auto x=displacement(v.x,A,v.i),y=displacement(v.y,B,v.j);
    return mix(evalval(small[k].e[0],x,y),evalval(small[k].e[1],x,y),lo,hi);
}
struct Part {int i;I dx;};
vector<Part> pieces(I u,const Partition&z){
    vector<Part> ret;int M=z.num.size()-1;
    if(u.h-u.l>.45) return ret;
    for(int j=floor(u.l);j<=floor(u.h);j++){
        I v=u-I(j);int i0=max(0,int(lower_bound(z.num.begin(),z.num.end(),floor((v*I(z.denom)).l))-z.num.begin())-1);
        int i1=min(M-1,int(upper_bound(z.num.begin(),z.num.end(),ceil((v*I(z.denom)).h))-z.num.begin()));
        for(int i=i0;i<=i1;i++){
            I left=I(z.num[i])/I(z.denom),right=I(z.num[i+1])/I(z.denom);
            double a=max(left.l,v.l),b=min(right.h,v.h);
            if(a<=b)ret.push_back({i,I(a,b)-midpoint(z,i)});
        }
    }
    return ret;
}
V range(const Slab&Q){V z=Q.ends[0][0][0];for(auto &p:Q.ends)for(auto &a:p)for(auto &v:a)cover(z,v);return z;}
bool local_fields(const Slab&U,double lo,double hi,Bound&out){
    auto u=range(U);Locus v=snap(mid(u[0]),mid(u[1]));double t=(lo+hi)*.5;
    for(int k=0;k<3;k++){auto b=chi_at(v,t,t);v=snap(mid(u[0])-mid(b[0]),mid(u[1])-mid(b[1]));}
    auto base=chi_at(v,lo,hi);
    Row center={v.x,v.y},dev;
    for(int i=0;i<2;i++)dev[i]=u[i]-center[i]-base[i];
    // On this previously proved field, ||D chi||_2<0.219477.
    I rr=sq(dev[0])+sq(dev[1]);double rad=(root(I(max(1e-280,rr.h)))/I(.78)).h;
    I curl=I(22)/100*I(rad);
    auto bound=[&](int i){return center[i]+both(I(-rad,rad),dev[i]+I(-curl.h,curl.h));};
    auto x=pieces(bound(0),A),y=pieces(bound(1),B);
    if(x.empty()||y.empty())return false;
    bool first=true;
    for(auto &a:x)for(auto &b:y){int k=a.i*m+b.i;auto g=evalval(target[k],a.dx,b.dx);
        D q=evalgrad(small[k].e[0],a.dx,b.dx),w=evalgrad(small[k].e[1],a.dx,b.dx);
        if(first)out.g=g;else cover(out.g,g);
        for(int i=0;i<2;i++)for(int j=0;j<2;j++){
            I val=I(i==j)+unite(q.col[j][i],w.col[j][i],lo,hi);
            out.b[i][j]=first?val:hull(out.b[i][j],val);
        }
        first=false;
    }
    return !first;
}
D firsts(const Slab&u){
    D z{};
    for(int d=0;d<2;d++){bool first=true;
        for(auto &p:u.ends)for(int i=0;i<6-(d==0);i++)for(int j=0;j<6-(d==1);j++){
            V v=scalev(5,subv(p[i+(d==0)][j+(d==1)],p[i][j]));
            if(first){z.col[d]=v;first=false;}else cover(z.col[d],v);
        }
    }return z;
}
struct MetricPair {V g,G;bool ready=false;};
bool fits(const MetricPair&pair,I level){
    if(!pair.ready)return false;
    for(bool upper:{false,true}){
        if(!upper&&level.l>=1)continue; // The two metrics are already strictly positive.
        I scale=upper?1+level:1-level;
        V r=upper?subv(scalev(scale,pair.g),pair.G):subv(pair.G,scalev(scale,pair.g));
        if(r[0].l<=0||r[2].l<=0||(r[0]*r[2]-sq(r[1])).l<=0)return false;
    }
    return true;
}
bool test(const Slab&X,const Slab&U,double t0,double t1,MetricPair&pair){
    Bound v;if(!local_fields(U,t0,t1,v))return false;
    D w=firsts(X),j=firsts(U);
    I a=j.col[0][0],b=j.col[1][0],c=j.col[0][1],d=j.col[1][1];
    I det=a*d-b*c;if(det.l<=0)return false;
    double dm=mid(a)*mid(d)-mid(b)*mid(c);
    if(!(dm>0))return false;
    V tang[2]={midvec(scalev(1/dm,subv(scalev(mid(d),midvec(w.col[0])),scalev(mid(c),midvec(w.col[1]))))),
               midvec(scalev(1/dm,subv(scalev(mid(a),midvec(w.col[1])),scalev(mid(b),midvec(w.col[0])))))};
    // Subtract an exactly fixed affine tangent times the chart, in common Bernstein controls.
    V frame[3];I len=length_sq(tang[0]);if(len.l<=0)return false;
    frame[0]=scalev(1/root(len),tang[0]);
    V normal=cross3(tang[0],tang[1]);len=length_sq(normal);if(len.l<=0)return false;
    frame[2]=scalev(1/root(len),normal);frame[1]=cross3(frame[2],frame[0]);
    auto rotate=[&](const V&v){return V{dot3(frame[0],v),dot3(frame[1],v),dot3(frame[2],v)};};
    D rem;
    for(int g=0;g<2;g++){
        bool first=true;
        for(int t=0;t<2;t++)for(int i=0;i<6-(g==0);i++)for(int h=0;h<6-(g==1);h++){
            int l=i+(g==0),s=h+(g==1);
            auto dx=subv(X.ends[t][l][s],X.ends[t][i][h]),du=subv(U.ends[t][l][s],U.ends[t][i][h]);
            V e=rotate(scalev(5,subv(subv(dx,scalev(du[0],tang[0])),scalev(du[1],tang[1]))));
            if(first){rem.col[g]=e;first=false;}else cover(rem.col[g],e);
        }
    }
    tang[0]=rotate(tang[0]);tang[1]=rotate(tang[1]);
    tang[0]=addv(tang[0],scalev(1/det,subv(scalev(d,rem.col[0]),scalev(c,rem.col[1]))));
    tang[1]=addv(tang[1],scalev(1/det,subv(scalev(a,rem.col[1]),scalev(b,rem.col[0]))));
    // A fixed material basis on this box. The nonzero determinant of this particular shear is identically one.
    double shear=mid(v.g[1])/mid(v.g[0]);
    if(!isfinite(shear))return false;
    V e=addv(scalev(v.b[0][0],tang[0]),scalev(v.b[1][0],tang[1]));
    V f=addv(scalev(v.b[0][1]-I(shear)*v.b[0][0],tang[0]),scalev(v.b[1][1]-I(shear)*v.b[1][0],tang[1]));
    I s0=v.g[0],s1=v.g[1]-I(shear)*v.g[0],s2=v.g[2]-I(2)*I(shear)*v.g[1]+sq(I(shear))*v.g[0];
    pair.g={s0,s1,s2};pair.G={length_sq(e),dot3(e,f),length_sq(f)};pair.ready=true;
    return fits(pair,eps);
}
long long ok,pending,calls,start;int worst;
ofstream left,logfile;
void chase(const Slab&x,const Slab&u,int t,int patch,double lo,double hi,array<int,3> depth,int level,long long address){
    calls++;
    MetricPair pair;
    if(test(x,u,lo,hi,pair)){ok++;return;}
    if(level>=13||calls-start>=480){
        int price=650;
        for(int z:{675,700,725,750,775,800,850,900,950,990,1001,1200,1600,2400,4000,8000,16000,32000}){
            price=z;if(fits(pair,I(z)/1000))break;price=-1;
        }
        worst=price<0?1000000000:max(worst,price);
        pending++;left<<t<<" "<<patch<<" "<<level<<" "<<address<<" "<<price<<"\n";return;
    }
    // Select a split by material variation. The first small bisections favor spatial cells.
    int d=depth[0]<=depth[1]?0:1;
    if(depth[0]+depth[1]>=4*(depth[2]+1))d=2;
    depth[d]++;Slab x0,x1,u0,u1;divideS(x,x0,x1,d);divideS(u,u0,u1,d);
    double tm=(lo+hi)*.5;
    chase(x0,u0,t,patch,lo,d==2?tm:hi,depth,level+1,8*address+2*d);
    chase(x1,u1,t,patch,d==2?tm:lo,hi,depth,level+1,8*address+2*d+1);
}
int run(int begin,int finish,int per_mille){
    setup();is_chart=false;eps=I(per_mille)/1000;
    Bank atlas("previous/registered-chart-spline-sites.bin",81,73,64),chi("world/material-control-seven.bin",8,10,6),
         G("world/target-control-two.bin",81,73,1);
    auto gg=G.evaluate(0);target.resize(n*m);small.resize(n*m);
    for(int k=0;k<n*m;k++)target[k]=record(gg[k],k/m,k%m);
    left.open("world/unresolved-common-metric-"+to_string(begin)+".txt");
    logfile.open("world/proved-common-metric-"+to_string(begin)+".txt");
    auto X0=loadphase(begin),U0=atlas.evaluate(begin),C0=chi.evaluate(begin);add_identity(U0);
    for(int t=begin;t<finish;t++){
        auto X1=loadphase(t+1),U1=atlas.evaluate(t+1),C1=chi.evaluate(t+1);add_identity(U1);
        for(int p=0;p<n*m;p++){small[p].e[0]=record(C0[p],p/m,p%m);small[p].e[1]=record(C1[p],p/m,p%m);}
        ok=pending=calls=0;worst=per_mille;
        for(int p=0;p<n*m;p++){start=calls;chase(Slab{{X0[p],X1[p]}},Slab{{U0[p],U1[p]}},t,p,0,1,{0,0,0},0,0);}
        cout<<"true fixed tensor slab "<<t<<" threshold "<<per_mille<<" accepted "<<ok<<" pending "<<pending<<" visits "<<calls<<" entire slab certified per mille (1e9 means unknown): "<<worst<<endl;
        logfile<<t<<" "<<per_mille<<" "<<ok<<" "<<pending<<" "<<calls<<" "<<worst<<"\n";logfile.flush();left.flush();
        X0=move(X1);U0=move(U1);C0=move(C1);
    }
    return 0;
}
}
int main(int argc,char**argv){return registered_metric::run(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]));}
'''

AREA=r'''
namespace marked_energy {
long long area_leaves;
I world_area(const P&p,int depth){
    Net X(p);
    Net a=X.derivative(0),b=X.derivative(1);
    double bound[2]{};
    int split=depth%2;
    try {
        for(int j=0;j<2;j++){
            auto x=series(a,j),y=series(b,j);Series norm;
            for(int k=0;k<3;k++)norm=norm+square(x[(k+1)%3]*y[(k+2)%3]-x[(k+2)%3]*y[(k+1)%3]);
            bound[j]=mag(rad(norm).a[8]);
        }
        I err=I(331776)/(I(9)*40320*40320)*(I(bound[0])+I(bound[1]));
        if(err.h<ldexp(1.e-9,-depth)||depth>=12){
            auto x=at_nodes(a),y=at_nodes(b);I area;
            for(int i=0;i<4;i++)for(int j=0;j<4;j++)
                area=area+weights[i]*weights[j]*root(length_sq(cross3(x[i][j],y[i][j])));
            area_leaves++;return area+I(-err.h,err.h);
        }
        split=bound[1]>bound[0];
    }catch(int error){if(error!=1||depth>=12)throw;}
    P l,h;divideP(p,l,h,split);return world_area(l,depth+1)+world_area(h,depth+1);
}
int areas(int tlo,int thi){
    setup();gauss_setup();is_chart=false;I value[2];
    ofstream f("world/unalterable-physical-areas-of-two-metric-witness-phases.txt");f<<setprecision(17);
    for(int i=0;i<2;i++){
        int t=i==0?tlo:thi;area_leaves=0;auto xx=loadphase(t);I total;
        for(const auto &p:xx)total=total+world_area(p,0);
        value[i]=total;f<<t<<" "<<joint_knot::T.num[t]<<" "<<joint_knot::T.denom<<" "<<total.l<<" "<<total.h<<" "<<area_leaves<<"\n";
    }
    I ratio=value[1]/value[0];I necessary=(ratio-1)/(ratio+1);
    f<<"ratio "<<ratio.l<<" "<<ratio.h<<" epsilon "<<necessary.l<<" "<<necessary.h<<"\n";
    cout<<setprecision(17)<<"two whole physical areas ["<<value[0].l<<","<<value[0].h<<"] and ["<<value[1].l<<","<<value[1].h<<"] unmarked lower relative error "<<necessary.l<<endl;
    return 0;
}
}
int main(int argc,char**argv){return marked_energy::areas(stoi(argv[1]),stoi(argv[2]));}
'''

def unmarked_area(physical):
    import endpoint_energy
    import geometry as E
    from fractions import Fraction as F
    x=np.stack(np.meshgrid((np.arange(129)+.211)/129,(np.arange(127)+.317)/127,indexing='ij'),axis=-1).reshape(-1,2)
    b=E.Basis(x,81,73,1);v=E.Basis(x,8,10,1);p=Path('previous')
    X=np.fromfile(p/'world-time-spline-sites.bin','<f8').reshape(65,81,73,3)
    ts=sorted({F(i,64) for i in range(65)}|{F(i,6) for i in range(7)})
    approx=[]
    for t in ts:
        def src(net):
            h=t*(len(net)-1);i=min(h.numerator//h.denominator,len(net)-2);a=float(h-i)
            return net[i]+a*(net[i+1]-net[i])
        T=b.jets(src(X))[:,1:3]+v.jets(src(physical))[:,1:3]
        approx.append(np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1).mean())
    src=endpoint_energy.SOURCE.split('Measure gauss(')[0]+'}\n'+AREA
    Path('area.cpp').write_text(union_world.base_cpp()+src)
    subprocess.run(['g++','-O3','-ffp-contract=off','-fno-fast-math','-std=c++17','area.cpp','-o','area'],check=True)
    subprocess.run(['./area',str(int(np.argmin(approx))),str(int(np.argmax(approx)))],check=True)

def main():
    src=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    p=src/'actual-diameter-torus-shape-registration-and-target.npz'
    union_world.dump_controls(p)
    if hashlib.sha256((out/'physical-seven-time-controls.bin').read_bytes()).hexdigest()!='ff7e6c87d9c5994f415f7c046629565be5148b687fee0c50b97b3fbc0529198d':raise ValueError('different physical source')
    control=np.load(p)['controls']
    unmarked_area(control[:,:240].reshape(7,8,10,3))
    c=control[:,240:].reshape(7,8,10,2)
    a=np.zeros((7,8,10,3),dtype='<f8');a[...,:2]=c
    (out/'material-control-seven.bin').write_bytes(a.tobytes())
    import positive_target
    positive_target.main()
    original=out/'actual-single-quintic-common-metric-controls.bin'
    g=np.fromfile(original,'<f8').reshape(81,73,3)
    from fractions import Fraction
    positive=[]
    for a,b,d in g.reshape(-1,3):
        a,b,d=map(Fraction.from_float,map(float,(a,b,d)))
        if min(a,d,a*d-b*b)<=0:raise ValueError('target coefficient outside the positive cone')
        positive.append(float((a*d-b*b)/(a+d)))
    print('positive input coefficient minimum eigenvalue bounded below, decimal display',min(positive),flush=True)
    (out/'target-control-two.bin').write_bytes(np.stack((g,g)).astype('<f8').tobytes())
    print('true composite spline and explicit static target',hashlib.sha256(original.read_bytes()).hexdigest(),flush=True)
    primitive=finite_cov.SOURCE.split('void net6(')[0]
    Path('relative.cpp').write_text(union_world.base_cpp()+primitive+CHECK)
    subprocess.run(['g++','-O3','-ffp-contract=off','-fno-fast-math','-std=c++17','relative.cpp','-o','relative'],check=True)
    # Independent ranges in one native host. Limit to two concurrent workers and retain every unresolved address.
    from concurrent.futures import ThreadPoolExecutor
    def run(pair):
        a,b=pair
        subprocess.run(['./relative',str(a),str(b),'650'],check=True)
    spans=[(i,min(i+17,68)) for i in range(0,68,17)]
    with ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(run,spans))
if __name__=='__main__':main()
