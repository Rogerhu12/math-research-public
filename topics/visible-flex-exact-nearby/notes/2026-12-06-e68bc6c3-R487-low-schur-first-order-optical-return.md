# The full optical return derivative on the final scalar, modulo angular coordinates

Fix the actual material metric and the balanced 7232-node degree-96 trial with state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. On its main negative interval put $p=v_\tau$, $a=v_\theta$, $m=\pm\sqrt{-k}$ and $c=(-P+m)/Q$. The two simple curvature zeros close the outgoing and returning legs. Choose a **fixed** base circle strictly between them and follow the complete return $R$ in physical angle. All angles below have period $l=2\pi/3$; an angular rotation is measured in radians unless divided by $l$.

At this trial the full derivative of the lift of $R$, modulo the explicit infinitesimal angular change $g\circ R-R'g$, extends in its scalar argument from smooth functions to a bounded map $H^1\to L^2$ on the base circle. It has an exact expression involving only the first jet of the scalar variation. The formula below also includes the two moving turn times and both real metric columns. This statement about the full angular return uses no conjugacy of the trial return. A true $C^1$ conjugacy of an irrational return would additionally give the scalar rotation row described at the end.

Define
$$
 W=2v-(p^2+a^2)/w^2,\qquad
 (B_{ss},B_{s\theta},B_{\theta\theta})
 =w^{-2}(v_{\tau\tau}-up,\ v_{\tau\theta}-ua,\ v_{\theta\theta}+up)-(1,0,1).
$$
Use $Q=-wB_{\theta\theta}/\sqrt W$, $P=-wB_{s\theta}/\sqrt W$, $S=-wB_{ss}/\sqrt W$ on the full physical trial. For a foot $\theta(\tau;x)$ transported from initial angle $x$, let $J=\partial_x\theta>0$ include all preceding legs. These quantities are well-defined up to either turning latitude. In particular $W>.63100$, $-B_{\theta\theta}>.35177$, $w>.9987$ on the true bridge. A dot denotes variation at fixed material time, with $\zeta=\dot v$, $\gamma=\dot{\log w}$, $\dot u=\gamma_\tau$, $\dot k=-\gamma_{\tau\tau}$. Write $\Omega=w\sqrt W Q=-w^2B_{\theta\theta}$.

**Flux identity.** The two exact equalities
$$
 \Omega=w^2-v_{\theta\theta}-up,\qquad
 \Omega c=p_\theta-ua+wm\sqrt W
$$
give
$$
 \partial_\tau\Omega+\partial_\theta(\Omega c)
 =-uw^2(B_{ss}+B_{\theta\theta})+kp-
 {wm\over\sqrt W}(pB_{s\theta}+aB_{\theta\theta})
 =\Omega\left[u(1+S/Q)+{m(a-cp)\over w\sqrt W}\right].
$$
Indeed $W_\theta=-2(pB_{s\theta}+aB_{\theta\theta})$, $m^2=-k$ and $B_{s\theta}+cB_{\theta\theta}=-m\sqrt W/w$. The mixed third derivatives cancel distributionally before estimating any coefficient. Therefore the logarithmic derivative of $\Omega J$ along every leg is the expression in brackets. Both $\Omega$ and the transported $J$ match at each turn.

**The full variation.** Set $g=\zeta_\theta/\Omega$ on the fixed base. On each transported leg put
$$
 \begin{aligned}
 B_\zeta={}&{wm\over\sqrt W}\zeta+
 \left(uc-{mp\over w\sqrt W}\right)\zeta_\tau+
 \left({uS\over Q}-{mcp\over w\sqrt W}\right)\zeta_\theta,\\
 B_{\rm metric}={}&\dot u(cp-a)+2\gamma\left({wmv\over\sqrt W}-cw^2\right)
 -{w\sqrt W\,\dot k\over2m}.
 \end{aligned}
$$
For smooth variations the exact first derivative is
$$
 \dot R(x)=g(R(x))-R'(x)g(x)+
 R'(x)\sum_{\rm legs}\int_{\rm oriented}
 {B_\zeta+B_{\rm metric}\over\Omega J}(\tau,\theta(\tau;x))\,d\tau .
$$
The terminal and initial evaluations of $g$ use the identical base geometry; the sign of $m$ has no effect on $g$. To prove the identity, differentiate $\Omega c$ and subtract $c\dot\Omega$. Writing $D_c=\partial_\tau+c\partial_\theta$, the mixed scalar derivatives enter only as $D_c\zeta_\theta$. The differentiated ray equation transports $\dot c/J$. Integrating $D_c\zeta_\theta/(\Omega J)$ by parts gives the two endpoint terms and a volume term from the logarithmic flux identity. In that volume term substitute
$$
 \dot W=2\zeta-2(p\zeta_\tau+a\zeta_\theta)/w^2
              +2\gamma(p^2+a^2)/w^2 .
$$
The $a\zeta_\theta$ terms cancel. The remaining terms are exactly $B_\zeta+B_{\rm metric}$. This calculation is valid at an off-shell trial, without differentiating its residual.

At a varying intermediate turning time $t_*$ the derivative of the composite transport has an endpoint source $(c_{\rm in}-c_{\rm out})\dot t_*$ times the differential of the remaining flow. The speeds coincide at $m=0$, so this term vanishes. The integrated-by-parts endpoint terms cancel there too, since their value uses the branch-independent $\Omega$. To justify differentiation up to moving simple zeros, parameterize the negative interval by $t=t_-(b)+(t_+(b)-t_-(b))y$ for metric parameter $b$. Smoothly factor $-k=(t-t_-)(t_+-t)q(t,b)$ with $q>0$ on the closed interval. In $y$ the square root is a smooth parameter multiplier times $\sqrt{y(1-y)}$. Mapping the differentiated fixed-interval equation back to material time gives the displayed endpoint velocities and the integrable fixed-time derivative $-\dot k/(2m)$. The physical amplitude column has $(\gamma,\dot u,\dot k)=(\int c_1,c_1,-c_1')$. For the compact phase profile $h$ the true metric column is $(h,h',-h'')$ in the R487 normalization. These are distinct from an artificial parameter inserted into the return phase.

**Sobolev degree and an unconditional norm bound.** On the real compact band the scalar volume coefficients are bounded. For a prefix of an itinerary, or for its remaining suffix, the flux identity bounds the angular Jacobian and its reciprocal by $K_\Omega e^{A L}$ for the length $L$ of that part. Here $K_\Omega=\sup\Omega/\inf\Omega$ and $A=\sup|u(1+S/Q)+m(a-cp)/(w\sqrt W)|$. Telescoping at the turns makes this estimate independent of how the itinerary is split. Let $L_R=2(t_+-t_-)$, and $B=\sup\|(wm/\sqrt W,uc-mp/(w\sqrt W),uS/Q-mcp/(w\sqrt W))\|_2$. Changing $x$ to the current physical angle in each oriented integral, using Cauchy--Schwarz in time and counting the two crossings of each latitude, bounds the scalar volume operator by
$$
 {B\over\inf\Omega}\sqrt{2L_R}\,K_\Omega^{3/2} e^{A L_R}.
$$
In fact the suffix derivative is $R'/J$ and the measure change costs only $J^{-1/2}$ for the prefix. The exponential factors thus have combined exponent at most $A L_R$. On the final bridge the published prices $w<1.722$, $W<7.001$, $|B_{ss}|<8.152$, $|B_{s\theta}|<1.21$, $|B_{\theta\theta}|<7.70$, $|p|/w<1.511$, $|a|/w<.512$ and $|k|<9.543$ give $|c|<26.8$. The same metric bridge has $|u|<1.001$. Its true two turning times are enclosed near $4.671418215$ and $6.230920331$, so $L_R<3.12$. For example $K_\Omega<66$, $A<186$, $B<190$ and $\inf\Omega>.350$ give $\log(1+\|K_{\rm scalar}\|)<595$. This coarse numerical bound proves continuity on the actual physical state. Pricing the same density along the true feet would determine a more practical bordered inverse budget.

A sharper interval implementation needs only one-dimensional histories of signed upper and lower angular envelopes for the flux density $A(\tau,\theta)=u(1+S/Q)+m(a-cp)/(w\sqrt W)$. Write $U_{t,e}$ for an upper bound on its **oriented** integral over the suffix and $L_{b,t}$ for a lower bound over the prefix. Let $\omega_b$ be the smallest $\Omega$ on the base circle. Exactly $R'/J(t)=\Omega(t)e^{\int_{t}^{e}A}/\Omega(e)$ and $J(t)^{-1/2}=\sqrt{\Omega(t)/\Omega(b)}e^{-\frac12\int_{b}^{t}A}$. Thus
$
 \|K_{\rm scalar}\|^2\le 2\sum_{\rm legs}\int
 {|B(\tau)|^2 \sup_\theta\Omega(\tau,\theta)\over\omega_b^3}
 e^{2U_{t,e}-L_{b,t}}\,|d\tau|,
$
where $B(\tau)$ bounds the three scalar coefficients together. The corresponding fixed metric-column $L^\infty$ output is bounded by $\omega_b^{-1}\sum\int\sup_\theta |B_{\rm metric}|e^{U_{t,e}}|d\tau|$. Neither right side requires the derivative of a transported angular foot. At a simple turning time its last singular metric integral may be bounded by $2\|\dot k\|_\infty\sqrt h/\sqrt{\inf|k'|}$ on a segment of length $h$, before restoring its factor $w\sqrt W/2$.

For a general $H^1$ variation, $\zeta$ has an $H^{1/2}$ base trace and its tangential derivative lies in $H^{-1/2}$. Thus $g$ and its conjugacy coboundary are interpreted in $H^{-1/2}$. The entire volume row above lies in $L^2$. The weak extension asserts no $L^2$ bound for that base tangential trace.

**A strictly positive physical scalar column.** Vary the global scalar constant $C$, so $\zeta\equiv1$, $\gamma=0$, $g=0$. Then $B_\zeta=wm/\sqrt W$. Follow the positive-$m$ branch in increasing time and the negative-$m$ branch in decreasing time. Every base angle has $\partial_C R(x)>0$. Moreover the frozen linear functional $\ell(b)=\langle b/R'\rangle_x$ gives a uniform quantitative pivot without any invariant label. On each section the transported density $\sigma(\theta)=1/J(t;x)$ has physical angular mean one. Changing variables in the full formula gives exactly
$
 \ell(\partial_C R)=\sum_{\rm legs}\int
  \left\langle {\sigma^2 |m|\over QW}\right\rangle_\theta |d\tau|
 \ge {2\over\sup QW}\int_{t_-}^{t_+}\sqrt{-k}\,d\tau .
$
The final bridge has $\sup QW\le1.722(7.70)\sqrt{7.001}<35.084$. The slope at the physical south sphere-to-bridge join equals $\sqrt{1-.998^2}<.063214$. The first turning point is the slope minimum between the sphere and the interior of the main negative band, since $u'=-k$. The [signed radius certificate](2026-12-06-e68bc6c3-R487-low-schur-physical-radius.md) gives $u(5.44979216741113)>.33434490$ in that same band. Since $\sqrt{-k}\ge(-k)/\sqrt{9.543}$ on the negative band, its action exceeds $.087767$. Therefore the actual frozen row satisfies $\ell(\partial_C R)>.005002$ radians per unit scalar constant. This is a finite path of genuine return maps on the frozen physical metric. For every $|C|\le.25$ the trial $v+C$ has $W_C=W+2C>.131$ on the band, with all Hessian entries unchanged. The same proof gives $Q_CW_C<1.722(7.70)\sqrt{7.501}<36.33$ and $\ell_C(\partial_C R_C)>.00483$ throughout this interval. The [2302-cell directed integral](2026-12-06-e68bc6c3-R487-final-negative-action-receipt.json) over the final physical negative band separately gives $\int_{t_-}^{t_+}\sqrt{-k}\,d\tau>.646945126466551$. Using it yields $\ell(\partial_C R)>.0368797$ at the chosen state and $\ell_C(\partial_C R_C)>.0356149$ over the entire constant interval. The positive lift orders are strict at every base angle. A circle rotation number can have rational plateaus; the full lift ordering does not supply the remaining coupled return and scalar equations. For the genuine R487 border, the center gauge is the southern physical mean minus the northern physical mean, and the amplitude anchor is the first nonconstant Möbius harmonic at the chosen latitude. A constant scalar shift vanishes in both rows. It changes the scalar PDE through its potential and the two individual cap mean responses. Splitting $\zeta=z+C$ with, for example, zero southern trace mean for $z$, the frozen scalar phase row therefore eliminates $C$ with reciprocal price $<27.117$ at this physical state. If $r$ is its target and $p_{\rm rem}$ is the value of that same row on all remaining scalar, real metric and label variations, use $C=(r-p_{\rm rem})/\ell(\partial_C R)$. Insert the resulting rank-one term into the scalar PDE, cap and remaining angular return equations. Both original gauge measurements act on $z$ alone. The true physical phase and amplitude metric columns and the KW border retain their own rows. [R487 gauge and amplitude definitions](2026-12-06-e68bc6c3-R487-scalar-bvp-kernel.mjs)

**Rotation units and the label equation.** Suppose the return used for the eventual nonlinear solution possesses an increasing $C^1$ diffeomorphism $H$, normalized by $H(x+l)=H(x)+l$, conjugating it to an irrational translation. Its invariant probability is $d\mu=H'(x)dx/l$. For smooth parameter variations the unnormalized angular rotation has derivative $\int H'(R(x))\dot R(x)\,d\mu(x)$. Indeed conjugation by the fixed $H$ reduces the family to an irrational translation plus a first-order continuous periodic displacement. Invariant probabilities of the nearby circle maps converge weakly to uniform measure, since every limit is invariant under the irrational translation. Integrating the lift displacement against these probabilities gives its rotation and proves the formula. Invariance of $\mu$ and the identity $H'(R)R'=H'$ cancel the two endpoint contributions exactly. One may consequently extend this scalar row to $H^1$ using only the volume operator. For the constant scalar column the same change of variables yields the preceding lower bound on the true angular rotation derivative, with $\sigma=H'(x)/J$ still of physical mean one on each section. For the dimensionless rotation divide by $l$; this gives a lower bound $>.0176087$ cycles per unit constant at a true conjugacy of this state, with the independent coarser bound $>.002388$. This step uses an actual conjugacy for the specified return; the finite fitted output label of the current trial does not certify that assumption. The reduced full-angular row above already applies to the current trial in the coupled lift-and-label equations.

[Final physical bridge certificate](2026-12-06-e68bc6c3-R487-low-schur-root-bridge-strip.md) · [Signed metric and true controls](2026-12-06-e68bc6c3-R487-low-schur-physical-radius.md) · [Radial Schur form](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Integer scalar-row audit](2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return.mjs) · [Short receipt](2026-12-06-e68bc6c3-R487-low-schur-first-order-optical-return-receipt.json)

## Measured full physical row and the two curvature-angle traces

Run 47669919167 at the same final physical field paid the oriented sign envelopes of $A$, the three scalar coefficients of $B_\zeta$, and both actual metric columns over **2952 closed meridional intervals**. The lower bound of $\Omega$ on the chosen base $\tau=5.44979216741113$ is $.63234425828$. For the full itinerary from that base the actual prices are
$$
 \|K_{\rm scalar}\|_{H^1\to L^2}<24.582827,\qquad
 \|K_\eta\|_{L^\infty}<2681.419,\qquad
 \|K_{\lambda_{\rm metric}}\|_{L^\infty}<309.713415 .
$$
Here $K_{\rm scalar}$ is the volume representative after the $H^{-1/2}$ conjugacy coboundary described above. The scalar argument has the ordinary material first-derivative norm on the negative band, or the dominating whole-annulus norm. The metric columns correspond to unit changes in each real R487 parameter. The compact phase support lies strictly between the turns, so this particular column does not move either simple zero. The amplitude still includes their possible motion.

For the spatial envelopes the source evaluates the true balanced field on each joint Bernstein interval, applies the meridional and angular Hessian formulas, and prices full closed angular cells on a 256-point full-circle grid. A cell-center value is enlarged by its maximum half-distance times the absolute angular derivative sum of the finite Möbius polynomial. Reflection evaluates both signs of the mixed Hessian and angular slope. Signed lower and upper interval sums along the appropriate full itinerary enclose the prefix and suffix integrals in the preceding formulas. On the two tiny outer enclosures of the genuine turn times the signed contribution is hulled with zero, covering any actual partial segment. A common exponential is factored out before directed scalar summation. The resulting scalar prefactor is below $8.546812$ and its exponent below $1.056490$; the metric prefactors are below $1170.125$ and $135.154$, respectively, with common exponent below $.829237$. The final displayed upper bounds use the unrounded receipt.

The singular part $-\dot k/(2m)$ of each true metric column is also included. On the true $.0004$-neighborhoods of both turns the actual directed curvature model gives $k'<-20.08264$ on the south and $k'>2.23012$ on the north. The separate flat-repair error is identically zero there. Thus on any overlap of length $h$ the inverse square root has integral at most $2\sqrt h/\sqrt{20.08}$ or $2\sqrt h/\sqrt{2.23}$, respectively. Elsewhere the source uses the closed radial upper bound on $k<0$ and refines if necessary.

For the curvature-angle interface let $q_0=\langle-wB_{\theta\theta}/\sqrt W\rangle_\theta$ on the actual turning latitude. With full material angle normalization,
$$
 1.00700399846<q_{0,S}<1.00700448658,\qquad
 .91952407671<q_{0,N}<.91953089148 .
$$
Here each actual $2^{-160}$ meridional root enclosure is enlarged to outward binary64 endpoints and inserted into the true balanced trace reconstruction. A separate 1024-point full-circle quadrature in the Möbius angle projects to the constant *physical* harmonic using its Jacobian. On Möbius width $.035$ the integrand before the angular Jacobian has modulus below $18$ by the whole-annulus certificate. The projection's geometric alias tail is included. These averages and the row prices require no fitted conjugacy or assumed high-frequency boundary inverse.

[Complete run receipt](2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices-receipt.json) · [Source and physical parameters](2026-12-06-e68bc6c3-R487-low-schur-optical-row-ci.mjs) · [Signed real angular and meridional sums](2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices.mjs) · [Independent true root brackets](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json)
