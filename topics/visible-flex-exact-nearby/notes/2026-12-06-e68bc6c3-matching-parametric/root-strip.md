# Two root-collar comparisons over a genuine parameter interval

Fix \(t=0\) and \(-1/8\le s\le1/8\). For the R422 actual regular metric and the corrected R427 mixed input \(\widehat Q_{192}\), R405's signed Hamilton–Jacobi construction gives both elliptic comparisons on all angles and \(0\le y\le.0809975075090277\). The positive pressure has signed strict differential residual above .00023265 and the negative pressure has signed strict differential residual above .00023199. These comparisons start at the same prescribed rim potential. A comparison of their outer traces to a second trial is required to use them on the full disk.

Use the exact R431 rim circumference, the R427 mixed coefficients and the R431 signs, pressure halfwidth \(.000066-.0006y\) and mean convention. Select ordinary R431 root data at \(s=-1/8,0,1/8\). Cubic Hermite resampling on the 437 center radii defines the two endpoint arrays and center array. For any material parameter form the quadratic Lagrange polynomial through those three arrays, component by component. The rim primitive itself is the R427 boundary primitive. The small discrepancy between its exact coefficients and the initial numerical Fourier reference is below the generous starting two jet radii \(10^{-10}\) by the R431 initial bound. Add the interpolated scalar primitive \(\int a m\,dy\) to the zero-mean angular potential. The selected binary64 data define these trial polynomials exactly.

## Enclosing the full material family

Use the low-face cubic amplitude enclosure. At a fixed offset \(e\in[-1.3\,10^{-7},1.3\,10^{-7}]\) integrate the true radial ODE with amplitude \(P_0(s)+e\). At the three parameter nodes enclose each local physical field with the R395 fixed-point Taylor algebra. The R427 variational recurrence bounds throughout \([-.125,.125]\) the normalized third parameter derivatives of \(a,v,K\) on the physical radial cells of size \(10^{-4}\). A quadratic field through the three nodes has error at most 1.25 times the largest nodal error plus \(.385(.125)^3\) times that derivative bound. This is uniform in the fixed offset \(e\). Substituting \(e=A_0(s)-P_0(s)\) at each material parameter gives the actual regular metric.

On each of the 436 radial cells write \(p=q_\theta,\ j=q_{\theta\theta},\ D=P+\sigma(.000066-.0006y),\ N=a^4K+p^2\). The comparison transport equation for the true corrected primitive is \(q_y=N/(a^2D)\). For the selected angular trial the two differentiated residual numerators are
\[
 G=a^2D^2p_y+NP_\theta-2pjD,\qquad
 G_1=D\partial_\theta G-2GP_\theta .
\]
The signed elliptic and scalar residual numerators are respectively
\[
 -\sigma[a^3D D_y-aDj-vN],\qquad N-a^2Dq_y .
\]
Their coordinatewise degree upper bounds in angular frequency of \(2\theta\), physical Chebyshev degree and material Chebyshev degree are respectively \((1152,17,12)\), \((1536,20,14)\), \((768,17,12)\), \((768,15,10)\). These follow by multiplication of the endpoint Fourier and cubic Hermite data, the quadratic parameter polynomials and the radial metric jets.

The checker samples the angle on 4096 periodic nodes and the two polynomial coordinates on cosine meshes with respectively 40 and 32 subintervals. For a real trigonometric polynomial of degree \(d\) on a mesh of spacing \(\Delta\), its norm is at most the sampled norm times \(\sec(d\Delta/2)\) when \(d\Delta<\pi\). Indeed, if \(|T'|>d\sqrt{\|T\|_\infty^2-T^2}\) at some point, choose a cosine of degree \(d\), slightly larger amplitude, same value and derivative sign there. On the half-period containing that crossing, the difference has at least three sign-changing zeros instead of one, and every other half-period still has a sign-changing zero. This contradicts the bound of \(2d\) zeros. Integrating the derivative inequality from a point of maximum absolute value proves the mesh estimate. Apply it successively in the three variables, converting algebraic coordinates by the cosine substitution. Subtract the midpoint of the sampled range for an even real residual, and use zero for an odd residual. The code uses a downward sixth-degree Taylor bound for each cosine denominator with explicit rounding allowance.

The individual Fourier transforms have the same certified twiddle and absolute transform allowance \(5\,10^{-13}(1+\sum |a_j|)\) as R431. Quadratic combinations propagate absolute node radii with their actual Lagrange weights and charge an additional \(10^{-13}(1+\sum |\lambda_j|\|f_j\|)\). The Hermite value and derivative estimates use the same endpoint-basis bounds as R431. Each product propagates \( |X| E_Y+|Y| E_X+E_X E_Y\) plus a \(10^{-14}\)-scaled evaluation allowance, and final raw fields receive the additional stated absolute pads. Errors independent of the polynomial approximation are propagated as uniform majorants. For a monomial of polynomial factors, the error amplification from factoring the mesh estimates is bounded by the estimate at the sum of their degrees, since \(\cos(x+y)\le\cos x\cos y\) for the positive angles occurring here. Absolute-value sums and independently chosen field extrema obey the same bounds by taking maxima over their signs and over independently chosen phase coordinates.

## Transport and verification

For each sign and each physical cell, lower-bound \(a>1,\ D>.1\). Divide the first two residuals by \(a^2D^2,\ a^2D^3\), respectively, and apply the R405 inequalities for the errors of the two transported angular jets. Start each leaf with the candidate growth bounds .04 and .6. The calculated upper errors in their derivatives are strictly below those values. Five integrations of the improving bounds give new endpoint radii. The source checks the signed elliptic lower bound after both transported errors are included. Integration of the last displayed residual, with the transported first-jet error, encloses the scalar discrepancy. The reported minima and terminal enclosures over the full interval are

| Pressure sign | Minimum signed residual | Terminal first-jet radius | Terminal second-jet radius | Terminal scalar discrepancy |
|---|---:|---:|---:|---:|
| \(-\) | \(> .00023199\) | \(<1.29026\,10^{-6}\) | \(<.000244802\) | \([1.27516,3.65077]10^{-6}\) |
| \(+\) | \(> .00023265\) | \(<1.29019\,10^{-6}\) | \(<.000244821\) | \([-3.65927,-1.27059]10^{-6}\) |

Generate the three R431 root trials in WORK/surface-m, WORK/surface-zero and WORK/surface-p with the above parameters. Resample each by resample.mjs into a common directory. Generate the root atlas with geometry.mjs. From this directory run root.mjs with arguments ROOTS ATLAS SIGN 436 4096 40 32 0, once per sign. The optional final argument permits restarting from an already validated endpoint state; every checked cell has the same mathematical trial in either run. The companion root-strip-receipt.json records the checked data hashes and both full terminal states.
