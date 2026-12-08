"""Use the exact union of both physical knot systems in space and time for the changed full torus."""
from pathlib import Path
import hashlib
import subprocess
import numpy as np
import spline
import finite_cov

REFINE=r'''
namespace joint_knot {
struct Partition {
    int denom,period;
    vector<int> num;
    Partition(int a,int b):denom(std::lcm(a,b)),period(denom){
        for(int k=0;k<=denom;k++)if(k%(denom/a)==0||k%(denom/b)==0)num.push_back(k);
    }
};
const Partition S(81,8),U(73,10),T(64,6);
struct AxisWeights {
    int cell;I wt[6][6];
};
I rational(int a,int b){return a==0?I(0):a==b?I(1):I(a)/I(b);}
vector<AxisWeights> transforms(const Partition& z,int N){
    vector<AxisWeights> out(z.num.size()-1);
    for(int i=0;i<int(out.size());i++){
        auto &q=out[i];q.cell=(z.num[i]*N)/z.denom;
        I a=rational(z.num[i]*N-q.cell*z.denom,z.denom),b=rational(z.num[i+1]*N-q.cell*z.denom,z.denom);
        for(int k=0;k<=5;k++)for(int l=0;l<=5;l++){
            array<I,6> c;
            for(int p=0;p<=5;p++)c[p]=cv[p][l];
            for(int j=0;j<5;j++){
                I v=j<5-k?a:b;
                for(int p=0;p<5-j;p++)c[p]=(1-v)*c[p]+v*c[p+1];
            }
            q.wt[k][l]=c[0];
        }
    }return out;
}
struct Bank{
    vector<double> coeff;
    int a,b,segments;
    vector<AxisWeights> W,VV;
    Bank(const string&path,int n1,int n2,int k):a(n1),b(n2),segments(k){
        ifstream f(path,ios::binary);coeff.resize((segments+1)*a*b*3);
        f.read((char*)coeff.data(),coeff.size()*sizeof(double));
        if(!f||f.peek()!=EOF)throw 45;
        for(auto v:coeff)if(!isfinite(v))throw 46;
        W=transforms(S,a);VV=transforms(U,b);
    }
    vector<P> evaluate(int idx)const{
        int t=T.num.at(idx),left=min(t*segments/T.denom,segments-1);
        I f=rational(t*segments-left*T.denom,T.denom);vector<V>A(a*b);
        for(int j=0;j<a*b;j++)for(int k=0;k<3;k++){
            int o=(left*a*b+j)*3+k;
            if(f.l==0&&f.h==0)A[j][k]=I(coeff[o]);
            else if(f.l==1&&f.h==1)A[j][k]=I(coeff[o+a*b*3]);
            else A[j][k]=(1-f)*I(coeff[o])+f*I(coeff[o+a*b*3]);
        }
        vector<P> patches(n*m);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){
            const auto &s=W[i],&v=VV[j];
            V temp[6][6]{};
            for(int u=0;u<6;u++)for(int l=0;l<6;l++)for(int k=0;k<6;k++){
                auto &x=A[wrap(s.cell+k-2,a)*b+wrap(v.cell+l-2,b)];
                temp[u][l]=addv(temp[u][l],scalev(s.wt[u][k],x));
            }
            for(int u=0;u<6;u++)for(int h=0;h<6;h++)for(int l=0;l<6;l++)
                patches[i*m+j][u][h]=addv(patches[i*m+j][u][h],scalev(v.wt[h][l],temp[u][l]));
        }
        return patches;
    }
};
}
vector<P> loadphase(int t){
    if(is_chart)throw 49;
    static joint_knot::Bank base("previous/world-time-spline-sites.bin",81,73,64),delta("world/physical-seven-time-controls.bin",8,10,6);
    auto z=base.evaluate(t),w=delta.evaluate(t);
    for(int i=0;i<n*m;i++)for(int j=0;j<6;j++)for(int k=0;k<6;k++)z[i][j][k]=addv(z[i][j][k],w[i][j][k]);
    return z;
}
'''
DRIVER=r'''
namespace altered_geometry {
long long n_ok=0,n_open=0,n_try=0,n_lowerfail=0,n_upperfail=0,starting=0;
I lower_r;
ofstream oc,fc;
double least=1e99;
bool bad_at_center(const Slab&s,I radius){
    Deriv a[72],z{};net6(s.ends[0],a);net6(s.ends[1],a+36);int choose[]={1,5,10,10,5,1};
    for(int k=0;k<72;k++){I w=I(choose[(k%36)/6]*choose[k%6])/2048;
        for(int j=0;j<5;j++)z.v[j]=addv(z.v[j],scalev(w,a[k].v[j]));}
    V x=z.v[0],y=z.v[1],v=cross3(x,y);I jac=length_sq(v);if(jac.l<=0)return false;
    V n0=scalev(I(1)/root(jac),v);I g0=length_sq(x),g1=dot3(x,y),g2=length_sq(y);
    for(int sg:{-1,1}){I a0=g0+sg*radius*dot3(n0,z.v[2]),b=g1+sg*radius*dot3(n0,z.v[3]),c=g2+sg*radius*dot3(n0,z.v[4]);
        if(a0.h<0||c.h<0||(a0*c-sq(b)).h<0)return true;}
    return false;
}
void inspect(const Slab&s,int t,int patch,int depth,long long code){
    n_try++;
    auto z=nonlinear(s);
    if(z.pass){n_ok++;least=min(least,z.lower);return;}
    if(bad_at_center(s,lower_r)){n_lowerfail++;oc<<t<<" "<<patch<<" "<<depth<<" "<<code<<" actual_threshold_violation\n";return;}
    if(bad_at_center(s,r)){n_upperfail++;oc<<t<<" "<<patch<<" "<<depth<<" "<<code<<" upper_radius_violation\n";return;}
    if(depth>=12||n_try-starting>=1500){
        n_open++;oc<<t<<" "<<patch<<" "<<depth<<" "<<code<<"\n";return;
    }
    Slab l,h;divideS(s,l,h,z.split);inspect(l,t,patch,depth+1,8*code+2*z.split);
    inspect(h,t,patch,depth+1,8*code+2*z.split+1);
}
int run(){
    setup();is_chart=false;auto last=loadphase(0);long long num=0;
    leaf.reserve(n*m*36);for(auto &p:last)for(auto &b:p)for(auto &x:b)leaf.push_back({x});
    build(0,leaf.size());int lo=220000,hi=340000;if(!accept(0,0,sq(I(hi)/100000).l))throw 85;
    while(hi-lo>1){int v=(lo+hi)/2;if(accept(0,0,sq(I(v)/100000).l))hi=v;else lo=v;}
    double low2=0;
    for(int j=0;j<37;j++){
        int a=j*(n*m/37);
        for(int rep=0;rep<6;rep++){
            int b=a;double best=0;
            for(int k=0;k<n*m;k++){auto z=length_sq(subv(last[a][0][0],last[k][0][0]));if(z.l>best){best=z.l;b=k;}}
            low2=max(low2,best);a=b;
        }
    }
    r=I(hi)/1000000;lower_r=I(root(I(low2)).l)/10;
    ofstream bounds("world/actual-knot-union-diameter-and-radius.txt");
    bounds<<hi<<" "<<setprecision(17)<<root(I(low2)).l<<" "<<r.l<<" "<<r.h<<"\n";bounds.close();
    cout<<"changed physical spline genuine initial diameter in ["<<setprecision(17)<<root(I(low2)).l<<","<<(I(hi)/100000).h<<"] verified upper rational "<<hi<<"/100000"<<endl;
    oc.open("world/actual-knot-union-open-focal-cells.txt");fc.open("world/actual-knot-union-focal-slab-counts.txt");
    for(int t=0;t<int(joint_knot::T.num.size())-1;t++){
        auto next=loadphase(t+1);n_try=n_ok=n_open=n_lowerfail=n_upperfail=0;least=1e99;
        for(int p=0;p<n*m;p++){starting=n_try;inspect(Slab{{last[p],next[p]}},t,p,0,0);}
        fc<<t<<" "<<n_try<<" "<<n_ok<<" "<<n_open<<" "<<n_lowerfail<<" "<<n_upperfail<<" "<<setprecision(17)<<least<<"\n";fc.flush();
        cout<<"exact common knots physical focal slab "<<t<<" accepted "<<n_ok<<" unresolved "<<n_open<<" lower-D focal witnesses "<<n_lowerfail<<" upper-only "<<n_upperfail<<endl;
        last=move(next);num+=n_open+n_lowerfail+n_upperfail;
    }
    cout<<"complete altered two-polynomial world focal outstanding "<<num<<endl;
    return 0;
}
}
int main(){return altered_geometry::run();}
'''
def base_cpp():
    code=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=88,m=82;')
    before=code.index('vector<P> loadphase(int t){')
    after=code.index('void divide_curve',before)
    return (code[:before]+REFINE+code[after:]).replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')

def dump_controls(path):
    c=np.load(path)['controls'][:,:240].reshape(7,8,10,3).astype('<f8')
    p=Path('world/physical-seven-time-controls.bin');p.write_bytes(c.tobytes())
    print('true independent physical corrections',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
def main():
    Path('world').mkdir(exist_ok=True)
    members=('latest-complete-log-metric-torus-fields.npz','actual-diameter-torus-shape-registration-and-target.npz')
    candidates=[Path('previous')/name for name in members if (Path('previous')/name).exists()]
    if len(candidates)!=1:raise ArithmeticError('one identified physical control field required')
    p=candidates[0]
    dump_controls(p)
    common=finite_cov.SOURCE.split('long long active_count')[0]
    Path('union.cpp').write_text(base_cpp()+common+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','union.cpp','-o','union'],check=True)
    subprocess.run(['./union'],check=True)
if __name__=='__main__':main()
