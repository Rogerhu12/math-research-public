# R2390 — Full symmetric point fields of prescribed degree and polynomial root discriminant for every usual Selmer lift

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-symmetric-point-fields-of-prescribed-degree-and-polynomial-root-discriminant-for-every-usual-selmer-lift.md)。以下保留全部证明正文。

# Full symmetric point fields of prescribed degree and polynomial root discriminant for every usual Selmer lift

For $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$ let $y\in\operatorname{Sel}_n(E/\mathbf Q)$ be any usual finite lift at a product of powers of sufficiently large good split primes. There is a nontorsion point $Q$ over a field $D=k(Q)$ with **exact degree $d$ and normal closure group $S_d$ over the original ground field $k$**, in each of the following three settings.

| ground field | point Kummer class over $D$ | $d$ | upper bound for $\widehat h(Q)$ |
| --- | --- | --- | --- |
| $\mathbf Q$ | $y$ for multiplication by $n$ | $n^2$ | $\frac34\log d+O_E(1)$ |
| $\mathbf Q$ | the same full class $y$ | $n$ | $n(\frac34\log d+O_E(1))$ |
| $K$ | $[\alpha]\operatorname{pr}_{\bar\alpha}(y)$ for the one-sided CM isogeny $[\bar\alpha]$, $\alpha\bar\alpha=n$ | $n$ | $\frac34\log d+O_E(1)$ |

The finite point fields also satisfy a bound on their **absolute root discriminant**
$$
                         \log\operatorname{rd}(D)
                             \le\tfrac52\log d+O_E(1).                 \tag{1}
$$
These assertions include nonliftable finite classes, old-point lifts of zero and classes whose Weil–Châtelet order is smaller than $n$. In particular the second row requires no primitivity. The construction can prescribe one unramified prime with a $d$-cycle, another with a $(d-1)$-cycle, and one prime with a transposition in inertia, at three fixed good primes of the ground field.

For any finite list over the same ground field, one can make the normal closures jointly linearly disjoint, including for repeated levels and classes. If the list has length $t$ and largest indicated degree $d_*$, the logarithmic error in the height bounds and in (1) can be taken $O_E(\log(2td_*))$ for all entries (inside the parentheses in the second row). In particular the fields are genuine fixed-base fields even when joint permutation independence is imposed. After restriction to the field of all old divisions the resulting permutation group contains $\prod_i A_{d_i}$. For the full rational multiplication lifts, the joint normal closure of the fields of $[n_i]$-divisions of the $Q_i$ over that old field has center dual to **two copies** of $\langle z_i\rangle$, where $z_i$ are the rational Weil–Châtelet images. The degree of a tuple of arbitrary such divided points over the old field is $(\prod_i d_i)|\langle z_i\rangle|^2$.

[The preceding Arakelov construction](../notes/2026-12-12-small-point-representatives-over-the-original-ground-field-from-the-arakelov-slopes-of-the-actual-selmer-coverings.md) gives the three line bundles, their original ground fields, and logarithmic representative estimates by small sections of their actual integral Selmer coverings. We use a covering-radius bound instead of selecting a pencil. This allows exact residues, the discriminant estimate and independent full symmetric groups.

## The short section with specified residues

Use the notation of that construction. Over $k=\mathbf Q$ or $K$ let $\pi:C\to E$ be the actual isogeny covering. In the first and third rows take $\mathcal L=\pi^*\mathcal P$; in the second row take the descended obstruction-free degree-$n$ line bundle whose $n$th power is $\pi^*\mathcal P$ up to a degree-zero metrized base factor on the integral model. Existence of this bundle used only local solubility in the Brauer obstruction argument and does not require exact period $n$. Its height is $\widehat h(\pi P)/n$; in the other rows the height is $\widehat h(\pi P)$. Over one fixed good reduction Galois extension $k'/k$ the hermitian space $V'$ of integral sections is semistable with slope
$$
                  \mu_d=\tfrac14\log d+O_E(1)
$$
and self-intersection of the hermitian line on the relative curve is zero. By fixed trace descent, the original integral lattice $V$ satisfies $aV'\subseteq V\otimes\mathcal O_{k'}\subseteq V'$ for a fixed nonzero rational integer $a$.

For the real Minkowski lattice $\Lambda$ underlying $V$, with its Euclidean sum of archimedean $L^2$ norms, its Euclidean dual has minimum at least $c_E e^{\mu_d}$. In detail the trace pairing identifies this dual, up to the fixed different, the archimedean conjugation identification and fixed metric factors of the ground field, with the original dual section lattice. A fixed multiple of any one of its elements lies, after scalar extension, in the integral dual of $V'$, by the displayed trace inclusions. This dual is semistable of slope $-\mu_d$. Applying the line slope bound there gives the lower bound on the Euclidean norm of every nonzero dual vector. Banaszczyk's Euclidean transference theorem bounds the product of the covering radius and shortest dual length by an absolute constant times the real dimension. Thus the covering radius is at most $C_E d^{3/4}$ for all these lattices. For every coset modulo $bV$, $b$ a positive integer, there is an integral representative $s$ with
$$
                \max_\sigma\|s\|_{2,\sigma}\le C_E b d^{3/4}.         \tag{2}
$$
[W. Banaszczyk, *New bounds in some transference theorems in the geometry of numbers*, Math. Ann. 296 (1993).](https://doi.org/10.1007/BF01445125)

Choose three distinct good rational primes $\ell_0,\ell_1,\ell_2$ split completely in the fixed $k'$ and away from $a$ and $2$. At any selected place of $k$ above them the lattice $V$ is the whole good model section lattice. Reduction onto sections on the special fiber and its order-two neighborhood is surjective by positive degree and fiberwise $H^1=0$. Thus any conditions modulo these primes and their squares can be imposed on $V$ by ordinary reduction and the Chinese remainder theorem. Conditions at the other places above those rational primes can be left free.

We record why the residual sections needed below exist uniformly for large $d$. Over a finite field $\mathbf F_q$ a genus-one torsor has a rational point and can be identified with its Jacobian. Given any line bundle of degree $h$ on that curve, a closed prime divisor in its class amounts to a geometric point $x$ of exact degree $h$ whose Frobenius trace equals a specified point of $E(\mathbf F_q)$, using a rational origin. The trace endomorphism $1+\operatorname{Fr}+\cdots+\operatorname{Fr}^{h-1}$ is an isogeny and the identity $\operatorname{Fr}^h-1=(\operatorname{Fr}-1)\operatorname{Tr}$ makes the map onto $E(\mathbf F_q)$ from $E(\mathbf F_{q^h})$ surjective. Each fiber has size $\#E(\mathbf F_{q^h})/\#E(\mathbf F_q)$. The Weil bound shows this exceeds the sum of the point counts over the proper divisor subfields for all sufficiently large $h$, uniformly for $q\ge3$. Indeed the latter is $O(hq^{h/2})$ and the former is $\gg q^{h-1}$. One may also avoid the inverse images under $\pi$ of all points in those proper subfields when $h=d$, since $\deg\pi\le d^2$ and multiplying the smaller bound by $d^2$ still leaves the inequality for large $d$.

At $\ell_0$ prescribe one prime divisor of degree $d$, with its image under $\pi$ also of exact residue degree $d$. At $\ell_1$ prescribe the sum of one rational point and a prime divisor of degree $d-1$ in the remaining class. At $\ell_2$ prescribe twice a single rational point $P_0$ and a prime divisor of degree $d-2$ in the remaining class. These divisors are zero divisors of rational sections modulo the primes. For the last section choose its lift modulo $\ell_2^2$ so that its evaluation at a smooth integral lift of $P_0$ has valuation precisely one. This is possible because we can add $\ell_2$ times a residual section nonzero at $P_0$; positive degree $d\ge2$ on genus one is basepoint free. Take $b=\ell_0\ell_1\ell_2^2$ in (2).

The unramified reductions at the first two primes give elements on the $d$ geometric zeros of cycle types $(d)$ and $(d-1,1)$. At the third, in a uniform parameter at the chosen lift the constant term has valuation one and the linear coefficient vanishes modulo $\ell_2$, while the quadratic coefficient is a unit. Weierstrass preparation gives an Eisenstein quadratic for this residue disk; all other roots are unramified since they are simple. Thus inertia supplies a transposition. The first cycle makes the group transitive, and the second makes the stabilizer of its fixed letter transitive on all other letters. The group is primitive and the conjugates of a transposition generate $S_d$. The first reduction also separates all $\pi$-images, since the one degree-$d$ residual point maps to a degree-$d$ point. Therefore for any geometric zero $P$ of the integral section one has $k(P)=k(\pi P)$. The Kummer equality holds over that field itself. Its point $Q=\pi P$ is nontorsion since the full torsion field of this CM curve is solvable over $k$ and cannot contain a point field with nonsolvable normal closure. The arithmetic intersection bound of the preceding note for an irreducible zero divisor gives
$$
                      h_{\overline{\mathcal L}}(P)
                          \le\log\max_\sigma\|s\|_{2,\sigma}.          \tag{3}
$$
This proves the three point-height assertions.

## Bounding the field different by the derivative at a simple zero

After passing to $k'$ let $D'=k'(P)$. On the good model the relative derivative at this zero gives a nonzero integral element
$$
               ds(P)\in
        (\mathcal L\otimes\Omega^1_{\mathcal C/\mathcal O_{k'}})|_P .
$$
The differential is intrinsic: changing a frame adds to the derivative a multiple of the function value, which is zero at $P$. At every finite place the valuation of this section in the indicated line is at least the valuation of the relative field different of $D'/k'$. Here are local details even for a nonmaximal zero-divisor order. One may first extend the completion unramifiedly to include the residue fields and the residual point. In the smooth completed curve ring $\mathcal O[[x]]$ at this point, trivialize $\mathcal L$; divide any common power of the local base uniformizer out of the section, at the cost of only decreasing its derivative valuation. Weierstrass preparation writes the section as a unit times a monic polynomial $f(x)$ in that residue disk. The local field of the point is the field generated by its uniform parameter value $x(P)$: functions in the local ring evaluate there by their convergent power series in $x(P)$, and one may take $x$ defined on an étale local coordinate neighborhood after the unramified base change. The minimal polynomial $g$ of $x(P)$ divides $f$ integrally. Its derivative $g'(x(P))$ generates the different of the corresponding monogenic order and lies in the field different, by inclusion of trace codifferents. The derivative $f'(x(P))$ is an integral multiple of it. Thus the desired inequality holds after the unramified base change, and hence before it as well.

At the archimedean places the derivative norm at any zero satisfies
$$
                            \|ds(P)\|\le C_E d\|s\|_2.                \tag{4}
$$
Use the fixed flat metric on the complex elliptic curve, translated to any torsor, and the corresponding invariant differential metric. In a disk of radius $c_E/\sqrt d$ choose a holomorphic frame whose logarithmic norm vanishes to first order at the center and varies by $O_E(1)$ throughout the disk. Such frames follow from the translation-invariant curvature $d$ times normalized Haar measure, by subtracting a harmonic potential. The submean inequality bounds the local supremum on a half disk by $C_E\sqrt d\|s\|_2$ in this frame. Cauchy's estimate for the first derivative at the center proves (4). The vertical differential line of a smooth torsor under the good elliptic scheme is the pullback of the invariant differential line of the fixed elliptic curve. Its normalized degree on a point for the chosen metric is $O_E(1)$, regardless of the extension or torsor.

For a nonzero integral vector of a hermitian line the normalized sum of its finite vanishing orders times logarithmic residue cardinalities is its normalized degree plus the average of the logarithms of its archimedean norms. Apply this to the derivative. With the different inequality, (3) and (4), it gives
$$
  [D':\mathbf Q]^{-1}\log N_{D'/\mathbf Q}\mathfrak D_{D'/k'}
       \le 2\log\max_\sigma\|s\|_{2,\sigma}+\log d+O_E(1).
$$
Absolute root discriminant is nondecreasing on finite extensions. The discriminant tower formula, (2) and the fixed root discriminant of $k'$ prove
$$
                 \log\operatorname{rd}(D)
                  \le\tfrac52\log d+2\log b+O_E(1),                 \tag{5}
$$
giving (1) for fixed local primes.

## Independent fields and the two full multiplication slots

To obtain joint independence, keep $\ell_0,\ell_1$ fixed and choose the third rational prime for each new factor to be unramified in every previously chosen point field over every embedding. A prime that is unramified in the point fields is also unramified in their normal closures. The new inertia transposition acts trivially in their compositum but its conjugates normally generate $S_d$ on the new factor. Thus the entire new normal closure is linearly disjoint from the old compositum.

The choices of primes admit a uniform bound. Put $U=2td_*$, and restrict the third primes to $U^{10}<\ell<U^{11}$, split in $k'$ and outside the fixed exceptional set. The fixed-field prime number theorem for this splitting condition gives total logarithmic weight $\gg_E U^{11}$ for all sufficiently large $U$. If the preceding primes satisfy this bound, (5) gives $\log|\operatorname{disc}(D_j)|\ll_E d_*\log U$ for every preceding field, since $[D_j:\mathbf Q]\le[k:\mathbf Q]d_*$. Thus the total logarithmic weight of rational primes excluded by their discriminants is $O_E(td_*\log U)$, smaller than the available weight. Previously used primes can also be excluded explicitly. This establishes the choice by induction; adjusting a constant covers bounded $U$. The local finite-field count above is uniform for these moving primes. Substituting in (2),(3),(5) proves the simultaneous estimates.

For clarity consider the full multiplication rows with a finite list and denote the rational Weil–Châtelet images by $z_i$. Take $F_0=K^{\rm ab}$ with all divisions of all old $E(K)$-points adjoined as in [the center theorem](../notes/2026-12-12-the-center-and-the-degree-of-the-normal-closure-of-small-divided-points-recover-the-subgroup-of-usual-classes.md). The group of the joint undivided normal closure after adjoining $F_0$ contains $\prod_i A_{d_i}$: $F_0/\mathbf Q$ is solvable in the sense that its finite normal subextensions have bounded derived length, while the direct product of the alternating groups is perfect. This undivided group has trivial center and $2$-elementary abelianization. On $F_0$ the full original coefficient classes become torsion-valued characters. The center theorem shows that in one fixed slot their span is isomorphic to $Z=\langle z_i\rangle$, with all old characters removed. The other slot gives a second copy by conjugation. Their joint translation image has these two factors independently. For each $p$ the two components are stable and acted on by distinct scalar characters of $\operatorname{Gal}(\bar K/K)$; a scalar for which their difference is a $p$-adic unit projects any invariant subgroup onto its two components by subtracting the other scalar and dividing by that unit. This applies to the joint image in the two tuples even for varying thickness. Distinct $p$-parts separate automatically. Full coefficient torsion is rational over $F_0$, so the two-slot abelian character field has group dual to $Z\oplus Z$ and trivial intersection with the undivided permutation field.

The Kummer identity over $k(Q_i)$ then proves, as in the center theorem, that the entire joint normal closure of arbitrary $[n_i]$-division points over $F_0$ is the product of this abelian character field and the undivided normal field. Its center is exactly $(Z\oplus Z)^\vee$. Over any chosen tuple $(Q_i)$ the orbit of the divided tuple has size $|Z|^2$, from the faithful translations. The undivided tuple has orbit of size $\prod_i d_i$. This proves the stated degree formula. No uniform bound on those centers as thickness grows follows from the available discriminant estimate.
