# Opposite primitive angles at 7 give a nonzero derivative in the tame-trivial block

Use $E:y^2=x^3+b$, $b=17$, $K=\mathbf Q(\delta)$, $\omega=(\delta-1)/2$, $\lambda=2+\delta$, and the [four-term section $F\in V_{34}\boxtimes V_4$](2026-12-07-the-auxiliary-torus-signs-and-the-even-negative-second-moment.md). This construction changes both local inputs at $7$. We retain the ordinary place and unit test of R295.

## The two actual unary maps

In $V_{7m}$, for $m=34,4$, the two complementary order-seven groups $E[\lambda],E[\bar\lambda]$ have perfect magnetic commutator, since $7\nmid m$. Use the symmetric odd-order lifts. Start with $j_\lambda H(z)=H(\lambda z)$, fixed by the deck group $E[\lambda]$. The translates $T_Qj_\lambda H$ for $Q\in E[\bar\lambda]$ span the seven-dimensional finite oscillator factor over each lower vector. Distinct translates are orthogonal by their different deck eigencharacters. The units $\mu_6$ act freely and transitively on the six nonzero $Q$. For $e=\pm1$ take the corresponding weighted orbit sum $L_eH$ characterized by the shift of the physical unit character,
$$
 H(uz)=u^aH(z)\quad\Longrightarrow\quad
 (L_eH)(uz)=u^{a+e}(L_eH)(z).
 \tag{1}
$$
Concretely fix $Q_0\ne0$ and sum $u^e T_{uQ_0}j_\lambda H$ over $u\in\mu_6$. The identity $[v]^*T_{uQ_0}=T_{v^{-1}uQ_0}[v]^*$ gives (1). These maps are defined over $\overline{\mathbf Q}$ in algebraic rigidifications; changing $Q_0$ changes them only by roots of unity. Interchanging $\lambda,\bar\lambda$ gives the other radial realization. The nontrivial residue character has multiplicity one in either seven-dimensional model (the remaining two invariant lines account for the trivial character).

At $7$, the split eigenbasis of the torus in the Schrödinger space exists over $\mathbf Z_7$: the two eigenvalues of $\delta$ differ by the unit $2\delta$ and the polarization $17$ is a unit. In a coordinate basis adapted to $E[\lambda],E[\bar\lambda]$ the six-translate sum is the character function supported on $\mathbf F_7^\times$, up to a finite Fourier transform and a scalar. Its Fourier transform is again a primitive character on a single nonzero shell, by the elementary primitive Gauss identity. The two orientations give dual shells in the local Schwartz space. In the Yang convention of the [rank-one character computation](2026-12-07-the-split-seven-sextic-character-and-its-certified-simple-zero.md), the physical shift $e=-1$ for $S$ corresponds to the positive-weight ideal factor $\widetilde{\bar a/a}^{-1}$: the ideal factor at a global unit is $u^2$, precisely the change required at infinity when $m\equiv5\bmod6$. This determines its restriction to $\mu_3$; the odd parity in (1) fixes the remaining quadratic ambiguity, since the compact torus modulo $7$ is exactly $\mu_6$. Equivalently its first idèle unit component in Corollary 2.10 is $\widetilde t^{-1}$, and the invariant function in the split coordinate before changing polarization is $\widetilde x\mathbf1_{\mathbf Z_7^\times}(x)$ up to radial dilation.

Here is why the resulting unary moment is genuinely nonzero:
$$
 N_p(L_{-1}S)\ne0 \qquad(p>7\text{ split}).
 \tag{2}
$$
Use $e_0e_7,\lambda_m,\xi_m,\nu$ from the preceding rank-one computation. At the finite primes $2,3,17$ the unit characters of the positive-weight family are exactly those of [R290](../results/R290-jzero-original-schwartz-local-weil-and-full-weight-square.md). At the rational uniformizers $2,17$ the new split ratio is one. At the uniformizer $\delta$ its value is $-1$, cancelled by the factor $i^{-2m}=-1$ at infinity for $m\equiv5\bmod6$. Thus the same local test lines and Hermitian class $\alpha=17$ apply. Pullback by $\lambda$ at the places away from $7$ is an integral CM unit action, preserving those lines. The Gaussian scale changes by $\lambda$ on rescaling back to the original elliptic lattice, with squared absolute value $7$.

At the split place, Yang's $7^{1/2}\mathbf1_{1+7\mathbf Z_7}$ test in the split polarization (Corollaries 2.13–2.14) has compact-unit projection a fixed nonzero multiple of the single character shell in (2). Projection does not change its global toric period, by invariance of Haar measure. A radial dilation scales that period by a power of $7^{1/2}$ and a unitary character value; its squared absolute value is independent of $m$. Since $h_K=1$, integration of the global torus theta kernel reduces to its compact parts and the real unitary circle: a norm-one finite valuation vector is removed by a global $a/\bar a$. The chosen finite and Hermite vectors are invariant under the twisted compact actions. Consequently the absolute square of the actual Hermite coefficient of $L_{-1}S$ occurs in Yang's Theorems 2.6 and 2.15, with a positive constant independent of $m$, exactly as in R290. The common finite oscillator structure and algebraic rigidifications identify this mother with $L_{-1}S$ up to one nonzero scalar. This also follows directly from the deck-character basis above and the unchanged lower vector.

For clarity, let $H=L_{-1}S$, $H^\dagger(z)=\overline{H(\bar z)}$ in the real-period sigma frame, and $\Omega_\infty=s\Omega$ as in R295. The physical norm $|\lambda|^2=7$ and the R290 Gaussian give
$$
 \frac{(2\pi/\sqrt3)^mL(\lambda_m,m+1)}{m!\Omega_\infty^{2m+1}}
 = c\left(\frac{-\omega}{238}\right)^m
 \frac{H^{(m)}(0)(H^\dagger)^{(m)}(0)}{(m!)^2},\qquad
 c\in\overline{\mathbf Q}^{\times}.
 \tag{3}
$$
The absolute square of the two raw Hermite coefficients is the product displayed here. The constant is algebraic by critical-value algebraicity at any nonzero Taylor coefficient, which exists by the independent deck labels. The $p$-adic ordinary measure for each algebraic section is bounded after one scalar denominator, as in the [degree-34 argument](2026-12-07-five-reflected-logarithms-and-a-marked-derivative-of-the-original-source.md). Set $m=(p-1)p^r-1$. The primitive Katz interpolation uses the same two Euler factors as in that argument with $e_0e_7$ in place of its finite character: their difference from one tends to zero as $m$ increases as an integer. Units tend to their inverse powers, and the nonunit moments tend to zero. Thus (3) gives
$$
 \mathcal L_\mathfrak p(\nu^*)=238(-\omega)^{-1}c\Omega_p
   N_p(H)N_p(H^\dagger).
$$
The left side is nonzero by the proved analytic rank one of $E_{-28\cdot17^5}$ and BDP. This proves (2) for either radial realization, without identifying the two inverse moments.

## The second unary coefficient

Set $H_0=\sigma^4x^2$. The first derivative
$$
 c_1=(L_{+1}H_0)'(0)
 \tag{4}
$$
is nonzero. Indeed the six magnetic translates form a single global $\mu_6$ orbit; their derivatives are $u^{-1}$ times the derivative at $Q_0$. The coefficient of the orbit sum in (1) for $e=+1$ makes all six contributions equal. For $T=\lambda Q_0\ne O$, the derivative of the single translate is a nonzero scalar times
$$
 H_0(T)\left(Z^*(T)+y(T)/x(T)\right).
$$
Here $Z^*(T)=\zeta(T)-\eta(T)$, where $\eta$ is the real-linear extension of the period quasi-period. This follows by differentiating the unitary magnetic translation: the correction to the logarithmic derivative $4\zeta+4y/x$ is $4\eta(T)$, and the differential of $[\lambda]$ is $\lambda$. Both $H_0(T)$ and $x(T)y(T)$ are nonzero. On either of the two kernels $E[2\pm\delta]$ we have $\delta T=\mp2T$. The completed zeta identities
$$
 Z^*(\delta T)=-\delta Z^*(T)+\frac{2y(T)}{\delta x(T)},\qquad
 Z^*(2T)=2Z^*(T)+\frac{3x(T)^2}{2y(T)}
$$
show that $Z^*(T)=-y(T)/x(T)$ would require $x(T)^3/b=(-16\pm6\delta)/7$. The actual values at these nonzero points are $(2\pm6\delta)/7$; they also follow from $x(\delta T)=x(2T)$ using $\delta^{-2}(x+4b/x^2)$ and the duplication formula. This proves (4).

## The tame-trivial derivative

Define $F^\sharp=(L_{-1}\otimes L_{+1})F$. Its global degrees are $(238,28)$. The four second-slot weights in the previously proved expansion of $F$ are $0,1,2,4$. After $L_{+1}$ they are $1,2,3,5$, none zero. Its sole weight-one slot comes from $H_0$, with first factor $S$. Consequently
$$
 F^\sharp(z,0)=0,\qquad \partial_w F^\sharp(z,0)=c_1 L_{-1}S(z).
 \tag{5}
$$
The true unit-test additive convolution gives
$$
 \left.\frac{d}{dv}J_p(F^\sharp(z,vz))\right|_{v=0}
 =\frac{\Omega_p c_1}{\log_p(1+p)}N_p(L_{-1}S)\ne0 .
 \tag{6}
$$
One may take $u(v)=(1-2v^2/17)^{1/2}$ in the first slot, since $u'(0)=0$. No second-slot central mass is needed.

An exact angular projection retains (6). For $M=7^{2n}$ put $A+B\sqrt{-34}=(15+8\sqrt{-34})^n$, so $A^2+34B^2=M^2$, with $A,B$ units at $7$. Take $n$ divisible by a fixed period so $M,A\equiv1$ and $B\equiv0\bmod136$. For $v\in\mu_6$ put
$$
 G_v=\begin{pmatrix}A&-2\bar v B\\17vB&A\end{pmatrix}.
$$
The local $7$-part $C_7(v)$ of the first-slot physical unit action is normalized to fix its old spherical vector. It acts on the input first slot with eigenvalue $v^{-1}$. Thus
$$
 \frac16\sum_{v\in\mu_6}C_7^{(z)}(v)G_1^*F^\sharp
 =\frac16\sum_{v\in\mu_6}v^{-1}G_v^*F^\sharp .
 \tag{7}
$$
Indeed $G_1\operatorname{diag}(v,1)=\operatorname{diag}(v,1)G_v$. The full geometric unit pullbacks intertwine by this identity; their prime-to-$7$ finite factors intertwine since $G_v\equiv MI$ on the lower level with its half-pairing phases. Dividing out the latter gives (7). Equivalently this is conjugation in the split local oscillator in each slot. The scalar is calibrated on the lower spherical line, so no independent choices of phase enter the summands. On restricting at $w=0$ and dividing the coordinates by $M$ in the $p$-adic disk, the sum $6^{-1}\sum v^{-1}F^\sharp((A/M)z,(17B/M)v z)$ keeps exactly the mark powers $1\bmod6$. Its first derivative is (6). The restriction to study units has zero mass by (5), so the common $[M]$ dilation does not alter this assertion. Along powers $n=n_0p^j$ chosen to approach the identity at $p$, this gives actual globally holomorphic nonzero evaluations at all sufficiently large $j$ in the trivial $\mathbf F_7^\times$ angular block.

The compact group at $7$ also has the pro-$7$ factor $1+7\mathbf Z_7$. Its nontrivial deeper characters survive the projector (7) in general. The arithmetic implication for infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ in R295 gives $J_p(S)=0$ in the native character. Formula (7) proves nonvanishing after the exact tame average and does not identify it with that native character. A comparison with the full local compact-unit projection, or a separate arithmetic implication for its remaining characters, is needed to transfer (6) to the original rank-two curve.
