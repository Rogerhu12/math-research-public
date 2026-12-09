# An exact circle jet on the Γ20 space curve has a periodic two-sided Gauss–Codazzi continuation

Let $\gamma(u)$ be the saved real finite Fourier position at the Γ20 join. The new data keep this space curve. Write $v=|\gamma_u|$, $C_0=\frac1{2\pi}\int_0^{2\pi}v\,du$, $\phi(u)=C_0^{-1}\int_0^u v\,du$, and let $l$ denote arclength. Then $\phi$ is a positive degree-one angle and $\gamma_\phi=C_0T$ with $T=\gamma_l$. Take $k_0=-301283393/10^{10}$ and a fixed rational $K_0$ as specified below. The true lower bounds below imply that $\kappa=|T_l|>|k_0|$ on the entire circle.

Set $P=T_l/\kappa$, $B=T\times P$, and take the constant sign $\epsilon$ of $F_s^{\rm old}\cdot B$. Define
$$
e=(k_0/\kappa)P+\epsilon\sqrt{1-(k_0/\kappa)^2}\,B,\quad
N=e\times T,\quad c=T_l\cdot N,\quad b=e_l\cdot N,\quad a=(K_0+b^2)/c .
$$
This gives $|e|=1$, $e\cdot T=0$, $e\cdot T_l=k_0$ and $|c|=\sqrt{\kappa^2-k_0^2}>0$. In the inward signed meridional parameter $s$, the actual new rim data are $F=\gamma$, $F_s=e$, $F_{ss}=aN$, together with all their periodic angular derivatives. Thus the pointwise Gram in $(s,\phi)$ is $\mathrm{diag}(1,C_0^2)$, the inward geodesic curvature is the constant $k_0$, and the Gauss determinant is exactly $ac-b^2=K_0$. The radial derivatives of all three Gram entries on the join are $0,0,-2C_0^2 k_0$. Since the angular derivatives of the second meridional jet are fixed as well, the second radial derivative of $G_{\phi\phi}$ on either smooth side is $2C_0^2(k_0^2+b^2-ac)=2C_0^2(k_0^2-K_0)$.

Choose $C(s)=C_0(1-k_0s-K_0s^2/2)$ near zero. The metric $ds^2+C(s)^2d\phi^2$ is analytic there with $K(s)=-C''(s)/C(s)$. For the orthonormal frame $(e,T)$ the two Codazzi equations reduce to
$$
b_s=C^{-1}a_\phi-2(C'/C)b,\qquad c_s=C^{-1}b_\phi+(C'/C)(a-c),\qquad a=(K+b^2)/c .
$$
The initial $b,c$ above are real analytic periodic functions with $|c|$ bounded below. These equations are in Cauchy–Kowalevski form. Uniqueness patches the solutions on finitely many angle neighborhoods to one solution on an open periodic band about $s=0$. In this band choose the meridional frame evolution $e_s=aN$, $T_s=bN$, $N_s=-ae-bT$ and $F_s=e$ with the specified initial periodic data. The initial angular frame equations follow by differentiating the orthonormal rim frame and using $C'(0)=-C_0 k_0$. Gauss and Codazzi propagate them in both directions in $s$. In particular $F_\phi=CT$ throughout the band and both the position and frame are genuinely $2\pi$-periodic. No integration through the whole positive cap is assumed. The proof supplies a positive neighborhood, without a numerical width for it.

There is also one explicit complete $C^2$ world carrying these exact two jets on the old join. Use $s$ signed across the join, positive into the cap, and take $w$ to be the exact binary64 encoding of .06 in the source. Put $p=(1-(s/w)^2)_+^4$, $\Delta e=e-F_s^{\rm old}$ and $\Delta a=aN-F_{ss}^{\rm old}$. Add $p(s)[s\Delta e(u)+s^2\Delta a(u)/2]$ to its existing complete position on both sides. The two jets agree at the join and the correction vanishes with two derivatives at its two ends. The pole and the original moving-seat waist keep their prior positions. This explicit world and the analytic isometric band have identical full two jets on the join. Installing a nonzero-width exact analytic band into the complete world needs an actual width and error transfer before inheriting any metric or reach estimate; the bicollar correction alone makes no such assertion.

The prior [frozen-rim obstruction](R940-the-frozen-gamma20-rim-has-nonconstant-intrinsic-geodesic-curvature-and-an-exact-registered-metric-floor.md) applied to the previous inward tangent plane and original registered circle. All three tensor entries, focal values, signed contact pairs and diameter are recalculated for the revised complete world.

## Directed source and completed input

Native 48365132421/J148521941855/art16315275554, 794 bytes, SHA-256 af913710d41170ac6834d908475a5e9d81d1da6587ecf616c672062cf6391416. With $K_0=-2329195871/10^{11}$, all 8192 angular cells pass. Speed is between 3.563707776317914 and 3.563707776354123. Curvature is between .0820557215483858 and .755994811654092. The new normal curvature has constant negative sign and absolute value greater than .07632446929346768. The interval proof forms the three expressions $|\gamma_u|^2$, $F_s^{\rm old}\cdot(\gamma_u\times\gamma_{uu})$ and $|\gamma_u\times\gamma_{uu}|^2-k_0^2|\gamma_u|^6$ using exact integer Laurent polynomial products. It checks all three on the full turn using an outward radix-two Fourier transform with correlated cubic-order Taylor remainders. Its predecessor 48359463629/J148501685070 left an open componentwise rectangle at angle 7963/8192 and gave no completed certificate. [Source](../scripts/r940_replace_the_frozen_gamma20_boundary_jet_by_exact_arclength_and_gauss_codazzi_compatible_circle_data.py) at e402f40cc95c88705c142397d6c934483e923d17. [Input](../params/replace_the_gamma20_rim_by_one_real_periodic_noncharacteristic_circle_input.json) at 9b39609b6cbb5a7ac4c930d8807e9b1ace2db07a.

## A computable two-sided width from the actual boundary data

For $K_0<0$ write $\lambda(s)=\sqrt{-K(s)}$, $v=C'/C$, $p=\lambda'/(2\lambda)=-v/4$. The two real invariants $q_\pm=(b\pm\lambda)/c$ obey
$$
(\partial_s-q_\mp C^{-1}\partial_\phi)q_\pm
=-v q_\mp(1+q_\pm^2)\ \pm\ p(q_+-q_-).
$$
This follows by substitution into the two Codazzi equations. Holding $|q_\pm|\le M$ and $|\partial_\phi q_\pm|\le P$, let $v_*$ bound $|v|$ and $D>0$ bound $C$ below. Along each characteristic the amplitude grows at most at rate $F_*=v_* M(3/2+M^2)$. Differentiation in $\phi$ bounds the change of its first derivative by $L_*P+P^2/D$, where $L_*=v_*(3/2+3M^2)$ bounds the sum of absolute derivatives of the corresponding right hand side with respect to the two invariants. These bounds work in both directions of the radial variable. At fixed $\phi$ the amplitude change is at most $\mu=|s|(F_*+MP/D)$.

The verifier encloses the initial $M_0,P_0$ on 8192 closed angular intervals. It uses an outward complex radix-two Fourier transform to evaluate the actual first through fifth angular derivatives at their dyadic centers. First-order real Taylor enclosures with the sum of absolute higher Fourier coefficients bound the values on the full cells. Positive lower bounds on speed, $\kappa$ and $|c|$ are intersected with the independently certified rim bounds. Taylor arithmetic on the normalized Frenet and conormal frames gives the actual $b,c$ and $(C_0/|\gamma_u|)\partial_u q_\pm$ on the same intervals. If $q_+-q_-$ is negative, all separation tests use its absolute value.

Choose $M=\max(2M_0,M_0+1)$ and $P=\max(2P_0,P_0+1)$. A dyadic width $d$ is accepted only if $dF_*<M-M_0$, $d(L_*P+P^2/D)<P-P_0$ and $2d(F_*+MP/D)$ is below half the initial separation. The local periodic solution therefore stays in these bounds and in a compact strictly hyperbolic set on $|s|\le d$. Classical one-dimensional characteristic continuation applies because both invariants and both first angular derivatives remain bounded; higher angular derivatives satisfy linear transport equations with already bounded lower derivatives. This supplies the entire prescribed two-sided strip for the same defined circle, without a forward positive-curvature Cauchy problem.

There is an independent focal test on this exact strip. Let $g_0=\min|q_+(0)-q_-(0)|$, $g=g_0-2\mu>0$, and let $d\lambda$ bound $|\lambda(s)-\lambda(0)|$. The reconstruction $c=2\lambda/(q_+-q_-)$ yields
$$
|c-c_0|\le 2d\lambda/g+4\lambda(0)\mu/(g_0g).
$$
Writing $b=c(q_++q_-)/2$ and $a=cq_+q_-$ gives $|b-b_0|\le M|c-c_0|+\sup|c_0|\mu$ and $|a-a_0|\le M^2|c-c_0|+2M\sup|c_0|\mu$. The outgoing normal convention may reverse both principal curvatures and does not affect this test. Only widths passing $1.01(\sup\|II_0\|_{\rm op}+|\Delta a|+2|\Delta b|+|\Delta c|)<1$ receive an exact-collar focal price. This price covers the isometric Cauchy collar, while an interpolation back to the whole cap requires its own two-jet and distant-contact estimates.

Native 48365550219/J148523418737/art16315345815, 675 bytes, SHA-256 13253ae4c533ba84e6b578b667bd7771323311e0c37f6b364d73120afdef6c09, proved $M_0<14.374912$, $P_0<2916.75$ and initial separation $>.40375153$. Both signed radial directions therefore exist all the way to $|s|=1/524288$, with separation margin $>.0196157$. Taking the exact isometric central band through $|s|\le1/1572864$ and finishing its interpolation back to the amended complete cap by $|s|=1/786432$ fixes a single positive-width full input. The coarse normalized frame boxes gave only $\|II_0\|<18.374$ and did not certify the .1-diameter focal allowance on this band. Its thickness and all outer interpolation terms require further verification. [Directed Cauchy verifier](../scripts/r940_enclose_all_periodic_characteristic_data_and_a_nonzero_two_sided_gauss_codazzi_width_of_the_replaced_gamma20_circle.py).
