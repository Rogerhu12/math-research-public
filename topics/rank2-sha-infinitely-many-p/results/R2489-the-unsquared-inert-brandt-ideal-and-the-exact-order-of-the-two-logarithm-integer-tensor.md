# R2489 — The unsquared inert Brandt ideal and the exact order of the two-logarithm integer tensor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-unsquared-inert-brandt-ideal-and-the-exact-order-of-the-two-logarithm-integer-tensor.md)。以下保留全部证明正文。

# The unsquared inert Brandt ideal and the exact order of the two-logarithm integer tensor

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large study prime $r$ of either type and two distinct good inert rational primes $q_1,q_2$ with
$$
            a=\min_i v_r(q_i+1)>0.
$$
Use the fixed bounded integer Brandt table $b_{EE}$ and the actual circle tensor
$$
             W_{EE}=\sum_{u,v} b_{EE}(u,v)(u\otimes v)
         \ \in C_{q_1}\otimes_{\mathbf Z} C_{q_2},\qquad
             C_q=\mathbf F_{q^2}^\times/\mathbf F_q^\times
$$
of [the two-type comparison](../notes/2026-12-11-both-study-prime-types-on-one-bounded-integer-brandt-table-and-the-absolute-factor-twenty-four.md). Write $d$ for the valuation up to $a$ of the determinant of the two rows of reductions of $P=(-6,3),Q=(6,21)$ in $E(\mathbf F_{q_i})/r^a$. These are cyclic groups of order $r^a$. Put $t_r=\log_r|\Sha(E/\mathbf Q)[r^\infty]|$ with value infinity for an infinite primary.

**Theorem.** At every such pair, without a depth threshold,
$$
                    v_r(\operatorname{ord} W_{EE})
                                 =(a-t_r-2d)_+.                    \tag{1}
$$
In particular, if the reductions are independent modulo $r$, the tensor has full $r$-part of its order exactly for trivial primary, and a nonzero $r$-part exactly when $a>t_r$. The valuation of the tensor coordinate truncated at $a$ can only be even or $a$. This removes the square-root loss on the entire pair, even when the true leading value is highly divisible.

## Any positive even number of inert factors

Use the notation $I,G_i,X_i,\nu_i,G',R,A$ of [integral division](../notes/2026-12-12-integral-division-at-inert-auxiliaries-and-the-exact-two-place-mixed-cm-moment-at-every-depth.md), with $|I|$ positive and even. Thus $R$ is the angular product group ring, $A=R/(\nu_i:i\in I)$, and extra regular split angular factors $G'$ are allowed. Use the same old definite quaternionic eigenvector as for $b_{EE}$, and let $\Theta$ be its unaveraged toric element on this product with all indicated conductor factors, using spherical neighbors at the inert primes. It has zero trace upon removing any inert factor: the full circle is the set of all neighbors and its Hecke eigenvalue is zero. This assertion can be made on the product of local circles before dividing by the common global unit action, whose order is a fixed unit at $r$. Hence
$$
                    \Theta=\left(\prod_{i\in I}X_i\right)F
$$
in the full group ring by the direct additive decomposition into constants and augmentation in each variable. The image of $F$ in $A$ is unique by regularity of the product there. Let $N$ be a minimal alternating matrix of the transverse complex, $P_N=\operatorname{Pf}N$, and $\iota$ inversion of all group coordinates. We claim
$$
                            (F)=(P_N P_N^\iota)\quad\text{in }A.    \tag{2}
$$

First we have the squared identity
$$
                   F^2=U(P_N P_N^\iota)^2,\qquad U\in A^\times,     \tag{3}
$$
allowing an unramified coefficient extension. To check the normalizations, every characteristic-zero character of $A$ is ramified at every inert factor. At a fully ramified character the unaveraged toric norm is the product of the two opposite marked central values times a fixed scalar and the product of the rational conductor primes. These are the [diagonal Waldspurger comparison](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md) and [the integral split comparison](../notes/2026-12-12-two-integral-euler-corrections-and-the-quaternionic-quadratic-moment-at-every-regular-conductor.md). The same local computation multiplies over the distinct places: each new inert circle contributes its own unaveraged neighbor factor, each split place its translated spherical factor, and the order-three global unit quotient is only taken once. In particular the varying factors are units at $r$ with no denominator $q_i+1$. The fixed scalar is a unit outside a fixed finite set. At a removed regular split factor $l$ insert the integral unit correction of the split comparison, namely $1+e_l(P_l^2/(lQ_l Q_l^\iota)-1)$ with $e_l$ the averaging idempotent and $P_l,Q_l$ the Hecke trace and CM Euler factors there. Integrality follows from divisibility of the numerator difference by $l-1$ and regularity of the denominator. There is no correction at an inert factor in this quotient.

The norm of $\Theta$ uses $\Theta^\iota$; inversion sends the vector to a fixed sign and translate of itself by the [rational normalizer argument](../notes/2026-12-12-one-rational-integer-moment-at-a-split-prime-for-the-entire-usual-primary-at-arbitrary-depth.md). At an inert prime the normalizer fixes the old torus vertex and takes the chosen neighbor to one in its transitive circle, so the same translate argument applies. Thus $\Theta^2$ equals a unit times $ZZ^\iota$ for the imprimitive CM element. Character evaluation verifies the identity in $A$, which is torsion-free. Divide by $(\prod X_i)^2$ using (4) of integral division and $X_i^\iota=-\sigma_i^{-1}X_i$. The [alternating transverse presentation](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) gives (3).

## Removing the square on the whole quotient

Fix any precision $r^n$, and let $J$ be the maximal ideal of $A/r^n$ with $J^h=0$. Write $m$ for the residual transverse dimension. Choose $L>(h+2)(m+1)$. Append sufficiently deep regular split angular variables $Y_j$ with the full alternating tangent span of the transverse presentation. Each generator can be sent to $1+Y_j$ in the polynomial algebra truncated above total degree $L$ over $A/r^n$, since the orders $r^b$ may have $b\ge n+\lfloor\log_r L\rfloor+1$. In this ring (3) becomes $F_{\rm new}^2=W^2$ after a finite unramified extension and taking the square root of the unit by Hensel, where $W$ is this unit root times the two new Pfaffians.

Modulo $J$ the initial total degree of $W$ is $m$, since each new Pfaffian has initial degree $m/2$ and the field polynomial ring is a domain. When $m=0$ this gives a unit. As $2m<L$, the leading forms of $F_{\rm new}$ and $W$ agree up to sign. Choose the sign with $F_{\rm new}+W$ of order $m$ modulo $J$. Their product with the difference vanishes. The [nilpotent cancellation argument](../notes/2026-12-12-an-unsquared-integral-toric-ideal-and-lossless-moments-at-all-regular-angular-conductors.md) works in total degree: multiplication by the nonzero leading form is injective on polynomials with coefficients in the vector space $J^i/J^{i+1}$. Thus induction puts the difference through degree $L-im$ in $J^i$. At $i=h$ its constant term is zero.

Setting all $Y_j=0$ in the divided toric element gives the old $F$ up to regular Hecke trace units. This follows first for $\Theta$, then by cancellation of $\prod X_i$ in the torsion-free norm quotient before reducing the coefficients. The transverse condition is unchanged upon removing the auxiliary variables, since the new angular characters have trivial local Frobenius at the inert places and the new split local complexes are acyclic upon projection. Minimality persists, and the Pfaffian ideals are independent of alternating bases by the congruence argument of integral cancellation. We get (2) modulo $r^n$, descending under faithful flatness. All $n$ give the integral ideal equality.

## Specializing to the integer tensor

Take $I=\{1,2\}$ with no regular factors. Each $X_i$ may now be sent to zero in $O/r^a$, since each norm augments to a multiple of $r^a$. The value of $F$ is the coefficient of $X_1X_2$ in the full element modulo $r^a$; the cyclic binomial relations allow taking degree at most one in each variable at this precision. These are exactly the two circle logarithms in $W_{EE}$ under any choices of generators, up to the fixed denominator-clearing unit and the common global unit multiplicity. The mixed coefficient is unaffected by translating the origins because both marginals vanish.

In (2) inversion becomes trivial at this augmentation, so the ideal is that of the transverse determinant. Its valuation is $\min(a,t_r+2d)$ by the two-place block calculation of integral division. The tensor group has $r$-part cyclic of order $r^a$. Subtracting that valuation from $a$ proves (1).

For example the union, over unrestricted inert pairs, of the sufficiently large prime supports of $\operatorname{ord} W_{EE}$ is exactly the set of finite usual primaries for this fixed curve. Indeed for a finite primary take $a>t_r$ and two inert primes with independent reduction rows, available by the [two inert row prescription](../notes/2026-12-08-the-two-diagonal-tables-and-the-mordell-weil-calibration-of-the-mixed-symbol-at-inert-primes.md): in either splitting type conjugation followed by independent translations of the two rational Kummer classes realizes arbitrary rows on the invariant residual line, and the cyclotomic action can be set to $-1$ at the chosen depth. Conversely (1) excludes any prime with infinite primary. Showing this union is infinite remains necessary.
