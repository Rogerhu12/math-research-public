"""Certify global cap embedding and exclude dangerous interior double normals without presuming a closed extension."""
from pathlib import Path
import ast,subprocess,time,json
import numpy as np
import r940_enclose_both_signed_rolling_centres_on_every_distant_pair_of_the_canonical_soft_cap_and_its_reflection as pair
old=pair.old
EXTRA=r'''
struct EB{
    V x,n,es,eu;
};
struct Rect{
    int a,b,j,k,L=-1,R=-1;EB f;
};
vector<EB> cells;
vector<Rect> tr2;
vector<int> seeds;
int rows,polar_bands=12;
long long visits=0,balls=0,not_critical=0,positive_chart=0,planar=0,unresolved_count=0;
ofstream critical_pending;
EB joinjet(EB a,const EB&b){
    cover(a.x,b.x);cover(a.n,b.n);cover(a.es,b.es);cover(a.eu,b.eu);return a;
}
EB enclose_patch(int i,int j){
    I hu=2*PI/I(nu);
    if(i>=na-1){
        int k=i-na+1;I radi=I(flat)*(I(Smax)-I(sr.back()));
        I h=radi*I(polar_bands-1-k,polar_bands-k)/polar_bands;
        auto t=sc(hull(I(j)*hu,I(j+1)*hu));
        return {{h*t.c,I(tip),h*t.s},{0,-1,0},{-I(flat)*t.c,0,-I(flat)*t.s},{-h*t.s,0,h*t.c}};
    }
    Rem e{};P q=patch(i,j,e);V v=q[0][0];
    for(auto &s:q)for(auto &x:s)cover(v,x);
    auto b=jets(q);V du=scalev(I(1)/hu,addv(b[1],e.a[0][1]));
    V ds=scalev(I(1)/(I(sr[i+1])-I(sr[i])),addv(b[0],e.a[1][0]));
    V n=cross3(du,ds);I nn=length_sq(n);
    if(nn.l<=0)n={I(-1,1),I(-1,1),I(-1,1)};
    else {n=scalev(I(1)/root(nn),n);for(auto &z:n)z=both(z,I(-1,1));}
    return {addv(v,e.a[0][0]),n,ds,du};
}
int makerect(int a,int b,int j,int k){
    int me=tr2.size();tr2.push_back({a,b,j,k});
    if(b-a==1&&k-j==1){tr2[me].f=cells[a*nu+j];return me;}
    int l,h;
    if((b-a>=k-j&&b-a>1)||k-j==1){int z=(a+b)/2;l=makerect(a,z,j,k);h=makerect(z,b,j,k);}
    else{int z=(j+k)/2;l=makerect(a,b,j,z);h=makerect(a,b,z,k);}
    tr2[me].L=l;tr2[me].R=h;tr2[me].f=joinjet(tr2[l].f,tr2[h].f);return me;
}
bool misses_zero(I x){return x.l>0||x.h<0;}
bool directly_separated(const EB&a,const EB&b){
    V d=subv(b.x,a.x);I D=length_sq(d);
    if(D.l<=(I(2)*r*max(mag(dot3(d,b.n)),mag(dot3(d,a.n)))).h)return false;
    V sum=addv(a.n,b.n);I nd=length_sq(subv(a.n,b.n));
    if((D-2*r*I(mag(dot3(d,sum)))-sq(r)*nd).l>=0)return true;
    return length_sq(subv(d,scalev(r,sum))).l>=(4*sq(r)).h&&length_sq(addv(d,scalev(r,sum))).l>=(4*sq(r)).h;
}
bool distinct_noncritical(const EB&a,const EB&b){
    V d=subv(b.x,a.x);if(length_sq(d).l<=0)return false;
    auto c=cross3(a.n,b.n);for(auto x:c)if(misses_zero(x))return true;
    return misses_zero(dot3(d,a.es))||misses_zero(dot3(d,a.eu))||misses_zero(dot3(d,b.es))||misses_zero(dot3(d,b.eu));
}
bool monotone(EB e){
    V A=midvec(e.es),B=midvec(e.eu);double aa=mid(length_sq(A));if(!(aa>0))return false;
    double x=mid(dot3(A,B))/aa;
    double bb=mid(length_sq(subv(B,scalev(x,A))));if(!(bb>0))return false;
    V a=scalev(1/sqrt(aa),e.es),b=scalev(1/sqrt(bb),subv(e.eu,scalev(x,e.es)));
    // Each occurrence is allowed to be an independent point or the segment mean.
    I d0=dot3(a,a),d1=dot3(b,b),d2=dot3(a,b);
    return d0.l>0&&d1.l>0&&(d0*d1-sq(d2)).l>0;
}
struct SpanKey{int a,b,j,k;bool operator<(const SpanKey &o)const{return tie(a,b,j,k)<tie(o.a,o.b,o.j,o.k);}};
map<SpanKey,bool> chart_cache;
bool common_chart(const Rect&a,const Rect&b,int i,int j){
    if(i==j)return monotone(a.f);
    int lo=min(a.a,b.a),hi=max(a.b,b.b);
    if(hi-lo>38)return false;
    int l=0,h=2*nu;
    for(int shift:{-nu,0,nu}){
        int x=min(a.j,b.j+shift),y=max(a.k,b.k+shift);
        if(y-x<h-l){l=x;h=y;}
    }
    if(h-l>32||(h-l)*(hi-lo)>160)return false;
    if(l<0){l+=nu;h+=nu;}
    SpanKey k{lo,hi,l,h};auto it=chart_cache.find(k);if(it!=chart_cache.end())return it->second;
    EB e=cells[lo*nu+l%nu];
    for(int z=lo;z<hi;z++)for(int t=l;t<h;t++)e=joinjet(e,cells[z*nu+t%nu]);
    bool value=monotone(e);if(chart_cache.size()<700000)chart_cache.emplace(k,value);return value;
}
void inspect(int i,int j){
    ++visits;const auto&a=tr2[i];const auto&b=tr2[j];
    if(a.a>=na-1&&b.a>=na-1){planar++;return;}
    if(directly_separated(a.f,b.f)){balls++;return;}
    if(distinct_noncritical(a.f,b.f)){not_critical++;return;}
    if(common_chart(a,b,i,j)){positive_chart++;return;}
    if((a.L<0&&b.L<0)||visits>5000000){
        unresolved_count++;critical_pending<<a.a<<" "<<a.b<<" "<<a.j<<" "<<a.k<<" "<<b.a<<" "<<b.b<<" "<<b.j<<" "<<b.k<<"\n";return;
    }
    if(i==j){inspect(a.L,a.L);inspect(a.L,a.R);inspect(a.R,a.R);return;}
    if(a.L>=0&&(b.L<0||(a.b-a.a)*(a.k-a.j)>=(b.b-b.a)*(b.k-b.j))){inspect(a.L,j);inspect(a.R,j);}
    else{inspect(i,b.L);inspect(i,b.R);}
}
int main(int argc,char**argv){
    if(argc!=3)throw 11;int g=stoi(argv[1]),ng=stoi(argv[2]);
    ifstream f("canonical-world.bin",ios::binary);int hd[3];readbin(hd,sizeof(hd),f);na=hd[0];nu=hd[1];nf=hd[2];
    if(na!=326||nu!=256||nf!=1025)throw 22;rows=na-1+polar_bands;
    double zz[3];readbin(zz,sizeof(zz),f);tip=zz[0];flat=zz[1];Smax=zz[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);for(auto &n:nodes){double v[3][3][3];readbin(v,sizeof(v),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)n.a[i][j][k]=I(v[i][j][k]);}
    make_table();weights();edges(f);r=I(101)/100;
    double normal_min=1e50,normal_max=-1e50;
    for(int i=0;i<rows;i++)for(int j=0;j<nu;j++){auto c=enclose_patch(i,j);cells.push_back(c);normal_min=min(normal_min,c.n[1].l);normal_max=max(normal_max,c.n[1].h);}
    int br=8,ba=16;for(int i=0;i<br;i++)for(int j=0;j<ba;j++)seeds.push_back(makerect(i*rows/br,(i+1)*rows/br,j*nu/ba,(j+1)*nu/ba));
    string id=to_string(g);critical_pending.open("true-soft-interior-stationarity-unresolved-"+id+".txt");
    int count=0,own=0;
    for(int i=0;i<(int)seeds.size();i++)for(int j=i;j<(int)seeds.size();j++){
        if(count++%ng!=g)continue;own++;inspect(seeds[i],seeds[j]);
    }
    ofstream fsum("true-soft-interior-stationarity-count-"+id+".txt");
    fsum<<g<<" "<<ng<<" "<<count<<" "<<own<<" "<<visits<<" "<<balls<<" "<<not_critical<<" "<<positive_chart<<" "<<planar<<" "<<unresolved_count<<" "<<normal_min<<" "<<normal_max<<"\n";
    cout<<"ACTUAL EMBEDDING AND INTERIOR CRITICAL CHORDS "<<g<<" "<<ng<<" "<<count<<" "<<own<<" "<<visits<<" "<<balls<<" "<<not_critical<<" "<<positive_chart<<" "<<planar<<" "<<unresolved_count<<" "<<normal_min<<" "<<normal_max<<endl;
}
'''


def main(group,parts):
    t0=time.perf_counter()
    [p]=list(Path("canonical").rglob(old.OUT+".npz"))
    with np.load(p) as b,Path("canonical-world.bin").open("wb") as f:
        s,j,h=b["s"],b["jet"],b["hard"];np.asarray([len(s),j.shape[1],len(h)],dtype="<i4").tofile(f)
        np.asarray([b["tip"],b["flat"],b["S"]],dtype="<f8").tofile(f);s.astype("<f8").tofile(f)
        j.astype("<f8").tofile(f);np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode())
    lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    source=lib[:lib.index("void chase(")]+old.CPP[:old.CPP.index("int main(){")]
    source=source.replace("I amp(0,mag(re)+mag(im));","I amp(0,(I(mag(re))+I(mag(im))).h);")
    Path("critical.cpp").write_text("#include <tuple>\n"+source+EXTRA)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","critical.cpp","-o","critical"],check=True)
    subprocess.run(["./critical",str(group),str(parts)],check=True)
    q=Path("true-soft-interior-stationarity-count-"+str(group)+".txt").read_text().strip()
    print("COMPLETE INTERIOR CRITICAL CHORD AND EMBEDDING SEARCH",json.dumps(dict(group=group,counts=q,seconds=time.perf_counter()-t0)),flush=True)


if __name__=="__main__":
    import sys
    main(int(sys.argv[1]),int(sys.argv[2]))
