# R2046. A single large-motion closed Cartesian sphere with an all-time tube and an image lower bound

**Computer-assisted proof for a finite position movie.** The same strongly spatially $C^2$ family of closed embedded spheres satisfies
$$
 D_0<3.314,\qquad \delta_{\rm mat}>.6649>.2D_0,\qquad
 \delta_E>.1457,\qquad
 \inf_{0\le t\le1}{\rm reach}\,P_t(S^2)\ \ge .33185>.1D_0 .
$$
Here $D_0$ is the whole initial diameter. The image bound is over unrestricted Euclidean motions. These are simultaneous bounds on the full sphere, including the intervening annuli. This object still fails the one-ppm metric requirement. The arguments below concern an actual finite motion and do not assume the existence of a nearby exact flex.

## Definition of the object

Use the [producer and tube test](../scripts/r2046/enclose.py). Its input is the section 0 output of [R2030](R2030-the-full-operator-on-two-finite-quintic-closed-motions.md), archive 16522856693, ZIP SHA256 6be703ad1974d72dd9eb329fa81ea975d0720251ae92ff72a0dab451834f6fc0. Convert the nine position nodes to a homogeneous degree-eight Bernstein representation, using the degree-six denominator of that solve. In detail, for the Bernstein collocation matrices $B_j$ and old positive coefficients $b$ put $L=B_8^{-1}\operatorname{diag}(B_6 b)$, $w=L{\bf1}$. Take the computed control rows of $\operatorname{diag}(w)^{-1}L$ applied to the old data, using the exact old endpoint rows at the two ends. The new time controls and weights are rounded once as in the producer. It is **these binary64 data as exact dyadics** that define the movie. This avoids treating the numerical change of basis as an exact identity. In all four parts the state archive inside the ZIP has SHA256 6cb39d1e94dd2f24dd80c4ebfd13c1e4884abc0fd03c38b6334adf553cac0427.

With $b^8_i(t)$ the Bernstein basis, at time $t$ take the combination with weights
$$
               w_i b^8_i(t)\big/\sum_{j=0}^8 w_j b^8_j(t).
$$
All $w_i$ lie between .01 and 16. The shoulder and disk have 108 and 60 cells respectively. Use their stored coordinates as exact and the physical disk radius as increasing coordinate. The stored upper endpoint of the shoulder is **defined from the matching disk jet** by the two exact chain rules of R2030 with the two stored seam derivatives. The redundant rounded evaluations there are ignored. Use quintic Hermite interpolation on each radial cell and angular order 14, with $X,Z$ cosines and $Y$ sines. Use central inversion and angular half-turn to extend through the waist. The zero conditions of R2030 hold in every Bernstein row by construction, including the polar order-two conditions checked in the rational conversion. This proves matching in $C^2$ and continuity in time in that topology on a connected closed sphere. There is no assertion of immersion based on this description alone.

## Exact conversion of the spatial jets

For a cell with lower coordinate $r_0$, width $h$ and variable $v=(r-r_0)/h$, let $p$ denote one of the scalar quintics. First subtract the initial quadratic and then solve for the coefficients of $v^3,v^4,v^5$ by the terminal two-jet. These operations use rational arithmetic. Write primes for derivatives with respect to $r$. Before angular multiplication the six fields on the shoulder are
$$
                  p,\ p',\ p,\ p'',\ p',\ -m^2p .
$$
The third and fifth are multiplied by the first angular derivative of the harmonic. On the disk the corresponding list is
$$
       p,\ p',\ p/r,\ p'',\ p'/r-p/r^2,\ p'/r-m^2p/r^2 .
$$
These are derivatives in an orthonormal polar frame with the flat polar connection. In the central cell use exact low-order cancellations, including the zero angular derivative on the constant harmonic. In other disk cells multiply the list by $r^2$ with the same scalar denominator. Use degree five or seven respectively. The coefficient of index $i$ for a power $v^j$ in degree $d$ is $\binom{i}{j}/\binom{d}{j}$, zero for $i<j$. Divide by the corresponding positive scalar controls.

For $0\le u\le1$ use $q=2\arctan u$ and its reflection $\pi-2\arctan u$. Divide $u$ into eight equal subintervals. In the first chart expand
$$
              (1+iu)^{14+m}(1-iu)^{14-m}
$$
in the two homogeneous coordinates of each interval. The real and imaginary parts divided by $(1+u^2)^{14}$ give the two harmonics. Common binomial factors cancel on dividing by the corresponding denominator coefficients. The reflected chart uses the multipliers $(-1)^m,(-1)^{m+1}$ respectively. This conversion is by integer products before the final divisions. Reflection in the vertical mirror gives the other half circle. The weighted matrix $W=\operatorname{diag}(1,1,.12)$ is invariant under this reflection and under the central inversion used to complete the sphere.

## Tube test on the joint control hulls

Use [R2034](R2034-a-convex-full-jet-test-for-the-moving-normal-tube.md) with $\rho=.33185$, $k=3.013$. A block contains the joint Bernstein controls of all six vector fields in the time, angle and radius variables, dehomogenized with the product of the three scalar weights. At each trial use the eight corner averages for choosing the fixed parameters. In the two-by-two Schur test multiply the last matrix in (1) by $\det L_i>0$ and use the adjugate. If a block fails subdivide one variable by rational de Casteljau at its midpoint. Every leaf meeting $t=0$ must also pass the bound $|P|<1.657$ on all its initial-face controls. This bounds the radius there by convexity. The first time index is retained in both children on spatial subdivision and only the first child on time subdivision.

Run 48788532311 at 2cb6e2a6cb04029c33c795fe0a19c4bdef4ce020, SECTION 0 through 3. Each takes the radial indices in one residue class modulo four separately on each chart, with every angular interval and all times. The minimum columns are downward summaries of the passed lower tests. The second determinant refers to the multiplied Schur matrix.

| Section | Starting blocks | Leaves | Max depth | Min $\det L$ | Min second determinant | Min support slack | Unresolved |
|---|---|---|---|---|---|---|---|
| 0 | 672 | 1175 | 9 | .04015 | .0000074 | .0214 | 0 |
| 1 | 672 | 1121 | 10 | .04015 | .0000069 | .0290 | 0 |
| 2 | 672 | 1113 | 7 | .04004 | .000000046 | .0348 | 0 |
| 3 | 672 | 1181 | 8 | .03999 | .0000019 | .0419 | 0 |

No time extension of sampled curvatures is used. All initial-face tests passed. The squared tilt bounds are below .248. Thus R2034 gives the full signed tube, including at the seam and polar limits. In particular $\rho k<1$ and the diameter bound gives $.1D_0<.3314$.

## Arithmetic allowance

Use round-to-nearest binary64, unit roundoff $u_0=2^{-53}$. The C++ test disables contraction and fast math. The scalar inputs to the first hull are rational before division except for the defining binary data, themselves treated as rational. The radial controls including harmonic multipliers are checked below 200 in modulus, the normalized angular coefficients below 2. A 15-term dot product therefore has absolute product sum below 6001. Including both integer divisions and allowing 40 rounded operations per term on its accumulation path costs less than $4\cdot10^{-11}$ per initial coordinate. The starting dehomogenized coordinates are checked below 100, and the positive product weights lie between $10^{-12}$ and $10^8$, with relative error below $8u_0$.

Even at the depth limit 18, at most $18\cdot28=504$ successive pair averages occur on a path. After $l$ stages the scalar weights have relative error below $(10+2l)u_0$ by positive averaging. In a dehomogenized pair average each of the two exact normalized multipliers has relative perturbation below $(30+5l)u_0$ including the rounded sum and division. Thus the increase in maximum absolute error is at most $101(35+5l)u_0$ at that stage, by convexity and the bound 101 on the approximate coordinates, valid inductively. This sum and the initial error are below the kernel allowance $2\cdot10^{-8}$. Underflows in products or sums of coordinates add less than $10^{-270}$ to this estimate. Scalar weights stay strictly in normal range.

In each vertex test the computed $C,\Gamma,a,\gamma$ may be used as exact choices. No accuracy of their estimation is assumed. Use the exact normalization of the chosen normal vector. The squared norm check within $10^{-13}$ and the three-term dot product error allow $3\cdot10^{-13}$ per component for this normalization. The R2034 sufficiency proof only uses a unit comparison vector, so it need not be exactly perpendicular to the rounded $C$.

For centers $x,y$ and radii $e,f$ the real product allowance before rounding is $(|x|+e)f+|y|e$. For the reciprocal at a positive center it is $(e/x)/(x-e)$. The additions and subtractions use $e+f$. The kernel enlarges each nonnegative allowance by a factor $1+2\cdot10^{-14}$, adds $10^{-15}$ times the absolute computed center and adds $10^{-265}$. These dominate the less than 20 rounding steps in an elementary allowance, the center rounding and subnormal roundoff. The reciprocal is used only after the determinant lower bound exceeds $10^{-8}$. The tests of positive lower endpoints use the sign of the rounded difference, which cannot give false strict positivity. The squared radius check reserves $10^{-10}$. For the tilt conversion, the added $10^{-12}$ in $d^2$ covers the rounded upper endpoint and the square root expression for squared tilt below .62. The support test uses $10^{-13}$ extra inside the squared norm of $Y$. The increase in $d^2$ by at least $9\cdot10^{-13}$ above its needed value also covers relative errors in both nonnegative subtractions since $d^2<1$. The final $10^{-10}$ covers absolute roundoff near cancellation of $\rho+\gamma/2$ and the remaining scalar comparisons. More explicitly $|\gamma|<400$ by the corner average bounds, and the subtractions and the initial lower endpoint can each be bounded by $10^{-14}$ times the sum of their magnitudes plus $10^{-12}$. When the reported difference is positive, the first magnitude is at most the computed difference plus the two subtracted terms up to rounding, so this allowance is absorbed by the two inflations and the positive difference.

## Two displacement witnesses on that same state

The [rational anchor test](../scripts/r2046/gram.py) uses the first ZIP below and the same inner archive SHA. Run 48789516020 at d7c26e7e4bfd25828578a07f3875143746bb0d35, both sections. At cardinal angles the evaluations need only the integer multipliers $0,\pm1$. They use the exact binary values of the two endpoint rows.

At shoulder index zero take the material labels $q=0,\pi$. They are antipodal. The squared length of the first position is greater than $1.3671^2$ initially and less than $.7022^2$ finally. Subtraction of the two registration errors therefore forces maximum error greater than $.6649$, also for an improper rigid motion with arbitrary translation. At shoulder index 98 and $q=\pi/2$ the final squared radius exceeds $1.8027^2$. Central inversion gives the opposite position. Since Hausdorff distance bounds half the difference of diameters for any alignment, the image error exceeds $1.8027-1.657=.1457$.

For reproduction use the R2030 native Python environment with python-flint 0.8.0, NumPy 2.2.6, a C++17 compiler and the artifact read environment of the workflow. The first script writes the precise motion for its tube test. The second reads the identified motion and also tests the Gram. In particular the exact radial comparison at the two ends already fails one ppm on this state.

Uncommitted geometry ZIPs by section with SHA256

- 16524547854  91ac572bf1b70370ad9b54c281f49664489ed8f3e0485bb31ea11bffd11f6da8
- 16524602375  b2eba61717d6798a6eca88b4c2a63907350752584cf3734a3ab194085f84cbf1
- 16522809544  6eb70251bd92f40761eb7cb40569b2265983b8d2c8306c14cf6351efc01ba9a0
- 16523613396  7e226a7c376776ba0564822c6c3694a327ecff0b7622febaf6e27c49ce2f092c
