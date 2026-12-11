# R2115. Area and integrated mean curvature on the R2118 motion

**Proved reduction and numerical evidence.** The area and integrated mean curvature of a sphere can be matched to their initial values by a simultaneous normal offset and dilation under the hypotheses below. On the R2118 motion the computed parameters are small at the 33 measured phases. Enforcing these two scalar identities did not reduce the largest tested metric error.

## Two scalar conditions

Choose the outward normal and the sign convention for which the round sphere has positive mean curvature. Write $A=\int dA$, $M=\int H\,dA$ with $H=(\kappa_1+\kappa_2)/2$, and $\Delta=M^2-4\pi A$. On an embedded closed sphere the parallel surface at a sufficiently small signed distance $s$ has area $A+2Ms+4\pi s^2$ and total mean curvature $M+4\pi s$. Indeed, in principal directions the area factors are $1+s\kappa_i$, and the new principal curvatures are $\kappa_i/(1+s\kappa_i)$. Integration and Gauss–Bonnet give both identities. A further dilation by $\lambda>0$ multiplies area by $\lambda^2$ and integrated mean curvature by $\lambda$. Whenever $\Delta_0/\Delta>0$, the simultaneous choice
$$
 \lambda=\sqrt{\Delta_0/\Delta},\qquad s=(M_0/\lambda-M)/(4\pi)
$$
makes the resulting integrated mean curvature $M_0$ and discriminant $\Delta_0$ and hence the area $A_0$, provided $s$ remains within the tubular radius. This concerns the geometry of the parallel images. A material registration still has to be specified and its metric tested. Equality of integrated mean curvature across an exact bending needs the time-regularity qualification in [R2117](R2117-the-second-order-total-mean-curvature-test-for-a-common-metric.md). The formula above can be used as a choice of two constraints regardless.

## Responses of the physical sphere

The run integrated both charts on every original radial cell and 12 angle panels in a quadrant. The chart signs for outward orientation were $-1,+1$. Product Gauss orders 3, 5 and 7 were evaluated separately at $t=j/32$. Sample results from order 7 follow.

| $t$ | $A_t$ | $M_t$ | $\lambda_t$ | $s_t$ |
|---:|---:|---:|---:|---:|
| 0 | 29.693583368911547 | 20.540394469872304 | 1 | 0 |
| 1/4 | 29.69358332595519 | 20.54039435313446 | 1.0000000436346024 | $-6.2033349653\cdot10^{-8}$ |
| 1/2 | 29.69358331237933 | 20.540394428226847 | 1.0000000102571276 | $-1.3451774924\cdot10^{-8}$ |
| 3/4 | 29.69358334868775 | 20.54039442747242 | 1.000000015252875 | $-2.1557551406\cdot10^{-8}$ |
| 1 | 29.6935834349241 | 20.540394484105576 | 1.0000000025101303 | $-5.2355879599\cdot10^{-9}$ |

The smallest sampled absolute discriminant was 48.76722599 at order 7. The maximum sampled discrepancy of $\int K\,dA$ from $4\pi$ was $1.595\cdot10^{-6}$, $2.187\cdot10^{-9}$ and $5.969\cdot10^{-13}$ at the three orders. These are quadrature checks. The apparent drift of $A_t$ between the endpoints could become a registration-independent obstruction to $10^{-11}$ on the original unscaled images: every registration with spectral error at most $\varepsilon$ relative to $g_0$ requires $|A_t/A_0-1|\le\varepsilon$ by the two-dimensional area element. A directed enclosure of the two areas would be needed to infer that obstruction.

On 17 phases and 72 material points at each phase, the second check assigned the offset surface the points on the *original phase's* rays and differentiated that ray registration, using its actual first form. The maximum over these tests rose from $.63035$ ppm to $.96713$ ppm. At $t=1/16$ the two values were $.35974$ and $.96713$ ppm; at $t=1$ they were $.41975$ and $.41754$ ppm. Neither the finite phase parameters nor these ray tests certify the corrected film on the intervening space and time. The same-input refinement requirement of [R2118](R2118-one-ppm-on-a-single-thick-closed-motion.md) remains open.

## Reproduction

The complete program is the steiner.py block of the [workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/a3dbe4c2e69891cbe25e3bb8747844c9cb040095/.github/workflows/larger-6b811939-match-area-and-integrated-curvature-on-the-certified-sphere.yml). It reads the R2118 section-zero state from run 48822680241 and uses NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0. The integral and ray computations use floating-point arithmetic. [Run 48850473844](https://github.com/Rogerhu12/math-research-public/actions/runs/48850473844), job 150214231641, artifact 16558291640. ZIP SHA-256 `e96d73c4bd65f45f72c395d3e11ca8f6f67b4bf51bc2cbf9302f20f20ce9ce53`, steiner.json SHA-256 `968b71c14b7a6cda9270e37db46279e79174be156e25c2dfae02adf1fe353a6a`.
