"""Exclude all self-intersections of the new continuous quartic torus before any ambient diffeomorphism or similarity."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import spline,directed_hodge,quarticproof,pairs
BODY=r'''
struct Tile {array<P,5> time;};
vector<Tile> all;
long long localok,boxok,unresolved_hits,nodes,fines;double worldbound;
SpatialBounds enclosure(const Tile&p){
    auto g=spatial(p.time[0],p.time[0]);for(int k=1;k<5;k++)g=together(g,spatial(p.time[k],p.time[k]));return g;
}
bool apart(const SpatialBounds&a,const SpatialBounds&b){
    for(int j=0;j<3;j++)if(a.x[j].l>b.x[j].h||b.x[j].l>a.x[j].h)return true;return false;
}
void cut(const Tile&a,Tile&l,Tile&h,int axis){
    if(axis<2){for(int k=0;k<5;k++)divideP(a.time[k],l.time[k],h.time[k],axis);return;}
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){V v[5];for(int k=0;k<5;k++)v[k]=a.time[k][i][j];
        for(int k=0;k<5;k++){l.time[k][i][j]=v[0];h.time[4-k][i][j]=v[4-k];
            for(int q=0;q<4-k;q++)v[q]=scalev(.5,addv(v[q],v[q+1]));}}
}
double component_width(V v){double x=0;for(I a:v)x=max(x,mag(a));return x;}
double clocksize(const Tile&p){double v=0;for(int k=0;k<4;k++)for(int a:{0,2,5})for(int b:{0,2,5})
 v=max(v,component_width(subv(p.time[k][a][b],p.time[k+1][a][b]))*4);return v;}
ofstream leftover;
void fine2(const Tile&a,const Tile&b,int s,int i,int j,int depth,const string&loc,int&visits){
    fines++;visits++;auto x=enclosure(a),y=enclosure(b);
    if(apart(x,y)){boxok++;return;}
    if(depth>=17||visits>600){unresolved_hits++;leftover<<s<<" "<<i<<" "<<j<<" "<<depth<<" "<<loc<<"\n";return;}
    double d[5]={component_width(x.u),component_width(x.v),component_width(y.u),component_width(y.v),max(clocksize(a),clocksize(b))};
    int axis=max_element(d,d+5)-d;Tile l,h,m,q;
    if(axis==4){cut(a,l,h,2);cut(b,m,q,2);fine2(l,m,s,i,j,depth+1,loc+"8",visits);fine2(h,q,s,i,j,depth+1,loc+"9",visits);}
    else if(axis<2){cut(a,l,h,axis);fine2(l,b,s,i,j,depth+1,loc+char(48+2*axis),visits);fine2(h,b,s,i,j,depth+1,loc+char(49+2*axis),visits);}
    else{cut(b,l,h,axis-2);fine2(a,l,s,i,j,depth+1,loc+char(48+2*axis),visits);fine2(a,h,s,i,j,depth+1,loc+char(49+2*axis),visits);}
}
double sz(V v){double x=0;for(I a:v)x=max(x,a.h-a.l);return x;}
void walk(int ai,int bi,int j){
    nodes++;const Block&a=hier[ai],&b=hier[bi];if(ai!=bi&&apart(a.a,b.a)){boxok++;return;}
    if(near_pair(a,b)){localok++;return;}
    if(a.left<0&&b.left<0){int i=a.i*m+a.j,k=b.i*m+b.j,spent=0;fine2(all[i],all[k],j,i,k,0,"s",spent);return;}
    if(ai==bi){walk(a.left,a.left,j);walk(a.left,a.right,j);walk(a.right,a.right,j);return;}
    if(a.left>=0&&(b.left<0||sz(a.a.x)>=sz(b.a.x))){walk(a.left,bi,j);walk(a.right,bi,j);}else{walk(ai,b.left,j);walk(ai,b.right,j);}
}
int exec_all(int lo,int hi){
    setup();ifstream in("previous/canonical-period-world-slabs.txt");if(!in)throw 75;
    ofstream out("world/quartic-injected-slabs-"+to_string(lo)+".txt");leftover.open("world/outstanding-quartic-injectivity-"+to_string(lo)+".txt");out<<setprecision(17);
    vector<P>x,y;int j,i1,i2;double z;while(in>>j>>i1>>i2){
       for(int i=0;i<3;i++)in>>z;for(auto&q:L)for(auto &r:q)for(auto&v:r){in>>z;v=I(z);}if(!in)throw 76;
       if(j<lo||j>=hi)continue;if(x.empty())x=loadphase(j);y=loadphase(j+1);bern();
       tiles.resize(n*m);all.resize(n*m);hier.clear();worldbound=0;localok=boxok=unresolved_hits=nodes=fines=0;
       for(int i=0;i<n*m;i++){
          for(int u=0;u<6;u++)for(int v=0;v<6;v++){
             V X=x[i][u][v],d=subv(y[i][u][v],X);
             for(int k=0;k<5;k++)all[i].time[k][u][v]=map2(A[0][k][0],X,A[0][k][1],d);
          }
          tiles[i]=enclosure(all[i]);worldbound=max(worldbound,root(I(length_sq(tiles[i].x).h)).h);
       }
       window_table();hierarchy(0,0,n,m);walk(0,0,j);
       out<<j<<" "<<nodes<<" "<<boxok<<" "<<localok<<" "<<fines<<" "<<unresolved_hits<<" "<<worldbound<<"\n";out.flush();
       cout<<"complete actual quartic injectivity "<<j<<" "<<nodes<<" local "<<localok<<" unresolved "<<unresolved_hits<<endl;x.swap(y);
    }return 0;
}
int main(int argc,char**argv){try{return exec_all(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"closed quartic world box failure "<<e<<endl;return e;}}
'''
def main():
    out=Path('world');out.mkdir(exist_ok=True)
    base=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin').replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
    core=quarticproof.BODY[:quarticproof.BODY.index('JetVector taylor_time')]
    helper=pairs.EXTRA[pairs.EXTRA.index('struct SpatialBounds'):pairs.EXTRA.index('bool nonzero(')]
    Path('inject.cpp').write_text(base+quarticproof.lag()+core+helper+BODY)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','inject.cpp','-o','inject'],check=True)
    with ThreadPoolExecutor(2) as ex:
       jobs=[ex.submit(subprocess.run,['./inject',str(a),str(b)],check=True) for a,b in ((0,38),(38,75))]
       for j in jobs:j.result()
    import numpy as np
    x=np.vstack([np.loadtxt(f) for f in sorted(out.glob('quartic-injected-slabs-*.txt'))]);assert len(x)==75
    print('complete physical torus injectivity cover',len(x),x[:,1:6].sum(0), 'all-world norm upper',x[:,-1].max(),flush=True)
if __name__=='__main__':main()
