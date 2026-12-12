array<array<I,4>,435> material_clock_bernstein;
array<array<I,3>,435> material_clock_velocity;
void load_squared_clock(){
    ifstream in("actual-scalar-Bernstein-and-derivative.txt");
    auto read=[&](I &v){double l,h;if(!(in>>l>>h)||!isfinite(l)||!isfinite(h)||l>h)throw runtime_error("invalid clock coefficient");v=I(l,h);};
    for(int k=0;k<435;k++){
        for(auto &v:material_clock_bernstein[k])read(v);
        for(auto &v:material_clock_velocity[k])read(v);
    }
    string extra;if(in>>extra)throw runtime_error("extra clock data");
}
template<size_t N>I clock_hull(array<I,N> c,double a,double b){
    I value;for(size_t s=0;s<N;s++){
        auto d=c;
        for(size_t j=0;j<N-1;j++)for(size_t i=0;i<N-j-1;i++)
            d[i]=lerp(d[i],d[i+1],I(j<s?b:a));
        value=s?I(min(value.l,d[0].l),max(value.h,d[0].h)):d[0];
    }
    return value;
}
I clock_bounds(const Tile&t){
    if(t.k0<0||t.k1>435||t.k1<=t.k0)throw runtime_error("invalid physical time box");
    if(t.k1==t.k0+1)return clock_hull(material_clock_bernstein[t.k0],t.a,t.b);
    I value=material_clock_bernstein[t.k0][0];
    for(int k=t.k0;k<t.k1;k++)for(auto v:material_clock_bernstein[k])value=I(min(value.l,v.l),max(value.h,v.h));
    return value;
}
I clock_derivative(const Tile&t){
    if(t.k1!=t.k0+1)throw runtime_error("one edge required");
    return clock_hull(material_clock_velocity[t.k0],t.a,t.b);
}
