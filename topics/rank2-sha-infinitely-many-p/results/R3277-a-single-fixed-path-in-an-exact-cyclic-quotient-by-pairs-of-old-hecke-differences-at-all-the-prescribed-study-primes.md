# R3277 — A single fixed path in an exact cyclic quotient by pairs of old Hecke differences at all the prescribed study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-single-fixed-path-in-an-exact-cyclic-quotient-by-pairs-of-old-hecke-differences-at-all-the-prescribed-study-primes.md)。以下保留全部证明正文。

# A single fixed path in an exact cyclic quotient by pairs of old Hecke differences at all the prescribed study primes

Fix $E:y^2=x^3+225$ and $N=\operatorname{cond}(E)$. Let $S$ be any nonempty finite set of sufficiently large split study primes, $a_p\ge2$, and
$$
              D=\prod_{p\in S}p^{a_p},\qquad
              s_p=\ell_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^{a_p}].
$$
Use a common pair $q,r$ at level $M=Nqr$ from the [simultaneous density theorem](../notes/2026-12-13-many-study-primes-share-one-double-steinberg-level-with-a-product-density-and-one-integral-winding-quotient.md). Excluding any fixed finite list of $q,r$ is harmless there.

We give an integral presentation with an exact cyclic target, using a single path class $w$, a lattice $L$ on the classical modular curve, and differences
$$
                 B_t=T_t-a_t(E),\qquad t\text{ prime},\quad t\nmid MD .
$$
No eigenform of varying level and no coefficient-field embedding occurs in the presentation. For every integer $b\ge1$ put
$$
       C_b=L\big/\left(D^b L+
                \sum_{t_1,\ldots,t_b}B_{t_1}\cdots B_{t_b}L\right).
                                                                         \tag{1}
$$
Then
$$
 \begin{split}
        C_b&\simeq\mathbf Z/D^b,\qquad
        \operatorname{ord}_{C_b}(w)
                     =\prod_{p\in S} p^{(b a_p-s_p)_+},\\
        \#(C_b/\mathbf Z w)&=\prod_{p\in S}p^{\min(b a_p,s_p)} .
 \end{split}                                                            \tag{2}
$$
In particular $C_2$ has order exactly $D^2$. The path class there is nonzero if and only if $s_p<2a_p$ for at least one of the prescribed primes. A nonzero class forces the whole original usual primary to be finite at a prime in the support of its order. In the other direction, for any finite primary one may take $a_p$ large enough for the strict inequality. At $b=2$ neither the group size nor the path depends on any auxiliary order of differentiation or on a bound for a Hecke congruence module.

## An integral path in the exact new lattice

Let $H=H_1(X_0(M),\mathbf Z)^+$, the complex-conjugation plus subgroup. In $H_\mathbf Q$ remove all systems whose primitive conductor has strictly smaller exponent at **some** prime dividing $N$. More precisely let $H_{\rm low}$ be the intersection of $H$ with their rational direct sum, including all degeneracy copies, and put $\overline H=H/H_{\rm low}$. This is a torsion-free lattice. The removed rational space can also be obtained by summing the two degeneracy transfers from level $M/v$ over $v\mid N$ and taking the rational span, by classical oldform theory. Write $L$ for the intersection of $\overline H$ with its rational subspace new at both $q$ and $r$ and with $W_q=W_r=W_N=-1$. One can impose newness by the two degeneracy pushforwards at each moving prime, modulo the same lower old space downstairs. Indeed on the old part the joint pushforward is injective over the rationals by adjointness to the old transfers and nondegeneracy of the polarization. Thus the lattice in (1) is defined by integral homology and fixed-level degeneracy conditions, independently of the path. It is saturated in $\overline H$.

Choose once and for all a good prime $j$ and an integral polynomial $P$ in finitely many fixed good Hecke operators, nonzero on $E$ and zero on every other primitive system of exact level $N$. Such a polynomial exists by strong multiplicity one and finiteness: for each other orbit choose a good prime distinguishing its eigenvalue from the rational one of $E$ and take the product of the corresponding integral minimal polynomials in those operators. Avoid all those primes in $q,r,S$, and exclude the prime divisors of $P(E)\#E(\mathbf F_j)$ from $S$. Define in $\overline H$
$$
     w=(1-W_N)(1-W_q)(1-W_r)\,
                        P\, (T_j-1-j)\{0,\infty\}.                      \tag{3}
$$
The expression is absolute before taking the quotient by the cusp boundary calculation in the [saturated winding theorem](../notes/2026-12-13-the-two-steinberg-congruence-factors-are-exactly-the-pairing-index-of-one-saturated-winding-line-on-the-classical-modular-curve.md). The Hecke polynomial and the initial path are fixed. Only the level and the three indicated Fricke operations use the moving data.

We verify $w\in L$ globally. After the lower old quotient, all constituents are primitive of level $N,Nq,Nr$ or $M$ before taking degeneracies. At level $N$ only $E$ can remain after $P$, and its central integral vanishes. For a one-prime constituent of level $Nv$ with $v=q$ or $r$, the sign restrictions at $N$ and $v$ force $W_{Nv}=+1$, hence functional-equation sign $-1$. These two involutions retain their primitive eigenvalues on every degeneracy to $M$ since the remaining prime is coprime to $Nv$. The central integral vanishes on both degeneracy copies, by substitution in the vertical path. Components of the other signs are killed by (3). These arguments apply also to conjugates and to the antiholomorphic parts. Thus (3) is in the rational double-new space and hence in its integral intersection. The construction uses no saturation of the Hecke orbit of the winding element.

## The old Hecke index on this lattice

At any $p\in S$ let $\mathbb T$ be the good Hecke algebra on $L\otimes\mathbf Z_p$ generated by the operators in (1), and $\mathfrak a$ the ideal generated by the differences there. In the finite product of completed local factors, every factor on which $\mathfrak a$ is proper must have all its residual traces equal to the original ones. Omitting finitely many primes from the good tests does not weaken this property, by Chebotarev and residual semisimplicity. Equivalently the algebra modulo $(p,\mathfrak a)$ is at most $\mathbf F_p$ because all generators become specified rational scalars.

There is exactly one such local factor. In characteristic zero on it the only double-new system with the required signs is the lift $g_p$ of the simultaneous theorem, with completion $\mathbf Q_p$. The old sign at $N$ is $-1$ since the two positive new places preserve the original global sign $+1$. No removed lower old constituent is in this residual factor by minimality of the residual conductor at $N$. The plus Betti part there has rank one by multiplicity one. It follows that this completed local lattice is precisely the saturated line of the winding theorem. In detail, localization by the residual good idempotent is an integral direct summand, commutes with the rational sign and new conditions, and kills $H_{\rm low}$ after extension to $\mathbf Z_p$. Taking the intersection with the rational line in that summand therefore gives the same lattice before and after passage to $\overline H$. The factors $P$ and $1-W_N$ in (3) act by units on the line and the remaining unnormalized sign factors contribute the unit four compared with the winding theorem. By the exact pairing index there and the simultaneous central value formula, the content of (3) in this lattice is $p^{s_p}$.

The ideal $\mathfrak a$ on this factor is exactly $(p^{a_p})$. Inclusion follows from the true lattice congruence. For equality take a tame element at $q$ with
$$
 \rho_{g_p}(\tau)=1+p^{a_p}R,\qquad R\bmod p\ne0,\qquad
                          \rho_E(\tau)=1 .
$$
Choose $\sigma$ with $\operatorname{tr}(\bar R\bar\rho_E(\sigma))\ne0$. The residual matrices span the whole matrix algebra, directly from the diagonal units and their products with the swapping involution. The two trace differences at $\tau\sigma$ and $\sigma$ differ by a quantity of exact valuation $a_p$. At least one therefore has exact valuation $a_p$. Chebotarev in the two representations modulo $p^{a_p+1}$ realizes that reading at a good prime away from $MD$. This proves equality. On every other local factor the differences generate the unit ideal.

## Exact order and the horizontal test

The sum of the images in (1) is $\mathfrak a^b L$ locally, since all good operators preserve $L$ and commute. The quotient at $p$ thus has one cyclic factor of order $p^{ba_p}$ and the image of the path has content $p^{s_p}$ capped at $p^{ba_p}$. Outside $S$ the term $D^b L$ kills the quotient. This proves (2). Although (1) uses all good primes to avoid any spectral cutoff, it is equivalently a finite sum by Noetherianity.

In particular the following statement would suffice for the original problem on split primes. For every finite deletion set there exist $D$ supported away from it as above and a simultaneous successful pair for which
$$
                   w\notin D^2 L+\sum_{t,u}B_t B_u L .                 \tag{4}
$$
Conversely infinitely many finite split primaries imply this statement even with any prescribed number of study primes in each test, by increasing the depth at one of them. The density result supplies the common levels without proving (4). Indeed if all selected primaries have positive corank, the parity bound gives $s_p\ge2a_p$ for each of them, so the same integral membership holds at every successful simultaneous level.
