# Longer flat leads on the two-pole meridians close four diagonal strips past a direction reversal

**Proved.** There is a further common-metric motion of the sphere with eight holes from the [oblique transverse construction](R940-a-revised-oblique-four-strip-motion-with-different-angles-and-an-integrated-bound-for-neighboring-bends.md). Its terminal transverse strips can pass the diagonal symmetry plane before the common end of their two halves. The local planar overlap on the symmetry axis and the global opposite-center comparisons suffice for embedding, without ordering the transverse paths by a coordinate. The lower and upper leads are length $.60$ on all four meridians. The new object has $D<9.4$, $\delta_{\rm mat}>2.89$, $\delta_{\rm E}>.20$, absolute principal curvatures below $1.015$ and the same global two-sided normal-ball separation at radius $.944$. These statements concern the prescribed part. A completion must still extend its metric across all eight holes.

## Construction and verification parameters

Use [the longer-lead verification script](../scripts/r940_close_the_four_diagonal_strips_with_longer_flat_leads_past_a_direction_reversal.js) with Node and no arguments. In the [first closure proof](R940-four-diagonal-transverse-strips-close-exactly-through-the-entire-opening-of-the-two-pole-meridians.md) replace the initial half-strip coordinates by
$$
        X=(A+Tz/\beta+\lambda u_0,\ .60,\ -w-z(d-u_0))
$$
and take $\ell=4.3564245$, $u_0=.5410781$. Use its nine new material direction pairs from $\texttt{directions}$ and $25$ guide rows at fractions $j/24$. Use $12288$ intervals for the trial arrays and the continuous contraction proof. Keep the same meridians, polar geometry and profiles away from the transverse lead stations.

The constants in the closure verification are unchanged, with the following justification for the larger trigonometric input. All angles used are below $1.86$ in absolute value; in the update coefficients themselves $\psi_i$ has magnitude below $1.76$, the direction differences are below $1.4$, and $\alpha_i$ separately enters the tangent diagnostics. At magnitude $1.86$ the absolute Taylor term sum is below $3.3$, so even $40$ relative errors of unit $2^{-53}$ cost less than $1.5\cdot10^{-14}$. The omitted Taylor terms are below $3\cdot10^{-20}$. The old scalar bound $2\cdot10^{-14}$ still applies. For the divided functions the arguments have magnitude below $.49$ on the actual trials including the derivative offsets. The derivative norms in the contraction estimates still use $\ell<4.4$.

## Using separation in place of monotone path coordinates

The revised run gives
$$
 \rho<.00001070,\quad \Lambda<.117,\quad S<.002793,\quad
 B\rho<.000177,\quad\max_i |k_i|<.992,\quad \max_i r_i<8.922 .
$$
In particular the curvature correction from the interpolated controls is below $.000096$. The endpoint equations and contraction argument give the same matching of all four transverse bands on every time interval, including at shared anchors. The sign of the terminal normal follows as before.

The script also records the minimum of $V_2-V_1$ over the two end tangents of the ninth segment at the left anchors. It is less than $-.47$. The sample minimum of $X_1-X_2$ through segment eight is less than $-.216$. Yet $X_1-X_2>0$ at the start of every lead, and the final join is exactly on the diagonal. These strict sign changes persist for the true solutions, since the anchor errors in position and tangent are bounded by $6h+4.4(S+B\rho)<.014$ and $S+B\rho<.003$, respectively. Here $h=1.37/12288$. We therefore verify separation first.

Apply the [all-pairs verification](R940-a-global-two-sided-rolling-ball-check-on-all-four-nine-bend-strips-and-the-connected-two-pole-surface.md) to the leads of the new length and new cylinder bends. The meridian comparisons stay the same. The interpolation error from trial signed centers is below
$$
              335h^2/8+(4.4+.944)(S^2/8+B\rho)<.00096 .
$$
Successive trial signed centers differ by less than $6h+(4.4+.944)S<.016$. The separation after transferring the off-joint comparisons to the continuous path thus exceeds
$$
             \sqrt{(2r+.0045)^2-.032^2/4}-.00192>2r
             \qquad(r=.944).
$$
There are $12289$ anchors, $15\,901\,966$ initial segment-pair tests outside the disk comparisons, and $20\,550\,032$ visits with no remaining pair. For the joints the lower bounds on the nine mixed products exceed
$$
         (.810,-.007,.333,.262,.010,-.022,-.034,-.088,.074).
$$
Use the integrated positive diagonal coefficients of the previous result. Each is above $.086$, and the two meeting at joint eight exceed $.114$ and $.119$. Therefore every negative off-diagonal entry in the list still gives a positive definite two by two bound. At the first lead the new angles give a mixed coefficient above $-.10$ and the two diagonal entries at least $1$ and $.95$. The cutoff procedure and the exact correction to the rounded map fit inside the same curvature boxes of extra width $.0002$ on each side.

For distinct points of the rounded center paths, outside identified joins, these comparisons give **strict** separation of opposite normal centers. Coincident positions would have separation $r|N_1+N_2|\le 2r$, impossible. This proves injectivity on the center paths even through the coordinate reversals. The neighborhood argument from the earlier proofs now applies. At the symmetry axis the final plane regions agree after the prescribed plane half-turn, and at the leads the planar overlaps remain transverse to the meridians. Thus the same fixed positive-width and small graph choices give embedded neighborhoods. Their smooth local charts have the strict focal margin, so the global separation extends to the prescribed positive-width parts by the same compactness argument. This includes the optional saddle and elliptic side rectangles on the turning parts. As before the strips join the same oriented boundary intervals, so the result has genus zero and eight boundary circles.

## Initial size and displacement

On the first anchor the endpoint maxima of radius and absolute height, excluding the lead, are below $4.616$ and $1.002$ respectively. The starting lead has height of magnitude below $1.012$ and radius below $3$. Accounting for the $.014$ position budget and the interpolation error $1.005(\ell/9)^2/8<.030$ gives initial radius below $4.70$ and height of magnitude below $1.06$. The meridians and poles retain the earlier strict bounds. The same pole distance change and final width comparisons give both displacements in the statement after all small smooth changes.

All free boundaries now have new motion data from the longer leads and the different oblique profiles. Opposite-center separation gives no sufficiency assertion about the intrinsic distances in a completion.
