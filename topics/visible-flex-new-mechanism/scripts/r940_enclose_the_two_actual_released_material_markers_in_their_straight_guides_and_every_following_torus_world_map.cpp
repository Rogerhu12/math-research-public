// Position enclosures at four material endpoints. The complete original interval
// sphere and signed-parallel machinery precedes this source in the translation unit.
struct PNT {V x,n;};
struct DATA {PNT raw;V mean;};

PNT raw_point(istream& in) {
    int pieces;in>>pieces;if(pieces<1||pieces>4)throw 41;
    PNT a{};
    for(int k=0;k<pieces;k++){
        int i,j;in>>i>>j;I u=readI(in),v=readI(in);
        J w=raw_shape(point(patches.at(32*i+j),u,v));
        V c=cross(w[1],w[2]);V n=mul(-inv(rt(norm2(c))),c);
        if(k==0){a.x=w[0];a.n=n;}
        else for(int d=0;d<3;d++){
            a.x[d]=box(min(lo(a.x[d]),lo(w[0][d])),max(hi(a.x[d]),hi(w[0][d])));
            a.n[d]=box(min(lo(a.n[d]),lo(n[d])),max(hi(a.n[d]),hi(n[d])));
        }
    }
    return a;
}

V finished(V x){
    J q{}; q[0]=x;
    if(phase){
        J y=q;for(const auto&g:newer)linearGaussian(q,y,g);
        for(auto&v:y)v=mul(scale1,v);if(!last.empty())throw 35;
        for(auto&v:y)v=mul(scale2,v);q=y;
    }else for(auto&v:q)v=mul(scale0,v);
    for(const auto&f:groups)q=corrected(q,f);
    return q[0];
}

int main(int argc,char**argv){
    if(argc!=2)return 2;
    phase=atoi(argv[1]);read_parameters();nets();
    ifstream f("all-terminal-scale-factors.txt");scale0=readI(f);scale1=readI(f);scale2=readI(f);
    ifstream fi("new-groups.txt");for(auto&arr:groups){int n;fi>>n;
        for(int j=0;j<n;j++){Term a;fi>>a.degree;a.center=readV(fi);a.axis=readV(fi);a.direction=readV(fi);
            a.coefficient=readI(fi);a.iv=inv(sq(readI(fi)));arr.push_back(a);}}
    if(!f||!fi)throw 37;
    ifstream in("four-harmonic-points-and-their-true-local-normal-averages.txt");
    vector<DATA> data;for(int j=0;j<4;j++){
        DATA d{};d.raw=raw_point(in);
        int ct;in>>ct;if(ct<25||ct>64)throw 38;
        for(int k=0;k<ct;k++){I w=readI(in);PNT p=raw_point(in);d.mean=add(d.mean,mul(w,p.n));}
        data.push_back(d);
    }
    ofstream out("same-two-material-mark-endpoint-bounds.txt");
    V pos[2];for(int j=0;j<2;j++){
        V dg=data[j].mean;
        for(int b=2;b<4;b++){int flag;in>>flag;
            if(flag)dg=add(dg,mul(box(0.,1.),sub(data[b].raw.n,data[b].mean)));}
        V unit=mul(inv(rt(norm2(dg))),dg);I e2=norm2(sub(unit,data[j].raw.n));
        if(hi(e2)>1./64)throw 39;
        const I d=I(17)/I(625);
        V start=add(data[j].raw.x,mul(d*box(1.-2*hi(e2),1.+2*hi(e2)),unit));
        pos[j]=finished(start);write_interval(out,rt(e2));
        for(const auto&v:pos[j])write_interval(out,v);
    }
    if(!in)throw 40;write_interval(out,rt(norm2(sub(pos[0],pos[1]))));
    if(phase){
        vector<V> bank;for(int i=0;i<96*32;i++){
            J w=raw_shape(point(patches[i],I(.5),I(.5)));bank.push_back(finished(offset_first(w)[0]));
        }
        int ia=0,ib=0;double best=0;
        for(int i=0;i<(int)bank.size();i++)for(int j=0;j<i;j++){
            double sum=0;for(int a=0;a<3;a++){double q=bank[i][a].m-bank[j][a].m;sum+=q*q;}
            if(sum>best){best=sum;ia=i;ib=j;}
        }
        out<<ia<<" "<<ib<<"\n";write_interval(out,rt(norm2(sub(bank[ia],bank[ib]))));
    }
}
