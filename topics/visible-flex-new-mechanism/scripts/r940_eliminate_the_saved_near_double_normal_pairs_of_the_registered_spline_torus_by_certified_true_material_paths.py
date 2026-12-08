"""Screen only the retained two-foot boxes against true short material paths on their fixed world spline."""
from pathlib import Path
import subprocess
import spline
SOURCE=r'''
namespace spline_path_bounds {
struct MetricBound {I a,b,c;};
MetricBound unite(MetricBound a,MetricBound b){return {hull(a.a,b.a),hull(a.b,b.b),hull(a.c,b.c)};}
array<array<vector<MetricBound>,7>,7> M0;
struct Cell{double x0,x1,y0,y1;};
MetricBound metric(const P&p,const P&q){
    V u=scalev(5,subv(p[1][0],p[0][0])),v=scalev(5,subv(p[0][1],p[0][0]));
    for(auto w:{&p,&q})for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        if(i<5)cover(u,scalev(5,subv((*w)[i+1][j],(*w)[i][j])));
        if(j<5)cover(v,scalev(5,subv((*w)[i][j+1],(*w)[i][j])));
    }return {length_sq(u),dot3(u,v),length_sq(v)};
}
void table(const vector<P>&A,const vector<P>&B){
    for(int k=0;k<7;k++)for(int l=0;l<7;l++){auto &a=M0[k][l];a.resize(n*m);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){int z=i*m+j;
            if(k==0&&l==0)a[z]=metric(A[z],B[z]);
            else if(k>0){auto &h=M0[k-1][l];a[z]=unite(h[z],h[wrap(i+(1<<(k-1)),n)*m+j]);}
            else {auto &h=M0[k][l-1];a[z]=unite(h[z],h[i*m+wrap(j+(1<<(l-1)),m)]);}
        }
    }
}
MetricBound region(double lo,double hi,double low,double high){
    int a=floor(lo),b=floor(hi),c=floor(low),d=floor(high);
    if(b-a>=n-1){a=0;b=n-1;}if(d-c>=m-1){c=0;d=m-1;}
    int u=0,v=0;while(2*(1<<u)<=b-a+1)u++;while(2*(1<<v)<=d-c+1)v++;
    auto &g=M0[u][v];MetricBound M=g[wrap(a,n)*m+wrap(c,m)];
    for(int i:{a,b+1-(1<<u)})for(int j:{c,d+1-(1<<v)})
        M=unite(M,g[wrap(i,n)*m+wrap(j,m)]);return M;
}
double arc(Cell A,Cell B,int steps){
    // All endpoints relevant to the spatial boxes are short dyadic rationals. The chart lift is continuous on the whole route.
    I dx(B.x0-A.x1,B.x1-A.x0),dy(B.y0-A.y1,B.y1-A.y0),z=0;
    I du=sq(dx),dv=sq(dy),xy=2*dx*dy;
    for(int k=0;k<steps;k++){
        double a=(double)k/steps,b=(double)(k+1)/steps;
        double ulo=min((1-a)*A.x0+a*B.x0,(1-b)*A.x0+b*B.x0);
        double uhi=max((1-a)*A.x1+a*B.x1,(1-b)*A.x1+b*B.x1);
        double vlo=min((1-a)*A.y0+a*B.y0,(1-b)*A.y0+b*B.y0);
        double vhi=max((1-a)*A.y1+a*B.y1,(1-b)*A.y1+b*B.y1);
        auto g=region(ulo,uhi,vlo,vhi);I speed=du*g.a+xy*g.b+dv*g.c;
        if(speed.h<=0)continue;
        z=z+root(I(speed.h))/I(steps);
    }return z.h;
}
double upper_length(Cell a,Cell b,double aim,int nstage){
    int ix=int(round((a.x0+a.x1-b.x0-b.x1)/(2*n))),iy=int(round((a.y0+a.y1-b.y0-b.y1)/(2*m)));
    b.x0+=ix*n;b.x1+=ix*n;b.y0+=iy*m;b.y1+=iy*m;
    double cut=arc(a,b,1);if(cut<aim)return cut;
    cut=min(cut,arc(a,b,4));if(cut<aim)return cut;
    cut=min(cut,arc(a,b,nstage));if(cut<aim)return cut;
    // Parameter-ordered rectangular routes are admissible as well.
    Cell p{b.x0,b.x1,a.y0,a.y1},q{a.x0,a.x1,b.y0,b.y1};
    // The free coordinate on the first leg is exactly constant; use a segment bound with zero width difference.
    auto leg=[&](Cell c,Cell d,bool along){
        auto B0=region(min(c.x0,d.x0),max(c.x1,d.x1),min(c.y0,d.y0),max(c.y1,d.y1));
        I speed=along?B0.a:B0.c,delta=along?I(d.x0-c.x1,d.x1-c.x0):I(d.y0-c.y1,d.y1-c.y0);
        return I(mag(delta))*root(I(max(1e-280,speed.h)));};
    return min({cut,(leg(a,p,true)+leg(p,b,false)).h,(leg(a,q,false)+leg(q,b,true)).h});
}
void halve(Cell &a,int dim,int side){double *l=dim==0?&a.x0:&a.y0,*h=dim==0?&a.x1:&a.y1;double mid=(*l+*h)*.5;if(side)*l=mid;else *h=mid;}
int run(){
    setup();is_chart=false;ifstream ri("previous/certified-spline-radius.txt");double ru,D;
    if(!(ri>>ru>>D)||D<2.657||D>2.658001)return 11;
    // Use the exact certified test radius, rounding pi*r down for the strict length comparison.
    double threshold=(PI*I(2658)/I(10000)).l;
    ifstream in("previous/remaining-doubly-normal-material-pairs.txt");if(!in)return 12;
    ofstream out("world/remaining-nonlocal-short-normal-chord-boxes.txt"),rep("world/material-length-elimination.txt");int t,i,j,d;long long addr;
    long long total=0,passed=0,res=0;int last=-1,pi=-1,pj=-1;bool whole=false;long long orig=0,ind=0,carry=0,groups=0;
    vector<P>A=loadphase(0),B;
    auto flush=[&](){if(last<0)return;rep<<last<<" "<<orig<<" "<<ind<<" "<<carry<<" "<<groups<<"\n";rep.flush();
        cout<<"saved remote-pair material slab "<<last<<" removed whole-cluster "<<orig<<" actual subcells "<<ind<<" residual "<<carry<<" groups "<<groups<<endl;};
    while(in>>t>>i>>j>>d>>addr){
        if(t!=last){flush();orig=ind=carry=groups=0;if(last!=-1)A=move(B);if(last!=-1&&t!=last+1)A=loadphase(t);
            B=loadphase(t+1);table(A,B);last=t;pi=pj=-1;}
        Cell a{double(i/m),double(i/m+1),double(i%m),double(i%m+1)},b{double(j/m),double(j/m+1),double(j%m),double(j%m+1)};
        if(i!=pi||j!=pj){groups++;whole=upper_length(a,b,threshold,16)<threshold;pi=i;pj=j;}
        total++;if(whole){orig++;passed++;continue;}
        long long v=addr;int ds[30];for(int k=d-1;k>=0;k--){ds[k]=v%16;v/=16;}
        for(int k=0;k<d;k++){int dim=ds[k]/2;if(dim<2)halve(a,dim,ds[k]%2);else if(dim<4)halve(b,dim-2,ds[k]%2);}
        if(upper_length(a,b,threshold,8)<threshold){ind++;passed++;continue;}
        out<<t<<" "<<i<<" "<<j<<" "<<d<<" "<<addr<<"\n";res++;carry++;
    }
    if(!in.eof()||total!=8534489)return 13;flush();cout<<"whole saved cover at true curvature radius "<<threshold<<" input "<<total
        <<" reach-conditional exclusions "<<passed<<" still remote "<<res<<endl;return 0;
}
}
int main(){return spline_path_bounds::run();}
'''
def main():
    Path('world').mkdir(exist_ok=True)
    base=spline.CPP.replace('int main(int argc,char**argv){','int world_original_main(int argc,char**argv){')
    base=base.replace('"world/world-time-spline-sites.bin"','"previous/world-time-spline-sites.bin"')
    Path('routes.cpp').write_text(base+SOURCE)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','routes.cpp','-o','routes'],check=True)
    subprocess.run(['./routes'],check=True)
if __name__=='__main__':main()
