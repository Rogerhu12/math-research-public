# R2438 — One residual translation frame gives a quadratic radical bound for simultaneous ordinary tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-residual-translation-frame-gives-a-quadratic-radical-bound-for-simultaneous-ordinary-tests.md)。以下保留全部证明正文。

# One residual translation frame gives a quadratic radical bound for simultaneous ordinary tests

Fix $E:y^2=x^3+225$ and two fixed independent rational points $P,Q$. For any finite nonempty set of sufficiently large primes let
$$
     N=\prod_r r^{a_r},\qquad R=\operatorname{rad}(N),\qquad
     D=\prod_{r\mid R}\#(\mathcal O_K/r)^\times\le R^2,\quad
     K=\mathbf Q(\sqrt{-3}).
$$
Take arbitrary positive $a_r$ at split primes and $a_r=1$ at inert primes. Write $t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ with infinity allowed.

**Theorem.** There is a single good split auxiliary $q\equiv1\bmod N$ for which
$$
           \log q\ll_{E,P,Q}D\log(2N),\qquad
           \gcd(N,B_2(q))=\prod_{r\mid N}r^{\min(a_r,t_r)}.       \tag{1}
$$
Every term on the right divides the corresponding gcd at **every** other good split prime congruent to one modulo $N$, including the anomalous primes. In (1) all $E[r]$ are rational over $\mathbf F_q$ and the indicated two points generate $E(\mathbf F_q)/r$ simultaneously. The translation class used has minimum abelian subgroup index exactly $D$. The bound is independent of the unknown primary sizes. It uses no inert $\mu$ input. If the strict vanishing hypothesis of [the preprint-dependent extension](../notes/2026-12-12-one-strict-two-variable-mu-component-suffices-for-all-anomalous-inert-denominators-with-a-preprint-input.md) is used, arbitrary inert depths are also allowed.

## Only the residual frames vary the nonabelian extension

Put $B=K(E[R])$, and let $L$ be the compositum of $B$, $K(\mu_N)$, $K(\mu_9)$ and the fields of the $r$-division points of $P,Q$ for $r\mid R$. It is Galois over $\mathbf Q$. The cyclotomic factor at $3$ excludes the ramified rational prime also from the unramified prime search over $K$. The CM representation over $K$ has open image in the full adelic Cartan. Thus off a fixed finite set we have the whole product on the indicated components and $[B:K]=D$. The evaluations on the kernel over $B(\mu_N,\mu_9)$ map onto $\prod_{r\mid R}E[r]^2$. Indeed for a single $r$ this follows over $K(E[r])$ by residual irreducibility over $\mathbf Q$, independence of the point classes and the central scalar argument. Over the additional abelian-over-$K$ data the image is unchanged since $-1$ acts as a negative scalar on the evaluations and trivially by conjugation on the abelian data; the quotient on which these actions agree is zero. The simultaneous assertion follows from coprimality. These are also the evaluation calculations in [the denominator laws](../notes/2026-12-12-the-exact-independent-denominator-laws-of-one-integer-quaternionic-moment-over-varying-auxiliary-primes.md).

Choose $g\in\operatorname{Gal}(L/B(\mu_N,\mu_9))$ translating the two division points at each $r$ by an ordered basis of $E[r]$. The group $H=\operatorname{Gal}(L/B)$ is abelian since it injects into the product of the translations and the extra cyclotomic group. It is exactly the centralizer of $g$ in $\operatorname{Gal}(L/K)$: any element commuting with $g$ must fix each of the two translation vectors at each $r$, and hence acts trivially on $E[R]$. Any abelian subgroup meeting the conjugacy class lies in a conjugate of this centralizer. Its minimum index is consequently $D$. In particular the factor at an ordinary $r$ is $(r-1)^2$ in place of the $r^4(r-1)$ in [the regular construction](../notes/2026-12-12-a-uniform-single-auxiliary-size-bound-for-the-truncated-orders-of-arbitrarily-many-original-primary-groups.md). The change of class is essential here.

## Size and evaluation at a prime in the class

The degree of $L$ is at most $12DR^4\varphi(N)$ up to a fixed constant, and $L$ is unramified outside $30N$. At a prime of good reduction away from $r$ the inverse image of a rational point under $[r]$ is finite étale over the local integers, which proves the assertion for the division points. The Galois different bound therefore gives $\log\mathrm{rd}(L)\ll\log(2N)$. By the conductor-discriminant formula for $L/B$ the maximal character conductor norm $\mathcal Q$ satisfies
$$
       \log d_B+\log\mathcal Q+[B:\mathbf Q]\log(2[B:\mathbf Q])
                                    \ll D\log(2N).
$$
Indeed $\log d_B\le[B:\mathbf Q]\log\mathrm{rd}(L)$, and at least half the characters attain the largest local exponent at each ramified prime, giving $\log\mathcal Q\le2[B:\mathbf Q]\log\mathrm{rd}(L)$. Apply [Thorner–Zaman, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1604.01750) to $L/K$, the class of $g$ and $H$. The resulting unramified degree-one prime has norm satisfying the bound in (1). Its rational norm $q$ splits in $K$ and is good since $2,5$ are inert and the prime over $3$ is ramified in the extra cyclotomic field. The class condition forces $q\equiv1\bmod N$.

Frobenius is the identity on $E[r]$. By the finite-field Kummer isomorphism the two translations are the coordinates of the reductions of $P,Q$ up to an invertible simultaneous change of basis. The anomalous [ordinary point determinant](../notes/2026-12-12-the-ordinary-anomalous-moment-and-the-two-reductions-of-actual-rational-points.md) with unit determinant gives (1) at all ordinary depths. The [two-type transverse unit criterion](../notes/2026-12-12-the-anomalous-transverse-selmer-group-and-the-exact-unit-test-for-the-integer-moment-at-both-types-of-study-primes.md) gives it at inert depth one, since $t_r=0$ exactly when the full primary is zero. At every other prime the required divisibility is the ordinary mixed bound or the two-type unit test in the anomalous case, and [the regular square formula](../notes/2026-12-12-one-integral-point-pairing-scalar-for-every-quadratic-coefficient-of-the-true-quaternionic-sums.md) otherwise. The additional inert hypothesis supplies the same determinant formula at all depths.

Thus a search over all good split $q$ in the given progression through this bound, taking the joint gcd with $N$, computes the indicated truncation without a local regularity filter. This is a search for truncated lengths; it does not ensure that they are unsaturated for an unbounded set of study primes.
