# Continuous polar-angle and physical-radius enclosure at the high shooting midpoint

Use the exact R422 cap at \((t,s)=(1,0)\), with R427's true shooting bracket. The physical Hermite cells, angle derivatives and radial means are exactly those defined in R403 and R431. Write \(v=a_y\), \(G=1-v^2\), \(B=U_\theta\), \(D=K+B^2\), \(A=m+2vU+aU_y\), and \(Z_\sigma=A+\sigma W\). The R403 signed numerator is
\[
 \sigma[Z_\sigma(vD+aD_y)-aD(A_y+\sigma W_y)-Z_\sigma^2(B_\theta+vZ_\sigma)].
\]
At the outer 1105 affine weight cells numbered 3020 through 4124 it exceeds \(2.21268\,10^{-8}\) for both signs. Throughout the same closed interval \(A-W>.13588527\). These cells cover \(0.6417390278666693\le y\le1.4885973205985712\).

## Enclosure used on a physical subinterval

All exact R403 projection polynomials use the same fixed-point scale \(2^{82}\). For each true assignment, the center Fourier polynomial in \(x=2\theta\) and the physical Hermite coordinate encloses each trial field up to its R403 `err`. Both angular tails combined may be removed only when their total absolute coefficient sum is at most \(10^{-13}\), which is added to the remainder. Compute the center metric polynomial at the actual re-centered radial variable using `metricLocal`, retaining its absolute coefficient remainder. Actual values consequently differ from the center product by the ordinary product inequality \(M_1e_2+M_2e_1+e_1e_2\). The code accumulates this error once for the completed polynomial and separately bounds errors of numerical evaluations of that center.

On a physical subinterval put \(y=c+h\cos z\), subdividing at every Hermite seam. Each field becomes a tensor trigonometric polynomial. With \(m\) the retained angular degree, the signed numerator has degrees at most \((3m,27)\), the positivity check has \((m,8)\), and the polynomial \(KG H_\sigma\) below has \((2m,27)\). These follow from degrees 5 for \(U\), 3 for \(m,a,v\), 2 for the curvature center and 1 for its derivative. The grid spacings are \(h_x=2\pi/2048\), \(h_z=\pi/48\). Each output is even in both variables, including the products of the imaginary sine fields, so reflection of the stored half grid provides all periodic samples.

For a polynomial \(f\) of coordinate degrees \(d_i\), let \(S=\prod_i\sec(d_i h_i/2)\). The univariate Bernstein grid inequality used in R445 gives \(\|p\|_\infty\le S\max_\text{grid}|p|\) by applying it successively in the two variables. Let \(T_i\) be the largest measured centered second difference on this grid, and \(e\) the error at a sample of the center polynomial. Taylor's integral remainder and the Bernstein derivative inequality give
\[
 h_i^2\|\partial_i^2 f\|_\infty\le
 \frac{S(T_i+4e+e_{\rm round})}{1-d_i^2 h_i^2/12}.
\]
Indeed \(\Delta_{h_i}^2 f=h_i^2\partial_i^2 f+R\) with \(\|R\|\le h_i^4\|\partial_i^4 f\|/12\), and the difference itself has the original degrees. Tensor linear interpolation loses at most the sum of these last bounds divided by eight. Thus subtract this sum, the point rounding error and the true input model remainder from the smallest sampled center value. This covers the continuum without presuming the radial profile has a particular sign between samples.

The fixed-point `buildTrig` encloses the roots used by the radix-two transform. Each butterfly incurs at most \(2\,10^{-15}\) times the current absolute coefficient majorant from its two input paths. At most 11 stages are required. The Fourier-coefficient-to-double conversion and additions of the affine radial coordinate with widths tested at \(3\,10^{-13}\) are covered with the radial finite-sum evaluation errors \((9\,10^{-13})(d+2+(d+3)M)\) for Fourier fields and \(3\,10^{-13}\) in place of \(9\,10^{-13}\) for scalar fields. Here \(d\) is physical polynomial degree and \(M\) its true center coefficient norm upper bound. The code propagates each through addition/multiplication with upward padding and includes \(2\,10^{-13}(1+M_\text{product})\) per completed product. It subtracts another scale-dependent \(2\,10^{-13}\) before accepting the interpolation signs. The conservative even cosine lower polynomial through degree six supplies the denominator of the secant factors.

## Paying the change of radial derivative

On the inner annulus choose a nonnegative piecewise affine \(p(y)\). Increase the common weight by \(\rho p\), where \(\rho=aK/G^{3/2}\). Expanding the displayed R403 polynomial and using \(a_y=v,\ v_y=-aK\) gives the change in its signed value as
\[
 -aD\rho p'+\rho H_\sigma p
 -\sigma(B_\theta+3v Z_\sigma)\rho^2p^2-v\rho^3p^3,
\quad
 KG H_\sigma=aG(2KBB_y-B^2K_y)-2KG Z_\sigma B_\theta+
 3v(a^2K^2D-KG Z_\sigma^2).
\]
The signs of the last two terms can be discarded using their certified absolute majorants. Apply the tensor grid bound also to each \(KG H_\sigma\); \(K,G\) have positive lower bounds on every such cell. The resulting scalar leaf inequalities cover both signs simultaneously.

For every leaf the exact fixed-point recurrence in `gauge-budget.mjs` checks the complete affine interpolation between its selected successive \(p\)-values. If \(p\) decreases in the outward direction use \(aK\rho\le aD\rho\). In the reverse case use \(aD\rho\le\rho^2+a\rho\|B\|_\infty^2\), since \(aK=\rho G^{3/2}\le\rho\). The independent `angular-b.mjs` bounds the entire degree-five Hermite polynomial by the absolute maxima of the six Bernstein controls of each Fourier mode on all 571 implicated Hermite segments. Charge \(\int a\rho p\) on the root crossing only over the physical intersection of each leaf with the closed interval between the two actual circles, using the larger of its two affinely interpolated end values. Outside the switch set \(p=0\). Its continuous piecewise affine joins retain the Cauchy data and yield the same comparison across each radial seam by the R405 gluing argument.
