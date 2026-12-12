# R2746 — A uniform quadratic height gap for every nonzero usual Sha class on one fixed totally split field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-quadratic-height-gap-for-every-nonzero-usual-sha-class-on-one-fixed-totally-split-field.md)。以下保留全部证明正文。

# A uniform quadratic height gap for every nonzero usual Sha class on one fixed totally split field

Fix an elliptic curve $E/\mathbb Q$ and one prime $\ell$ of good reduction. Let $B=\mathbb Q^{t\ell}$ be the compositum of the finite Galois extensions in which $\ell$ splits completely. Every conjugate of every element of $B$ lies in $\mathbb Q_\ell$, after fixing an embedding into $\overline{\mathbb Q}_\ell$. Put $b_\ell=\#E(\mathbb F_\ell)$ and fix a prime $p\nmid\ell b_\ell$. The same $B$ and the same positive constant below work for **every** such $p$ and every $N=p^m$.

Let $x\in\operatorname{Sel}_N(E/\mathbb Q)$ have image $\xi$ of exact order $t>1$ in $\Sha(E/\mathbb Q)[N]$. Then:

1. The restriction of $x$ to $B$ is an actual point Kummer class. There is such a representative defined over a degree-$t$ field totally split at $\ell$.
2. For *every* point $P\in E(B)$ representing this restriction, let $d$ be the number of distinct conjugates of $P$ modulo torsion. Then $t\mid d$. In the Néron–Tate space modulo torsion, let $P_{\rm av}$ be the average of these conjugates. One has
$$
 \widehat h(P-P_{\rm av})
   \ \ge\ \frac{c_{E,\ell}}{2}\left(1-\frac1d\right)N^2
   \ \ge\ \frac{c_{E,\ell}}{2}\left(1-\frac1t\right)N^2.
$$
For the degree-$t$ representative one has $d=t$. Centering removes the effect of adding any rational Mordell–Weil point.
3. The assertion holds with no condition on complex multiplication or rank. In particular, if a fixed rank-two curve has positive $p$-divisible Sha corank, a primitive compatible direction gives genuine point representatives in this one field of centered heights growing at least $(c_{E,\ell}/2)(1-p^{-m})p^{2m}$, even after arbitrary changes by rational points at every level.

## An elementary height gap and restriction injectivity

Take an integral Weierstrass model minimal at $\ell$ and choose any effective $C_E$ for the standard height comparison $|h(x(R))-2\widehat h(R)|\le C_E$ for $R\ne O$. Choose a nonnegative $k$ with $(k+1)\log\ell>C_E/2$. One may take
$$
 c_{E,\ell}=\frac{(k+1)\log\ell-C_E/2}{b_\ell^2\ell^{2k}}>0.
$$
For a nontorsion $P\in E(B)$ each conjugate is a point of $E(\mathbb Q_\ell)$, so $b_\ell P$ is in formal depth at least one at every embedding. Multiplication by $\ell$ increases positive integral depth by at least one, directly from the integral formal group law. The $x$-coordinate of $b_\ell\ell^kP$ thus has $\ell$-adic denominator of valuation at least $2(k+1)$ at every embedding. The absolute logarithmic Weil height is at least $2(k+1)\log\ell$. Quadratic scaling gives $\widehat h(P)\ge c_{E,\ell}$.

For $p\nmid \ell b_\ell$, the group $E(\mathbb Q_\ell)$ has no $p$-torsion by reduction, hence $E(B)[p]=0$. The inflation-restriction sequence now makes
$$
 H^1(\mathbb Q,E[N])\longrightarrow H^1(B,E[N])
$$
injective. Torsion in $E(B)$ is uniquely $N$-divisible, since all its elements have order prime to $p$.

We will use a further consequence. If a point $Z\in E(B)$ is fixed modulo torsion by $\mathrm{Gal}(B/\mathbb Q)$, then its Kummer class modulo $N$ comes from $E(\mathbb Q)$. There are finitely many conjugates of $Z$, so an integer $u$ kills all torsion differences $\sigma Z-Z$. We can take $u$ prime to $p$. Then $uZ$ is rational and reduction modulo $N$ permits division by $u$.

## A degree equal to the period, with the fixed prime totally split

The class $x$ is represented by an $N$-covering $\pi:X\to E$. Its underlying genus-one torsor has class $\xi$ up to the usual convention for signs. Choose the convention in which a point $R$ on $X$ gives $\kappa_N(\pi(R))=x$ over its field of definition; replacing $\pi(R)$ by its negative gives the other convention. The local solubility of $X$ implies that period equals index. To recall the argument, a Galois-fixed divisor class of degree $t$ exists by the torsor description of $\operatorname{Pic}^t(X)$. Its obstruction to a rational line bundle is in $\operatorname{Br}(\mathbb Q)$ and vanishes locally everywhere by local solubility. Brauer reciprocity makes it zero globally. A rational line bundle $\mathcal L$ of degree $t$ therefore exists, and Riemann–Roch gives its nonempty linear system. Conversely every closed point has degree divisible by the period $t$ by restriction-corestriction.

In $|\mathcal L|(\mathbb Q_\ell)$ there is a divisor consisting of $t$ distinct $\mathbb Q_\ell$-points. Indeed identify $X_{\mathbb Q_\ell}$ with its elliptic Jacobian using a local point, choose $t-1$ distinct points, and choose the last one to give the required divisor class. The choices avoiding all coincidences form a nonempty open set: one can vary a point in an infinite local formal subgroup, and multiplication by two has finite fibers. Splitting with distinct roots persists on a local open neighborhood by Hensel's lemma. A rational member of the projective linear system in this neighborhood exists by weak approximation. Its degree-$t$ zero scheme is a single closed point, since each closed-point degree is a positive multiple of $t$. Its residue field has degree $t$ and normal closure totally split at $\ell$. Evaluating $\pi$ at this point produces the asserted $P\in E(B)$ with degree at most $t$.

## Orbit variance

For any representative $P\in E(B)$ of $\operatorname{res}_B x$, the equality of the Kummer classes of each conjugate and $P$ gives
$$
 \sigma P-P=NQ_\sigma,\qquad Q_\sigma\in E(B).
$$
Let $P_1,\ldots,P_d$ represent the different conjugates modulo torsion. Their sum is fixed modulo torsion and hence is rational modulo $NE(B)$ by the preceding observation. Each summand has Kummer class $\operatorname{res}_B x$, including after changing the representative by torsion. Restriction injectivity proves that $dx$ is a rational-point class. Thus $t\mid d$ and in particular the degree-at-most-$t$ point obtained above has precisely degree $t$ and $d=t$.

In the real Néron–Tate space $\mathbb R\otimes(E(\overline{\mathbb Q})/E(\overline{\mathbb Q})_{\rm tors})$, let $P_{\rm av}=d^{-1}\sum_iP_i$. It is rational in the Mordell–Weil space over $\mathbb Q$: a multiple of the sum lies in $E(\mathbb Q)$. All distances from $P_i$ to $P_{\rm av}$ coincide by Galois invariance. For $i\ne j$, $P_i-P_j=NQ_{ij}$ with $Q_{ij}\in E(B)$ nontorsion, so $\widehat h(P_i-P_j)\ge c_{E,\ell}N^2$. The exact quadratic identity is
$$
 \widehat h(P-P_{\rm av})
   =\frac1{2d^2}\sum_{i,j}\widehat h(P_i-P_j).
$$
It gives both inequalities. Translation by a rational point translates the average by the same point, and changing a lift of $\xi$ in the Selmer group amounts precisely to such a rational-point class. Thus the bound holds for the infimum over all lifts and all their representatives over $B$.

For a compatible direction mapping to a primitive element of $T_p\Sha$, the image at level $p^m$ has order $p^m$. This can be seen either in a copy of $\mathbb Q_p/\mathbb Z_p$ in the maximal divisible subgroup, or by choosing compatible lifts from the usual Selmer sequence and its surjective Mordell–Weil transition maps. The asserted vertical growth follows.

## The corresponding multiplicative height bound over the full torsion field

For a non-CM curve there is a companion estimate on the Kummer radicals themselves. Let $F=\mathbb Q(E_{\rm tors})$. Habegger's theorem gives $c_E^{\times}>0$ for the Weil heights of non-torsion elements of $F^\times$. Let $p$ be sufficiently large, $N=p^m$, and let $z:E[N]\to F^\times/F^{\times N}$ be equivariant under $G_\mathbb Q$. For every $v$ with $z(v)\ne0$ and every representative $a\in F^\times$,
$$
 h(a)\ge c_E^\times N/3 .
$$
Indeed choose a Galois element acting as $2I$ on $E[N]$, possible uniformly in $m$ by openness. Equivariance makes $\sigma(a)/a^2$ an $N$th power in $F$. If $3h(a)<c_E^\times N$, its root has height less than $c_E^\times$ and is a root of unity. The equality $\sigma(a)=\zeta a^2$ then implies $h(a)=2h(a)$. Thus $a$ is a root of unity; all roots of unity are $N$th powers in $F$ by the Weil pairings. This contradicts $z(v)\ne0$. The estimate applies to the Weil-dual radicals of any usual class that are nonzero on restriction to $F$.

The additive bound is a lower bound for every nonrational Selmer covering class, independent of how that class is presented. To deduce finite usual primary groups on infinitely many $p$ from it requires an independent construction of representatives with centered height below this quadratic threshold along every possible divisible direction. The existence of the degree-$t$ representative only bounds its degree.

## Sources

- J. H. Silverman, *The Arithmetic of Elliptic Curves*, Chapters IV, VII, VIII, for formal groups, good reduction, the Kummer map and the canonical height. <https://doi.org/10.1007/978-0-387-09494-6>
- T. Fisher, *Visibility of Tate-Shafarevich groups*, Theorem 2.7 (Cassels and Lichtenbaum), for the everywhere-locally-soluble period-index result. <https://www.dpmms.cam.ac.uk/~taf1000/papers/visibility.pdf>
- P. Habegger, *Small height and infinite nonabelian extensions*, Theorem 1. <https://arxiv.org/abs/1109.5859>
