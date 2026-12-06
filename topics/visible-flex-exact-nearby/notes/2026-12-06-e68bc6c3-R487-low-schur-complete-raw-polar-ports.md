# The two actual raw polar interfaces in the reduced physical Jacobi problem

At the final physical scalar **27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203**, both meridional cut rows of the balanced field and the complete true R484 Dirichlet graphs are now included. The measurements are from run 47668527864, input clock **86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8**, receipt blob **bba98503516c2fab8e8337e71c45f4a1df6d7378**. The analytic cap certificate uses these same Dirichlet values, the actual polar metric scales, and the signed centers $d_0<0$. Normalize angular measure to unit mass.

| Actual quantity | South | North |
| --- | ---: | ---: |
| Raw trial graph error from $a_*|D_\theta|$ in $H^{1/2}\to H^{-1/2}$ | $<.000948542$ | $<.000082936$ |
| Full material Wiener norm of $p_b-p_c$ at weight $1.01$ | $<2.30679\,10^{-8}$ | $<6.81515\,10^{-10}$ |
| Full Wiener norm of $D_b(p_b-p_c)$ | $<5.22227\,10^{-9}$ | $<9.77914\,10^{-11}$ |

In the precise normalized weak equations, the two actual polar right-hand sides jointly have $H^1$ dual norm below $5.22323\,10^{-9}$. Attaching these rows to the complete annular residual, including its actual frozen KW term and exact meridional elimination, gives total remaining **PDE and polar source** below $1.16323\,10^{-8}$. The scalar material gauges and the optical phase equation have their own sources.

**Raw derivative and conormal.** In elliptic outward orientation let $\Lambda_c$ be the genuine cap conormal using its own coefficients, and $\Lambda_b$ the linearization of the same raw derivative condition using the fixed trial's conormal conversion. The previous exact identity gives
$$
 \Lambda_b=(1+m)\Lambda_c+n\partial_\theta,\qquad
 m=D_b/D_c-1 .
$$
A change of common orientation preserves the following norms. The complete material Fourier sums with weights $1.01^{|j|}$ give
$$
 (\|m\|,\|n\|)_S < (.000032812390,.000011441088),\qquad
 (\|m\|,\|n\|)_N < (.000005391404,.000000857062).
$$
The actual unnormalized principal constants satisfy $a_{*,S}<.225624$, $a_{*,N}<.143435$. The genuine analytic cap bound from the common input gives $\delta=\|\Lambda_c-a_*|D_\theta|\|<.000797577,.000069889$ respectively on every translate $|\Im(3\theta)|\le\mu=\log(1.01)$. On the real circle multiplication has $H^{\pm1/2}$ norm at most eight times the weighted coefficient norm, and $\|\partial_\theta\|_{H^{1/2}\to H^{-1/2}}\le1$. This gives the table's first row from $\delta+8[(a_*+\delta)\|m\|+\|n\|]$.

**The two nonzero right-hand sides.** The full material prices on $\|(p_b-p_c)/w^2\|$ are $.000068764247,.000007193740$. The actual cut radii are $e^{-4}$ and $w_N<.0097333034$. At the cut,
$$
 |D_c|_{\rm Wiener}\le a_* (1+r)/(1-d)^2,\qquad
 |D_b|_{\rm Wiener}\le(1+\|m\|)|D_c|_{\rm Wiener},
$$
using the cap radial density ratio at most one, curvature chart norms $r=.0025,.00030$ and normal deviations $d=.000424132,.000043109$. This follows directly from $D_c=W_c^{-3/2}B_{\theta\theta,c}$, $W_c=d_0^2(1+D)^2$ and $B_{\theta\theta,c}=d_0(1+D)(\rho/w)(1+a)$. The complex norm of the signed coefficient is understood. It gives true $|D_b|$ bounds $.226388,.143492$. Use the trial's *fixed* boundary multiplier $D_b$ to write the two raw nonlinear right-hand sides in the same weak normalization as the linearized raw condition above. The second and third table rows follow. The conormal product uses the actual trace discrepancy; its angular derivative is needed for $n$ but is not applied to this source.

The endpoint trace to the direct sum of the two $H^{1/2}$ spaces has squared norm below $1.000016$ by the independent two-half-cylinder energy minimizers. The Wiener norm bounds each polar $H^{-1/2}$ norm. Taking the square root of $1.000016$ times the sum of the squared third-row values therefore gives the joint source bound. A zero-nodal meridional test has identically zero trace at both cuts, so these right-hand sides do not change when the complete meridional zero-nodal space is eliminated. The earlier independently established reduced annular bound is $6.409\,10^{-9}$.

**Corrected transfer to distant angular modes.** For $P=P_{|j|\le m}$, $Q_n=P_{|j|>n}$, set $g=n+1-m$, $\sigma=\mu-1/(2g)$. Translation by $\pm i\sigma$ multiplies the boundary coefficient with Fourier index $j$ by at most $e^{\sigma|j|}$. Multiplication on $H^{\pm1/2}$ therefore costs at most $L\|\cdot\|$, with
$$
 L^2\le\sup_{x\ge0}(1+3x)e^{-x/g}=3g\,e^{-1+1/(3g)} .
$$
On the translated circles $\|\Lambda_c\|\le a_*+\delta$. The reference $a_*|D_\theta|$ is angularly diagonal. The R496 opposite-translate estimate for the remaining part of $\Lambda_b$ gives its per-cap contribution on the whole nodal energy space bounded by
$$
 1.000016\, e^{-\mu g}\left[
 \delta\sqrt{1+e^{-4m\mu}}+
 \sqrt{1+e^{-4m\sigma}}\sqrt{3g\,e^{1/(3g)}}
 \big((a_*+\delta)\|m\|+\|n\|\big)\right] .
$$
The adjoint has the same bound at the opposite translate, so both $Q_n\Lambda_bP$ and $P\Lambda_bQ_n$ are covered despite the raw graph's possible asymmetry. One extra derivative on the high side costs $1+3(n+1)$ since $(1+3k)e^{-\sigma k}$ is decreasing for the relevant $k$. Taking the maximum of the two independent endpoints suffices on their direct sum. At $m=46,n=2048$ the combined polar costs are $<5.392\,10^{-12},3.315\,10^{-8}$ before and after that derivative. At $n=4096$ they are $<9.683\,10^{-21},1.191\,10^{-16}$. In each case these may be added to the corresponding complete annular R496 Schur block. The surviving finite and intermediate-frequency nodal equations still require their own spectral estimates.

[Genuine analytic cap DN](2026-12-06-e68bc6c3-R487-low-schur-final-analytic-cap.md) · [Raw conormal identity and actual measurements source](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.md) · [Reduced annular source](2026-12-06-e68bc6c3-R487-low-schur-actual-reduced-forcing.md) · [Full meridional elimination](../results/R496-an-invertible-infinite-dimensional-radial-part-of-the-full-mixed-jacobi-operator.md) · [Directed port audit](2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports.mjs) · [Run and price receipt](2026-12-06-e68bc6c3-R487-low-schur-complete-raw-polar-ports-receipt.json)
