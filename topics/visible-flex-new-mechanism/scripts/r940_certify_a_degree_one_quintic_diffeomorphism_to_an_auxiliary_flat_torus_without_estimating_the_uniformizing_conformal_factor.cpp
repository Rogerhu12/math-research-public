// The flat comparison form has determinant one. Check its two singular values on the actual fixed tensor.
struct ChartBounds {long long visits=0, leaves=0;double K=1,world=0,jac=1e90;};
I qa,qb;
I distortion(I defect){
    double m=max(0.,defect.h);I r(0);
    if(m>0){I upper=I(m)*(I(4)+I(m)); r=root(I(upper.h));}
    I top=1+(I(m)+r)/2;return I(1.,top.h);
}

void chart_box(int i,int j,double x0,double x1,double y0,double y1,int depth,ChartBounds& out){
    I u(x0,x1),v(y0,y1);Jet t{};
    for(int n=0;n<2;n++)for(int h=0;h<2;h++){
        V3 z=power_value(physical,h,h,i,j,u,v,1-n,n);
        for(int a=0;a<3;a++)t[n][3*h+a]=z[a];
    }
    Minors minor{};I det=area2(t,minor),a=dot6(t[0],t[0]),b=dot6(t[0],t[1]);
    V3 dx=power_value(shears[0],0,0,i,j,u,v,1,0),dy=power_value(shears[0],0,0,i,j,u,v,0,1);
    dx[0]=dx[0]+1;dy[1]=dy[1]+1;
    I jac=dx[0]*dy[1]-dx[1]*dy[0];++out.visits;
    if(a.l>0 && det.l>0 && jac.l>0){
        I s=root(qa),rt=root(det),X=s*dx[0]+qb*dx[1]/s,Y=dx[1]/s;
        I A=s*dy[0]+qb*dy[1]/s,B=dy[1]/s;
        I defect=(sq(a*A-b*X+rt*Y)+sq(a*B-b*Y-rt*X))/(a*rt*jac);
        I K=distortion(defect);
        I rho=factor*rt*exp_logjet(logjet(i,j,u,v,0,0));
        I lip=root(K*rho/jac);
        if((K.h<=1.16 && lip.h<=12.) || depth>=10){
            ++out.leaves;out.K=max(out.K,K.h);out.world=max(out.world,lip.h);out.jac=min(out.jac,jac.l);return;
        }
    }
    if(depth>=20)throw 311;
    if(x1-x0>=y1-y0){
        double m=.5*(x0+x1);chart_box(i,j,x0,m,y0,y1,depth+1,out);chart_box(i,j,m,x1,y0,y1,depth+1,out);
    } else {
        double m=.5*(y0+y1);chart_box(i,j,x0,x1,y0,m,depth+1,out);chart_box(i,j,x0,x1,m,y1,depth+1,out);
    }
}
int main(){
    verify_cardinal_six_jet();
    I zero=distortion(I(0)),wide=distortion(I(0,1));
    if(!(zero.l==1 && zero.h>=1 && wide.l==1 && wide.h>=2.618033988749894))return 7;
    int nx,ny,w;long long cn,cd,sa,sb;
    ifstream m("auxiliary-chart.meta");
    if(!(m>>nx>>ny>>w>>cn>>cd>>sa>>sb) || nx!=97 || ny!=101 || w<=0 || w>=8 || cn<=0 || cd<=0 ||
       max(cn,cd)>=(1LL<<52) || sa<=0 || sa>=(1LL<<50) || llabs(sb)>=(1LL<<50))return 3;
    qa=I(double(sa))/I(double(1LL<<28));qb=I(double(sb))/I(double(1LL<<28));
    for(int a=0;a<6;a++)weight[a]=I(a<3?8-w:w)/I(8);
    factor=I(double(cn))/I(double(cd));physical={5,nx,ny,3,2,{}};
    ifstream net("potential-reference.f64",ios::binary);read_values(net,physical.c,size_t(2)*nx*ny*3);
    Grid pot{5,nx,ny,2,1,{}};ifstream val("auxiliary-harmonic-map.f64",ios::binary);
    read_values(val,pot.c,size_t(nx)*ny*2);
    if(net.peek()!=ifstream::traits_type::eof() || val.peek()!=ifstream::traits_type::eof())return 4;
    shears.push_back(std::move(pot));read_logfactor();vector<ChartBounds> table(nx*ny);
    vector<int> error(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int j=0;j<nx*ny;j++){
        try {box_power_cache.clear();chart_box(j/ny,j%ny,0,1,0,1,0,table[j]);}
        catch(int code){error[j]=code;}
    }
    int retries=0;
    for(int j=0;j<nx*ny;j++)if(error[j]){
        if(error[j]!=311){cerr<<"unexpected auxiliary chart error "<<j<<" "<<error[j]<<endl;return 6;}
        ++retries;
    }
    if(retries){cout<<"unresolved material cells on this exact chart "<<retries<<endl;return 5;}
    ofstream z("world/true-periodic-auxiliary-chart-tile-bounds.txt");z<<setprecision(17);
    for(int j=0;j<nx*ny;j++){auto& b=table[j];z<<j<<" "<<b.visits<<" "<<b.leaves<<" "<<b.K<<" "<<b.world<<" "<<b.jac<<"\n";}
}
