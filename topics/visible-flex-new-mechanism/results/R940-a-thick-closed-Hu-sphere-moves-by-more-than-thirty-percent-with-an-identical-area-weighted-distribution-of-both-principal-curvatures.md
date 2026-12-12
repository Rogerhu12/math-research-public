# A thick closed sphere has a nonrigid motion with the full area-weighted distribution of its principal curvatures fixed

For one continuous family \(X_t\) of \(C^2\) embedded spheres, and every continuous real function \(F\), the integral
\[
 \int_{X_t}F(\kappa_1,\kappa_2)\,dA,\qquad \kappa_1\le\kappa_2,
\]
is exactly independent of \(t\). This includes area, integrated mean curvature, both Gaussian curvature masses, all curvature moments and the full joint distribution. The family has \(D_0<2.642592\), two-sided reach at least .270259 at all times, displacement of material marks above \(.30676596D_0\) for both rigid signs, and unmarked Hausdorff displacement above \(.08012652D_0\). Its explicit static tensor satisfies a weaker uniform spectral bound \(E<.778650\); constant curvature distributions alone do not give the prescribed metric accuracy.

## Moving a curvature profile

Use the full convex centrally symmetric meridian \(\beta=(x,z)\) and the straight .94 legs and rounded end caps of the [neutral-line sphere](R940-one-closed-rolling-Hu-motion-with-both-endpoint-displacements-preserves-area-and-integrated-mean-curvature-on-every-longitudinal-slice.md). Let \(b=-w/2\) be the meridian's central horizontal coordinate. On the old curved half use its true neutral-line arclength \(\lambda=s-b\alpha_0(s)\), where \(\alpha_0(s)=\int_0^s\kappa_0\,ds\). It ends at \(L_b=.408-b\phi\), \(\phi=k(.4+.004)\). The old neutral curvature profile is \(p(\lambda)=\kappa_0/(1-b\kappa_0)\). It is constant near \(\lambda=0\), and its value and derivative vanish at \(L_b\). All of these material coordinates are fixed once.

Let \(c\) decrease linearly from .9999 to .47. On \([0,cL_b]\) take signed curvature \(p(\lambda/c)\). Split the remaining part of \([0,L_b]\) into sixteen equal cells of length \(h=(1-c)L_b/16\). At fractional position \(u\in[0,1]\) in a cell put
\[
  \sigma_j\, p\!\left(|2u-1|\,L_b\right),
  \qquad (\sigma_0,\sigma_1,\sigma_2,\sigma_3)=(+,-,-,+)
\]
and repeat the four signs. Use zero curvature on the .94 straight leg. Integrate the actual signed curvature in neutral arclength to obtain a unit-speed centerline and its plane normal \(n\). It starts at transverse coordinate \(b\). The surface is the sweep \(C(\lambda)+(x-b)n(\lambda)+z e_z\); reflect across the middle to form the opposite arm, with its own outward end. Attach the existing rounded and flat cap by its actual new end frame. The first time has positive cell lengths. Their common positive lower bound, the flat peak of \(p\), and its zero value and derivative at every cell seam give a \(C^2\)-continuous path in the fixed atlas. This positive initial length is part of the construction.

## Curvature distribution

For a signed neutral curvature \(v\) and transverse arclength \(l\), put \(J=1-v(x-b)\). The area measure over a slice is \(J\,dl\,d\lambda\) and its outward principal curvatures, before sorting, are
\[
  \kappa_\beta(l),\qquad -\frac{v n_x(l)}{1-v(x(l)-b)}.
\]
At the diametrically corresponding arclength \(l+P/2\), both \(n_x\) and \(x-b\) change sign and \(\kappa_\beta\) stays the same. Thus the integral over a complete section of any function of the two sorted curvatures, weighted by true area, depends only on \(|v|\). For every scalar test \(f\), the first compressed piece contributes \(c\int_0^{L_b}f(p)\,d\lambda\). Every remaining cell contributes \((h/L_b)\int_0^{L_b}f(p)\,d\lambda\) after the two linear substitutions on its halves. Their sum is the original distribution exactly. The straight legs and caps have the same curvature integrals under their rigid placements. The argument also applies to bounded Borel tests.

## Tube, diameter and endpoint witnesses

The neutral curvature magnitude stays below 1.682357. On the transverse range needed for the entire rolling tube the parallel strip Jacobian is at least \(1-\|p\|_\infty(w/2+.270259)>.06760\). Each cell turns by at most \((1-c)\phi/16\) and the signs cancel in pairs. In particular all centerline tangents, including those on the extended straight ends, stay in the same open half-plane. The strictly ordered parallel graphs and convex sectional and cap bounds from the neutral-line construction give global injectivity of the open normal tube at radius .270259.

The initial member is close in position to the previously enclosed uncompressed sphere. At a fixed neutral station the angle changes by at most
\[
 (1-c_0)\{17\phi/16+\|p\|_\infty L_b\}<.000268764,\qquad c_0=.9999.
\]
On the compressed core this follows by comparing \(c_0\alpha_0(\lambda/c_0)\) with the original angle written in neutral arclength. On the sixteen cells use the uniform excursion and the remaining original arclength. Integration and rotation of the attached shoulders and caps give pointwise position change below .000610503, since their distances in the horizontal plane cost at most \(L_b+.94+.2706+w/2\) times that angle error. This proves the new initial diameter bound.

Choose the same two symmetric \(x=0\) material points at cap rounding angle .955. Write \(s_x(c)\) for the horizontal centerline advance obtained by integrating \(\cos(c\alpha_0)\) in the original \(s\) coordinate up to .408, and \(A,B\) for the inward and axial rounding distances. Then the true half-chord is
\[
 c\,s_x(c)+\big[(1-c)L_b\,m+.94+B\big]\cos(c\phi)+A\sin(c\phi),
 \quad 1-\tfrac12[(1-c)\phi/16]^2\le m\le1.
\]
Indeed the compressed neutral center contributes \(c\,s_x(c)-b\sin(c\phi)\); the neutral transverse origin in the cap contributes \(+b\sin(c\phi)\). Opposite cell pairs give zero transverse advance. The initial half-chord is below .722380273 and the terminal one exceeds 1.533037382. Their difference and the terminal excess over the initial diameter give the stated two endpoint inequalities.

Finally, on the varying tube take the static tensor with transverse entry one, zero cross entry, and longitudinal entry \(1+\|p\|_\infty^2(x-b)^2\) in neutral arclength. Against \(J^2\) the scalar relative error is at most \(2q/(1+q^2)\), \(q=\|p\|_\infty w/2<1\). Ramp the extra square continuously to zero down the unchanged straight legs and use the original cap metric. The same bound holds there. The [world constructor and outward verifier](../scripts/r940_rearrange_complete_positive_and_negative_bend_packets_of_the_Hu_sphere_without_changing_its_joint_curvature_distribution.js) evaluate the fixed material two-jets, all new end frames and the stated diameter, spectral and displacement bounds.
