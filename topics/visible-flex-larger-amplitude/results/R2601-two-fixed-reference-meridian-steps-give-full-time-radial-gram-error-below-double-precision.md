# R2601. Two fixed-reference meridian steps give full-time radial Gram error below $2.5\,10^{-18}$

**Proved on the entire R2151 movie.** An explicit actual position on the same closed material sphere has meridian Gram error below $8.1\,10^{-12}$ after the first step and below $2.5\,10^{-18}$ after the second, at every label and every clock, including both poles. All positions fix the initial map, close at the common poles and waist, and remain within $1.5\,10^{-6}$ of the original movie. There is one rational time denominator on each fixed meridian and native time slab. After two steps its degree is at most 10,275. This gives finite time tests for the two transverse Gram entries of these very same positions. R2581 gave a complementary finite test for angular normalization. Their error bounds concern their respective physical surfaces.

**Definition.** Begin with $Z=L_tF_t$ from the R2160 polar alignment, and integrate in the oriented direction from the waist to the north pole. Write $U$ for the current tangent in the chosen material parameter on a meridian, $E_0=|U_0|^2>0$ for its fixed initial squared speed, and $\theta=(|U|^2-E_0)/E_0$. In the native charts this means $U=Y_x$ on the shoulder, $U=-Y_r$ in the disk. The integrals use positive parameter increments along the trip (equivalently integrate a disk integrand on $[0,R]$ with its signed tangent already oriented). Take a fixed $C^2$ weight $0\le w\le1$, zero in the north disk for $r\le.000125$ and one for $r\ge.00025$ and on the shoulder. The R2589 quintic smoothstep on the short transition is one choice. Let $e_z$ be the vertical unit vector. At every longitude put
$$
 K(U)=\frac{|U|^2 e_z-U_zU}{\sqrt{E_0}},\qquad
 \lambda=\frac{\int \theta U_z\,ds}
 {2\int w(|U|^2-U_z^2)/\sqrt{E_0}\,ds},\qquad
 U'=(1-\theta/2)U+\lambda wK(U).
$$
All terms have the correct positive reparametrization weights. The vertical integral of $U'$ equals that of $U$ exactly. Integrate backwards from the original pole, then reflect in the waist. Thus each step gives a genuine closed material map with waist height zero, while horizontal waist positions may move. At the waist $U$ is vertical and $K(U)=0$, and all derivative parities respect reflection in the signed shoulder coordinate. The common transverse two-jets at the shoulder/disk join pass through the same invariant integral. At a pole the first jets are aligned. Initially $\theta=O(r^2)$ with its differentiated angular expansions. The position correction is therefore $O(r^3)$ there, with Cartesian first derivative $O(r^2)$ and second derivative $O(r)$. The new pole two-jet equals the aligned one, which permits the next step. The same argument at the reflected south pole and the exact seam parities give strong spatial-$C^2$ continuity in time. At clock zero both terms of the correction vanish.

**Full-meridian estimates.** Write $T=U/|U|$, $dl=|U|ds$, $L=\int dl$, $A=\int w(1-T_z^2)dl$, and $e=\sup|\theta|$. Take $c=.444$. For the two steps below, the horizontal projection of the waist-to-$r=.00025$ portion of every meridian has total variation at least $c$. Consequently $A\ge c^2/L$ by Cauchy–Schwarz. Since the denominator without the factor 2 is $\int w\sqrt{1+\theta}(1-T_z^2)dl$, it is bounded below by $\sqrt{1-e}\,A$. It follows that
$$
 |\lambda|\le\frac{eL}{2\sqrt{1-e}A}\le\frac{eL^2}{2\sqrt{1-e}c^2}.
$$
The two terms of $U'$ are pointwise orthogonal. Thus the signed new error is exactly
$$
 \theta'=-3\theta^2/4+\theta^3/4+
      \lambda^2w^2(1+\theta)^2(1-T_z^2).
$$
In particular for $e\le1.481\,10^{-8}$ and $L<8.66$,
$$
 \sup|\theta'|\le\left(\frac34+\frac e4+
 \frac{L^4(1+e)^2}{4(1-e)c^4}\right)e^2<36{,}500 e^2.
$$
Integration on any partial meridian gives the further estimate
$$
 \sup|Y'-Y|\le eL/2+
       |\lambda|\sqrt{1+e}\,\sqrt{LA}
 \le \frac{eL}{2}\left(1+\sqrt{\frac{1+e}{1-e}}\,L/c\right).
$$

Here are the margins checking both applications of these inequalities. R2259 and polar alignment give $e_0\le 2\epsilon/(1-\epsilon)<1.481\,10^{-8}$ for $\epsilon=7.400849\,10^{-9}$. The fixed initial half-meridian length is $<8.65$ by the R2159 chart bounds and R2654 material radii. Therefore $L<8.66$ whenever the stated error bound holds. The aligned waist has horizontal radius $>.44555$ by R2589. At $r=.00025$ the horizontal distance from the pole axis is at most $.00025\cdot3.084\sqrt{1+e}<.000772$, using the fixed initial disk speed and the current radial Gram. The first step moves a waist point by less than $1.33\,10^{-6}$ by the last display. These quantities imply the claimed horizontal variation $>.444$ for both steps. The recurrence gives $e_1<8.1\,10^{-12}$ and $e_2<2.5\,10^{-18}$. The two integrated position costs and the initial alignment cost $<1.989((1-\epsilon)^{-1/2}-1)$ total less than $1.5\,10^{-6}$. Both quotient displacement witnesses survive with their original strict margins. Global curvature, immersion and the missing Gram inequalities require their own checks.

**Polynomial whole-clock test.** At the beginning of any step on a fixed time slab write $U=N/Q$, with $Q(t,q)$ common to *all radial positions on that meridian*. Suppose both degrees are at most $d$. Initially R2581 gives $d=411$ and $Q$ independent of the entire material point. All functions of $E_0$ and $w$ in the following integrals are fixed material quantities. Define polynomials
$$
 P(t,q)=\int (|N|^2-E_0Q^2)N_z/E_0\,ds,\qquad
 B(t,q)=\int w(|N|^2-N_z^2)/\sqrt{E_0}\,ds .
$$
They have degrees at most $3d$ and $2d$, respectively, and $\lambda=P/(2QB)$. The bounds above show $Q\ne0$ and $B/Q^2>0$ on the entire slab. Therefore the next tangent has denominator $Q'=Q^3B$ and numerator of degree at most $5d$. Radial integration preserves it. The original pole height also has this denominator available because $Q'$ is a multiple of the initial denominator. After two steps the bound is $5^2\cdot411=10{,}275$. A radial derivative of the position has denominator $Q'$ after the last update. An angular derivative has denominator $(Q')^2$. Thus the full Gram error in *any fixed unit direction* times the fourth power of the final denominator is polynomial in time of degree at most $41{,}100$. This works on both charts with their limiting polar frames. Fixed material integration and explicit differentiation with respect to longitude describe its coefficients. For rigorous time norming one may use the R2581 Chebyshev rule with degree $41{,}100$ and the **fourth** power of the maximum/minimum denominator ratio on the tested clocks and longitudes. The nonzero denominator is allowed to vary with longitude. No rationality is asserted for a further longitude integral after these two meridian integrations.

[R2581 fixed-denominator angular primitive](R2581-fixed-initial-cubic-latitudes-and-a-finite-full-clock-gram-test.md) · [R2589 complete physical meridians](R2589-exact-fixed-metric-speed-on-every-complete-physical-meridian.md) · [all-time R2151 input](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
