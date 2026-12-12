// Exact dyadic static tensor components on their own spatial lattice.
I full_alpha=0;array<I,3> component_units{};
void read_full_tensor(){
    int nx,ny,a,b;long long den,alpha;ifstream in("full-static-metric.meta");
    if(!(in>>nx>>ny>>den>>alpha>>a>>b)||nx<6||ny<6||nx>128||ny>128||den<=0||den>=(1LL<<47)||(den&(den-1))||abs(alpha)>=den||abs(a)>20||abs(b)>20)throw 83;
    full_alpha=I(double(alpha)/double(den));
    component_units={I(ldexp(1.,2*a)),I(ldexp(1.,a+b)),I(ldexp(1.,2*b))};
    Grid g{5,nx,ny,3,1,{}};g.c.resize(size_t(nx)*ny*3);
    for(double&value:g.c){long long z;if(!(in>>z)||z<=-2*den||z>=2*den)throw 84;value=double(z)/double(den);}
    string last;if(in>>last)throw 85;shears.push_back(std::move(g));
}
V3 static_tensor_jet(int i,int j,I u,I v,int dx=0,int dy=0){
    const Grid&g=shears.back();I x=(I(i)+u)*I(g.nx)/I(physical.nx),y=(I(j)+v)*I(g.ny)/I(physical.ny);V3 ans{};bool found=false;
    for(int a=int(floor(x.l));a<=int(floor(x.h));a++)for(int b=int(floor(y.l));b<=int(floor(y.h));b++){
        I ux=x-I(a),vy=y-I(b);double l=max(0.,ux.l),h=min(1.,ux.h),ll=max(0.,vy.l),hh=min(1.,vy.h);
        if(l>h||ll>hh)continue;
        V3 val=power_value(g,0,0,a,b,I(l,h),I(ll,hh),dx,dy);
        for(int k=0;k<3;k++)ans[k]=found?hull(ans[k],val[k]):val[k];found=true;
    }
    if(!found)throw 86;for(int k=0;k<3;k++)ans[k]=ans[k]*component_units[k];return ans;
}
