# A thick closed two-cap sphere carries a standing infinitesimal bending and a scalar third-order fixed-metric test

We join a hyperboloidal waist to two round spherical caps, smooth both interfaces, and tune one meridian parameter to close an actual angular mode of order two at both poles. Its normal speed on the waist equals \(\cos 2\phi\). An ambient infinitesimal Euclidean motion has only first harmonics in its normal speed on that circle. Cohn-Vossen already gives a closure equation for angular order two on a hyperboloidal waist with two caps, including a seam parameter involving the same radical \(\sqrt{17}\). His §6 states the resonant third-order compatibility question and §7 discusses the curvature jump of the elementary model. We credit that construction and the frequency pattern there. [Cohn-Vossen, §§6–7, Russian translation pp. 78–80](https://www.mathnet.ru/eng/rm8042). [Hu, §1.7](https://hexagonmath.org/pdf/2611.00534v1) describes this distinction between the first two orders and fixed-metric integration. Earlier [R150](../../visible-flex-exact-nearby/results/R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md) already constructs closed infinitesimally bendable spheres, including a global mode vanishing on an open set. Here the new input is a thick two-cap geometry, the signed obstruction for one handedness of ruled data, an explicitly resonant standing wave, and a fixed-metric calculation beyond first order.

## A positive cap covering more than a hemisphere

Use the unit outward Gauss direction \(n\) and support \(h\) with inverse Gauss map \(X=hn+\nabla_{S^2}h\). On a Gauss domain \(\Omega\) the prescribed positive constant \(K=1/S^2\) gives \(\det(\nabla^2 h+hI)=S^2\) on the positive definite branch. At a round sphere \(h=S\) the Dirichlet derivative in \(h\) is \(S(\Delta+2)\). On each proper smooth disk strictly containing a closed hemisphere its first Dirichlet eigenvalue is below 2 by strict domain monotonicity. The second is above 2. Otherwise extend the first two eigenfunctions by zero onto the unit sphere and take a nonzero mean-zero combination. Equality in the spectral gap on the full sphere forces a first spherical harmonic, which cannot vanish on the open complement. Thus the usual Dirichlet Schauder inverse and the Banach implicit function theorem give a unique nearby positive cap for sufficiently small perturbations of the support trace and domain. This domain can cross the equator.

On a given spatial rim \((X,N)\) the prescribed trace is \(h=X\cdot N\). The missing scalar condition is
\[
 \partial_{\nu_\Omega}h=(X-hN)\cdot\nu_\Omega .
\]
The tangential boundary derivative is already fixed by \(N\cdot X'=0\). Satisfying the normal condition recovers \(X\) and \(N\) along the marked circle. Their tangential derivatives determine two components of the second form; the common Gauss determinant determines the third when \(b_{TT}\ne0\). If the intended material cap is a round disk, its circumference and its signed constant boundary geodesic curvature must also agree. In that case the developing map of the constant-curvature simply connected disk sends the boundary once onto the prescribed spherical latitude. Its oriented sheets have positive multiplicity. The local side along the boundary and Gauss–Bonnet's exact area remove any extra full spherical sheets, giving the desired single material cap. The Dirichlet inverse leaves the normal condition to solve.

## The phase at a rim

On an axially symmetric reference \(X=(R(z)e_r(\phi),z)\), write a complex harmonic infinitesimal displacement as \((u e_r+v e_\phi+h e_z)e^{in\phi}\). Isometry gives \(in v=-u\) and
\[
 u'=(1-n^2)R'u/R-n^2h/R,\qquad h'=-R'u'.
\]
Thus \(\operatorname{Im}(\bar u h)/R\) is constant because this real two-by-two system has trace \(R'/R\). At a regular upper pole every smooth-order-\(n\ge2\) displacement has \(h\to0,\ u=O(R)\), forcing that constant to vanish. The graph uses a meridian increasing in height, and the relation can cross \(R'=0\).

For the round director of the preceding [periodic belt](R939-one-closed-periodic-ruled-belt-and-both-of-its-mixed-curvature-collars-carry-the-same-metric-through-a-genuine-motion.md), set \(a=\sin\theta_0,\ b=\cos\theta_0,\ \tau=a/b,\ p=\sqrt{1+w^2}\). At ruling coordinate \(r=w\) the central curve is \(\gamma=\tau e_\phi(\xi)\), the rim height is \(wb\), radius \(R=\tau\sqrt{1+w^2b^2}\), and its outward normal is \((e_\phi+wb e_r-wa e_z)/p\). The sphere tangent along the entire rim has radius \(S=p\tau\), center height \(w/b\), and polar cosine \(c=-wa/p\). For director variation \(g=e^{in\xi},\ G'=g\), differentiation gives \(\delta\gamma=g e_\phi+\tau G e_z\) up to translation. Consequently \(u=\sqrt{1+w^2b^2}\,g,\ h=-wa g+\tau G\). Both convert to the same common phase in the material longitude. They give \(\operatorname{Im}(\bar u h)/R=-1/n\). A single handedness cannot reach a regular pole through any such rotational meridian. This is a first-variation statement at the round director.

The mirror-conjugate data supply the opposite sign. At a plane-reflection waist prescribe \(u(0)=1,h(0)=0\) and take the standing mode. In terms of \(z=rb,\ q=\arctan z\), its real amplitudes on the hyperboloidal reference are
\[
 u=\sqrt{1+z^2}\cos(nq),\qquad h=\tau[-z\cos(nq)+\sin(nq)/n],\qquad v=-u/n
\]
in the real convention \(u\cos(n\phi),v\sin(n\phi),h\cos(n\phi)\). They solve the real system for \(R=\tau\sqrt{1+z^2}\).

On a sphere of radius \(S\), with outward polar cosine \(c=\cos\Theta\) and \(s=\sin\Theta\), the regular solution is
\[
 (u,h)=\tan^n(\Theta/2)\,(ns,1+nc).
\]
Substitution into the two real equations verifies this formula; replacing \(n\) by \(-n\) gives another solution and their determinant is \(2nR/S\). Smoothness at the pole selects the regular solution. Equivalently the normal support variation is \(\tan^n(\Theta/2)(n+\cos\Theta)\), which has Dirichlet-to-normal eigenvalue \(n/s-s/(n+c)\) on the Gauss sphere.

The whole upper cap is compatible with standing rim data precisely when \((1+nc)u-n s h=0\), or
\[
   p\cos(nq)-\tau\sin(nq)=0 .
\]
The reflected lower cap satisfies the same equation. With \(\theta_0=\pi/4,\ n=2,\ z=x=w/\sqrt2\), the simple root satisfies \(x^2=(5-\sqrt{17})/4\). In the piecewise limit \(2\cos(2q)=(1+\sqrt{17})/4\) is not an algebraic integer. Therefore \(q/\pi\) is irrational and the same standing condition has no other integer \(n\ge2\). The finite smoothing below separately checks the only complementary nonzero frequency needed at second order.

## A genuine regular closed base

Choose \(\tau=1\). The sharp reference radius is \(\sqrt{1+z^2}\) up to \(z=x\), and \(\sqrt{S^2-(z-2x)^2}\) from there to \(z=2x+S,\ S=\sqrt{1+2x^2}\). The lower half is its reflection. Over \(x-\eta\le z\le x+\eta\) replace the radius by the unique quintic Hermite polynomial matching its value, first derivative, and second derivative at both ends. It defines one \(C^2\) closed embedded sphere with smooth genuine poles. Its induced metric, including the full transition, is fixed in the subsequent calculations. The initial \(n=2\) system evolves from the exact lower end of the transition and the exact regular cap test is imposed at the upper end. The source computes directed opposite signs at two parameter values and encloses the nonzero \(n=4\) mismatch throughout that root box. Define the actual input by a root in the stated box, for example the smallest one. The reported floating point root is an approximation within that box.

For clarity, strictly positive sectional radius and a curvature bound \(B\) give a complete tube on this surface of revolution. Offsetting the meridian by any signed distance \(|d|<1/B\) multiplies the derivative of its height by \(1+d\kappa_{\rm mer}\) and its radius by \(1+d\kappa_\phi\), using the outward derivative convention. The open meridian remains height-monotone and has positive radius. The two endpoints move to their respective signed polar heights. Every signed parallel sphere is embedded. At fixed height and fixed azimuth the resulting radius increases in \(d\) with derivative \(1/N_r>0\), where \(N_r>0\) is the radial normal component. Thus the full signed parallel family is injective, so the reach is at least \(1/B\). The arithmetic also bounds the entire splice within the origin ball, and each unmodified sphere lies in the origin ball of radius \(2x+S\). This verifies the diameter before any bending expansion. A smooth variant follows by a fixed compact mollification in the interior around each join followed by a local cutoff within the smooth profile pieces. Its radius and first derivative converge uniformly, and its curvature stays bounded by the adjacent bounds plus a vanishing allowance. The exact simple-root limit gives opposite signs for sufficiently fine smoothing and a nearby \(x\). That variant has its own fixed metric.

## Fixed-metric equations at orders two and three

For a temporal Taylor expansion \(X+\epsilon V_1+\epsilon^2 V_2+\epsilon^3 V_3\), all coefficients are in the original fixed \((z,\phi)\) chart. The lower-order products in the \(zz,\phi\phi,z\phi\) equations give right sides \(A,B,C\), with a factor \(-1/2\) on each squared column and \(-1\) on the mixed product. Use cosine coefficients on the first two and sine coefficients on the third. The exact linear equations for a real harmonic \(n>0\) are
\[
 R'u'+h'=A,\quad R(u+nv)=B,\quad Rv'-R'(nu+v)-nh=C.
\]
Writing \(U=u-B/R,\ H=h+R' B/R\) yields
\[
 U'=(1-n^2)R'U/R-n^2H/R-nC/R,\qquad
 H'=A+R''B/R-R'U'.
\]
At order two the right side contains only angular orders 0 and 4. At order three the necessary compatibility for the resonant mode \(n=2\) is
\[
 \int_0^{z_{\rm top}}\left[u_1 A_3+\frac{u_1R''}{R}B_3+
                   \frac{n(R'u_1+h_1)}{R}C_3\right]\frac{dz}{R}=0 .
\]
The integrand is the derivative of \(\det((u_1,h_1),(U_3,H_3))/R\). The plane-reflection waist gives \(R'=h_1=h_3=0\) there. At the spherical pole \(u_1=O(R^3),h_1=O(R^2)\), while \(V_3\) is bounded and the products \(B_3=O(R^2)\) for regular fields. Both endpoint determinants vanish. The calculation applies to this prescribed first variation and the reflection-symmetric coefficients. For a more general proposed smooth branch with the same symmetric first variation, averaging the second equation under the two reflections first and taking the symmetric third-order projection gives the same necessary test. Adding a second-order multiple of the order-two angular kernel creates only frequencies 0 and 4 in its products with \(V_1\). Axial rigid freedoms can be removed by fixing a rigid gauge. No derivative in the meridian-design parameter is present.

## Numerical second and third variations of the registered fixed metric

Run **47582845157**, job **145871043182**, uses \(\eta=.018\). Its computed seam parameter is .4682135055086332. A fifth-order interval Taylor bound on the exact two-by-two transfer gives opposite \(n=2\) mismatches at that decimal plus and minus \(2\,10^{-7}\), respectively below \(-3.95\,10^{-7}\) and above \(3.95\,10^{-7}\). The \(n=4\) mismatch throughout the box lies within \(-1.19\pm.00388\). On the same *entire root box* its directed maximum curvature is below 1.315627, its diameter is at most 4.271561264 and its reach is at least .7600940181. The exact surface at a closed-mode root thus has both its principal-curvature and global normal-tube budgets. The pointwise finite maximum-curvature reading 1.0 is sharper and unverified between samples.

The program fixes that computed root throughout its second- and third-variation calculations. It solves separately for the even angular orders 0 and 4 in latitude coordinates smooth at both poles. Each of three quintic spline spaces includes the two join boundaries with repeated knots. Its fitted and independent integration rules use 9 and 16 Gauss stations in every meridional knot span, respectively. The three held readings were

| Meridional spans in waist, splice, cap | Largest order-0 quadratic equation residual | Largest order-4 quadratic equation residual | Cubic compatibility projection |
|---|---:|---:|---:|
| 8, 7, 14 | .00459186 | .000757025 | −.004311699 |
| 16, 12, 28 | .000844540 | .000134879 | −.004367316 |
| 28, 20, 48 | .000157097 | .000030836 | −.004368552 |

In the finest held evaluation the three integral terms were \(+.1648861318,-.4478744271,+.2786197433\). Their nonzero sum persists under the two observed refinements. This evidence concerns the selected metric and kernel direction. An enclosure of the continuum forced second-variation fields and the resulting integral is still required for a strict third-order exclusion. Conversely a zero cubic coefficient would leave the higher orders, the full finite motion, and the requested displacement to establish.

[Actual source](../scripts/r939_solve_the_second_variation_and_project_the_third_onto_the_true_closed_mode_of_a_thick_two_cap_sphere.py), blob 3f9ce0a24420ea8c50965828303bddbd7136cbe7. [Input and radial resolutions](../computations/third-variation-of-one-fixed-thick-sphere-with-a-closed-second-angular-mode-20261205.json). Artifact 15958951853 contains the directed root and geometry enclosures, the actual coefficients, both quadratures and all three cubic product components on each grid. Size 765,383 bytes, SHA-256 f3d7d4c2aedbc57638f2108cc3ddcf3089cf1b31ecf78f8d1001a81e31273631.
