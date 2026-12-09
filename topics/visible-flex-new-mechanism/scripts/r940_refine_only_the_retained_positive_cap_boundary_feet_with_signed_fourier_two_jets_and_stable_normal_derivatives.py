"""Continue only the returned uncertified boundary pairs with Fourier-resolved first and second jets."""
from pathlib import Path
import ast,sys,subprocess,time
import numpy as np
import r940_price_every_possible_boundary_contact_on_the_embedded_canonical_cap_with_the_signed_two_jet_triangle_integrals as initial
import r940_resolve_only_the_retained_canonical_cap_boxes_using_signed_fourier_hermite_differences_and_true_focal_witnesses as fourier
old=initial.old
EXTRA=r'''
TwoJet stable(V p,V a,V b,V aa,V ab,V bb){
    TwoJet q=fromsix(p,a,b,aa,ab,bb);if(!q.valid)return q;
    V N=q.e.n;I J=root(length_sq(cross3(b,a)));V as=scalev(I(1)/J,cross3(N,b)),bs=scalev(I(1)/J,cross3(a,N));
    auto proj=[&](V h){
        double x=mid(dot3(midvec(as),midvec(h))),y=mid(dot3(midvec(bs),midvec(h)));
        return both(dot3(N,h),dot3(N,subv(subv(h,scalev(x,a)),scalev(y,b))));
    };
    I l=proj(aa),m=proj(ab),n=proj(bb);
    V B=scalev(-1,addv(scalev(l,as),scalev(m,bs))),C=scalev(-1,addv(scalev(m,as),scalev(n,bs)));
    for(int d=0;d<3;d++){q.bs[d]=both(q.bs[d],B[d]);q.bu[d]=both(q.bu[d],C[d]);}
    return q;
}
struct Site{int i,j,a,b,ai,bi;bool edge;};
map<array<int,7>,TwoJet> jets_cache;
struct Raw{P q;Rem rem;};
map<int,Raw> patch_cache;
TwoJet momentjet(Site s){
    array<int,7> key{s.i,s.j,s.a,s.b,s.ai,s.bi,int(s.edge)};
    auto found=jets_cache.find(key);if(found!=jets_cache.end())return found->second;
    I hu=2*PI/I(nu);double su=ldexp(1.,-s.b),rs=ldexp(1.,-s.a);
    TwoJet z;
    if(s.edge){
        double c=(s.bi+.5)*su,nper=NT/nu;int off=lround(c*nper),idx=(s.j*(NT/nu)+off)%NT;
        I delta(s.bi*su-off/nper,(s.bi+1)*su-off/nper);
        auto get=[&](int dr,int du){
            V v{};for(int k=0;k<3;k++){
                I v0=tab[0][dr][k][QO][idx];
                for(int l=QO-1;l>=du;l--)v0=tab[0][dr][k][l][idx]+delta*v0/I(l+1-du);
                I rem=tails[0][dr][k]*ipow(I(mag(delta)),QO+1-du);
                for(int j=2;j<=QO+1-du;j++)rem=rem/I(j);
                v[k]=(v0+I(-rem.h,rem.h))/ipow(hu,du);
            }return v;
        };
        z=stable(get(0,0),get(1,0),get(0,1),get(2,0),get(1,1),get(0,2));
    }else if(s.i>=na-1){
        int q=s.i-(na-1);I rad=I(flat)*(I(Smax)-I(sr.back()));
        I ss=I(s.ai*rs,(s.ai+1)*rs),a=I(s.bi*su,(s.bi+1)*su);
        I h=rad*(I(polar_bands-q)-ss)/polar_bands;
        auto T=sc((I(s.j)+a)*hu);
        z={{{h*T.c,I(tip),h*T.s},{0,-1,0},{-I(flat)*T.c,0,-I(flat)*T.s},{-h*T.s,0,h*T.c}},
            {0,0,0},{0,0,0},true};
    }else{
        int k=s.i*nu+s.j;auto h=patch_cache.find(k);
        if(h==patch_cache.end()){
            Raw temp{};temp.q=patch(s.i,s.j,temp.rem);h=patch_cache.emplace(k,temp).first;
        }
        P q=h->second.q;auto &e=h->second.rem;
        for(int d=s.a-1;d>=0;d--){P l,rh;divideP(q,l,rh,0);q=s.ai&(1<<d)?rh:l;}
        for(int d=s.b-1;d>=0;d--){P l,rh;divideP(q,l,rh,1);q=s.bi&(1<<d)?rh:l;}
        V v=q[0][0];for(auto &i:q)for(auto &a:i)cover(v,a);v=addv(v,e.a[0][0]);
        auto W=jets(q);close_edge(W,e,{s.i,s.j,s.a,s.b,s.ai,s.bi},false);
        I hs=(I(sr[s.i+1])-I(sr[s.i]))*rs,hv=hu*su;
        z=stable(v,scalev(I(1)/hs,W[0]),scalev(I(1)/hv,W[1]),scalev(I(1)/sq(hs),W[2]),
                 scalev(I(1)/(hs*hv),W[3]),scalev(I(1)/sq(hv),W[4]));
    }
    if(jets_cache.size()<650000)jets_cache.emplace(key,z);return z;
}
// Test that a contact at the second, interior foot cannot be stationary.
// Its normal component vanishes against E_q, and N_p=N_q-Bbar*v along the common material segment.
bool end_monotone(const TwoJet&z,EB q){
    if(!z.valid)return false;
    V a=z.e.es,b=z.e.eu,A=q.es,B=q.eu,c=z.bs,d=z.bu;
    double aa=mid(length_sq(midvec(a)));if(!(aa>0))return false;
    double x=mid(dot3(midvec(a),midvec(b)))/aa;double bb=mid(length_sq(subv(midvec(b),scalev(x,midvec(a)))));if(!(bb>0))return false;
    auto rescale=[&](V&u,V&v){v=scalev(1/sqrt(bb),subv(v,scalev(x,u)));u=scalev(1/sqrt(aa),u);};
    rescale(a,b);rescale(A,B);rescale(c,d);
    for(int s:{-1,1}){
        V U=addv(a,scalev(s*r,c)),Vv=addv(b,scalev(s*r,d));
        I p=dot3(A,U),m=(dot3(A,Vv)+dot3(B,U))/2,l=dot3(B,Vv);
        if(p.l<=0||l.l<=0||(p*l-sq(m)).l<=0)return false;
    }return true;
}
bool local_union(Site p,Site q,const TwoJet&v){
    int maxlevel=min(4,max(p.b,q.b)),nang=1<<maxlevel;
    auto ix=[&](Site b){double h=ldexp(1.,maxlevel-b.b);return pair<int,int>{
        b.j*nang+(int)floor(b.bi*h),b.j*nang+(int)ceil((b.bi+1)*h)};};
    auto a=ix(p),b=ix(q);int l=0,h=3*nu*nang;
    for(int k:{-nu*nang,0,nu*nang}){int lo=min(a.first,b.first+k),hi=max(a.second,b.second+k);if(hi-lo<h-l){l=lo;h=hi;}}
    if(l<0){l+=nu*nang;h+=nu*nang;}
    if(h-l>36||(!q.edge&&q.i>32))return false;
    int srlevel=q.edge?0:min(2,q.a),nr=1<<srlevel;
    int rlast=q.edge?0:q.i*nr+(int)ceil((q.ai+1)*ldexp(1.,srlevel-q.a));
    if((h-l)*max(1,rlast)>220)return false;
    auto one=[&](int u,int i,bool e){
        u=(u%(nu*nang)+nu*nang)%(nu*nang);
        return momentjet({e?0:i/nr,u/nang,e?0:srlevel,maxlevel,e?0:i%nr,u%nang,e});
    };
    TwoJet z=one(l,0,true);
    for(int u=l;u<h;u++){z=zzjoin(z,one(u,0,true));for(int i=0;i<rlast;i++)z=zzjoin(z,one(u,i,false));}
    if(!q.edge&&end_monotone(z,v.e))return true;
    return integrals(z,q.edge);
}
long long nx=0,di=0,st=0,lo=0,le=0;ofstream residual_file;
void detail(Site p,Site q,int depth){
    nx++;auto a=momentjet(p),b=momentjet(q);
    if(directly_separated(a.e,b.e)){di++;return;}
    if(necessary(a,b,q.edge)){st++;return;}
    // Long material hulls are tried at original resolution and after the two angular cuts,
    // when shrinking the endpoints may actually shrink their convex material hull.
    if((depth<=1||depth%2==0)&&local_union(p,q,b)){lo++;return;}
    if(depth>=9||nx>=2300000){
        le++;residual_file<<p.j<<" "<<p.b<<" "<<p.bi<<" "<<q.i<<" "<<q.j<<" "<<q.a<<" "<<q.b<<" "<<q.ai<<" "<<q.bi<<" "<<int(q.edge)<<"\n";return;
    }
    int d=depth%(q.edge?2:3);
    if(d==0){p.b++;p.bi*=2;detail(p,q,depth+1);p.bi++;detail(p,q,depth+1);}
    else if(d==1){q.b++;q.bi*=2;detail(p,q,depth+1);q.bi++;detail(p,q,depth+1);}
    else{q.a++;q.ai*=2;detail(p,q,depth+1);q.ai++;detail(p,q,depth+1);}
}
int main(int argc,char**argv){
    int group=stoi(argv[1]);ifstream f("canonical-world.bin",ios::binary);int hd[3];readbin(hd,sizeof(hd),f);na=hd[0];nu=hd[1];nf=hd[2];
    if(na!=326||nu!=256||nf!=1025)throw 22;rows=na-1+polar_bands;
    double zz[3];readbin(zz,sizeof(zz),f);tip=zz[0];flat=zz[1];Smax=zz[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);for(auto &n:nodes){double v[3][3][3];readbin(v,sizeof(v),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)n.a[i][j][k]=I(v[i][j][k]);}
    make_table();weights();edges(f);init_herm();make_bounds();r=I(101)/100;
    string id=to_string(group);ifstream pending("original-boundary-"+id+".txt");residual_file.open("retained-sharp-cap-boundary-"+id+".txt");
    int j,k,a,b,c,d,e;long long parent=0;map<int,long long> histogram;
    while(pending>>j>>k>>a>>b>>c>>d>>e){
        if(k!=j+1||b!=a+1||d!=c+1)throw runtime_error("retained prior address exceeds a base material cell");
        histogram[e?-1:a]++;parent++;detail({0,j,0,0,0,0,true},{a,c,0,0,0,0,(bool)e},0);
    }
    int expected[]={7549,12126,12276,7325};if(parent!=expected[group])throw runtime_error("incomplete original boundary stream");
    ofstream out("sharp-cap-boundary-count-"+id+".txt");out<<group<<" "<<parent<<" "<<nx<<" "<<di<<" "<<st<<" "<<lo<<" "<<le<<"\n";
    for(auto h:histogram)out<<h.first<<" "<<h.second<<"\n";
    cout<<"GENUINE SHARP BOUNDARY REMAINDER "<<group<<" "<<parent<<" "<<nx<<" "<<di<<" "<<st<<" "<<lo<<" "<<le<<endl;
}
'''


def main(group):
    [fleft]=list(Path("old-boundary").rglob("exact-boundary-soft-rolling-unresolved-"+str(group)+".txt"))
    Path("original-boundary-"+str(group)+".txt").symlink_to(fleft.resolve())
    [path]=list(Path("canonical").rglob(old.OUT+".npz"))
    with np.load(path) as b,Path("canonical-world.bin").open("wb") as out:
        s,j,h=b["s"],b["jet"],b["hard"];np.asarray([len(s),j.shape[1],len(h)],dtype="<i4").tofile(out)
        np.asarray([b["tip"],b["flat"],b["S"]],dtype="<f8").tofile(out);s.astype("<f8").tofile(out)
        j.astype("<f8").tofile(out);np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(out)
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode());lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    source=lib[:lib.index("void chase(")]+old.CPP[:old.CPP.index("int main(){")]
    source=source.replace("I amp(0,mag(re)+mag(im));","I amp(0,(I(mag(re))+I(mag(im))).h);")
    signed=fourier.ADD[:fourier.ADD.index("I chooseb(")]
    signed=signed.replace("if(!delta_table.count(off))","int key=((side*nu+q.j)*(NT/nu+1)+off);if(!delta_table.count(key))").replace("delta_table[off]","delta_table[key]")
    source+=signed+initial.interior.EXTRA[:initial.interior.EXTRA.index("int main(int argc")]+initial.EXTRA[:initial.EXTRA.index("int main(int argc")]+EXTRA
    Path("sharp.cpp").write_text("#include <tuple>\n"+source)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","sharp.cpp","-o","sharp"],check=True)
    subprocess.run(["./sharp",str(group)],check=True)


if __name__=="__main__":main(int(sys.argv[1]))
