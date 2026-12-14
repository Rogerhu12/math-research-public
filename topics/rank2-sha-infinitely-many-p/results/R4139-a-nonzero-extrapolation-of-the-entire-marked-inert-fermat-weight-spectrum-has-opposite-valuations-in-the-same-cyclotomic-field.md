# R4139 — A nonzero extrapolation of the entire marked inert Fermat weight spectrum has opposite valuations in the same cyclotomic field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-nonzero-extrapolation-of-the-entire-marked-inert-fermat-weight-spectrum-has-opposite-valuations-in-the-same-cyclotomic-field.md)。以下保留全部证明正文。

# A nonzero extrapolation of the entire marked inert Fermat weight spectrum has opposite valuations in the same cyclotomic field

Fix $q=19$ or $37$ and its original cubic character $\nu$ of the Eisenstein field $K$, with $\eta=\bar\nu$ the rank-zero companion. Write $D$ for the conductor-$27$ Fermat character and $d=D/\sqrt{N}$ for its unitary normalization. We work at sufficiently large $p\equiv5\bmod12$, put $e=p+1$, $n=p-1$, $h=n/2$, and retain the embedding of the [negative Rubin weights](../notes/2026-12-14-every-negative-rubin-weight-on-one-inert-cm-orbit-and-the-first-wrapped-carry-in-its-genuine-high-toric-derivatives.md). The rational quaternion algebra is $B=K+KJ$, $J^2=-1$, ramified at $3,\infty$. Its fixed complex splitting sends $a+bJ$ to the matrix with rows $(a,b),(-\bar b,\bar a)$.

There is one polynomial $A_\nu(x)$ of degree at most $p-1$ made from the actual quaternionic periods of the single weight-$p+1$ form $\theta(D^p)$. A passive polynomial $A_0(x)$ uses the same eigentensor. In the specified embedding both have integral $x^j$ coefficient divisible by $p^j$. At $x=1,\ldots,p$ their quotients read the matched nontrivial finite characters against all infinity weight lines of this representation. In particular
$$
 v_p(A_0(0))=0,\qquad v_p(A_\nu(0))\ge (p-1)/2 .
$$
On $\gg X/(\log X\log\log X)$ primes $p\in[X,2X]$ within the stated class, there is another embedding fixing $K(i)$ at which $v_p(A_\nu(0))=1$. Thus the extrapolation outside the physical range is genuinely nonzero for both curves on the same set of primes. When the original central Rubin order is at least four one also has
$$
 v_p(A_\nu'(0))\ \ge\
              \left\lceil\frac{(p-1)/2+2}{2}\right\rceil .             \tag{1}
$$
We do not require nonvanishing of this derivative. We bound the full finite denominators below and keep the size of the primitive high eigenvector in the archimedean estimate.

## The same representation for all $p$ nontrivial labels

Let $\theta$ be the Teichmüller lift of $t/\bar t$ at $p$, and $\epsilon$ the old factor $D((\lambda))=\epsilon(\lambda)\lambda$. Put $c=\epsilon^2\theta$ in the ideal-generator convention. It is well defined on generators, $c^e=1$, and the marked $k$-th unitary character in the negative-weight formula is $\bar d^{2k-1}\alpha c^k$. Take
$$
 \pi={\rm AI}(d^p),\qquad \Lambda_{\alpha,k}=d^{e-2k}c^k\alpha,
       \quad 1\le k\le p,\quad \alpha=\nu,\eta,0 ,
$$
where $0$ denotes the trivial old character. The base-change factors are
$$
 \bar d^{2k-1}\alpha c^k,\qquad
 \bar d^{2(e-k)-1}\bar\alpha c^{\,e-k},                              \tag{2}
$$
after conjugating the ideals in the second. For $\alpha=\nu$ the second is precisely the companion at $e-k$. Both passive factors have rank-zero old constant. The complex test line ranges over the weights $k-e/2=-h,\ldots,h$ in $\mathcal W=\det^{-h}\operatorname{Sym}^{n}$.

Use the rational spherical vectors outside $3$ and the same old line there. Indeed $d^p/\bar d=d^e$ is unramified at the finite places and equals $(-1)^{e/2}$ on a generator $\sqrt{-3}$ of the ramified ideal. At $3$ this is the norm pullback of the unramified character of this value at $3$. The local old toric character is unramified as its finite unit factors $\epsilon^{e-2k}\epsilon^{2k}$ cancel. On $\sqrt{-3}$ its value is $(-1)^{e/2-k}(-1)^k=(-1)^{e/2}$. The cubic marks at $3$ are trivial. These statements still hold if $\theta$ is raised to any unit $a\bmod e$ fixing the cubic roots of unity, since $a$ is odd. At $q$ take the original outgoing neighbor for $\nu$ and the passive vertex for $0$. At $p$ both rows take the same neighbor for all $k$; $\theta^k$ has conductor exactly $p$.

Take the unweighted class sums with these vectors, denoted $P_\alpha(k)$. One can equivalently sum over the full unit quotients at $p$ and $q$, as long as the same fixed old fiber multiplicities are used throughout. [Cai, Shu and Tian, Theorem 1.8 and Definition 1.7](https://arxiv.org/abs/1408.1733), applied as in the [extreme-weight calculation](../notes/2026-12-14-a-single-extreme-toric-period-gives-the-rational-square-class-of-each-fermat-central-value-and-the-marked-inert-first-digit.md), compares $|P_\nu(k)/P_0(k)|^2$ with the ratios of the two primitive factors (2). At each $k$ the infinity vector, its squared norm, the study conductor and the translated spherical norm are identical in the two rows. The remaining conductor and integral unit indices have only fixed $3,q$ factors: both conductors already contain $p$, so only $\{\pm1\}$ survive in either order. The deleted factor at $3$ agrees. The passive Euler factors at $q$ are included in the primitive comparison. The same cancellation compares conjugate labels at **fixed** $k$: the infinity character then stays fixed, both finite study characters have conductor $p$, and all old local types are the same.

At any old unramified generator $\lambda$ the reciprocal Euler root in (2), reduced at the physical place with $\theta$ replaced by $\theta^a$, is the marked root $\epsilon(\lambda)\alpha((\lambda))/\bar\lambda$ times the norm-one element $(\lambda/\bar\lambda)^{(a-1)k}$. Its residue norm is $(N\lambda)^{-1}$, so all restored old Euler factors are units uniformly in $a,k$. At the marked labels these factors are bounded analytic units in the weight $k$: the Teichmüller part of $\lambda/\bar\lambda$ cancels its physical character, leaving a power of a principal unit times a fixed old root. The two-negative-weight and passive comparisons therefore have the form
$$
 |P_\nu(k)/P_0(k)|^2=
 U_p(k)\,\mathcal R_{\nu/0}(\rho^{-k})
              \mathcal R_{\eta/0}(\rho^{\,k-e}).                     \tag{3}
$$
Here the equally normalized measures compare with the trivial old frame, and $U_p$ includes the fixed unit of the toric normalization and the old Euler units if one uses the common imprimitive measures. The trivial and companion rows are units as measures, by their fixed nonzero old constants and the same [Rubin comparison](../notes/2026-12-14-the-rubin-measure-on-the-entire-supersingular-deformation-disc-and-the-vanishing-first-cm-neighbor-trace-for-the-two-fermat-cubics.md). Formula (3) is an equality in the chosen algebraic comparison; equivalently cancel the common period separately in the two equal-weight factors. No Petersson norm is compared across two different eigenforms.

## The marked integral polynomial and its backtracking coefficient

Fix $i^2=-1$ in $\mathbf Q_p$. Take the two idempotents $(1\pm J/i)/2$ in $B_p$ and choose $H$ to have eigenvalues $p,1$ on these two lines. Relabel the lines so that its surviving linear form in the fixed $K$-splitting is $L=aX+bY$ with $a=1$, $b=\pm i$; the other is $M=X-bY$. These are a unimodular change of frame at $p$. The element $H$ represents a genuine first neighbor. The inert torus acts transitively on the $e$ neighbors. For representatives of its projective unit quotient $T$ use multiplicative Teichmüller lifts $t$; the central lift is immaterial. Write $F$ for the classical definite eigenform and $F_{\rm int}(g)=\mathcal W(g_p)^{-1}F(g)$ for its local coefficient model. Normalize $F$ primitively on the fixed finite old class representatives, with a lattice in the rational coefficient representation (equivalently use its fixed splitting over $K$). Finite old denominators in changing lattices are fixed prime powers to exponent $O(p)$, and are units at the study prime.

Let $g_{u,t}$ have components $tH$ at $p$ and $uH_q$ at the old active edge, summing the original cubic mark in $u$; at the passive vertex omit this second sum. Write its old weight as $\alpha_f(u)$ in the adelic convention. Define the integral vector
$$
 W_\alpha=\sum_{u,t}\alpha_f(u)\,\theta(t)^{-e/2}F_{\rm int}(g_{u,t}).
$$
The coefficient functional at infinity, on $\mathcal W(t)w$, multiplies the coefficient with index $j=k-1$ by $\theta(t)^{\,k-e/2}$ (interchange $X,Y$ together with the chosen CM orientation if necessary). The finite adelic character on this local unit is $\theta(t)^{-k}$. Thus the actual period, times $p^h$, is the coefficient with index $j$ of $p^h\mathcal W(H)W_\alpha$. This cancellation only takes place in the specified embedding.

Write $W_\alpha=\sum_{d=0}^n w_{\alpha,d}L^{n-d}M^d$, with the ordering such that $p^h\mathcal W(H)$ multiplies the $d$-th term by $p^d$. Divide the $X^jY^{n-j}$ coefficient of the result by $\binom n j a^j b^{n-j}$. The resulting values at $k=1,\ldots,p$ extend to one polynomial
$$
 A_\alpha(k)=\sum_{d=0}^n p^d w_{\alpha,d} C_d(k-1), \qquad
                  C_d\in\mathcal O_p[x],\quad \deg C_d\le d.         \tag{4}
$$
Indeed extinguish the factors $a,b$ by a diagonal change and write $M$ as $cL+c'X$. The contribution of $L^{n-l}X^l$ after division is $(j)_l/(n)_l$, using falling factorials, times a fixed diagonal unit. Expanding $M^d$ proves the claim, since $(p-1)_l$ is a unit for every $l\le p-1$. This retains all the elementary divisors $1,p,\ldots,p^n$. Only the matched angular diagonal has been assembled.

We record why the passive leading coefficient is a unit. Twist the local-coefficient form by the global quadratic norm character $\chi_{p^*}\circ{\rm nrd}$. On the compact group the residual representation is then the ordinary Steinberg polynomial model $\operatorname{Sym}^{p-1}$ since the extra $\det^{-h}$ is the Legendre determinant. At good primes the rational weight-two-normalized eigenvalues of $\theta(D^p)$ are $s^{-h}a_s(\theta(D^p))$; the same twist restores those of $F_1=\theta(D)$ modulo $p$. At $3$ the local twisting value $(3/p)=(-1)^{e/2}$ also restores its old line. Evaluation on $\mathbf P^1(\mathbf F_p)$ identifies this residual coefficient representation with the sum-zero part of Iwahori-level scalar forms. The reduction of the normalized good-prime operator at $p$ in the polynomial model, with classical integral weight restored, is $U_p$ after evaluation at $(0,1)$: in the usual upper-triangular double cosets one term has a factor $p^n$ and the other $p$ terms are the forward neighbors. Its eigenvalue is zero. Equivalently the old system is isolated by the degeneracy argument of the [integral winding comparison](../notes/2026-12-14-the-two-undecided-digits-of-the-original-inert-fermat-winding-from-four-applications-of-one-integral-hecke-correspondence.md). Here scalar definite forms lift from the residue field by averaging over old stabilizers of bounded order; the $p$-new weight-two summand has $U_p^2=1$. A fixed good projector and $1-U_p^2$ therefore give the two old copies of $F_1$ integrally, since their trace matrix is $(p+1)I$. The trace-zero part is the second degeneracy. Nonzero primitive reduction identifies the symbol up to one nonzero scalar with that degeneracy of $F_1$.

For precision about the twist at $p$, the twist of the **integral coefficient model** has trivial quadratic determinant on compact elements after reduction. In the Hecke calculation at determinant $p$ the remaining scalar is common to all the terms; the two terms of the degeneration are computed with the integral $\operatorname{Sym}^n$ action. Changing this scalar does not change the equation $U_pF=0$.

In coordinates in which $H=\operatorname{diag}(p,1)$ the surviving coefficient evaluates the scalar Iwahori vector at $(0,1)$. Its second degeneracy goes along $H'=\operatorname{diag}(1,p)$: the stabilizer of $(0,1)$ on row directions is the upper Iwahori. Thus $HH'=pI$ is the actual return edge. The factor from the above global norm twist at $t$ is $\chi_{p^*}(Nt)=\theta(t)^{e/2}$. It cancels the remaining quadratic weight in $W_\alpha$. Consequently the leading surviving coefficient is a common nonzero scalar and an old unit times $e$ times the weight-two old CM period. For $\alpha=0$ this period is a fixed unit at large primes by $L(D,1)\ne0$. For $\alpha=\nu$ its vanishing follows from its primitive factors $L(D\nu,1)L(D\bar\nu,1)$. It follows that $A_0(k)$ is a unit for every integral $k$ and $A_\nu(k)\equiv0\bmod p$ there. At an embedding $\sigma$ fixing $K(i)$ and raising $\mu_e$ to its $a'$-th power the surviving term for a physical integer $1\le k\le p$ has the additional $t$-character $\theta^{(1-a')k}$. Its old factor is still zero for $\nu$, regardless of this character:
$$
               A_\nu(k)^\sigma\equiv0\bmod p\quad(1\le k\le p).     \tag{5}
$$
This last congruence is for grid values; it does not transport the higher coefficient divisibilities in (4) to other places.

## Precision at zero, including the conditional derivative

Let $\iota$ be arithmetic Frobenius on the unramified quadratic local field. The raw period sum belongs to $K(\mu_e)$, on which the chosen $p$-Frobenius acts as complex conjugation. The extra $i$ in the normalization of (4) is fixed by $\iota$ at the chosen place. This makes no change in the ratio of the two normalized rows since their monomial normalizations are identical. Thus (3) gives $p$ exact zeros, at $k=1,\ldots,p$, of
$$
 A_\nu(x)\iota(A_\nu)(x)-
 A_0(x)\iota(A_0)(x)\,
 U_p(x)\mathcal R_{\nu/0}(\rho^{-x})\mathcal R_{\eta/0}(\rho^{x-e}).
                                                                        \tag{6}
$$
In (6) the involution acts on coefficients and $x$ is fixed. Every degree-$j$ coefficient of this expression has valuation at least $j-v_p(j!)$. For a bounded Iwasawa series evaluated at $\exp(\lambda x)-1$, $v_p(\lambda)\ge1$, this follows by expanding the $m$-th power into the finite differences of $\exp(b\lambda x)$: only $m\le j$ contributes to degree $j$. Translation by $e$ is an integral change of Iwasawa coordinate. Products preserve this bound by the binomial coefficients. The marked old Euler units and their inverses obey the same estimate by power-series expansion around their unit constant. For the polynomial parts (4) gives the stronger bound $j$.

Every coefficient of degree $j\ge p$ is consequently in $p^{p-1}\mathcal O_p$. Truncate (6) below degree $p$ and evaluate again at the $p$ nodes. Their Vandermonde has unit determinant, so *every* coefficient of (6) belongs to $p^{p-1}\mathcal O_p$. At zero the true factor $\mathcal R_{\nu/0}$ has order at least two. Hence $2v_p(A_\nu(0))\ge p-1$. If its order is at least four, the second coefficient of the second term of (6) vanishes as well. Writing $A_\nu(x)=a_0+a_1x+a_2x^2+\cdots$, this gives
$$
       a_1\iota(a_1)+a_0\iota(a_2)+a_2\iota(a_0)
                           \in p^{p-1}\mathcal O_p .
$$
Use $v_p(a_0)\ge h$, $v_p(a_2)\ge2$ and invariance of valuation under local Frobenius to get (1). No sign choices for individual square roots at distinct weights occur in this argument.

## Nonvanishing at a second marking

Let $J_e$ consist of the units $a\bmod e$ with $a\equiv1\bmod3$, and put $d_e=\varphi(e)/2$. For either of the two curves let $S_q\subset J_e$ be the labels at which its two old weight-one rows $\nu,\eta$ both have the minimum absolute valuation $a/e$. The [short Euler product](../notes/2026-12-14-a-short-euler-product-lowers-the-true-first-orbit-geometric-means-and-forces-simultaneously-minimal-valuations-in-all-four-fermat-rows.md) gives
$$
 |S_q|\ \ge\ d_e/2+(1/2-o(1))\,d_e\log_4p/\log p .
$$
For clarity the dyadic exceptional proportion in its mollified estimate (4) is $O((\log X)^{-1/8+o(1)})$, by its mean absolute error and Markov. For exact nonvanishing of the marked orbit the [exceptional-set estimate](../notes/2026-12-14-only-doubly-logarithmically-many-exactly-zero-marked-first-orbit-fermat-values-on-each-logarithmic-scale.md) suffices.

Use $p\equiv5$ or $29\bmod36$ and retain those for which $m=(p+1)/6$ has no prime factor at most $(\log X)^3$. In this class $m$ is already prime to $6$. This leaves $\gg X/(\log X\log\log X)$ primes in the dyadic interval. Indeed the dimension-one lower-bound sieve for primes in these fixed progressions removes one of the $s-1$ available classes for each $5\le s\le(\log X)^3$ prime. Bombieri--Vinogradov gives a positive power level of distribution, the sieve parameter tends to infinity, and the product of the local factors is $\gg1/\log\log X$. The preceding dyadic exceptions are smaller than this lower bound. For such $p$, the map $a\mapsto2-a$ preserves the required conditions at $2,3$. The fraction lost through the primes of $m$ is $O(\sum_{s\mid m}1/s)=O(1/(\log X)^2)$, by the roughness and the elementary bound on the number of distinct divisors of prime type. The ambient class of odd $a\equiv1\bmod3$ has size $(1+O(1/(\log X)^2))d_e$. Inclusion-exclusion now gives, for each $q$, $\gg d_e\log_4p/\log p$ distinct labels with
$$
               a,\quad r=e+2-a\quad\text{both in }S_q,\qquad a>3 .
$$
Only a bounded number of end labels have been suppressed. The labels may differ between the two curves.

Choose such an $a$, and extend the power $a$ on $\mu_e$ by the identity on $K(i)$, possible since $e=6m$ with $(m,6)=1$. For the high slot $k=p$ the new projection is $l=e-a$. It has $j=p-1$ and input $r=e+2-a$. Indeed $r+j=e+l$ and $r+j<2p-1$. By (4) of the CM-neighbor derivative formula with $j=0$, the low unit at $r$ is exactly the condition that the fixed-source coefficient $D_\nu((r-1)/3)$ is a unit. The wrapped formula (5)--(7) there gives valuation $l/e+2$ for the high $\nu$-jet. At the complementary slot $e-k=1$ the low $\eta$-jet at label $a$ has valuation $a/e$. For the passive row at the **original** marking the corresponding two absolute valuations are $p/e$ and $1/e$. These statements use the same quotient isogenies and the same two transported horizontal vectors; in the comparison of high jets the order $p-1$ and the archimedean test have not changed.

Compare the two primitive products (2) in these two evaluations. The absolute valuation difference is $(l/e+2)+a/e-p/e-1/e=2$. The change-of-jet factors cancel within each equal-weight comparison, since the complex Cayley scale is common to the lines and independent of the finite character. The old constants and restored Euler factors are units as above. At fixed $k$ the monomial denominator in (4) is common up to a fixed unit. The Hermitian norm has twice the valuation of the raw sum at either marking. As $A_0(p)$ is a unit at the original marking, we conclude
$$
                         v_p(A_\nu(p)^\sigma)=1 .                     \tag{7}
$$
Lagrange interpolation of the *degree at most $p-1$ polynomial* (4) gives
$$
                 A_\nu(0)=\sum_{k=1}^{p}
                     (-1)^{k-1}\binom pk A_\nu(k).
$$
Equations (5) and (7) imply $A_\nu(0)^\sigma\equiv A_\nu(p)^\sigma\bmod p^2$. This proves its exact alternate valuation and, in particular, its nonvanishing.

## The global denominator and the remaining archimedean cost

Take the eigenform with coprime integral coordinates on the fixed finite class representatives in the rational old coefficient lattice. Equivalently in the displayed $K$-splitting one may normalize in the integral lattice of coefficient vectors with their fixed semilinear descent. At the chosen unramified inert place its reduction is primitive: simultaneous divisibility at the unique prime of $K$ above $p$ would divide all rational lattice coordinates. Fixed choices of old frames and class representatives have change-of-frame denominators supported on fixed integers to exponent $O(p)$.

For each actual vertex $g_{u,t}$ write $g_{u,t}=\gamma g_j v$ with $v$ in the right compact and $g_j$ one of these fixed representatives. The positive rational norm of $\gamma$ is $p$ times one of finitely many fixed positive rationals: the norm idele has one extra factor $p$ and possibly the fixed active factor $q$, with all remaining valuations those of $g_j$. The entries of $\gamma$ have fixed bounded denominators, as $tH$ is integral at $p$ and all old compacts and frames are fixed. The factor $p^h$ therefore clears the entire moving finite denominator of $\det(\gamma)^{-h}\operatorname{Sym}^n(\gamma)$. A fixed $D^{O(p)}$ clears the rest. The old weights and finite Fourier factors are roots of unity. In particular this argument begins with a true primitive high tensor and never makes its complex size bounded by normalization.

The common denominator of the grid values, apart from the fixed exponential, comes from the $\binom{p-1}{k-1}$. Their least common multiple divides $\operatorname{lcm}(1,\ldots,p)$: by the factorial valuation or by counting carries, each prime power dividing one of these binomials is at most $p$. Thus a single denominator $D^{O(p)}\operatorname{lcm}(1,\ldots,p)$ suffices for $A_\nu(0)$. For its derivative the Lagrange weight at $k$ is the weight at zero multiplied by $-(H_p-1/k)$, where $H_p=\sum_{j=1}^p1/j$. One more copy of the least common multiple suffices. Both common denominators are $\exp(O(p))$ and the $p$ factor may be removed, since the Lagrange nodes have pairwise unit differences at $p$ and all grid values are integral there at every embedding.

Let $\|F_p\|_\infty$ be the maximum of the unitary coefficient norms of this same primitive eigenform on the fixed class representatives and their complex embeddings. Definiteness makes the action of every $\gamma$ unitary in the symmetric-power metric. Extracting coordinates in a fixed frame costs at most $\exp(O(p))$, and the number of points is $O_q(p)$. The Lagrange weights have total absolute value at most $2^p(1+H_p)$ for the value and derivative. Consequently each house is at most
$$
                  p^{(p-1)/2}\exp(O(p))\,\|F_p\|_\infty .             \tag{8}
$$
The polynomial coefficients are in $K(i,\mu_e)$ by grid interpolation; before the displayed monomial normalization the class sums already belong to $K(\mu_e)$. The cancellation of the nonsplit torus action in (4) does not descend the global values to $K(i)$. Indeed (7) moves $A_\nu(0)$ by an automorphism fixing $K(i)$. We can recursively take $m=(p+1)/6$ pairwise coprime, since excluding any finite set of extra prime factors is automatic once the lower roughness threshold exceeds them. The ambient cyclotomic fields $\mathbf Q(\mu_{12m})$ then form a linearly disjoint family over $K(i)=\mathbf Q(\mu_{12})$ by the Chinese remainder theorem. In particular no single number field contains these extrapolations. Neither a uniform bound on their individual degrees nor a small upper bound for the primitive norm in (8) has been proved. The single marked valuation and the finite denominator estimate therefore do not imply infinitely many primes of finite usual primary.
