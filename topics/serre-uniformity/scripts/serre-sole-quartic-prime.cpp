// Exact split-prime tests for theta at V=p. C++17; no parameters.
#include <cstdint>
#include <iostream>
#include <vector>

using U = std::uint64_t;
bool prime(U n) {
    if(n<2) return false;
    for(U i=2; i*i<=n; ++i) if(n%i==0) return false;
    return true;
}

struct Probe {
    U q;
    std::vector<unsigned char> squares;
    std::vector<U> bs;
    explicit Probe(U l): q(l),squares(q) {
        for(U j=0;j<q;++j) squares[j*j%q]=1;
        for(U b=1;3*b*b<=4*q;++b)
            for(U A=0;A*A<=4*q;++A)
                if(A*A+3*b*b==4*q) bs.push_back(b);
    }
    bool excludes(U e,U p) const {
        if(squares[(e*p)%q]) return false;
        if(4*q<p) return true;
        if(q%p==1 || q%p==p-1 || q==p) return false;
        for(U b:bs)
            for(U a=0;a*a<=4*q;++a)
                if((a*a)%p==(3*b*b)%p) return false;
        return true;
    }
};

int main() {
    std::vector<Probe> tests;
    for(U q=7;q<=2000;q+=6) if(prime(q)) {
        tests.emplace_back(q);
        if(tests.back().bs.empty()) return 1;
    }
    for(U e:{2,3}) {
        U n=0,witness=0,comp=0,left=0,big=0;
        for(U p=47;p<=1000000000;p+=12) {
            ++n;
            bool found=false;
            for(const auto &t:tests) if(t.excludes(e,p)) {
                if(t.q>big) big=t.q;
                ++witness; found=true; break;
            }
            if(!found) {
                if(prime(p)) {++left;std::cout<<"UNRESOLVED "<<e<<" "<<p<<"\n";}
                else ++comp;
            }
        }
        std::cout<<"TOTAL e="<<e<<" candidates="<<n<<" witnessed="<<witness
                 <<" composite="<<comp<<" largest="<<big<<" remaining="<<left<<"\n";
        if(witness+comp+left!=n) return 1;
    }
}
