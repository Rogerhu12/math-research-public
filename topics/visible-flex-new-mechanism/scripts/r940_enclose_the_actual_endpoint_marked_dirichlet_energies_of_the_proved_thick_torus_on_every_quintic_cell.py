"""Enclose each marked Dirichlet energy on the full actual endpoint spline, with a tensor Gauss remainder on every cell."""
from pathlib import Path
import subprocess
import spline

SOURCE=r'''
namespace marked_energy {
using Measure=array<I,3>;
using Series=J<8>;
using JetVector=array<Series,3>;

struct Net {
    P p{};
    int du=5,dv=5;
    Net()=default;
    Net(const P& q):p(q){}
    Net derivative(int dim)const {
        Net d;
        d.du=du-(dim==0);
        d.dv=dv-(dim==1);
        for(int i=0;i<=d.du;i++)for(int j=0;j<=d.dv;j++){
            V delta=dim==0?subv(p[i+1][j],p[i][j]):subv(p[i][j+1],p[i][j]);
            d.p[i][j]=scalev(I(dim==0?du:dv),delta);
        }
        return d;
    }
    V range()const{
        V v=p[0][0];
        for(int i=0;i<=du;i++)for(int j=0;j<=dv;j++)cover(v,p[i][j]);
        return v;
    }
};
JetVector series(Net a,int axis){
    JetVector z{};
    int degree=axis==0?a.du:a.dv, factorial=1;
    for(int k=0;k<=degree;k++){
        V v=a.range();
        for(int d=0;d<3;d++)z[d].a[k]=v[d]/I(factorial);
        if(k<degree){a=a.derivative(axis);factorial*=k+1;}
    }
    return z;
}
array<Series,3> energy_series(const array<Net,4>&n,int axis){
    auto x=series(n[0],axis),y=series(n[1],axis),a=series(n[2],axis),b=series(n[3],axis);
    JetVector c,v,w;
    Series area2,ee,ef,ff;
    for(int j=0;j<3;j++){
        c[j]=x[(j+1)%3]*y[(j+2)%3]-x[(j+2)%3]*y[(j+1)%3];
        v[j]=a[0]*y[j]-b[0]*x[j];
        w[j]=a[1]*y[j]-b[1]*x[j];
        area2=area2+square(c[j]);ee=ee+square(v[j]);ef=ef+v[j]*w[j];ff=ff+square(w[j]);
    }
    auto area=rad(area2);
    return {ee/area,ef/area,ff/area};
}
I nodes[4],weights[4],polynomial[6][4][6];
void gauss_setup(){
    I v=root(I(6)/5),h=root(I(30));
    for(int j=0;j<4;j++){
        int outer=(j==0||j==3)?1:-1;
        int s=j<2?-1:1;
        nodes[j]=(1+s*root((3+outer*2*v)/7))/2;
        weights[j]=(18-outer*h)/72;
        polynomial[0][j][0]=I(1);
        for(int degree=1;degree<=5;degree++)for(int k=0;k<=degree;k++){
            I v0=k==degree?I(0):polynomial[degree-1][j][k]*(1-nodes[j]);
            I v1=k==0?I(0):polynomial[degree-1][j][k-1]*nodes[j];
            polynomial[degree][j][k]=v0+v1;
        }
    }
}
using Values=array<array<V,4>,4>;
Values at_nodes(const Net& a){
    Values ans{};
    for(int i=0;i<4;i++){
        V line[6]{};
        for(int k=0;k<=a.du;k++)for(int l=0;l<=a.dv;l++)
            line[l]=addv(line[l],scalev(polynomial[a.du][i][k],a.p[k][l]));
        for(int j=0;j<4;j++)for(int l=0;l<=a.dv;l++)
            ans[i][j]=addv(ans[i][j],scalev(polynomial[a.dv][j][l],line[l]));
    }
    return ans;
}
Measure gauss(const array<Net,4>&n){
    array<Values,4> f;
    for(int k=0;k<4;k++)f[k]=at_nodes(n[k]);
    Measure result{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
        V x=f[0][i][j],y=f[1][i][j],a=f[2][i][j],b=f[3][i][j];
        I area=root(length_sq(cross3(x,y)));
        V v=subv(scalev(a[0],y),scalev(b[0],x)),w=subv(scalev(a[1],y),scalev(b[1],x));
        I wt=weights[i]*weights[j]/area;
        result[0]=result[0]+wt*length_sq(v);
        result[1]=result[1]+wt*dot3(v,w);
        result[2]=result[2]+wt*length_sq(w);
    }
    return result;
}
long long visits=0,leaves=0;
int height=0;
Measure integrate(const P& x,const P& u,int depth){
    visits++;
    auto xx=Net(x),uu=Net(u);
    array<Net,4> n={xx.derivative(0),xx.derivative(1),uu.derivative(0),uu.derivative(1)};
    int axis=depth%2;
    try{
        auto sx=energy_series(n,0),sy=energy_series(n,1);
        Measure err{};
        I peano=I(331776)/(I(9)*40320*40320);
        double balance[2]{};
        for(int k=0;k<3;k++){
            double xerr=mag(sx[k].a[8]),yerr=mag(sy[k].a[8]);
            balance[0]=max(balance[0],xerr);balance[1]=max(balance[1],yerr);
            err[k]=peano*(I(xerr)+I(yerr));
        }
        // Subcells use their own unit-square coordinates and already include their Jacobian.
        if(max({err[0].h,err[1].h,err[2].h})<ldexp(2.e-9,-depth)||depth>=12){
            auto val=gauss(n);
            for(int k=0;k<3;k++)val[k]=val[k]+I(-err[k].h,err[k].h);
            leaves++;height=max(height,depth);return val;
        }
        axis=balance[1]>balance[0]?1:0;
    }catch(int ex){if(ex!=1||depth>=12)throw;}
    P xl,xh,ul,uh;divideP(x,xl,xh,axis);divideP(u,ul,uh,axis);
    auto l=integrate(xl,ul,depth+1),h=integrate(xh,uh,depth+1);
    for(int k=0;k<3;k++)l[k]=l[k]+h[k];
    return l;
}
Measure whole(int t){
    is_chart=false;auto body=loadphase(t);
    is_chart=true;auto chart=loadphase(t);
    Measure M{};
    for(int i=0;i<n;i++)for(int j=0;j<m;j++){
        auto &a=chart[i*m+j];
        for(int k=0;k<6;k++)for(int l=0;l<6;l++){
            a[k][l][0]=a[k][l][0]+(I(i)+I(k)/5)/I(n);
            a[k][l][1]=a[k][l][1]+(I(j)+I(l)/5)/I(m);
        }
        auto v=integrate(body[i*m+j],a,0);
        for(int k=0;k<3;k++)M[k]=M[k]+v[k];
    }
    return M;
}
int run(){
    setup();gauss_setup();ofstream f("world/actual-directed-endpoint-marked-energies.txt");f<<setprecision(17);cout<<setprecision(17);
    array<Measure,2>M;array<I,2>det;
    for(int q=0;q<2;q++){
        visits=leaves=height=0;M[q]=whole(q*64);det[q]=M[q][0]*M[q][2]-sq(M[q][1]);
        f<<"phase "<<q*64;
        for(I v:M[q])f<<" "<<v.l<<" "<<v.h;
        f<<" det "<<det[q].l<<" "<<det[q].h<<" visits "<<visits<<" leaves "<<leaves<<" depth "<<height<<"\n";f.flush();
        cout<<"actual cohomology trial M "<<q*64;for(I v:M[q])cout<<" ["<<v.l<<","<<v.h<<"]";cout<<" determinant "<<det[q].l<<" to "<<det[q].h<<" leaves "<<leaves<<endl;
    }
    double best=0;int hi=0,ii=0,jj=0;
    for(int q=0;q<2;q++)for(int i=0;i<=96;i++)for(int j=-96;j<=96;j++){
        if(i==0&&j==0)continue;
        I E[2];for(int k=0;k<2;k++)E[k]=i*i*M[k][0]+2*i*j*M[k][1]+j*j*M[k][2];
        if(E[0].l<=0||E[1].l<=0)continue;
        I ratio=E[q]/(det[q]*E[1-q]);
        if(ratio.l>best){best=ratio.l;hi=q;ii=i;jj=j;}
    }
    I eps=(I(best)-1)/(I(best)+1);
    cout<<"rigorous arbitrary identity-isotopic registration lower ratio "<<best<<" hi "<<hi*64<<" direction "<<ii<<" "<<jj<<" common relative tensor error at least "<<eps.l<<endl;
    f<<"registered_cohomology_ratio "<<best<<" "<<hi*64<<" "<<ii<<" "<<jj<<" "<<eps.l<<"\n";
    return 0;
}
}
int main(){return marked_energy::run();}
'''
def main():
    Path('world').mkdir(exist_ok=True)
    base=spline.CPP.replace('int main(int argc,char**argv){','int original_spline_main(int argc,char**argv){')
    base=base.replace('"world/world-time-spline-sites.bin"','"previous/world-time-spline-sites.bin"')
    base=base.replace('"world/registered-chart-spline-sites.bin"','"previous/registered-chart-spline-sites.bin"')
    Path('marked.cpp').write_text(base+SOURCE)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','marked.cpp','-o','marked'],check=True)
    subprocess.run(['./marked'],check=True)
if __name__=='__main__':main()
