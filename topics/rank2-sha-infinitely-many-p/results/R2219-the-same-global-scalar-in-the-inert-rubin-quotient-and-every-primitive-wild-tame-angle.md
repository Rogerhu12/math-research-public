# R2219 — The same global scalar in the inert Rubin quotient and every primitive wild tame angle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-same-global-scalar-in-the-inert-rubin-quotient-and-every-primitive-wild-tame-angle.md)。以下保留全部证明正文。

# The same global scalar in the inert Rubin quotient and every primitive wild tame angle

Let $C=E_{225}$, $R=E_{5625}$, $K=\mathbf Q(\sqrt{-3})$, and use their actual scalar-five sections on $E_1:y^2=x^3+1$ in the common degree $D=360$. Write $s_C,s_R$ for these two sections in fixed real normalizations, with $s_R(0)=1$. Let $A_C,A_R$ be the initial scalars of the [exact global weight formula](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md) in these same normalizations. Choose $\tau_C^6=225$, $\tau_R^6=5625$ as positive real roots, $\Omega_j=\tau_j^{-1}\Omega_1$ and $f_C=f_R=90$. Set
$$
                 u=\tau_C/\tau_R,\qquad
                 \kappa=(A_C/A_R)u^{-1}.
$$
At every sufficiently large good inert $p$, choose one integral signed generator for $R$ and transport it to $C$ via the local CM isomorphism below. For this choice the quotient of the actual Rubin signed functions is exactly $\kappa$ times the square of their physical theta quotient on the entire principal weight disk. This is the same algebraic scalar as on the ordinary angular group. At every allowed tame angle the same scalar gives the ratio of the finite primitive Hecke values, at every positive even wild conductor.

## Transport of the signed generator and the two periods

Fix an embedding into $\overline{\mathbf Q}_p$ and write $K_p=\mathbf Q_{p^2}$. We have $u=1/\sqrt[3]{5}\in K_p^\times$ in every such embedding: cubing is bijective on $\mathbf F_p^\times$ and all cube roots of unity belong to $K_p$. The map
$$
        h:R\longrightarrow C,\qquad (x,y)\longmapsto(u^2x,u^3y)
$$
is an integral CM isomorphism over $K_p$ and $h^*\omega_C=u^{-1}\omega_R$ for $\omega_j=dx/(2y)$. Transport on $T_R^{-1}(1)$ to $T_C^{-1}(1)$ means the inverse of the dual pullback. In particular the functorial dual exponential of the transported class is the differential on $C$ whose pullback is the original differential on $R$.

Use [Burungale–Kobayashi–Ota, (2.5), (2.8)–(2.9), Definition 3.13 and Lemma 3.14](https://doi.org/10.1017/S147474802300021X). In (2.5) the scalar is the coefficient of the invariant differential. If the old coefficient is $a$, the new coefficient is $ua$. Equation (2.9) takes the same character-weighted sum of translates of these coefficients. Since $h$ is defined over $K_p$, it follows for every principal finite character $\xi$ that
$$
            \delta_{\xi^{-1},C}(h_* v)=u\,\delta_{\xi^{-1},R}(v).
                                                                    \tag{1}
$$
The transported signed line is the required one since it is cut out by vanishing on the same opposite parity of finite characters. Fix $v_R$ in the integral positive line as a generator, take $v_C=h_*v_R$, and take the Betti generators above. At a character of order $p^{2m-1}$, $m\ge1$, denote by $L_j(\xi)$ the finite complex primitive Hecke value occurring in Lemma 3.14, in the common orientation. Both characters are ramified at $2,3,5,p$. Thus omitting those Euler factors preserves the primitive value. The reference signed series $\mathscr L_R$ is a unit by the rank-zero value and BKO Corollary 4.11(i), outside fixed primes. Lemma 3.14 gives the equality of algebraic ratios
$$
 \frac{\mathscr L_C(\xi)}{\mathscr L_R(\xi)}
       =\frac{L_C(\xi)}{L_R(\xi)}
         \frac{\Omega_R}{\Omega_C}
         \frac{\delta_{\xi^{-1},R}(v_R)}{\delta_{\xi^{-1},C}(v_C)}
       =\frac{L_C(\xi)}{L_R(\xi)} .                                 \tag{2}
$$
Indeed $\Omega_R/\Omega_C=u$ in the chosen algebraic comparison of periods, and (1) supplies $u^{-1}$. This proves the cancellation at the level of values. Arbitrarily and independently chosen signed generators would retain the ratio of their two Iwasawa units.

## The old-vector constant and the conjugation phase

Write $\delta=\sqrt{-3}$, $r=p+1$, $T=K_p^1=\mu_r T_1$, $T_j=T\cap(1+p^j\mathcal O_{K,p})$. Use the common local Artin orientation in the [wild toric comparison](../notes/2026-12-08-the-original-supersingular-angular-quotient-at-wild-torsion-and-the-signed-iwasawa-degree.md). Let $g$ generate $T_1$. For $0\le i<r$, $6\mid i$, let $\theta_i$ be the character of $\mu_r$ with exponent $i$ and trivial principal part. Take $\xi$ of order $p^{2m-1}$ on $T_1$, trivial on $\mu_r$, and write $\eta=\theta_i\xi$, $\alpha=\xi(g)$. The tame characters descend through the ring class quotient since they kill the global units. The label may be simultaneously inverted on the Galois and torus sides if using opposite reciprocity.

The vector for $\eta$ uses $v=p^{-m}v_0$ on the norm orbit specified by its stabilizer character on $T_m$. The additional tame weight is trivial on this stabilizer. Its actual Weyl sum is
$$
       \sum_{t\in T/T_m}\eta(t)D_{tv}\phi_0,\qquad
       \left\|\sum_t\eta(t)D_{tv}\phi_0\right\|^2=rp^{m-1}.        \tag{3}
$$
These are the individual Weyl lifts, including the half-pairing in their stabilizer phase. Orthogonality of different labels and cancellation of the stabilizer phase by the character give (3) for every indicated $i$. At $2,5$ the twist is unramified and its induced norm-one torus character is trivial, since a Hilbert-90 preimage can be made a unit by a rational uniformizer. At $3$ the uniformizer $\delta$ can contribute the class $\delta/\bar\delta=-1$ at $p$, which $\eta$ kills. Thus each original old row keeps its own dyadic, ramified cubic and five-adic projectors. At good split places changes of an unramified character preserve the spherical test and its primitive Euler factor. At the inert study place the splitting characters and unit vacuum are the same for both curves, and so are (3) and the local correction $(1+p^{-1})^{-1}$. At infinity both use the weight-zero Gaussian. These local assertions also follow from [Yang, Lemmas 1.2 and 2.4, Corollary 2.14 and Theorem 2.15](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

Let $\Theta_j(\eta)$ be the resulting orbit sum of the Gaussian evaluations of $s_j$, including their rigidified multipliers. In the common real frame conjugation on a Weyl displacement sends $v$ to $-\bar v$. The possible sign on the point is immaterial since these sections are even and $\eta(-1)=1$. The norm is unchanged, and $t_*=-\bar v/v\in T$. In the complex conjugate of (3) the scalar is $\eta(t)^{-1}$. Changing variables to $a=t_*t^{-1}$ changes it to $\eta(a)\eta(t_*)^{-1}$. The representative-independence already proved includes the stabilizer phase when this change of variables crosses a chosen representative. Thus conjugation on each of the two real-normalized orbit evaluations acts by the *same* factor $\eta(t_*)^{-1}$. Fixed complex phases of the original old rows can instead be included in their original scalars before passing to $s_C,s_R$. In particular the quotient of the absolute squares of the two nonzero normalized orbit evaluations is their literal quotient squared.

The relative scalar in Yang's primitive-value formula is determined at the original positive Hermite weights, including the normalization of these two sections. More explicitly, denote by $J_j$ the constant in
$$
 L_K(\bar\phi_j^{\,2n+1},n+1)
       =J_j\,\frac{(4\pi_{\mathbf R})^n}{n!}\,
                         a_D^{-2n}(u^{(D)}_{j,n})^2
                  \qquad(6\mid n).
$$
Here $a_D=8\pi_{\mathbf R}s/\Omega_1$ and $s^2=15\sqrt3$. Equation (1) of the global weight formula gives $A_j=6(f_j/\Omega_j)J_j$. In the wild comparison only the common normalized vector at $p$ changes and both archimedean factors are the same ground state. The compact torus integral has the same measure in the two rows. Yang's formula with the spherical vectors away from the old places and $p$ keeps their actual primitive factors. Its remaining relative scalar is consequently
$$
                  \frac{J_C}{J_R}
                  =\frac{A_C}{A_R}\frac{\Omega_C}{\Omega_R}
                  =\kappa .                                        \tag{4}
$$
This also follows by dividing the formulas for the two rows at one common nonzero positive weight: the real Hermite normalization cancels and the norm of each fixed old row is exactly the one used in (3). No normalization by the vanishing central value of $C$ is involved. The ratio in (4) is real and positive because both finite central values at that weight are positive and both rows have the same real Hermite frame.

## All the tame components

Use the Teichmüller-linear parameter $w$ and invariant unit frame $e_*$ on the formal curve, put $s_0=w^r$, $e_i=w^i e_*$. For $j=C,R$ define $D_{i,j}\in\mathcal O[[Y]]$ by
$$
       \frac1r\sum_{\epsilon\in\mu_r}\epsilon^{-i}\rho(\epsilon)s_j
              =D_{i,j}(\rho(g)-1)e_i .
$$
The cyclicity for every $i$ is the [full angular module calculation](../notes/2026-12-10-the-first-wild-layer-at-a-prescribed-inert-tame-angle-and-the-original-hankel-ideal.md). Writing $t=\epsilon g^{-k}$ in (3) and using the conjugate action on displacement points gives precisely this tame projector, followed by the primitive Fourier functional at $\alpha$. The identification of a single Weyl displacement with its rigidified fiber value in the [complete Rubin ideal calculation](../notes/2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) takes place before summing in $t$. It therefore applies with these extra tame weights at every $m$.

For completeness, the resulting principal Fourier functional on the $i$th component is nonzero on its generator $e_i$. It is an eigenfunctional for $\rho(g)$ with eigenvalue $\alpha$, by the choice of the stabilizer norm. If it killed $e_i$ it would kill $D(\rho(g)-1)e_i$ for every bounded series by continuity, hence every section in that component. But the values of $s_0$ on the $p^{m-1}$ principal-orbit points are distinct: equality would identify their $w$ parameters up to $\mu_r$, contrary to their distinctness modulo the tame orbit. At these primitive points $w^i$ and the unit frame are nonzero. Polynomial interpolation in $s_0$ over the local splitting field thus gives a section supported on a single point of this finite evaluation, with nonzero reading. One can clear a common scalar denominator. Equivalently extend the finite span of the monomials to the splitting field after ordinary evaluation. This proves the assertion, also for $m=1$.

Consequently the two Fourier outputs have the same nonzero fiber factor times $D_{i,C}(\alpha-1)$ and $D_{i,R}(\alpha-1)$, respectively. Yang's formula with (4) gives for *every* permitted $i$ and $\xi$
$$
 L_C(\theta_i\xi)\,D_{i,R}(\alpha-1)^2
       =\kappa\, L_R(\theta_i\xi)\,D_{i,C}(\alpha-1)^2.             \tag{5}
$$
The equality is read through the algebraic projective comparison of the two primitive values, or after a common complex realization of the algebraic Fourier outputs. The individual ratios are asserted wherever their denominators are nonzero. More precisely each individual primitive value vanishes exactly when its own Fourier output vanishes, by the nonzero common fiber and the positive norm formula. Thus (5) also keeps the individual zero tests.

Every one of the two analytic functions $D_{i,C},D_{i,R}$ is nonzero for each of the indicated $i$. To see this without a first-layer lower bound, choose an auxiliary sufficiently large ordinary prime $q$ with $(q-1,r)=6$ and $q\nmid r$. These exist by Dirichlet: use $q\equiv7\bmod36$ and impose $q\equiv2\bmod\ell$ for each prime $\ell>3$ dividing $r$. In the progression $n\equiv i\bmod r$, $n\equiv0\bmod(q-1)$ we can take $v_q(n)$ tending to infinity. At $q$ the original trivial-tame unit moments for $R$ tend to its unit reference mass. The corresponding measure for $C$ is nonzero by the ordinary divisor theorem. If its central order is $a$, then its moment at a sufficiently small nonzero integer $n$ in the $q$-adic topology has valuation $a\,v_q(n)+O_q(1)$. The nonunit ball costs $O(q^n)$ in the unscaled physical moments at both curves, and the physical period is a unit. Hence both $u_{j,n}^{(D)}$ are nonzero on these sufficiently deep positive weights. If $D_{i,j}$ vanished identically, every derivative in $n\equiv i\bmod r$ would vanish, by the defining tame projector in the Lie parameter. This proves the claim. By Weierstrass preparation, at fixed $p,i$ each series has only finitely many zeros on the open disk. In particular (5) gives a meromorphic interpolation of the primitive actual Hecke quotients on every permitted tame angle and both primitive values are nonzero at all sufficiently high indicated conductors. This statement about nontrivial tame angles uses the finite primitive Hecke values directly.

Finally at $i=0$ the reference $D_{0,R}$ is a unit. Equations (2) and (5) hold at infinitely many distinct $\alpha$ of orders $p^{2m-1}$, with the Artin orientation chosen above. Multiplication by the unit denominators and Weierstrass preparation therefore give
$$
             \frac{\mathscr L_C(Y)}{\mathscr L_R(Y)}
                  =\kappa
                     \left(\frac{D_{0,C}(Y)}{D_{0,R}(Y)}\right)^2
                         \qquad\text{in }\mathcal O[[Y]].           \tag{6}
$$
Together with the ordinary quotient this gives one fixed algebraic scalar for both reduction types at all sufficiently large good primes. The center of the target unary branch vanishes. Its first derivative is the remaining local test for finiteness of the whole usual primary group.
