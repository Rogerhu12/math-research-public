# R1529 — 两个固定MW纤维上的完整Robert数组与真实Kummer增广商

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-complete-robert-products-on-two-fixed-mordell-weil-division-fibres-and-their-augmentation-quotients.md)。以下保留全部证明正文。

# The complete Robert products on two fixed Mordell–Weil division fibres and their augmentation quotients

Let $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and $\mathcal O=\mathcal O_K$. Retain the actual conductor $\mathfrak f=(90)$, the orbit $\mathcal A$ of $648$ primitive old points, and an auxiliary split ideal $\lambda$ prime to $90$, of prime norm $s$, from [the fixed Hamilton realization of the Robert function](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). Use that same normalized Kato function $\theta={}_\lambda\theta_E\in K(E)^\times$, with
$$
                \operatorname{div}\theta=s[O]-\sum_{C\in E[\lambda]}[C].
$$
In particular its order at $O$ is $s-1$. All labels in $\mathcal A$ lie in $K(E[180])$. We can work throughout with the fixed Galois extension $M=K(E[180],E[\lambda])$ of $K$.

There exist two fixed $\mathcal O$-independent points $Q_1,Q_2\in E(K)$ with the following property. For every sufficiently large prime $p\equiv -1\bmod 360$ and every $n\ge1$, set
$$
 m=p^{2n},\qquad L_0=M(E[m]),\qquad L=L_0([m]^{-1}Q_1,[m]^{-1}Q_2).
$$
For **each** $i=1,2$ the whole array
$$
          \theta(A'+X),\qquad A'\in\mathcal A,\quad [m]X=Q_i,       \tag{1}
$$
is linearly independent over $\mathbf Z/m$ in $L^\times/L^{\times m}$, in multiplicative notation. There are $648m^2$ entries in each array. The independence assertion applies separately to the two arrays. Thus it applies to every nonzero integral coefficient array on one fibre, including those supported only on the primitive translates after a choice of division point. It also holds after scalar extension to $\mathcal O/m$.

## Two points and one detecting residue characteristic

Take $P_1=(4,17)$ and choose a rational point $P_2$ independent of $P_1$. The rank-two Mordell–Weil result for this curve ensures its existence. Rational independence gives $K$-independence by complex conjugation of a proposed $K$-relation, followed by rational independence for both rational coefficients. The construction of [the fixed Mordell–Weil endpoint](../notes/2026-12-09-a-fixed-mordell-weil-endpoint-for-the-two-complete-dyadic-primitives-and-their-first-cartier-denominator.md), or its cited prime-power marked reduction theorem at depth one, gives a fixed old mark $A\in\mathcal A$, a nonzero multiple $Q_1$ of $[\delta]P_1$, and a finite place $w$ of $M$ such that $Q_1\equiv -A\bmod w$. We have chosen the sign of the point accordingly. The residue characteristic $\ell$ can avoid any prescribed finite set since the lower bound $90p_0\mid\ell+1$ in that theorem has unbounded $p_0$. In particular take good reduction away from $90s$, all vertical divisors of $\theta$, and all bad primes of $M$. Let
$$
 D=\#E(k_w),\quad Q_2=Q_1+[D\delta]P_2,\qquad
 e_i=v_w\big(t(Q_i+A)\big)>0,\quad t=-x/y.
$$
The numbers $e_i$ are finite positive integers because $Q_i$ is nontorsion. Both points reduce to $-A$. They are independent over $\mathcal O$. Everywhere below exclude $p\mid \ell e_1e_2(s-1)$ and fixed primes of bad reduction or ramification.

## Translation Galois group

For such $p$ the prime is inert in $K$. The action of $\operatorname{Gal}(L_0/M)$ on $E[m]$ is the full group $(\mathcal O/m)^\times$. Indeed it is scalar by CM, and the local inertia at the study prime of $K$ already acts through all these units on the height-two CM formal group by Lubin–Tate theory. Base change to the fixed unramified completion of $M$ preserves that inertia image. For any $n$, restriction
$$
                 H^1(M,E[p])\longrightarrow H^1(L_0,E[p])
$$
is injective: the group $\operatorname{Gal}(L_0/M)$ is abelian and its central scalar $-1$ has $-1-1$ invertible on $E[p]$. Apply inflation-restriction and Sah's lemma.

The two Kummer classes of $Q_i$ are independent over $\mathcal O/p$ for all sufficiently large $p$. This follows by finite generation of $E(M)$ and by saturation of the rank-two $\mathcal O$-span up to a finite index in its rational span. Over $L_0$ their joint image on $E[p]^2$ is an additive subgroup stable under all $\mathbf F_{p^2}^\times$ and therefore a vector subspace over $\mathbf F_{p^2}$. A proper subspace would annihilate a nonzero linear combination of the two restricted Kummer classes, contradicting injectivity. The translation subgroup at level $m$ maps onto this image under reduction, since applying $[m/p]$ to an $m$-division point gives a $p$-division point. Nakayama's lemma for the finite $\mathbf Z/p^{2n}$-module gives
$$
                \operatorname{Gal}(L/L_0)=E[m]\times E[m].           \tag{2}
$$
Each factor acts by all translations on the corresponding division fibre and fixes the other fibre.

## The valuation matrix with every old mark

Since $m\equiv1\bmod90$, the $w$-adic formal group and invertibility of $[m]$ on it give a unique local point $X_i^*\in E(M_w)$ such that $[m]X_i^*=Q_i$ and $X_i^*\equiv-A\bmod w$. All $m$-division points of both $Q_i$ lie in $(L_0)_{w_0}$ for every $w_0$ above $w$ in $L_0$, so $w_0$ splits completely in $L/L_0$. These local extensions over $M_w$ are unramified by good reduction and $\ell\nmid m$. At a fixed compatible place of $L$ label the two fibres by $X_i^*+T$, $T\in E[m]$.

For $A'\in\mathcal A$, reduction of $A'+X_i^*+T$ lies in $E[\lambda]$ precisely when $T=0$ and $A'=A$. Indeed $A'-A$ has order dividing $90$, $T$ has $p$-power order, and the target has order dividing $s$; all three finite groups reduce injectively and have pairwise coprime orders. At the one surviving label,
$$
     [m](X_i^*+A)=Q_i+A,\qquad
     v_w\theta(A+X_i^*)=(s-1)e_i.                                 \tag{3}
$$
This uses the local unit multiplying $t^{s-1}$ at $O$ for the actual normalized $\theta$. We excluded its finitely many bad primes when choosing $w$. All other entries are units at this place.

Conjugating by (2) moves the single valuation to any chosen translation on the fibre. Conjugating further over $K$ runs through every $A'\in\mathcal A$, because $\mathcal A$ is the old Galois orbit, $\theta$ is defined over $K$, and each $Q_i$ is $K$-rational. The splitting fields in (2) are normal over $K$. Thus, for each fibre separately, we have $648m^2$ places with valuation matrix $(s-1)e_i$ times a permutation matrix. Reduction modulo $m$ proves (1). In particular the original $\chi=\bar\psi_p^{-1}$ coefficient twist can be retained in $\mathcal O/m$, with its actual unit value at each old and primitive $p$-label. A nonzero coordinate of the array with weights $j(g)\chi(g)$ or $\binom{j(g)}2\chi(g)$ is detected with exactly its order modulo the chosen coefficient modulus. For the native finite-layer formulas use the modulus and $j(g)$ of that layer, reducing (1) to the corresponding quotient of $\mathbf Z/m$; the old and primitive labels are identified by the CM ray parametrization. A projected scalar coordinate is retained whenever its coefficient array is nonzero in that scalar quotient.

There is a finite set of rational primes, independent of $p$ and $n$, supporting all the possible nonunit valuations of (1). Outside the bad reduction and vertical primes, a nonunit value forces $A'+X$ to reduce into $E[\lambda]$. Multiplication by $m$ then forces $Q_i$ to reduce into $E[90s]$. The nontorsion point $[90s]Q_i$ reduces to $O$ at only finitely many primes. This also deals with the residue characteristic $p$ itself away from those finitely many primes: reduction and multiplication still commute there. No injectivity assertion on $E[p]$ in characteristic $p$ is needed for this support bound.

## The actual Kummer extension in the first augmentation quotient

Fix one old mark, or use a fixed weighted sum over all old marks with at least one unit coefficient in $\mathcal O/m$. Over $M$ all the old marks are fixed. By (1), the span of these values for the $i$-th fibre is the permutation module on $[m]^{-1}Q_i$, integrally over $\mathbf Z/m$ for one mark, and after the indicated coefficient extension for a weighted sum. Use the tautological Galois action on the values and trivial action on the external coefficient ring in this assertion. Variable $p$-label weights can then be applied to the individual basis vectors.

Write $H_i=E[m]$, $S=\mathbf Z/m$, and $I$ for the augmentation ideal of $S[H_i]$. With a choice of one division point, this permutation module $F_i$ is free of rank one over $S[H_i]$. There is a canonical extension over $G_M$
$$
              0\longrightarrow E[m]\longrightarrow F_i/I^2 F_i
                         \longrightarrow S\longrightarrow0,        \tag{4}
$$
written over $S$ for the one-mark module. The first arrow is induced by $T\mapsto([T]-1)[X]$ for any point $X$ in the fibre. Changing $X$ changes this expression only by $I^2$. The class of (4) is exactly $\kappa_m(Q_i)$ with the convention $g\mapsto gX-X$. Indeed the lift $[X]$ of $1$ changes by $([gX-X]-1)[X]$ modulo $I^2$. Thus the Galois extension data of the two true points survive as first augmentation quotients of the original Robert evaluations on these respective fibres. One also has canonically $I^2F_i/I^3F_i=\operatorname{Sym}^2_S E[m]$: in two cyclic coordinates the relations $(1+Y)^m-1$ contribute no linear or quadratic term over $S$ because $m$ is odd.

For the single-fibre field $L_i=L_0([m]^{-1}Q_i)$, the ordinary norm of a weighted product of its translates is the full orbit product to the sum of the exponents. It therefore kills $IF_i$ (modulo powers for coefficient arrays modulo $m$). The norm through the joint field adds the degree of the other translation factor. Formula (4) retains an extension class which ordinary norm alone loses. In the underlying torsion construction the corresponding arguments are $A'+T$ with a genuine primitive torsion point $T$. In (1) they are $A'+X$ with $[m]X=Q_i$. The valuation certificate and the augmentation quotients give no equality of their second derivatives after descent. In particular they do not establish finiteness of the usual primary group of $E/\mathbf Q$ at an unbounded set of study primes.
