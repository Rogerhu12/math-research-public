using FrameTriangle=array<Tang,3>;
Tang frame_midpoint(const Tang&a,const Tang&b){
    Tang v;for(int j=0;j<2;j++)for(int k=0;k<3;k++)v[j][k]=(a[j][k]+b[j][k])/I(2);
    return v;
}
array<I,3> mixed_form(const Tang&a,const Tang&b){
    return {ip(a[0],b[0]),(ip(a[0],b[1])+ip(a[1],b[0]))/I(2),ip(a[1],b[1])};
}
bool positive_triangle(const FrameTriangle&v,const array<I,3>&low,int depth){
    bool valid=true;
    for(int i=0;i<3&&valid;i++)for(int j=i;j<3;j++){
        const auto m=i==j?gram(v[i]):mixed_form(v[i],v[j]);
        if(!pd(m[0]-low[0],m[1]-low[1],m[2]-low[2])){valid=false;break;}
    }
    if(valid||!depth)return valid;
    const Tang a=frame_midpoint(v[0],v[1]),b=frame_midpoint(v[1],v[2]),c=frame_midpoint(v[2],v[0]);
    return positive_triangle(FrameTriangle{v[0],a,c},low,depth-1)
        &&positive_triangle(FrameTriangle{a,v[1],b},low,depth-1)
        &&positive_triangle(FrameTriangle{c,b,v[2]},low,depth-1)
        &&positive_triangle(FrameTriangle{a,b,c},low,depth-1);
}
bool pass(int i,int j,const Tile&t){
    Tang base[2];I weights[2]={I(1)-I(weight1),I(weight1)};array<double,3> guess{};
    for(int a=0;a<2;a++){
        base[a]=two_jets(shears[a],i,j,t,false);auto g=gram(base[a]);
        for(int k=0;k<3;k++)guess[k]+=mid(weights[a])*mid(g[k]);
    }
    if(!(guess[0]>0))return false;
    const double c=guess[1]/guess[0],d=guess[2]-guess[1]*c;
    if(!(d>0))return false;
    const double f=1/sqrt(guess[0]),h=1/sqrt(d);
    I target=I(factor)*exp_logjet(logjet(i,j,I(t.x0,t.x1),I(t.y0,t.y1),0,0));
    array<I,3> ref{},low{},high{};
    for(int a=0;a<2;a++){
        auto m=gram(whiten(base[a],f,c,h));
        for(int k=0;k<3;k++)ref[k]=ref[k]+weights[a]*m[k];
    }
    for(int k=0;k<3;k++){
        low[k]=(I(1)-I(tolerance))*target*ref[k];
        high[k]=(I(1)+I(tolerance))*target*ref[k];
    }
    FrameTriangle tri;
    for(int a=0;a<3;a++){
        Tile node=t;node.k0=node.k1=a;
        tri[a]=whiten(two_jets(physical,i,j,node,true),f,c,h);
        auto g=gram(tri[a]);
        if(!pd(high[0]-g[0],high[1]-g[1],high[2]-g[2]))return false;
    }
    return positive_triangle(tri,low,t.level>=12?3:0);
}
