using PencilCoefficients = array<I,4>;
using PencilRange = array<I,6>;
array<array<PencilCoefficients,7>,435> physical_inverse;
array<array<PencilRange,435>,9> inverse_spans;

PencilRange range_merge(const PencilRange &a,const PencilRange &b){
    PencilRange v;
    for(int j=0;j<6;j++)v[j]=I(min(a[j].l,b[j].l),max(a[j].h,b[j].h));
    return v;
}

I blossom(PencilCoefficients v,double a,double b,double c){
    double parameters[3]={a,b,c};
    for(int j=0;j<3;j++)for(int i=0;i<3-j;i++)v[i]=lerp(v[i],v[i+1],I(parameters[j]));
    return v[0];
}

PencilRange restricted_inverse(int k,double a,double b){
    PencilRange ans;
    const auto &coeff=physical_inverse[k];
    for(int j=0;j<4;j++){
        double x[3]={a,a,a};
        for(int s=0;s<j;s++)x[s]=b;
        auto value=[&](int component){
            return a==0.&&b==1.?coeff[component][j]:blossom(coeff[component],x[0],x[1],x[2]);
        };
        I denom=value(6);
        if(!(denom.l>0.))throw runtime_error("nonpositive Bernstein denominator of the real inverse");
        for(int m=0;m<6;m++){
            I v=value(m)/denom;
            ans[m]=j?I(min(ans[m].l,v.l),max(ans[m].h,v.h)):v;
        }
    }
    return ans;
}

void load_actual_inverse(){
    ifstream in("actual-inverse-spatial-coefficients.meta");
    for(int k=0;k<435;k++)for(auto &component:physical_inverse[k])for(auto &coefficient:component){
        double lo,hi;if(!(in>>lo>>hi)||lo>hi||!isfinite(lo)||!isfinite(hi))throw runtime_error("invalid inverse pencil coefficient");
        coefficient=I(lo,hi);
    }
    string extra;if(in>>extra)throw runtime_error("unexpected extra coefficient");
    for(int k=0;k<435;k++)inverse_spans[0][k]=restricted_inverse(k,0,1);
    for(int j=1;(1<<j)<=435;j++)for(int k=0;k+(1<<j)<=435;k++)
        inverse_spans[j][k]=range_merge(inverse_spans[j-1][k],inverse_spans[j-1][k+(1<<(j-1))]);
}

PencilRange real_inverse_range(const Tile &t){
    int n=t.k1-t.k0;
    if(n<1||t.k0<0||t.k1>435)throw runtime_error("invalid physical interval");
    if(n==1){
        if(t.a==0.&&t.b==1.)return inverse_spans[0][t.k0];
        using CacheKey=tuple<int,double,double>;
        static thread_local map<CacheKey,PencilRange> saved;
        CacheKey key{t.k0,t.a,t.b};auto it=saved.find(key);
        if(it!=saved.end())return it->second;
        if(saved.size()>16384)saved.clear();
        auto v=restricted_inverse(t.k0,t.a,t.b);
        saved.emplace(key,v);
        return v;
    }
    int j=0;while((2<<j)<=n)j++;
    return range_merge(inverse_spans[j][t.k0],inverse_spans[j][t.k1-(1<<j)]);
}

array<I,3> inverse_correction(const Tang&v,const Tile&t){
    auto m=real_inverse_range(t);
    auto entry=[&](int a,int b){
        const auto &x=v[a],&y=v[b];
        if(a==b)return m[0]*sq(x[0])+m[3]*sq(x[1])+m[5]*sq(x[2])
            +I(2)*(m[1]*x[0]*x[1]+m[2]*x[0]*x[2]+m[4]*x[1]*x[2]);
        return m[0]*x[0]*y[0]+m[3]*x[1]*y[1]+m[5]*x[2]*y[2]
            +m[1]*(x[0]*y[1]+x[1]*y[0])+m[2]*(x[0]*y[2]+x[2]*y[0])+m[4]*(x[1]*y[2]+x[2]*y[1]);
    };
    return {entry(0,0),entry(0,1),entry(1,1)};
}
