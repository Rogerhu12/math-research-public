# A split trace-zero bound beyond every fixed power of the attained level

Let $N$ be the product of any group of attained exceptional levels at distinct primes $p>37$ of a non-CM elliptic curve over $\mathbf Q$, all with the same actual quadratic rotation field $K$. Put $D=|\operatorname{disc}K|$.

**Theorem (proved).** Fix $0<a<b$ and $0<\epsilon<2a$. Let $X,N\to\infty$ with
$$
    \log\log N=o(\log X),\qquad
    \log D\le (2a-\epsilon)\frac{\log X\log N}{\log\log N}.         \tag{1}
$$
Among primes $X^a<q<X^b$ split in $K$, those admitting a degree-one good model of trace zero have reciprocal sum $\ll_{a,b,\epsilon}(\log N)^{-\delta}$ for some $\delta=\delta(a,\epsilon)>0$. The estimate holds eventually along every such sequence.

In particular for a single attained prime $p$ with
$$
                 \log D=o((\log p)^2/\log\log p)
$$
the primes $p^a<q<p^b$, $0<a<b<2$, of potentially supersingular reduction agree with the inert primes of $K$ up to a set of reciprocal mass $o(1)$. No upper bound on the height of the curve is needed. This strengthens the polynomial range of [the angular sparsity theorem](R2119-a-growing-cartan-angle-excludes-positive-reciprocal-mass-of-split-trace-zero-primes.md) by taking a growing number of factors.

## 1. Choice of amplification length

Let $\nu$ be the joint finite angular character with abelian image $H$ used in [the even-conductor theorem, §1](R2119-an-eight-root-e-conductor-gap-for-any-two-large-actual-fields.md). Its values are defined on ideals of $K$ prime to $N$, every complex character of the image has conductor dividing $N\mathcal O_K$, and
$$
                              |H|\ge N^{1-o(1)} .
$$
For every prime in the exceptional set choose a prime ideal of norm $q$ with $\nu=1$, possible by the trace-zero condition. All $p\mid N$ are inert so the ideals are automatically prime to $N$. Write $S$ for the sum of $1/q$ over the exceptional set.

Take
$$
       c=1-\frac{\epsilon}{4a},\qquad
       k=\left\lfloor\frac{c\log N}{\log\log N}\right\rfloor .
$$
Ordered products of $k$ of these ideals, **allowing repetitions**, have norm in $[X^{ak},X^{bk}]$ and lie in the kernel. The multiplicity of each product is at most $k!$ by unique factorization, so their total reciprocal mass without multiplicities is at least $S^k/k!$.

## 2. Uniform upper count for the growing product

Project onto the kernel by averaging all complex characters of $H$. Majorize the range by nonnegative fixed smooth dyadic cutoffs of bounded overlap. The principal contribution is
$$
                \ll (1+k\log X)^2/|H|                              \tag{2}
$$
by the divisor bound for ideal counts. To use (2) even when $X$ is very large compared with $N$, one can either sieve as in the angular sparsity theorem or count prime products in a shorter variable. We give the sieve argument.

Apply the nonnegative upper weight of that theorem with $z=X^{\min(a/2,1/100)}$ to ideal norms. It is one on the products and has divisor expansion with squarefree $d\le X^{C_a}$ and coefficients of modulus at most one. For the principal upper bound take
$$
                          \sigma=1+1/(k\log X).
$$
The ratio of $n^{-1}$ to $n^{-\sigma}$ on the enlarged product interval is bounded only in terms of $b$.
 With this $\sigma$, the same blockwise inclusion-exclusion estimate gives the improved principal upper bound
$$
       \ll_{a,b}\frac{\zeta(\sigma)^2}{|H|}
                   \prod_{l\le z}(1-l^{-\sigma})^2
             \ll_{a,b} \frac{k^2}{|H|} .                            \tag{3}
$$
Indeed the local probabilities only decrease from their values at $\sigma=1$, the relative block truncation errors are bounded by the same summable sequence, and the logarithm of the product differs from that at one by $O_a(1/k)$.

For each nonprincipal character the central-line convexity bound is
$$
         \ll_\xi (D N^2)^{1/4+\xi}(2+|\Im s|)^{C_\xi}
$$
for fixed $\xi>0$, including deletion over $N$ by allowing half the exponent loss for the deleted inverse factors. Each divisor condition $d\mid n$ introduces the product of the multipliers $1-L_l(s)^{-1}$ at $l\mid d$, where $L_l=1$ at deleted primes so the multiplier there vanishes. As in the angular sparsity theorem these products cost $\le 3^{\omega(d)}d^{-1/2}$. Thus the contribution to the reciprocal sum on a smooth block of scale $Y$ is
$$
                   \ll_\xi Y^{-1/2} (D N^2)^{1/4+\xi} X^{C'_a}.
$$
The sum over blocks is geometric starting at $Y\asymp X^{ak}$. Averaging the nonprincipal terms therefore costs
$$
                  \ll_\xi X^{-ak/2+C'_a} (D N^2)^{1/4+\xi}
                              \ll N^{-2}.                          \tag{4}
$$
For the last step,
$$
              ac/2=a/2-\epsilon/8>(2a-\epsilon)/4 .
$$
Choose $\xi$ small enough to preserve this strict gap after replacing $1/4$ by $1/4+\xi$. Then the saving in the logarithm is a positive multiple of $(\log X)(\log N)/\log\log N$, which dominates both $\log N$ and $\log X$ by (1) and the growth of $N$.

Combining (3) and (4) gives
$$
                S^k\le k!\,N^{-1+o(1)} .
$$
Since $\log(k!)\le k\log k\le(c+o(1))\log N$, this proves the claim with any fixed $0<\delta<(1-c)/c$.

For the last assertion take $X=N=p$. At an inert prime below $p^b$ away from poles the Frobenius of a degree-one good model has trace divisible by $p$, hence zero for large $p$. At the coefficient prime itself use potential supersingularity. The reverse implication away from ramification holds outside the exceptional set just bounded, since for $q>3$ supersingular reduction over the prime field has trace zero. Ramified primes cost $O(p^{-a}\log D)$ and true poles satisfy $q\equiv\pm1\bmod p$, so their reciprocal mass here is $O((1+\log p)/p)$. This gives the asserted agreement.
