"""Cover every pair of material parameters, including the diagonal, throughout all sixty-four physical time slabs."""
from pathlib import Path
import subprocess
import spline

EXTRA=r'''
struct SpatialBounds {V x,u,v;};
struct Block {SpatialBounds a;int i,j,ni,nj,left=-1,right=-1;};
vector<Block> hier;
vector<P> early,late;
vector<SpatialBounds> tiles;
using UV=array<V,2>;
array<array<vector<UV>,5>,5> tab;
double radius_upper;
long long visit=0,big=0,disjoint=0,station=0,near=0,finevis=0,openpairs=0,deep[5]{};
SpatialBounds spatial(const P&a,const P&b){
    SpatialBounds q;q.x=a[0][0];q.u=scalev(5,subv(a[1][0],a[0][0]));q.v=scalev(5,subv(a[0][1],a[0][0]));
    for(auto *p:{&a,&b})for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        cover(q.x,(*p)[i][j]);if(i<5)cover(q.u,scalev(5,subv((*p)[i+1][j],(*p)[i][j])));
        if(j<5)cover(q.v,scalev(5,subv((*p)[i][j+1],(*p)[i][j])));
    }return q;
}
SpatialBounds together(SpatialBounds a,SpatialBounds b){cover(a.x,b.x);cover(a.u,b.u);cover(a.v,b.v);return a;}
UV uvunion(UV a,UV b){cover(a[0],b[0]);cover(a[1],b[1]);return a;}
void window_table(){
    for(int q=0;q<=4;q++)for(int p=0;p<=4;p++){
        auto &s=tab[q][p];s.resize(n*m);
        for(int i=0;i<n;i++)for(int j=0;j<m;j++){
            int k=i*m+j;
            if(q==0&&p==0)s[k]={tiles[k].u,tiles[k].v};
            else if(q>0){auto &h=tab[q-1][p];s[k]=uvunion(h[k],h[wrap(i+(1<<(q-1)),n)*m+j]);}
            else{auto &h=tab[q][p-1];s[k]=uvunion(h[k],h[i*m+wrap(j+(1<<(p-1)),m)]);}
        }
    }
}
int hierarchy(int i,int j,int ni,int nj){
    int k=hier.size();hier.push_back({tiles[i*m+j],i,j,ni,nj});
    if(ni==1&&nj==1)return k;
    int l,h;if(ni>=nj){int p=ni/2;l=hierarchy(i,j,p,nj);h=hierarchy(i+p,j,ni-p,nj);}
    else {int p=nj/2;l=hierarchy(i,j,ni,p);h=hierarchy(i,j+p,ni,nj-p);}
    hier[k].left=l;hier[k].right=h;hier[k].a=together(hier[l].a,hier[h].a);
    return k;
}
pair<int,int> shortest(int i,int h,int j,int k,int N){
    int at=i,sz=3*N;for(int sh:{-N,0,N}){
        int a=min(i,j+sh),b=max(i+h,j+sh+k);if(b-a<sz){at=wrap(a,N);sz=b-a;}
    }return {at,sz};
}
bool near_pair(const Block&A,const Block&B){
    auto [i,w]=shortest(A.i,A.ni,B.i,B.ni,n);auto [j,h]=shortest(A.j,A.nj,B.j,B.nj,m);
    if(w>16||h>16)return false;
    int k=0,l=0;while(2*(1<<k)<=w)k++;while(2*(1<<l)<=h)l++;
    UV a=tab[k][l][i*m+j];
    for(int u:{i,wrap(i+w-(1<<k),n)})for(int v:{j,wrap(j+h-(1<<l),m)})
        a=uvunion(a,tab[k][l][u*m+v]);
    V um=midvec(a[0]),vm=midvec(a[1]);
    double uu=mid(length_sq(um));if(!(uu>0))return false;
    double x=mid(dot3(um,vm))/uu;
    V U=a[0],Vv=subv(a[1],scalev(x,a[0]));
    // Pairing independent derivative values anywhere along the whole lifted straight segment.
    I aa=dot3(U,U),bb=dot3(Vv,Vv),ab=dot3(U,Vv);
    return aa.l>0&&bb.l>0&&(aa*bb-sq(ab)).l>0;
}
bool nonzero(I a){return a.l>0||a.h<0;}
int separate(const SpatialBounds&a,const SpatialBounds&b){
    V d=subv(a.x,b.x);if(length_sq(d).l>sq(2*I(radius_upper)).h)return 1;
    if(nonzero(dot3(d,a.u))||nonzero(dot3(d,a.v))||nonzero(dot3(d,b.u))||nonzero(dot3(d,b.v)))return 2;
    return 0;
}
double widths(V v){double d=0;for(I x:v)d=max(d,x.h-x.l);return d;}
double dtime(const Slab&s){
    double d=0;for(int i:{0,2,5})for(int j:{0,2,5})for(int k=0;k<3;k++)
        d=max(d,mag(s.ends[0][i][j][k]-s.ends[1][i][j][k]));return d;
}
double length_upper(V v){double d=0;for(I x:v)d=max(d,mag(x));return d;}
ofstream unresolved;
int refine_limit=380;
void fine(const Slab&a,const Slab&b,int t,int pa,int pb,int depth,long long address,int &count){
    count++;finevis++;
    SpatialBounds x=spatial(a.ends[0],a.ends[1]),y=spatial(b.ends[0],b.ends[1]);
    int done=separate(x,y);if(done){if(done==1)disjoint++;else station++;return;}
    if(depth>=14||count>refine_limit){
        unresolved<<t<<" "<<pa<<" "<<pb<<" "<<depth<<" "<<address<<"\n";openpairs++;return;
    }
    double size[5]={length_upper(x.u),length_upper(x.v),length_upper(y.u),length_upper(y.v),max(dtime(a),dtime(b))};
    int dim=max_element(size,size+5)-size;Slab l,h,ll,hh;deep[dim]++;
    if(dim==4){divideS(a,l,h,2);divideS(b,ll,hh,2);fine(l,ll,t,pa,pb,depth+1,address*16+8,count);fine(h,hh,t,pa,pb,depth+1,address*16+9,count);}
    else if(dim<=1){divideS(a,l,h,dim);fine(l,b,t,pa,pb,depth+1,address*16+2*dim,count);fine(h,b,t,pa,pb,depth+1,address*16+2*dim+1,count);}
    else{divideS(b,l,h,dim-2);fine(a,l,t,pa,pb,depth+1,address*16+2*dim,count);fine(a,h,t,pa,pb,depth+1,address*16+2*dim+1,count);}
}
void search_pair(int a,int b,int t){
    visit++;const Block&A=hier[a];const Block&B=hier[b];
    if(a!=b){int s=separate(A.a,B.a);if(s){if(s==1)disjoint++;else station++;return;}}
    if(near_pair(A,B)){near++;return;}
    if(A.left<0&&B.left<0){int ai=A.i*m+A.j,bi=B.i*m+B.j;int count=0;big++;
        fine(Slab{{early[ai],late[ai]}},Slab{{early[bi],late[bi]}},t,ai,bi,0,0,count);return;}
    if(a==b){search_pair(A.left,A.left,t);search_pair(A.left,A.right,t);search_pair(A.right,A.right,t);return;}
    if(A.left>=0&&(B.left<0||widths(A.a.x)>=widths(B.a.x))){search_pair(A.left,b,t);search_pair(A.right,b,t);}
    else{search_pair(a,B.left,t);search_pair(a,B.right,t);}
}
int main(){
    setup();is_chart=false;if(!(ifstream("previous/certified-spline-radius.txt")>>radius_upper))throw 77;
    ofstream report("world/complete-space-time-two-foot-cover.txt");unresolved.open("world/remaining-doubly-normal-material-pairs.txt");
    early=loadphase(0);long long total=0;
    for(int t=0;t<64;t++){late=loadphase(t+1);hier.clear();tiles.resize(n*m);visit=big=disjoint=station=near=finevis=openpairs=0;fill_n(deep,5,0);
        for(int i=0;i<n*m;i++)tiles[i]=spatial(early[i],late[i]);
        window_table();hierarchy(0,0,n,m);search_pair(0,0,t);total+=openpairs;
        report<<t<<" "<<visit<<" "<<disjoint<<" "<<station<<" "<<near<<" "<<big<<" "<<finevis<<" "<<openpairs<<"\n";report.flush();
        cout<<"whole genuine rolling-ball slab "<<t<<" tree "<<visit<<" strict remote "<<disjoint<<" nonstationary "<<station<<" integrated local material "<<near
         <<" fine "<<finevis<<" pending "<<openpairs<<endl;early=move(late);
    }
    cout<<"all slabs total unverified pair regions "<<total<<endl;return 0;
}
'''
def main():
    Path('world').mkdir(exist_ok=True)
    source=spline.CPP.replace('int main(int argc,char**argv){','int old_spline_main(int argc,char**argv){')
    source=source.replace('"world/world-time-spline-sites.bin"','"previous/world-time-spline-sites.bin"')
    Path('pairs.cpp').write_text(source+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','pairs.cpp','-o','pairs'],check=True)
    subprocess.run(['./pairs'],check=True)

if __name__=='__main__':main()
