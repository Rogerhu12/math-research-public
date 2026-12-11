# R2100 — The exact local denominator exponent and the zero convergence radius at each visible exterior prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-local-denominator-exponent-and-the-zero-convergence-radius-at-each-visible-exterior-prime.md)。以下保留全部证明正文。

# The exact local denominator exponent and the zero convergence radius at each visible exterior prime

Use $K=\mathbf Q(\sqrt{-3})$ and $Q_n,G_n,M_n,B_n,P(X)=\sum a_n X^n$ of [the exterior denominator calculation](../notes/2026-12-11-exact-growth-of-the-exterior-denominator-cost-and-differential-transcendence-of-the-ordinary-series.md), for either sign of the exponential. For a split prime $l=\beta\bar\beta$ away from the old primes put
$$
       V_l(z)=\sum_{n\ge1}v_\beta(Q_n)q^n,\quad q=e^{2\pi iz}.
$$
Call the prime visible here if $V_l\ne0$. This does not depend on the choice over $l$, since $Q_n$ has norm one. All sufficiently large primes of the exterior progression in the cited result are visible there. No prime on the ordinary ray is visible in this sense.

For **every fixed visible prime** $l$ we prove
$$
 \begin{aligned}
   \max_{n\le x}|v_\beta Q_n|&=x^{1/2+o(1)},\\
   \max_{n\le x}|v_\beta M_n|&=x^{3/2+o(1)},\\
   v_l\left({\rm lcm}_{0\le n\le x}{\rm den}(a_n)\right)&=x^{3/2+o(1)}.
 \end{aligned}                                                     \tag{1}
$$
The $l$-adic convergence radius is zero for both signs. On the ordinary ray the radius is at least one if $t_l=\infty$, and is $l^{-l/((l-1)l^{2+t_l})}>0$ for finite $t_l$ by [the entire denominator sequence, (2)](../notes/2026-12-11-the-entire-ordinary-denominator-sequence-and-its-analytic-factorial-blocks.md). Thus the exterior and ray phenomena are separated even at fixed individual primes.

## 1. Binary cusp factors

Let $w$ denote the integer table in [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md), extended by zero outside its support. By [the angular character calculation](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md), the weight changes sign under multiplication of **either** coordinate by the old unit which is $-1$ at five and one at two and three. This persists on interchanging and conjugating the coordinates and on taking the prescribed trace. In particular the axis terms vanish. For $j\ge1$ put
$$
               V_{l,j}(z)
            =\sum_{a,b\in\mathcal O_K}w(a,\beta^j b)
                                        q^{N(a)+l^jN(b)}.
$$
Then $V_l=\sum_{j\ge1}V_{l,j}$ coefficientwise, by counting each positive power dividing the second coordinate. Each $V_{l,j}$ is a sum of a bounded number of products
$$
                              f(z)\,g(l^j z)
$$
where $f,g$ belong to a **fixed finite list of weight-one cusp forms** and the scalars also range over a finite set. Indeed decompose the two-coordinate weight into residue classes modulo $720$, antisymmetrizing separately in both of the sign operations. The resulting binary theta differences are cuspidal. On the discriminant module of $720\mathcal O_K$ each of the sign operations extends to an isometry, by acting at five alone in the primary decomposition. It therefore commutes with the norm phase and the finite Fourier transform in the theta law. The constant term after any modular substitution is read at the zero class, fixed by the sign operation; the antisymmetric difference gives zero. The level can be taken to be a fixed principal level supported on $2,3,5$, by the theta transformation for this lattice. Since the exponents are integers the forms are invariant also under translation by one. Thus we may take their group to be $\Gamma_1(N_0)$ for one fixed $N_0$ supported on those primes.

Write $y=\Im z$. In particular
$$
        \sup_{z} y|V_{l,j}(z)|\ll l^{-j/2},\qquad
        \sup_z y\left|V_l(z)-\sum_{j\le J}V_{l,j}(z)\right|
                                          \ll l^{-J/2}.             \tag{2}
$$
This follows by boundedness of $y^{1/2}|f(z)|$ for each binary factor. The forms $V_{l,j}$ are modular and cuspidal on $\Gamma_1(N_0)\cap\Gamma_0(l^j)$. Their unnormalized Petersson norms are bounded independently of $j$ because the index is $O(l^j)$, compensating for the square of (2). Each form is supported on indices $1\bmod720$, since its norm before substitution is $N(a)+N(\beta^j b)$.

## 2. A level-uniform coefficient bound

We claim
$$
                 |[q^n]V_{l,j}|\ll \tau(n)\sqrt n                  \tag{3}
$$
with a constant independent of $j$. We detail the level issue. On the above group $\Gamma$, for any form $f$ of weight two write $c_n(f)=[q^n]f$. The strip $0\le\Re z<1,\ \Im z>1/l^j$ injects into the quotient modulo translations, up to null boundaries. A matrix with nonzero lower-left entry has that entry of absolute value at least $l^j$, so it sends a point in the strip below that height. Integrating one period and using the unnormalized Petersson norm therefore gives
$$
         \|f\|^2\ge\sum_{i\ge1}\frac{e^{-4\pi i/l^j}}{4\pi i}
                                              |c_i(f)|^2,           \tag{4}
$$
where the index $i$ in the exponent and denominator is a positive integer. In particular for $0\le u\le j$ and an orthonormal basis $f_\alpha$, the squared dual norm $\sum_\alpha|c_{l^u}(f_\alpha)|^2$ is $O(l^u)$.

Decompose orthogonally by the old character modulo $N_0$ and the full eigensystems away from $N_0 l$, keeping all degeneracies. The classical newform theorem and strong multiplicity one identify each such summand with degeneracies of one primitive eigenform. For $(m,N_0 l)=1$, every vector of that summand has
$$
          c_{l^v m}(f)=a_m^{\rm new} c_{l^v}(f),\qquad
                         |a_m^{\rm new}|\le\tau(m)\sqrt m
$$
by the good Hecke relations and Deligne's bound. For $v>j$ there is additionally a recurrence on the same summand,
$$
        c_{l^v}=a_l^{\rm new} c_{l^{v-1}}-b_l^{\rm new}c_{l^{v-2}},
$$
where $b_l^{\rm new}=l\chi(l)$ in the unramified case and zero otherwise. This holds for every degeneracy since its $l$-power dilation has exponent at most $j$. The roots have absolute values at most $\sqrt l$, also in the ramified case by the local newform formula. Thus $|c_{l^v}(f)|$ is bounded by
$$
     (v-j+1)l^{(v-j)/2}
                 \left(|c_{l^j}(f)|+\sqrt l\,|c_{l^{j-1}}(f)|\right).
$$
For example expand by the complete homogeneous symmetric polynomials in the two roots; no division by a root difference is required. Summing the squares over an adapted orthonormal basis and using (4) gives
$$
              \sum_\alpha|c_{l^v}(f_\alpha)|^2\ll(v+1)^2 l^v .
$$
Now use the good coefficient bound and the uniform norm of $V_{l,j}$. Indices divisible by $2,3,5$ already have zero coefficient, so this proves (3) for all $n$. Only $O(1+\log n)$ terms can contribute at $n$, proving
$$
                      |v_\beta Q_n|\le n^{1/2+o(1)}.               \tag{5}
$$

## 3. A lower bound retaining typical indices

Fix a visible $l$. By (2) and nonvanishing, $y|V_l(z)|$ is bounded below by a positive constant on a small closed disk in the upper half-plane with nonempty interior. Fix $J$ large enough that the partial sum through $J$ differs in the norm of (2) by less than one third of that lower bound. The absolute value times $y$ of the partial sum is invariant under a fixed congruence subgroup, so the original lower bound, with a reduced constant, holds for $V_l$ on the translates of the disk by that subgroup.

For clarity one can derive the required area bound directly. Take a fixed principal subgroup $\Gamma(N)$ inside it with $N\ge3$. Shrink the disk to $B$ so its translates under ${\rm SL}_2(\mathbf Z)$ are disjoint apart from the central sign, choosing its center away from elliptic fixed points. For large $Y$ take coprime pairs
$$
             \sqrt Y\le c,d\le2\sqrt Y,\qquad
                     (c,d)\equiv(0,1)\bmod N .
$$
There are $\gg_N Y$ such pairs by elementary Möbius inversion: the main factor is $N^{-2}\prod_{s\nmid N}(1-s^{-2})$, with $s$ prime, and the error is $O_N(\sqrt Y\log Y)$. Each is the bottom row of a matrix of $\Gamma(N)$, by adjusting a Bezout top row by a multiple of the bottom row. On its image of $B$ the height is between $c_1/Y$ and $c_2/Y$ for positive fixed constants, by the height formula $y/|cz+d|^2$. Distinct images are disjoint even after projecting into one real period, since horizontal translations preserve bottom rows. Each image has the fixed hyperbolic area of $B$. Thus the integral of $|V_l|^2\,dx\,dy$ over that height interval and a period is $\gg Y$, by integrating $y^2|V_l|^2$ against hyperbolic area. Parseval yields
$$
              \sum_{n\ge1}|v_\beta Q_n|^2
                                e^{-4\pi c_1 n/Y}\gg Y^2.         \tag{6}
$$
On the other hand (2) gives $\sum_{n\le Y}|v_\beta Q_n|^2\ll Y^2$ by integration over a period at height $1/Y$. This last bound shows that the exponentially weighted tail beyond $C_1Y$ in (6) can be made smaller than half of its lower bound by a fixed large $C_1$. Taking $Y=x/C_1$ proves $\sum_{n\le x}|v_\beta Q_n|^2\gg x^2$.

The exceptional number of indices in (3) of the exterior denominator calculation can be reduced to $O(x/(\log x)^{30})$ by changing its absolute constants. For instance use $60\log\log x$ for the bound on the number of distinct factors, $(\log x)^{32}$ for the square-root divisor cutoff and $(\log x)^{34}$ for the pairwise gcd cutoff. Keep the conclusion
$$
                     e(n)\ge n\exp(-O((\log\log x)^3)).
$$
By (3) and the number of summands we have $|v_\beta Q_n|\ll \log(2x)\tau(n)\sqrt x$ for $n\le x$. On an exceptional set $E$ the sum of squares is therefore
$$
    \ll x\log^2(2x)\,|E|^{1/2}
                           \left(\sum_{n\le x}\tau(n)^4\right)^{1/2}.
$$
This is $o(x^2)$. Indeed $\tau(n)^4\le\tau_{16}(n)$, the ordered sixteen-factor divisor function, by the prime-power formula (or by encoding four divisors by the sixteen patterns of their prime layers), and its sum is $O(x\log^{15}(2x))$. We conclude that for every sufficiently large $x$ there exists an index $n\le x$ with
$$
                 |v_\beta Q_n|\gg\sqrt x,\qquad
                  n/e(n)\le\exp(O((\log\log x)^3)).                \tag{7}
$$

## 4. Inversion and the two exponential signs

Put $q_n=v_\beta Q_n,\ g_n=v_\beta G_n,\ m_n=v_\beta M_n$. The definitions and (5) give
$$
               |g_n|\le n^{1/2+o(1)},\qquad
                          |m_n|\le n^{3/2+o(1)} .
$$
For the reverse implication, Dirichlet convolution inversion gives
$$
                 2q_n=\sum_{d\mid n}\tau(n/d)\,g_d,\qquad
                e(d)g_d=\sum_{u\mid d}\mu(d/u)m_u.
$$
For $d\mid n$, $e(n)/e(d)\le n/d$, by adjoining the missing prime factors one at a time. Hence
$$
  |q_n|\le x^{o(1)}\,\frac{n}{e(n)}
                       \max_{1\le u\le x}\frac{|m_u|}{u}
                                   \qquad(1\le n\le x).
$$
Using (7), the maximum is at least $x^{1/2-o(1)}$. Its maximizing index must be $x^{1-o(1)}$ by the upper bound on $|m_u|$. This proves the middle estimate of (1). Since $v_l(B_i)=-|m_i|-v_l(2b)$ when $m_i\ne0$, and $v_l(B_i)\ge-v_l(2b)$ otherwise, the maximal negative valuations have the same size for these coefficients.

Let $b_j=\pm B_j/j$, with $v_l(0)=\infty$, and choose the first maximizing $j$ in
$$
             S_x=\max_{1\le i\le x}
                     \frac{-v_l(b_i)+1/(l-1)}{i}.
$$
The preceding estimates give $S_x=x^{1/2+o(1)}$ and $j=x^{1-o(1)}$. Each nonzero contribution to the coefficient of $X^n$ of the exponential with $n\le x$ has negative valuation at most $n S_x-1/(l-1)$, since $v_l(h!)\le(h-1)/(l-1)$ for $h\ge1$. At $n=j$ every term involving only lower indices has strict inequality by the first maximizing property, while the single $b_j$ has equality. Thus $v_l(a_j)=v_l(b_j)$ for either sign, giving both the lower and upper bounds in (1). The ratios $-v_l(a_j)/j$ are unbounded, proving the radius assertion.

The proof detects the exterior places by the actual valuations of $Q_n$. On the ordinary ray those valuations vanish identically by the two differences, and this argument does not address the nonzero logarithm in the ordinary denominator test.
