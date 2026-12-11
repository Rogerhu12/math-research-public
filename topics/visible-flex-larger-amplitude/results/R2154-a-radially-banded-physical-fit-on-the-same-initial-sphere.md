# R2154. A radially banded physical fit on the same initial sphere

**Numerical evidence with a rim truncation.** See [R2158](R2158-rim-support-in-the-radial-normal-operator.md) for the correction to the normal operator. Hold the metric and material coordinates of [R2150](R2150-uniform-gram-control-on-the-fine-physical-sphere.md) fixed. At two diagnostic times add a new Cartesian position field to its third-level movie. This experiment uses no fourth-level corrections. It tests whether the old angular or radial resolution is responsible for the residual. It gives independent time sections, without a continuous-time claim.

## Space and exact endpoint constraints

On both charts use clamped quintic B-splines with $n_x,n_y$ intervals. The knots are the physical end radius times $v-.38\sin(2\pi v)/(2\pi)$ at $v=j/n$. Use $L$ harmonics for each Cartesian component, odd horizontal orders through $2L-1$ and even vertical through $2L-2$, with the R2118 sine and cosine conventions. Order scalar radial coefficients by increasing shoulder radius and then decreasing disk radius.

The shoulder's last three controls are determined by the three disk rim controls. If $J_s,J_d$ are the endpoint value and two derivative matrices restricted to those three columns (the disk columns in reverse order), substitute $J_s^{-1}TJ_d$ with $T$ the three-jet transition of R2118. Invertibility follows from the triangular endpoint differences with positive knot lengths. At the waist or pole label the controls starting from the boundary by $b_0,b_1,b_2$ and write $a,b$ for the first two positive knots. A zero first derivative gives $b_0=b_1$. A zero value and second derivative give $b_0=0,\ b_1=a b_2/(a+b)$ since the first two derivative controls must agree. Use the former condition at the horizontal waist and disk mode zero, and the latter at the vertical waist and disk mode one. Disk mode two allows only $b_2$ of these three. Higher disk orders set all three to zero. The remaining terms at the pole are at least cubic in radius, giving the same Cartesian $C^2$ test as R2118. These substitutions preserve bandwidth when repeated controls are assigned to the free index nearer the interior. The linear mark fixes the horizontal waist position at zero longitude.

## Banded normal operator

Write $D_0$ for the radial derivative table and $D_1$ for the value table with physical polar division on the disk, using the radial derivative limit for nonconstant modes at zero. Write $Q_{f0},Q_{f1}$ for the angular value and derivative matrices for component $f$. Before the repeated-control substitution, a row derivative with respect to control $(n,f,i)$ is a sum over $u=0,1$ of
$$
 W_{\alpha fu}(r,q)D_u(r,n)Q_{fu}(i,q),
$$
with $W$ the weighted whitened Gram differential. For the normal entry joining $(n+s,f,i)$ and $(n,g,j)$, sum over $u,v$ the radial products $D_u(r,n+s)D_v(r,n)$ contracted against
$$
 \sum_q Q_{fu}(i,q)Q_{gv}(j,q)\sum_\alpha W_{\alpha fu}(r,q)W_{\alpha gv}(r,q).
$$
This is just expansion of the normal product. The program retained $0\le s\le5$ below the radial block diagonal. At the seam this discards terms at distances six and seven, so the solve here is for the truncated matrix. The final control substitution is a congruence. In scattering a single lower triangle, an off-diagonal pair collapsing to a diagonal contributes twice. The six block rows of width $3L$ fit in $18L$ stored lower diagonals including the main one. Fixed empty slots are damped independently. There are $(n_x+n_y+7)3L$ scalar slots in total.

In this run use the truncated damped normal inverse $H^{-1}$ and project a solution $y$ along $H^{-1}b$ to $b^Ty=0$ for the marked row $b^T$. This solves the constrained equations by substitution. The second right-hand side is the actual quadratic residual left by the first step, using the same weight and normal factor. If the two increments are $y,v$, update by $hy+h^2v$. The residual scale $s$ is the mean of squared whitened Frobenius errors plus $10^{-24}$. Multiply rows by $\min(5000,(1+|r|^2/s)^{p/4-1/2})$. Use diagonal damping $\mu$ times the normal diagonal floored at $10^{-6}$. The six triples $(p,h,10^{12}\mu)$ are
$$
 (2,1,3),\ (2,1,.3),\ (3,.8,.2),\ (4,.6,.3),\ (6,.4,.7),\ (9,.22,1).
$$

## Physical measurements

Use four midpoint-offset probes per radial cell and $3L+5$ midpoint probes in the longitude quadrant, with all chart ends and angular axes added. The held-out test uses six radial probes per cell and $4L+9$ angular probes with offset .237 and both ends. It reconstructs the full two-jet and compares against the initial physical metric. Errors below are maximum relative operator readings in units of $10^{-12}$. Time A is .015225383132953851, the R2142 early peak. Time B is .51953125.

|Time|$n_x,n_y,L$|Baseline|Step 1|Step 3|Step 6|Last peak curvature|
|---|---|---:|---:|---:|---:|---:|
|A|90,62,35|2612.105|2298.025|1354.312|934.235|3.00031823|
|A|140,96,51|2616.833|1351.989|795.641|537.720|3.00045704|
|A|214,144,70|2615.140|915.758|582.593|425.157|3.00050743|
|A|276,180,88|2616.488|873.830|546.563|404.471|3.00053318|
|B|90,62,35|929.276|1070.186|743.644|550.939|2.85073388|
|B|140,96,51|933.260|888.020|737.861|514.083|2.85066328|
|B|214,144,70|935.591|1177.739|864.026|546.031|2.85066925|
|B|276,180,88|933.696|1410.694|916.519|553.609|2.85071538|

The early residual decreases by a factor exceeding six from the finest baseline. The final-time-B discrepancy is concentrated on the waist at zero angle in the three larger spaces. Its maximum is slightly worse in the last two than in the second. The finest two first-step RMS errors on the training grids also change little in each test. These observations motivate a test of the shared reference-design variables or of new deformation directions. The full angular and time gaps and the solver tolerance remain open here.

## Reproduction

[band.py](../scripts/r2154/band.py) prints the whole program. Use the R2150 environment, SECTION 0 to 7 in table order, three OpenBLAS threads and GCC. The three previous basis groups are loaded using the R2151 hashes and their unique six-jet Hermite corrections are evaluated by Arb before rounding the low coefficients. Reconstruct each old chart and the exact initial design as in R2142. All readings here use floating evaluation. [Run 48881618235](https://github.com/Rogerhu12/math-research-public/actions/runs/48881618235) produced the following ZIPs by section, artifact and SHA-256.

```
Band 0 16571408764 25044f11de197b86c74ce27d2f0ccbd8d0f3164ee88f98e328a3b82b2fd657c9
Band 1 16570389399 461784558fa20382e3699e03ea0e3d6ac5c6e9f3dbe75a8158dc3faa48610209
Band 2 16571189183 c23512665c021bf999f45473a6a764190cce4945a76d50cb6349c7f1d358cfe3
Band 3 16571778410 f0beea0a54c0767491fa7cddc3c9a23a36a23e2b1b28810001b8b0fe27dc4612
Band 4 16571983002 61d22c5f7ac0dea0c5114581ca156b2589b399e7760ac403ef51e6e4f726fcae
Band 5 16570894485 728c9589d32783fd94ee731c1b10cc3aa8155b55b3908d0fc0d4f1ad379695e3
Band 6 16572732188 dd4f3d13aff751460e03c816c68a003dca6d4ca2aacd3d55dd42a33faa9b2e00
Band 7 16572767398 df9d8769b041cdd397a0a9f67973a9bfcf06191565f2bd0cc4926b667ddd570a
```
