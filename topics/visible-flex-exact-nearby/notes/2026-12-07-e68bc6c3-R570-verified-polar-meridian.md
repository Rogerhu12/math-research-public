# The signed polar source in every angular mode of the physical R497 trial

At the R497 physical scalar with state SHA256 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203 and clock SHA256 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8, use the outward-cap normal derivative \(P\), the true R484 map \(\mathcal P(V)\), and the R565 signed weak flux \(D_b(P-\mathcal P(V))\). Use the material Wiener norm with angular weight \(1.01^{|j|}\) at frequency \(3j\). The checker returns all twenty-five signed moments, including the mean, and bounds the sum over **all** modes.

| Whole cap quantity | South | North |
|---|---:|---:|
| \(\|P-\mathcal P(V)\|\) | \(1.14487\,10^{-16}\) | \(6.97820\,10^{-19}\) |
| \(\|D_b(P-\mathcal P(V))\|\) | \(2.58916\,10^{-17}\) | \(1.00116\,10^{-19}\) |
| Signed mean of this flux | \((-2.552,-2.475)\,10^{-17}\) | \((-6.276,.490)\,10^{-20}\) |
| Error in replacing the true slope primitive by this flux | \(2.189\,10^{-30}\) | \(3.948\,10^{-34}\) |

All three norm rows are upper bounds. With \(w^2|D_p|\le .112\) from R565, the last follows by integrating the Lipschitz bound along the true normal-slope segment. For the R497 twenty-five-mode derivative this gives southern and northern field-form changes below \(3.518\,10^{-11}\) and \(7.592\,10^{-13}\) relative to the original type-fixed cut multipliers. Insert these bounds in the R570 section on the raw derivative, keeping its \(10^{-8}\) angular and \(1.6\,10^{-7}\) metric-column fees. The full raw-derivative perturbation is below \(1.60315\,10^{-7}\), giving a raw inverse below **28,190** in the same full meridional product norm. This is a reference-field result. [R570](../results/R570-twenty-five-material-modes-and-the-complete-nine-mode-schur-complement-at-the-four-mode-lock.md)

**A posteriori curvature graph.** Use \(x=\exp\tau\in[0,1]\) in outward polar time. The 16 dyadic trial parameters in the source determine finite polynomials \(U,G_*\) of degree 28 in \(x\) and angular index at most seven. Their floating construction is used only to choose coefficients. The verification converts every binary64 coefficient exactly or outwards to Q128. Put \(U=a+i b\), \(U^*(\theta)=U(-\theta)\), \(a=(U+U^*)/2\). The exact nonlinear curvature force is
\[
 (1+a)G=UU^*-(c-1)a,\qquad
 \partial_\tau U_j=(3j-\lambda)U_j+(u-3j)G_j.
\]
Here \(u=N/D,\ c-1=E/F,\ \lambda=N(2F+E)/(DF)\) with real radial polynomials. In the south \(D=1+\ell x^2,\ N=1-\ell x^2,\ \ell=(1-u_{\rm cut})/(1+u_{\rm cut}),\ E=0,\ F=D\). In the north set \(A=1.3325e^{10.4}/2,\ B=-.1675e^{-10.4}/2,\ D=1+.4175 x^2/A+(B/A)x^4,\ N=1-(B/A)x^4,\ E=-.3975x^2/(.835 A),\ F=D+E\). These follow by substituting \(5.2-\log x\) into R478's exact northern clock. Its cut radius is enclosed by the R512 Q128 radius. All products with the two denominators and all angular convolutions in the checker are complete.

Set \(g\) to the norm of \(F[(1+a)G_*-UU^*]+Ea\) divided by \(\inf F(1-\|a\|)\). Let \(r_j\) be the coefficientwise radial bound on
\[
 DF(x\partial_x-3j)U_j+N(2F+E)U_j-(N-3jD)FG_{*,j},
\]
divided by \(\inf D\,\inf F\). For histories use the norm \(\sup x^{-1/2}|f(x)|\); each residual has zero constant in \(x\), so the sum of absolute polynomial coefficients bounds it. The inputs to the true cap are exactly \(A_j=U_j(1)+U_{-j}(1)\). The R478 backward, forward and mean Green bounds give the following bound on the full error in its \((a_0,p,m)\) metric:
\[
 e_T\le {6.42g+r_0/2.4994+
 \sum_{j\ge1}1.01^j\left(2r_j/(3j-2.5)+4r_{-j}/(3j+2.4994)\right)\over1-.091}.
\]
The negative-index term is paid twice because its terminal value also specifies the positive-index backward boundary datum. The trial norms are below .002363 and .000279, so the whole segment with the true solution lies in the proved radius .007. The actual errors are \(e_T<5.070\,10^{-19},3.108\,10^{-23}\), respectively. All radial times including the regular pole are covered. [Curvature equations](../results/R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md)

**Reconstruction and comparison with the given scalar.** Use the R484 formulas with the polynomial output \(a_0,B\), prescribed \(A\), and a fixed negative dyadic center \(d\). Starting from zero perform four untruncated angular updates of the support correction \(D_s\) and test the next one. At fixed support correction, changing the curvature output by \(e_T\) changes \(L,h,\mathcal T(D_s)\) by at most \(.335e_T,.029e_T,.001e_T\): insert \(\rho<.02,u>.9997,\|\phi'\|<.00152,\|B\|<.0031,\|D_s\|<.0000012\) in R484. The first two maps have Lipschitz constants in \(D_s\) at most 1.006 and .003. The support-correction error therefore satisfies
\[
 e_D\le \frac{\|D_s-\mathcal T_*(D_s)\|+.001e_T}{1-.000050410}.
\]
Consequently \(e_L=.335e_T+1.006e_D,\ e_h=.029e_T+.003e_D,\ e_{\phi'}=3e_L/8\) enclose the reconstructed values on the genuine cap of the selected curvature trace. Evaluate its true scalar mean from \(d^2\langle h^2+\rho^2(\phi')^2+(1+D_s)^2\rangle/2\), using \(\langle D_s\rangle=0\). Expand products by the even/odd Laurent rules with the whole output support. The true scalar and the requested trace differ in mean by less than \(4.124\,10^{-16},4.349\,10^{-16}\). Their unscaled angular differences \(\sum 1.01^j n(n-u)|\delta V_j|\) are less than \(9.501\,10^{-17},7.860\,10^{-18}\). The input has 97 Möbius coefficients at each cut. Its exact material conversion through 560 modes and complete tail use the same 1074-bit transformation as R565.

Apply the two R484 differential rows along the segment of physical scalar data. The mean is inside \((2.19,2.23)\) and the unscaled angular input divided by \(2.09w\rho\) stays below .00296745. Its exact center has \(2.09<|d_0|<2.12\) throughout by the proved scalar-mean inequalities. For the oscillatory output compare \(P-|D_\theta|V\) on the two sides before taking norms. This retains the signed principal cancellation at each material index. Bound the remaining output error by R484's .0431 and .00027 times the angular and mean input errors, and bound the mean by .0141 and 1.001 with its true \(u\) factor. Finally compute the trial conormal \(D_b=[(V_{\theta\theta}+uP)/w^2-1]\,[2V-(P^2+V_\theta^2)/w^2]^{-3/2}\) about its physical-mean constant. The complete Wiener variation is enclosed by the convergent power series with lower denominator margin 4. Cosine moments at \(j>0\) carry a factor \(1/2\). This proves the table on the full angular space, including the signed means. [Scalar differential rows](../results/R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md) · [Directed checker with original verified-cache entry](2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs)


## The complete field derivative at the same reference

At the fixed R497 metric and scalar (\(c=0\)), the south and north raw conormal derivatives differ from their respective fixed principal operators \(.225620999|D_\theta|\) and \(.143429934|D_\theta|\) by less than **.000088310** and **.000016162**, as maps of the entire physical \(H^{1/2}\to H^{-1/2}\) trace space, including its mean. Treat the independent northern metric derivative as its own column.

For the two polynomial trials above, sum the exact dyadics \(U_j(1)+U_{-j}(1)\) for \(j=2,\ldots,7\) and weight the absolute values by \(1.01^j\). The results are below \(5.868\,10^{-10},4.973\,10^{-14}\). At the trial center change the full physical oscillatory datum to the specified one. By R484 the change in the curvature trace is bounded by the preceding unscaled angular discrepancy divided by \(.989153\cdot2.09w\rho\). Next hold that physical datum fixed and change its center to the true one. Each trial center and the corresponding R497 true center differ by less than \(2.5\,10^{-8}\) by the complete-cap center bounds. The curvature-trace change along this segment is at most \(.003000411\,(2.5\,10^{-8})/2.09\) by the fixed-Dirichlet derivative in R484. Thus the two true weighted tails past the first harmonic are below \(6.228\,10^{-10},3.601\,10^{-11}\).

The trace-free first curvature harmonic has zero pairing between any two flat Poisson extensions of threefold data. The proved whole-cap Schur formula accepts the remaining angular tail in its Poisson-to-Poisson block. Evaluate it with the two new enclosures, retaining every zero-boundary mode. The distances of the natural graphs from \(a_*|D_\theta|\) are below .000088308 and .000015945. At this reference put \(d_b=\|P-P_c\|_{1.01}/w^2\) using the full slope bounds above. The original-cut conormal identity in R562 gives the additional full norm \(11d_b[.23+.112(224+.02)]\) on the smaller material strip .005, sufficient for the real Sobolev operator. This is less than \(9.506\,10^{-11},2.052\,10^{-12}\). The changes from the actual \(a_*=H_0/d_0^2\) to the two fixed constants cost at most \(2.1\,10^{-9},2.17\,10^{-7}\) from the established intervals. [Complete Poisson blocks](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.md) · [Original-cut conversion](2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.md) · [Directed calculation](2026-12-07-e68bc6c3-R570-reference-polar-derivative.mjs)
