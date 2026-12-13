# An alternating waist at fixed tilt coefficient with both parallel-diameter tests

**Numerical evidence.** The [script](../scripts/r940_shoot_the_alternating_height_waist_and_measure_both_shift_diameters.js) fits the nonplanar-waist data of a rotational metric, integrating the upper profile and a whole ellipsoidal pole. It uses Node with no dependencies. By default it fits 8, 12 and 16 nonconstant modes and then evaluates the last fit at 22 modes without changing its parameters. Pass `--parameters` to display the waist data, or `--two` for the first two fits followed by the fine evaluation.

The opposed waist heights differ by about $.03092$, but the largest axial pair discrepancy found at another parallel is about $.1121$, over three and a half times as large. On the sampled grid both [parallel-diameter tests for the whole angular shift](../results/R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md) give the same value. This is still only about $.0142$ of the sampled diameter. The profile is a possible starting point for changes in the curvature distribution. It does not solve the amplitude or image-change conditions.

## Input and exact geodesic formulas

Use the projective $x=(t+a)/(\sigma M)$ of the [alternating Airy calculation](../results/R940-a-waist-resonance-with-alternating-heights-and-two-arithmetic-gaps-on-a-thick-Airy-sphere.md), with $M=1+2(t+a)$, $\sigma=.3$, $a=(3\pi/(2\sqrt8))^{2/3}$. Use the original profile before smoothing near the waist. Thus $B=\sigma^2M^4 t$ through the join $t=T$, then $B=q^2$ where $q=\sigma M(T)^2\sqrt T$. Vary $T$ from the linear value together with the higher waist data. The reflected profile is $C^2$ even before smoothing.

In a fixed horizontal frame let $e_r,e_\eta$ denote the radial and positive angular directions at angle $\eta$. On the waist take
$$
 \begin{aligned}
 \beta(\eta)&=\sum_{1\le k\le n,\ k\ {\rm odd}}c_k\sin(2k\eta),\qquad c_1=-.032,\\
 w(\eta)=\theta_\eta&=1+\sum_{1\le k\le n,\ k\ {\rm even}}c_k\cos(2k\eta),\\
 E&=e_\eta\cos\beta+e_z\sin\beta,\qquad
 P=-e_\eta\sin\beta+e_z\cos\beta.
 \end{aligned}
$$
The material label $\theta$ is arclength on the waist, with $\theta(0)=0$. The position is the primitive of $wE$ centered by the two vertical reflections and the combined quarter turn and height reflection. The horizontal primitive closes by the half turn and the height primitive by the sign reversal over a quarter. The two opposed axes have heights $\pm A_0$ with $A_0=-\frac12\int_0^{\pi/2}w\sin\beta\,d\eta$. For the indicated coefficients this is positive. In the script the primitive uses four-point Gauss quadrature on four equal subdivisions of each angular panel.

For a geodesic with exterior normal near $e_r$, put
$$
        J=\sqrt{\cos^2\beta+(\beta')^2},\quad
        N_0=(e_r\cos\beta-P\beta')/J,\qquad
        E_s=(e_r\beta'+P\cos\beta)/J .
$$
Here a prime is an $\eta$ derivative and $E_s$ denotes the meridian unit vector. Differentiating $E$ and $N_0$ gives the angular and mixed shape entries at the waist
$$
      n_{\rm ang}=J/w,\qquad
      m=-\frac1w\left\{\left(\arctan\frac{\beta'}{\cos\beta}\right)'
                                   +\sin\beta\right\}.
$$
Thus in the [transport equations](../results/R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) take $W=w/J,\ V=m/n_{\rm ang},\ H=J$. In particular the initial $V$ need not vanish. The coordinates obey $HW=\theta_\eta$ initially and $\theta_x=-V$ along the transported curves. At the join take Fourier coefficients in the material angle using the Jacobian $HW$.

Use the collocation, polar integral iteration and independent meridian-frame propagation of the [planar waist calculation](R940-a-shooting-test-at-an-order-one-waist-mode-with-polar-and-two-sided-normal-checks.md). Here the Airy profile is integrated on the half-step grid for $t$ and each transport derivative is multiplied by $dx/dt=1/(\sigma M^2)$ at the stage in question. For $n$ unknowns $c_2,\ldots,c_n,T$ the fit uses $n$ positive return coefficients and checks the mean separately. The endpoint check compares each polar meridian's position and nine frame components to the expected pole and the frame determined by its own material angle.


## Observations

The entries are JavaScript double-precision output, rounded. The two numbers in the mesh column are the number of transport and polar integration panels. $N$ counts angular intervals on a quadrant. The trace error compares both material shape fields $u,v/q$ around the joining circle to the polar iteration, including the mean. Endpoint error here is the maximum absolute component discrepancy.

| $n$ | $N$ | Mesh | $T$ | Trace error | Endpoint error | Both sampled diameters |
|---:|---:|---:|---:|---:|---:|---:|
| 8 | 28 | 100, 44 | .27482553467 | $8.38\,10^{-6}$ | $4.06\,10^{-6}$ | .1120472 |
| 12 | 40 | 164, 72 | .27482560335 | $4.19\,10^{-7}$ | $4.50\,10^{-7}$ | .1120556 |
| 16 | 48 | 208, 96 | .27482561014 | $3.76\,10^{-8}$ | $1.34\,10^{-7}$ | .1120996 |
| 22 | 72 | 380, 176 | fixed | $3.76\,10^{-8}$ | $1.51\,10^{-8}$ | .1120876 |

On the last line the maximum retained positive-mode mismatch is $3.19\,10^{-8}$, up from $3.41\,10^{-14}$ after the 16-mode fit. Thus the final refinement reveals a truncation error at fixed input. The plateau in the trace check is relevant when using the smaller endpoint check.

For the diameter tests keep the whole first horizontal quadrant at each sampled latitude. The other quadrants are obtained by vertical reflections. On the lower-test curve $L_s$ the reflections do not change a point. On the upper-test curve $U_s$ they leave the sign of its horizontal real part fixed and allow either sign for its imaginary part. For a pair take the sum of the absolute imaginary parts in computing the maximal separation. The entire lower hemisphere adds the same two diameters by the quarter turn and height reversal. This calculation uses the transported angle of each sample.

For example, at 16 modes the attaining axial marks have the sampled pairs of radius and height
$$
                   (1.15206319,1.09206125),\qquad
                   (1.25480600,1.04722568).
$$
Their spacing on the same material parallel is a quarter turn. The unregistered waist has opposing heights $\pm .01546234$. At this resolution twice the largest sampled distance from the origin is $7.88919519$, with the largest radius attained at the pole, which does have an opposite point. The sampled absolute curvature peak is $1.11863443$, giving a radius-to-diameter ratio of $.113313$. The sampled two-sided normal test did not reduce it. That check uses the same radius update as in the planar calculation but includes the actual symmetry images $(\pm x,\pm y,z)$ and $(\pm y,\pm x,-z)$. It runs on the first three grids with 1364, 2584 and 2500 representatives respectively, including the pole. The last grid only tests curvatures.

These numerical tests do not give a bound on the continuous reach, on the registered amplitude of an actual solution, or on the metric error. The use of both diameter tests on samples does not bound a maximum on the unsampled parts of the two curves. The polar data here do not include a material perturbation breaking the unmarked symmetry of a pure angular shift.
