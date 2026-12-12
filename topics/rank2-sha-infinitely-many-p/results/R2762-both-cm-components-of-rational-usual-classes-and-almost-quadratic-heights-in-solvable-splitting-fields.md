# R2762 — Both CM components of rational usual classes and almost quadratic heights in solvable splitting fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md)。以下保留全部证明正文。

# Both CM components of rational usual classes and almost quadratic heights in solvable splitting fields

Let $E/\mathbf Q$ have CM by an order in the imaginary quadratic field $k_0$. Fix a finite Galois extension $K/\mathbf Q$ containing $k_0$, over which all endomorphisms are defined and $E$ has everywhere good reduction. Exclude the fixed finite set of primes dividing $[K:\mathbf Q]$, the order conductor, the CM discriminant or the index relevant to the open CM adelic image. All primes below are sufficiently large and odd.

Let $\alpha\in\Sha(E/\mathbf Q)$ have exact period $n=p^m$ with $m\ge1$. Write $X/K$ for its restricted torsor. It has period and index $n$. The following statements apply to both splitting types of $p$, including ordinary split primes.

1. On $X$ the least possible degree of a closed point all of whose conjugates have torsion differences is $n^2$. Every such degree is a multiple of $n^2$. For every closed point of degree exactly $n$, each distinct pair of conjugates has non-torsion difference.
2. For a degree $Mp^{m+e}$ closed point, with $p\nmid M$, $1\le M<p-1$, $e\ge0$, every block of conjugates that agree modulo torsion has size $b$ with $v_p(b)\le2e$.
3. In every prescribed degree-$n$ line bundle there are Hriljac sections with all the bounds of R2750 and all the normal-degree conclusions of R2758. In particular for rational primes outside a set of density zero the degree-$p$ small point for any given nonzero rational usual class of period $p$ has normal closure group $A_p$ or $S_p$ over $K$.

We also give a lower bound for **arbitrary** least-degree splitting points, measuring the height cost of restricting the Galois group.

## The split ordinary calculation after a block base change

For inert $p$, R2754 applies over $K$. Suppose $p$ is split. Write $e_1,e_2$ for the idempotents in $\operatorname{End}(E)\otimes\mathbf Z_p=\mathbf Z_p\oplus\mathbf Z_p$. They act functorially on torsion of $p$-power order and the corresponding cohomology groups, in particular on the $p$-primary Weil–Châtelet group over $K$. Write $\alpha_i=e_i\operatorname{res}_{K/\mathbf Q}\alpha$. Restriction to $K$ preserves the order $n$. A lift of complex conjugation acts on $K$ and interchanges the idempotents, while fixing the restricted rational class. Therefore
$$
\operatorname{ord}(\alpha_1)=\operatorname{ord}(\alpha_2)=n. \tag{1}
$$
The use of an original rational class here ensures the two separate order statements.

Let $B/K$ be any extension of degree $d$ dividing $Mp^h$ with $M<p-1$. The field need not be normal. Restriction and corestriction apply to each $\alpha_i$ separately and show that its order over $B$ is at least $p^u$, where $u=\max(0,m-v_p(d))$. The image on $E[p]$ over $B$ is contained in the split Cartan, with two characters $\chi_1,\chi_2$ distinct modulo $p$. Indeed the residual Cartan over $K$ is full, and the kernel of $\chi_1/\chi_2$ has index $p-1$, which cannot divide $d$. The same degree argument, applied to the central adelic Teichmüller scalar subgroup at $p$, leaves a scalar distinct from $1$ modulo $p$. Thus with $F=B(E_{\rm tors})$, Sah's lemma gives
$$
H^1(\operatorname{Gal}(F/B),E[p^a])=0\qquad(a\ge1). \tag{2}
$$

Suppose a lift to $H^1(B,E[p^a])$ projects to a $p$-primary torsor class whose two components have orders at least $p^u$. Over $F$ this lift becomes a homomorphism, with image $H\subset E[p^a]$. By (2) applied to each summand, the two projections of $H$ have orders at least $p^u$. An element of the image over $B$ acts on $E[p^a]$ by $\operatorname{diag}(z_1,z_2)$ with $z_1-z_2$ invertible. The projector $(z-z_2)/(z_1-z_2)$ and its complement preserve the stable subgroup $H$. This gives an integral direct-sum decomposition of $H$ inside $E[p^a]$ and proves
$$
p^{2u}\mid |H|. \tag{3}
$$

Apply this to a torsion-difference block of size $b$ in a degree $D$ orbit, taking for $B$ the fixed field of its stabilizer. Then $d=D/b$. Its block divisor $\mathcal D$ yields the $b$-cover $P\mapsto[bP-\mathcal D]$. The chosen point $R$ maps to torsion, so after adjoining all torsion its field is also the field of a point of the zero fiber. The $p$-part of that covering cocycle projects to the restricted $p$-primary torsor class. Formula (3) therefore gives $p^{2u}\mid [F(R):F]\mid b$ as in R2754. For $D=Mp^{m+e}$ this means $2\max(0,v_p(b)-e)\le v_p(b)$. For a whole orbit with torsion differences take $B=K$ directly, with no constraint on $D$, to obtain $n^2\mid D$. Conversely an $n$-covering lift of the original class has full translation image over $K(E_{\rm tors})$ by (1)–(3), so its zero fiber is a single closed point of degree $n^2$. These are assertions 1 and 2. Assertion 3 follows because the subsequent arguments in R2758 use CM, good reduction and the absence of torsion differences; they apply to both splitting types once these hypotheses hold. The count of exceptional projective primes there was absolute.

## The height cost for an arbitrary minimum-degree splitting point

Let $R$ be any degree-$n$ point of $X$ with conjugates $R_i$. Let $M_R$ be the normal closure of $K(R)/K$, $G=\operatorname{Gal}(M_R/K)$, and $d_{\rm ab}=|[G,G]|=[M_RK^{\rm ab}:K^{\rm ab}]$. For any $n$-covering $\pi:X\to E$ put $Y_i=\pi(R_i)$ and $\bar Y=\sum_iY_i/n$ in $E(\overline K)\otimes\mathbf Q$. Let $H=\hat h(Y_i-\bar Y)$, independent of $i$. For every fixed integer $t\ge1$ and real $\delta>0$, all sufficiently large $n$ satisfy
$$
\hat h(Y_i)\ \ge H\ \ge
c_{E,K,t,\delta}\,n^2\,d_{\rm ab}^{-1/t-\delta}. \tag{4}
$$
The constant and threshold are uniform in the torsor, its lift and the point. The left inequality follows because the invariant barycenter is orthogonal to each centered orbit vector: all the pairings are equal by transitivity and sum to zero.

The variance identity gives $\sum_j\hat h(R_i-R_j)=2H/n$ for every $i$. Thus the graph joining differences of height at most $8H/(n(n-1))$ has degrees at least $3(n-1)/4$. The proof of R2758 gives a connected graph and a faithful $k_0$-linear representation of $G$ spanned by those short differences. Its dimension tends to infinity uniformly with $n$, since $|G|\ge n$ and finite subgroup orders in each fixed dimension are bounded. Consequently $t$ of the short differences are independent over $k_0$. Their tuple belongs to $E^t(M_R)$; the fourth power of the symmetric product polarization gives it height at most $32tH/(n(n-1))$. Carrizosa's relative Lehmer bound (4) as explained in R2758 is at least $c\,d_{\rm ab}^{-1/t-\delta}$ on this tuple. This gives (4).

For every fixed $A>0$ and $\epsilon>0$, the condition $d_{\rm ab}\le n^A$ therefore implies
$$
\hat h(Y_i)\ge H\gg_{E,K,A,\epsilon} n^{2-\epsilon}. \tag{5}
$$
When the splitting field is abelian, (4) gives $H\gg_{E,K}n^2$. At $n=p$ any solvable transitive permutation group of prime degree is conjugate to a subgroup of the affine group on $\mathbf F_p$. Its commutator is contained in the translation subgroup and has order at most $p$. Thus **every** solvable-normal-closure degree-$p$ splitting point on the original restricted rational torsor has the lower bound (5) with $A=1$.

For comparison the unrestricted degree-$n$ Hriljac point attached to the $n$-covering has trace-zero image and absolute height at most $\tfrac14n\log n+O_{E,K}(n)$ by R2750. The height separation thus holds for every sufficiently large ordinary or supersingular prime of the rational CM curve, whenever an original rational class of the given order exists. No upper bound of exponent below two for a solvable minimum-degree witness is supplied by this argument.

## Sources

- [R2750, the actual upper bound and variance formula](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
- [R2754, torsion fields and point-block divisors](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md).
- [R2758, the independent small differences, relative Lehmer theorem and prime-degree groups](../notes/2026-12-12-superpolynomial-normal-degrees-and-alternating-groups-for-small-splitting-points-of-cm-torsors.md).
- M. Carrizosa, [*Petits points et multiplication complexe*](https://doi.org/10.1093/imrn/rnp042), IMRN **2009**, 3016–3097.
