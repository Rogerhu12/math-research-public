// Original Cartan field and global cyclotomic-unit coordinates.
// Compile with g++ -std=c++17 -O3. Pass absolute discriminant and p,
// or run the seven class-four cases with no arguments. The single
// argument three runs all class-three cases. No external libraries.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
using ll = long long;
using Row = vector<int>;
int res(ll x,int n){int t=x%n; return t<0?t+n:t;}
int powm(ll a,ll e,int n){ll b=1; a=res(a,n); while(e){if(e&1)b=b*a%n;a=a*a%n;e/=2;}return b;}
bool prime(int n){if(n<2)return false;for(int j=2;j*j<=n;j++)if(n%j==0)return false;return true;}
void check(bool b,const char *m){if(!b)throw runtime_error(m);}
int p,q,w; vector<int> invq,sqrtq,leg,logs;
vector<int> weights; vector<Row> weight_powers;

// Encode a+b*sqrt(w) as a+q*b. Every call has q<=20000.
int add(int z,int y){return (z%q+y%q)%q+q*((z/q+y/q)%q);}
int neg(int z){return (q-z%q)%q+q*((q-z/q)%q);}
int sub(int z,int y){return add(z,neg(y));}
int mul(int z,int y){ll a=z%q,b=z/q,c=y%q,d=y/q;
    return int((a*c+(b*d%q)*w)%q+q*((a*d+b*c)%q));}
int conjf(int z){return z%q+q*((q-z/q)%q);}
int scale(int z,int i){return int((ll(z%q)*i)%q+q*((ll(z/q)*i)%q));}
int inv(int z){int norm=mul(z,conjf(z));check(norm&&norm<q,"bad inverse");return scale(conjf(z),invq[norm]);}
int fpow(int x,ll e){int b=1;while(e){if(e&1)b=mul(b,x);x=mul(x,x);e/=2;}return b;}
int froot(int z){
    int a=z%q,b=z/q;
    if(!b){if(sqrtq[a]>=0)return sqrtq[a];return q*sqrtq[ll(a)*invq[w]%q];}
    int root=sqrtq[mul(z,conjf(z))];if(root<0)return -1;
    for(int s:{root,-root}){int c=sqrtq[ll(res(a+s,q))*invq[2]%q];if(c>0){
        int x=c+q*int(ll(b)*invq[(2*c)%q]%q);check(mul(x,x)==z,"bad square root");return x;}}
    return -1;
}
struct Point{int x=-1,y=0;};
int A,B;
Point padd(Point x,Point y){
    if(x.x<0)return y;
    if(y.x<0)return x;
    int slope;
    if(x.x==y.x){if(add(x.y,y.y)==0)return {};slope=mul(add(scale(mul(x.x,x.x),3),A),inv(scale(x.y,2)));}
    else slope=mul(sub(y.y,x.y),inv(sub(y.x,x.x)));
    int u=sub(sub(mul(slope,slope),x.x),y.x);
    return {u,sub(mul(slope,sub(x.x,u)),x.y)};
}
Point pmul(Point x,ll n){Point y;while(n){if(n&1)y=padd(x,y);x=padd(x,x);n/=2;}return y;}
vector<Point> line(Point x){vector<Point> v(p);for(int i=1;i<p;i++)v[i]=padd(v[i-1],x);return v;}
int fcurve(int x){return add(mul(x,add(mul(x,x),A)),B);}
void init_q(){
    invq.assign(q,0);sqrtq.assign(q,-1);leg.assign(q,-1);leg[0]=0;
    for(int i=0;i<q;i++){int square=ll(i)*i%q;sqrtq[square]=i;if(i)leg[square]=1;}
    invq[1]=1;for(int i=2;i<q;i++)invq[i]=q-int(ll(q/i)*invq[q%i]%q);
    w=2;while(leg[w]>=0)w++;
}
void init_weights(){
    int nonres=2;while(powm(nonres,(p-1)/2,p)!=p-1)nonres++;
    for(int k=2;k<=(p-3)/2&&k<=18;k+=2){
        if(powm(3,2*k+2,p)==1)continue;
        ll cusp=0;
        for(int i=0;i<p;i++)for(int j=0;j<p;j++){
            int h=3*i/p,r=3*i%p;
            int v=3*i-p*h*(h-1)/2-h*r;
            cusp+=ll(v)*powm(i*i-nonres*j*j,k,p);
        }
        if(cusp%p==0)weights.push_back(k);
    }
    check(weights.size()>=4,"too few usable modular-unit characters");
}
void powers(){weight_powers.assign(p,Row(weights.size()));for(int n=0;n<p;n++)
    for(size_t i=0;i<weights.size();i++)weight_powers[n][i]=powm(n,weights[i],p);}
Row canonical(const Row& row){
    Row best=row,test(row.size());for(int d=2;d<=(p-1)/2;d++){
        for(size_t i=0;i<row.size();i++)test[i]=row[i]*weight_powers[d][i]%p;
        if(test<best)best=test;}return best;
}
int zeta_and_symbols(Row& H){
    int z=1;for(int t=2;z==1;t++)z=powm(t,(q-1)/p,q);
    logs.assign(q,-1);int zpow=1;for(int i=0;i<p;i++){logs[zpow]=i;zpow=ll(zpow)*z%q;}check(zpow==1,"zeta");
    H.assign(weights.size(),0);zpow=1;
    for(int b=1;b<=(p-1)/2;b++){zpow=ll(zpow)*z%q;int eta=res(2-zpow-invq[zpow],q);
        int h=logs[powm(eta,(q-1)/p,q)];check(h>=0,"circular unit log");
        for(size_t k=0;k<H.size();k++)H[k]=(H[k]+h*weight_powers[b][k])%p;}
    return z;
}
int true_trace(int a,int b){
    int ss=0;for(int x=0;x<q;x++)ss+=leg[(ll(x)*((ll(x)*x+a)%q)+b)%q];return -ss;
}
set<Row> local_rows;
int models,forms_tested;
void one_model(int a,int b,int tau){
    models++;
    int tw=q;while(leg[mul(tw,conjf(tw))]!=-1)tw++; // norm detects nonsquares
    A=scale(mul(tw,tw),a);B=scale(mul(tw,mul(tw,tw)),b);
    ll n=ll(q-1)*(q-1)+ll(tau)*tau;
    check(n%(p*p)==0,"p-primary order");
    ll m=n;while(m%p==0)m/=p;
    Point P,Q;vector<Point> lp;set<int> xp;
    ll size=ll(q)*q;
    for(ll j=0;j<size&&Q.x<0;j++){
        int x=(j*(q+1)+17)%size;int y=froot(fcurve(x));if(y<0)continue;
        Point u=pmul({x,y},m);if(u.x<0)continue;
        if(m!=n/(p*p)){
            Point v=pmul(u,p);
            while(v.x>=0){u=v;v=pmul(u,p);}
        }
        if(xp.count(u.x))continue;
        check(pmul(u,p).x<0,"not p-torsion");
        if(P.x<0){P=u;lp=line(P);for(int i=1;i<p;i++)xp.insert(lp[i].x);}
        else Q=u;
    }
    check(Q.x>=0,"failed deterministic torsion basis");
    auto lq=line(Q);vector<int> xx(p*p,-1),sym(p*p);
    unordered_map<int,int> label;
    for(int j=0;j<p;j++)for(int i=0;i<p;i++)if(i||j){
        int id=i+p*j;Point u=padd(lp[i],lq[j]);check(u.x>=0,"dependent basis");
        xx[id]=u.x;auto at=label.find(u.x);
        if(at!=label.end()){sym[id]=sym[at->second];continue;}
        label[u.x]=id;
        int x=u.x,x2=mul(x,x);
        int psi=sub(add(scale(mul(x2,x2),3),add(scale(mul(A,x2),6),scale(mul(B,x),12))),mul(A,A));
        int t=fpow(psi,(size-1)/p);check(t>0&&t<q&&logs[t]>=0,"division polynomial symbol");
        sym[id]=logs[t]*((p+1)/2)%p; // on F_q this is lambda_q
    }
    check(int(label.size())==(p*p-1)/2,"signed points");
    int frscale=mul(tw,inv(conjf(tw)));
    auto fidx=[&](int id){return label.at(mul(frscale,conjf(xx[id])));};
    int fP=fidx(1),fQ=fidx(p),fS=fidx(p+1);
    int a1=fP%p,c1=fP/p,b1=fQ%p,d1=fQ/p;
    if(xx[(a1+b1)%p+p*((c1+d1)%p)]!=xx[fS]){b1=res(-b1,p);d1=res(-d1,p);}
    check(xx[(a1+b1)%p+p*((c1+d1)%p)]==xx[fS]&&res(a1*d1-b1*c1,p)==1&&(a1+d1)%p==0,"Frobenius matrix");
    for(int h=0;h<p;h++)for(int k=1;k<p;k++){
        if(powm(h*h-4*k,(p-1)/2,p)!=p-1)continue;
        auto quad=[&](int x,int y){return res(x*x+ll(h)*x*y+ll(k)*y*y,p);};
        if(quad(a1,c1)!=p-1||quad(b1,d1)!=res(-k,p)||
           quad((a1+b1)%p,(c1+d1)%p)!=res(-1-h-k,p))continue;
        forms_tested++;vector<int> sums(p);
        for(int j=0;j<p;j++)for(int i=0;i<p;i++)
            sums[quad(i,j)]+=sym[i+p*j];
        Row r(weights.size(),0);
        for(int v=1;v<p;v++)for(size_t k0=0;k0<r.size();k0++)
            r[k0]=res(r[k0]+ll(sums[v])*weight_powers[v][k0],p);
        local_rows.insert(canonical(r));
    }
}
void scan_curve(int a,int b){int t=true_trace(a,b);if(t%p==0)one_model(a,b,t);}
void all_models(){
    local_rows.clear();models=forms_tested=0;
    // Generic quadratic twists induce the same signed shell objects. Special
    // j=0,1728 are separately exhausted by all power cosets.
    for(int j=0;j<q;j++)if(j!=0&&j!=1728%q){
        int t=ll(j)*invq[res(1728-j,q)]%q;scan_curve(3*t%q,2*t%q);}
    for(int m:{4,6}){set<int> seen;int gg=1;for(int h=1;h<=m;h++)if(m%h==0&&(q-1)%h==0)gg=h;
        for(int v=1;v<q;v++)if(seen.insert(powm(v,(q-1)/gg,q)).second){
            if(m==4)scan_curve(v,0);else scan_curve(0,v);
        }}
}
bool run(int disc,int pp){
    p=pp;weights.clear();init_weights();powers();
    set<Row> global;bool seeded=false;int used=0;
    for(q=2*p+1;q<=20000;q+=2*p){
        if(!prime(q)||q%(p*p)==1||powm(-disc,(q-1)/2,q)!=q-1)continue;
        init_q();Row H;zeta_and_symbols(H);
        if(!seeded){ // Drop initially invisible coordinates and use this fixed list hereafter.
            if(count(H.begin(),H.end(),0)>int(H.size())-4)continue;
            vector<int> keep;for(size_t k=0;k<H.size();k++)if(H[k])keep.push_back(weights[k]);
            weights=keep;powers();zeta_and_symbols(H);
        }
        all_models();
        if(!seeded){for(Row r:local_rows){
            for(size_t i=0;i<r.size();i++)r[i]=r[i]*powm(H[i],p-2,p)%p;
            global.insert(canonical(r));}seeded=true;
        }else{set<Row> next;for(const Row& g:global){Row r=g;
            for(size_t k=0;k<r.size();k++)r[k]=r[k]*H[k]%p;
            if(local_rows.count(canonical(r)))next.insert(g);}
            global.swap(next);}
        used++;cout<<"D="<<disc<<" p="<<p<<" q="<<q<<" weights="<<weights.size()
            <<" models="<<models<<" outer_forms="<<forms_tested<<" local="<<local_rows.size()
            <<" global="<<global.size()<<endl;
        if(global.empty())return true;
        if(used>=10)break;
    }
    return false;
}
int main(int argc,char**argv){
    vector<pair<int,int>> cases={{168,47},{228,71},{372,83},{532,59},{708,47},{708,83},{1012,43}};
    if(argc==2 && string(argv[1])=="three")
        cases={{139,59},{283,47},{331,47},{331,59},{379,47},{379,53},{379,59},
               {499,41},{499,59},{547,59},{547,107},{643,47},{643,59},
               {883,41},{883,47},{907,47},{907,59}};
    if(argc==3)cases={{atoi(argv[1]),atoi(argv[2])}};
    int left=0;for(auto [d,v]:cases){bool cut=run(d,v);
        cout<<"PAIR "<<d<<" "<<v<<" "<<(cut?"EXCLUDED":"UNRESOLVED")<<endl;if(!cut)left++;}
    cout<<"TOTAL cases="<<cases.size()<<" unresolved="<<left<<endl;return 0;
}
