# R2754 — The square degree of torsion-difference orbits and relative Lehmer bounds for minimal splitting points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md)。以下保留全部证明正文。

# The square degree of torsion-difference orbits and relative Lehmer bounds for minimal splitting points

Fix an elliptic curve $E/K$ over a number field. We treat either a non-CM curve, or a CM curve over a field containing its CM field with all endomorphisms defined there. In the latter case consider rational primes $p$ inert in the CM field. In either case omit the finite set of exceptional primes for the fixed adelic image, and take $p$ odd. Write $F_K=K(E_{\rm tors})$.

Let $X/K$ be a torsor of exact period $n=p^m$, $m\ge1$. Say that the conjugates of a closed point $R$ have torsion differences if $R_i-R_j\in E_{\rm tors}$ for every pair of its $K$-conjugates.

1. Every closed point whose conjugates have torsion differences has degree divisible by $n^2$. There is such a closed point of degree exactly $n^2$.
2. If $X$ has a closed point $R$ of degree exactly $n$, **every pair of its distinct conjugates has non-torsion difference**. This applies to every least-degree splitting point of every locally soluble $X$ of period $n$.
3. More generally, fix an integer $M$ prime to $p$ with $M<p-1$. For a closed point of degree $D=M p^{m+e}$, $e\ge0$, partition its conjugates by equality modulo torsion. The common block size $b$ satisfies $v_p(b)\le 2e$. The bound for the first assertion has no restriction on the prime-to-$p$ part of the degree.

## The image above the entire torsion field

We first record the precise representation facts needed over a point-block field $B$. Suppose that $[B:K]$ divides $Mp^h$ with $M<p-1$. The image on $E[p]$ over $B$ is irreducible. For a non-CM curve Serre's open image theorem gives the full local $\mathrm{GL}_2(\mathbf Z_p)$ as a factor in the adelic image for every sufficiently large $p$. The index of the residual image over $B$ divides $[B:K]$. A subgroup fixing a line has index divisible by $p+1$ in $\mathrm{GL}_2(\mathbf F_p)$, which is impossible here. For a CM curve the CM open-image theorem likewise gives the full unramified Cartan factor at a sufficiently large inert $p$. Its residual representation is multiplication by $\mathbf F_{p^2}^{\times}$, and a subgroup preserving an $\mathbf F_p$-line is contained in $\mathbf F_p^\times$, of index $p+1$.

In both cases the adelic image over $K$ contains the central subgroup of Teichmüller scalars of order $p-1$ at $p$, with all other components the identity. Its intersection with the image over $B$ has index dividing $[B:K]$, since the subgroup is central. That index divides $M$. Some central element therefore acts by a scalar distinct from $1$ modulo $p$. Sah's lemma gives, for every $a\ge1$,
$$
H^1(\operatorname{Gal}(B(E_{\rm tors})/B),E[p^a])=0. \tag{1}
$$
For completeness, if a central element $z$ acts and $c$ is a cocycle, comparing $c(zg)$ with $c(gz)$ gives $(z-1)c(g)=(g-1)c(z)$, hence $z-1$ annihilates cohomology. Here $z-1$ acts invertibly.

Consequently a cohomology class $c\in H^1(B,E[p^a])$ of order $p^j$ restricts to a homomorphism on $G_{B(E_{\rm tors})}$ of the same order. Its image $H$ is contained in $E[p^j]$ and contains an element of exact order $p^j$ if $j>0$. The image of $H$ in $E[p^j]/pE[p^j]$ is nonzero and Galois stable, hence full. Nakayama's lemma gives $H=E[p^j]$. In particular the field of the kernel over $B(E_{\rm tors})$ has degree $p^{2j}$.

## From a torsion difference to a square of the period

Consider first a closed point $R$ of degree $d$ over a field $B$ as above, on a torsor whose class has $p$-power order $t$. Suppose that all its $B$-conjugates have torsion differences. The orbit divisor $\mathcal D=\sum_i(R_i)$ is defined over $B$. The associated $d$-covering
$$
\pi_{\mathcal D}(P)=[dP-\mathcal D]\in\operatorname{Pic}^0 X=E
$$
sends $R$ to a torsion point: its value is $\sum_i(R-R_i)$. Let $U$ be a torsion $d$-division of this value. Then $Z=R-U$ lies in the zero fiber of $\pi_{\mathcal D}$. Over $F=B(E_{\rm tors})$ one has $F(R)=F(Z)$.

Write $c_d\in H^1(B,E[d])$ for the class of this zero fiber with its translation action. Its image in $H^1(B,E)$ is the torsor class, up to choice of cocycle sign. The $p$-primary summand of $c_d$ therefore has order at least $t$. By (1) and the image calculation, the image over $F$ projected to the $p$-primary summand of $E[d]$ has order divisible by $t^2$. The Galois action on the zero fiber over $F$ is by translations, so $t^2$ divides $[F(Z):F]$. This degree divides $[B(R):B]=d$. Indeed $F/B$ is Galois, and all the orbits of $G_F$ inside the transitive $G_B$-set of conjugates have the same cardinality. We have proved $t^2\mid d$.

Taking $B=K$ gives the degree divisibility in assertion 1. For existence, take any lift of the period-$n$ class to $H^1(K,E[n])$ using the Kummer sequence. Its zero fiber has $n^2$ geometric points, and the image calculation shows that $G_{F_K}$ is already transitive on it. This single closed point has the desired degree and its geometric points differ by $n$-torsion.

For assertion 3, the torsion relation is invariant under $G_K$, so the blocks all have size $b$. Let $B$ be the fixed field of the setwise stabilizer of one block. There are $D/b$ blocks and $[B:K]=D/b$. A point of this block has exactly $b$ conjugates over $B$, all with torsion differences. If the period of $X$ over $B$ is $t$, restriction and corestriction give
$$
v_p(t)\ge\max(0,m-v_p([B:K]))=\max(0,v_p(b)-e).
$$
The preceding square divisibility gives $2v_p(t)\le v_p(b)$, hence $v_p(b)\le 2e$. For $D=n$ we have $e=0$ and $b$ is a $p$-power, so $b=1$. This proves assertion 2.

## Relative degrees of the small differences

Now suppose that $E$ has everywhere good reduction over $K$, and that $X$ is everywhere locally soluble. Take the closed point in any specified degree-$n$ linear system supplied by R2750. If $S_i=\sum_j\hat h(R_i-R_j)$ then Galois transitivity and that result give
$$
S_i\le \tfrac12\log n+C_{E,K}.
$$
Fix $0<\epsilon<1$. For every $i$, at least $(1-\epsilon)(n-1)$ of the indices $j\ne i$ satisfy
$$
0<\hat h(R_i-R_j)\le\frac{\tfrac12\log n+C_{E,K}}{\epsilon(n-1)}. \tag{2}
$$
Positivity here applies to *every* distinct pair by assertion 2.

For CM curves at the indicated inert primes, write $K^{\rm ab}$ for the maximal abelian extension, $Q=R_i-R_j$ for any pair in (2), and $d_Q=[K^{\rm ab}(Q):K^{\rm ab}]$. Ratazzi's relative Dobrowolski–Laurent theorem gives
$$
\hat h(Q)\ge\frac{c_{E,K}}{d_Q}
\left(\frac{\log\log(5d_Q)}{\log(2d_Q)}\right)^{13}.
$$
Since $Q$ is defined over the compositum of the two conjugate point fields, $d_Q\le n^2$. Comparing the last two bounds first yields $d_Q\gg_{\epsilon,E,K} n/(\log(2n))^{14}$. This gives $\log\log(5d_Q)\gg\log\log(5n)$ for all sufficiently large $n$. Substitution gives
$$
d_Q\gg_{\epsilon,E,K}
\frac{n(\log\log(5n))^{13}}{(\log(2n))^{14}}. \tag{3}
$$
All the $R_i$ have the same relative degree $d_R$ over $K^{\rm ab}$, so $d_Q\le d_R^2$. In particular the relative degree of the minimal Hriljac point itself is at least the square root of the right side of (3), up to a fixed factor. The largest abelian subfield of its degree-$n$ field consequently has degree $O_{E,K}(\sqrt n(\log(2n))^7/(\log\log(5n))^{13/2})$, using $\epsilon=1/2$.

For the non-CM case with everywhere good reduction, Silverman's lower bound for non-torsion in $E(K^{\rm ab})$ and (2) show that such a small point cannot have an abelian field of definition for all sufficiently large $n$. In either case a single finite extension achieving everywhere good reduction suffices for a fixed potentially good curve. Omitting primes dividing this fixed extension degree preserves periods under restriction.

R2746 gives a torsion-orbit restriction for representatives in a specified totally split extension. The square divisibility here applies without imposing a local splitting condition. The similarly named R1082 on CM packets concerns reductions of specific modular CM points. The relative degree estimate above uses the Hriljac witness of R2750; it leaves open whether a nonzero usual divisible primary group occurs.

## Sources

- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Inventiones Mathematicae **15** (1972), 259–331; J.-P. Serre and J. Tate, *Good reduction of abelian varieties*, Annals of Mathematics **88** (1968), 492–517, and the main theorem of complex multiplication for the CM adelic image.
- N. Ratazzi, [*Théorème de Dobrowolski–Laurent pour les extensions abéliennes sur une courbe elliptique à multiplication complexe*](https://academic.oup.com/imrn/article-abstract/2004/58/3121/684172), IMRN **2004**, 3121–3152.
- J. H. Silverman, [*A lower bound for the canonical height on elliptic curves over abelian extensions*](https://arxiv.org/abs/math/0305041).
- [R2750, the minimal-degree Hriljac section and its sum of point-pair heights](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
