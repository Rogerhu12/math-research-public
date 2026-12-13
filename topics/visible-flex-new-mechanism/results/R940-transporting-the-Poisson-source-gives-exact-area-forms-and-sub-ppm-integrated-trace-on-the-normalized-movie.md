# Transporting the Poisson source gives exact area forms and a sub-ppm integrated trace test on the normalized movie

**Proved with explicit input conditions.** Use the [142-piece sphere](R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md) with its [106 ppm comparison to the middle](R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). Write $X=Y_{1/2}$, $A_t=|Y_t|$, $A_*=|X|$, $\lambda_t=A_t/A_*$, and $J_t$ for the area ratio of its registration $F_t:X\to Y_t$. Use $R=.298773$ and assume
$$
    A_t\le23.35,\qquad R\,{\rm Lip}_{Y_t}
           \big(\lambda_t/(J_t\circ F_t^{-1})-1\big)\le\exp(1500).    \tag{1}
$$
We give two conclusions.

* On these exact images choose $C^2$ diffeomorphisms $G_t:X\to Y_t$, continuous in $C^2$, preserving the published axis marks and equal to the identity at the middle, with area ratio **identically** $\lambda_t$ and
$$
     \frac1{A_t}\int_X \left(\tfrac12 |dG_t|^2-\lambda_t\right)\,dA_X
                                           <.60\cdot10^{-6}.         \tag{2}
$$
  The derivative norm is Hilbert-Schmidt and the integrand is nonnegative.
* Scale each pose about zero by $c_t=\sqrt{A_0/A_t}$ and take the correspondingly scaled middle as reference. These embeddings have a common area form over the entire material sphere. Their integrated positive half-trace excess divided by the common area is below $.60$ ppm, and the two displacement tests still hold simultaneously. To retain reach greater than $.1D_0$ it suffices to have either $D_0<2.9868$ or $\max A_t/A_0\le1.000033$, besides the published bounds.

The spectral requirement is stronger. For instance, determinant one and a half-trace excess $z$ correspond to Gram eigenvalues $1+z\pm\sqrt{2z+z^2}$. The result does not give pointwise one-ppm strain or vanishing error.

## 1. Transport the divergence source

We use the estimates of the [quadratic scalar correction](R940-the-fixed-142-piece-sphere-admits-a-quadratic-scalar-energy-correction-preserving-every-image-and-the-axis-marks.md). To get an exact area form, change the source during a flow in auxiliary time $s\in[0,1]$. On a smooth symmetric target with area measure $\nu$ take a symmetric mean-zero function $h\in C^{1,\alpha}$ with $1+h>0$ and $0<\alpha<1$. Set
$$
\begin{split}
  &\partial_s\psi_s=V_s\circ\psi_s,\qquad \psi_0={\rm id},\qquad
       V_s=\nabla u_s,\qquad \int u_s\,d\nu=0,\\
  &\Delta u_s=f_s-\bar f_s,\qquad
       f_s=\left(\frac{h}{1+s h}\right)\circ\psi_s^{-1},
                   \qquad \bar f_s=\frac{\int f_s\,d\nu}{\int d\nu}.
\end{split}                                                         \tag{3}
$$
The flow Jacobian is $(1+s h)\exp(-\int_0^s\bar f_a\,da)$ by the equation for its logarithmic derivative. Its integral equals the total area. Thus the exponential factor is one at every $s$, $\bar f_s=0$ and the terminal Jacobian is $1+h$.

Here are regularity details. On a fixed smooth parameter metric the mean-zero Poisson inverse is bounded from $C^{k,\alpha}$ to $C^{k+2,\alpha}$ for $k=0,1$ by the elliptic Schauder estimate, locally uniformly for smooth families. Recall the local proof for $k=0$. In flat coordinates differentiate the logarithmic potential twice, subtracting the center value of the density in the singular integral. For centers at distance $d$, the near part uses $\int_0^{4d}r^{\alpha-1}dr$. Farther out the derivative of the kernel gives $C d\int_{2d}^1 r^{\alpha-2}dr$. Both are $O(d^\alpha)$ and constant subtractions use the zero circular mean of the trace-free kernel. The harmonic remainder on smaller disks is controlled by the supremum. Freeze the principal coefficients on small charts and absorb the errors by the small scaled Hölder oscillations. Terms involving one derivative of the unknown are absorbed by interpolation with its supremum. A finite cover and compactness remove the supremum for mean-zero solutions by uniqueness. Differentiating in the charts gives the next estimate. Smooth approximation and the mean-zero solvability in the linked proof give the estimates for Hölder input as well.

Solve (3) locally by the ordinary differential equation in $C^{1,\alpha}$ mappings on neighborhoods of diffeomorphisms. Inversion on sets bounded in $C^{1,\alpha}$ with bounded inverse differential is locally Lipschitz into $C^{0,\alpha}$, by composing with the other inverse and integrating its first derivative along short coordinate segments. Composition with $h/(1+s h)$ gives locally Lipschitz dependence in $C^{0,\alpha}$ by the same argument. Poisson gradient gains one derivative, and right composition with the flow is locally Lipschitz in $C^{1,\alpha}$ since the velocities themselves are locally bounded in $C^{2,\alpha}$. Use local charts and, for continuity of the operations in the time variable, an exponent slightly below the input exponent.

A uniform bound for $|\nabla V_s|$ gives continuation. Indeed both flow and inverse have bounded Lipschitz constants by integration. The sources then have bounded Lipschitz norm, so the velocities have bounded $C^{1,\alpha}$ norm. The differentiated flow equation bounds the Hölder seminorm of its first derivative by integration and Gronwall. This bounds the sources in $C^{1,\alpha}$ and velocities in $C^{2,\alpha}$. Thus the flow extends at a finite endpoint. For continuous dependence of second derivatives, lower-order convergence with uniform higher Hölder bounds gives convergence of the sources in $C^{1,\beta}$ for $0<\beta<\alpha$, then of the velocities in $C^2$. Differentiate the flow twice. The maps respect the symmetries by uniqueness.

## 2. Uniform bounds along the flow

Take $\epsilon=.000106$. Use rolling radius units, with $A\le261.6$ for the smooth auxiliary surface area since $23.35/R^2<261.6$. Allow
$$
       {\rm osc}\ h\le d=.00021205,\qquad
       {\rm Lip}\ h\le\exp(1500)+1 .
$$
We have $|h|\le d$. The source has range length at most $d/(1-d)^2<d_1=.00021214$. As long as $\|\nabla V_s\|_{{\rm op},\infty}\le.4$ up to that time, the Lipschitz constant of $f_s$ is at most $(\exp(1500)+1)e^{.4}/(1-d)^2<\exp(1501)$.

Sections 2 and 3 of the quadratic correction give
$$
         \int |V_s|^2\,d\nu\le A\epsilon^2 B,\qquad
         B=(d_1/\epsilon)^2\left(1+\frac{A^2}{48(4\pi)^2}\right)<40.20 .
$$
A mean-zero variable of range length $d_1$ has second moment at most $d_1^2/4$ by integrating the product of its distances to the two ends. Thus integration by parts gives
$$
          \int|\nabla V_s|^2\,d\nu
                     \le A\epsilon^2(B+d_1^2/(4\epsilon^2)).
$$
Use the tangent chart estimates of Section 4 there, with $d_1$ for the source bound and $1501$ in place of $1500$. They give
$$
\begin{split}
   \|V_s\|_\infty&\le1.51\sqrt A\,\epsilon\sqrt B+.58d_1<.017,\\
   \|\nabla V_s\|_{{\rm op},\infty}
      &\le3.69\sqrt A\,\epsilon\sqrt B+
       d_1(1503-\log d_1)+.19\sqrt A\,\epsilon\sqrt{B+1.01}
                                         +1.348(.017)<.39 .
\end{split}
$$
These hold initially and improve the assumed bound on any continuation interval. When $h$ tends to zero in $C^1$ the same estimates give $\|V_s\|_\infty+\|\nabla V_s\|_\infty=o(1)$ uniformly, by using the shrinking range also in the factor multiplying the logarithm.

Write $k_s=\|\nabla V_s-\tfrac12 f_s I\|_{\rm op}$. By symmetry of the Hessian, $k_s^2=\tfrac12|\nabla V_s|_{\rm HS}^2-\tfrac14 f_s^2$. Integration by parts before bounding the right hand side gives
$$
        \frac1A\int k_s^2\,d\nu\le
         \epsilon^2\big(\tfrac12 B+d_1^2/(16\epsilon^2)\big)
         \le \epsilon^2(20.10+.251).                                \tag{4}
$$

## 3. The exact area densities on the actual $C^2$ surfaces

Use the common material parameter sphere. In the [position formula](https://github.com/Rogerhu12/math-research-public/blob/345860a6ac1d9f4726c3635e9b4d64b25a1a7ca3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) the fields are piecewise smooth with bounded third derivatives on each side of the finite spline and symmetry interfaces. At the poles the common Cartesian polynomial jet is followed by $r^j a(\theta)$ with $j\ge3$ and piecewise smooth angular coefficients with bounded derivatives through order three. In the Cartesian charts three derivatives of such a term cost at most $O(r^{j-3})$. Together with the $C^2$ matching this gives spatial $C^{2,1}$ and continuity in $C^{2,\alpha}$ for each smaller exponent, by the fixed finite list of spatial fields and continuous coefficients. Thus the true density forms $\mu_t$ are $C^{1,\alpha}$.

Approximate the target movie by smooth symmetric parametrizations as in Section 6 of the quadratic correction, continuously in time and uniformly close in spatial $C^2$. Apply a constant spatial dilation at each pose so the smooth area form $\nu$ has exactly the same mass $A_t$ as $\mu_t$. This dilation is $1+o(1)$. Use a common rolling radius $R-o(1)$ on the smooth targets. Their scaled areas remain below $261.6$. In the same material parameters define
$$
                   1+h=\lambda_t\,\mu_*/\nu,\qquad
                   1+h'=\mu_t/\nu,                                 \tag{5}
$$
where $\mu_*=\mu_{1/2}$. Both have mean one and $h'\to0$ in $C^1$. For $h$ the limiting range length is bounded by $2\epsilon/(1-\epsilon)<d$ by the original Gram comparisons. Its limiting intrinsic Lipschitz bound in the scaled units is at most $\exp(1500)$ by (1), with convergence of the differentials from the $C^2$ approximation. Thus Section 2 applies for sufficiently close smooth approximations. The ratios in (5) are unchanged on scaling all the forms by the same factor.

Let $\psi$ be the terminal map for $h$, and $\chi$ the one for $h'$. On the parameters take $\chi^{-1}\circ\psi$. Since $\chi^*\nu=\mu_t$ and $\psi^*\nu=\lambda_t\mu_*$, the pullback of the **true** $\mu_t$ is exactly $\lambda_t\mu_*$. At the middle the two flows are identical. Use the original physical parametrizations on both sides of this parameter map to define $G_t$. The resulting maps are $C^2$ diffeomorphisms continuous in $C^2$. They preserve the three mirrors. Both flows fix the material axis labels since those are isolated simultaneous fixed points of two reflections and the flows start at the identity.

## 4. Distortion along the transporting flow

For a differential with singular values $p\ge q>0$ put $z=\tfrac12\log(p/q)$. This is subadditive under composition. Along a flow trajectory it increases by at most the integral of $k_s$ for the differential of the flow starting at identity. Indeed the two instantaneous logarithmic length rates of any two transported directions differ by at most $2k_s$ by the Rayleigh quotient. Thus the auxiliary inverse $\chi^{-1}$ has $z=o(1)$ by the small-data part of Section 2. The differential for the identity in the parameters from the true middle metric to the smooth target metric has
$$
           z\le\tfrac14\log\frac{1+\epsilon}{1-\epsilon}+o(1)
                   \le .501\epsilon+o(1),
$$
and that from the smooth target to the true target metric has $z=o(1)$. The remaining cost is that of $\psi$.

Push $\mu_*/A_*$ by $\psi_s$ for the first source in (5). Its density with respect to normalized $\nu$ at the transported point equals $(1+h)/(1+s h)$ at the original parameter, at most $(1+d)/(1-d)$. Thus (4), the triangle inequality in $L^2$ and the uniform Hessian estimate give, with $z_t$ the distortion of $G_t$,
$$
 \begin{split}
    \|z_t\|_{L^2(\mu_*/A_*)}
     &\le\epsilon\left(.501+
             \sqrt{\frac{1+d}{1-d}(20.10+.251)}\right)+o(1)
          <5.015\epsilon,\\
    \|z_t\|_\infty&\le .39+.501\epsilon+o(1)<.391 .
 \end{split}
$$
Fix one sufficiently close smooth family to have these strict bounds. Since the determinant is exactly $\lambda_t$, the integrand in (2) is $\lambda_t(\cosh(2z_t)-1)$. The left hand side of (2) is at most
$$
            2\left(\frac{\sinh(.391)}{.391}\right)^2
                      (5.015\epsilon)^2<.60\cdot10^{-6}.
$$

## 5. Simultaneous geometry after normalization

Take $c_t=\sqrt{A_0/A_t}$. The area form of the scaled registration is $c_{1/2}^2\mu_*$. Relative to the corresponding scaled source the integrated positive half-trace excess divided by the common area is exactly (2). All maps vary continuously in spatial $C^2$ and the initial diameter is unchanged. From the original comparisons $c_t\ge\sqrt{(1-\epsilon)/(1+\epsilon)}$, so the scaled reach exceeds $.2987413$. This suffices if $D_0<2.9868$. Alternatively, if $A_t/A_0\le1.000033$ then the scaled reach is at least $.298773/\sqrt{1.000033}>.298768$, enough since $D_0<2.98768$.

For the simultaneous displacements take the two intercepts $x_0,y_0$ at the start of the published motion. Time reversal with exchange of the two axes gives $A_1=A_0$, so $c_1=1$. The two opposite labels with initial half-chord $y_0$ have terminal half-chord $x_0$. Their difference of half-chords exceeds $.8964855613>.3000607(2.98768)$ as in the published proof. Hence throughout an open interval adjacent to the end the marked test exceeds $.3000607D_0$.

On the first link in its affine clock $\theta\in[0,1]$, the original intercept $x(\theta)$ starts below $1.336$ and changes by less than $-.000759422458$. Its scaled value cannot be constant, since $|c_t-1|<.000107$ and $c_0=1$. Moreover $A_t$ is real analytic in this clock on the link. In fixed material charts the area integrand is a square root of a polynomial with a uniform positive lower bound on the real interval over each compact chart patch. Thus near any clock value it has a uniformly convergent analytic expansion on each of finitely many patches, which may be integrated. Hence the scaled intercept is nonconstant on every open subinterval. Its exchanged version on the final link is a critical radial value by the mirror symmetries. As in the [simultaneous-time proof](R940-a-complete-142-piece-closed-motion-at-148-ppm-with-marked-change-above-0-3000607.md), any congruence to the initial surface must preserve the inversion center zero, and the initial critical radial values have measure zero. Some time in the indicated marked interval therefore has positive unmarked change as well.

The scalar test also applies directly to the [cotangent energies](R940-a-finite-cotangent-test-for-the-fixed-physical-motion-with-free-vertex-registrations-at-the-time-knots.md). On shape-regular refinements of the normalized middle take the new marked positions at the time knots. The limsup of the positive cell excess divided by the common area is below $.60$ ppm by the uniform first-order interpolation estimate on the $C^2$ mappings and (2). A vanishing limit would need additional changes.
