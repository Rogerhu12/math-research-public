# R2765 — One coefficient of a Siegel symbol in the rational Picard group and its simultaneous finite field tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-coefficient-of-a-siegel-symbol-in-the-rational-picard-group-and-its-simultaneous-finite-field-tests.md)。以下保留全部证明正文。

# One coefficient of a Siegel symbol in the rational Picard group and its simultaneous finite field tests

Let $E=389\mathrm a1$, $N=389$. Fix smoothing integers $c,d>1$ prime to $6N$ and congruent to $1$ modulo $N$. Fix a modular parametrization and $\xi\in\mathrm{SL}_2(\mathbf Z)$ whose real Manin symbol projects nontrivially to $E$. This is possible since the Manin symbols generate. Keep a fixed finite exceptional set of primes containing the primes of all fixed linear projections, smoothing factors and normalizations below and the exceptions in [R2761](../notes/2026-12-12-the-first-tame-derivative-of-the-global-kato-vector-is-a-rational-point-combination-at-every-prime-conductor.md).

Take an odd integer $n>1$ avoiding this set, a good prime $q\nmid cd$ with $n\mid q-1$ and a surjective index $\iota:(\mathbf Z/q)^\times\to\mathbf Z/n$. The construction will use the single integral symbol
$$
          {}_{c,d}z_{D,D}\in K_2(Y(D)),\qquad D=Nq n^2 ,
$$
with both marked coordinates at full level. We use a dual-number coefficient to retain the first $q$-derivative. The resulting class belongs to
$$
                         \operatorname{Pic}^0(E)/n=E(\mathbf Q)/n.     \tag{1}
$$
In particular it has zero Brauer component. It can be tested over a single finite field $\mathbf F_r$ without using rational point heights, $p$-adic logarithms or any Kato classes as input. The reader $r$ may be any good prime outside the fixed set and away from $Dcd$ with
$$
       r\equiv1\bmod q,\qquad
       E(\mathbf Q)/n\longrightarrow E(\mathbf F_r)/n
                              \ \text{an isomorphism}.              \tag{2}
$$
We will show that there is a positive density of such readers for each admissible pair and that unbounded prime support in the orders of the resulting points is equivalent to infinitely many finite usual primary groups on this fixed curve.

## Construction on the fixed old elliptic curve

Write $A=\mathbf Z/n$ and let $\mathcal D=A[\epsilon]/\epsilon^2$ with Galois action by the inverse of $1+\epsilon\,\iota(\sigma\bmod q)$. It is a rank-two $A$-module with a distinguished constant quotient and linear submodule, both trivial. Take the mod-$n$ Chern symbol on the full level, that is the cup of the two Kummer classes in $\mu_n^{\otimes2}$. Contract one factor with the dual of the primitive determinant root at level $n$. Use $\xi$ on the two markings and take trace down to $Y_1(N)$ **retaining** the determinant root at level $q$. In other words the initial trace has target $Y_1(N)\otimes\mathbf Q(\mu_q)$. By Shapiro, follow this by the coefficient homomorphism from the inverse regular module sending $\sigma_a$ to $1+\epsilon\iota(a)$. These are integral operations with no division by $q-1$. They give a class in
$$
                     H^2(Y_1(N),\mu_n\otimes\mathcal D).
$$

To use the fixed old projection, identify this group with $H^1$ of the geometric first cohomology with the same twist. More precisely use the Hochschild–Serre edge **modulo the constant part**: the geometric curve is affine so its $H^2$ vanishes, and the outgoing obstruction from $H^1$ of geometric $H^1$ is zero by cohomological dimension two at odd primes. Project geometric $H^1(1)$ to $E[n]$ by Manin–Drinfeld and the fixed quotient, with the fixed denominators inverted. Finally use
$$
 H^1(\mathbf Q,E[n]\otimes\mathcal D)
                 \simeq H^2(E,\mu_n\otimes\mathcal D)^- ,
$$
where minus denotes the negative eigenspace for $[-1]^*$ **on $E$**. This is again the edge: only geometric degree one has this sign, and the principal polarization identifies the coefficient with $E[n]$. Denote the resulting twisted class by $\mathscr C$. We will see that its image modulo $\epsilon$ is zero. Consequently it has a unique preimage
$$
                 \mathscr B_{q,n}\in H^2(E,\mu_n)^-
$$
under inclusion on the linear submodule: the possible kernel comes from $H^0(\mathbf Q,E[n])=0$. This last extraction is a cohomology operation, not an arbitrary splitting of the dual-number module.

## Comparison and the Picard assertion

Let $b=p^a\parallel n$, and use $\iota$ reduced modulo $b$ to orient the quotient of order $b$. Write $y'_q$ for R2761 in this orientation. Under the ordinary edge the claim is
$$
              \mathscr B_{q,n}\bmod b
                =u_p\prod_{\substack{\ell\mid n\\\ell\ne p}}
                          \frac{N_\ell}{\ell}\ y'_q,\qquad
                  N_\ell=\#E(\mathbf F_\ell),                       \tag{3}
$$
for a $p$-unit $u_p$. Only unit status is needed. In (3) no hypothesis on the other Euler factors is necessary.

Here are the comparisons with the actual symbol. Use [Kato, §§2.2, 6.6, 8.4, 8.7, 8.9–8.12, 9.7](https://www.numdam.org/item/AST_2004__295__117_0/) with $(k,r,r')=(2,1,1)$ and determinant-one $\xi$. As in [the composite-level construction](../notes/2026-12-11-one-motivic-symbol-at-composite-level-and-its-two-finite-field-points-for-the-full-horizontal-modulus.md), put $L=D/b$. Both $N$ and $q$ divide $L$ and its prime support is exactly that of $Nqn$. In (8.4.3) the powers of the elliptic marking vanish and only the inverse determinant trivialization remains. Its projection at $b$ is the required one, since $\zeta_b=\zeta_n^{n/b}$ under the determinant convention. Trace through full level $L$ with target retaining $\mathbf Q(\mu_q)$ is precisely the determinant-one case of §8.9 with $m=q$. Thus after old projection we obtain the finite coordinate of the actual smoothed Kato class at $q$, with all the extra primes of $n$ deleted from the $L$-series. Proposition 8.12 at $m'=m=q$ says that each extra $\ell\ne p$ contributes the operator
$$
                        1-(a_\ell/\ell)\sigma_\ell^{-1}
                              +\ell^{-1}\sigma_\ell^{-2}.
$$
There is no additional operator at $p$.

For clarity, the smoothed class on the even $p$-quotient differs from the real class of R2761 by a group-ring unit. In the explicit reciprocity formulas of Kato 6.6 and 9.7 the two smoothing factors in this weight have character values $c^2-c\chi(c)$ and $d^2-d\chi(d)$ up to simultaneous inversion convention. The Manin symbol supplies a fixed nonzero rational period ratio on the even line. Compare also [Burns–Kurihara–Sano, (2.1.2)–(2.1.5)](https://arxiv.org/pdf/1910.07404). The fixed omitted factor at $389$ is a unit by augmentation at the retained $p$. The smoothing factors have nonzero augmentations $c(c-1)$ and $d(d-1)$, also units. The comparison on cohomology, even at characters where the central value vanishes, follows by adjoining the cyclotomic $\mathbf Z_p$-extension. Indeed on each fixed tame character component the cyclotomic global first cohomology has rank one by Kato's weak Leopoldt theorem and Euler characteristic. The dual exponential is nonzero at all but finitely many finite twists by Rohrlich and reciprocity. Compare the two vectors over the fraction field on that component, clear denominators and evaluate at these twists, as in R2753. A nonzero power series cannot have infinitely many such zeros. The resulting equality descends integrally since on the full group ring both vectors belong to the kernel in a free two-term model, which embeds in the product of the rational components. Projecting out the cyclotomic variable costs no Euler factor because $p$ was included from the start.

The constant coefficient is therefore zero by R2761. In a product with a class of zero constant coefficient the linear coefficient only sees the augmentation of the multiplier. This proves (3), with the fixed period and smoothing conventions incorporated in $u_p$. R2761 makes the right side a rational point Kummer class. Under the negative edge on $E$ this is the image of its degree-zero divisor class by the étale Kummer sequence: the edge computes the differences of geometric $b$-division line bundles, which is exactly the point Kummer cocycle. Combining the components proves (1) and the vanishing of the Brauer projection.

## A single finite-field determination

For $r$ as in (2), choose a primitive $q$th root in $\mathbf F_r$. Perform the same Kummer cup of the two marked units, determinant contraction, trace and old projection on the good special fiber. The linear part of the coefficient trace is particularly simple: on the component indexed by $a$ relative to the chosen $q$th root, weight the trace by $\iota(a)$ in the Shapiro labeling. Changing the root adds a constant multiple of the constant trace, which is zero after projection. The determinant root at $n$ is the tautological one on the full curve, with no need to choose one in the ground field. The old elliptic output is
$$
                         B_{q,n,r}\in E(\mathbf F_r)/n
$$
by finite-field Kummer and Lang's theorem. The trace, cup and edge are compatible with the unramified restriction. Indeed the units extend away from the level and smoothing integers, and the compact modular curves and finite étale cusp divisors have good reduction there. Use smooth proper base change with the localization sequence at the cusps and the fixed old correspondences. Exclude finitely many primes of these correspondences in choosing $r$. Locally the dual-number extension is split since $r\equiv1\bmod q$, so taking the linear part commutes with restriction despite the possible presence of $E[n]$-invariants at $r$. It follows that $B_{q,n,r}$ is exactly the reduction of (1).

To realize (2), use the full division and joint point translation argument of R2745. Prescribe identity on $E[n]$ and an isomorphism on the two Kummer columns modulo $n$, component by component. All these extensions are unramified at $q$ by good reduction and $q\nmid n$, so imposing identity on $\mathbf Q(\mu_q)$ is independent by total ramification. Chebotarev gives positive density. At such a prime the unramified Kummer classes on the two columns form a basis of $H^1(\mathbf F_r,E[n])$, proving (2). In particular, writing in the basis of the reductions of $P_1,P_2$ gives the same coordinates in $(\mathbf Z/n)^2$ at every such reader with consistent labeling.

For example, when the cross factors are units, this one finite-field computation simultaneously reads the two rational-point coordinates in (3) at every prime power of $n$, up to the indicated units. More generally
$$
 \{p\text{ outside the fixed set}: p\mid\operatorname{ord} B_{q,n,r}
                    \ \text{for some admissible }q,n,r\}
   =\{p\text{ outside the fixed set}:|\Sha(E/\mathbf Q)[p^\infty]|<\infty\}.
$$
The forward direction follows from (3) and R2761. For the reverse direction use a single prime power $n=p^a$, take $a>h_p+e_p$ in R2761 (5), choose a nonzero oriented derivative there avoiding the fixed smoothing primes, and choose a reader as above. No cross factor remains. The open problem in this formulation is to prove unbounded prime support of the **orders**, not just unbounded orders at a fixed prime.
