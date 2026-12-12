// Both quadratic forms are enclosed on the complete periodic cardinal surface and physical time interval.
#include "joined_cardinal_prefix.hpp"
struct Tile {double x0,x1,y0,y1;int k0,k1,level;double a,b;};
struct Count {long long visits=0,leaves=0,left=0;};
double tolerance,rho0;vector<double> lowerScale,upperScale,relativeNormal;
long long deadline;ofstream rest;
Tang tangent_box(int i,int j,const Tile& t,bool initial){
    int a=initial?0:t.k0,b=initial?0:t.k1;
    I u(t.x0,t.x1),v(t.y0,t.y1);
    Tang T;for(int d=0;d<2;d++){
        if(b==a+1&&(t.a>0||t.b<1)){
            V3 p=power_value(physical,a,a,i,j,u,v,d==0,d==1);
            V3 q=power_value(physical,b,b,i,j,u,v,d==0,d==1);
            for(int c=0;c<3;c++)T[d][c]=lerp(p[c],q[c],I(t.a,t.b));
        } else T[d]=power_value(physical,a,b,i,j,u,v,d==0,d==1);
    }return T;
}
array<I,3> gram(const Tang&t){
    return {norm2(t[0]),ip(t[0],t[1]),norm2(t[1])};
}
bool pass(int i,int j,const Tile& t){
    auto a=tangent_box(i,j,t,true),b=tangent_box(i,j,t,false);
    V3 u=a[0],v=a[1];for(int k=0;k<3;k++){u[k]=mid(u[k]);v[k]=mid(v[k]);}
    double x=mid(norm2(u));if(!(x>0))return false;
    double c=mid(ip(u,v))/x;
    for(int k=0;k<3;k++)v[k]=v[k]-c*u[k];
    double y=mid(norm2(v));if(!(y>0))return false;
    double f=1/sqrt(x),h=1/sqrt(y);
    a=whiten(a,f,c,h);b=whiten(b,f,c,h);
    auto ref=gram(a),movie=gram(b);
    double sl=lowerScale[t.k0],sh=upperScale[t.k0],rt=relativeNormal[t.k0];
    for(int k=t.k0+1;k<t.k1;k++){sl=min(sl,lowerScale[k]);sh=max(sh,upperScale[k]);rt=max(rt,relativeNormal[k]);}
    I lo=(I(1)-tolerance)*sq(I(1)+rho0),hi=(I(1)+tolerance)*sq(I(1)-rho0);
    I small=sq(I(sl)*(I(1)-rt)),large=sq(I(sh)*(I(1)+rt));
    // Separate lower/upper matrices. Scalars multiply the entire Gram form in matrix order.
    array<I,3> L,U;for(int k=0;k<3;k++){L[k]=small*movie[k]-lo*ref[k];U[k]=hi*ref[k]-large*movie[k];}
    return pd(L[0],L[1],L[2])&&pd(U[0],U[1],U[2]);
}
void remaining(int i,int j,const Tile&t,Count&c){
    c.left++;
    #pragma omp critical(remaining_cells)
    {rest<<i<<" "<<j<<" "<<setprecision(17)<<t.x0<<" "<<t.x1<<" "<<t.y0<<" "<<t.y1<<" "<<t.k0<<" "<<t.k1<<" "<<t.level<<" "<<t.a<<" "<<t.b<<"\n";}
}
void visit(int i,int j,Tile t,Count&c){
    if(c.visits>=350000||std::time(nullptr)>=deadline){remaining(i,j,t,c);return;}
    c.visits++;
    if(pass(i,j,t)){c.leaves++;return;}
    if(t.level>=42){remaining(i,j,t,c);return;}
    Tile l=t,r=t;l.level++;r.level++;int span=t.k1-t.k0;
    double dx=t.x1-t.x0,dy=t.y1-t.y0;
    if(span>1&&(span>9||dx<=.25||dy<=.25)){
        int z=t.k0+span/2;l.k1=z;r.k0=z;
    }else if(span==1&&dx<=.03125&&dy<=.03125&&(t.b-t.a)>2*max(dx,dy)){
        double z=(t.a+t.b)/2;l.b=z;r.a=z;
    }else if(dx>=dy){
        double z=(t.x0+t.x1)/2;l.x1=z;r.x0=z;
    }else{
        double z=(t.y0+t.y1)/2;l.y1=z;r.y0=z;
    }
    visit(i,j,l,c);visit(i,j,r,c);
}
int main(int argc,char**argv){
    if(argc!=2)return 3;deadline=stoll(argv[1]);
    ifstream meta("joined-cover.meta");int nt,nx,ny;
    if(!(meta>>nt>>nx>>ny>>tolerance>>rho0)||nt!=382||!(0<rho0&&rho0<.2&&0<tolerance&&tolerance<1))return 4;
    lowerScale.resize(nt-1);upperScale.resize(nt-1);relativeNormal.resize(nt-1);
    for(int i=0;i<nt-1;i++)if(!(meta>>lowerScale[i]>>upperScale[i]>>relativeNormal[i])||lowerScale[i]<=0||upperScale[i]<lowerScale[i]||relativeNormal[i]<0||relativeNormal[i]>rho0)return 5;
    physical={5,nx,ny,3,nt,{}};ifstream raw("joined-cover.f64",ios::binary);
    read_values(raw,physical.c,size_t(nt)*nx*ny*3);if(raw.peek()!=ifstream::traits_type::eof())return 6;
    rest.open("world/continuous-joined-material-boxes-remaining.txt");
    ofstream log("world/continuous-joined-material-tile-counts.txt");vector<Count> rows(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int ij=0;ij<nx*ny;ij++){
        int i=ij/ny,j=ij%ny;auto&c=rows[ij];
        for(int k=0;k<nt-1;k+=24){
            box_power_cache.clear();
            Tile t{0,1,0,1,k,min(nt-1,k+24),0,0,1};visit(i,j,t,c);
        }
        #pragma omp critical(tile_counts)
        {log<<i<<" "<<j<<" "<<c.visits<<" "<<c.leaves<<" "<<c.left<<"\n";if(ij%53==0)log.flush();}
    }
    Count total;for(const auto&c:rows){total.visits+=c.visits;total.leaves+=c.leaves;total.left+=c.left;}
    cout<<"true initial metric whole-cover "<<tolerance<<" "<<nx<<" "<<ny<<" "<<total.visits<<" "<<total.leaves<<" "<<total.left<<endl;
    return 0;
}
