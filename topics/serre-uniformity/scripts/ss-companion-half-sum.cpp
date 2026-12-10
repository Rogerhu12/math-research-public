// Search for a counterexample to uniform nonvanishing of the companion.
// For p=3n+2 the test is sum_{i=0}^n C(n+i,i)^3 modulo p.
// No output is retained except the first witness, or the tested range.
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using u64 = std::uint64_t;
int main(int argc, char **argv) {
    if (argc != 2) return 2;
    const int top = std::atoi(argv[1]);
    if (top < 41 || top > 1000000) return 2;
    std::vector<bool> prime(top+1,true);
    for (int f=2; f*f<=top; ++f) if (prime[f])
        for (int j=f*f; j<=top; j+=f) prime[j]=false;
    int count = 0;
    for (int p=41; p<=top; p+=6) if (prime[p]) {
        ++count;
        const int n=(p-2)/3;
        const auto cube=[p](u64 x){ return x*x*x % p; };
        // w=product_{i=1}^j(n+i)^3; s=(j!)^3 times the partial sum.
        u64 w=1, s=1;
        for (int j=1; j<=n; ++j) {
            w=w*cube(n+j)%p;
            s=(s*cube(j)+w)%p;
        }
        if (!s) {
            std::cout << "witness p=" << p << " n=" << n
                      << " scaled_residue=" << s << " tested=" << count << '\n';
            return 0;
        }
    }
    std::cout << "no witness up to " << top << " tested=" << count << '\n';
}
