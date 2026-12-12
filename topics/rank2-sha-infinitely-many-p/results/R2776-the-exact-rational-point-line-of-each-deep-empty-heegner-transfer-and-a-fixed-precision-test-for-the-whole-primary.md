# R2776 — The exact rational point line of each deep empty Heegner transfer and a fixed-precision test for the whole primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-exact-rational-point-line-of-each-deep-empty-heegner-transfer-and-a-fixed-precision-test-for-the-whole-primary.md)。以下保留全部证明正文。

# The exact rational point line of each deep empty Heegner transfer and a fixed-precision test for the whole primary

Use $K=\mathbf Q(\sqrt{-3})$, the original $A:y^2=x^3+225$, companion $B:y^2=x^3+2025$ with $Q=(-9,36)$, reference $C:y^2=x^3+25$, and the positive-orientation empty-conductor class $b_\ell$ on either sign of [the crossed reciprocity theorem](../notes/2026-12-12-an-empty-conductor-heegner-class-on-the-original-curve-and-a-lossless-crossed-finite-to-singular-reciprocity-law.md). Take a sufficiently large study prime $p$ of either type, one unramified CM slot $O$, and
$$
        t_p=\log_p|\Sha(A/\mathbf Q)[p^\infty]|\in\mathbf Z_{\ge0}\cup\{\infty\}.
$$
Take any $a\ge1$, $H\ge2a$, and good inert $\ell\equiv-1\bmod120p^H$ with $Q\bmod\ell$ nonzero in $B(\mathbf F_\ell)/p$. Use the same fixed old level and exclusions as for the empty class. Let $P_1,P_2$ be independent rational points of index prime to these $p$. Write $r_v$ for rational finite evaluation on their plane at an inert $v=-1\bmod p^a$, in a primitive coordinate of $A(\mathbf F_v)/p^a$. The CM-slot finite coordinate over $K_v$ agrees up to a unit after scalar extension. Valuations in $O/p^a$ are capped at $a$.

1. If $t_p$ is finite, $a>t_p$, and $r_\ell$ is nonzero modulo $p$ on the point plane, **each** signed $b_\ell\bmod p^a$ generates the following submodule of the original point plane:
$$
          p^{t_p/2}(O/p^a)
                 \big(r_\ell(P_2)P_1-r_\ell(P_1)P_2\big).                \tag{1}
$$
In particular two choices of deep switches with complementary rational point rows generate $p^{t_p/2}$ times the full original rational point plane at this precision. Such switches exist at every sufficiently large depth by the independent Kummer rows for $A$ and $B$.
2. If $t_p=\infty$, each $b_\ell$ as above vanishes globally modulo $p^{\lceil a/2\rceil}$. No test on its unknown global Selmer directions or on the $\ell$-row of the point plane is required.
3. Consequently the usual primary for the original curve is finite exactly when some **fixed** precision $p^j$ has a nonzero $b_\ell\bmod p^j$ for arbitrarily large switch depths $H$ with the stated reference test. In the finite case the least such $j$ is $1+t_p/2$, and there are successful switches on both signs at every sufficiently large depth. This criterion still requires nonvanishing at infinitely many distinct study primes to solve the main problem.

## The full order-$p^a$ probe

Fix a further inert $q\ne\ell$, $q\equiv-1\bmod120$, with $p^a\Vert q+1$, $Q\bmod q$ nonzero modulo $p$ and the exchanged residual $x_q$ nonzero at $\ell$. The last condition is equivalent to the finite row of $x_\ell$ being nonzero at $q$ in the presence of the two $Q$ tests, by the two-place Tate sum in the crossed reciprocity theorem. We claim
$$
 \min\big(a,\,2v_p(\operatorname{loc}_{q,f} b_\ell)\big)
    =\min\left(a,\ t_p+2v_p\det
       \begin{pmatrix}r_q(P_1)&r_q(P_2)\\ r_\ell(P_1)&r_\ell(P_2)\end{pmatrix}
             \right).                                                   \tag{2}
$$
The left side is the valuation of the finite old $A$ slot at $q$, equivalently its scalar evaluation on $\operatorname{Fr}_{q}^2$. An old CM unit change of coordinates does not change it.

Use the full $G_q=C_{p^a}$ with $X=\sigma-1$, $S=O[G_q]/N_q$. One can take the $\ell$ angle quotient of order $p^H$, or project onto any order at least $p^a$ before reducing the reading. Write $Y=\tau-1$, $R=O[G_q\times G_\ell]/(N_q,N_\ell)$. The integral two-inert table is $T=XYV$, with $V$ well-defined in $R$. We recall why the two full-norm-quotient comparisons used at degree $p$ in [the opposite-orientation theorem](../notes/2026-12-12-the-opposite-cm-orientations-on-an-inert-switch-read-the-original-single-inert-trace-index-in-both-steinberg-signs.md) apply at these general depths.

First, the single $C$ transverse complex over $S$ has residual size one; the residual local lines and their parity are independent of angular depth by [transverse alternation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) and the same proof for the reference curve. The alternating differential of size one is zero, so its degree-one module is free of rank one, also after finite coefficient reduction. The full exchanged trace $T_C$ is a generator. To see its residue, project the permutation coefficients to the degree-$p$ angular quotient, and also project the norm quotients. Multiplication by the generator difference commutes with both projections. The trace of the full-orbit kernel sum to degree $p$ is exactly the old degree-$p$ kernel sum. Its primitive class reduces modulo $(p,X)$ to the line of $x_q$, which is nonzero by $Q\bmod q$. This proves the generator assertion by Nakayama and identifies the full trace's augmentation modulo $p$ with that same class. On changing the local line at $\ell$ the displayed $x_q$ is detected there, so the double transverse residual group on $C$ is zero. Thus its integral determinant is a unit at these depths. This uses the residual one-place duality argument, and no freeness from a single character at a larger order.

Second, the unramified local integral at each of the two inert primes on every nontrivial character there is $v/(v+1)^2$ in the Waldspurger normalization of the opposite-orientation theorem. These characters all have tame conductor exponent one, irrespective of their order. The fiber square gives $(v+1)^2$; the remaining moving scalar $v$ is a $p$-unit. The full-support interpolation, the integral CM factors $Z_D=XYu_DD_D$ for $D=A,C$, the reference unit just proved, regularity of $XY$ in $R$ and the normalizer reflection give exactly as there
$$
                     (VV^\dagger)=(D_A),\qquad V^\dagger=uV             \tag{3}
$$
with $u$ a signed group element in the second formula. The [two-place integral division theorem](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md) already treats arbitrary depths, including the capped value at $(X,Y)=(0,0)$ modulo $p^a$. It gives
$$
 \min(a,2v_p(V(0,0)))=\min(a,t_p+2v_p\det(r_q,r_\ell)).                \tag{4}
$$

## Passing from the angular row to the empty class

Use the actual signed positive $q$-orientation transfer at precision $p^{2a}$. Its $C$ slot is usual over the angular field and has zero corestriction. The unique global $X$-lift after Shapiro reduces to the transverse Selmer complex over $S/p^a$, by the argument of the crossed reciprocity theorem with this $S$. The local obstruction at $q$ belongs to $\ker(X:S/p^{2a}\to S/p^{2a})$. Its reduction modulo $p^a$ is zero: $X$ is regular in $S$ and $p^a/X\in S$ by the full norm polynomial. Thus $Xz\in p^{2a}S$ forces $z\in p^aS$. Flat lifting at the study prime and unramified lifting elsewhere work as in that proof. Write this reduced primitive class as $t(X)T_C$ in its free rank-one module. The residual reference row $x_q$ at $\ell$ is nonzero, hence the primitive $T_C$ local row there is a unit over $S/p^a$ by its reduction at the maximal ideal. Restoring the full array multiplies the primitive row by $X$.

On the other hand the positive toric reading on the **whole** $q$ group, reduced modulo $p^a$, is $X V(X,0)$ times a unit. This is the opposite-orientation toric calculation, with its passage to one individual orientation by the factor $1-\ell$. Both arguments are termwise in the $q$ labels, independently of their number. Projection of the toric old Frobenius line onto the $C$ slot is a unit uniformly on all labels at the fixed place. The identification
$$
               S/p^a\ \xrightarrow{\,X\,}\
                    X(O/p^a)[G_q]\subseteq (O/p^a)[G_q]
$$
is injective, including at this finite precision: the annihilator of $X$ in the full cyclic permutation ring over any coefficients consists exactly of multiples of its norm. Comparing the two arrays in the *full* group ring and then using this injection yields $(t(X))=(V(X,0))$ in $S/p^a$. In particular their augmentations have the same ideal in $O/p^a$. Evaluation of the primitive $T_C$ at $X=0$ has a unit singular $q$-coordinate: its reduction modulo $p$ is $x_q$ with its nonzero singular value, as checked above. The finite-to-singular identity (2) of the crossed reciprocity theorem at the full depth $p^a$ now identifies $(t(0))$ with the ideal of the old $A$ finite coordinate of $b_\ell$ at $q$. Combining with (4) proves (2). The argument uses injection into the full group ring; cancellation of $X$ inside the finite norm quotient would not be valid here.

## Global consequences of the finite rows

Suppose first $t_p<\infty$. The usual primary exponent on each base CM slot is at most $p^{t_p}$ by quadratic descent from $\mathbf Q$: multiplication by the CM element $\sqrt{-3}$ exchanges the two rational conjugation signs at odd $p\ne3$. The Kummer exact sequence shows that a base usual class at precision $p^H$ reduces to a true point class at precision $p^a$ once $H-a\ge t_p$, since the coefficient transition multiplies its Tate–Shafarevich image by $p^{H-a}$. If $a>t_p$ our class therefore belongs to the true two-point plane. It is strict at $\ell$ by the empty class theorem. A primitive $\ell$-row on that plane has kernel freely generated over $O/p^a$ by the vector in parentheses in (1).

Choose $q$ with residue rows on the point plane independent modulo $p$ from the $\ell$-row, with $Q\bmod q\ne0$, and with finite $x_\ell$-row nonzero at $q$. The [independent inert Frobenius tests](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md) supply them even with the prescribed exact depth: lift the fixed reflection to the desired rational congruence modulo $p^{a+1}$ and vary the independent Kummer evaluations on the three distinct residual curve modules. The reciprocity test gives $x_q(\ell)\ne0$. Then (2) says the $q$ value of $b_\ell$ has valuation exactly $t_p/2$, while the $q$ evaluation of the displayed kernel generator is a unit. This proves (1). If the $\ell$-row on the point plane is allowed to be zero, the bound in (2) still gives $b_\ell=0\bmod p^{t_p/2}$ at sufficiently high depths by the separation argument below, with the trivial bound interpreted in the usual way.

Here is the separation needed in the infinite case. Suppose the reduction of the global $b_\ell$ is nonzero at some precision $p^j$ with $j\le\lceil a/2\rceil$, and take $j$ minimal. Its image there comes from a nonzero residual class $\beta$ by the coefficient injection $A[p]\to A[p^j]$ on the slot, by the cohomology exact sequence and minimality. The injection is injective in global degree one since the preceding global invariants vanish. This argument needs no local condition on $\beta$ beyond avoiding its finite ramification in the next test. CM quadratic descent expresses such a slot as a scalar combination of rational residual classes: complex conjugation interchanges the two split slots, or is semilinear in the unramified quadratic coefficient field at inert $p$; multiplication by $\sqrt{-3}$ exchanges the two rational signs. Equivalently the underlying $H^1(K,A[p])$ is the sum of its rational sign and its $\sqrt{-3}$ multiple. This allows a nonzero finite value of $\beta$ on a rational inert-prime test. Prescribe also nonzero values of $Q$ on $B$ and $x_\ell$ on $C$, independently as above, and the same exact congruence at $p^a$. A nonzero scalar combination of rational $A$ classes can be tested by prescribing their finite evaluations on a rational basis. Thus there is an eligible $q$ for which the reduction of $b_\ell$ to $p^j$ has nonzero finite localization. At this quadratic local field the coefficient is already trivial modulo $p^a$, so the injection of a nonzero residual value multiplied by $p^{j-1}$ stays nonzero at precision $p^j$.

For $t_p=\infty$ equation (2) forces that same value to vanish modulo $p^{\lceil a/2\rceil}$, a contradiction. The separation proof also applies to $j\le t_p/2$ when $a>t_p$ is large and $t_p<\infty$, because then (2) forces every eligible $q$ valuation to be at least $t_p/2$ regardless of the determinant. Finally a primitive true $\ell$-row together with $Q\bmod\ell\ne0$ can be prescribed at every depth. Formula (1) and the zero bounds at smaller precisions give the fixed-precision equivalence and its least successful exponent. All point spans in (1) are on the original base slot and may be obtained using either switch sign separately. The remaining horizontal problem is a genuine nonzero bottom CM transfer at fixed precision for infinitely many different study primes.
