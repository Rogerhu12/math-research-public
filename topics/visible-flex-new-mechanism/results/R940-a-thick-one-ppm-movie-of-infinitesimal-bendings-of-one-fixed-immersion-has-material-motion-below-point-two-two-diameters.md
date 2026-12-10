# A continuous family of infinitesimal bendings of one fixed immersion cannot generate the required finite material motion

Let \(X:M\to\mathbb R^3\) be a fixed \(C^1\) immersion on a closed connected surface. At each time let \(Y_t\) be an infinitesimal bending of \(X\), so \(\langle dX(v),dY_t(v)\rangle=0\) for every material tangent vector. Assume \(F_t=X+Y_t\) is continuous in the \(C^1\) topology, and \(F_0\) is a \(C^2\) embedding with extrinsic diameter \(D\) and reach at least \(D/10\). If one positive form \(g\) satisfies
\[
 (1-\epsilon)g\le G_t=dF_t^\top dF_t\le(1+\epsilon)g
\]
for every time, with \(\epsilon\le10^{-6}\), a translation aligns every material point of \(F_t\) with its initial position to within \(0.21706D\) in sup norm. This excludes the required \(0.3D\) displacement for this construction. Arbitrary spatial variation and time dependence of the infinitesimal bendings are allowed. The hypothesis is on one common fixed \(X\), including after each proposed material registration.

## Pointwise rigidity and the finite-error estimate

At a point choose an oriented orthonormal tangent frame for \(g_X\). By infinitesimal bending there is a unique vector \(\omega_t\) with \(dY_t(v)=\omega_t\times dX(v)\). The tangential two-by-two part of \(dY_t\) is skew and its two normal entries determine the remaining two components of this vector. Writing \(w_t\) for its two tangential components and \(z_t\) for its normal component gives
\[
 G_t=I+|\omega_t|^2 I-w_t w_t^\top .
\]
Consequently in the exact case \(z_t^2,\ |\omega_t|^2,\ w_tw_t^\top\) are all fixed. Each \(\omega_t\) is one of at most four vectors at this material point. Continuity in \(t\) makes the full differential fixed, and connectedness gives translations.

For finite error put \(\delta=2\epsilon/(1-\epsilon)\), so \((1-\delta)G_0\le G_t\le(1+\delta)G_0\). Align the first frame vector with \(w_0\), choosing either direction when \(w_0=0\). Set \(u=|w_0|,\ a^2=1+z_0^2,\ b^2=a^2+u^2\), so \(G_0=\operatorname{diag}(a^2,b^2)\). The smallest eigenvalue of \(G_t\) is \(1+z_t^2\), hence \(|z_t^2-z_0^2|\le\delta a^2\). Testing the two initial directions gives
\[
 w_{\perp,t}^2\le2\delta a^2,\qquad
 |w_{\parallel,t}^2-u^2|\le\delta(a^2+b^2)\le2\delta b^2.
\]
A continuous scalar \(x_t\) with \(|x_t^2-x_0^2|\le s^2\) satisfies \(|x_t-x_0|\le(1+\sqrt2)s\). With unchanged sign the stronger \(s\) bound follows by squaring the difference. If the sign changes, a zero forces \(|x_0|\le s\), and then \(|x_t|\le\sqrt2s\). Since \(dF_t-dF_0=(\omega_t-\omega_0)\times dX\), summing the two column norms in the initial metric gives
\[
 \|dF_t-dF_0\|_{\mathrm{HS}(G_0)}^2
 =\frac{(z_t-z_0)^2+w_{\perp,t}^2}{a^2}
  +\frac{(z_t-z_0)^2+(w_{\parallel,t}-u)^2}{b^2}
 \le[4(1+\sqrt2)^2+2]\delta.
\]
This estimate has no condition number of the background immersion.

## A diameter estimate using the initial tube

For a closed embedded surface of reach at least \(r\) and extrinsic diameter \(D\), let \(A\) denote its area. Integrating the exact normal Jacobian on both sides to any \(r'<r\) gives volume \(2r'A+(2r'^3/3)\int K\,dA\). Both principal curvatures have magnitude at most \(1/r\), so the volume is at least \(4r'A/3\). The Euclidean diameter of the tube is at most \(D+2r'\). The isodiametric inequality and a limit give \(A\le\pi(D+2r)^3/(8r)\).

For a smooth surface its injectivity radius is at least \(\pi r\). The curvature upper bound gives the conjugate-radius estimate, and a shortest closed geodesic has length at least \(2\pi r\) by Fenchel's total-curvature inequality. Apply Klingenberg's global injectivity-radius alternative. Every intrinsic disk of radius \(2r\) now has area at least \(2\pi r^2(1-\cos 2)\) by radial Jacobi comparison. Along a minimizing geodesic of length \(L\), choose centers at distances \(0,4r,8r,\ldots,4r\lfloor L/(4r)\rfloor\). Their open disks of radius \(2r\) are disjoint. It follows that
\[
  \operatorname{diam}_{G_0} M\ \le\frac{(D+2r)^3}{4r^2(1-\cos 2)}.
\]
The bound passes to \(C^2\) embeddings by smooth \(C^2\) approximation. Here reach has the required lower semicontinuity: in the tangent-space two-point formula for reach, pairs separated in material have a uniform convergent quotient wherever its denominator is positive. A denominator tending to zero at separated points cannot lower the infimum. For coalescing points use a graph over the tangent space at the first point. Uniform second-order Taylor control gives normal deviation at most \((1/r+o(1))|X(q)-X(p)|^2/2\). Compactness and \(C^2\) convergence give this estimate uniformly along every coalescing sequence. Thus smooth approximants have reach at least \(r-o(1)\), and their intrinsic distances converge by uniform convergence of their first forms.

Finally \(r=D/10\) gives \(\operatorname{diam}_{G_0}M<30.50532D\). Integrate the differential bound along initial material paths and translate to agree at one chosen base point. For one ppm the resulting bound is \(0.217055D\) after outward rounding, hence in particular it is below \(0.21706D\).

## Application to a recent closed construction

Ghomi, Qiu, Raffaelli and Zhang construct uncountably many mutually incongruent smooth isometric embeddings of each positive genus using opposite infinitesimal variations supported in a negative-curvature band. Their metric identity concerns \(X+\eta Y\) and \(X-\eta Y\), and their introduction explicitly leaves continuous flexibility of those examples open. The estimate here excludes a thick one-ppm movie with the prescribed material amplitude obtained by keeping every increment infinitesimal for that same background. A genuine nonlinear deformation may leave this class. Hu's smooth sphere construction uses a nonlinear Darboux equation and does not satisfy this construction hypothesis. [Ghomi, Qiu, Raffaelli and Zhang, Theorem 1.1 and equation (1)](https://ghomi.math.gatech.edu/Papers/tori.pdf) · [Hu, Theorem A](https://hexagonmath.org/2611.00534v1).
