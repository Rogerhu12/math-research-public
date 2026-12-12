// Enclose one scalar quintic field on its own periodic material grid over a cell of the actual two-section metric.
void read_logfactor(){
    int nx,ny;long long den;
    ifstream f("static-log-factor.meta");
    if(!(f>>nx>>ny>>den)||nx<6||ny<6||nx>128||ny>128||den<=0||den>=(1LL<<52)||(den&(den-1)))throw 76;
    Grid g{5,nx,ny,1,1,{}};g.c.resize(size_t(nx)*ny);
    for(auto&value:g.c){
        long long b;if(!(f>>b)||b<=-2*den||b>=2*den)throw 77;
        value=double(b)/double(den);
    }
    string tail;if(f>>tail)throw 78;shears.push_back(std::move(g));
}
I logjet(int i,int j,I u,I v,int dx,int dy){
    const auto&g=shears.back();
    I x=(I(i)+u)*I(g.nx)/I(physical.nx),y=(I(j)+v)*I(g.ny)/I(physical.ny),out;
    bool first=true;
    for(int a=int(floor(x.l));a<=int(floor(x.h));a++)for(int b=int(floor(y.l));b<=int(floor(y.h));b++){
        I ux=x-I(a),vy=y-I(b);
        double l=max(0.,ux.l),h=min(1.,ux.h),ll=max(0.,vy.l),hh=min(1.,vy.h);
        if(l>h||ll>hh)continue;
        auto z=power_value(g,0,0,a,b,I(l,h),I(ll,hh),dx,dy)[0];out=first?z:hull(out,z);first=false;
    }
    if(first)throw 79;return out;
}
I exp_logjet(I x){
    if(x.l< -2||x.h>2)throw 80;
    auto value=[](double v){I t=1;for(int k=22;k>=1;k--)t=I(1)+I(v)*t/I(k);return t+I(-0x1p-48,0x1p-48);};
    return I(value(x.l).l,value(x.h).h);
}
