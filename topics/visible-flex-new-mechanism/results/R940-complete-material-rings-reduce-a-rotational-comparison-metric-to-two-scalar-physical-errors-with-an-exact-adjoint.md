# Complete material rings eliminate the spherical-coordinate and radial-density variables

A fixed smooth foliation of an immersed annulus by complete closed curves determines a canonical rotational comparison metric. Its exact error consists of only two scalar fields. This reduction differentiates every complete-ring integral and leaves the physical three-dimensional immersion free. It is a test for the chosen foliation; it does not exclude another foliation when its residual is nonzero.

## The complete-ring data

Let \(X(s,v)\) be a \(C^2\) immersion, periodic in \(s\) with period \(P\), with \(X_s\ne0\). Use the same \(v\) coordinate over each whole ring. Set
\[
 h=|X_s|,\quad T=X_s/h,\quad a=T\cdot X_v,\quad
 b=\sqrt{|X_v|^2-a^2}>0,\quad h_v=T\cdot X_{sv}.
\]
Every integral below uses the entire ring, including all angles. Define
\[
 L(s,v)=\int_0^s h\,d\xi,\quad
 L_v(s,v)=\int_0^s h_v\,d\xi,\quad
 C(v)=\int_0^P h\,ds,\quad C_v(v)=\int_0^P h_v\,ds,
\]
\[
 \bar b(v)=\frac1C\int_0^P hb\,ds,\quad
 \bar a(s,v)=L_v-\frac{L C_v}{C},\quad
 d(s,v)=a-\bar a,\quad
 \gamma(v)=\frac1C\int_0^P h d\,ds.
\]
Here \(C\) is the actual circumference and \(C\bar b=\int|X_s\times X_v|\,ds\) is the actual area per unit \(v\). A pointwise normalization of the two tangent directions must not be substituted into these formulas; doing so would erase the physical circumferences and their variations.

Choose a positive axial orientation and an angular origin by
\[
 \eta'(v)=\frac{2\pi\bar b}{C},\qquad
 \phi(s,v)=\frac{2\pi L(s,v)}{C(v)}+\phi_0(v),\qquad
 \phi_0'(v)=\frac{2\pi\gamma}{C}.
\]
Then \(\eta'>0\), \(\phi_s=2\pi h/C>0\), and \(\phi(s+P,v)=\phi(s,v)+2\pi\). These give a true global coordinate diffeomorphism of the annulus to a cylinder, with no local orientation test depending on a world radial projection. The chosen weighted phase simply removes the average shear.

Map this cylinder to the punctured round sphere by
\[
 q=(\operatorname{sech}\eta\cos\phi,\tanh\eta,
             \operatorname{sech}\eta\sin\phi)
\]
and define the radial density, using the inverse of the strictly monotone \(\eta(v)\), by
\[
 \lambda(\tanh\eta(v))=\frac{C(v)^2\cosh^2\eta(v)}{4\pi^2}.
\]
The comparison tensor \(H=\lambda q^*g_{\rm round}\) is rotational in these specified coordinates. It has the particularly simple orthonormal coframe
\[
 \omega_1=h\,ds+(\bar a+\gamma)\,dv,\qquad
 \omega_2=\bar b\,dv,\qquad H=\omega_1^2+\omega_2^2.             \tag{1}
\]
In particular it agrees with the actual metric in the ring tangent direction exactly.

## Both metric extremes

Take the oriented physical tangent frame \(T,U=(X_v-aT)/b\). In the coframe (1),
\[
 dX=T(\omega_1+p\omega_2)+U r\omega_2,\qquad
 p=\frac{a-\bar a-\gamma}{\bar b},\quad r=\frac b{\bar b}>0.
\]
Consequently the actual relative Gram matrix is exactly
\[
 B=\begin{pmatrix}1&p\\p&p^2+r^2\end{pmatrix}.                 \tag{2}
\]
No small-error assumption is used. Put
\[
 \rho=\operatorname{arcosh}\frac{1+p^2+r^2}{2r}\ge0.
\]
The two eigenvalues of (2) are \(r e^{-\rho},r e^\rho\), and hence
\[
 \max_i|\log\lambda_i(B)|=|\log r|+\rho.
\]
This controls expansion and compression simultaneously. The actual requested relative error is
\[
 \max\{r e^\rho-1,\;1-r e^{-\rho}\}.
\]
Thus \(p=0,r=1\) is equivalent to exact rotationality for this complete-ring coordinate construction. A bound on an average of \(p,r\) cannot replace their full maximum.

For a fixed radial density selected at the end of construction, \(\sup|\log\lambda_i(B)|\le\log(1+\epsilon)\) implies the relative Gram error is at most \(\epsilon\). During the physical solve the comparison tensor is allowed to change with \(X\); it becomes the fixed \(g\) of the requested construction only after all its parameters and the resulting coordinates have been frozen.

## A geometric form of the shear condition

Let \(\kappa_g=\langle\partial_\ell T,U\rangle\) be the geodesic curvature of a ring. Differentiating \(h\) and using the orthonormal frame gives
\[
 h_v=a_s-hb\kappa_g,\qquad
 C_v=-\int_0^P hb\kappa_g\,ds .
\]
Therefore
\[
 a-\bar a
 =a(0,v)+\int_0^{L(s,v)}
       \bigl(b\kappa_g-\langle b\kappa_g\rangle_{\rm arclength}\bigr)\,d\ell .
\]
It follows that \(p=0\) exactly when \(b\kappa_g\) is constant along that ring. Together with \(r=1\), the two conditions say that both the normal spacing \(b\) and geodesic curvature \(\kappa_g\) are constant around every ring. This equivalence refers to this foliation. It does not turn a failed fixed-foliation numerical solve into a no-go theorem for general rotational metrics.

## The regularity needed for real two-jets

The second \(v\)-derivative of the prefix length does not require a third derivative of the physical immersion. Integration by parts gives
\[
 L_{vv}=
 \int_0^s\frac{|X_{sv}|^2-(T\cdot X_{sv})^2}{h}\,d\xi
 +[T\cdot X_{vv}]_0^s-\int_0^s T_s\cdot X_{vv}\,d\xi .       \tag{3}
\]
The same formula for \(C_{vv}\) has no endpoint term by periodicity. All terms in (3) depend continuously on the actual two-jet and \(h>0\). One can first prove it for a smooth immersion and then approximate in \(C^2\), uniformly on a compact regular annulus. This proves the claimed second derivatives and their continuity. The phase above is \(C^2\) by the same identities, and \(\eta\) is \(C^2\).

A regular sphere requires additional true polar charts. In the new complete carrier the retained hard polar disks have the actual round stereographic metric
\[
 (1+\varrho^2/(4R^2))^{-2}
       (d\varrho^2+\varrho^2 d\theta^2)
\]
and each material ring in that core has constant \(\varrho\) and \(\theta=\sigma s\). The construction then gives, up to the matching integration constant \(c>0\),
\[
 \eta=\log(c/\varrho),\qquad
 q=\frac{(2c\xi_1,c^2-|\xi|^2,2c\xi_2)}{c^2+|\xi|^2}.
\]
This is an actual regular Cartesian two-jet at the pole. The corresponding fixed radial density extends as
\[
 \lambda(z)=
 \frac{c^2}{[\,1+z+c^2(1-z)/(4R^2)\,]^2}
\]
at the upper pole, with the reflected formula at the lower one. Such regularity is not automatic for an arbitrary family of shrinking curves. The literal flat cylinder and the exact rotational saddle shoulders also have \(p=0,r=1\); their open hard regions are preserved by the physical basis.

## Exact finite differentiation and its limits

The [whole-ring implementation](../scripts/r940_exact_full_ring_arclength_area_metric_and_its_physical_adjoint.py), blob **ee7251b16f882ab7158af7c1ecf0670c63215eea**, uses fixed periodic trapezoidal integration on every complete equally spaced ring. It differentiates \(h,T,a,b,h_v,C,C_v,\bar b,\bar a,\gamma,p,r\), including both denominators and the entire angular-origin gauge. It then differentiates the exact matrix logarithm of (2), including repeated eigenvalues.

For this fixed quadrature the prefix operator is
\[
 (\mathcal P x)_j=\Delta s
   \left(\sum_{k=0}^j x_k-\tfrac12x_j-\tfrac12x_0\right).
\]
Its exact transpose is a reverse prefix with the corresponding endpoint correction. The JVP and VJP use that same pair; they do not silently replace the prefix by an independent integral approximation. Independent hosted arithmetic checked the scalar chain on two smooth full rings with centered differences of order \(2\,10^{-9}\) and an adjoint inner-product discrepancy of order \(10^{-16}\). The Python kernel's separate native audit is still required on the actual physical input.

A fixed quadrature is not the continuous integral in (1). The final construction must refine or enclose those actual integrals while keeping the physical formula and all chosen parameters fixed, and must verify the full continuum error and polar matching. This source and theorem are construction tools, not a completed isometric closed family.
