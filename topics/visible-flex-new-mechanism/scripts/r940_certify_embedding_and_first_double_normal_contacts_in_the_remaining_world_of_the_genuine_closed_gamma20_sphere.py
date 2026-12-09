"""Check embedding and every remaining first double-normal contact on the complete, exactly joined Gamma20 sphere."""
import ast,json,sys,subprocess,shutil
from pathlib import Path
import r940_certify_the_focal_matrices_and_position_radius_of_the_single_complete_biquintic_cap_with_exact_fourier_edge_remainders as old
CHECK=r'''
struct EB{V x,n,es,eu;};
EB hull_box(EB a,const EB&b){
    cover(a.x,b.x);cover(a.n,b.n);cover(a.es,b.es);cover(a.eu,b.eu);return a;
}
V yreflect(V x){x[1]=-x[1];return x;}
EB reflected(EB a){return {yreflect(a.x),yreflect(a.n),scalev(-1,yreflect(a.es)),yreflect(a.eu)};}
vector<EB> read_boxes(string file,int count){
    ifstream f(file,ios::binary);if(!f)throw runtime_error("missing closed material enclosure file");
    vector<EB> ans(count);
    for(auto &a:ans)for(auto t:{&a.x,&a.n,&a.es,&a.eu})for(auto &z:*t){
        double d[2];f.read((char*)d,sizeof(d));if(!f||d[0]>d[1]||!isfinite(d[0])||!isfinite(d[1]))throw runtime_error("invalid interval stream");
        z=I(d[0],d[1]);
    }
    char extra;if(f.read(&extra,1))throw runtime_error("unexpected extra certified boxes");return ans;
}
bool excludes0(I x){return x.l>0||x.h<0;}
struct FootBlock{int a,b,j,k,l=-1,h=-1,tag=0;EB f;};
vector<EB> cells;vector<FootBlock> world_tree;vector<int> heads;
const int NC=8,NA=48,NS=337,NU=256,NH=NC+NA+NS,NR=2*NH;
int make_tree(int a,int b,int j,int k,int tag){
    int p=world_tree.size();world_tree.push_back({a,b,j,k,-1,-1,tag});
    if(b-a==1&&k-j==1){world_tree[p].f=cells[a*NU+j];return p;}
    int l,h;
    if((b-a>=k-j&&b-a>1)||k-j==1){int m=(a+b)/2;l=make_tree(a,m,j,k,tag);h=make_tree(m,b,j,k,tag);}
    else{int m=(j+k)/2;l=make_tree(a,b,j,m,tag);h=make_tree(a,b,m,k,tag);}
    world_tree[p].l=l;world_tree[p].h=h;world_tree[p].f=hull_box(world_tree[l].f,world_tree[h].f);return p;
}
bool positive_chart(const EB&e){
    V am=midvec(e.es),bm=midvec(e.eu);double aa=mid(length_sq(am));if(!(aa>0))return false;
    double p=mid(dot3(am,bm))/aa;double bb=mid(length_sq(subv(bm,scalev(p,am))));if(!(bb>0))return false;
    V a=scalev(1/sqrt(aa),e.es),b=scalev(1/sqrt(bb),subv(e.eu,scalev(p,e.es)));
    I A=dot3(a,a),B=dot3(a,b),C=dot3(b,b);return A.l>0&&C.l>0&&(A*C-sq(B)).l>0;
}
bool strict_projection(const V&d,const EB&e){return excludes0(dot3(d,e.es))||excludes0(dot3(d,e.eu));}
map<array<int,4>,bool> chart_cache;
bool chart(const FootBlock&a,const FootBlock&b,int i,int j){
    if(i==j)return positive_chart(a.f);
    int lo=min(a.a,b.a),hi=max(a.b,b.b);if(hi-lo>68)return false;
    int left=0,right=NU*3;for(int c:{-NU,0,NU}){
        int u=min(a.j,b.j+c),v=max(a.k,b.k+c);if(v-u<right-left){left=u;right=v;}
    }
    if(right-left>45||(hi-lo)*(right-left)>520)return false;
    if(left<0){left+=NU;right+=NU;}array<int,4> key{lo,hi,left,right};
    auto it=chart_cache.find(key);if(it!=chart_cache.end())return it->second;
    EB z=cells[lo*NU+left%NU];for(int r=lo;r<hi;r++)for(int u=left;u<right;u++){
        auto &q=cells[r*NU+(u%NU)];cover(z.es,q.es);cover(z.eu,q.eu);
    }
    bool ok=positive_chart(z);if(chart_cache.size()<600000)chart_cache.emplace(key,ok);return ok;
}
long long calls=0,ordinary=0,direction_count=0,jacobian=0,leftover=0;ofstream residual;
void inspect(int p,int q){
    calls++;const FootBlock &a=world_tree[p],&b=world_tree[q];V d=subv(b.f.x,a.f.x);I D=length_sq(d);
    if(D.l>0){
        if(D.l>(4*sq(r)).h||(D-2*r*I(max(mag(dot3(d,a.f.n)),mag(dot3(d,b.f.n))))).l>=0){ordinary++;return;}
        V n=cross3(a.f.n,b.f.n);
        if(excludes0(n[0])||excludes0(n[1])||excludes0(n[2])||strict_projection(d,a.f)||strict_projection(d,b.f)){direction_count++;return;}
    }
    if(chart(a,b,p,q)){jacobian++;return;}
    if((a.l<0&&b.l<0)||calls>9000000){
        leftover++;residual<<a.a<<" "<<a.b<<" "<<a.j<<" "<<a.k<<" "<<b.a<<" "<<b.b<<" "<<b.j<<" "<<b.k<<"\n";return;
    }
    if(p==q){inspect(a.l,a.l);inspect(a.l,a.h);inspect(a.h,a.h);return;}
    if(a.l>=0&&(b.l<0||(a.b-a.a)*(a.k-a.j)>=(b.b-b.a)*(b.k-b.j))){inspect(a.l,q);inspect(a.h,q);}
    else{inspect(p,b.l);inspect(p,b.h);}
}
int main(int argc,char**argv){
    if(argc!=5)throw 14;int group=stoi(argv[1]),ng=stoi(argv[2]);I height=I(stod(argv[3]))/I(stod(argv[4]));
    auto C=read_boxes("waist-boundary-boxes.bin",NU),A=read_boxes("true-shoulder-boxes.bin",NA*NU),S=read_boxes("true-soft-boxes.bin",NS*NU);
    r=I(101)/100;cells.resize(NR*NU);double product_diameter=0;
    for(int i=0;i<NH;i++)for(int j=0;j<NU;j++){
        EB z;
        if(i<NC){
            z=C[j];z.x[1]=height*I(i,i+1)/NC;I d=length_sq(z.x);
            product_diameter=max(product_diameter,(2*root(I(d.h))).h);
        }else if(i<NC+NA)z=A[(i-NC)*NU+j];
        else z=S[(i-NC-NA)*NU+j];
        cells[(NH+i)*NU+j]=z;cells[(NH-i-1)*NU+j]=reflected(z);
    }
    vector<int> cut{0,NS,NS+NA,NH,NH+NC,NH+NC+NA,NR};
    for(int b=0;b<6;b++)for(int a=cut[b];a<cut[b+1];a+=16)for(int j=0;j<NU;j+=16)
        heads.push_back(make_tree(a,min(a+16,cut[b+1]),j,j+16,b==0||b==5?1:0));
    residual.open("closed-gamma20-remaining-pair-addresses-"+to_string(group)+".txt");
    long long total=0,own=0,soft=0;
    for(int i=0;i<(int)heads.size();i++)for(int k=i;k<(int)heads.size();k++){
        int x=heads[i],y=heads[k];if(world_tree[x].tag&&world_tree[y].tag){soft++;continue;}
        if(total++%ng!=group)continue;own++;inspect(x,y);
    }
    ofstream f("closed-gamma20-pair-receipt-"+to_string(group)+".txt");
    f<<group<<" "<<ng<<" "<<heads.size()<<" "<<soft<<" "<<total<<" "<<own<<" "<<calls<<" "<<ordinary<<" "<<direction_count<<" "<<jacobian<<" "<<leftover<<" "<<setprecision(17)<<product_diameter<<"\n";
    cout<<"TRUE FULL CLOSED GAMMA20 WORLD PAIRS "<<group<<" "<<ng<<" "<<heads.size()<<" "<<soft<<" "<<total<<" "<<own<<" "<<calls<<" "<<ordinary<<" "<<direction_count<<" "<<jacobian<<" "<<leftover<<" "<<setprecision(17)<<product_diameter<<endl;
}
'''

def main(group,parts):
    for file in ("waist-boundary-boxes.bin","true-shoulder-boxes.bin","true-soft-boxes.bin","waist-height.json","geometry-of-true-shoulder.txt"):
        [f]=list(Path("directed-world").rglob(file));Path(file).symlink_to(f.resolve())
    q=Path("geometry-of-true-shoulder.txt").read_text().split()
    # Pair checking can still proceed independently if focal proof has retained boxes.
    exact=json.loads(Path("waist-height.json").read_text());print("PARENT LOCAL GEOMETRY",q,flush=True)
    mod=ast.parse(old.blob("4ae5afe0478702ff5587cb45c1f0b08593678588").decode())
    core=next(ast.literal_eval(n.value) for n in mod.body if isinstance(n,ast.Assign) and any(getattr(t,"id","")=="CPP" for t in n.targets))
    Path("core.hpp").write_bytes(old.blob("f86868e5f51f6079c0934655b5700fd077976347"))
    Path("closed.cpp").write_text(core[:core.index("void chase(")]+CHECK)
    subprocess.run(["g++","-O3","-std=c++17","-fno-fast-math","-ffp-contract=off","closed.cpp","-o","closed"],check=True)
    subprocess.run(["./closed",str(group),str(parts),str(exact["numerator"]),str(exact["denominator"])],check=True)
if __name__=="__main__":main(int(sys.argv[1]),int(sys.argv[2]))
