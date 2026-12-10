// Compare every possible pure or mixed cubic trace for discriminant -8.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using i64 = int64_t;
struct Pair { i64 x,y; };
Pair mul(Pair a, Pair b, i64 p) {
    return {(a.x*b.x-2*a.y*b.y)%p,(a.x*b.y+a.y*b.x)%p};
}
bool cubic(int x,int y,i64 p) {
    i64 n=(p*p-1)/3;
    Pair b{x,y}, z{1,0};
    while(n) {
        if(n&1) z=mul(z,b,p);
        b=mul(b,b,p);
        n/=2;
    }
    return z.y==0 && (z.x-1)%p==0;
}
struct Prime {int q,x,y;};
bool forced(Prime t,int p) {
    const i64 q=t.q,x=t.x,y=t.y;
    if(q==p || q%p==1 || q%p==p-1) return false;
    if(9*q*q<p) return true;
    for(i64 a=-2*q; a<=2*q; ++a) {
        if(a*a>4*q) continue;
        if(((a+x)*(a+x)-6*y*y)%p==0) return false;
        i64 c=a*a-3*x*x-2*y*y;
        if(p%4==3 && (c*c-24*x*x*y*y)%p==0) return false;
    }
    return true;
}
int main() {
    const int bound=25000000, small=4000;
    vector<bool> prime(bound+1,true);
    prime[0]=prime[1]=false;
    for(int n=2;n*n<=bound;++n)
        if(prime[n])
            for(int k=n*n;k<=bound;k+=n) prime[k]=false;
    vector<Prime> test;
    for(int x=1;x*x<=small;++x)
        for(int y=1;x*x+2*y*y<=small;++y) {
            int q=x*x+2*y*y;
            if(prime[q]) test.push_back({q,x,y});
        }
    sort(test.begin(),test.end(),[](Prime a,Prime b){return a.q<b.q;});
    assert(!test.empty() && test[0].q==3);
    int count=0,mixed=0,worst=0,left=0;
    for(int p=38;p<=bound;++p) {
        if(!prime[p] || p%3!=2 || (p%8!=5 && p%8!=7)) continue;
        ++count;
        if(p%4==3) ++mixed;
        bool found=false;
        for(auto t:test) {
            if(!cubic(t.x,t.y,p) && forced(t,p)) {
                worst=max(worst,t.q);
                found=true;
                break;
            }
        }
        if(!found) { cout<<"UNRESOLVED "<<p<<'\n'; ++left; }
    }
    cout<<"TOTAL bound="<<bound<<" tested="<<count<<" mixed_allowed="<<mixed
        <<" max_witness="<<worst<<" remaining="<<left<<'\n';
    return 0;
}
