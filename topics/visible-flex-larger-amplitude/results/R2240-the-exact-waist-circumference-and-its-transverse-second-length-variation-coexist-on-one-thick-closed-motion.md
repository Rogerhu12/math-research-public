# R2240. The exact waist circumference and its transverse second length variation coexist on one thick closed motion

On the original R2151 physical motion an axis-preserving affine change and a marked material registration make the entire waist first metric and the second derivative of the length of its material parallels agree with the initial sphere for every $t$. The all-time reach of these same images exceeds $.33077493>.1D_0$, where $D_0<3.30655$. This calibration concerns the transverse variation integrated around the whole closed waist. It leaves a full-surface metric equation to solve.

Write $s_t=|F_{tq}(0,q)|$, $F_{tx}(0,q)=A_t(q)e_z$, $L_t=\int s_t\,dq$, and $K_t$ for the native waist curvature. The waist is a geodesic by reflection. Set $a=L_0/L_t$ and match arclength by $a s_t(\alpha(q))\alpha'(q)=s_0(q)$, starting at the positive axis mark. The four quarter-circle symmetries fix the remaining axis marks. Define
$$
 I_0=\int K_0 A_0^2\,ds_0,\qquad
 J_t=\int K_t(\alpha(q)) A_0(q)^2\,ds_0,\qquad
 b=\sqrt{J_t/I_0}.
$$
The interval calculation below shows $I_0<0$ and $|J_t/I_0-1|<.000050519$ throughout, so $b$ is positive, continuous, and $b(0)=1$. Apply $\operatorname{diag}(a,a,b)$ to the original physical sphere. In the material collar choose its longitude jet $\alpha$ and its transverse meridian derivative $A_0(q)/(bA_t(\alpha(q)))$ at the waist, with zero longitude derivative in the meridian direction. All quantities are smooth in $q$ and the transverse scale is positive. These jets extend to global $C^2$ diffeomorphisms. One explicit extension first flows a longitude isotopy with a cutoff even in signed $x$, constant near zero, then flows $x c(q)\partial_x$ with the same cutoff. Its derivative on the waist is $e^{c(q)}$, chosen for the required transverse scale after the longitude map. Both flows respect reflection and can be the identity outside the collar. At $t=0$ their generators vanish.

The new two coordinate tangents on the circle have lengths $A_0,s_0$ in absolute value and are perpendicular. The waist formula for horizontal jets $B=F_q^x,\ C=F_q^y,\ D=F_{xx}^x,\ E=F_{xx}^y,\ G=F_{qq}^x,\ H=F_{qq}^y$ is
$$
 K=\frac{(BE-CD)(BH-CG)}{A^2(B^2+C^2)^2}.
$$
Thus the affine change divides $K$ there by $b^2$. The geodesic second variation with normal variation $A_0 e_z$ is
$$
 L''(0)=\int\bigl[(\partial_{s_0}A_0)^2-b^{-2}K_t(\alpha(q)) A_0^2\bigr]\,ds_0 .
$$
Its derivative term is the initial one, and the curvature integral is exactly $I_0$ by design. The second variation does not depend on the acceleration of this material variation at a closed geodesic. The certified common value lies between .26242723 and .26903310.

## Whole-circle, all-time return

The native source uses the R2365 seven true waist jets in each of three actual time slabs. Write $V=(BE-CD)(BH-CG)$ and $Q=(B^2+C^2)^2$. The product difference $V_tQ_0-V_0Q_t$ is formed after clearing the positive time denominator. The spatial degree is at most $8\cdot57$, the time degree at most four times the frozen numerator degree. On each longitude cell a sixth-derivative bound controls six-point integration of this signed numerator against the initial inverse seventh speed power. The enclosure accounts separately for variation of that weight, the true speed ratio, the arclength phase shift, and the $A_t^2-A_0^2$ bound from R2365. The time numerator and the common fourth-power denominator are paired on the same local cosine-angle cell. The intervals for $I_0/(2\pi)$ lie inside $[-.03891500,-.03789717]$. The code constructs the following outward bounds. The last column uses the affine two-point reach inequality.

| Native time slab | Upper bound on $|J_t/I_0-1|$ | Lower bound on reach |
|---|---:|---:|
| $[0,1/4]$ | .000010433945 | .33079482269 |
| $[1/4,3/4]$ | .000026950284 | .33078662746 |
| $[3/4,1]$ | .000050518541 | .33077493342 |

The horizontal scale differs from one by less than $4\,10^{-9}$ by R2259. Both waist marks of the original terminal material witness stay fixed under the registration, and their terminal horizontal radii are below .711. The material witness consequently stays above .66365449. By R2371 the original whole-time radius is less than 1.805447. The largest absolute change of an affine singular value is below .000025260, so each corrected point is within .00004561 of its original physical image at the same geometric parameter. The initial image agrees exactly. The original R2151 image displacement lower bound .0653545 therefore remains greater than .0653088. The exact waist and transverse scalar do not establish the full spatial one-ppm condition on this affine variant.

The [immutable generator](https://github.com/Rogerhu12/math-research-public/blob/1aa257de1ace41b545b9acd9ead8dc50adcbbdce/.github/workflows/larger-6b811939-osc-frozen-metric.yml) restores the original 320-bit Arb waist coefficients and contains the complete $\mathtt{index\_native.py}$. [Actions run 48937763903](https://github.com/Rogerhu12/math-research-public/actions/runs/48937763903) used 3,072 time and 6,144 longitude subdivisions in each slab, positive denominator enclosures, and the endpoint symmetries. The reported radii refer to the original material diameter bound in R2194.

| Slab, job, artifact | JSON SHA-256 | ZIP SHA-256 |
|---|---|---|
| 0, 150515123273, [16602938844](https://github.com/Rogerhu12/math-research-public/actions/runs/48937763903/artifacts/16602938844) | a2a5606cc9ae42754049f0a4623361277375f53d1e0c70c429d301ad5d738e1e | 49eb2fe4811623693d4418cc7f0b3ad50f3764fa24548deab9d8e60095821f87 |
| 1, 150515123293, [16603436506](https://github.com/Rogerhu12/math-research-public/actions/runs/48937763903/artifacts/16603436506) | 94859d91619993dc79c5b53760398b0a3c08220a69a4a91a7744f9aabeff055d | ee0ae6d51d2170ea07d0f2b98c25dc979df630e2e18daaba81099f8fa4b65ff5 |
| 2, 150515122961, [16602509499](https://github.com/Rogerhu12/math-research-public/actions/runs/48937763903/artifacts/16602509499) | 90911c5df5fa68207815563656c762e8aacb92e40d1f32c2aed4d6ad613b2cb1 | ccd092e4597970384fc7080fb09033aea153c84b5e697ea6b699f6d4c514f1a6 |
