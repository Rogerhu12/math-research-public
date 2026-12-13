# R3101 — Sharp minimum splitting density in a family of degree prime-power fields and the exact size of the families attaining it

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-sharp-minimum-splitting-density-in-a-family-of-degree-prime-power-fields-and-the-exact-size-of-the-families-attaining-it.md)。以下保留全部证明正文。

# Sharp minimum splitting density in a family of degree prime-power fields and the exact size of the families attaining it

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and take the sufficiently large study primes of the [two quadratic halves](../notes/2026-12-13-the-two-quadratic-halves-of-the-actual-graph-have-identical-division-fields-at-the-study-places-and-a-global-intersection-of-exact-degree.md). Keep $F=K(\sqrt p)$, $N=p^b$, $C_b=F(A[\bar\pi^b])$, $R=\mathbf Z/N$, $w=\bar\psi\bmod N$. Use the **entire fiber of size $j_b$** at conductor exponent $2b$ in the [cyclic field count](../notes/2026-12-13-the-entire-usual-primary-at-every-precision-from-two-consecutive-conductor-counts-and-one-completion-of-a-cyclic-field.md). This fiber is specified by one completion, that of the unique field at this conductor which is Galois over $K$.

There are $j_b$ distinct $F$-isomorphism classes of degree $N$ fields $J/F$ obtained by taking a complement field in each of these cyclic extensions. Their relative discriminants coincide. In fact their local algebras over $F$ coincide at every prime over $30p$. At the place over $\pi$ each is totally ramified with discriminant exponent
$$
                          2\sum_{i=1}^b i\varphi(p^i).
$$
For $J,J'$ write $\delta(J,J')$ for the natural density of primes of **$F$** where their splitting types differ. A prime of $F$ is counted once, even when other primes above the same rational prime have a different behavior.

1. If the two normal closures intersect in degree $p^r$ over $C_b$, with $0\le r\le b$, then
$$
       \delta(J,J')=\frac{2}{p^{2r+2}}\sum_{i=0}^{b-r-1}p^{-3i}.         \tag{1}
$$
The empty sum is zero. For the actual square and nonsquare halves, $r=\min(b,k_p)$, with $k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]$. Thus they differ at some depth exactly in the finite usual primary case, and their limiting density of disagreements is then $2p^{-2k_p-2}/(1-p^{-3})$.
2. The smallest positive density in this family is **$2/N^2$**. This is also a lower bound for any two degree-$N$ number fields over a common number field having a positive splitting disagreement density. In every pair attaining the minimum in the present family, every disagreeing unramified prime splits completely in one field and has only factors of degree $p$ in the other. It has residue norm at least $(\sqrt N-1)^2$.
3. Among this entire fiber the largest size of a family with pairwise disagreement density exactly $2/N^2$ is
$$
          p^{1+r_1}\,|\Sha(A/\mathbf Q)[p]|,\qquad r_1\in\{0,1\},       \tag{2}
$$
where $p^{r_1}$ is the index of the usual residual localization of the $\bar\pi$ coefficient. There is also an exact test that removes both $r_1$ and all finite Sha corrections. Keep only those fields that occur in a compatible chain through arbitrarily high precisions, with the reduction maps below. For every $b$ the maximum in this subfamily is
$$
                 \boxed{\ p^{1+\operatorname{corank}_{\mathbf Z_p}
                              \Sha(A/\mathbf Q)[p^\infty]}\ }.          \tag{3}
$$
In particular the minimum positive density is always attained even in the latter family.

## The smaller fields and the local algebras

Write $V_b$ for the strict subgroup of $H^1(K,T_{\bar\pi}A/p^b)$ with the usual conditions away from $p$ and zero at both study places. The cited cyclic count identifies the full specified fiber with $V_b$ by normalizing the odd coordinate to the generator $z_b$ given by the quadratic difference. We may and do take the compatible generators of the two-half calculation, dividing by its common scalar units. Thus the classes over $F$ are given by
$$
                        f_x=z_b+x,\qquad x\in V_b,
$$
using restrictions, and the two actual half fields use $x=\pm y_b$ with the corresponding common normalization. Every class gives the affine action
$$
                t\longmapsto w(g)t+f_x(g)\quad(t\in R,\ g\in G_F)
$$
on choosing a cocycle. Its image is the full affine group since $w$ is onto and inertia over $\pi$ fills the translations. Surjectivity of $w$ follows from the two independent CM characters, as the quadratic extension is nontrivial on the first axis alone. The fixed field $J_x$ of a point stabilizer has degree $N$ over $F$ and normal closure the specified cyclic field over $C_b$. Changing representative translates the origin; all complements are conjugate by the central scalar argument for $H^1(R^\times,R)$. The distinct normal closures distinguish the $F$-isomorphism classes.

At all places over $30p$, the strict difference $x-x'$ vanishes locally, by definition at $p$ and by the old inertia calculation in the cyclic count at the other places. Thus the affine sets there are isomorphic, which gives equality of the local algebras. All other places are unramified. At the place above $\pi$, adjoining the unramified local coefficient field gives the totally ramified cyclic extension of the two-half calculation: the translation subgroup is regular and the coefficient character is unramified there. Discriminant exponent is unchanged by unramified base change. A character of order $p^i$ of the regular group has conductor exponent $2i$ by the computed breaks. The conductor-discriminant formula gives the claimed exponent.

## Frobenius statistics at all other places

Define $r$ by $\operatorname{ord}(x-x')=p^{b-r}$. The order is preserved on the absolute Galois group of $C_b$ by the scalar argument. Over $C_b$ the image of the pair of translation characters is exactly
$$
                     \{(v,v+d):v\in R,\ d\in p^rR\}.
$$
Indeed their difference has this image and the diagonal is filled already by inertia at $\pi$. Hence the relative intersection degree in (1) is $p^r$. For the two halves their difference is twice the normalized original class, giving the stated $r$.

The difference class is zero on reduction modulo $p^r$: inclusion of the latter coefficient via multiplication by $p^{b-r}$ is injective on cohomology by absence of residual invariants, and the resulting endomorphism kills the difference. We may therefore choose representatives agreeing modulo $p^r$. At a uniform element of the joint group, conditionally on the multiplier $u\in R^\times$, the translations are the displayed pair with $v,d$ uniform and independent in their respective groups. This follows by taking a coset of the joint translation image. Chebotarev applies to each splitting-type event since it is invariant under conjugation.

Put $h=\min(b,v_p(u-1))$. For a translation coordinate of valuation $s$ truncated at $b$, the cycle type depends exactly on $\min(h,s)$. If $s\ge h$, there is a fixed point and the action is conjugate to multiplication by $u$. If $s<h$, every orbit has length $p^{b-s}$: the displacement of the $m$th iterate is the first displacement times $\sum_{i=0}^{m-1}u^i$, whose valuation is $v_p(m)$ up to the needed precision since $p$ is odd and $u\equiv1\bmod p$. Distinct truncated values give distinct types.

There is no disagreement when $h\le r$ or $v\notin p^rR$. Otherwise the two translations divided by $p^r$ are independent uniforms modulo $p^{b-r}$. The probability that their valuations truncated at $h-r$ differ is
$$
                 1-(1-p^{-1})^2\sum_{i=0}^{h-r-1}p^{-2i}
                              -p^{-2(h-r)}
                      =\frac{2}{p+1}(1-p^{-2(h-r)}).
$$
Multiply by $p^{-r}$ and average using $\Pr(h\ge j)=1/\varphi(p^j)$ for $1\le j\le b$. Expanding $1-p^{-2(h-r)}$ into successive geometric differences gives precisely (1).

At $r=b-1$ the only possible disagreements have $u=1$ and one translation zero, the other of order $p$. For a good prime $\mathfrak q$ of $F$, this multiplier one forces $p^b\mid\#A(k_{\mathfrak q})$ since the corresponding CM torsion line is fixed. Hasse gives the residue-norm bound. The primes over $30p$ were already treated.

For the absolute lower bound, on any common normal closure the difference of the two permutation characters is an integral virtual character of dimension zero. If it is zero then its values on all powers recover identical cycle types. Otherwise its squared norm is at least two, since one nonzero irreducible constituent with coefficient $1$ or $-1$ alone cannot have dimension zero. It is supported on the disagreements and bounded in absolute value by $N$. Chebotarev gives the sharp lower bound.

## How many fields can realize all the minimum distances?

Formula (1) is strictly decreasing in $r$ until it reaches zero. Thus a family of pairwise minimum positive density corresponds exactly to distinct elements of one coset of $V_b[p]$. The latter group identifies with $V_1$ via coefficient inclusion. Indeed on global cohomology there are no residual invariants, so the long exact coefficient sequence identifies the killed subgroup this way. At the two study places the local inclusions are injective by non-anomalous reduction and connected inertia. At the old bad primes local cohomology vanishes, and at the remaining primes away from $p$ inertia acts trivially, so that the unramified condition is detected on the smaller coefficient. This proves (2) by the strict-group count at precision one.

Reducing an affine action modulo $p^a$ for $a\le b$ gives the smaller field in this construction, up to $F$-isomorphism. Equivalently take the subfield corresponding to the blocks modulo $p^a$ in the transitive affine set. These blocks are intrinsic: a block containing zero is a subgroup of the regular cyclic translations, which have a unique subgroup of each such index. The compatible odd normalizations make this reduction exactly $V_b\to V_a$.

The inverse limit of the $V_b$ is the integral strict group in $H^1(K,T_{\bar\pi}A)$; this follows from continuous cohomology with finite coefficients, or directly by lifting compatible cocycles and using the local kernels. It is free of rank
$$
                 d=1+\operatorname{corank}_{\mathbf Z_p}
                              \Sha(A/\mathbf Q)[p^\infty].
$$
Indeed the compact usual group has rank $2+\operatorname{corank}\Sha[p^\infty]$ by Kummer and the CM decomposition. Its localization has rank one since a nontorsion rational point has nonzero connected logarithm. The strict kernel is saturated because the target local line is torsion free. More explicitly the kernel of reduction of this integral strict group at depth $b$ is its $p^b$ multiple: divisibility in global cohomology follows by the coefficient sequence, the strict localizations remain zero upon division, and at good places off $p$ the inertia homomorphism group has no torsion. The old bad groups vanish. Thus the fields at depth $b$ extending indefinitely are parametrized by a free rank-$d$ module over $R$. Arbitrarily long lifts suffice by finiteness at every level. Its subgroup killed by $p$ has size $p^d$, proving (3) and attainment.

The original problem requires, for instance, that infinitely many distinct study primes have only $p$ indefinitely extendible fields in a largest such family. The universal lower bound on a single positive density does not give that upper bound on the family size.
