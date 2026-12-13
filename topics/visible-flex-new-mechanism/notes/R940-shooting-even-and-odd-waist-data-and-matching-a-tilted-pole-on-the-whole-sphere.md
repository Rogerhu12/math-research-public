# Shooting even and odd waist data and matching a tilted pole on the whole sphere

**Numerical evidence.** This tests the [two and three formal branch](../results/R940-even-and-odd-waist-resonances-and-their-quadratic-displacement-of-the-polar-axis.md) at finite amplitude. It keeps the equatorial mirror and one vertical mirror. The [script](../scripts/r940_shoot_both_parities_on_a_two_mirror_sphere_and_close_the_displaced_pole.js) includes all positive angular frequencies up to the truncation. It fits a saddle, positive annulus, second saddle and positive pole in the northern half. It reconstructs the closed map and its first two derivatives using the two mirrors. The small transverse displacement predicted in the formal calculation is visible. The measured change in the waist half-chord is only about $.01214$ of the diameter. The motion itself is by angle shifts, with no change of unmarked image.

Run with Node, without dependencies. Use the default for the first three grids below, `--extra` to include the fourth, and `--fit` to rerun the last fit starting at its 24-frequency seed. As a module the script exports `model(mesh(m,n))`, whose `at(s,t,phase)` takes meridian arclength, material angle and phase in radians. It returns in order $X,X_s,X_\theta,X_{ss},X_{s\theta},X_{\theta\theta}$ in six triples. The reference radius, half length and a lower test for the angular parametrization are also returned by the model.

## Parameters

With the variables of the [two-saddle shooting scheme](R940-two-independent-waist-harmonics-and-a-positive-region-between-two-saddle-belts-in-the-whole-sphere-shot.md), the leading waist data are
$$
        W(\eta)=1+\sum_{j=2}^n c_j\cos(j\eta),\qquad c_2=c_3=-.1 ,
$$
where $\eta$ is the outward normal angle, $d\theta=W\,d\eta$. There is no first harmonic. In particular the actual primitive of $W(-\sin\eta,\cos\eta)$ closes in both Cartesian components for every trial. The gauge of the script sets its constant term in $\eta$ to zero. The mean horizontal coordinate in $\theta$ is then
$$
          -\sum_{j=2}^{n-1}\frac{c_j c_{j+1}}{4j(j+1)} ,
$$
by multiplying that primitive by $W$. This differs from the constant term in normal angle.

In $f''=Bf$, with $f(0)=1,f'(0)=0$, start with block rates $-1,1.15^2,-1,1.15126067388^2$ for $B$. At every change the two adjacent finite blocks separately ramp to zero at the join. Each such ramp occupies a fraction $1/8$ of the block length, by the profile $3v^2-2v^3$ from zero to one. Thus the first three lengths are
$$
    \frac{t_1}{1-1/16},\qquad
    \frac{\log(1.83)}{1.15(1-1/8)},\qquad
    \frac{t_2}{1-1/8}.
$$
For the terminal ramp up from zero use one eighth of the third block length, followed by the constant positive end. The fitted parameters are $t_1=.2673775058200732,\ t_2=.6347287810626882$. All other fitted coefficients are frozen in the script. The metric is the same for every evaluation, with $ds/dx=\sqrt{1+f'^2}/f^2$ and $R=1/f$.

## The extra first mode

The angular array now runs over the semicircle, with material frequencies $j$ in place of $2j$. There are $n-3$ waist coefficients to fit, $n$ terminal mixed traces $v_j+1.15 u_j$ on the first positive annulus, and two lengths. Match the $n$ mixed components at the first change and the $n-1$ components of order at least two at the entrance to the final positive ramp. The system is square. Updated finite-difference Jacobians and damped secant steps are used. The displacement of the pole, the first-mode residuals at the last ramp and the constant trace there are all outputs.

On the last constant positive interval let $y$ run from zero at the pole to one at its entrance and use $Q,T,D,\gamma$ of the [polynomial pole equations](../results/R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md). In particular
$$
      y\partial_y Q_{-1}=-Q_{-1}+(\gamma-D)\widehat T_1,\qquad
      y\partial_y Q_1=-3Q_1+(\gamma+D)\widehat T_1.
$$
**Both** solutions are fixed by regularity at zero. The first uses an ordinary integral divided by $y$, so one row of weights integrates a cubic directly. The general backward quadratures for modes three and five also require the two new resonant moments
$$
 i^j\int_{i/(i+1)}^1(1-t)^j \frac{dt}{t},\qquad j=1,3 .
$$
The logarithm here comes from evaluating the weights on a panel away from the pole. The coefficient that sets the mean at the pole is now stored at index two. On the short ramp the first-mode value at the far end, computed by summing its two signs, is back-substituted into the same linear panel transfer to give its entrance value. This avoids adding an unphysical free polar coefficient.

The fit ignores the terminal first-mode differences. At an exact match the missing global conditions are forced by the frame and translation periods. The size of the recovered differences is an independent numerical test.

## The pole and the interpolated map

Use the [closed interpolation](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md) with the following changes. The angular interval is $[0,\pi]$, with odd reflection for the angle correction and the second Cartesian component at either end. The first and third Cartesian components are even. Keep the actual polar horizontal offset and the tilt $\lambda$ of the terminal normal in the $xz$ plane from the meridian at zero angle. The desired pole position, tangent frame and second derivative are
$$
  \begin{aligned}
     P&=(X_*,0,H),\qquad N_*=(\sin\lambda,0,\cos\lambda),\\
     T(\theta)&=(-\cos\lambda,0,\sin\lambda)\cos\theta
                                     -(0,1,0)\sin\theta,\\
     X_{ss}(L,\theta)&=-(k_0\cos^2\theta+k_1\sin^2\theta)\,N_* .
  \end{aligned}
$$
Here $k_0,k_1$ are the two principal rates from that same terminal frame. The affine and quadratic terms of the expansion in the inward polar distance $L-s$ are polynomials in the two polar Cartesian coordinates. The remaining terms from the meridian quintic are cubic or higher in distance with bounded angular derivatives through two, which gives a $C^2$ extension. The degree-nine cutoff correction uses the prescribed terminal frame before interpolation. Reflection at the equator keeps the vertical component odd. The angular maps use the same integer Bernstein test, with the mesh unit changed to $\pi/N$.

## Fixed input evaluation

Let $m$ be the number of panels in each of the first three blocks. Take $m/4$ for the short final ramp, $m$ subintervals in $y$ and $N$ angular panels in a semicircle. The table gives the sampled relative spectral error of the three metric entries, the Euclidean norm of the two ignored first-mode mismatches, the terminal frame defect before correction, and the pole offset from the waist mean. The metric sample uses $N+1$ angles and four nodes per meridian panel of the interpolant. A separate 2048-panel calculation per piece supplies the fixed radius and meridian coordinate.

| $m$ | $N$ | $n$ | metric | first mode | frame | offset |
|---:|---:|---:|---:|---:|---:|---:|
| 48 | 64 | 32 | $1.613\,10^{-6}$ | $1.576\,10^{-9}$ | $3.469\,10^{-7}$ | .000408564 |
| 72 | 72 | 32 | $2.678\,10^{-7}$ | $2.255\,10^{-10}$ | $5.496\,10^{-8}$ | .000408392 |
| 96 | 96 | 32 | $6.557\,10^{-8}$ | $6.026\,10^{-11}$ | $5.691\,10^{-9}$ | .000408362 |
| 120 | 120 | 38 | $9.541\,10^{-8}$ | $9.389\,10^{-11}$ | $1.642\,10^{-8}$ | .000408354 |

The last row refines past the fitting grid. The error rises there. This test does **not** give convergence to machine precision. The $m=96$ sampled maximum absolute principal rate is about $1.41163$ and the minimum sampled support relative to the origin about $.38541$. Twice the largest sampled distance to the origin is about $5.53508$. There is only one vertical mirror, so this last proxy need not be the diameter. Twice the polar height is approximately $5.53516$. The quarter-turn change in the half distance of the opposed waist marks is about $.0671800$, independent of any rigid registration. The tilted pole has $X_*$ about $-8.61\,10^{-6}$, and the horizontal component of its normal is about $2.23\,10^{-6}$. None of these sampled tests certify the continuous curvature, self-distance, or maximum metric error.
