# Direct complete transmission past the first seven groups

Use the actual R607 positive wings with both regular disks, all negative material characteristics, the true cap on receipt and the same normalized reference height at each optical endpoint. For **every** input supported in $24576\le |j|<75000$ and output on $|j|\ge524288$, the complete Wronskian transmission costs less than $10^{-8}$, in both directions. The corresponding raw block *after removing the first insertion* costs below $10^{-6}$. The large separated rectangles in [the three-wave form](R634-the-three-wave-return-inside-the-twelve-group-estimate.md) can therefore be replaced while keeping the common first-insertion bound exactly once.

## Reconstruct the whole wave at a nonzero optical input

Use the [two cap arms in physical Wronskian units](../notes/2026-12-09-e68bc6c3-R634-complete-distant-arms-of-the-physical-meridian.md) and their [two-contour clock](../notes/2026-12-09-e68bc6c3-R634-two-contour-hardy-propagation-on-the-physical-clock.md). We change the initial chart: the prescribed slow height is $y=m^{-1} d(D)^{-1}x$ on the **optical** circle. Put $K=75000,\ J=524288$. Suppress a common factor $e^{.00075K}$ on all propagated quantities until the final estimate. For unit $\|x\|_2$, on either contour at $.00075$,
$$
 \|y\|_2\le3d_0,\qquad
 \|3y_Z\|_2\le (225000+9K)d_0,\qquad
 d_0=(1+K)^{1/6}/.44 <14.760 .
$$
Indeed $|m^{-1}|<3$ on the [original .00079 strip](../notes/2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md); the radial Cauchy margin in the angular variable is $.00004$. These bounds already include both signs.

Use H(l,A,B)=\sqrt{(l^{-1}+l/3)A^2+5l^2 B^2}$ for a lift of height norm $A$ and physical derivative norm $B$ (both cap coefficients $k_t\le60$). The incident lift costs
$$
 H(.00010,3d_0,(225000+9K)d_0)<5333 .
$$
To obtain the pressure on the full $.00070$ strip, the test lift on one sign costs $H(.00055,1,3/(e\cdot.00005))<50.55$. The cap constant is at most 1034 for each launch. Use both signs, then the curvature composition on the original radii $.000495$ south and $.000585$ north:
$$
 \|P\|\le5(1.237)\sqrt2(1034)(5333)(50.55)<2.45\,10^9 .
$$
The same upper bound covers $rY$ and $Mu$. Indeed composition of $y,y_Z$ with $\psi^{-1}$ costs at most 1.237; division by $\psi'$ costs at most 2 there by the original inverse strip estimate. The remaining multipliers are bounded by $1/\sqrt{1.0019(.612)}$, $r=.024495$ and $M=1.3$. This is a bound on physical pressure as a **density**, so no further curvature measure factor occurs.

With the old complete propagation bound put $U=13000000(2.45\,10^9)$. At either receiving end the incident height and conormal in the optical label have Hardy costs $Y=4.3U$ and $P_o=2.5U$ on $b=.000273$, using the smaller of the two old received widths. Now take $\alpha=.000260$ and the same derivative loss on the available smaller substrip:
$$
 L_y=\sqrt2 Y H(.00034,1,3\sqrt2/(e(b-\alpha)))<2.07\,10^{19},
\quad L_J=3 H(.000035,1,3J)+30000(.000035)\sqrt5<630.
$$

The complete terminal formula for the Wronskian then gives
$$
 \frac{\sqrt2(1+J)^{1/6}}{.44}
 [1034L_y L_J+3\sqrt2P_o]\ e^{.00075K-.000260J}
 <4\,10^{26}(1.70\,10^{-35})<10^{-8}.
$$
One can check the scalar exponential by summing the first 151 nonnegative terms for its reciprocal. The high tent is evaluated at $J$ since $\alpha J>7/6$. No lift length in this calculation cuts off an actual cap solution. Reversing launch and read in the real Green identity gives the transposed form, with the same bounds.

## Subtract the right block

The original free and mean terms vanish between these two sets. The ordinary joint first insertion will still be charged on the entire union. Its separated compression is tiny by a **different** contour. Use [the wider true-foot estimate](../notes/2026-12-10-e68bc6c3-R634-two-common-time-measures-on-the-wider-feet.md), translating the high foot by $.000650$ with the decaying sign. The other foot stays in $.00130$. The integrated high-foot density with $z^{-1/2}$ is below 24142, so the unweighted price is below 50000 by $\sqrt z<2$ (the middle $z<.396$ times at most $6.092$ from the inward negative log variation in the clock estimate, with the cores bounded directly). The beta multiplier on either spatial or temporal sign has CDF price below 4.199. At the low order use pointwise Cauchy–Schwarz over its angular magnitudes. By [the two-temporal split](../notes/2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.md) the modulus of the **raw** insertion between the indicated sets is at most
$$
 10^4(4.199)^2(50000)\sqrt{2K+1}
             \exp(-.000650J+.00130K)<10^{-80}.
$$
Indeed the high carrier is evaluated on its own contour with $L^2$ cost one after extracting its exponential. The scalar low evaluation costs at most the square root factor times its exponential before the CDF price. Use the two beta integral decompositions with the order-diagonal contractions before the high read and the low pointwise sum. The factor $10^4$ more than covers the original 128 sign and temporal allowance, both reference normalizations (the real endpoint-line coefficients have modulus at most one) and the common $1.000003$ reserve. Hence the high leg does not incur a count of high orders. The contour is applied at each real material time to both terms of the reference lines; the middle of the **complete** physical propagation was instead estimated in the preceding section.

Multiplication by the exterior phase and sign preserves the two projections. The raw form includes a factor of modulus $1/\sqrt3$ on the complete Wronskian. Subtraction of the separated first term therefore permits the price $10^{-6}$ for each ordered non-first rectangle between groups $0,\ldots,6$ and group 8. Group 7, beginning at 75000, is not included. Both directions against the unbounded tail above group 8 keep their earlier bounds.
