"""Use pointwise primal/flux harmonic gaps and directed spacetime integrals to certify physical modulus response on time intervals."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import numpy as np
from scipy.ndimage import spline_filter
import geometry as E
from harm_world import Periods
from affine_prior import D
import directed_hodge as original
import union_world

BODY=r'''
double ta,tb;I proxy[2][2];int indices[2];long long leaves,open_time,ok_time;int worst_depth;
using Eleven=array<I,11>;using Taylor=array<Series,11>;
I interpolate_interval(I x,I y){return hull((1-I(ta))*x+I(ta)*y,(1-I(tb))*x+I(tb)*y);}
I sqr0(I x){return sq(x);}Series sqr0(Series x){return square(x);}
I root0(I x){return root(x);}Series root0(Series x){return rad(x);}
template<class B> B direction(int d,const array<B,3>&v,const array<B,3>&w){
    if(d==0)return v[0]*w[0]-v[2]*w[2];
    if(d==1)return v[1]*w[1]-v[2]*w[2];
    int a=d==4?1:0,b=d==2?1:2;return v[a]*w[b]+v[b]*w[a];
}
template<class B> array<B,11> evaluate(const array<B,3>&x,const array<B,3>&y,const array<B,3>&a,const array<B,3>&b){
    array<B,11> z{};array<B,3> c,v,w;
    B j2,aa,ab,bb;
    for(int k=0;k<3;k++){
        c[k]=x[(k+1)%3]*y[(k+2)%3]-x[(k+2)%3]*y[(k+1)%3];
        v[k]=a[0]*y[k]-b[0]*x[k];w[k]=a[1]*y[k]-b[1]*x[k];
        j2=j2+sqr0(c[k]);aa=aa+sqr0(v[k]);ab=ab+v[k]*w[k];bb=bb+sqr0(w[k]);
    }
    B jac=root0(j2);z[0]=aa/jac;z[1]=ab/jac;z[2]=bb/jac;
    for(int k=0;k<2;k++){
        int d=indices[k];B j=direction(d,c,c)/j2,
          uu=direction(d,v,v),uv=direction(d,v,w),vv=direction(d,w,w);
        z[3+3*k]=(uu+uu)/jac+z[0]*j;z[4+3*k]=(uv+uv)/jac+z[1]*j;z[5+3*k]=(vv+vv)/jac+z[2]*j;
        const auto &g=(k==0?v:w);B residual;
        for(int d=0;d<3;d++){
            B n=(c[(d+1)%3]*g[(d+2)%3]-c[(d+2)%3]*g[(d+1)%3])/jac;
            B r=B(proxy[0][k])*w[d]-B(proxy[1][k])*v[d]-n;
            residual=residual+sqr0(r);
        }
        z[9+k]=residual/jac;
    }return z;
}
using N4=array<Net,4>;
array<JetVector,4> mix_series(const N4&p,const N4&q,int d){
    array<JetVector,4> r;
    for(int k=0;k<4;k++){
        auto a=series(p[k],d),b=series(q[k],d);
        for(int m=0;m<3;m++)for(int j=0;j<=8;j++)r[k][m].a[j]=interpolate_interval(a[m].a[j],b[m].a[j]);
    }return r;
}
Eleven integrate2(const P&x0,const P&x1,const P&u0,const P&u1,int depth){
    Net w0(x0),w1(x1),a0(u0),a1(u1);
    N4 p={w0.derivative(0),w0.derivative(1),a0.derivative(0),a0.derivative(1)};
    N4 q={w1.derivative(0),w1.derivative(1),a1.derivative(0),a1.derivative(1)};
    int axis=depth%2;
    try{
        auto a=mix_series(p,q,0);auto s=evaluate(a[0],a[1],a[2],a[3]);
        auto b=mix_series(p,q,1);auto z=evaluate(b[0],b[1],b[2],b[3]);
        double sx=0.,sy=0.;Eleven err{},ans{};I peano=I(331776)/(I(9)*40320*40320);
        double mx=0.;
        for(int k=0;k<11;k++){double ex=mag(s[k].a[8]),ey=mag(z[k].a[8]);sx=max(sx,ex);sy=max(sy,ey);err[k]=peano*(I(ex)+I(ey));mx=max(mx,err[k].h);}
        axis=sx>sy?0:1;
        if(mx<ldexp(1.e-9,-depth)||depth>=10){
            array<Values,4> v,r;for(int j=0;j<4;j++){v[j]=at_nodes(p[j]);r[j]=at_nodes(q[j]);}
            for(int i=0;i<4;i++)for(int j=0;j<4;j++){
                array<V,4> data;for(int h=0;h<4;h++)for(int l=0;l<3;l++)
                    data[h][l]=interpolate_interval(v[h][i][j][l],r[h][i][j][l]);
                auto e=evaluate(data[0],data[1],data[2],data[3]);
                for(int k=0;k<11;k++)ans[k]=ans[k]+weights[i]*weights[j]*e[k];
            }
            for(int k=0;k<11;k++)ans[k]=ans[k]+I(-err[k].h,err[k].h);
            leaves++;return ans;
        }
    }catch(int e){if(e!=1||depth>=10)throw;}
    P xl,xh,yl,yh,ul,uh,vl,vh;divideP(x0,xl,xh,axis);divideP(x1,yl,yh,axis);divideP(u0,ul,uh,axis);divideP(u1,vl,vh,axis);
    auto v=integrate2(xl,yl,ul,vl,depth+1),w=integrate2(xh,yh,uh,vh,depth+1);
    for(int i=0;i<11;i++)v[i]=v[i]+w[i];return v;
}
void add_id(vector<P>&a){
    for(int i=0;i<n;i++)for(int j=0;j<m;j++)for(int k=0;k<6;k++)for(int l=0;l<6;l++){
        auto &q=a[i*m+j][k][l];
        q[0]=q[0]+(I(joint_knot::S.num[i])+I(k)/5*I(joint_knot::S.num[i+1]-joint_knot::S.num[i]))/I(joint_knot::S.denom);
        q[1]=q[1]+(I(joint_knot::U.num[j])+I(l)/5*I(joint_knot::U.num[j+1]-joint_knot::U.num[j]))/I(joint_knot::U.denom);
    }
}
void check(const vector<P>&A,const vector<P>&B,const vector<P>&U,const vector<P>&V,int t,int dep,int address,ofstream&out){
    ta=ldexp(double(address),-dep);tb=ldexp(double(address+1),-dep);Eleven sum{};leaves=0;
    for(int k=0;k<n*m;k++){
        auto a=integrate2(A[k],B[k],U[k],V[k],0);for(int j=0;j<11;j++)sum[j]=sum[j]+a[j];
    }
    I mat[2][2],v[2]={sum[0],sum[2]},err[2]={I(max(0.,sum[9].h)),I(max(0.,sum[10].h))};
    auto upper=[](I x){return x.h<=0?I(0):root(I(x.h));};
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        I a=2*(upper(err[0]*v[i])+upper(v[0]*err[i])+upper(err[0]*err[i]));
        mat[i][j]=sum[3+3*j+i]+I(-a.h,a.h);
    }
    I det=mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0];bool pass=det.l>0||det.h<0;
    out<<t<<" "<<dep<<" "<<address<<" "<<indices[0]<<" "<<indices[1]<<" "<<det.l<<" "<<det.h<<" "<<err[0].h<<" "<<err[1].h<<" "<<leaves<<" "<<pass<<"\n";out.flush();
    if(pass)ok_time++;else if(dep>=4)open_time++;
    else{check(A,B,U,V,t,dep+1,2*address,out);check(A,B,U,V,t,dep+1,2*address+1,out);}
}
int run_all(int first,int last){
    setup();gauss_setup();ifstream in("world/physical-slab-response-fields.txt");if(!in)throw 57;
    joint_knot::Bank charts("world/physical-response-trial-potentials.bin",81,73,68);
    auto A=loadphase(first),U=charts.evaluate(first);add_id(U);
    ofstream f("world/true-response-spacetime-"+to_string(first)+".txt");f<<setprecision(17);
    for(int t=0;t<68;t++){
        int label;double h0,h1,h2;
        if(!(in>>label>>indices[0]>>indices[1]>>h0>>h1>>h2)||label!=t)throw 85;
        if(t<first||t>=last)continue;
        proxy[0][0]=I(h0);proxy[0][1]=proxy[1][0]=I(h1);proxy[1][1]=I(h2);
        auto B=loadphase(t+1),V=charts.evaluate(t+1);add_id(V);
        check(A,B,U,V,t,0,0,f);A=move(B);U=move(V);
        cout<<"entire harmonic response interval "<<t<<" certified "<<ok_time<<" unresolved "<<open_time<<endl;
    }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::run_all(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"interval failure "<<e<<endl;return e;}}
'''
def setup(C):
    p=Path('previous');w=E.World(p)
    x=np.stack(np.meshgrid(np.arange(81)/81,np.arange(73)/73,indexing='ij'),axis=-1)
    xf=x.reshape(-1,2);big=E.Basis(xf,81,73,1);sm=E.Basis(xf,8,10,1)
    times=np.unique(np.r_[np.arange(65)/64,np.arange(7)/6]);fields=[];H=[];J=[]
    for t in times:
        W=big.jets(w.controls(t)[0])+sm.jets((E.hats(t)@C)[:240].reshape(8,10,3));T=W[:,1:3].reshape(81,73,2,3);s=Periods(T)
        u=s.U-x;g=np.zeros((81,73,3))
        for k in range(2):g[:,:,k]=spline_filter(u[:,:,k],order=5,mode='grid-wrap')
        fields.append(g);H.append(s.H)
        rows=[]
        for a in (np.diag([1.,0.]),np.array([[0.,.5],[.5,0.]])):
            z=s.D@a@s.D.swapaxes(-1,-2);v=s.inverse
            f=s.density[...,None,None]*(.5*np.einsum('...ij,...ij->...',z,v)[...,None,None]*v-v@z@v)
            L=2*np.einsum('pqai,pqab,pqbj->ij',T,f,T,optimize=True)/s.density.size
            rows.append(np.einsum('ij,kij->k',L,D))
        J.append(np.array(rows))
    np.array(fields).astype('<f8').tofile('world/physical-response-trial-potentials.bin');lines=[]
    for i in range(68):
        j=(J[i]+J[i+1])/2;h=(H[i]+H[i+1])/2
        a,b=max(((p,q) for p in range(5) for q in range(p)),key=lambda k:abs(np.linalg.det(j[:,k])))
        lines.append(f'{i} {a} {b} {h[0,0]:.17g} {h[0,1]:.17g} {h[1,1]:.17g}')
    Path('world/physical-slab-response-fields.txt').write_text('\n'.join(lines)+'\n')
def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=p/'actual-diameter-torus-shape-registration-and-target.npz';union_world.dump_controls(f);setup(np.load(f)['controls'])
    code=union_world.base_cpp();a='I f=rational(t*segments-left*T.denom,T.denom);'
    assert a in code;code=code.replace(a,a+'if(segments==68){left=min(idx,67);f=I(idx==68);}')
    old=original.SOURCE
    core=old[:old.index('array<Series,3> energy_series')]+old[old.index('I nodes[4]'):old.index('Measure gauss(')]
    Path('spacetime_response.cpp').write_text(code+core+BODY)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','spacetime_response.cpp','-o','spacetime_response'],check=True)
    def run(i):subprocess.run(['./spacetime_response',str(i),str(i+17)],check=True)
    with ThreadPoolExecutor(max_workers=2) as workers:list(workers.map(run,(0,17,34,51)))
    count=left=0;min_det=2.
    for f in o.glob('true-response-spacetime-*.txt'):
        for line in f.read_text().splitlines():
            t,dep,addr,a,b,lo,hi,ga,gb,leaves,ok=map(float,line.split())
            if ok:count+=1;min_det=min(min_det,max(lo,-hi))
            elif dep==4:left+=1
    print('all whole closed physical response spacetime submersion boxes',count,'pending',left,'minimum determinant magnitude',min_det,flush=True)
if __name__=='__main__':main()
