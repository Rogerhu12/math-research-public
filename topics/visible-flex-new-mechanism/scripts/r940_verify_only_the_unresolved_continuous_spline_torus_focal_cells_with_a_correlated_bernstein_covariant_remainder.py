"""Apply a correlated finite-step focal enclosure to the unfinished material/time cells of the registered world spline."""
from pathlib import Path
import subprocess
import spline
SOURCE=r'''
struct Deriv {V v[5];};
P diffnet(const P&p,int dim){
    P d;
    for(int i=0;i<6;i++)for(int j=0;j<6;j++){
        int k=dim==0?i:j;V v{};
        if(k>0)v=scalev(k,subv(p[i][j],dim==0?p[i-1][j]:p[i][j-1]));
        if(k<5)v=addv(v,scalev(5-k,subv(dim==0?p[i+1][j]:p[i][j+1],p[i][j])));
        d[i][j]=v;
    }return d;
}
void net6(const P&p,Deriv *out){
    P u=diffnet(p,0),v=diffnet(p,1),a=diffnet(u,0),b=diffnet(u,1),c=diffnet(v,1);
    for(int i=0;i<6;i++)for(int j=0;j<6;j++)out[i*6+j]={{u[i][j],v[i][j],a[i][j],b[i][j],c[i][j]}};
}
double nupper(I v){return sqrt(max(0.,v.h))*(1+1e-14)+1e-200;}
void arrange(const Deriv&W,I aa,I x,I bb,V T[2],V H[3]){
    T[0]=scalev(aa,W.v[0]);
    T[1]=scalev(bb,subv(W.v[1],scalev(x,W.v[0])));
    H[0]=scalev(aa*aa,W.v[2]);H[1]=scalev(aa*bb,subv(W.v[3],scalev(x,W.v[2])));
    H[2]=scalev(bb*bb,addv(subv(W.v[4],scalev(2*x,W.v[3])),scalev(x*x,W.v[2])));
}
struct Decision{bool pass;int split;double lower;};
Decision nonlinear(const Slab&s){
    Deriv W[72],z{};net6(s.ends[0],W);net6(s.ends[1],W+36);int choose[6]={1,5,10,10,5,1};
    for(int a=0;a<72;a++){I q=I(choose[(a%36)/6]*choose[a%6])/2048;
        for(int k=0;k<5;k++)z.v[k]=addv(z.v[k],scalev(q,W[a].v[k]));}
    I gu=length_sq(z.v[0]);if(gu.l<=0)return {false,0,0};I aa=1/root(gu),x=dot3(z.v[0],z.v[1])/gu,gv=length_sq(subv(z.v[1],scalev(x,z.v[0])));
    if(gv.l<=0)return {false,1,0};I bb=1/root(gv);
    V T[2],H[3];arrange(z,aa,x,bb,T,H);V N=cross3(T[0],T[1]);I B[3],Gamma[3][2];
    for(int k=0;k<3;k++){B[k]=dot3(H[k],N);for(int i=0;i<2;i++)Gamma[k][i]=dot3(H[k],T[i]);}
    double basek=nupper(sq(B[0])+2*sq(B[1])+sq(B[2]));
    I M[72][2][3];double coords[72][16];double maxA=0,maxB=0,maxD=0;
    for(int a=0;a<72;a++){
        V t[2],h[3],e[2];arrange(W[a],aa,x,bb,t,h);
        I A[2][2],b[2];for(int j=0;j<2;j++){
            e[j]=subv(t[j],T[j]);for(int l=0;l<2;l++)A[j][l]=dot3(e[j],T[l]);b[j]=dot3(e[j],N);}
        maxA=max(maxA,nupper(sq(A[0][0])+sq(A[0][1])+sq(A[1][0])+sq(A[1][1])));
        maxB=max(maxB,nupper(sq(b[0])+sq(b[1])));I d2=0;
        coords[a][0]=mid(b[0]);coords[a][1]=mid(b[1]);coords[a][2]=mid(A[0][0]+A[1][1]);
        for(int k=0;k<3;k++){
            V d=subv(subv(subv(h[k],H[k]),scalev(Gamma[k][0],e[0])),scalev(Gamma[k][1],e[1]));
            d2=d2+(k==1?2:1)*length_sq(d);I cur=B[k]+dot3(d,N);
            int i=k==2?1:0,j=k==0?0:1;
            I G=I(i==j?1:0)+A[i][j]+A[j][i];M[a][0][k]=G+r*cur;M[a][1][k]=G-r*cur;
            coords[a][3+k]=mid(G);coords[a][6+k]=mid(r*cur);
            coords[a][9+k]=mid(r*dot3(d,T[0]));coords[a][12+k]=mid(r*dot3(d,T[1]));
        }
        maxD=max(maxD,nupper(d2));coords[a][15]=mid(A[0][1]-A[1][0]);
    }
    int dim=0;double delta[3]{};
    for(int a=0;a<72;a++)for(int d=0;d<3;d++){
        if((d==0&&(a%36)/6==5)||(d==1&&a%6==5)||(d==2&&a>=36))continue;
        int h=a+(d==0?6:d==1?1:36);double v=0;for(int k=0;k<16;k++)v+=pow(coords[a][k]-coords[h][k],2);
        delta[d]=max(delta[d],v*(d==2?1:25));}
    dim=max_element(delta,delta+3)-delta;
    if(maxA>=.9)return {false,dim,-1};
    I tan=I(maxB)/(1-I(maxA)),eta=r*(I(.5)*I(basek)*sq(tan)+I(maxD)*tan);
    double lower=1e20;
    for(int a=0;a<72;a++)for(int s=0;s<2;s++){
        I G=M[a][s][0]-eta,Hh=M[a][s][2]-eta,off=M[a][s][1],det=G*Hh-sq(off);
        if(G.l<=0||Hh.l<=0||det.l<=0)return {false,dim,min(G.l,det.l)};
        lower=min(lower,det.l/(max(G.h+Hh.h,1e-100)*(1+1e-14)));
    }
    return {true,dim,lower};
}
long long active_count,ok_count,left_count,initialcells;
double smallest;
ofstream spare;
struct Record{int t,p,d;long long code;};
void certify(const Slab&s,const Record&R,string route,int maxnew){
    active_count++;Decision q=nonlinear(s);if(q.pass){ok_count++;smallest=min(smallest,q.lower);return;}
    if(route.size()>=11||active_count>=maxnew){spare<<R.t<<" "<<R.p<<" "<<R.d<<" "<<R.code<<" "<<route<<"\n";left_count++;return;}
    Slab l,h;divideS(s,l,h,q.split);certify(l,R,route+char('0'+2*q.split),maxnew);
    certify(h,R,route+char('1'+2*q.split),maxnew);
}
int main(){
    setup();is_chart=false;double rr;ifstream b("previous/certified-spline-radius.txt");if(!(b>>rr))return 2;r=rr;
    ifstream input("previous/remaining-continuous-spatial-boxes-0.txt");vector<vector<Record>> rows(64);Record R;
    while(input>>R.t>>R.p>>R.d>>R.code)rows.at(R.t).push_back(R);
    if(!input.eof())return 3;spare.open("world/remaining-finite-focal-spline-subcells.txt");ofstream log("world/finite-focal-spline-subcell-summary.txt");
    int from=0,to=64;ifstream selects("phase-range.txt");if(selects)selects>>from>>to;
    auto A=loadphase(from);long long allok=0,allleft=0;
    for(int t=from;t<to;t++){auto B=loadphase(t+1);active_count=ok_count=left_count=0;smallest=1e20;
        for(auto R:rows[t]){
            Slab s{{A[R.p],B[R.p]}};int ds[30];long long addr=R.code;
            for(int d=R.d-1;d>=0;d--){ds[d]=addr%8;addr/=8;}
            for(int d=0;d<R.d;d++){Slab l,h;divideS(s,l,h,ds[d]/2);s=(ds[d]%2)?h:l;}
            certify(s,R,"",int(active_count)+1535);
        }
        allok+=ok_count;allleft+=left_count;log<<t<<" "<<rows[t].size()<<" "<<active_count<<" "<<ok_count<<" "<<left_count<<" "<<setprecision(17)<<smallest<<"\n";log.flush();
        cout<<"finite covariant focal slab "<<t<<" pending input "<<rows[t].size()<<" visited "<<active_count<<" new certified leaves "<<ok_count<<" left "<<left_count<<endl;
        A=move(B);
    }
    cout<<"finite covariant endpoint-registered world total new leaves "<<allok<<" residual "<<allleft<<endl;return 0;
}
'''
def main():
    Path('world').mkdir(exist_ok=True)
    code=spline.CPP.replace('int main(int argc,char**argv){','int previous_main(int argc,char**argv){')
    code=code.replace('"world/world-time-spline-sites.bin"','"previous/world-time-spline-sites.bin"')
    Path('focal.cpp').write_text(code+SOURCE)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','focal.cpp','-o','focal'],check=True)
    subprocess.run(['./focal'],check=True)
if __name__=='__main__':main()
