# Fixing the actual latitude on the two closed-angle meridians

Use the center and the **same true solution** of [spatial closure](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) and the [two-leg comparison](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md). Put $T=\tau-S_0$ as in [R494](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md). On the wide axis $\theta=\pi/3$ use $p$ at the midpoint of the two R489 knots 410 and 411. There is an actual $p_0$ on $\theta=0$, $.55255<T(p_0)<.55465$, such that a rotation by $\pi/3$ about the **true spatial axis**, with the appropriate sign, takes the direction of $p$ into the direction of $p_0$. The comparison uses no extension of the true immersion to the pole.

## A matrix comparison through the entire southern wing

For the [explicit scalar](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md) $v_A$ use the same body vector $z_A$, raw density $N=w^2F_A/W_A^{3/2}$ and skew connections $A_\tau,A_\theta$ as in spatial closure. Start the frame $P$ on its **genuine small southern cap** and propagate along each fixed physical angle to the middle $m$ by $P_\tau=P A_\tau$. Use one common rotation to make $P(m,0)=R_A(m,0)$, where $R_A$ denotes the development obtained first by the angular equation at the middle. The cap frame has the correct angular equation at the cut by full second order matching. For $D=(P_\theta-P A_\theta)P^t$, differentiation and the curvature identity give
$$
 D(m,\theta)=\pm\int_{\tau_{\rm cut}}^m N(\tau,\theta)[P(\tau,\theta)z_A(\tau,\theta)]_\times\,d\tau .
$$
In particular, for $0\le b\le\pi/3$,
$$
 P(m,b)-R_A(m,b)=\pm\int_0^b\!\int_{\tau_{\rm cut}}^m
 N [Pz_A]_\times P(m,\theta)R_A(m,\theta)^t R_A(m,b)\,d\tau\,d\theta .
$$
Indeed $(P R_A^t)_\theta=D P R_A^t$ on the middle. These formulas hold on crossing the matched time faces by piecewise integration.

The matrix multiplying $N$ has norm at most 4. Its two first derivatives are bounded by 2 and 4. To verify this use the southern bounds in spatial closure, $w<2$, $|z_A|<4$, $|N|<.0066$ on time length below 7. At every intermediate time $|D|<7(.0066)4<.185$ in operator norm. Thus $|(Pz_A)_\tau|=w$ and $|(Pz_A)_\theta|\le w+4(.185)$. The last rotation product contributes at most $4(.185)$ to the derivative. This avoids any differentiation of the physical second form.

Taper the rectangle inside on each edge by a linear ramp of width $h=10^{-9}$ (use the minimum with 1 and with the opposite ramp). Extend by zero. Each matrix entry has material $H^1$ norm less than $10^6$ even before angular normalization, by the triangle inequality and
$$
  \sqrt{(16+4+16)7(\pi/3)}+
 4\big(\sqrt{2(\pi/3)/h}+\sqrt{14/h}\big)<10^6.
$$
Averaging the test by rotations and reflection can only decrease this norm. The complete [material dual bound](../notes/2026-12-09-e68bc6c3-R628-actual-raw-to-type-linear-response.md) pays $2\pi(1.220\,10^{-15})10^6$ per entry in the unnormalized integral. The discarded strips cost at most $.0066(4)2h(7+\pi/3)$ in operator norm. Using three times the maximum entry for the first cost proves
$$
 \|P(m,b)-R_A(m,b)\|_{\rm op}<3\,10^{-8}.
$$
The same estimate holds at every time between the cut and the middle because both frames then solve the identical radial equation. The comparison concerns the two placements of the approximate scalar. Neither requires flatness on the positive wing.

## Actual polar comparison on the same metric

Here are details of the input margins, also on the far positive pieces. Write $v_c$ for the bare R494 scalar. On the annulus between its small cuts
$$
 |v_A-v_c|<4\,10^{-9},\qquad |\partial_i(v_A-v_c)|/w_c<5.2\,10^{-6},\qquad
 |\log(w/w_c)|<4\,10^{-12}.
 \tag{1}
$$
For the metric use the R607 bounds $1.235(8.449\,10^{-13})+|\xi|(7/2048)^2$ with $|\xi|<1.699863\,10^{-7}$. For the degree-46 radial quintics $t$ the [full family estimate](../notes/2026-12-08-e68bc6c3-R606-explicit-polar-family.md) gives material $H^1$ norm $<1.954\,10^{-11}$. Use the [actual mesh and evaluation inequalities](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) with minimum element length $>.000384395$ and $w_c>.00972$. The constant plus 46 real cosine evaluations cost $\sqrt{93}$ in the normalized norm. The radial derivative on an element is quartic, with endpoint and interior evaluation cost at most $5/\sqrt h$ by the Legendre basis. Thus the radial derivative divided by $w_c$ costs less than
$$
 5\sqrt{93}(1.954\,10^{-11})/(\sqrt{.000384395}\cdot.00972)<5\,10^{-6}.
$$
For the value and angular derivative the radial value trace factor is below $1.01$. Use $\sqrt{93}$ and $(2\sum_{j=1}^{46}(3j)^2)^{1/2}$, respectively. This gives $|t|<2\,10^{-10}$ and $|t_\theta|/w_c<1.7\,10^{-6}$. The seven narrow-response slots cost $<3.300\,10^{-9}$ each. The pulse is confined to $w_c>1.58$, with value factor $(7/2048)^2$, radial factor $7/2048$, and the R607 held angular factor $A_3$ (use $|A_3|<2.32$ and $|A_3'|<2500$ by the degree bound 1062 and real Bernstein). Both end lifts have zero value at the cut. Their initial slopes and accelerations in the width-.019 bounds of the polar construction give costs below $10^{-10}$ for value and both normalized derivatives. For instance on length $l=2^{-16}$, the slope and acceleration basis functions in unit coordinate $x$ are $x(1-x)^3(1+3x)$ and $x^2(1-x)^3/2$, multiplied by $l$ and $l^2$. One can use 40 for each unit first derivative and 100 for conversion of the analytic value to one real angular derivative. The slope and acceleration bounds are $2.734\,10^{-14},4.481\,10^{-11}$, respectively. This proves (1).

By R494 the two cut caps belong to the regular charts, with their Dirichlet variations and mean displacements bounded in the full family estimate. In particular the genuine southern disk has length $<.01834$ and principal curvatures of magnitude below 6. On the annulus (1) and R494 imply all three radius tolerances and the metric tolerance of [R489](R489-a-full-image-displacement-and-reach-tube-on-the-actual-threefold-scalar-reference.md), with $r_A=|z_A|$. More explicitly, $|r_A-\bar r|<.00000765$, and its two derivative errors divided by $w$ are below $.000060$. The metric ratio to the 848-node reference differs from 1 by less than $.000016$.

In the development $Pz_A$, on either mirror axis the vector $V=P e_2$ is radially constant because the mixed entry vanishes there. Its fixed plane through the center is inherited from the genuine disk. The unit direction of $Pz_A$ stays in this plane, with speed $\sqrt{w^2-r_{A,\tau}^2}/r_A$ by the radial equation. The speed never vanishes by positive absolute support and has the same orientation as at the cut. The two planes and oriented half-meridians are spaced by $\pi/3$ at the regular pole. Thus the two **axis integrals alone** in R489 apply. In particular the initial latitude difference at the cut is below $.000028$ in magnitude by the curvature argument there. At $p$ the integrated angle from the cut lies in $[1.07582529,1.07657530]$ and at the narrow endpoints in $[1.07510134,1.07733739]$. Throughout these comparisons the polar angles are between 1 and 1.2, using also the cut length and pole distance greater than 2. The wide-minus-narrow difference exceeds $.00012539$ at the lower endpoint and is below $-.00016276$ at the upper endpoint. Only the material radii, the cut comparison and the two radial velocities have been used.

## Passage to the actual spatial axis

The angular correction at $m$ changes the frame by at most $(\pi/3)10^{-8}$ between these mirrors. By the matrix estimate the second mirror unit normal differs from the one for $P$ by less than $4.1\,10^{-8}$, while the first is identical. The spatial axis is the normalized cross product of the two mirror normals, with its sign chosen towards the same pole. Both cross products have length $\sqrt3/2$, so the two axes differ in angle by less than $10^{-7}$. All positions here are relative to the respective centers, in the aligned coordinates of spatial closure.

The selected wide point and the entire narrow interval have $\tau>5.184$ and $\tau<m$. In the cumulative [spatial comparison](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md), the southern snapshot on $[5.151480403701869,5.151864799170436]$ gives $D_X<.000001807$ back to the middle. This uses the nonnegative increments and the same output and hash as in that proof. Adding $4(3\,10^{-8})$ gives position error below $.00000193$ relative to $Pz_A$. With reference radius $>1.0839$, the angular error is at most $\arcsin(.00000193/1.0839)<.0000018$. Consequently each of the polar angles changes by less than $.000002$, including the change of axis. Both strict signs persist. By continuity a true narrow point has the same true polar angle as $p$.

Both true directions are on their respective mirror planes through the chosen true center. Their transverse components have length greater than $.8$ in unit directions. Hence the oriented half-planes are the continuations of the ones on the regular cap. Explicitly, the normalized transverse vectors change by less than $.00001$ by the preceding estimates. The product of the two spatial plane reflections has order three. Of the two possible separations $\pi/3$ and $2\pi/3$ only $\pi/3$ is compatible with those vector bounds. This proves the claimed exact phase alignment.

## Both placements on longer intervals

For subsequent use the frame comparison works independently from either genuine small disk, aligning each radial development at $(m,0)$. For $|\theta|\le\pi$ on either complete side it costs less than $10^{-6}$ in operator norm. Here are generous uniform bounds. The full clock is in $[0,12]$ with both lengths from the middle less than 7. Use $w<3$ (on either positive piece $w$ is concave in polar arclength, with initial slope one, and that length is below $.01834+2.104(1.001)(1.279124)<2.73$ by the 227 and 254 panel integrals of $w/r$ in R494 and (1), while the negative band has $w<2$), $|z_A|<4$ by (1), $W_A>.6$, $|F_A|<.000763$ by R607 and [R614](R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md). Thus $|N|<.015$ and $|D|<.42$ on either side, giving both first derivatives of the matrix integrand below 7. With $\pi$ replacing $\pi/3$, the unnormalized tapered test still costs less than $10^6$ and each discarded strip has area at most $7h$. The resulting matrix comparison follows from the same raw dual bound, reversing the integration limits on the north.
