# The complete nonlinear scalar residual against the transported axial direction

Use the unaltered R504 transport direction $U=ry$ on the unmatched final degree-96 scalar and both genuine R484 polar operators. Let $f$ denote the physical signed scalar **residual before the sign of the Newton correction**, with zero auxiliary parameter. Its distributed part is $w^2 W^{-3/2}F$. On each cut its boundary part is $D_b(p_b-p_c)$ in that cap's outward time, $D_b=C_b/W_b^{3/2}$, $C=B_{\theta\theta}$ in orthonormal material coordinates. The [signed source convention](2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.md) includes both regular polar currents with that same plus sign. Then, in the normalized material angular measure,
$$
 |\langle f,U\rangle|<2.105886\,10^{-16}.
$$
This is the **raw physical cap** convention of R504. At the same reference with auxiliary $\kappa=0$, R501's frozen change of output amounts to the same volume source after the indicated base division. There is no replacement of the two nonlinear mouth mismatches by artificial self-adjoint polar sources. The fixed-profile parameter column $b_\kappa$ has the exact unscaled physical normalization of R504, with angular measure $d\theta/(2\pi)$.

Consequently the direct scalar-source contribution to the first eliminated physical KW parameter is below $1.851537\,10^{-16}$. The remaining field and the two metric variables still feed into the KW row as in [the adjoint estimate](2026-12-06-e68bc6c3-R487-low-schur-axial-border-feedback.md). This is a bound for the complete angular residual at the actual reference. It does not replace the other tests of the scalar equation.

## Curvature, connection jump and signs

Use the material orientation of increasing bridge time and increasing angle. In the orthonormal three-frame $(e_R,e_\tau,e_\theta)$, write $[a\times]$ for the skew map $v\mapsto a\times v$. The connection in R504 has
$$
 R^D_{\tau\theta}=-(K_\gamma-1)\sqrt{\det\gamma}\,[e_R\times] .
$$
Indeed in a positive orthonormal tangent frame the curvature convention of R504 sends $e_\tau$ to $-(K_\gamma-1)e_\theta$. If $P$ is its meridionally parallel orthogonal frame, $A_\theta=P^{-1}D_\theta P$, then $\partial_\tau A_\theta=P^{-1}R^D_{\tau\theta}P$. With $n=P^{-1}e_R$, $y=n\cdot e_0$, the axial entry of this angular connection derivative equals
$$
 -y(K_\gamma-1)\sqrt{\det\gamma}
 = U w^2 W^{-3/2}F .
$$
On a cut the angular lengths and the scalar–tangent entries match. Its remaining connection jump is $\delta\omega_\theta[e_R\times]$, since $\nabla^\gamma_\theta e_\tau$ has $e_\theta$ coefficient $\omega_\theta$. The south contribution is $\omega_{\theta,b}-\omega_{\theta,c}$ on entering the annulus. The north contribution on entering the flat cap is $\omega_{\theta,c}-\omega_{\theta,b}$ in increasing bridge time. Using the northern outward coordinate negates $u,p,\omega_\theta$ and leaves $C,W$ unchanged. Thus both contributions are $+y(\omega_{\theta,b}-\omega_{\theta,c})$ in their own outward cap coordinates.

The signed volume integral plus these two angular jump integrals equals the axial entry of the average of $M^\mathsf T M_\theta$. Here $M(\theta)$ is the terminal transported frame in the fixed northern flat trivialization and integration in angle is $d\theta/(2\pi)$. The southern initial connection form vanishes in its parallel frame. Use the sharper two complete normal-trace prices from the [actual 11,906-cell and polar receipt](2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json), specifically the two fields called rawTraceNorm before the conormal multiplier. They give $|\delta p|<3.74134\,10^{-12},1.97642\,10^{-10}$. The unchanged curvature budget of R504 and its formula (1) yield $\|M_\theta\|_{\rm op}\le d_N<1.278862\,10^{-8}$. For a column $m_j$ of $M$, each $\|m_j'\|_{L^2}$ is at most $d_N$. The one-dimensional mean-free circle Poincaré inequality and periodicity give
$$
 |\langle (M^\mathsf TM_\theta)_{32}\rangle|
 =|\langle (m_3-\langle m_3\rangle)\cdot m_2'\rangle|
 \le\|m_3'\|_2\|m_2'\|_2\le d_N^2 .
$$
The fixed oriented southern frame has $e_0$ as its first coordinate, so this entry is exactly the axial skew component. The unrounded squared price is below $1.635486\,10^{-16}$.

## Raw normal graph error is quadratic

With the material Dirichlet trace fixed write $\sigma=\sqrt W/r$, $h^2=1-(a/(rw))^2$. In R504,
$$
 \omega_\theta(p)=[u\sigma+(p/r^2)C/\sigma]/h^2,\qquad
 C=(v_{\theta\theta}+up)/w^2-1 .
$$
Using $\partial_p\sigma=-p/(r^2w^2\sigma)$, the two terms containing $up$ in its derivative cancel exactly. The others use $\sigma^2+(p/(rw))^2=h^2$, giving
$$
 \partial_p\omega_\theta=\frac C{r^2\sigma^3}=r D,\qquad
 \partial_p D=\frac{u}{w^2 W^{3/2}}+\frac{3Cp}{w^2W^{5/2}} .
$$
Thus replacing the exact spin jump $y(\omega_{\theta,b}-\omega_{\theta,c})$ by the actual raw source $U D_b\delta p$ costs at most $r|\delta p|^2 \sup|\partial_pD|/2$. The complete segment of real $p$ between the cap and annular derivatives satisfies $W>4.40, |C|<2.20, |p|/w<.021, r<2.105$ and $|u|\le1$, as in the cut calculations of R504. Using $w_S>.01831,w_N>.0097332$ gives two losses below $4.7640\,10^{-21}$ and $4.703525\,10^{-17}$. Adding them to the mean terminal connection entry gives the claimed total and division by $|\langle U,b_\kappa\rangle|>1.13737218$ gives the direct parameter price. No unobserved angular tail or nonzero transmission assumption enters this calculation. [R504 complete frame and polar marking](../results/R504-a-physical-axial-jacobi-direction-and-an-invertible-center-kw-block-at-the-unmatched-final-scalar.md) · [Directed scalar evaluation](2026-12-06-e68bc6c3-R487-low-schur-signed-axial-compatibility.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-signed-axial-compatibility-receipt.json)
