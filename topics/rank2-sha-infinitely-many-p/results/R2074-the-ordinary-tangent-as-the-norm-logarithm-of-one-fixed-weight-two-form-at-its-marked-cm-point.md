# R2074 — The ordinary tangent as the norm logarithm of one fixed weight-two form at its marked CM point

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md)。以下保留全部证明正文。

# The ordinary tangent as the norm logarithm of one fixed weight-two form at its marked CM point

Let $C=s_{225}$, $D=\sigma^{90}x^{43}y$, $e=270$, and let $H$ be the symmetrized finite Weyl coefficient of [the original weight-two form](../notes/2026-12-11-a-weight-two-theta-series-and-the-original-tangent-on-its-fixed-zero-divisor.md). At the chosen cusp write $Q=q^{1/e}$. Absorb the fixed phase $e^{\pi i Na/e}$ from the translation $\sigma=e\tau-1/2$ in the finite coefficient $H(a)$. Then $H(a)=H(\bar a)$ and this phase is included whenever the argument of $H$ changes. The fixed holomorphic weight-two cusp form is
$$
       g(Q)=\sum_{a\in\mathcal O_K} H(a)\bar a Q^{Na}
           =\sum_a H(a)a Q^{Na}.
$$
We use the fine tame cover and original marked point $P_0$ above $Y_0^2=-1728$. Set $L=p-1$ for a good split prime $p=\pi\rho$, with $\pi$ connected and $\rho=\bar\pi$ a local unit. The ordinary measure $\nu_C$ and its scalar $A_p=\int\log(z^L)d\nu_C(z)/\log(1+p)$ have the normalization of [the second-difference lattice](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Fix the embedding and arithmetic CM generator consistently with that measure. For the final marked comparison take the split ray on which $\pi,\rho$ act trivially on the entire tame level, the finite phase, and the chosen marking and multiplier. This contains the split rational primes of a fixed ray class splitting field, after a fixed finite exclusion. All Fourier identities before that comparison allow arbitrary good split $p$ and transport the old table explicitly.

## A fixed abelian primitive and the exact two-dimensional ordinary return

Use the cusp $Q$ and put $\Theta=Q\,d/dQ=e\theta_q$; on modular forms this means the Katz differential with the ordinary unit-root splitting, whose $q$-expansion is this operator. For an old coefficient table $H'$ put
$$
 J_{H'}(Q)=\sum_{a\ne0}H'(a)a^{-1}Q^{Na},\qquad
 g_{H'}(Q)=\sum_aH'(a)\bar a Q^{Na},\qquad
 H'_\lambda(a)=H'(\lambda a).
$$
The exact equality $dJ_{H'}=g_{H'}\,dQ/Q$ follows from $Na/a=\bar a$. Thus $J_{H'}$ is the cusp-normalized abelian primitive of a fixed holomorphic differential. The finite list of old tables accounts for every $\pi$ and every old gcd stratum. At the original cusp the analytic weight-zero ordinary row is
$$
 b_H(d,Q)=\sum_{\pi\nmid a}H(a)a^{-1}(a^L)^d Q^{Na},
 \qquad b_H(0,Q)=J_H(Q)-\pi^{-1}J_{H_\pi}(Q^p).                    \tag{1}
$$
The right side is first an identity of cusp germs over $K_{\mathfrak p}$. Its normalized ordinary continuation on the marked cover is the limit of the positive weight rows divided by $A^d$, $A=E_{p-1}$, exactly as in [the transverse derivative](../notes/2026-12-11-the-ordinary-logarithmic-derivative-on-the-full-marked-hasse-polynomial-family-and-its-transverse-double-zero.md). Its differential is $g_H\,dQ/Q-\pi^{-1}V_p^*(g_{H_\pi}\,dQ/Q)$, equivalently the coefficient $g_H-\rho\,g_{H_\pi}(Q^p)$. Formula (1) fixes the primitive constants at the cusp. The formula for the differential is global on the ordinary canonical branch; evaluating a cusp power series at a complex CM nome in the $p$-adic field is unnecessary.

With the coefficient extractor $U_p\sum c_jQ^j=\sum c_{pj}Q^j$, the exact Fourier identity is
$$
 U_p b_H(d)=\rho^{-1}(\rho^L)^d b_{H_\rho}(d).
$$
Indeed $\pi\nmid a$ and $p\mid Na$ imply $a=\rho b$ with $\pi\nmid b$. If $f$ is the order of $\rho$ acting on the periodic table, this implies
$$
 \begin{split}
  (U_p^f-\rho^{-f})b_H(0)&=0,\\
  (U_p^f-\rho^{-f})\dot b_H(0)
       &= f\rho^{-f}\frac{\log(\rho^L)}{\log(1+p)}b_H(0),
 \end{split}                                                       \tag{2}
$$
where the dot means $\partial_d/\log(1+p)$ and the identities use the cusp expansion before multiplication by $A^{-d}$. The off-diagonal number is nonzero: $\rho^L$ is a principal unit and if its logarithm vanished it would be a root of unity, which contradicts its absolute norm. The right-hand vector is nonzero, as its one-sheet expansion at the mark starts at order seven. More precisely its order-six differentiated term is a fixed nonzero multiple of $u_6(C)\overline{u_7(D)}$ times a unit Euler factor by the transverse calculation. This identifies which jet detects (2).

## Depleting both CM primes with their original phases

Write
$$
 \begin{split}
  c_H(d)&=\sum_{\pi\nmid a}H(a)\bar a(a^L)^d Q^{Na}=\Theta b_H(d),\\
  a_H(d)&=\sum_{\pi\nmid a}H(a)a(a^L)^d Q^{Na}.
 \end{split}                                                       \tag{3}
$$
In the first equality $\Theta$ acts on the unnormalized cusp expansion. Positive integral approximants give the ordinary evaluations of these forms in weight $2+dL$. For the first row one applies $\Theta$ to a weight-$dL$ form. For the second row one uses the genuine positive harmonic weight $1+dL$. In both cases depleting at $\rho$ gives
$$
 c_H^{[p]}(d)=c_H(d)-\pi(\rho^L)^dV_pc_{H_\rho}(d),\qquad
 a_H^{[p]}(d)=a_H(d)-\rho(\rho^L)^dV_pa_{H_\rho}(d).                \tag{4}
$$
The square brackets now mean $p\nmid Na$. Thus every coefficient remaining in these rows is a $p$-unit norm. All these identities are valid prior to specialization to a single character.

We describe the evaluation in (4). On the fixed split ray $H_\pi=H_\rho=H$. At the canonical ordinary lift of the original CM point, $E[\pi]$ is the canonical subgroup, and the quotient by this subgroup is identified with $E$ by $[\pi]$. The full old marking is unchanged by this identification by choice of the ray. If $\omega$ is its fixed Néron generator and $\omega'$ the quotient generator in $V_p$, the Tate-curve convention $V_pf(Q)=f(Q^p)$ requires $\varphi^*\omega'=p\omega$. Since $[\pi]^*\omega=\pi\omega$, one gets $\omega'=\rho\omega$. Consequently at this marked point $V_p$ on a weight $w$ vector multiplies its value by $\rho^{-w}$. For the interpolated powers the same formula follows on dense positive integer weights and by continuity with principal branches. This uses the canonical $p$-level point over the fixed complex-multiplication point. Choosing an unrelated complex lift above it could change the subgroup and the old marking.

The positive row in (3) vanishes at $P_0$ for every $d$. For the original un-depleted $1+dL$ harmonic row, the first Mehler orientation gives the value proportional to $u_0(C)\overline{u_{1+dL}(D)}=0$. Take unbounded positive integers approaching $d$ in weight, using the same $A$-frame on the mark. The $\pi$-nonunits go to zero in the cusp expansion, so the genuine limiting singly depleted row also has value zero. Alternatively apply the two Euler degeneracies at a fixed positive integer weight before passage to the limit. Now (4) gives
$$
 a_H^{[p]}(d)(P_0)=0,\qquad
 c_H^{[p]}(d)(P_0)=(1-\pi/\rho^2)c_H(d)(P_0).                       \tag{5}
$$
The second scalar is always a local unit because $v_{\mathfrak p}(\pi)=1$. In the first identity the actual second-depletion factor is $1-1/\rho$. Either equality holds after evaluating each side in the same $A^{-d}$ frame. The first is a whole identity of weights.

Here is the conversion from the negative row to the scalar, with all fixed old changes shown. Write $k_{\rm KS}(0)dv$ for the Kodaira–Spencer image of the square of the chosen frame, so $\Theta$ on the value of a form that vanishes at the mark has the value $e\,\partial_v/k_{\rm KS}(0)$. Write $s=\eta^4$. For $r=dL-1$ the residue identity of the Jacobi-row note is
$$
 P_r(Y_0)=-\tfrac16 k_{\rm KS}(0)s(P_0)^{1-dL/2}\,\partial_v f_r(0).
$$
Each row $f_r$ vanishes at the mark by its negative Mehler orientation. Accordingly differentiation in $v$ of the weight trivializer gives zero there. Taking increasing positive native approximants as in the transverse note proves
$$
    [A^{-d}c_H(d)](P_0)=\varkappa\,\mathfrak B(d,Y_0),\qquad
          \varkappa=-\frac{6e}{k_{\rm KS}(0)^2s(P_0)}.               \tag{6}
$$
In particular $\varkappa$ is fixed, algebraic and nonzero; its only exceptional primes are fixed. The same local derivative in the $Q$-coordinate on the fine cover accounts for the factor $e$.

## One cyclotomic spectral logarithm

Define the norm-weight family at the cusp by
$$
     G_H(d)=\sum_{p\nmid Na} H(a)\bar a\big((Na)^L\big)^d Q^{Na}.
$$
At positive integers it is $\Theta^{dL}g^{[p]}$, with $g^{[p]}=(1-\rho V_p)(1-\pi V_p)g$ on the split ray. Its weight is $2+2dL$, and its weight-zero-parameter trivializer is $A^{-2d}$. To define the weight derivative at the marked point one can first work with the two-variable torus $(a^L,\bar a^L)$ on the doubly depleted ordinary expansion. At nonnegative integer weights in either variable the coefficients are $\bar a\,a^{jL}\bar a^{kL}$. If $j\ge k$, this is obtained by $\Theta^{kL}$ from the harmonically typed row $\bar a a^{(j-k)L}$, and if $j<k$ it is obtained by $\Theta^{jL}$ from the other orientation and its old conjugate. Each has total weight $2+(j+k)L$. Normalizing by $A^{-(j+k)}$ gives the same integral ordinary functions in weight coordinates, as follows directly from the Fourier expansion principle on a fixed ordinary affine: finite differences in the first and second parameters insert $a^L/A-1$ and $\bar a^L/A-1$. Both are in $p\mathcal O_p[[Q]]$ on the $p$-unit support. The $q$-expansion principle gives coefficients in $p^{m+n}$ after $m,n$ differences, and Mahler interpolation gives the two-variable germ. Equivalently apply this argument just to the three one-parameter cusp families, then differentiate. At the common origin their second weight is the same ordinary weight-two section $g^{[p]}$.

Termwise $\log((Na)^L)=\log(a^L)+\log(\bar a^L)$. Since the norm-unit support and the whole old table are invariant under $a\mapsto\bar a$, the second summand after this substitution is the positive row in (3). Normalization introduces $-2\log A$ on the diagonal and one $-\log A$ in each summand. Hence on the ordinary affine, with fixed old Hodge frame, there is an exact equality of first derivatives:
$$
       \partial_d\{A^{-2d}G_H(d)\}_{d=0}=
       \partial_d\{A^{-d}c_H^{[p]}(d)\}_{d=0}
            +\partial_d\{A^{-d}a_H^{[p]}(d)\}_{d=0}.                 \tag{7}
$$
Combining (5), (6) and the exact ordinary normalization of the transverse note gives the marked identity
$$
 \boxed{\quad
 \frac{\partial_d[A^{-2d}\Theta^{dL}g^{[p]}](P_0)|_{d=0}}{\log(1+p)}
       =(1-\pi/\rho^2)\,\varkappa\, (c_0/c_1)\,A_p .\quad}           \tag{8}
$$
The left side takes the analytic ordinary interpolation of the displayed positive integer powers. It is the spectral logarithm of the integer norm indices of **one fixed holomorphic weight-two form**. It is independent of the derivative of a weight-frame change at this mark, because $g^{[p]}(P_0)=0$. The other torus direction vanishes identically at the mark, rather than being assumed to have zero contribution.

There is a separate direct check at positive integer $k$ for all four terms of the $p$-depletion:
$$
 (\Theta^k g^{[p]})(P_0)=
  \left(1-\rho^{-1}(\pi/\rho)^k\right)
  \left(1-\pi\rho^{-2}(\pi/\rho)^k\right)(\Theta^k g)(P_0).         \tag{9}
$$
This follows from $\Theta V_p=pV_p\Theta$ and the weight $2+2k$ in (5). Both Euler factors are retained at finite $k$. Thus no pole from an inverse reference has been used at the mark. A nonzero value in (8) suffices for the original usual group to be finite. The nonzero Jordan return (2) alone reads a higher transverse jet; it does not settle the value in (8).

## Exact separation of both weight variables on the marked elliptic curve

There is a simultaneous version of (8) which also supplies a unit for the whole norm-weight line. Take the actual even reference $V=s_{5625}/s_{5625}(0)$ with $u_0(V)=1$, and use the same fixed Hermitian denominator $h_0$ for the two Weyl tables $H_C,H_V$. In this paragraph choose the split ray sufficiently strong that $\pi$ is the CM Frobenius of $E_1$, is one on the old level, and the fixed sextic twists and all coefficient markings split. Write $\Phi_{S}(j,k)$ for the value at $P_0$ of the normalized two-variable form with original table $H_S$, $S=C,V$, coefficient
$$
  {\bf1}_{p\nmid Na}\,H_S(a)\,a^{jL}\bar a^{kL+1}
$$
and Hasse factor $A^{-(j+k)}$. We prove, for $j,k\in\mathbf Z_p$,
$$
  \Phi_S(j,k)=\Phi_S(j,0)\,J_p(k),\qquad
  J_p(k)=\frac{\Phi_V(0,k)}{\Phi_V(0,0)}
           \in 1+p\mathcal O_p\langle k\rangle .                     \tag{10}
$$
In particular the alternative reference in (10) is an actual *unit* everywhere on this weight disk.

For the computation before depletion put $u=jL$, $v=kL+1$ at nonnegative integer parameters, $r=\min(u,v)$ and $s_1=|u-v|$. Since $u\equiv0$, $v\equiv1\bmod6$, one always has $s_1>0$. The un-depleted form is the $r$th differential of the genuine harmonic form $F_{s_1,H_S}$, using conjugation of the summation variable for $u<v$. Its two positive harmonic cases have a common scale at the CM point. Let $\tau_0=i/(2\cdot90\sqrt3)$, $c=\pi_{\bf R}90/\mathscr A$, and take the constants $\omega_0,\kappa,\kappa'$ from the fixed harmonic formula. Here $\pi_{\bf R}$ denotes the positive real circle constant. The Cayley expansion of a weight $s_1+1$ form satisfies
$$
 (1-ct)^{-s_1-1} F_{s_1}\left(
       \frac{\tau_0-\bar\tau_0 ct}{1-ct}\right)=
 \sum_{r\ge0}\frac{(-4\pi_{\bf R}\Im(\tau_0)c)^r}{r!}
                   (\delta_{s_1+1}^rF_{s_1})(\tau_0)t^r .
$$
This follows by successive differentiation, using the weight increment two in the Maass–Shimura operator. The hexagonal fundamental area is $\mathscr A=|\omega_0|^2\sqrt3/2$. Consequently
$$
            -4\pi_{\bf R}\Im(\tau_0)c=\kappa\kappa'.
$$
Applying the two actual Mehler orientations in the weight-two note now gives in both cases
$$
  (\delta_{s_1+1}^rF_{s_1,H_S})(\tau_0)
    =h_0^{-1}(\kappa')^{-u}\kappa^{-v}
                       u_u(S)\overline{u_v(D)}.                      \tag{11}
$$
For $u<v$ the first orientation has the denominator $\kappa^{v-u}(\kappa\kappa')^u$. For $u>v$ the second orientation supplies an additional $(\kappa/\kappa')^{u-v}$ in the numerator; the resulting denominator is $(\kappa')^{u-v}(\kappa\kappa')^v$. The two copies of $r!$ cancel. In the algebraic frame the conversion from complex values is a power of the same period for the total weight $u+v+1$. Thus it is common to $S=C,V$ and separates between $u$ and $v$. The ordinary Katz value in that frame agrees with the algebraic Maass–Shimura value. Indeed the iterated operator is obtained from the Gauss–Manin derivative followed by projection using the Hodge complement on its symmetric power. At this ordinary CM point the complement in both comparisons is the eigenspace for the opposite CM embedding. The factor $e$ in $\Theta=e\theta_q$ is precisely the change from $\sigma=e\tau-1/2$ to the $\tau$ variable used in (11). For this CM comparison see [Mori's and Katz's differential-operator comparison in Brakočević, introduction and §5](https://arxiv.org/abs/1007.5124).

The two removal terms before specializing the differential at $P_0$ have scalars $\pi^u\rho^v$ and $\rho^u\pi^v$ and the doubly removed intersection has their product. The weight of each term is $u+v+1$. Hence at the marked point, where $V_p$ contributes $\rho^{-(u+v+1)}$, (11) is multiplied by the two separated factors
$$
  \left(1-\rho^{-1}(\pi/\rho)^u\right)
  \left(1-\rho^{-1}(\pi/\rho)^v\right) .                             \tag{12}
$$
This recovers (9) at $u=k,\ v=k+1$. The Hasse factor $A(P_0)^{-(j+k)}$ is likewise separated. Equations (11)–(12) imply the identity without division
$$
   \Phi_S(j,k)\Phi_V(0,0)=\Phi_S(j,0)\Phi_V(0,k)
$$
for all nonnegative integer $j,k$. The integral two-variable interpolation preceding (7) extends it to the full indicated disk.

We verify the denominator in (10). At $j=k=0$ the original value before depletion for the reference is a fixed nonzero algebraic number proportional to $u_0(V)\overline{u_1(D)}=-1$. The second factor of (12) is a unit. For the first, if $\rho\equiv1\bmod p$, then $a_p(E_1)=\pi+\rho\equiv1\bmod p$. For sufficiently large $p$ the Hasse bound forces $a_p=1$, whence $\#E_1(\mathbf F_p)=p$. This is impossible because the rational point $(-1,0)$ gives nontrivial two-torsion at every such $p$. Therefore $\Phi_V(0,0)$ is a unit after the fixed exclusions. The integral order-$m$ differences in either variable are in $p^m$; their Mahler sums show that $\Phi_V(j,k)$ is congruent to this constant modulo $p$ as a restricted power series. This proves (10) and exhibits the outer variable as a true integral unit on the entire indicated disk.

Finally use (5)–(6) with $S=C,V$ and their common calibrations. Along $k=0$ the normalized marked values are the same fixed multiplier times the old moment transforms, including the same varying weight frame. The formula for $V$ follows by exactly the positive raw-weight limit used for $C$, now retaining its nonzero mass. Combining with (10) yields
$$
 \frac{\Phi_C(d,d)}{\Phi_V(d,d)}
    =\frac{\Phi_C(d,0)}{\Phi_V(d,0)}
    =\frac{\int_{\mathbf Z_p^\times}(x^L)^d\,d\nu_C(x)}
           {\int_{\mathbf Z_p^\times}(x^L)^d\,d\nu_V(x)}
       \qquad(d\in\mathbf Z_p).                                      \tag{13}
$$
The two modular forms on the diagonal are the norm derivatives of two fixed weight-two forms with the same odd $D$. In particular (13) identifies all weight derivatives, with their multiplicities, in the original radius-$p^{-1}$ weight disk. It does not assert bounded integral continuation of the separately Hasse-normalized modular families to every finite-order character on the full Iwasawa disk. At any nonnegative integer $d$ the common value is also $u_{dL}(C)/u_{dL}(V)$ when evaluated by the algebraic CM formula; the fixed common Hermitian normalization is essential for that last equality.