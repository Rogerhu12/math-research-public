# R2794 — Integral small resolvents for the actual Weil radicals of every usual Selmer lift

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-integral-small-resolvents-for-the-actual-weil-radicals-of-every-usual-selmer-lift.md)。以下保留全部证明正文。

# Integral small resolvents for the actual Weil radicals of every usual Selmer lift

Fix $E/\mathbf Q$, an integer $n\ge2$ and a usual $n$-Selmer lift $x\in H^1(\mathbf Q,E[n])$. Put $F_n=\mathbf Q(E[n])$, which contains $\mu_n$. Over $F_n$ the class is a homomorphism $c_x:G_{F_n}\to E[n]$. For $T\in E[n]$ put
$$
\chi_T(g)=e_n(c_x(g),T)
$$
and let $d$ be its order. Fix the Kummer convention $g\mapsto g(\beta)/\beta$ for an $n$th root of a representative. We construct a nonzero algebraic integer $\beta_T$ with
$$
g(\beta_T)=\chi_T(g)\beta_T,\qquad
a_T=\beta_T^n\in\mathcal O_{F_n},\qquad
\max_\sigma|\sigma\beta_T|\le (2n)^{C_E}. \tag{1}
$$
Thus $a_T$ represents the **original** Weil coordinate in $F_n^\times/F_n^{\times n}$ and $h(a_T)\le C_E n\log(2n)$. Its $d$th-power counterpart $\beta_T^d\in\mathcal O_{F_n}$ generates the same cyclic extension by taking a $d$th root and represents its primitive degree-$d$ Kummer class. All coordinates and all their characters' powers admit the same individual bound. No bound for the dimension of any Selmer group is needed.

For $n=p^m$ and every sufficiently large $p$, let $F_\infty=\mathbf Q(E_{\rm tors})$. If the coordinate remains nonzero in $F_\infty^\times/F_\infty^{\times n}$, then
$$
c_E n\le \inf_{\substack{a\in F_\infty^\times\\[a]=[a_T]}}h(a)
\le h(a_T)\le C_E n\log(2n). \tag{2}
$$
This includes CM as well as non-CM curves. If the original rational usual class has exact order $n$, all primitive $T\in E[n]$ give coordinates of full order on $F_\infty$ for these primes.

## A Fourier projection on the true cyclic field

Let $F'/F_n$ be the cyclic extension cut out by $\chi_T$. It is contained in the compositum $M$ of $F_n$ and the geometric zero fiber of $x$. This latter field is Galois over $\mathbf Q$, has degree at most $n^2|\mathrm{GL}_2(\mathbf Z/n)|\le n^6$, and is unramified outside the prime divisors of $n$ and the fixed finite bad set of $E$. For the ramification assertion, outside those primes the local class is Kummer-finite and the division map on the good model is finite étale. The different bound as used in R2778 gives $\log\operatorname{rd}(M)\ll_E\log(2n)$. Root discriminant does not decrease in a field tower, so the same upper bound holds for $F'$.

By the successive-minima argument of R2774 there is a $\mathbf Q$-basis of $F'$ consisting of algebraic integers $b_j$ with all conjugates bounded by $C\operatorname{rd}(F')$. View $\chi_T$ as a faithful character of $\Gamma=\operatorname{Gal}(F'/F_n)$. Take a nonzero resolvent
$$
\beta_T=\sum_{g\in\Gamma}\chi_T(g)^{-1}g(b_j).
$$
Such a $j$ exists by linear independence of the distinct field automorphisms as maps to $F'$, since the $b_j$ span the field. As $\mu_n\subset F_n$, reindexing shows that $g(\beta_T)=\chi_T(g)\beta_T$. Every conjugate of a character value has absolute value one, so the house of $\beta_T$ is at most $Cd\operatorname{rd}(F')$. This proves (1). If $\chi_T$ is trivial we may take $\beta_T=1$. For a fixed cyclic field the same argument works separately for each power of its character. No compatibility of the chosen basis elements or resolvents at different levels is asserted.

## The lower bound and full-order coordinates

For a non-CM curve, R2746 uses Habegger's multiplicative Bogomolov theorem for $F_\infty$. For a CM curve choose a fixed field $K$ over which the endomorphisms are defined and which contains the CM field. Then $F_\infty\subset K^{\rm ab}$ by complex multiplication, and the multiplicative Bogomolov theorem of Amoroso–Zannier gives the same positive height gap for its non-roots of unity. In both cases $F_\infty$ contains all roots of unity by the Weil pairings.

The Weil-coordinate map $T\mapsto [a_T]$ is Galois equivariant as a map into $F_\infty^\times/F_\infty^{\times n}$, by functoriality of the Weil and Kummer pairings. At every sufficiently large $p$, a single adelic element acts by $2I$ on all $E[p^m]$, by the open image theorem in the non-CM or CM Cartan group over the fixed endomorphism field. For any representative $a$ of a nonzero coordinate, $\sigma(a)/a^2=b^n$ for some $b\in F_\infty^\times$. Thus $nh(b)\le3h(a)$. If $b$ were a root of unity then $h(a)=h(\sigma a)=2h(a)$, making $a$ a root of unity and its class zero. The stated height gap for $b$ gives the lower bound in (2).

For clarity, the full-order claim follows from the translation image and not from the house estimate. In the non-CM case and the inert CM case R2754 gives full image $E[n]$ on the absolute Galois group of the full torsion field, after any fixed necessary CM base extension prime to $p$. For the split CM case, R2762 gives full image by pairing the two conjugate full-order components of the rational class. The image over $F_\infty$ itself contains the full image obtained on any such enlarged base. The Weil pairing with a primitive $T$ then has order exactly $n$.

Estimate (2) concerns the radicals themselves, unlike the height bound for a point on a number-field splitting orbit. The remaining logarithmic factor is on the upper side; even the linear lower and upper scales would require comparing their constants to force a nonzero class to disappear.

## Sources

- [R2746, the original scalar argument on non-CM Weil radicals](../notes/2026-12-12-a-uniform-quadratic-height-gap-for-every-nonzero-usual-sha-class-on-one-fixed-totally-split-field.md).
- [R2754, full image over the torsion field](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md); [R2762, rational CM classes at split primes](../notes/2026-12-12-both-cm-components-of-rational-usual-classes-and-almost-quadratic-heights-in-solvable-splitting-fields.md).
- [R2774, the supremum-norm successive-minima bound for integers spanning any number field](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md).
- P. Habegger, [*Small height and infinite nonabelian extensions*](https://arxiv.org/abs/1109.5859); F. Amoroso and U. Zannier, *A relative Dobrowolski lower bound over abelian extensions*, Annali della Scuola Normale Superiore di Pisa **29** (2000), 711–727.
