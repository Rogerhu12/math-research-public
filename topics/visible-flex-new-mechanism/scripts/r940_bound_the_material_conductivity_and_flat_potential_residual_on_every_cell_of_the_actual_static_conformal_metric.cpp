struct ResidualBounds {
    long long leaves=0,visits=0;
    double residual=0,lambda=1,trialLo=1e90,trialHi=-1e90;
    I area=0;
};
double goalResidual,goalConductivity;
void potential_box(int i,int j,double x0,double x1,double y0,double y1,int depth,ResidualBounds&out){
    I u(x0,x1),v(y0,y1),k;
    auto A=tensor_jet(i,j,u,v);
    Minors minors{};I det=area2(A,minors);bool ok=det.l>0&&gauss(A,k);
    I residual,lambda,trial,rho;
    if(ok){
        I a=dot6(A[0],A[0]),b=dot6(A[0],A[1]),c=dot6(A[1],A[1]);
        auto vp=[&](int dx,int dy){return power_value(shears[0],0,0,i,j,u,v,dx,dy)[0];};
        I vx=vp(1,0),vy=vp(0,1);
        I X=(c*vx-b*vy)/det,Y=(a*vy-b*vx)/det;
        I h[3];int dx[]={2,1,0},dy[]={0,1,2};
        for(int z=0;z<3;z++)h[z]=vp(dx[z],dy[z])-dot6(A[z+2],A[0])*X-dot6(A[z+2],A[1])*Y;
        I rootDet=root(det);
        residual=k*factor*rootDet+(c*h[0]-I(2)*b*h[1]+a*h[2])/rootDet;
        I gap=sq(a-c)+I(4)*sq(b);
        // Trace/eigenvalue identity, including an exactly repeated eigenvalue.
        I s=root(I(max(0.,gap.l),max(0.,gap.h)));
        I denom=a+c+s;
        lambda=denom.l>0?I(2)*rootDet/denom:I(0);
        auto f=logjet(i,j,u,v,0,0);
        trial=vp(0,0)+f/I(2);rho=factor*rootDet*exp_logjet(f);
        ok=lambda.l>0;
    }
    ++out.visits;
    double B=ok?max(abs(residual.l),abs(residual.h)):0.;
    if(ok&&((B<=goalResidual&&lambda.l>=goalConductivity)||depth>=10)){
        ++out.leaves;out.residual=max(out.residual,B);out.lambda=min(out.lambda,lambda.l);
        out.trialLo=min(out.trialLo,trial.l);out.trialHi=max(out.trialHi,trial.h);
        out.area=out.area+rho*(I(x1)-I(x0))*(I(y1)-I(y0));
        return;
    }
    if(depth>=20)throw 210;
    if(x1-x0>=y1-y0){
        double m=.5*(x1+x0);potential_box(i,j,x0,m,y0,y1,depth+1,out);potential_box(i,j,m,x1,y0,y1,depth+1,out);
    }else{
        double m=.5*(y1+y0);potential_box(i,j,x0,x1,y0,m,depth+1,out);potential_box(i,j,x0,x1,m,y1,depth+1,out);
    }
}
int main(){
    verify_cardinal_six_jet();
    int nx,ny,w;long long cn,cd;
    ifstream m("potential-cover.meta");
    if(!(m>>nx>>ny>>w>>cn>>cd>>goalResidual>>goalConductivity)||nx!=97||ny!=101||w<=0||w>=8||cn<=0||cd<=0||cn>=(1LL<<52)||cd>=(1LL<<52))return 2;
    for(int a=0;a<6;a++)weight[a]=I(a<3?8-w:w)/I(8);
    factor=I(double(cn))/I(double(cd));
    physical={5,nx,ny,3,2,{}};ifstream net("potential-reference.f64",ios::binary);
    read_values(net,physical.c,size_t(2)*nx*ny*3);if(net.peek()!=ifstream::traits_type::eof())return 3;
    Grid pot{5,nx,ny,1,1,{}};ifstream val("trial-potential.f64",ios::binary);
    read_values(val,pot.c,size_t(nx)*ny);if(val.peek()!=ifstream::traits_type::eof())return 4;
    shears.push_back(std::move(pot));read_logfactor();
    vector<ResidualBounds> table(nx*ny);
    #pragma omp parallel for schedule(dynamic,1) num_threads(3)
    for(int t=0;t<nx*ny;t++){
        box_power_cache.clear();
        potential_box(t/ny,t%ny,0,1,0,1,0,table[t]);
    }
    ofstream s("world/area-and-flat-potential-continuous-tile-bounds.txt");s<<setprecision(17);
    for(int t=0;t<nx*ny;t++){
        const auto&v=table[t];s<<t<<" "<<v.visits<<" "<<v.leaves<<" "<<v.lambda<<" "<<v.residual<<" "<<v.trialLo<<" "<<v.trialHi<<" "<<v.area.l<<" "<<v.area.h<<"\n";
    }
}
