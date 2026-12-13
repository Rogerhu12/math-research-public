# R2822 — Almost quadratic intervals of completely split rational primes for the whole usual group on known point fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-almost-quadratic-intervals-of-completely-split-rational-primes-for-the-whole-usual-group-on-known-point-fields.md)。以下保留全部证明正文。

# Almost quadratic intervals of completely split rational primes for the whole usual group on known point fields

Keep the rank-two curve $E:y^2=x^3+5x^2-12x$, its fixed primitive point $P$, and the complete usual-group quotients of R2814 and R2818. Write $n=p^m$, $m\ge1$, $nD=P$,
$$
                K_{P,m}=\mathbf Q(\mu_n,D),\qquad
                K^+_{P,m}=K_{P,m}(\mu_{p^{2m+1}}).
$$
Here the superscript denotes the indicated larger field. The sole change in its rational cyclotomic conductor is at the study prime. The following quotients are all ordinary unramified class fields, split above $p$ and the old bad primes. Each maps onto **all** of $\Sha(E/\mathbf Q)[p^m]$, with its full elementary divisors. Each density assertion is uniform in $m$.

1. In the original $K_{P,m}$ one can impose complete splitting at every rational prime $\ell\le X\log X/w(X)$ for a relative-density-one set of study primes $p\in[X,2X]$, for every $w(X)\to\infty$ with $w(X)\le\log X$. In $K^+_{P,m}$ one can instead impose the whole interval through $X^{4/3-\epsilon}$ for every fixed $0<\epsilon<1/3$.
2. Using two fixed independent rational points and adjoining their $n$-divisions and $\mu_{p^{2m+1}}$, the full interval extends to $X^{3/2-\epsilon}$. Alternatively one may use **one** known primitive point $P_1+b_pP_2$, choosing the integer $b_p$ from the reduction of the two old points at the target primes. Its choice is independent of $m$ and of every unknown Selmer class.
3. For each fixed $0<\epsilon<1$, choose a fixed multiquadratic number field $k$ and finitely many fixed algebraic points of $E$, including the two rational ones, as below. The field obtained by adjoining to $k$ one $n$-division of each and $\mu_{p^{2m+1}}$ has a full usual-group quotient split at **every** rational prime
$$
                             \ell\le X^{2-\epsilon}                  \tag{1}
$$
for all but $o(X/\log X)$ study primes in $[X,2X]$. Only the study prime and a fixed set of primes can ramify in the known base field over $\mathbf Q$. Its degree is bounded by a fixed power of $n$ for fixed $\epsilon$ (with a fixed constant depending on $k$). The field and the marked class group involve no input from $\Sha$.

## A local calculation with a primitive reduction

Let $\ell\ne p$ be good, $\ell\not\equiv1\bmod p$, and let $F$ be arithmetic Frobenius on $T_pE$. If $p\nmid\#E(\mathbf F_\ell)$ the splitting assertion is R2818. Otherwise $F$ has distinct eigenvalues modulo $p$, namely $1,\ell$. Hensel lifting gives a direct sum of rank-one lattices with eigenvalues $\alpha,\beta\in\mathbf Z_p^*$ reducing to these values, $\alpha\beta=\ell$. In particular the local $p$-primary reduction group is cyclic. Its Kummer classes at each $n$ are unramified and have representatives valued in the first eigenline.

First consider a single **local** Kummer point, with a chosen division defining its translation cocycle. Any unramified one-mark Heisenberg lift of it is locally cohomologous to $(w,0)$, where the unramified translation $w$ lies in the first eigenline. Indeed the alternating form vanishes on that line and the remaining unramified central class vanishes because $H^1_{\rm ur}(\mathbf Q_\ell,\mu_n)=0$. Write the actual lift in the form $h(w,0)g(h)^{-1}$, $h=(t,z)$, and write $t=t_1+t_2$ in the two eigenlines. On the local subgroup fixing the chosen division one has $gt=t+w$. For an element inducing $F^j$ (or its limit in the unramified cyclic group),
$$
       (\beta^j-1)t_2=0,\qquad w=(\alpha^j-1)t_1 .
$$
Twice the central component is $2(1-\chi(g))z+e(t,w)$ since $e(t+w,gt)=0$, where $e$ is the additive Weil pairing. Moreover
$$
       e(t,w)=(\alpha^j-1)e(t_2,t_1)
              =(\chi(g)-1)e(t_2,t_1).
$$
Thus the diagonal central evaluation is a cyclotomic coboundary on the point stabilizer and vanishes there if the roots of unity are also fixed. The argument is unchanged for any choice of the local division and any embedding of the global field.

For two local points the corresponding conclusion holds for the mixed evaluation on the subgroup fixing *both* divisions and $\mu_n$. To verify it apply the one-mark calculation to the two points and to their sum with the sum of their divisions. The diagonal evaluations for the sum minus those for the summands give the mixed coordinate, by the polarized Heisenberg law of R2802. On the stabilizer all translation cross terms are zero. Alternatively the same identity follows by expanding the preceding bilinear formula. Unramified central changes have trivial local cohomology here.

Suppose some known local points $R_j\in E(\mathbf Q_\ell)$ generate the $p$-part of $E(\mathbf F_\ell)$. Work in a completion that contains the chosen divisions of the original rational $P$ and these $R_j$, and contains $\mu_n$. In the module $N_P$ of R2814, the mixed cocycle with a usual mark $x$ differs from a local linear combination of the mixed cocycles with the $R_j$ by a class with zero translation. It therefore comes from a central class; it is unramified since all cocycles and the action are unramified on inertia. The central class vanishes by $\ell\not\equiv1\bmod p$. The preceding two-point calculation now gives zero evaluation for $x$, on the entire local subgroup of this completion. The argument works on each conjugate completion, including when a known point belongs to a quadratic field split at $\ell$. In particular for the single original root it suffices that
$$
                      p\nmid [E(\mathbf F_\ell):\langle\bar P\rangle].
                                                                         \tag{2}
$$

## The counts from known points

If (2) fails for $p\in[X,2X]$ and $\ell\le T<X^2/2$, then $k_\ell=\#E(\mathbf F_\ell)/p\le 2T/X$ for $T\ge X$ and large $X$. The reduction of $[k_\ell]P$ is zero. The total log of the rational primes dividing denominators of the nonzero points $[k]P$ for $1\le k\le2T/X$ is $O_E((T/X)^3)$, since $h(x([k]P))=2k^2\widehat h(P)+O_E(1)$. Such $\ell$ must be $\gg X$, by Hasse, and each specifies at most one $p\ge X$, since its reduction order is $<X^2$. Excluding a proportion
$$
                              O_E(T^3/X^4)                            \tag{3}
$$
therefore suffices for every $\ell\le T$ with $\ell\not\equiv1\bmod p$.

Here is the extension to $t$ independent points. The points may be defined over a fixed number field, provided that at each $\ell$ we use $t$ of a fixed finite collection which are in $E(\mathbf Q_\ell)$ at the chosen place. If the subgroup they generate has index divisible by $p$, its order is at most $2T/X$. Their relation lattice in $\mathbf Z^t$ has that order as its index. By the pigeonhole principle applied to a box it contains a nonzero vector of sup norm $O_t((T/X)^{1/t})$. No such relation point is zero globally or torsion by independence. The sum of the logarithms of the norms of its denominator primes is $O(1+\|\boldsymbol a\|_\infty^2)$ by the fixed height form for the points. Summing over all possible vectors and the finitely many subsets of labels gives a total
$$
           O\big((T/X)^{1+2/t}\big).
$$
The implied constant may depend on these fixed algebraic points and their field. This bounds the sum of $\log\ell$ over the exceptional rational primes as well. Thus the exceptional proportion of study primes is
$$
                     O\big((T/X)^{1+2/t}/X\big).                    \tag{4}
$$
For two rational points this gives the stated $3/2$ exponent.

To retain just one point in that case, after removing the exceptions in (4), for each remaining $\ell\not\equiv1\bmod p$ with $p\mid\#E(\mathbf F_\ell)$ the requirement that $P_1+b_pP_2$ generate the local $p$-part excludes at most one residue $b_p\bmod p$. This follows in the cyclic group modulo $p$ since the two images are not both zero. Count the incident pairs $(p,\ell)$ before choosing $b_p$: every good $\ell\le T<X^2/2$ gives at most one study prime. Thus the number of $p$ for which there are at least $p$ such $\ell$ is $O(\pi(T)/X)$, a proportion $O(T/X^2)$ in our ranges. A residue avoiding every obstruction exists at every other $p$. The point is primitive in the free group for every such integer since its first basis coefficient is one. Joint Kummer fullness of the new rational pair follows from the integral unimodular change of basis, with the same large-$p$ exclusions.

## Removing the cyclotomic congruence class

For the raw field, write $\ell=ap+1\le AX$ with $A\le\log X$. Only even $a$ matter. The ordinary upper-bound sieve for the two linear forms $u,au+1$ bounds the number of such $p\in[X,2X]$ for a given even $a$ by
$$
       \ll \frac{X}{(\log X)^2}\prod_{\substack{r\mid a\\r>2}}
                                           (1+1/(r-2)).
$$
Indeed at $r>2$ the number of removed residues is $2$ except when $r\mid a$, when it is $1$. In the classical arithmetic large sieve take squarefree products through $z=X^{1/4}$. The associated Euler-product weights from $r\le z^{1/8}$ have mean $\log d\le(1/3)\log z$, so a constant fraction survives truncation at $d\le z$. Mertens' product gives the displayed factor, uniformly in $a$. The usual sieve numerator $X+O(z^2)$ is $O(X)$. The sum of the multiplicative factors through $A$ is $O(A)$, by expansion over squarefree divisors and convergence of $\prod_{r>2}(1+1/(r(r-2)))$. The exceptional proportion is consequently $O(A/\log X)$. Combine this with (3) for $T=AX$ to obtain assertion 1 for the raw field.

For the stronger intervals, $\ell\equiv1\bmod p$ and $\ell<X^2$ imply $v_p(\ell-1)=1$. Its unramified residue degree in $\mathbf Q(\mu_{p^{2m+1}})$ is $p^{2m}$, by lifting the exponent. In the raw $K_{P,m}$ the $p$-part of any good unramified residue degree divides $p^m$. Indeed its Galois closure sits in the affine group on $E[p^m]$, which acts faithfully by three by three matrices. The $p$-part of an element order modulo $p$ is at most $p$ for $p\ge5$, and each successive reduction kernel increases this bound by at most $p$. The cyclotomic factor was already in the torsion field by the Weil pairing. Thus the residue degree of the enlarged base at every such place over $K_{P,m}$ is divisible by $p^m$. Base change makes every unramified class-field quotient of exponent $p^m$ split at all these places.

This change preserves the original quotient group: its normal containing field $M_p/\mathbf Q$ in R2818 has maximal abelian subfield $\mathbf Q(\mu_{p^m})$. It is disjoint over that subfield from the added cyclotomic extension. Base change to $K_{P,m}(\mu_{p^{2m+1}})$ therefore preserves the class extension degree. The same proof works for the variable primitive rational point.

## Enough known points at every auxiliary rational prime

To establish assertion 3 choose an arbitrary number of independent biquadratic blocks. In each block choose a new square class $d$ outside the finite span of all earlier classes with $E^d$ of positive rank; the simultaneous twist theorem below applied to $(E,E)$ already suffices. Choose $e$ outside the enlarged finite span with both $E^e$ and $E^{de}$ of positive rank, by applying the theorem to $(E,E^d)$. These choices are supplied by S. Wong, *Quadratic twists of pairs of elliptic curves*, since the curves are non-CM. Identify one nontorsion point in each of the three quadratic twists with an algebraic point of $E$ in the corresponding quadratic field. Take $k$ to be the compositum of the blocks. The resulting points and the old two are independent, as follows from their distinct quadratic characters and the independence of the original pair.

At every rational prime unramified in $k$, at least one of the three quadratic characters in each block is positive on Frobenius, since the third is the product of the first two. The corresponding point and every conjugate of it are then in $E(\mathbf Q_\ell)$. Thus at every chosen place there are at least $t=2+\#\{\text{blocks}\}$ independent known points to use in (4). The finitely many primes excluded here or by integral models satisfy the automatic local test of R2818 for sufficiently large $p$ (or are old bad primes already split). For $T=X^{2-\epsilon}$ choose $t$ so large that $(1-\epsilon)(1+2/t)<1$. Then (4) tends to zero.

It remains to check that adjoining divisions of the known points does not principalize the claimed class extension. First adjoin the fixed $k$ to the raw $K_{P,m}$, an extension of degree a power of two. At sufficiently large $p$ the normal $M_p$ is disjoint from $k$ over $\mathbf Q$: any intersection lies in its determinant field, whose sole quadratic subfield is ramified at $p$. The deeper cyclotomic field is likewise disjoint from $kM_p$ over $k\mathbf Q(\mu_n)$ after compositing with $k$. This follows also by taking the maximal abelian subfield of the direct-product group. Thus the original abelian $p$-class extension stays disjoint from the deeper cyclotomic extension over the raw $kK_{P,m}$.

The full normal field over $k$ of all the chosen divisions and torsion has group $V^h\rtimes\operatorname{GL}_2(\mathbf Z/n)$, where $V=E[n]$ and $h$ is the number of known marks. Indeed the finitely many independent points stay independent modulo every sufficiently large $p$ in $E(k)/p$ by the Mordell-Weil theorem. The residual representation remains full over $k$, and restriction to the torsion field is injective on residual Kummer classes by the central scalar lemma. The semisimple residual module argument and Nakayama of R2802 give all the translations, hence the full affine group. Over $kK_{P,m}$ its group is $V^{h-1}\rtimes\operatorname{SL}_2(\mathbf Z/n)$, which is perfect. The element $-I$ gives all the translations in the commutator and the special linear group is perfect for $p\ge5$ by its elementary generators. The compositum of the original abelian $p$-class extension and the deeper cyclotomic extension is abelian over $kK_{P,m}$ and intersects this perfect normal extension trivially there. All original class-group factors therefore survive simultaneously adjoining the desired divisions and the deeper roots of unity. Complete local splitting proved over a smaller field persists under further base change. For $\ell\not\equiv1\bmod p$ apply the local calculation directly with the selected locally rational roots in this field. For $\ell\equiv1\bmod p$ the cyclotomic calculation already suffices. This proves (1).

The same perfect-group argument with $k=\mathbf Q$ and two known points justifies assertion 2 with the two fixed divisions. These are arithmetic splitting and class-group results. To deduce the target statement one still needs an independent bound for the remaining marked class groups at infinitely many primes.

## Sources

- [R2814, the original complete primary quotient and the twisted linear cocycles](../notes/2026-12-13-one-known-division-point-bounds-every-elementary-divisor-of-the-usual-primary-group-at-all-large-primes.md).
- [R2818, joint disjointness and the preceding logarithmic-interval bound](../notes/2026-12-13-one-mixed-division-point-and-a-density-one-growing-interval-of-completely-split-primes-in-the-class-group-bound.md).
- S. Wong, [Quadratic twists of pairs of elliptic curves](https://arxiv.org/abs/math/0606405), for the simultaneous positive-rank twists.
- H. L. Montgomery, *Topics in Multiplicative Number Theory*, Lecture Notes in Mathematics 227, Springer, 1971, for the arithmetic large sieve.
