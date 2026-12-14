# R4324. Free endpoint fields on the two pressure chords

On either frozen join of R3532 keep the original pressure sphere $X$ and its metric $G=g_X$ as in R3924, with zero initial graph and shift. At the two ends independently allow any fields $V_i,h_i$ satisfying the R3924 bounds and support conditions. Write $Y_i$ for the pressure endpoints, $N_i$ for their normals, $P_i=Y_i+\mathrm{avg}(h_iN_i)$, $T_i=I+V_i$. Use one sufficiently small common radius as in R3840. For chord fraction $p$ take the actual map
$$
 ((1-p)P_0+pP_1)\circ((1-p)T_0+pT_1)^{-1}.
$$
Interpolate on the common cylinder lift of R3892, extending by the identity outside. Use R3844 reflection, with $V_i^x$ odd in $x$ at zero and $V_i^q$ odd at $q=0,\pi/2$, all other parities even. Thus each label map fixes the two marked intersections $(0,0),(0,\pi/2)$ and all reflected copies, and also fixes both poles off support. Interpolation and inversion preserve these properties. The endpoint fields need not agree across the wait, only with the adjacent motion on their own side.

For any subinterval of length $l$ in $p$, with endpoint prices bounded by $A,B\le1$ ppb, the price at local fraction $s$ is bounded by
$$
 (1-s)A+sB+4s(1-s)l^2Q+
 5\cdot10^{-7}s(1-s)l|B-A|
$$
where $Q$ at joins 36 and 38 respectively may be taken as follows.

| Fields | 36 | 38 |
|---|---:|---:|
| Both free | .01545 | .02326 |
| One end unmodified | .01042 | .017 |
| No heights, one end unmodified | .006382 | .011682 |

Here $Q$ is the quarter-variance allowance, including metric transport. Alternatively use $\max(A,B)+l^2 Q$ by taking the larger bound before interpolation. Eight equal subintervals thus leave at most $.02326/64<.000364$ ppb extra.

**Geometry.** Before material composition the added differential has chart norm below $e=3.29\cdot10^{-7}$ by $|dN_i|\le10$. Thus the new normal differs by less than $1.58\cdot10^{-6}$ from the unperturbed chord normal by projection and stretch $.21$, and by less than $.000104$ from either $N_i$ by R4140. Before smoothing, in either curvature sign the loss is below
$$
 3.0238\,e(6+e)+8(1.58\cdot10^{-6})+.0000407
 +20(.000104)(2.92\cdot10^{-7})
 +(100+.000104\cdot50000)(3.62\cdot10^{-9})<.000061 .
$$
Indeed project the two endpoint increments before taking their convex combination, using R4140's bounds on the normal and tangent parts of $D^2N_i$. This fits the $.0001099$ full-support reserve of R4140. Difference averaging preserves the signs and linear interpolation. R4140's global comparisons apply, and each material inverse exists by contraction. In particular new moving pieces that meet the prescribed ends still need their own geometry tests.

**Price.** Use $G$-unit source directions as in R4192. For the squared transported length $d_p$ from the label map, $|d_p-1|<2.47\cdot10^{-7}$. The derivative in $p$ is below $4.94\cdot10^{-7}$ in absolute value by twice the R4192 differential bound, times $2(1+1.24\cdot10^{-7})$. Its difference from linear interpolation on the test interval is at most
$$
 c\,s(1-s)l^2,\qquad c=4(1.558\cdot10^{-14}),
$$
by the same second derivative calculation with doubled velocity and derivative bounds for the difference. When one end is unmodified take $c=1.558\cdot10^{-14}$.

Write $L$ for a bound on $\|d(P_1-P_0)\|_G$. The moving squared length differs from its linear interpolation by at most $L^2s(1-s)l^2$. Each endpoint height adds less than $1.402\cdot10^{-6}$ to $L$ by $2.92\cdot10^{-7}/.21+3.024(3.62\cdot10^{-9})$ before arbitrarily small smoothing loss. The old bounds are $5.051\cdot10^{-6},6.835\cdot10^{-6}$ by R4140. With no heights use $10^9 L^2/4\le.006377,.011677$ directly from R4116.

At the two tested nodes write $d_a,d_b$ for the denominators. Use
$$
 (1-s)d_a A+sd_bB=((1-s)d_a+sd_b)((1-s)A+sB)+s(1-s)(d_b-d_a)(B-A).
$$
The displayed price follows on division by $d_p$, since $4Q$ exceeds $[10^9L^2+(10^9+1)c]/(1-2.47\cdot10^{-7})$. Off support the chord test is unchanged. The maximum version uses $((1-s)d_a+sd_b)\max(A,B)$ directly. The endpoint comparisons and all interior prices therefore concern one and the same initial metric.
