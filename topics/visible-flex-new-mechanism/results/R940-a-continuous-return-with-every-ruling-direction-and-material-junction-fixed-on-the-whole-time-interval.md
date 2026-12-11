# A continuous rolling return with all the material junctions and all nine ruling directions fixed

The [crossing and moving-end calculation](./R940-any-exact-extension-of-the-twenty-one-unit-roll-needs-negative-curvature-within-point-zero-zero-two-two-five-of-each-rim.md) on the 21-unit body motivates changing the actual domain and all the return surfaces. Here the material start and end lines of every cylindrical turn, including their intersections with both boundary components, are fixed for the entire path. Only the nine **curvature amplitudes** need to vary. The construction gives an exact continuous path of $C^2$ isometric immersions of a flat annulus, with absolute curvature below $1.070$. Moreover turns five through eight (one-based) have uniform strict positive amplitudes throughout. They provide fixed open sets on which a common nonflat extension can be sought without either a moving knot or a vanishing curvature. No closing disk or ball assertion is used in this result.

## The new domain

Use $u$ modulo $21.5$, represented symmetrically, with transverse coordinate $v$. With the old [smooth half-width](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md) denoted by $w_0$, use
$$
 a=3.915,\quad W=.06,\qquad
 w=W+(w_0-W)\left[1-S\left(\frac{|u|-3.88}{.035}\right)\right],\qquad |v|\le w.
$$
Here $S$ is the clamped quintic. All thirty marks survive since their planar radii are at most $3.88$, as do the two rigid windows centered at $|u|<3.21$. On $|u|\le a$ retain the original smoothed directrix, the axial extrusion and $x=u\cos t-v\sin t$, $Y=u\sin t+v\cos t$. The signed time parameter is $t\in[-.43,.43]$. The former support estimate applies since the width has only decreased. The entire end section at $u=a$ lies on the straight part of the directrix, with $x>3.52$. The [even-roll material lower bound](./R940-an-even-roll-with-far-marks-four-midline-equations-and-only-one-free-disk.md) therefore remains $2.7729$ for any complete motion retaining this core.

## Fixed straight pieces and moving turns

Put $q_0=0$ at the start. Choose $q_i$, $1\le i\le9$, as the binary numbers given by the Q list in the parameter file, with no time dependence. The initial zero only specifies a cut on a planar piece. The preceding rolled plate already has zero second form there. Put
$$
 g_i=.06\sqrt{.02^2+(q_i-q_{i-1})^2}+.003,\qquad
 L=\frac{10.75-a-.003-\sum_{i=1}^9g_i}{9}.
$$
In the order $i=1,\ldots,9$ take a planar connector of midline length $g_i$, then a cylinder of midline length $L$. End with a flat length $.003$ to the midpoint $u=10.75$. On the cut bordering a cylinder at midline abscissa $s$ use the line $u=s-q_i v$. Each initial connector has width in $u$ greater than or equal to $.003$ on every $v$ section. The cut joining the two flat halves is the oblique line $u=10.75-q_9v$, not a constant-$u$ section. The total central gap between the last rulings is $.006$ with equal slopes. The other half follows by the fixed spatial half turn and material central inversion of the even roll.

For a time-dependent control $b_i$ the signed mean $uu$ coefficient is $k_i=b_i/(1+q_i^2)$ in the convention of the even roll. Use the same quintic ramps of length $d=.00072$ at both ends, with constant plateau $k_i L/(L-d)$. In particular, the first and last material abscissas of a ramp are independent of $t$. The physical formula on a cylinder at $(s-q_iv,v)$ is $X(s)+v(V(s)-q_i T(s))$. The ruling vector is constant. The formula differentiates to the orthonormal frame in material coordinates, agrees on both bounding rulings with the intervening flat maps through the second jets, and works also at zero amplitude.

## Solving throughout time

Use the [script](../scripts/r940_nine_frozen_ruling_directions_and_stationary_endpoints_of_the_actual_rolling_return.cjs) and [parameters](../computations/20261211-continuous-return-at-material-stationary-ends-of-the-turns.json) for run 48697010808. Run Node from the repository root with the parameter path followed by the output directory. Only the listed local modules and Node built-ins are needed. The output stationary.json has SHA-256 30e0869c78767917f2265d6d7ee0a96fdbc9d787511a1b6af8c6a39037603393. Its ordered nodes contain the proposed controls and four transverse columns. The 17 starting controls in the parameter file are seeds for numerical correction. The file can equivalently be checked by parsing the stored node controls and transverse matrices, reevaluating each node bias by the one-dimensional interval circuit and testing each adjacent pair with box. The separate seed generation and any particular numerical least-squares convergence are immaterial.

Here are details of the changes to the [all-time contraction proof](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md). Use its orthonormal $(e,Y,H)$ frame and the origin at the average of the **old** directrix end positions. With $c=\cos t$, $s=\sin t$, $h=ac-4.11$, the new initial data are
$$
 X=(X_0+h\cos\gamma,as,h\sin\gamma),\quad
 T=(c\cos\gamma,s,c\sin\gamma),\quad
 V=(-s\cos\gamma,c,-s\sin\gamma),\quad
 N=(\sin\gamma,0,-\cos\gamma).
$$
This uses the same enclosure for $X_0$ as before. All propagation increments use the exact integrated formula in that proof, including its sixteen-cell endpoint integration, one-cell differentiated enclosure, checked scalar root intervals and seven component midpoint-radius arithmetic. The new constants $.0004$, $.06$, $.003$, $10.75-a-.003$ and $1/9$ fit the same scalar allowances. The length check gives $.69<L<.70$. The code's initial kinematic proposals use a different vertical origin, irrelevant for the four residuals. In the new order these residuals are $X_e,X_Y,N_e,N_Y$ at the midpoint. Vanishing puts the position on the fixed axis and both tangents perpendicular to it. Hence at the central flat the two constructions match exactly.

Set $D=16\cdot8192$ and take the phase at integer index $j$ to be exactly $.43(2j-D)/D$. This includes both signs in one solve. Interpolate the two nine-vectors and their $9\times4$ transverse matrices on each accepted interval with affine parameter $\lambda$, writing the control as $b(\lambda)+B(\lambda)y$, $|y|_\infty\le3.1\cdot10^{-6}=\rho$. For the resulting four residuals $G$ use the map $y\mapsto y-G$. Its Lipschitz bound is the maximum absolute row sum for $I-G_y$. The center error is at most the larger endpoint bound plus $\sup |G_{\lambda\lambda}(\cdot,0)|_\infty/8$. The sum of the Lipschitz bound and this center error divided by $\rho$ is the joint cost. All bounds use the same full interval boxes. The exact integrated expression treats $k_i$ as the quotient above inside the circuit, so the derivatives include this conversion.

There were 2,049 ordered vertices and 2,048 accepted intervals, maximum dyadic depth 7 and no unresolved leaves. The maximum second derivative allowance after division by eight was below $1.59556\cdot10^{-6}$, the Lipschitz bound below $.280070$, and the maximum **joint** cost below $.746596$. The absolute curvature bound on the return was below $1.06956$. The columnwise lower bounds for mean $k_i$ on turns five through eight, rounded down, are $.29659,.41229,.17007,.30709$, respectively. The dummy separation field minSep in the closure script has no geometric meaning and is not used. These are closure and curvature calculations.

The joint bound proves existence and uniqueness in every specified correction cube for every phase, and continuous dependence there. Adjacent endpoint predictors and matrices coincide so uniqueness identifies the roots at shared nodes. All physical formulas, including at a change of sign through zero, are continuous in the controls through the spatial second jets. This yields the asserted continuous family. The fixed-metric problem still requires both free boundary components to be filled. In particular an assertion that **all** turns stay away from zero does not follow from the four lower bounds.