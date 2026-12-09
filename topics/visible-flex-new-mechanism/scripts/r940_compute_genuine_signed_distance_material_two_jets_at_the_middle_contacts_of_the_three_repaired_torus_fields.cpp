// Evaluate the genuine raw two-jet on dyadic parameter boxes in native patch units.
void precise_value(ostream& out,I x){
    double l=ldexp(lo(x),40),h=ldexp(hi(x),40);
    if(!isfinite(l)||!isfinite(h)||l>h||abs(l)>=(double)(1LL<<52)||abs(h)>=(double)(1LL<<52))throw 91;
    out<<(int64_t)floor(l)<<" "<<(int64_t)ceil(h)<<" ";
}
int main(int argc,char**argv) {
    if(argc!=2)return 2;
    read_parameters();nets();
    ifstream scales("all-terminal-scale-factors.txt");
    scale0=readI(scales);scale1=readI(scales);scale2=readI(scales);
    ifstream gs("new-groups.txt");
    for(auto& group:groups)readgroup(gs,group);
    if(!gs||!scales)return 3;
    constexpr long long unit=1LL<<40;
    int count=0;cin>>count;
    if(count<1||count>100000)return 4;
    for(int k=0;k<count;k++){
        J w;
        if(string(argv[1])=="jets"){
            long long al,ah,bl,bh;cin>>al>>ah>>bl>>bh;
            if(al<0||ah>=unit||bl<0||bh>=unit||al>ah||bl>bh)return 5;
            al*=96;ah*=96;bl*=32;bh*=32;
            long long a0=al/unit,a1=ah/unit,b0=bl/unit,b1=bh/unit;
            if(a1-a0>1||b1-b0>1)return 6;
            bool placed=false;
            for(long long i=a0;i<=a1;i++)for(long long j=b0;j<=b1;j++){
                long long u0=max(0LL,al-i*unit),u1=min(unit,ah-i*unit);
                long long v0=max(0LL,bl-j*unit),v1=min(unit,bh-j*unit);
                I u=box(ldexp(double(u0),-40),ldexp(double(u1),-40));
                I v=box(ldexp(double(v0),-40),ldexp(double(v1),-40));
                J piece=raw_shape(point(patches.at(int(i*32+j)),u,v));
                if(placed)for(int g=0;g<6;g++)for(int ax=0;ax<3;ax++)
                    w[g][ax]=box(min(lo(w[g][ax]),lo(piece[g][ax])),max(hi(w[g][ax]),hi(piece[g][ax])));
                else w=piece;
                placed=true;
            }
        }else if(string(argv[1])=="outside"){
            J y;for(auto& v:y)v=readV(cin);
            J z=y;
            for(const auto& g:newer)linearGaussian(y,z,g);
            for(auto& v:z)v=mul(scale1,v);
            vector<Term> corrections;
            for(const auto& a:last)corrections.push_back({a.c,a.e,a.n,a.v,inv(sq(I(.55))),2});
            z=corrected(z,corrections);
            for(auto& v:z)v=mul(scale2,v);
            for(const auto& g:groups)z=corrected(z,g);
            w=z;
        }else return 7;
        for(const auto& v:w)for(auto x:v)precise_value(cout,x);
        cout<<"\n";
    }
    return cin&&cout?0:8;
}
