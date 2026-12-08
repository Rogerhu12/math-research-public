"""Test both principal-curvature signs on the exact isoperiodic physical family, with its conformal motion and full area scaling."""
from pathlib import Path
from fractions import Fraction as F
import subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import quarticarea
from fullcheck import B,plusroot,split
from quarticproof import inverse
from math import comb
EXTRA=r'''
struct DomainPatch{array<P,5> s;V b0,b1;};
M3 localmat[5][2]; I bcap,rgoal;
int bin_limit=380;long long visits_f,clear_f,left_f,divf[3]{};double detmargin;
ofstream pending_f;
void local_coeff(I s0,I s1){
 for(int k=0;k<5;k++)for(int h=0;h<2;h++)for(int a=0;a<3;a++)for(int b=0;b<3;b++){
    I v[5];for(int g=0;g<5;g++)v[g]=A[0][g][h][a][b];
    for(int l=0;l<4;l++){I z=l<4-k?s0:s1;for(int g=0;g<4-l;g++)v[g]=v[g]*(1-z)+v[g+1]*z;}
    localmat[k][h][a][b]=v[0];
 }
}
void divide_domain(const DomainPatch&p,DomainPatch&l,DomainPatch&h,int dim){
 if(dim<2){for(int j=0;j<5;j++)divideP(p.s[j],l.s[j],h.s[j],dim);l.b0=h.b0=p.b0;l.b1=h.b1=p.b1;return;}
 for(int i=0;i<6;i++)for(int j=0;j<6;j++){
    V v[5];for(int k=0;k<5;k++)v[k]=p.s[k][i][j];for(int k=0;k<5;k++){
        l.s[k][i][j]=v[0];h.s[4-k][i][j]=v[4-k];for(int a=0;a<4-k;a++)v[a]=scalev(.5,addv(v[a],v[a+1]));}}
 l.b0=p.b0;h.b1=p.b1;l.b1=h.b0=scalev(.5,addv(p.b0,p.b1));
}
bool test_focal(const array<V,5>&W,V X,V b){
 auto e=midvec(W[0]),f=midvec(W[1]);double d1=mid(length_sq(e));
 if(!(d1>0))return false;double x=mid(dot3(e,f))/d1,d2=mid(length_sq(subv(f,scalev(x,e))));
 if(!(d2>0))return false;I s=I(1/sqrt(d1)),v=I(1/sqrt(d2)),xx=I(x);
 e=scalev(s,W[0]);f=scalev(v,subv(W[1],scalev(xx,W[0])));
 V h[3]={scalev(s*s,W[2]),scalev(s*v,subv(W[3],scalev(xx,W[2]))),scalev(v*v,addv(subv(W[4],scalev(2*xx,W[3])),scalev(sq(xx),W[2])))};
 V c=cross3(e,f);I j=length_sq(c);if(j.l<=0)return false;V n=scalev(I(1)/root(j),c);I alpha=1-2*dot3(b,X)+length_sq(b)*length_sq(X);
 if(alpha.l<=0)return false;V wd=scalev(2,subv(scalev(length_sq(b),X),b));I ls=dot3(wd,n);
 I G[3]={length_sq(e),dot3(e,f),length_sq(f)},B[3];for(int k=0;k<3;k++){
    double a=mid(dot3(midvec(e),midvec(h[k]))),d=mid(dot3(midvec(f),midvec(h[k])));
    B[k]=dot3(n,subv(subv(h[k],scalev(a,e)),scalev(d,f)));}
 for(int sign:{-1,1}){I w=rgoal+sign*ls;
    I a=w*G[0]+sign*alpha*B[0],b1=w*G[1]+sign*alpha*B[1],z=w*G[2]+sign*alpha*B[2];
    I det=a*z-sq(b1);if(a.l<=0||z.l<=0||det.l<=0)return false;detmargin=min(detmargin,det.l);}
 return true;
}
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
Decision correlated(const DomainPatch&p,V pos,V bb_){
    Deriv W[180],z{};for(int j=0;j<5;j++)net6(p.s[j],W+36*j);int choose[6]={1,5,10,10,5,1},tc[5]={1,4,6,4,1};
    for(int a=0;a<180;a++){I q=I(tc[a/36]*choose[(a%36)/6]*choose[a%6])/16384;
        for(int k=0;k<5;k++)z.v[k]=addv(z.v[k],scalev(q,W[a].v[k]));}
    I gu=length_sq(z.v[0]);if(gu.l<=0)return {false,0,0};I aa=1/root(gu),x=dot3(z.v[0],z.v[1])/gu,gv=length_sq(subv(z.v[1],scalev(x,z.v[0])));
    if(gv.l<=0)return {false,1,0};I bb=1/root(gv);
    V T[2],H[3];arrange(z,aa,x,bb,T,H);V N=cross3(T[0],T[1]);I B[3],Gamma[3][2];
    for(int k=0;k<3;k++){B[k]=dot3(H[k],N);for(int i=0;i<2;i++)Gamma[k][i]=dot3(H[k],T[i]);}
    double basek=nupper(sq(B[0])+2*sq(B[1])+sq(B[2]));
    I Lg[180][3],Lb[180][3];double coords[180][16];double maxA=0,maxB=0,maxD=0;
    for(int a=0;a<180;a++){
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
            I G=I(i==j?1:0)+A[i][j]+A[j][i];Lg[a][k]=G;Lb[a][k]=cur;
            coords[a][3+k]=mid(G);coords[a][6+k]=mid(cur);
            coords[a][9+k]=mid(dot3(d,T[0]));coords[a][12+k]=mid(dot3(d,T[1]));
        }
        maxD=max(maxD,nupper(d2));coords[a][15]=mid(A[0][1]-A[1][0]);
    }
    int dim=0;double delta[3]{};
    for(int a=0;a<180;a++)for(int d=0;d<3;d++){
        if((d==0&&(a%36)/6==5)||(d==1&&a%6==5)||(d==2&&a>=144))continue;
        int h=a+(d==0?6:d==1?1:36);double v=0;for(int k=0;k<16;k++)v+=pow(coords[a][k]-coords[h][k],2);
        delta[d]=max(delta[d],v*(d==2?1:25));}
    dim=max_element(delta,delta+3)-delta;
    if(maxA>=.9)return {false,dim,-1};
    I tan=I(maxB)/(1-I(maxA)),unit_error=I(.5)*I(basek)*sq(tan)+I(maxD)*tan;
    V wd=scalev(2,subv(scalev(length_sq(bb_),pos),bb_));
    I D=1-2*dot3(pos,bb_)+length_sq(bb_)*length_sq(pos);
    I ell=dot3(wd,N)+I(-1,1)*I(nupper(length_sq(wd)))*tan;
    I den[2]={rgoal+ell,rgoal-ell},rad[2];for(int sg=0;sg<2;sg++){
        if(den[sg].l<=0)return {false,dim,0};rad[sg]=I((D/den[sg]).h);
    }
    double lower=1e20;
    for(int a=0;a<180;a++)for(int s=0;s<2;s++){
        I t=rad[s],eta=t*unit_error;I sg=s?-1:1;
        I G=Lg[a][0]+sg*t*Lb[a][0]-eta,Hh=Lg[a][2]+sg*t*Lb[a][2]-eta,off=Lg[a][1]+sg*t*Lb[a][1],det=G*Hh-sq(off);
        if(G.l<=0||Hh.l<=0||det.l<=0)return {false,dim,min(G.l,det.l)};
        lower=min(lower,det.l/(max(G.h+Hh.h,1e-100)*(1+1e-14)));
    }
    return {true,dim,lower};
}

void chase_focal(const DomainPatch&p,int tile,int phase,int depth,int us,int vs,int clock,string addr,int &work){
 visits_f++;work++;array<V,5>w;V x=p.s[0][0][0];V bb=p.b0;cover(bb,p.b1);double sw=0,tw=0;
 for(int a=0;a<5;a++){
    auto lo=jets(p.s[a]);if(a==0)w=lo;
    for(int i=0;i<5;i++)for(int j=0;j<3;j++){
       double c=i<2?1:10.;sw=max(sw,c*(lo[i][j].h-lo[i][j].l));tw=max(tw,c*abs(mid(w[i][j])-mid(lo[i][j])));}
    for(int j=0;j<5;j++)cover(w[j],lo[j]);for(auto &r:p.s[a])for(auto v:r)cover(x,v);
 }
 if(test_focal(w,x,bb)){clear_f++;return;}
 Decision qc=correlated(p,x,bb);if(qc.pass){clear_f++;detmargin=min(detmargin,qc.lower);return;}
 if(depth>=17||work>=bin_limit){pending_f<<phase<<" "<<tile<<" "<<addr<<"\n";left_f++;return;}
 int dim=qc.split;if(dim==2&&clock>=7)dim=us<=vs?0:1;DomainPatch lo,hi;divide_domain(p,lo,hi,dim);divf[dim]++;
 chase_focal(lo,tile,phase,depth+1,us+(dim==0),vs+(dim==1),clock+(dim==2),addr+char(48+2*dim),work);
 chase_focal(hi,tile,phase,depth+1,us+(dim==0),vs+(dim==1),clock+(dim==2),addr+char(49+2*dim),work);
}
int run(int lo,int hi){
 setup();ifstream in("world/full-focal-clock-controls.txt");if(!in)throw 6;
 ofstream out("world/exact-period-focal-slabs-"+to_string(lo)+".txt");pending_f.open("world/remaining-exact-period-focal-"+to_string(lo)+".txt");
 out<<setprecision(17);vector<P>x,y;int old=-1,j,raw;double d,r0,r1,t0,t1;
 while(in>>j>>raw>>r0>>r1>>t0>>t1){
    for(auto&q:L)for(auto&r:q)for(auto&v:r){in>>d;v=I(d);}V b0,b1;for(auto&v:b0){in>>d;v=I(d);}for(auto&v:b1){in>>d;v=I(d);}
    in>>d;rgoal=I(d);if(!in)throw 15;if(j<lo||j>=hi)continue;
    if(old!=raw){if(old+1==raw&&!y.empty())x.swap(y);else x=loadphase(raw);y=loadphase(raw+1);old=raw;}
    bern();local_coeff((I(t0)-I(r0))/(I(r1)-I(r0)),(I(t1)-I(r0))/(I(r1)-I(r0)));
    visits_f=clear_f=left_f=0;detmargin=1e200;
    for(int i=0;i<n*m;i++){
        DomainPatch p;p.b0=b0;p.b1=b1;
        for(int u=0;u<6;u++)for(int v=0;v<6;v++){
            V X=x[i][u][v],D=subv(y[i][u][v],X);
            for(int k=0;k<5;k++)p.s[k][u][v]=map2(localmat[k][0],X,localmat[k][1],D);}
        int work=0;chase_focal(p,i,j,0,0,0,0,"s",work);
    }
    out<<j<<" "<<visits_f<<" "<<clear_f<<" "<<left_f<<" "<<detmargin<<" "<<rgoal.l<<"\n";out.flush();
    cout<<"corrected all-coordinate true focal slab "<<j<<" "<<visits_f<<" "<<clear_f<<" "<<left_f<<endl;
 }return 0;
}
}
int main(int argc,char**argv){try{return marked_energy::run(stoi(argv[1]),stoi(argv[2]));}catch(int e){cerr<<"full focal proof error "<<e<<endl;return e;}}
'''
def area_bounds():
    raw={}
    for f in Path('previous').glob('all-area-controls-*.txt'):
        for line in f.read_text().splitlines():
            x=line.split();i=int(x[0]);assert i not in raw
            y=[B(F(float(x[k])),F(float(x[k+1]))) for k in range(7,len(x),2)];raw[i]=(x,y)
    source=np.loadtxt('world/full-conformal-original-intervals.txt');assert len(raw)==len(source)
    cv=inverse([[comb(4,k)*F(u,4)**k*(1-F(u,4))**(4-k) for k in range(5)] for u in range(5)])
    A0=raw[0][1][0];delta=plusroot(F(5))*F(34791,10**9);radius=F(266501,10**6)
    out=[];metadata=[]
    for i,line in enumerate(source):
        x,y=raw[i];co=[sum((y[k]*row[k] for k in range(5)),B(0)) for row in cv]
        lower=min(c.lo for c in co)-y[-1].hi;upper=max(c.hi for c in co)+y[-1].hi
        M=F(float(x[5]));b=F(float(x[6]));beta=b*M;assert beta<1
        # Compare the true simultaneous correction with this uncorrected conformal image.
        eps=beta*delta/(1-beta)
        cmax=(1+eps)**2*(1+delta)/(1-delta)**2;cmin=(1-eps)**2*(1-delta)/(1+delta)**2
        nerr=2*delta/(1-delta);add=2*b*b*delta*M+2*b*(1+beta)*(nerr+max(cmax-1,1-cmin))
        area_lip=(1+delta)/(1-eps)**2
        scale_lo=1/plusroot(upper/A0.lo);scale_hi=plusroot(A0.hi/lower)
        allowance=(scale_lo/(radius*area_lip)-add)/cmax
        floor=float(allowance)
        if F(floor)>allowance:floor=np.nextafter(floor,-np.inf)
        out.append(np.r_[line,floor]);metadata.append([i,float(scale_lo),float(scale_hi),float(eps),float(allowance),float(add)])
    np.savetxt('world/full-focal-clock-controls.txt',out,fmt='%.17g');np.savetxt('world/corrected-area-radius-transfer-budgets.txt',metadata,fmt='%.17g')
    return len(out)
def main():
    n=quarticarea.prepare();assert n==area_bounds();Path('completefocal.cpp').write_text(quarticarea.prefix()+EXTRA)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','completefocal.cpp','-o','completefocal'],check=True)
    with ThreadPoolExecutor(2) as ex:
       jobs=[ex.submit(subprocess.run,['./completefocal',str(a),str(b)],check=True) for a,b in [(0,(n+1)//2),((n+1)//2,n)]]
       for q in jobs:q.result()
    rows=np.vstack([np.loadtxt(k) for k in Path('world').glob('exact-period-focal-slabs-*.txt')])
    print('global true focal rows with all-time H and area correction',len(rows),rows[:,1:4].sum(0),flush=True)
if __name__=='__main__':main()
