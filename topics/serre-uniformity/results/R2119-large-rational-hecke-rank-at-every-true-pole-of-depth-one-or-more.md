# Large rational Hecke rank at every true pole, including depth one

Let $P$ be an actual non-CM rational point on $X_{\rm ns}^+(p)$ with nonintegral $j$ and $p$ sufficiently large. Put $e=(p-1)/2$. Write $W(P)$ for the rational free Hecke orbit of $(T_q-q-1)P$ for any $q\ne p$. These orbits agree after tensoring by $\mathbf Q$ by [the rational orbit calculation](R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md). All unmarked logarithms are natural.

**Theorem (proved).** Choose any set $S$ of distinct prime divisors of $e$ with
$$
               |S|\le k=\lfloor\log_2\log p\rfloor-3,
                \qquad b_S=\prod_{t\in S}t^{v_t(e)}>2 .
$$
There exists an order $d$ with $b_S\mid d\mid e$ such that **every** weight-two trivial-character level-$p^2$ principal-series system of inertia order $d$ occurs in $W(P)$. In particular
$$
              \dim_{\mathbf Q} W(P)
                \ge p\exp\left(\left(\frac1{\log 2}-o(1)\right)
                                           (\log\log p)^2\right).     \tag{1}
$$
For a set of primes $p$ of relative density one, the same implication from a nonintegral actual point holds with $d=e$, giving
$$
                          \dim_{\mathbf Q}W(P)\gg p^2/\log\log p .   \tag{2}
$$
There is no condition on the number of poles or their depths.

## 1. Selecting only some prime divisors in the Fourier test

Use any one true pole $\ell$, and the chart, nonsquare $D_0$ and reduced primitive additive root $\bar\zeta$ of §4 of [the Tate pole theorem](R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md). Write $C=\mathbf F_p^\times/\{\pm1\}$ and set
$$
               c_j=\sum_{x:\ x^2-D_0\in j\{\pm1\}}\bar\zeta^x
                                     \qquad(j\in C).
$$
All Fourier transforms below are over $\overline{\mathbf F}_\ell$; $\ell>p$ so there is no issue with the order of $C$.

For each $t\in S$ choose $u_t\in C$ of order $t$. If the Fourier transform vanished on every character whose order is divisible by $b_S$, then
$$
                        \prod_{t\in S}(T_{u_t}-1)c=0,                \tag{3}
$$
where $T_u$ now denotes translation on $C$. Indeed every other character is trivial on the order-$t$ subgroup for some selected $t$, and the displayed product thus kills every remaining Fourier term. This does **not** require testing all prime divisors of $e$.

Expanding (3) involves $2^{|S|}$ distinct elements of $C$ with coefficients $\pm1$, since the chosen orders are relatively prime. The corresponding lifts to $\mathbf F_p^\times$ form a set of size $L=2^{1+|S|}\le(\log p)/4$. For all sufficiently large $p$,
$$
                          p/2^L>L(\sqrt p+1) .
$$
The quadratic sign count of §4 of the linked theorem thus applies to this set of lifts. Explicitly prescribe one of the linear expressions $D_0+jv$ to be a nonzero square and all others nonsquares. The product of the quadratic character indicators summed over $j$ has main term $p/2^L$, error at most $L\sqrt p$ by the Weil bound for products of distinct linear factors, and removing their zeros costs at most $L$. The chosen square condition excludes $j=0$. At the resulting index (3) is a single nonzero signed sum $\bar\zeta^x+\bar\zeta^{-x}$, since an odd-order root in odd characteristic cannot have square $-1$. This is a contradiction.

Take a character with nonzero transform and order $d$ divisible by $b_S$. Its order exceeds two and it is even. All principal systems of this order admit its inverse pair among their conjugate finite representations, as in the Tate pole theorem. Thus each packet has a unit first coefficient in some embedding at this very cusp, so each occurs on the rational orbit, even at depth one.

## 2. Counting the separate forms

For each inverse pair of order $d$ the number of forms is $\gg p$ uniformly. For detail, in the finite principal series $U$ of dimension $p+1$, the multiplicity in the holomorphic differentials is
$$
           \tfrac12(\dim U-\dim U^{I_2}-\dim U^{I_3}-\dim U^{I_p})
$$
by the triangulation calculation in §3 of [the dyadic support theorem](R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer.md). This calculation uses only real character values and absence of a trivial constituent on restriction to $\mathrm{PSL}_2$. Both hold for these principal series of order greater than two. The dimensions on the right are $(p+1)/2+O(1)$, $(p+1)/3+O(1)$ and $2$, respectively, since the character at a nontrivial semisimple element is bounded by two and that at a nonidentity unipotent is one. The normalizer fixes a line since the inducing character is even. Consequently the $\varphi(d)/2$ inverse pairs give $\gg p\varphi(d)$ distinct normalized forms in the orbit. The cyclic orbit has at least this dimension.

Take the largest $\min(k,\omega(e))$ of the prime powers $t^{v_t(e)}$ by size. When all are taken, $d=e$. Otherwise
$$
             \log b_S\ \ge\ k\frac{\log e}{\omega(e)}
                 \ \ge\ \left(\frac1{\log2}-o(1)\right)(\log\log p)^2 .
$$
The last inequality follows from $e\ge\omega(e)!$ and Stirling's formula. Use the classical bound $\varphi(d)\gg d/\log\log(3d)$, e.g. by the Mertens product bound over primes at most $\log d$ and the bounded extra loss from larger prime divisors. This proves (1).

## 3. Density of the full choice

For completeness let $X$ grow and take primes $X^{1/2}<p\le X$. Put $A=\log\log X$, $m=\lfloor A/20\rfloor$. If $\omega(e)>(5/4)A$, more than $(5/4)A-2m$ of these primes dividing $e$ are at most $X^{1/(2m)}$, since $e<X$. They yield at least
$$
                        \binom{\lfloor(5/4)A\rfloor-2m}{m}
$$
different squarefree $m$-prime divisors $u\le\sqrt X$ with $p\equiv1\bmod u$. Summing over all choices, the Brun–Titchmarsh inequality bounds the count of pairs by
$$
          \ll\frac X{\log X}\frac1{m!}
              \left(\sum_{t\le X,\ t\ {\rm prime}}\frac1{t-1}\right)^m
          \ll\frac X{\log X}\frac{(A+O(1))^m}{m!}.
$$
Here we use H. Montgomery and R. Vaughan, *The large sieve* (1973), the Brun–Titchmarsh bound, and Mertens' prime reciprocal sum. The binomial lower bound is at least $((11/10)A-O(1))^m/m!$. Thus the exceptional primes are $o(X/\log X)$. On the remaining range $(5/4)A<\lfloor\log_2\log p\rfloor-3$ for sufficiently large $X$ since $5/4<1/\log2$. This permits taking all prime divisors and proves (2).
