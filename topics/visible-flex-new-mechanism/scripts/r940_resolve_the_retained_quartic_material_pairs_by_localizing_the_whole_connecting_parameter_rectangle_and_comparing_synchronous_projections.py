"""Resolve only the retained quartic injectivity addresses by synchronous separation or a genuine integrated local chart."""
from pathlib import Path
import subprocess
import quarticproof,spline,pairs,inject
BODY=r'''
using R4=array<double,4>;
vector<P>X0,X1;
map<int,Tile> original;
Tile get(int id){
 auto it=original.find(id);if(it!=original.end())return it->second;Tile t;
 for(int i=0;i<6;i++)for(int j=0;j<6;j++){
     V x=X0[id][i][j],d=subv(X1[id][i][j],x);
     for(int k=0;k<5;k++)t.time[k][i][j]=map2(A[0][k][0],x,A[0][k][1],d);
 }
 original[id]=t;return t;
}
Tile restrict_time(Tile t,string clk){for(char c:clk){Tile l,h;cut(t,l,h,2);t=c=='1'?h:l;}return t;}
void trim(const P&p,P&q,int axis,I lo,I hi){
 for(int k=0;k<6;k++)for(int j=0;j<6;j++){V w[6];for(int z=0;z<6;z++)w[z]=axis==0?p[z][j]:p[j][z];
     for(int v=0;v<5;v++){I s=v<5-k?lo:hi;for(int h=0;h<5-v;h++)w[h]=addv(scalev(1-s,w[h]),scalev(s,w[h+1]));}
     if(axis==0)q[k][j]=w[0];else q[j][k]=w[0];}
}
bool local(const R4&a,const R4&b,string clk){
    double lo[2],hi[2];for(int k=0;k<2;k++){
       int step=k==0?n:m;double best=1e50;
       for(int s:{-step,0,step}){double v=min(a[2*k],b[2*k]+s),u=max(a[2*k+1],b[2*k+1]+s);
         if(u-v<best){best=u-v;lo[k]=v;hi[k]=u;}}if(best>3.01)return false;
    }
    V e{},f{};bool ready=false;
    for(int i=floor(lo[0]);i<ceil(hi[0]);i++)for(int j=floor(lo[1]);j<ceil(hi[1]);j++){
        double a0=max(0.,lo[0]-i),a1=min(1.,hi[0]-i),b0=max(0.,lo[1]-j),b1=min(1.,hi[1]-j);
        if(a1<=a0||b1<=b0)continue;
        Tile q=restrict_time(get(wrap(i,n)*m+wrap(j,m)),clk);
        for(int l=0;l<5;l++){
            P tmp,y;trim(q.time[l],tmp,0,I(a0),I(a1));trim(tmp,y,1,I(b0),I(b1));auto bound=spatial(y,y);
            V u=scalev(I(1)/(I(a1)-I(a0)),bound.u),v=scalev(I(1)/(I(b1)-I(b0)),bound.v);
            if(!ready){e=u;f=v;ready=true;}else{cover(e,u);cover(f,v);}
        }
    }
    if(!ready)return false;V em=midvec(e),fm=midvec(f);double n2=mid(length_sq(em));if(!(n2>0))return false;
    double c=mid(dot3(em,fm))/n2;V v=subv(f,scalev(c,e));
    I aa=dot3(e,e),bb=dot3(v,v),ef=dot3(e,v);
    return aa.l>0&&bb.l>0&&(aa*bb-sq(ef)).l>0;
}
bool projected(const Tile&a,const Tile&b){
   auto a0=enclosure(a),b0=enclosure(b);if(apart(a0,b0))return true;
   V d=midvec(subv(a0.x,b0.x)); V t=cross3(midvec(a0.u),midvec(a0.v));
   for(V n0:{d,t,cross3(midvec(b0.u),midvec(b0.v)),midvec(a0.u),midvec(a0.v)}){
      bool pos=true,neg=true;
      for(int k=0;k<5;k++){
          I x=dot3(n0,a.time[k][0][0]),y=dot3(n0,b.time[k][0][0]);
          for(int i=0;i<6;i++)for(int j=0;j<6;j++){x=hull(x,dot3(n0,a.time[k][i][j]));y=hull(y,dot3(n0,b.time[k][i][j]));}
          pos=pos&&(x.l>y.h);neg=neg&&(x.h<y.l);
      }
      if(pos||neg)return true;
   }return false;
}
void update(Tile&a,Tile&b,R4&A,R4&B,int dim,int sign,string&clk){
 Tile l,h,m,q;if(dim==4){cut(a,l,h,2);cut(b,m,q,2);a=sign?h:l;b=sign?q:m;clk+=char(48+sign);return;}
 Tile&t=dim<2?a:b;R4&v=dim<2?A:B;int k=dim%2;cut(t,l,h,k);t=sign?h:l;double mid=.5*(v[k*2]+v[k*2+1]);v[2*k+(sign==0)]=mid;
}
long long nleaf=0,localcount=0,separatecount=0,openct=0;ofstream no;
void check(const Tile&a,const Tile&b,const R4&A,const R4&B,string clk,int depth,int s,int pa,int pb,string addr){
 nleaf++;if(projected(a,b)){separatecount++;return;}if(local(A,B,clk)){localcount++;return;}
 if(depth>=10){openct++;no<<s<<" "<<pa<<" "<<pb<<" "<<addr<<"\n";return;}
 auto x=enclosure(a),y=enclosure(b);double spread[5]={component_width(x.u),component_width(x.v),component_width(y.u),component_width(y.v),max(clocksize(a),clocksize(b))};
 int d=max_element(spread,spread+5)-spread;for(int h=0;h<2;h++){Tile aa=a,bb=b;R4 ap=A,bp=B;string c=clk;update(aa,bb,ap,bp,d,h,c);check(aa,bb,ap,bp,c,depth+1,s,pa,pb,addr+char(48+2*d+h));}
}
int main(){
 setup();ifstream in("previous/canonical-period-world-slabs.txt");ifstream p("world/all-injectivity-incoming.txt");
 ofstream out("world/resolved-actual-quartic-pairs.txt");no.open("world/surviving-actual-quartic-pairs.txt");if(!in||!p)throw 40;
 int phase,pa,pb,s,ia,ib,depthin;string addr;double z;p>>phase>>pa>>pb>>depthin>>addr;long long old=0;
 while(in>>s>>ia>>ib){
   for(int i=0;i<3;i++)in>>z;for(auto&q:L)for(auto &r:q)for(auto&v:r){in>>z;v=I(z);}if(!p||phase!=s)continue;
   bern();X0=loadphase(s);X1=loadphase(s+1);original.clear();
   while(p&&phase==s){if(addr.size()!=size_t(depthin+1)||addr[0]!=char(115))throw 42;int a=pa/m,b=pa%m,c=pb/m,d=pb%m;R4 ap={double(a),double(a+1),double(b),double(b+1)},bp={double(c),double(c+1),double(d),double(d+1)};
        Tile x=get(pa),y=get(pb);string clk;for(char v:addr.substr(1))update(x,y,ap,bp,(v-48)/2,(v-48)%2,clk);
        check(x,y,ap,bp,clk,0,s,pa,pb,addr);old++;p>>phase>>pa>>pb>>depthin>>addr;
   }out<<s<<" "<<old<<" "<<nleaf<<" "<<separatecount<<" "<<localcount<<" "<<openct<<"\n";out.flush();
 }
 if(old!=1847)throw 43;cout<<"direct complete remaining quartic self-pair cover "<<old<<" "<<nleaf<<" "<<separatecount<<" "<<localcount<<" "<<openct<<endl;
}
'''
def main():
    o=Path('world');o.mkdir(exist_ok=True);p=Path('previous')
    q=sorted([a for f in p.glob('outstanding-quartic-injectivity-*.txt') for a in f.read_text().splitlines()],key=lambda l:int(l.split()[0]))
    assert len(q)==1847
    (o/'all-injectivity-incoming.txt').write_text('\n'.join(q)+'\n')
    c=spline.CPP.replace('constexpr int n=81,m=73','constexpr int n=81,m=89').replace('world/world-time-spline-sites.bin','previous/canonical-period-world-knots.bin').replace('int main(int argc,char**argv){','int original_main(int argc,char**argv){')
    core=quarticproof.BODY[:quarticproof.BODY.index('JetVector taylor_time')]
    lib=pairs.EXTRA[pairs.EXTRA.index('struct SpatialBounds'):pairs.EXTRA.index('bool nonzero(')]
    old=inject.BODY[:inject.BODY.index('ofstream leftover;')]
    Path('continueinject.cpp').write_text('#include <map>\n'+c+quarticproof.lag()+core+lib+old+BODY)
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','continueinject.cpp','-o','continueinject'],check=True)
    subprocess.run(['./continueinject'],check=True)
if __name__=='__main__':main()
