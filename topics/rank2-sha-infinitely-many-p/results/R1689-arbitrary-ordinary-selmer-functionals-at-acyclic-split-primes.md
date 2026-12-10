# R1689 — Arbitrary ordinary Selmer functionals at acyclic split primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md)。以下保留全部证明正文。

# Arbitrary ordinary Selmer functionals as second-lift obstructions at acyclic split conductors

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $K=\mathbf Q(\sqrt{-3})$. Use the sufficiently large study primes of [the single-orbit and twist calculation](../notes/2026-12-10-the-single-class-number-one-heegner-orbit-and-two-cyclic-derivatives-on-the-coefficient-225-curve.md). Fix $a\ge1$, $m=p^a$, $R=\mathbf Z/m$, $V=E[m]$, $S_a=\operatorname{Sel}_{m}(E/\mathbf Q)$. The ordinary Selmer group over $F$ is $S_a\oplus R T_-$ by its two signs, where $T_-$ is the Kummer class of a generator on the negative twist up to prime-to-$p$ index.

For **every** functional $l:S_a\to R$, including nonprimitive ones, there are infinitely many rational primes $q$ split in $F$ and $K$ with $q\equiv1\bmod m$ and Frobenius $-1$ on $V$, and a cyclic degree-$m$ ring class subfield $D/F$ at $q$, with the following properties. All places at $p$ and of bad reduction split completely in $D/F$. For $H=\ker(\operatorname{Res}_{D/F}E\to E)$ and $z=\sigma-1$,
$$
  \operatorname{Sel}_z(H/F)=S_a\oplus RT_-,\qquad
  z\operatorname{Sel}_{z^2}(H/F)=
                   \ker l\ \oplus\ (\operatorname{ann}_R l)T_- .    \tag{1}
$$
Here the letter $z$ on Selmer groups denotes coefficient projection. In the cochain normalization below the obstruction evaluated against $T_-$ on the whole positive group is $l$, including its precise order on short factors. One can take several such primes and add the functionals with the corresponding slope coefficients whenever at least one coefficient is a unit.

The construction uses the corrected cup-product primitive at split tame primes of Burungale and Tian, [*Notes on the p-converse to the Gross–Zagier and Kolyvagin theorem for odd p*, §§3.5.1–3.5.3](https://arxiv.org/pdf/2612.09147). We give the finite-level argument because the ordinary conditions, the possibly nonfree coefficients of the Selmer group and the simultaneous prescription are needed here. We use no automorphic lower bound or higher-rank converse.

## From the actual second kernel to a local invariant

At the two primes of $F$ over $q$, both $V$ and its Cartier dual have no invariants, and $H^1(F_v,V)=0$ by local duality and Euler characteristic. Thus the ramification imposes no switch on these coefficients. At unramified good places the diagonal kernel has the usual local condition, including the split places above $p$. At fixed bad places $D$ splits. These identifications give the first equality of (1). They follow also from the split trace sequence, since at good unramified places the local norm is onto and relative $H^1$ vanishes. The local conditions at the second level pull back to those at the first on the bottom kernel, and project onto them by the local point Kummer sequences.

Write $\chi:G_F\to R$ for the character of $D$ relative to $\sigma$. The kernel $H[z^2]$ has split coordinates $P+jQ$ with $P,Q\in V$. Indeed the cyclic relation gives $mQ=0$ and the trace gives $mP=0$ since $m$ is odd. With the generator convention fixed accordingly the second cochain for lifting $x$ satisfies $dy=-\chi\cup x$. It is globally soluble. The obstruction vanishes locally by the local lifts, and $\Sha^2(F,V)=0$ by Poitou–Tate and the central scalar argument. In detail a locally trivial degree-one class restricts to the trivial homomorphism over the division field by Chebotarev. Inflation from the division group gives zero by a central scalar differing from one by a unit.

For ordinary classes $x,d$, choose a global correction $y$ and local finite corrections $y_v$. Define
$$
          b_\chi(x,d)=\sum_v\operatorname{inv}_v e((y-y_v)\cup d)
                    \quad\text{in }m^{-1}\mathbf Z/\mathbf Z=R,
$$
using the Weil pairing $e$. Local self-duality and global reciprocity give independence of all choices, and Poitou–Tate identifies the left kernel with the classes having a finite lift. Indeed the bottom local differences can be removed by a global class exactly when they annihilate the whole dual Selmer group. The cochains used globally may ramify at further places. Their finite support of ramification suffices for this comparison. All local corrections can be taken additive in the character, by using unramified lifts off the fixed and new places, zero correction where $\chi$ is trivial, and a lift of a local coboundary above the new primes.

Choose $\theta$ with $d\theta=e(x\cup d)$, writing $d$ also for the test class when it is an argument. Such a primitive exists since the local cups vanish and the Brauer group injects into its localizations. Use finitely many fixed representatives and primitives for generators of the two signs before choosing $q$. Include all their ramified places and their conjugates among the places where the new extension must split. Then $e(y\cup d)-\chi\cup\theta$ is closed by the Leibniz rule. Reciprocity yields
$$
     b_\chi(x,d)=\sum_{v\mid q}\operatorname{inv}_v
                      \chi\cup(\theta-e(s_x\cup d)),                 \tag{2}
$$
where $x=ds_x$ locally, taking $y_v=\chi\cup s_x$. At split fixed places the correction is zero and at other good places the local expression is an unramified two-cocycle. The parenthesis in (2) is a closed unramified one-cochain, evaluated at Frobenius $g$ by
$$
              \theta(g)-e((\rho(g)-1)^{-1}x(g),d(g)).                 \tag{3}
$$
These calculations apply at both places separately.

The form is symmetric. To interchange $x,d$ add the one-cochain $g\mapsto e(x(g),d(g))$ to $\theta$, by expanding its differential. With $x(g)=(\rho(g)-1)s_x$ and $d(g)=(\rho(g)-1)s_d$, the difference in (3) vanishes by invariance of $e$ under $\rho(g)$ since $q\equiv1\bmod m$. Also $b_\chi(x^\iota,d^\iota)=-b_\chi(x,d)$ for reflection $\iota$ by naturality and $\chi^\iota=-\chi$. Consequently each sign is isotropic. On opposite signs the two local terms in (2) can be made identical by using sign representatives of the cocycles and projecting $\theta$ to the negative sign. This uses that $2$ is invertible. The character value on a tame inertia generator gives an invertible scalar in (2), which can be fixed by the choice of generator. Thus prescribing (3) for $x$ in the positive generators and $d=T_-$ suffices.

## Prescribing the functional at exactly the given modulus

Take $B=FK(E[m])$. The large-prime CM division image over $FK$ contains the scalar $-1$ and scalars with square distinct from one modulo $p$ by the Cartan image used in [the full finite evaluation argument](../notes/2026-12-10-all-prime-powers-of-the-rational-heegner-residue-and-one-alternating-scalar-through-the-entire-selmer-tower.md). Choose an initial lift $\gamma_0$ of $-1$ fixing $FK$ and also the radicals of order $m$ needed to ensure the indicated splitting. To justify the latter condition, for split places of $F$ take generators of the principal ideals and the ratios of each generator to its conjugate. Require Frobenius to fix an $m$th root of every ratio. Since $q$ splits and is $1\bmod m$, each ratio is then an $m$th power in the residue field. The degree-$m$ quotient of the split ring class group therefore kills these ideal classes. The other rational inert and ramified prime ideals already have prime-to-$p$ image. Over $FK(\mu_m)$ the CM division extension is abelian with trivial conjugation by the Cartan, whereas conjugation on the radical group has cyclotomic scalar weight two. Thus these extensions are disjoint over that base. The scalar $-1$ fixes $\mu_m$ and the required lift exists. The split ring class quotient exists by class number one and the local quotient $\mathbf F_q^\times$.

On $G_B$ the simultaneous translations of $S_a\oplus R T_-$ fill $\operatorname{Hom}_R(S_a\oplus R T_-,V)$ by the cited matrix-unit argument. It uses the full division group over $F$, including the Cartan interchange. We can also require the translating elements to fix the auxiliary radicals. Their translations have scalar weight two and the vector translations have weight one, so the images have no common quotient even on shorter factors.

First realize $\gamma_0$ at one prime outside the excluded set by Chebotarev, using the finite quotient recording all cocycles and primitives. Such a quotient exists by continuity with finite targets. Its normalized values (2) thus give an actual initial functional $l_0$ on $S_a$. Let $e_1,e_2$ be a symplectic basis of $V$ after fixing an identification of $\mu_m$ with the additive group of $R$. Choose two elements of $G_B$ as above, the first translating $x\in S_a$ by $f(x)e_1$ and $T_-$ by zero, the second translating only $T_-$ by $e_2$. On their commutator the vector values vanish, and the change in $\theta$ is $\pm f(x)$ by expanding its differential on this subgroup. Multiplying $\gamma_0$ by that commutator on the left therefore shifts (3) by $\pm f(x)$ with no change of the correction involving $s_x$. This leaves the cyclotomic and fixed splitting prescriptions unchanged. Normalize the inertia coordinate using the chosen place and primitive root at each new prime, so the two-term sum shifts by a fixed unit times $f$. Taking $f$ equal to the required unit multiple of $l-l_0$ and using Chebotarev again proves exact attainment.

Symmetry and the two isotropic signs now give (1). For distinct chosen primes a primitive linear combination of their characters defines a cyclic quotient of order $m$. Each possible new ramified place is still acyclic. The chosen cochains and (2) give the sum of the corresponding functionals. This proves the simultaneous assertion.
