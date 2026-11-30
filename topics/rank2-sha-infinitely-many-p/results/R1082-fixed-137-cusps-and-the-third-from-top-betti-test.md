# The fixed 137 cusps and one third-from-top integral Betti test

**会话核验：2026-11-30。** 承接[双支整代数](R1082-integral-two-branch-algebra-and-primitive-complete-period-dual.md)、[真正 proper 格](R1082-proper-three-edge-heegner-primitivity-and-common-negative-twist.md)、[完整高度指数](R1082-exact-proper-polarization-and-common-heegner-index-at-p3.md)与[两位 Heegner 界](R1082-finite-two-digit-heegner-bound-at-the-wild-level-prime.md)。根核两组真实相对路径、非 Eisenstein compact-support lift、完整 Gauss 比、物理 λ 估值及四个原 Z_p 系数；独立非零保持开放。

Take the same subray and the positive-sign new proper module $M$ of (25)–(27) at the reference tame level 32, localized at the $E_1[p]$ system. One can take $\Phi=\mathbf Q_p$ in this proper Betti construction. Work with the positive eigenspace for Betti complex conjugation (the sign that evaluates the real winding for an even character). It is a free rank-one $R$-module inside $M$. Indeed the two eigenvalues on the spherical $E_1[p]$ Betti realization have one dimension each, and $N_0$ commutes with complex conjugation, so the integral graded Jordan proof of (26) gives one block of length $p-1$ on each Betti sign. Fix a cyclic generator $m$ of the positive line over $R$. The physical eigencohomology generator on that sign is $\eta_t=G_t(N_0)m$ after scalar extension.

On the actual curve $X_0(32p^3)$ use the two following **fixed rational cusp paths** (the second is a sum):
$$
        w_0=\{0,\infty\},\qquad
        w_{137}=\sum_{a=1}^{136}\left(\frac a{137}\right)
                            \{a/137,\infty\}.
 \tag{38}
$$
The paths are relative modular symbols. Evaluation on proper cohomology is taken through the unique non-Eisenstein lift to compactly supported cohomology. In the pair exact sequence, degree-zero cusp functions modulo constants are torsion-free and have Eisenstein good Hecke systems, even on the full $p$-power curve; localization cuts them out integrally. Thus compactly supported, ordinary, and proper cohomology coincide after localization. The cusp paths are evaluated through the integral relative pairing, with that compactly supported lift. This also agrees with normalized critical-value integrals: the cuspidal differential vanishes on the boundary in the relative de Rham realization, all maps commute with the good correspondences, and the localized lift is unique. One can equivalently apply the good projector to the *relative paths*: their boundaries then vanish integrally. No assumption on the $p$-part of arbitrary differences of cusp divisors is needed.

The denominator $\langle\eta_t,w_0\rangle$ is a unit. In fact reduction modulo $\lambda$ gives the nonzero positive old $E_1$ Betti eigengenerator up to a residue unit, through the sum of the two middle degeneracies. Each $\delta_j$ carries the oriented imaginary-axis path to the same path on $X_0(32)$, since it is $z\mapsto p^jz$. A fixed primitive positive elliptic cohomology generator evaluates nontrivially on that fixed path by $L(E_1,1)\ne0$; this fixed rational value on the localized sign has unit image for all sufficiently large $p$. For an integral formulation clear the fixed $32$-level boundary and elliptic-quotient indices first. The factor from the two middle vertices is 2.

Complex conjugation acts by $z\mapsto-\bar z$ on the upper half-plane model. The two sums (38) are both positive, since $\chi_{137}$ is even. Hence their ratio on $\eta_t$ equals their ratio on the holomorphic differential of $f'_t$ with any common normalization: project the holomorphic class to the positive sign and the two pairings are unchanged. The Fourier calculation for the full quadratic sum, including the zero at multiples of $137$, gives
$$
 \frac{\langle\eta_t,w_{137}\rangle}{\langle\eta_t,w_0\rangle}
           =\tau(\chi_{137})\,\frac{L(f_t,1)}{L(f'_t,1)} .
 \tag{39}
$$
Use the standard embedding \(\tau(\chi_{137})=\sqrt{137}\) with the same forward additive translations as (29); reversing the signs of $a$ fixes this Gauss sum. The common archimedean integral factor cancels. No equality of unknown periods is needed. Both sides are algebraic with the fixed Gauss normalization by modular symbols. With the proof of (32) their numerator has even physical valuation $2v_\lambda(H_L(x_t))$, at least two by (18), and is zero exactly when $H_L(x_t)$ is zero.

For each $j$ write $B_j=\langle N_0^jm,w_{137}\rangle\in\mathbf Z_p$. All these evaluations are in the **unramified** original coefficient ring, whereas $v_\lambda(p)=(p-1)/2$. The full monic polynomial of the $x_t$ reduces modulo $p$ to $X^{p-1}$. Polynomial division then gives, for large $p$ and every physical $t$,
$$
 G_t(X)\equiv X^{p-2}+x_t X^{p-3}
                +x_t^2 X^{p-4}+x_t^3 X^{p-5}\pmod{\lambda^4}.
 \tag{40}
$$
Indeed the elementary symmetric coefficients of the full polynomial below its leading term lie in $p\mathbf Z_p$, and $v_\lambda(x_t)=1$. Thus, if one of the four successive $B_j$ has nonzero reduction, the valuation of the full numerator is exactly the position $0,1,2,$ or $3$ of the first such coefficient in (40); terms with smaller positions divisible by $p$ cannot cancel it. In particular the first two vanish modulo $p$ without a bad-Sha hypothesis. If $B_{p-4}=0\bmod p$ then evenness forces the fourth coefficient $B_{p-5}$ to vanish modulo $p$ as well. We have the single exact test
$$
 B_{p-4}\ne0\bmod p
 \quad\Longleftrightarrow\quad
 v_\lambda(P_{+,t}(L))=1
 \quad\text{for every }t\ne0 .
 \tag{41}
$$
Equivalently the one normalized value on the left detects index one in the genuine negative Heegner line (32). By (33) a nonzero left hand side suffices for finiteness of the original usual $\Sha(E_{137}/\mathbf Q)[p^\infty]$ at this prime.

The class $N_0^{p-4}m\bmod p$ is explicitly in the third-from-bottom layer of the actual integral three-path cohomology: the highest grade was $i=j=p-2$, and $p-4$ steps lower it to $i=j=2$ with nonzero product of the consecutive $-i^2$. It therefore suffices to compute in the localized subfiltration of total fiber degree at most four. On the positive Betti and positive reversal signs this entire residual subfiltration has dimension three, with one generator at degrees $0,2,4$. The first two layers pair to zero with (38), so any lift of a nonzero generator of its last graded piece gives the same vanishing test. Changing the original cyclic generator $m$ multiplies the last graded value by a unit. The $p$ affine coordinates on each side, the central Iwahori edge, the whole good Hecke localization and all 136 cusp marks remain present in this statement. Reduction to a dimension-three localized cohomology does not identify the marked functional on its last quotient: the nonvanishing of (41) for infinitely many study primes is still open here.
