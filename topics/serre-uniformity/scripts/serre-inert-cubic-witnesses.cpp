// Exact finite part of the Gaussian / Eisenstein inert-prime test.
// C++17; no inputs or external arithmetic libraries.
#include <cstdint>
#include <iostream>
#include <vector>

using u64 = std::uint64_t;
bool prime(u64 n) {
    if (n < 2) return false;
    for (u64 i=2; i*i<=n; ++i) if (n%i==0) return false;
    return true;
}
struct Test {
    u64 q;
    std::vector<unsigned char> is_cube;
    explicit Test(u64 r) : q(r), is_cube(q) {
        for (u64 x=0; x<q; ++x) is_cube[x*x*x%q]=1;
    }
};

// Simultaneous second test: every p with a nontrivial Gaussian cubic
// factor at p, allowing either additional phase at 3 or none.
struct Z {
    u64 a,b;
    bool operator==(Z w) const { return a==w.a && b==w.b; }
};
Z mul(Z x,Z y,u64 p) {
    return {(x.a*y.a+p*p-x.b*y.b)%p,(x.a*y.b+x.b*y.a)%p};
}
Z power(Z x,u64 e,u64 p) {
    x={x.a%p,x.b%p};
    Z y{1,0};
    while(e) {
        if(e&1) y=mul(y,x,p);
        x=mul(x,x,p); e>>=1;
    }
    return y;
}
struct Probe {u64 q; Z pi; u64 phase;};
bool force_trivial(const Probe &t,u64 p) {
    if(t.q%p==1 || t.q%p==p-1 || t.q==p) return false;
    if(9*t.q<p) return true;
    for(u64 x:{t.pi.a,t.pi.b}) {
        u64 yy=t.q-x*x;
        for(u64 a=0; a*a<=4*t.q; ++a) {
            if((a+x)*(a+x)%p==3*yy%p) return false;
            u64 b=a>x?a-x:x-a;
            if(b*b%p==3*yy%p) return false;
        }
    }
    return true;
}
int gaussian(u64 limit) {
    std::vector<Probe> tests;
    for(u64 q=5; q<=1200; q+=4) if(prime(q)) {
        for(u64 a=1; 2*a*a<q; ++a)
            for(u64 b=a+1; b*b<=q; ++b) if(a*a+b*b==q) {
                Z r=power({a,b},8,9);
                if(r.a%3!=1 || r.b%3!=0) return 1;
                tests.push_back({q,{a,b},r.b/3});
            }
    }
    if(tests.empty() || tests.front().q!=5 || tests.front().phase==0) return 1;
    std::vector<unsigned char> sieve(limit+1,1);
    for(u64 i=2;i*i<=limit;++i) if(sieve[i])
        for(u64 j=i*i;j<=limit;j+=i) sieve[j]=0;
    u64 n=0,left=0,largest_probe=0;
    for(u64 p=47;p<=limit;p+=12) if(sieve[p]) {
        ++n;
        const u64 exp=(p*p-1)/3;
        auto t0=tests.front();
        if(!force_trivial(t0,p)) return 1;
        Z first=power(t0.pi,exp,p);
        bool ruled=false;
        for(const auto &t:tests) {
            if(!force_trivial(t,p)) continue;
            Z here=power(t.pi,exp,p);
            if(!(power(here,t0.phase,p)==power(first,t.phase,p))) {
                if(t.q>largest_probe) largest_probe=t.q;
                ruled=true; break;
            }
        }
        if(!ruled) {++left;std::cout<<"GAUSSIAN_REMAINS "<<p<<"\n";}
    }
    std::cout<<"TOTAL gaussian="<<n<<" max_probe="<<largest_probe
             <<" remaining="<<left<<"\n";
    return 0;
}

int main() {
    constexpr u64 limit=25000000;
    std::vector<Test> tests;
    // Includes q=7; q=3 mod 4 is inert in the Gaussian field.
    for (u64 q=7; q<=1200; q+=12) if (prime(q)) tests.emplace_back(q);
    std::vector<u64> first(tests.size());
    u64 count=0, supplied=0, composite=0, missed=0;
    for (u64 p=71; p<=limit; p+=36) {
        ++count;
        bool seen=false;
        for (std::size_t j=0; j<tests.size(); ++j) {
            const Test& t=tests[j];
            if (4*t.q<p*p && !t.is_cube[p%t.q]) {
                ++first[j]; ++supplied; seen=true;
                break;
            }
        }
        if (!seen) {
            if (prime(p)) { std::cout<<"UNRESOLVED "<<p<<"\n"; ++missed; }
            else ++composite;
        }
    }
    for (std::size_t j=0; j<tests.size(); ++j)
        if (first[j]) std::cout<<"FIRST "<<tests[j].q<<" "<<first[j]<<"\n";
    std::cout<<"TOTAL bound="<<limit<<" candidates="<<count
             <<" witnessed="<<supplied<<" residual_composite="<<composite
             <<" unresolved="<<missed<<"\n";
    return missed==0 && count==supplied+composite ? gaussian(limit) : 1;
}
