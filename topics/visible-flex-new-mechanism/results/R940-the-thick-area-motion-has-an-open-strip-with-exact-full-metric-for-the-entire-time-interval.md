# An open material strip with the exact full tensor in the thick area-controlled motion

**Proved.** The [thick area-controlled spheres](./R940-a-thick-motion-retains-the-0-81-ppm-end-tensors-and-the-same-area-tolerance-at-every-material-point.md) admit a modification in an arbitrarily small neighborhood of their marked waists. For one closed material sphere and one fixed metric $g_*$ the modified motion satisfies all of
$$
\begin{aligned}
 D_0&<2.98, & \inf_t\operatorname{reach}F_t&\ge .298,\\
 \delta_{\rm mat}(0,1)&>.89981294492,&\delta_{\rm E}(0,1)&>0,\\
 (1-\epsilon)g_*&<F_i^*e<(1+\epsilon)g_*\quad (i=0,1),&
 1-\epsilon&<dA_t/dA_{g_*}<1+\epsilon \quad (0\le t\le1)
\end{aligned}
$$
with $\epsilon=.81\cdot10^{-6}$. In addition $F_t^*e=g_*$ **for every time on one fixed open annulus** containing the entire marked waist. The new comparison metric is the arithmetic mean of the two new end tensors. Outside the modification the original tensor and maps are unchanged. We keep the area inequalities, without requiring the density to be affine in time inside the transition.

This is a transfer of the exact metric condition to a set with interior on a globally thick family. The shear on the two complementary disks and a refinement at fixed data remain to be solved.

## A local replacement with a uniform bound on the normal curvature

Here is the general step, including the control needed when the second derivatives of the two pieces disagree. Let $Y_t$ be a continuous $C^2$ family on a compact closed material surface, with reach uniformly greater than $R$. Let $Z_t$ be a continuous family in spatial $C^2$ in a neighborhood of a fixed two-sided closed curve. Require equality of the full position and first jet at that curve. Suppose the absolute normal curvatures of $Z_t$ there are uniformly less than $1/R$. One can replace $Y_t$ by $Z_t$ on a common smaller strip, keeping reach at least $R$ and making the change arbitrarily small in uniform $C^1$. No agreement in the transverse second derivative is required.

In fixed local product coordinates $(x,s)$ along and across the curve put $D_t=Z_t-Y_t$. In these coordinates $D_t=O(s^2)$ and $\partial D_t=O(|s|)$ uniformly. Take a smooth real function $f$ with values in $[0,1]$, zero on $(-\infty,0]$ and one on $[1,\infty)$. On $0<|s|<r$ use
$$
 \chi(s)=f\big(\log(r/|s|)/L\big),\qquad
 X_t=Y_t+\chi D_t .
$$
Take $X_t=Y_t$ outside and $X_t=Z_t$ on $|s|\le r e^{-L}$. For $L\ge1$,
$$
 |s\chi'|+|s^2\chi''|\le C_f/L .
$$
Thus $X_t-Y_t$ is $O(r)$ in spatial $C^1$ and
$$
 \partial^2 X_t=(1-\chi)\partial^2Y_t+\chi\partial^2 Z_t+O(1/L)
$$
uniformly, with no factor $r^{-1}$ in the last error. The first jets of the two maps are uniformly close throughout that shrinking neighborhood. The normals and inverse tangent metrics converge uniformly there to the ones at the base curve. Contracting the displayed second derivatives with the normal and a unit tangent direction bounds the absolute normal curvatures by the larger of the two seam bounds plus $o_{r\to0}(1)+O(1/L)$. Keep a strict uniform curvature margin by taking $L$ large, then $r$ small.

For clarity, the passage from this local bound to the complete tube uses no convergence of second derivatives of the replacements. Suppose there were failures for arbitrarily small $r$ at this fixed $L$. The maps are embeddings for small $r$ by compactness of the original family and openness of embedding in $C^1$. In the normal chord criterion, a pair violating
$$
 2R\, |(X_t(q)-X_t(p))\cdot n_t(p)|\le |X_t(q)-X_t(p)|^2
$$
must have coincident limiting parameters by uniform $C^1$ convergence and the original strict reach margin. Use a common regular coordinate chart, parameter difference $v$ and the straight segment in the chart. All second derivatives of the replacements are uniformly bounded by the displayed formula. Along the segment the first derivatives and normals vary by $O(|v|)$. For a uniform $k<1/R$ the second derivative in direction $v$ contracted with the base normal is therefore bounded in absolute value by
$$
 k|dX_t(p)v|^2+O(|v|^3).
$$
Twice integrating gives a factor $1/2$ while the squared chord is $|dX_t(p)v|^2+O(|v|^3)$. Uniform immersion contradicts failure. Conversely the chord inequalities ensure uniqueness for every nearest point distance below $R$ by expanding the squared distance to any competing foot. This proves the replacement.

## Applying the replacement to the marked disks

Use the exact family from the cited area construction. Its verified unscaled reach is at least $.30276$. The horizontal and vertical scale brackets there imply a uniform lower bound
$$
 .30276\min(.993^2/1.000071,1/1.0156)>.29810.
$$
Take $R=.298$. Write $x=C\phi$ with $2\pi C$ the common waist length and $s$ for signed material meridian distance to first order at the waist. In the original disk coordinates this last variable is $L_0 v$ on the north with the prescribed initial meridian speed $L_0$; it changes sign on the reflected side.

We recall the full first jet of the marked maps, since a perimeter equality alone would not suffice. In the scaled but unregistered body the waist is horizontal and the transverse derivative is vertical, with positive speed independent of angular position. The first transverse derivative of its area density vanishes there. Indeed the horizontal map has zero first transverse derivative, and the vertical coordinate has zero second transverse derivative by the imposed data. These properties survive the body interpolation and the two spatial scalings. Both marked end densities are one at $s=0$ in $(x,s)$, and both have zero first transverse derivative. The target density of the original transport therefore has the same two properties. The cumulative latitude map at zero has derivative equal to the reciprocal of the body's constant transverse speed, by integrating the body density over the waist of length $2\pi C$. The normalized cumulative angle maps have zero transverse derivative there. The phase $t u_1(v,\pi/2)$ used to fix the terminal labeling also has zero transverse derivative at the waist, by [the explicit phase formula](./R940-one-initial-area-form-through-a-complete-thick-motion-of-the-third-pair-of-mirrored-spheres.md). Their composition gives a unit arclength waist map $\gamma_t(x)$ with
$$
 Y_t(x,0)=\gamma_t(x),\qquad (Y_t)_s(x,0)=e_3 .
$$
In particular no varying tangential component has to be removed from the second formula.

Now take the generalized cylinders
$$
 Z_t(x,s)=\gamma_t(x)+s e_3.
$$
Their metric is identically $dx^2+ds^2$. Their principal curvatures at zero are zero and the signed curvature of $\gamma_t$. Its absolute value is at most $1/.29810$ because $\gamma_t$ is a plane section with normal in that plane, hence its curvature is a normal curvature of the old body. The replacement applies simultaneously to every time, using a common positive inner width. Set $F_t=X_t$ and $g_*=(F_0^*e+F_1^*e)/2$. The exact strip equality follows. On the entire sphere the two-sided spectral inequalities for the ends and the area inequalities for all times are open in the uniform first jets, with a common margin by compactness. They persist for sufficiently small $r$. The diameter and both displacement inequalities also persist. Indeed for two maps perturbed in uniform norm, any fixed rigid alignment changes its error by at most the sum of the perturbations, a bound preserved under taking infima. The Hausdorff distances obey the same estimate. The endpoint waist witnesses themselves have not moved.

Every width in this argument is chosen once for the full time interval. Making the strip narrower is not a way to obtain the missing equality on its complement.

## A spatial flat strip inside this same motion

We give an optional version in which even the exact waist of the new sphere need not stay planar. Start inside the preceding cylindrical strip. The [end waists](./R940-enlarged-cartesian-fields-give-a-whole-sphere-0-81-ppm-tensor-window-on-the-two-marked-ends.md) have strictly positive turning rate. This persists on a closed time subinterval just inside the initial time. Here the waist is analytic in angle, centrally symmetric and continuously dependent in every angular derivative, by the linear body interpolation, scaling and normalized arclength parametrization. On that subinterval use the [spatial waist frame](./R940-an-antipodal-spatial-geodesic-and-its-exact-common-hyperbolic-collar.md) with the actual normal angle $\alpha$ of the registered planar waist and its derivative $p$ in $\phi=x/C$. Take a small nonzero multiple of $\cos(3\phi)$ for $b$, multiplied by a continuous time cutoff supported in that interval. The proof there uses only the positive turning rate and central symmetry, so the estimates for the five-mode numerical example are unnecessary. The perturbed waist is genuinely nonplanar whenever the cutoff is nonzero. The primitive of its unit tangent is centered by antipodality. The new frame and its spatial derivatives converge uniformly to the planar data as the amplitude tends to zero.

There is an explicit extension with **the identical product metric**. Put $r=\tau/\kappa$, take $z$ to be the old circumferential material distance, and solve
$$
 z=x+s r(x),\qquad W(z,s)=\gamma(x)+s\{B(x)+r(x)T(x)\}.
$$
The material circle map is a diffeomorphism for $|s|\sup|r_x|<1$. In the notation of the spatial frame, $(B+rT)_x=r_xT$ since $\tau-r\kappa=0$. Thus
$$
 W_z=T,\qquad W_s=B.
$$
This gives the exact product form directly. Outside the support of the time cutoff use the earlier cylinder. On a fixed smaller strip this construction tends to the cylinder in spatial $C^2$, uniformly in time. Inside the original exact strip use an ordinary smooth spatial cutoff to insert $W$, equal to $W$ on a still smaller fixed core. A sufficiently small positive amplitude preserves the strict reach, area and displacement margins by $C^2$ continuity. The marked ends are unchanged in this second operation. In particular the same fixed comparison metric still works, including on the product core.
