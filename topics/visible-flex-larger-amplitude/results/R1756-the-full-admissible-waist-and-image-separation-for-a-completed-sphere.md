# All admissible turning densities on the physical waist and image separation for a completed sphere

**Status: proved within the stated scope.** On each of the four nonrotational physical endpoint metrics of R1732 and R1736, the equatorial turning density provides an explicit convex set of admissible boundary data for the common-metric equations. A curve joining the two specified thick endpoints crosses a specified affine section at every value between $-1$ and $1$. Independently, any continuous exact realization of the entire endpoint path on this fixed metric must contain an image at strictly positive full-Euclidean Hausdorff distance from the initial image. The complete realizations between the two endpoints and their all-time reach remain open. The numerical part changes both true boundary data and the intervening annular field.

## 1. The full planar boundary coordinate

Use a selected physical metric $g$ of R1732. Fix the equatorial reflection, its plane, the material angular coordinate $q$ of period $2\pi$, and the positive turning orientation of the waist. Along this material circle the speed and the metric are

$$
 k=\tfrac32e,\qquad v(q)=\sqrt{1+k^2\sin^2(2q)},\qquad
 (g_{xx},g_{xq},g_{qq})=(L^2,0,v^2).
$$

For curves invariant under the half-turn taking material $q$ to $q+\pi$, every strictly convex planar realization with strictly positive curvature is given, up to a fixed-plane direct rigid motion, by a positive $\pi$-periodic density $\mu$ satisfying $\int_0^\pi\mu\,dq=\pi$. Explicitly choose a tangent angle $\theta$ with $\theta'=\mu$ and integrate $\gamma'=v(\cos\theta,\sin\theta)$. The velocity is antiperiodic, so the curve closes and has the specified half-turn symmetry. To see embeddedness and strict convexity, project on the outward normal at any chosen point. The derivative of this projection vanishes exactly there and at the point with opposite normal, changes sign at both, and the original point is the unique maximizer. This holds at every angle. Conversely the tangent of any realization in the stated class has exactly this positive angle derivative and a total turn of $2\pi$. Under half-turn symmetry its derivative is $\pi$-periodic.

Prescribe $F_x=Le_z$ on the waist with the matching material orientation. With the choice of shape normal from R1732 the angular coefficient is $n=v\mu$ and the mixed coefficient is zero. Indeed the angular normal part of $\gamma''$ has magnitude $v\mu$ and $(F_x)_q=0$. The connection there agrees with the prescribed metric's equatorial reflection and constant $g_{xx}$, as in the explicit R1732 waist development. The remaining normal coefficient is fixed by $ln=K L^2v^2$. The two principal curvatures in the angular and transverse directions are therefore

$$
 \kappa_q=\frac{\mu}{v},\qquad
 \kappa_x=\frac{K v}{\mu},\qquad
 K=-\frac{a}{L^2}(1-A^2),\quad
 A(q)=\frac{3e\cos(2q)}{v^2},\quad a=\tfrac12\alpha>0 .
$$

For any requested $C>0$ the exact waist curvature restriction is the pair of linear pointwise inequalities

$$
 \frac{|K|v}{C}\ \leq\ \mu\ \leq\ Cv .
$$

The mean condition is affine. These inequalities survive a convex interpolation between any two densities. In particular, finitely many real analytic angular profiles with strict inequalities can be joined with smooth, flat-ended convex time weights while preserving a positive uniform gap and the endpoint profiles. Such a finite interpolation has a common complex angular strip with uniform bounds, after narrowing it if necessary, and its nonzero $n$ is uniformly separated from zero there. The analytic noncharacteristic waist Gauss–Codazzi Cauchy construction of R1732 applies on a uniform positive width, with smooth time dependence. The coefficients remain periodic by uniqueness. Integration with the closed repeating initial frames also gives a periodic physical immersion that retains a strict curvature margin on a possibly smaller width. This argument supplies the boundary collar only.

The actual physical endpoints have $\mu_\pm=1\pm A$. Since $A\cos(2q)=3e\cos^2(2q)/v^2$ has a positive integral, the scalar

$$
 M(\mu)=\frac{\int_0^{2\pi}(\mu-1)\cos(2q)\,dq}
                  {\int_0^{2\pi}A\cos(2q)\,dq}
$$

equals $\pm1$ at those endpoints. Along every continuous oriented realization in the class it takes all intermediate values. Prescribing $M$ cuts the admissible convex set by one affine hyperplane. Among other freedoms, the first sine harmonic and every higher cosine and sine harmonic preserve $M$ and the mean. For a sampled trace the curvature inequalities still require an independent continuous-angle check.

## 2. A completed common-metric path has an image change

This assertion applies to any complete path of embeddings joining the R1736 endpoints, including realizations outside the planar boundary class of section 1. By R1744, the intrinsic invariants $K$ and $J=|dK|_g^2$ give local coordinates on a nonempty open subset of the specified metric sphere. Choose a relatively compact open subpatch inside one injectivity chart for $(K,J)$. Every intrinsic isometry sufficiently close to the identity in the uniform topology takes the subpatch inside the same chart. Since it preserves $K,J$, it fixes the subpatch pointwise. It then fixes the connected metric surface, by uniqueness of geodesics from fixed points with fixed differential. This uses a chart away from the poles. The polar metric has the regularity required for geodesic uniqueness in the physical pole chart, or one can continue on the connected smooth twice-punctured sphere and reach the two missing points by continuity.

The intrinsic isometry group is compact in the uniform topology. Equicontinuity of its elements and their inverses on the compact metric surface gives a convergent subsequence of maps and inverse maps, whose limits are mutually inverse distance isometries. Identity isolation and compactness now give a finite group. Equivalently one may use the standard compact isometry group theorem for a compact Riemannian manifold.

For a fixed initial embedding $F_+$, an isometric embedding with congruent image differs from $F_+$ by an ambient rigid motion and an intrinsic isometry of the material sphere. Modulo the full Euclidean group this is a finite list of material maps. The quotient uniform distance between two such classes is a metric because an optimizing sequence of rigid motions has bounded translations and a convergent orthogonal subsequence. A continuous family contained in the finite set of material classes is constant in the quotient. R1736 gives a positive material endpoint distance from the four true equatorial marks, including improper orthogonal comparisons. Thus some intermediate image is noncongruent to the initial one. Compactness of the two images and the same translation bound show its infimum Hausdorff distance over full Euclidean motions is strictly positive. The argument supplies no quantitative image gap and requires an actual global common metric.

## 3. Whole annulus with moving physical boundaries

The four original numerical inputs use physical mothers 2 and 3, each with two fixed collar widths and control resolutions. Three phases per input are the actual fractions $.10,.27,.50$ between the two marked endpoints. The former relaxed global solution initializes true angular harmonics on the waist and the height of a true polar Darboux boundary. The new solve varies six boundary controls, develops the Cauchy collar, fits the polar disk on its changed Dirichlet data, projects all represented terminal annular rows, and differentiates the physical Gram in the interior. The two-sided development uses the true $L$ of each mother as corrected in R1752. The budget's finite angular positivity filter is a numerical choice. Section 1 gives the separate continuum criterion.

At half time on fine physical mother 2 the largest of the three independently developed Gram components is $0.003977$ from the waist and $0.002530$ from the pole, rounded up. The fitted interface translation-adjusted position gap is $0.001284$ and the normal gap is $0.002776$, rounded up. The independent annular normalized Gauss error is still $0.6873$ and the unprojected full left shape seam is $0.007195$. The twelve full-budget phases all returned. None satisfies the joint physical metric target. The distinction matters here because all represented right seam rows can fit to high accuracy while the intermediate annular geometry still fails.

See the accompanying numerical note for all twelve phases, the exact source and the original archive identities.
