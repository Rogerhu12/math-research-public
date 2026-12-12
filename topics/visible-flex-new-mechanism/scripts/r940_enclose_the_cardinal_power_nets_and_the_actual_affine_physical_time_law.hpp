struct PowerNet {
    array<array<array<I,6>,6>,3> p{};
    V3 range{};
};
using PowerWeights=array<array<I,6>,6>;
PowerWeights power_weights(int degree){
    PowerWeights old{};old[0][0]=I(1);
    for(int p=1;p<=degree;p++){
        PowerWeights next{};
        for(int j=0;j<=p;j++)for(int k=0;k<=p;k++){
            I z=0;
            if(j>0){if(k<p)z=z+(p-j+.5)*old[j-1][k];if(k)z=z+old[j-1][k-1];}
            if(j<p){if(k<p)z=z+(j+.5)*old[j][k];if(k)z=z-old[j][k-1];}
            next[j][k]=z/I(p);
        }
        old=next;
    }
    return old;
}
PowerNet make_power(const Grid&g,int jtime,int i,int j,int dx,int dy){
    static const array<PowerWeights,6> all=[](){
        array<PowerWeights,6> a{};for(int p=0;p<6;p++)a[p]=power_weights(p);return a;
    }();
    const int px=g.degree-dx,py=g.degree-dy,ix=i-(g.degree-1)/2+dx,iy=j-(g.degree-1)/2+dy;
    PowerNet z;const auto&wx=all[px];const auto&wy=all[py];
    for(int h=0;h<g.dim;h++){
        I middle=mid(control(g,jtime,ix+px/2,iy+py/2,h,dx,dy));
        array<array<I,6>,6> v{};
        for(int a=0;a<=px;a++)for(int b=0;b<=py;b++){
            I q=control(g,jtime,ix+a,iy+b,h,dx,dy);
            z.range[h]=(a==0&&b==0)?q:hull(z.range[h],q);
            for(int k=0;k<=py;k++)v[a][k]=v[a][k]+wy[b][k]*(q-middle);
        }
        for(int a=0;a<=px;a++)for(int l=0;l<=px;l++)for(int b=0;b<=py;b++)
            z.p[h][l][b]=z.p[h][l][b]+wx[a][l]*v[a][b];
        z.p[h][0][0]=z.p[h][0][0]+middle;
    }
    return z;
}
using Square3=array<array<I,3>,3>;
thread_local unordered_map<uint64_t,PowerNet> box_power_cache;
const PowerNet& power_at(const Grid&g,int lo,int hi,int i,int j,int dx,int dy){
    const int gid=(&g==&physical)?0:1+int(&g-shears.data());
    i=wrap_index(i,g.nx);j=wrap_index(j,g.ny);
    if(gid<0||gid>255||lo<0||hi<lo||hi>=2048||g.nx>=2048||g.ny>=2048)throw 49;
    uint64_t key=uint64_t(gid);
    for(int w:{lo,hi,i,j})key=key*2048+w;
    key=(key*3+dx)*3+dy;
    auto found=box_power_cache.find(key);if(found!=box_power_cache.end())return found->second;
    PowerNet z;
    if(lo==hi)z=make_power(g,lo,i,j,dx,dy);
    else{
        int pivot=(lo+hi)/2;
        z=power_at(g,lo,pivot,i,j,dx,dy);
        const auto&u=power_at(g,pivot+1,hi,i,j,dx,dy);
        for(int h=0;h<g.dim;h++){
            z.range[h]=hull(z.range[h],u.range[h]);
            for(int a=0;a<=g.degree-dx;a++)for(int b=0;b<=g.degree-dy;b++)
                z.p[h][a][b]=hull(z.p[h][a][b],u.p[h][a][b]);
        }
    }
    return box_power_cache.emplace(key,std::move(z)).first->second;
}
V3 power_value(const Grid&g,int lo,int hi,int i,int j,I u,I v,int dx,int dy){
    const auto&z=power_at(g,lo,hi,i,j,dx,dy);
    const int px=g.degree-dx,py=g.degree-dy;
    u=u-.5;v=v-.5;V3 value{};
    for(int h=0;h<g.dim;h++){
        I answer=0;
        for(int a=px;a>=0;a--){
            I y=z.p[h][a][py];
            for(int b=py-1;b>=0;b--)y=y*v+z.p[h][a][b];
            answer=(a==px)?y:answer*u+y;
        }
        value[h]=both(answer,z.range[h]);
    }
    return value;
}
V3 eval_cell(const Grid&g,int i,int j,I u,I v,Time time,int dx,int dy){
    if(time.last>=0)return power_value(g,time.j,time.last,i,j,u,v,dx,dy);
    V3 a=power_value(g,time.j,time.j,i,j,u,v,dx,dy);
    if(time.w.h==0)return a;
    V3 b=power_value(g,time.j+1,time.j+1,i,j,u,v,dx,dy);
    for(int h=0;h<g.dim;h++)a[h]=lerp(a[h],b[h],time.w);
    return a;
}

vector<double> affine_knots;vector<Square3> moving_gram;
array<double,9> fixed_reference{};
Tang apply_reference(Tang T){
    Tang Z{};
    for(int i=0;i<2;i++)for(int j=0;j<3;j++)for(int h=0;h<3;h++)Z[i][j]=Z[i][j]+T[i][h]*fixed_reference[3*h+j];
    return Z;
}
Square3 affine_gram(I t){
    Time u=within(affine_knots,t.l,t.h);Square3 S=moving_gram[u.j];
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        if(u.last>=0)for(int k=u.j+1;k<=u.last;k++)S[i][j]=hull(S[i][j],moving_gram[k][i][j]);
        else S[i][j]=lerp(S[i][j],moving_gram[u.j+1][i][j],u.w);
    }
    return S;
}
I quadratic(const V3&a,const Square3&M){
    I z=0;for(int i=0;i<3;i++){
        z=z+sq(a[i])*M[i][i];
        for(int j=i+1;j<3;j++)z=z+2*a[i]*a[j]*M[i][j];
    }return z;
}
I cross_gram(const V3&a,const Square3&M,const V3&b){
    I z=0;for(int i=0;i<3;i++){
        z=z+a[i]*b[i]*M[i][i];
        for(int j=i+1;j<3;j++)z=z+(a[i]*b[j]+a[j]*b[i])*M[i][j];
    }return z;
}
void load_affine(){
    ifstream f("true-affine-law.bin",ios::binary);uint32_t n=0;f.read(reinterpret_cast<char*>(&n),sizeof(n));
    if(!f||n<2||n>2048)throw 42;
    affine_knots.resize(n);f.read(reinterpret_cast<char*>(affine_knots.data()),n*sizeof(double));
    if(!f||!is_sorted(affine_knots.begin(),affine_knots.end())||affine_knots.front()!=0||affine_knots.back()!=1)throw 43;
    for(uint32_t z=0;z<n;z++){
        array<double,9>A;f.read(reinterpret_cast<char*>(A.data()),9*sizeof(double));
        if(!f)throw 44;
        Square3 P{};
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)P[i][j]=P[i][j]+I(A[3*i+k])*I(A[3*j+k]);
        moving_gram.push_back(P);
    }
    f.read(reinterpret_cast<char*>(fixed_reference.data()),9*sizeof(double));
    if(!f||f.peek()!=ifstream::traits_type::eof())throw 45;
    cuts.clear();for(int j=0;j<=32;j++)cuts.push_back(j/32.);
}
