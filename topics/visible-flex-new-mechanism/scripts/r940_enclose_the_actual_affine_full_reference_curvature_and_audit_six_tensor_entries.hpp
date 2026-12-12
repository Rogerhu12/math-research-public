void affine_audit(){
    ifstream f("metric-audit-sites.txt");ofstream o("affine-audit-intervals.txt");o<<setprecision(17);
    double x,y,t;
    while(f>>x>>y>>t){
        V2 q={I(x),I(y)},z=q;J2 A={V2{1,0},V2{0,1}};
        const auto tc=within(cknots,t,t),tw=within(wknots,t,t);
        registration(z,A,I(t),tc);
        Tang live={evaluate(physical,z,tw,1,0),evaluate(physical,z,tw,0,1)},e;
        for(int i=0;i<2;i++)for(int j=0;j<3;j++)e[i][j]=A[i][0]*live[0][j]+A[i][1]*live[1][j];
        auto a=apply_reference(initial_tang(q));auto P=affine_gram(I(t));
        I h[]={quadratic(e[0],P),cross_gram(e[0],P,e[1]),quadratic(e[1],P),norm2(a[0]),ip(a[0],a[1]),norm2(a[1])};
        for(I w:h)o<<w.l<<" "<<w.h<<" ";o<<"\n";
    }
}
V3 static_vector(V2 q,int dx,int dy){
    auto v=evaluate(physical,q,{0,I(0)},dx,dy);
    V3 z{};for(int i=0;i<3;i++)for(int j=0;j<3;j++)z[j]=z[j]+v[i]*fixed_reference[3*i+j];return z;
}
I static_normalized_K(V2 q){
    auto a=static_vector(q,1,0),b=static_vector(q,0,1);
    V3 n{a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};
    I D=norm2(n);if(D.l<=0)return I(-1.e100,1.e100);
    I c=ip(n,static_vector(q,2,0)),d=ip(n,static_vector(q,1,1)),e=ip(n,static_vector(q,0,2));
    I radius=I(258859401)/I(1000000000);
    return sq(radius)*(c*e-sq(d))/sq(D);
}
void static_reference_curvature(){
    struct R{double l,h,b,t;int depth;};
    vector<R> boxes;
    for(int i=0;i<32;i++)for(int j=0;j<32;j++)boxes.push_back({i/32.,(i+1)/32.,j/32.,(j+1)/32.,0});
    int visit=0,good=0,left=0,bad=0;double lo=1.e100,hi=-1.e100;
    ofstream pending("world/static-reference-curvature-remainders.txt"),breach("world/static-reference-curvature-witness.txt");
    pending<<setprecision(17);breach<<setprecision(17);
    auto end=std::time(nullptr)+240;
    while(!boxes.empty()){
        auto z=boxes.back();boxes.pop_back();
        if(bad||std::time(nullptr)>=end||z.depth>26){pending<<z.l<<" "<<z.h<<" "<<z.b<<" "<<z.t<<"\n";left++;continue;}
        visit++;I v=static_normalized_K({I(z.l,z.h),I(z.b,z.t)});
        if(v.l>=-1&&v.h<=1){good++;lo=min(lo,v.l);hi=max(hi,v.h);continue;}
        if(v.l>1||v.h< -1){bad++;breach<<z.l<<" "<<z.h<<" "<<z.b<<" "<<z.t<<" "<<v.l<<" "<<v.h<<"\n";continue;}
        if(z.depth%2==0){double m=.5*(z.l+z.h);boxes.push_back({z.l,m,z.b,z.t,z.depth+1});boxes.push_back({m,z.h,z.b,z.t,z.depth+1});}
        else {double m=.5*(z.b+z.t);boxes.push_back({z.l,z.h,z.b,m,z.depth+1});boxes.push_back({z.l,z.h,m,z.t,z.depth+1});}
    }
    ofstream summary("world/static-reference-curvature-range.txt");summary<<setprecision(17)<<visit<<" "<<good<<" "<<left<<" "<<bad<<" "<<lo<<" "<<hi<<"\n";
}
