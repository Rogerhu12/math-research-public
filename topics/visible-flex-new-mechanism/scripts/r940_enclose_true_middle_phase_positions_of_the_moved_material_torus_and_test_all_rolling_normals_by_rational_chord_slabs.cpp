// Quantized bordered point evaluations on the actual material torus at t=1/2.
// The initial-diameter interval engine supplies raw_shape, point, and the bounded world fields.
void precise_value(ostream& out,I x){
    double l=ldexp(lo(x),40),h=ldexp(hi(x),40);
    if(!isfinite(l)||!isfinite(h)||l>h||abs(l)>=(double)(1LL<<52)||abs(h)>=(double)(1LL<<52))throw 91;
    out<<(int64_t)floor(l)<<" "<<(int64_t)ceil(h)<<"\n";
}
int main(int argc,char**argv) {
    if(argc!=2)return 2;
    read_parameters();nets();
    ifstream scales("all-terminal-scale-factors.txt");
    scale0=readI(scales);scale1=readI(scales);scale2=readI(scales);
    ifstream gs("new-groups.txt");
    for(auto& group:groups)readgroup(gs,group);
    if(!gs||!scales)return 3;
    int count=0;cin>>count;
    if(count<1||count>100000)return 4;
    if(string(argv[1])=="raw"){
        constexpr long long denominator=1LL<<40;
        for(int k=0;k<count;k++){
            long long a,b;cin>>a>>b;
            if(a<0||b<0||a>=denominator||b>=denominator)return 5;
            a*=96;b*=32;
            int id=int(a/denominator)*32+int(b/denominator);
            I u(ldexp(double(a%denominator),-40)),v(ldexp(double(b%denominator),-40));
            J w=raw_shape(point(patches.at(id),u,v));
            V c=cross(w[1],w[2]);I jac=rt(norm2(c));
            if(lo(jac)<=0)return 6;
            V n=mul(I(-1)/jac,c);
            for(auto val:w[0])precise_value(cout,val);
            for(auto val:n)precise_value(cout,val);
        }
    } else if(string(argv[1])=="outside"){
        for(int k=0;k<count;k++){
            J y{};y[0]=readV(cin);
            J z=y;
            for(const auto& g:newer)linearGaussian(y,z,g);
            for(auto& w:z)w=mul(scale1,w);
            vector<Term> corrections;
            for(const auto& a:last)corrections.push_back({a.c,a.e,a.n,a.v,inv(sq(I(.55))),2});
            z=corrected(z,corrections);
            for(auto& w:z)w=mul(scale2,w);
            for(const auto& g:groups)z=corrected(z,g);
            for(auto val:z[0])precise_value(cout,val);
        }
    } else return 7;
    return cin&&cout?0:8;
}
