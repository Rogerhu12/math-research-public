"""Price all boundary-to-disk first contacts on the embedded canonical cap, including the boundary diagonal."""
from pathlib import Path
import ast,subprocess,sys,json,time
import numpy as np
import r940_certify_embedding_and_all_interior_first_contact_chords_of_the_exact_soft_cap_before_pricing_its_boundary as interior
old=interior.old
EXTRA=r'''
struct TwoJet{EB e;V bs,bu;bool valid=false;};
TwoJet zzjoin(TwoJet a,const TwoJet &b){
    a.e=joinjet(a.e,b.e);cover(a.bs,b.bs);cover(a.bu,b.bu);a.valid=a.valid&&b.valid;return a;
}
TwoJet fromsix(V p,V es,V eu,V ss,V su,V uu){
    V raw=cross3(eu,es),dr=addv(cross3(su,es),cross3(eu,ss)),da=addv(cross3(uu,es),cross3(eu,su));
    I nn=length_sq(raw);if(nn.l<=0)return {{p,{I(-1,1),I(-1,1),I(-1,1)},es,eu},{},{},false};
    I inv=I(1)/root(nn);V N=scalev(inv,raw);for(auto &v:N)v=both(v,I(-1,1));
    V B=scalev(inv,subv(dr,scalev(dot3(N,dr),N))),C=scalev(inv,subv(da,scalev(dot3(N,da),N)));
    return {{p,N,es,eu},B,C,true};
}
vector<TwoJet> edgejet,nearjet;
int nearrows=46;
TwoJet soft_jet(int i,int j){
    Rem er{};P q=patch(i,j,er);auto w=jets(q);V pt=q[0][0];for(auto &a:q)for(auto &v:a)cover(pt,v);
    I hs=I(sr[i+1])-I(sr[i]),hu=2*PI/I(nu);
    auto z=[&](int ix,int a,int b){return scalev(I(1)/(ipow(hs,a)*ipow(hu,b)),addv(w[ix],er.a[a][b]));};
    return fromsix(addv(pt,er.a[0][0]),z(0,1,0),z(1,0,1),z(2,2,0),z(3,1,1),z(4,0,2));
}
TwoJet hard_jet(int j){
    I hu=2*PI/I(nu);
    auto z=[&](int ds,int du){
        auto l=edge_nodes[0][j],h=edge_nodes[0][(j+1)%nu];
        auto a=herm(l.a[ds][0],scalev(hu,l.a[ds][1]),scalev(sq(hu),l.a[ds][2]),
                    h.a[ds][0],scalev(hu,h.a[ds][1]),scalev(sq(hu),h.a[ds][2]));
        int ord=5;for(int d=0;d<du;d++){for(int k=0;k<ord;k++)a[k]=scalev(ord,subv(a[k+1],a[k]));ord--;}
        V v=a[0];for(int k=1;k<=ord;k++)cover(v,a[k]);
        for(int k=0;k<3;k++)v[k]=v[k]+I(-edge_error[0].a[ds][du][k].h,edge_error[0].a[ds][du][k].h);
        return scalev(I(1)/ipow(hu,du),v);
    };
    return fromsix(z(0,0),z(1,0),z(0,1),z(2,0),z(1,1),z(0,2));
}
I osc(I x){return I(0,(I(x.h)-I(x.l)).h);}
bool integrals(const TwoJet&J,bool only_angle){
    if(!J.valid)return false;
    auto e=J.e;V a=e.es,b=e.eu,c=J.bs,d=J.bu;
    if(only_angle){
        I K=dot3(b,d);return (dot3(b,b)-r*I(mag(K))).l>0&&(dot3(b,b)-sq(r)*dot3(d,d)-r*osc(K)).l>0;
    }
    V am=midvec(a);double as=mid(length_sq(am));if(!(as>0))return false;
    double k=mid(dot3(am,midvec(b)))/as;
    double bs=mid(length_sq(subv(midvec(b),scalev(k,am))));if(!(bs>0))return false;
    b=scalev(1/sqrt(bs),subv(b,scalev(k,a)));d=scalev(1/sqrt(bs),subv(d,scalev(k,c)));
    a=scalev(1/sqrt(as),a);c=scalev(1/sqrt(as),c);
    I A=dot3(a,a),D=dot3(b,b),B=dot3(a,b),K=dot3(a,c),M=(dot3(a,d)+dot3(b,c))/2,L=dot3(b,d);
    auto spd=[](I P,I Q,I R){return P.l>0&&R.l>0&&(P*R-sq(Q)).l>0;};
    for(int sign:{-1,1})if(!spd(A+sign*r*K,B+sign*r*M,D+sign*r*L))return false;
    I da=osc(K)*r,db=osc(M)*r,dd=osc(L)*r;
    return spd(A-sq(r)*dot3(c,c)-da,B-sq(r)*dot3(c,d)+I(-db.h,db.h),D-sq(r)*dot3(d,d)-dd);
}
bool nearby(int j,int k,const Rect &q,bool both_edges){
    if(!both_edges&&q.b>nearrows)return false;
    int l=0,h=2*nu;for(int s:{-nu,0,nu}){int a=min(j,q.j+s),b=max(k,q.k+s);if(b-a<h-l){l=a;h=b;}}
    if(h-l>12||(!both_edges&&q.b*(h-l)>250))return false;
    if(l<0){l+=nu;h+=nu;}TwoJet z=edgejet[l%nu];
    for(int x=l;x<h;x++)z=zzjoin(z,edgejet[x%nu]);
    if(!both_edges)for(int i=0;i<q.b;i++)for(int x=l;x<h;x++)z=zzjoin(z,nearjet[i*nu+x%nu]);
    return integrals(z,both_edges);
}
bool misses(V x){for(auto v:x)if(misses_zero(v))return true;return false;}
bool necessary(const TwoJet &p,const TwoJet&q,bool qedge){
    const EB &A=p.e,&B=q.e;V d=subv(B.x,A.x);I D=length_sq(d);
    if(D.l<=0)return false;
    auto ordinary=[&](const TwoJet &e,const TwoJet &f,V delta,bool centeredge,bool otheredge,int s){
        I dn=dot3(delta,e.e.n);I ar=2*I(s)*dn;
        if((D-r*ar).l>=0)return true;I tt(0,r.h);
        if(ar.l>0){I z=D/ar;tt.l=max(tt.l,z.l);tt.h=min(tt.h,z.h);if(tt.l>tt.h)return true;}
        I w=I(s)*tt;V v=subv(delta,scalev(w,e.e.n));
        // For an interior centre its invertible parallel tangent has the original tangent plane.
        if(!centeredge&&misses(cross3(delta,e.e.n)))return true;
        if(centeredge&&e.valid&&misses_zero(dot3(delta,addv(e.e.eu,scalev(w,e.bu)))))return true;
        if(!otheredge&&misses(cross3(v,f.e.n)))return true;
        if(otheredge&&misses_zero(dot3(v,f.e.eu)))return true;
        return false;
    };
    for(int s:{-1,1}){
        if(!ordinary(p,q,d,true,qedge,s)||!ordinary(q,p,scalev(-1,d),qedge,true,s))return false;
        V sum=addv(A.n,B.n);I b=I(s)*dot3(d,sum),c=length_sq(subv(A.n,B.n));
        if((D-2*r*b-sq(r)*c).l>=0)continue;
        I tt(0,r.h);I rad=sq(b)+D*c;
        if(rad.l>0){I div=b+root(rad);if(div.l>0){
            I z=D/div;tt.l=max(tt.l,z.l);tt.h=min(tt.h,z.h);if(tt.l>tt.h)continue;
        }}
        I t=I(s)*tt;V v=subv(d,scalev(t,sum));
        if(!qedge&&misses(cross3(subv(d,scalev(t,A.n)),B.n)))continue;
        if(p.valid&&misses_zero(dot3(v,addv(A.eu,scalev(t,p.bu)))))continue;
        if(qedge&&q.valid&&misses_zero(dot3(v,subv(B.eu,scalev(t,q.bu)))))continue;
        return false;
    }return true;
}
long long nt=0,nnear=0,ndir=0,ncrit=0,nleft=0;ofstream pending_boundary;
void boundary_walk(int pj,int pk,TwoJet a,int qi,bool qedge){
    ++nt;Rect b=tr2[qi];TwoJet z{b.f,{},{},false};
    if(qedge){z=edgejet[b.j];for(int j=b.j+1;j<b.k;j++)z=zzjoin(z,edgejet[j]);}
    if(directly_separated(a.e,z.e)){ndir++;return;}
    if(necessary(a,z,qedge)){ncrit++;return;}
    if(nearby(pj,pk,b,qedge)){nnear++;return;}
    bool end=(pk-pj==1&&(qedge?b.k-b.j==1:b.L<0));
    if(end||nt>3500000){
        nleft++;pending_boundary<<pj<<" "<<pk<<" "<<b.a<<" "<<b.b<<" "<<b.j<<" "<<b.k<<" "<<qedge<<"\n";return;
    }
    if(pk-pj>1&&(qedge?pk-pj>=b.k-b.j:(pk-pj)*3>=(b.b-b.a)*(b.k-b.j))){
        int m=(pj+pk)/2;TwoJet l=edgejet[pj],h=edgejet[m];
        for(int i=pj+1;i<m;i++)l=zzjoin(l,edgejet[i]);for(int i=m+1;i<pk;i++)h=zzjoin(h,edgejet[i]);
        boundary_walk(pj,m,l,qi,qedge);boundary_walk(m,pk,h,qi,qedge);return;
    }
    if(qedge){
        int m=(b.j+b.k)/2;int l=tr2.size();tr2.push_back({0,1,b.j,m});int h=tr2.size();tr2.push_back({0,1,m,b.k});
        boundary_walk(pj,pk,a,l,true);boundary_walk(pj,pk,a,h,true);return;
    }
    boundary_walk(pj,pk,a,b.L,false);boundary_walk(pj,pk,a,b.R,false);
}
int main(int argc,char**argv){
    int group=stoi(argv[1]),ng=stoi(argv[2]);
    ifstream f("canonical-world.bin",ios::binary);int hd[3];readbin(hd,sizeof(hd),f);na=hd[0];nu=hd[1];nf=hd[2];
    if(na!=326||nu!=256||nf!=1025)throw 22;rows=na-1+polar_bands;
    double zz[3];readbin(zz,sizeof(zz),f);tip=zz[0];flat=zz[1];Smax=zz[2];sr.resize(na);readbin(sr.data(),na*sizeof(double),f);
    nodes.resize(na*nu);for(auto &n:nodes){double v[3][3][3];readbin(v,sizeof(v),f);
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++)n.a[i][j][k]=I(v[i][j][k]);}
    make_table();weights();edges(f);r=I(101)/100;
    for(int i=0;i<rows;i++)for(int j=0;j<nu;j++){
        cells.push_back(enclose_patch(i,j));if(i<nearrows)nearjet.push_back(soft_jet(i,j));
    }
    for(int j=0;j<nu;j++)edgejet.push_back(hard_jet(j));
    for(int i=0;i<8;i++)for(int j=0;j<16;j++)seeds.push_back(makerect(i*rows/8,(i+1)*rows/8,j*nu/16,(j+1)*nu/16));
    string id=to_string(group);pending_boundary.open("exact-boundary-soft-rolling-unresolved-"+id+".txt");int own=0;
    for(int j=group;j<16;j+=ng){
        int pj=j*nu/16,pk=(j+1)*nu/16;TwoJet a=edgejet[pj];for(int x=pj+1;x<pk;x++)a=zzjoin(a,edgejet[x]);
        for(auto k:seeds){own++;boundary_walk(pj,pk,a,k,false);}
        for(int k=j;k<16;k++){int q=tr2.size();tr2.push_back({0,1,k*nu/16,(k+1)*nu/16});own++;boundary_walk(pj,pk,a,q,true);}
    }
    ofstream out("exact-boundary-soft-rolling-count-"+id+".txt");
    out<<group<<" "<<ng<<" "<<own<<" "<<nt<<" "<<ndir<<" "<<ncrit<<" "<<nnear<<" "<<nleft<<"\n";
    cout<<"ACTUAL EARLIEST BOUNDARY CONTACTS "<<group<<" "<<ng<<" "<<own<<" "<<nt<<" "<<ndir<<" "<<ncrit<<" "<<nnear<<" "<<nleft<<endl;
}
'''


def main(group,ng):
    t0=time.perf_counter();[path]=list(Path("canonical").rglob(old.OUT+".npz"))
    with np.load(path) as b,Path("canonical-world.bin").open("wb") as f:
        s,j,h=b["s"],b["jet"],b["hard"];np.asarray([len(s),j.shape[1],len(h)],dtype="<i4").tofile(f)
        np.asarray([b["tip"],b["flat"],b["S"]],dtype="<f8").tofile(f);s.astype("<f8").tofile(f)
        j.astype("<f8").tofile(f);np.stack((h.real,h.imag),axis=-1).astype("<f8").tofile(f)
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode());lib=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    source=lib[:lib.index("void chase(")]+old.CPP[:old.CPP.index("int main(){")]
    source=source.replace("I amp(0,mag(re)+mag(im));","I amp(0,(I(mag(re))+I(mag(im))).h);")
    source+=interior.EXTRA[:interior.EXTRA.index("int main(int argc")]+EXTRA
    Path("boundary.cpp").write_text("#include <tuple>\n"+source)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","boundary.cpp","-o","boundary"],check=True)
    subprocess.run(["./boundary",str(group),str(ng)],check=True)
    print("TRUE BOUNDARY TIME",time.perf_counter()-t0,flush=True)


if __name__=="__main__":main(int(sys.argv[1]),int(sys.argv[2]))
