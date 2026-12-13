# R3184 — A Mahler measure removes the ordinary inverse's accumulating local poles and gives an exact complex natural boundary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-mahler-measure-removes-the-ordinary-inverses-accumulating-local-poles-and-gives-an-exact-complex-natural-boundary.md)。以下保留全部证明正文。

# A Mahler measure removes the ordinary inverse's accumulating local poles and gives an exact complex natural boundary

Take the true quadratic rotations, $f_j(n)=(n+1)^8((n^2+1)^j-(n^2-3)^j)^4$, $D=8j$, $c_j=(4j)^4$ and $G(\exp_E z)=\sum a_jz^j$ from the [balanced fourth-order test](../notes/2026-12-13-a-balanced-pair-of-quadratic-rotations-specializes-the-exact-ordinary-fourth-order-test-to-the-fourth-euler-primitive-of-the-original-elliptic-function.md). Put $\delta=\sqrt{-3}$. The [fixed original marking](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) gives $a_j/\delta\in\mathbf Q$, nonzero exactly for $6\mid j$. Set $e_0=0$, $e_k=2^{k^2}$ for $k>0$, and let $C_m(s)$ be the monic integer polynomial satisfying $C_m(u+u^{-1})=u^m+u^{-m}$ for $m>0$. Use $B_0=1$, $B_k=C_{e_k}$ for $k>0$. Write
$$
 P_j(s)=\sum_{k=0}^D(\Delta^k f_j)(0)B_k(s),\qquad
 A_j(s)=\sum_{k=0}^D(\Delta^k n^D)(0)B_k(s),\qquad
 H(s,z)=\sum_{j>0}\frac{a_jz^j}{P_j(s)}.                              \tag{1}
$$
Here $\Delta f(n)=f(n+1)-f(n)$. The normalized version $J$ multiplies the $j$th summand by $A_j$. Both versions in the Néron parameter $t$, with $z=\log_E(t)$, have exactly the Gauss integrality test $X^4\mid C_p(X)$ for all sufficiently large $p\equiv7\bmod12$, and automatic Gauss integrality at all sufficiently large other primes. At $s=\infty$ the normalized version specializes to $\sum a_jz^j/(4j)^4$.

There is a common pole-free neighborhood of $s=\infty$ for the coefficient ratios at **each** finite prime. In the uniformizer $u$ with $s=u+u^{-1}$, the loss of radius from $1$ at large $p$ is bounded by $p^{C/p^2}$ in multiplicative inverse-radius units. The losses can be made summably arbitrarily small by deleting a finite number of initial weights. The unnormalized function is meromorphic in $(s,z)$ on $(\mathbf C\setminus[-2,2])\times\mathbf C$. In contrast, the single rational-coefficient specialization
$$
                       F(u)=H(u+u^{-1},1)/\delta                         \tag{2}
$$
admits **no meromorphic continuation through any point of $|u|=1$**. Thus the removal of the finite-place obstruction from the balanced geometric average can occur together with an exact complex boundary. The vertical test concerns all physical Néron coefficients. The specialization (2) is used to establish the complex boundary.

## A single integral measure at every prime

Over the completed Gauss valuation ring with residue variable $\bar s$, prescribe $\int\binom nk\,d\nu_s=B_k(s)$. The Mahler expansion gives a bounded measure, since the prescribed moments are bounded and the Mahler coefficients of every continuous function tend to zero. The polynomials $B_k$ are monic of different degrees, so their reductions are linearly independent. For any integral continuous function from $\mathbf Z_p$ to the constant valuation ring, reduction of its integral is zero precisely when the function is zero modulo $p$. Indeed, only finitely many reduced Mahler coefficients survive, and reduction of a binomial expansion is injective on finite coefficient strings by evaluation at successive nonnegative integers. This argument also works after unramified extension of constants. [Mahler, original article](https://ems.press/books/dms/252/4989).

Integrate $(n+1)^8(\rho_{n^2+1}-\rho_{n^2-3})^4$ and $\rho_{n^8}$ against this measure on each finite Néron jet. Their eigenvalues are exactly $P_j,A_j$. On the native component at $p\equiv7\bmod12$, division of the first operator by $X^4$ gives a unit. The mod-$p$ function computing its augmentation is $(n+1)^8\ell((n^2+1)/(n^2-3))^4$, nonzero by the lifts of a noncritical residue in the balanced test. On every other tame component the corresponding augmentation function is nonzero by residue generation. For the second operator the native augmentation on units is the integral of the unit indicator, again a unit. Outside the specified progression a residue with exactly one quadratic zero and $n\ne-1$ makes each first diagonal a unit. This proves the claimed Gauss tests by the unit restriction and integral undepletion of the balanced test. Both polynomials have degree $e_D$ with leading coefficients $D!c_j$ and $D!$, respectively. This gives the normalized endpoint.

## Local radii and their adelic tails

Write $\widehat P_j(u)=u^{e_D}P_j(u+u^{-1})$. Its constant is $D!c_j$. The top summand after this normalization is $D!c_j(1+u^{2e_D})$. Every other summand has integral coefficients and order at least $g_D=e_D-e_{D-1}$. The identical statements for $\widehat A_j$ use $D!$ in place of $D!c_j$. For $0<|u|_p<1$ with $v_p(u)g_D>v_p(D!c_j)$ the top summand strictly dominates. Thus the denominator is nonzero and $|\widehat P_j(u)|_p=|D!c_j|_p$. If $p>D$ is sufficiently large, both reverse polynomials are units as formal series on the entire open unit disk.

Here is the more precise coefficient estimate used below. There are nonnegative $\alpha_{p,J}$ for $j\ge J$ with
$$
 \sum_p\alpha_{p,J}\log p\longrightarrow0\quad(J\longrightarrow\infty),
 \qquad
 v_p([u^n]F_{\ge J})\ge-\alpha_{p,J}n,                                 \tag{3}
$$
where $F_{\ge J}$ sums just those weights in (2). At a good prime outside a fixed set $j!a_j/\delta$ is integral. It is the value at the identity of the $j$th iterate of an integral invariant vector field applied to the integral elliptic germ $G/\delta$. At any fixed exceptional prime $v_p(a_j/\delta)\ge-C_p(j+1)$ by positive additive radius. One may take the supremum, over the nonzero terms $j\ge J$, of
$$
 \frac{2\big(v_p(D!c_j)+\max(0,-v_p(a_j/\delta))\big)}{g_D}.             \tag{4}
$$
For a positive numerator, that radius gives strict dominance and the factor $u^{e_D}$ pays the denominator and the possible valuation of $a_j/\delta$. Thus each summand has weighted Gauss norm at most one. For a zero numerator this holds coefficientwise on the unit disk. Since the orders of the summands tend to infinity, the same bound holds for the tail. Each fixed-prime supremum tends to zero. At a large $p$ the numerator vanishes for $D<p$ and is $O(D/(p-1))$ for $D\ge p$, using $\log_p D\le D/p$ there. Since $g_D\ge D^2$ for $D\ge8$, (4) is $O(p^{-2})$. This proves (3) by dominated convergence. The same dominance for both reverse polynomials gives a common pole-free disk for the normalized ratios.

On a compact subset of the exterior of $[-2,2]$, take the root $v$ of $v+v^{-1}=s$ with $|v|>1$. There is a uniform lower bound $|v|\ge1+\epsilon$. All finite differences in (1) are bounded by $\exp(O(D\log D))$, by their binomial formula and the values at integers through $D$. The top degree has magnitude asymptotic to $D!c_j|v|^{e_D}$, while all remaining terms together are $O(\exp(CD\log D)|v|^{e_{D-1}})$. The gap $g_D$ makes the latter negligible. Since $|a_j|\le\exp(O(j))$, only finitely many denominators have zeros on each such compact subset and the remaining sum converges normally for bounded $z$. This proves the claimed meromorphic continuation and in particular meromorphy of (2) in the open unit disk.

## The unit circle is a boundary at every point

First, $F$ is irrational over $\mathbf Q(u)$. Its truncation through weight $j$ is rational of numerator and denominator degree at most $2\sum_{i\le j,\,6\mid i}e_{8i}$. Its difference from $F$ has exact order $e_{8(j+6)}$ for positive $6\mid j$, because the next coefficient $a_{j+6}/\delta$ is nonzero. The ratio of that order to the degree bound tends to infinity. A fixed rational $F$ would make this impossible by clearing denominators with nonzero constant terms.

Suppose (2) has meromorphic continuation through an arc of the unit circle. Every tail has the same continuation since the removed terms are rational. In the reciprocal variable $\xi=1/u$, there is a simple contour around the origin, lying just outside $|\xi|=1$ except over a closed subarc of continuation where it can be pushed slightly inside. There is a monic polynomial $V$ of degree $d>0$ with $\sup_{\rm contour}|V|=c^d<1$. For clarity, on the unit circle center a Fejér kernel of mean one at the middle of the continuation arc. For large degree it is below $1/2$ off any fixed smaller central arc. Subtract one; the result is the real part of a polynomial $q(\xi^{-1})$ with zero constant. Take $V=\xi^d(1+\epsilon q(\xi^{-1}))$ for sufficiently large $d$. Off the central arc, a small positive $\epsilon$ gives modulus strictly below one on the circle. Push the contour inward over the center first, with the transition where the real part is negative, then take $\epsilon$ small enough that the inward portion also has modulus below one. Finally push the outer portion sufficiently slightly outside the circle. All these deformations can avoid poles by small perturbation.

With $b_n=[u^n]F_{\ge J}$, the complex Cauchy functional $\xi^n\mapsto b_n$ on this contour has finitely many exterior residues. A fixed monic factor kills the poles with multiplicity. In the resulting monic test-polynomial basis use $\xi^r V^l$, $0\le r<d$, after that factor, as in the [elliptic Hankel argument](../notes/2026-12-13-adelic-contraction-on-the-original-cm-elliptic-quotient-forces-periodicity-and-the-sharp-complex-radius-of-an-integral-bernoulli-pole.md). This gives for $H_n=\det(b_{i+j})_{0\le i,j<n}$ the archimedean bound $n!C_J^n c^{n(n-1)}$. At finite primes (3) gives the product bound $\exp(n(n-1)\sum_p\alpha_{p,J}\log p)$. Choose $J$ so the latter base times $c$ is below one. The product formula makes all large $H_n$ vanish. The leading Hankel recurrence then makes $F_{\ge J}$ rational, contradicting the gap computation. This proves the boundary assertion without assuming the answer to the ordinary finiteness problem.
