// Necessary local tests at the split primes for x=[J b] in {2,9,18}.
// Inputs are the original j=1728(1-y^2) and the actual A_b with b=x/j.
#include <array>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

int mod(long long value, int q) {
    int r = static_cast<int>(value % q);
    return r < 0 ? r + q : r;
}

int power(int base, int exponent, int q) {
    int result = 1;
    while (exponent > 0) {
        if (exponent % 2) result = mod(1LL * result * base, q);
        base = mod(1LL * base * base, q);
        exponent /= 2;
    }
    return result;
}

bool prime(int n) {
    for (int i = 2; i*i <= n; ++i) if (n%i == 0) return false;
    return n >= 2;
}

struct GoodFiber {
    int y;
    int j;
    int source_trace_for_N_square;
};

int main() {
    const std::array<int, 3> targets = {2, 9, 18};
    const int bound = 3000;
    std::cout << "q x witnesses_N_square witnesses_N_nonsquare first_y_plus first_y_minus\n";
    for (int q = 7; q <= bound; q += 6) {
        if (!prime(q)) continue;
        std::vector<int> symbol(q, -1), cube(q), inverse(q);
        symbol[0] = 0;
        for (int a = 1; a < q; ++a) {
            symbol[mod(1LL*a*a, q)] = 1;
            cube[a] = mod(1LL*a*a*a, q);
            inverse[a] = power(a, q-2, q);
        }
        auto trace = [&](int a, int b) {
            int sum = 0;
            for (int t = 0; t < q; ++t) sum -= symbol[mod(cube[t] + 1LL*a*t + b, q)];
            return sum;
        };
        // The trace of A_b is constant on each of the three cubic classes.
        std::vector<int> cm_trace(q), seen(q);
        for (int b = 1; b < q; ++b) {
            int cubic_character = power(b, (q-1)/3, q);
            if (!seen[cubic_character]) {
                cm_trace[cubic_character] = trace(0, mod(1LL*b*b, q));
                seen[cubic_character] = 1;
            }
        }
        std::vector<GoodFiber> fibers;
        for (int y = 1; y < q; ++y) {
            int j = mod(1728LL*(1LL-1LL*y*y), q);
            if (j == 0) continue;
            int k = mod(1LL*j*inverse[mod(j-1728,q)],q);
            int twist_symbol = symbol[mod(24LL*k*inverse[y],q)];
            int source = trace(mod(-3*k,q),mod(-2*k,q)) * twist_symbol;
            fibers.push_back({y,j,source});
        }
        for (int x : targets) {
            std::array<int,2> count = {0,0}, first = {-1,-1};
            auto witness = [&](int slot, int y) {
                if (!count[slot]) first[slot] = y;
                ++count[slot];
            };
            // In the j=0 disk, y reduces to +1 or -1. The normalized
            // Frobenius can be direct only; its sextic ratio must be both
            // a local cube and a local square. This also covers dormant valuations.
            if (power(mod(1LL*x*inverse[4],q),(q-1)/3,q) == 1) {
                for (int y : {1,q-1}) {
                    witness(symbol[y] == 1 ? 0 : 1, y);
                }
            }
            // The j=1728 disk has no possible trace at a prime split in Q(sqrt(-3)).
            for (const auto& f : fibers) {
                int b = mod(1LL*x*inverse[f.j],q);
                int target_trace = cm_trace[power(b,(q-1)/3,q)];
                if (f.source_trace_for_N_square == target_trace) witness(0,f.y);
                if (-f.source_trace_for_N_square == target_trace) witness(1,f.y);
            }
            std::cout << q << ' ' << x << ' ' << count[0] << ' ' << count[1]
                      << ' ' << first[0] << ' ' << first[1] << '\n';
        }
    }
}
