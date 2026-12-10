# The prescribed macro waist starts in debt: an exact running test through the saddle

Take the [area functions](R940-the-fifteen-coupled-boundary-areas-share-one-positive-weight-without-a-second-form-derivative-at-the-parabolic-edge.md) on a complete moving latitude of the physical meridian development. Fix **one** reference $P=h e_3$ and allowed polar height $H$ throughout, independent of station. Use $T=X_\phi/C,V=X_s,N=T\times V$ and the shape matrix in this frame with entries $(c,b;b,a)$, so $K=ac-b^2=-C''/C$. Write $p_h=N\cdot(X-P)$, $Z=X_3$. Assume the derivatives below are classical in the developed band, or piecewise classical with common continuous boundary traces and convergent integrals.

Define $G=(H-h)S_h-A_h$. For a direct positive finish supported from $P$ this must be nonnegative under the area theorem's hypotheses. The **exact** change is
$$
 G(s_1)-G(s_0)=
 \int_{s_0}^{s_1}\int_0^{2\pi}
 (H-Z)\,p_h\, C\,(a_\phi c_\phi-b_\phi^2)\,d\phi\,ds .                    \tag{1}
$$

Indeed $\omega=C(cV-bT)-C'N$ has derivatives
$$
 C^{-1}\omega_\phi=-b_\phi T+c_\phi V,\qquad
 \omega_s=-a_\phi T+b_\phi V
$$
by the frame equations and Codazzi. The determinant of its tangential derivative is $a_\phi c_\phi-b_\phi^2$. Apply Stokes as in the signed area formula, taking care that the boundary orientation is increasing angle at $s_0$ and decreasing at $s_1$. No positivity is needed for this differentiation. Where $c\ne0$, differentiating $ac-b^2=K(s)$ yields
$$
 b_\phi^2-a_\phi c_\phi=(b_\phi-bc_\phi/c)^2+K(c_\phi/c)^2.
$$
Thus where $H>Z$ and $p_h>0$, nonnegative curvature cannot help the local change in (1). On a negative section $K=-d^2$, put $R_\pm=(b\pm d)/c$. The integrand is exactly
$$
 -(H-Z)p_h C c^2(R_+)_\phi(R_-)_\phi.
$$
An interval of almost pure one-way transport, however big its individual gradient, does little to the budget. The signs of the product matter.

## Starting cost in the actual planar seat

For the convex waist of perimeter $2\pi C$ enclosing the axis, let $p=X\cdot N$ and write $dl=C\,d\phi$. There $V=e_3$, $b=C'=0$, $\omega=Cc e_3$. Hence $S_h=0$ and
$$
 A_h=\frac{C^2}{2}\left(\int c^2p\,dl-2\pi\right)
 \ \ge\ \pi C^2(\pi C^2/\mathcal A-1)
$$
for planar area $\mathcal A$.

In fact the horizontal translation is $C J(N-cX_{\rm hor})$, with $J$ the positive quarter turn. The derivative of the parenthesis in arclength is $-c_l X_{\rm hor}$. Integrate the resulting determinant by parts using $(\det(N,X_{\rm hor}))_l=1-cp$; this gives the equality including the minus sign of the signed translation area. Finally $\int cp\,dl=2\pi C$ and $\int p\,dl=2\mathcal A$, so the inequality is Cauchy–Schwarz. It is strictly positive for a noncircular convex waist by the plane isoperimetric inequality. A straight cylindrical segment does not change it.

Consequently the integral in (1) must recover at least the explicit starting cost before a terminal positive cap can work. For evaluating a whole trial one can use the two endpoint areas instead of numerically differentiating the curvature; (1) describes **where** to change the actual developing surface. If an intervening section is not supported, keep the sign of $p_h$ in (1). No assertion excludes solutions with several saddles.
