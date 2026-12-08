"""Enclose the returned spline endpoint in a fixed diameter, then use that uniform admissible radius on every saved physical phase."""
import json,subprocess
from pathlib import Path
import numpy as np
import joint_asym as J
import late
cpp=r'''
#define main old_spine_main
#include "core.hpp"
#undef main
#include <numeric>
using V=array<I,3>;
V vector_sum(V a,V b){for(int i=0;i<3;i++)a[i]=a[i]+b[i];return a;}
V minusv(V a,V b){for(int i=0;i<3;i++)a[i]=a[i]-b[i];return a;}
V prod(I w,V a){for(auto &v:a)v=w*v;return a;}
V crossv(V a,V b){V z;for(int i=0;i<3;i++)z[i]=a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3];return z;}
V unitv(V a){I q=0;for(auto x:a)q=q+sq(x);return prod(I(1)/root(q),a);}
V spline(const vector<V>&a,int i,int degree,I x){
    V v[6];for(int k=0;k<=degree;k++)v[k]=a[(i+k)%a.size()];
    for(int r=1;r<=degree;r++)for(int j=degree;j>=r;j--){
        I f=(x+I(degree-j))/I(degree-r+1)+I(-1e-9,1e-9);
        v[j]=vector_sum(v[j-1],prod(f,minusv(v[j],v[j-1])));
    }return v[degree];
}
struct Box{V p;};struct Node{V p;int lo,hi,L=-1,R=-1;};
vector<Box> leaf;vector<Node> tree;
int build(int lo,int hi){
    V p=leaf[lo].p;for(int j=lo+1;j<hi;j++)for(int k=0;k<3;k++)p[k]=hull(p[k],leaf[j].p[k]);
    int me=tree.size();tree.push_back({p,lo,hi});if(hi-lo<=12)return me;
    int k=0;for(int i=1;i<3;i++)if(p[i].h-p[i].l>p[k].h-p[k].l)k=i;
    int mididx=(lo+hi)/2;nth_element(leaf.begin()+lo,leaf.begin()+mididx,leaf.begin()+hi,[&](auto&a,auto&b){return mid(a.p[k])<mid(b.p[k]);});
    int l=build(lo,mididx),r=build(mididx,hi);tree[me].L=l;tree[me].R=r;return me;
}
double upper(V a,V b){I z=0;for(int k=0;k<3;k++)z=z+sq(a[k]-b[k]);return z.h;}
long long checked=0,terminal=0;double largest=0;
bool accept(int i,int j,double budget){
    auto &a=tree[i];auto &b=tree[j];checked++;
    double test=upper(a.p,b.p);if(test<=budget){largest=max(largest,test);return true;}
    if(a.L<0&&b.L<0){
        for(int k=a.lo;k<a.hi;k++)for(int l=b.lo;l<b.hi;l++){terminal++;double t=upper(leaf[k].p,leaf[l].p);if(t>budget)return false;largest=max(largest,t);}return true;
    }
    if(i==j)return accept(a.L,a.L,budget)&&accept(a.L,a.R,budget)&&accept(a.R,a.R,budget);
    if(a.L>=0&&(b.L<0||a.hi-a.lo>=b.hi-b.lo))return accept(a.L,j,budget)&&accept(a.R,j,budget);
    return accept(i,b.L,budget)&&accept(i,b.R,budget);
}
int main(int argc,char**argv){
    bool final=argc>1;int U0=-1,U1=-1,W0=-1,W1=-1;if(final){ifstream ij("two-end-cells.txt");ij>>U0>>W0>>U1>>W1;}
    make_table();ifstream f(final?"terminal-controls.txt":"initial-controls.txt");int n;double rr,om,vv,amp;f>>n>>rr>>om>>vv>>amp;I R=rr,O=om,Vv=vv,a=amp;I z[18],v[8];for(I&x:z){double h;f>>h;x=h;}for(I&x:v){double h;f>>h;x=h;}vector<V>c(n),d(n);
    for(auto &p:c)for(auto& s:p){double l,h;f>>l>>h;s=I(l,h);}if(!f)return 2;
    for(int i=0;i<n;i++)d[i]=prod(I(n)/(2*PI)*I(1-1e-9,1+1e-9),minusv(c[(i+1)%n],c[i]));
    const int nu=3,nt=420;array<vector<Pair>,6> angles;for(int m=1;m<=5;m++)for(int j=0;j<nt;j++)angles[m].push_back(sc(I(m)*2*PI*I(j,j+1)/I(nt)));
    for(int i=0;i<n;i++)for(int k=0;k<nu;k++){
        if(final&&nu*i+k!=U0&&nu*i+k!=U1)continue;
        I x=I(k,k+1)/I(nu),u=2*PI*(I(i)+x)/I(n)+I(-3e-12,3e-12);
        // At the midpoint the same positive de Boor recurrence encloses both the cardinal and frozen floating knot vectors.
        I xm=I(2*k+1)/I(2*nu);V cx=spline(c,i,5,xm),dc=spline(d,i,4,xm);I step=2*PI/(2*I(n)*I(nu))*I(1-1e-9,1+1e-9);
        V dv;for(int j=0;j<3;j++){I b=d[i][j],b2=I(4)*I(n)/(2*PI)*(d[(i+1)%n][j]-d[i][j])*I(.249999999,.250000001);for(int l=1;l<=4;l++)b=hull(b,d[(i+l)%n][j]);for(int l=1;l<4;l++)b2=hull(b2,I(n)/(2*PI)*(d[(i+l+1)%n][j]-d[(i+l)%n][j])*I(1-1e-9,1+1e-9));cx[j]=cx[j]+I(-1,1)*step*b;dv[j]=dc[j]+I(-1,1)*step*b2;}
        V tangent=unitv(dv),S={-O*cx[1],O*cx[0],Vv},N=unitv(crossv(S,dv)),B=crossv(tangent,N);
        auto tr=sc(u),t2=sc(2*u);I A[6]{},C[6]{};
        A[2]=-1-I(.12)*tr.c+z[0]*t2.c+z[1]*tr.s;C[2]=z[2]*tr.c+z[3]*t2.s;
        A[3]=v[0]+v[1]*tr.c;C[3]=v[2]+v[3]*tr.s;
        A[4]=z[4]*tr.c;C[4]=z[5]*tr.s;A[5]=v[4]+v[5]*tr.s;C[5]=v[6]+v[7]*tr.c;
        for(int l=2;l<=4;l++){I w=I(1-l*(l+1)/2)/2;A[1]=A[1]-a*w*(A[l]*A[l+1]+C[l]*C[l+1]);C[1]=C[1]-a*w*(A[l]*C[l+1]-C[l]*A[l+1]);}
        for(int j=0;j<nt;j++){
            if(final&&!(i*nu+k==U0&&j==W0)&&!(i*nu+k==U1&&j==W1))continue;
            I h=1,ht=0;for(int m=1;m<=5;m++){auto v=angles[m][j];h=h+a*(A[m]*v.c+C[m]*v.s);ht=ht+a*I(m)*(-A[m]*v.s+C[m]*v.c);}
            auto w=angles[1][j];I x=R*(h*w.c-ht*w.s),y=R*(h*w.s+ht*w.c);V point=vector_sum(cx,vector_sum(prod(x,N),prod(y,B)));for(auto v:point)if(!std::isfinite(v.l)||!std::isfinite(v.h)||v.h<v.l)return 8;leaf.push_back({point});
        }
    }
    if(final){if(leaf.size()!=2)return 5;I d=0;for(int k=0;k<3;k++)d=d+sq(leaf[0].p[k]-leaf[1].p[k]);ofstream terminal("world/terminal-diameter-lower.txt");terminal<<setprecision(17)<<root(d).l<<endl;cout<<"terminal physical cell chord lower "<<setprecision(17)<<root(d).l<<endl;return 0;}
    build(0,leaf.size());ofstream out("world/initial-directed-diameter.txt");out<<setprecision(17);
    for(int numer:{2605,2608,2610,2612,2614,2616,2619,2622,2625,2628,2632,2636,2640}){
        I D=I(numer)/I(1000);checked=0;terminal=0;largest=0;
        if(accept(0,0,sq(D).l)){
            out<<numer<<" "<<leaf.size()<<" "<<checked<<" "<<terminal<<" "<<largest<<"\n";cout<<"entire true frozen initial spline diameter bounded by "<<numer<<"/1000; parameter boxes "<<leaf.size()<<" actual separated node pairs "<<checked<<" final direct pairs "<<terminal<<endl;return 0;
        }
    }return 3;
}
'''
def main():
    prior=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    rec=json.loads((prior/'late-contact-corrected-full-common-torus-metric.json').read_text());data=json.loads((prior/'released-spatial-axes-and-both-true-periods.json').read_text());m=J.Model(data)
    base=np.array(rec['base']);kn=np.array(rec['knots']);ctrl=lambda t:J.weights(t)@base+late.hats(t)@kn
    A=late.Geometry(m,0.,ctrl(0.),rec['radius'],late.coords(65,77,.327));b,a=A.body(A.raw);cf=b.raw.C;z=m.z(0.);v=(ctrl(0.)*J.steps)[12:20]
    n=len(cf.c)-5;nt=cf.t;dt=2*np.pi/n;knerr=np.max(abs(nt-(np.arange(len(nt))-5)*dt));assert knerr<1e-12 and max(abs(cf.c[:5]-cf.c[-5:]).ravel())<1e-12
    a0=np.minimum(cf.c[:5],cf.c[-5:]);a1=np.maximum(cf.c[:5],cf.c[-5:]);cl=cf.c[:n].copy();ch=cl.copy();cl[:5]=a0;ch[:5]=a1
    head=[n,b.R,b.raw.omega,b.v,a,*z,*v];Path('initial-controls.txt').write_text(' '.join(format(s,'.17g') for s in head)+'\n'+'\n'.join(' '.join(format(e,'.17g') for e in row) for row in np.stack([cl,ch],-1).reshape(n,6))+'\n')
    Path('diameter.cpp').write_text(cpp);subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','diameter.cpp','-o','diameter'],check=True)
    subprocess.run(['./diameter'],check=True)
    E=late.Geometry(m,1.,ctrl(1.),rec['radius'],late.coords(97,107,.31));b,a=E.body(E.raw);cf=b.raw.C;n=len(cf.c)-5;z=m.z(1.);v=(ctrl(1.)*J.steps)[12:20]
    assert np.max(abs(cf.t-(np.arange(len(cf.t))-5)*(2*np.pi/n)))<1e-12 and np.max(abs(cf.c[:5]-cf.c[-5:]))<1e-12
    cl=cf.c[:n].copy();ch=cl.copy();cl[:5]=np.minimum(cf.c[:5],cf.c[-5:]);ch[:5]=np.maximum(cf.c[:5],cf.c[-5:])
    head=[n,b.R,b.raw.omega,b.v,a,*z,*v];Path('terminal-controls.txt').write_text(' '.join(format(s,'.17g') for s in head)+'\n'+'\n'.join(' '.join(format(e,'.17g') for e in row) for row in np.stack([cl,ch],-1).reshape(n,6))+'\n')
    U,th,*_=b.angles(*E.x[E.diam].T,z,a,np.sin,np.cos)
    cells=np.stack([np.floor(U%(2*np.pi)/(2*np.pi)*(n*3)),np.floor(th%(2*np.pi)/(2*np.pi)*420)],-1).astype(int)
    np.savetxt('two-end-cells.txt',cells,fmt='%d')
    subprocess.run(['./diameter','terminal'],check=True)
    end_lower=float((out/'terminal-diameter-lower.txt').read_text())
    data=(out/'initial-directed-diameter.txt').read_text().split()
    r=int(data[0])/10000
    gg=late.sample_geo(m,ctrl,np.linspace(0,1,129),late.coords(89,103,.213),r)
    s=late.metrics(m,ctrl,np.linspace(0,1,33),(55,67),J.samples(31,37,.35));stats=late.inspect(s,gg)
    rep=dict(previous_older_radius=rec['radius'],new_radius=r,directed_diameter=data,directed_terminal_chord=end_lower,unmarked_lower=(end_lower-10*r)/2,frozen_knot_error=float(knerr),fine=stats,D0_lower_sample=gg[0].D,base=rec['base'],knots=rec['knots'])
    (out/'directed-diameter-and-the-correct-task-radius-on-every-frozen-real-contact.json').write_text(json.dumps(rep,indent=1))
    print('actual returned same world radius change',rec['radius'],r,stats,flush=True)
if __name__=='__main__':main()
