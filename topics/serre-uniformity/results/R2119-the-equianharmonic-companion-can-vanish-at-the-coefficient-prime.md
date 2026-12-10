# The equianharmonic companion can vanish at the coefficient prime

**Proved by finite exact arithmetic.** The conjectural universal nonvanishing of the half sum in [the original positive-contact obstruction](R2119-the-exact-half-binomial-obstruction-to-an-original-positive-cubic-coefficient-prime-contact.md) is false. At the prime $p=1187=3\cdot395+2$ one has
$$
                   \sum_{j=0}^{395}\binom{395+j}{j}^3=0
                                      \quad\text{in }\mathbf F_{1187}.
$$
Thus the weight-$p-1$ companion has order exactly three at the equianharmonic points of the **tame** curve $X(3)$. In particular the nonzero simultaneous jet system of [the node-degree theorem](R2119-nonvanishing-of-the-simultaneous-first-jet-scalar-on-the-true-cubic-quotient.md) does have zero first coefficient on these particular marked disks at this prime. This does not give an original non-CM point. It does not disprove eventual nonvanishing, nor does it show the absence of a different differential separating the same disk.

Here is the complete reproducible integer calculation. The [script](../scripts/ss-companion-half-sum.cpp) sieves primes, then for $p=3n+2$ works modulo $p$ with $w_0=s_0=1$ and
$$
        w_j=(n+j)^3 w_{j-1},\qquad s_j=j^3s_{j-1}+w_j
                         \quad(1\le j\le n).
$$
Induction gives $w_j=((n+j)!/n!)^3$ and $s_j=(j!)^3\sum_{i=0}^j\binom{n+i}{i}^3$. In particular $s_n=0$ tests the sum exactly since $n<p$. For the parameter below all cubed inputs are below $250000$, and after reduction products and their sums are bounded by $250000^2+250000$, so unsigned 64-bit arithmetic is exact. The sieve starts at the square of each surviving factor up to the square root of the bound. Testing the primes $5\bmod6$ starting at 41 returns $s_{395}=0$ at 1187, the 94th tested prime.

Public [GitHub Actions run 48584594200](https://github.com/Rogerhu12/math-research-public/actions/runs/48584594200), workflow [serre-ss-companion-half-sum.yml](../../../.github/workflows/serre-ss-companion-half-sum.yml), sole input 250000 (stop on first zero), standard-output SHA-256:
`bf8cb069ad988bc7a3e850c69be30a33b7d0b0da98f9ba5eeb567f17f02bf467`.
