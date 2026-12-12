# Three fixed material marks give an exact displacement window for a fourth point

Take two smooth oriented metric spheres with three ordered material marks. Uniformize them, sending the three marks to \(0,1,\infty\) in the same order. The maps are uniquely determined. Interchanging \(1,\infty\) on both spheres gives an equivalent convention. The normalized physical area measure in each chart means the pushforward of physical area divided by the area of that sphere.

Write \(\kappa=(1+\varepsilon)/(1-\varepsilon)\). If the two physical metrics are within the relative quadratic-form error \(\varepsilon\) of the same material tensor under a registration preserving the marks, its induced map \(T\) in these charts fixes the three marks, its quasiconformal dilatation is at most \(\kappa\), and its physical area Jacobian is between \(\kappa^{-1}\) and \(\kappa\). These follow by dividing the two form bounds and taking the two singular values. The order of the marks includes their material correspondence. An orientation-reversing registration can be tested using the complex conjugate chart on one side.

## Single-point window and proof

If \(z\) is any fourth point and \(w=T(z)\), let \(\tau_z,\tau_w\) be marked periods in the upper half-plane of their two double covers branched at the four ordered points. Then
\[
  \inf_{A\in\Gamma(2)}d_{\mathbb H}(\tau_z,A\tau_w)
     \le \log\kappa,\qquad
  \Gamma(2)=\{A\in {\rm SL}(2,\mathbb Z):A=I\bmod 2\}.
\]
Here the upper half-plane metric is \(|d\tau|/\operatorname{Im}\tau\), of curvature \(-1\). This is also the precise fourth-point window if only the three marks and the dilatation are specified. Conditions on the physical area Jacobian and a simultaneous choice of one map for all points can shrink the feasible set.

To see this, lift the marked homeomorphism to the branched double covers. Off the four branch points they are conformal coverings, with the same dilatation upstairs. The four points lift to the four two-torsion points after a branch origin is fixed. A point is removable for a bounded-dilatation homeomorphism continuous there. The lifted torus map hence preserves the two labels specifying the homology basis modulo two. If a chosen pair of integral homology bases differs by \(A\), this gives \(A=I\bmod2\). Work in flat conformal coordinates on the two tori and let \(L\) be the affine-period linear action in the chosen bases. The average derivative of the lift is \(L\), as its difference from \(Lx\) is periodic. With Euclidean matrix operator norm, Jensen and the dilatation inequality give
\[
 \|L\|_{\rm op}^{2}
 \le \operatorname{avg}\|DT\|_{\rm op}^{2}
 \le \kappa\,\operatorname{avg}\det DT=\kappa\det L.
\]
For source lattice \((1,\tau)\) and target lattice \((1,\sigma)\), the real-linear map sending one basis to the other has Beltrami modulus \(|\tau-\sigma|/|\tau-\bar\sigma|\). Its singular ratio is therefore \(\exp d_{\mathbb H}(\tau,\sigma)\). Conversely the affine map with compatible lattice labels commutes with negation and descends to a sphere map fixing the ordered branch correspondence. This proves both claims.

## Eighteen scalar tests requiring the complete physical area

For each of the three nonzero parity classes \(p\in(\mathbb Z/2)^2\), put
\[
 E_p(z)=\min_{(j,k)=p\bmod2}\frac{|j+k\tau_z|^2}{\operatorname{Im}\tau_z}.
\]
The three numbers are single-valued for ordered branch points. Each is the least square of a period in this class on the area-one flat torus. Sending one period to the other by the area-normalized affine map gives
\[
 |\log E_p(w)-\log E_p(z)|\le \log\kappa .
\]
Any function \(h\) of \(\log E_p\) with real Lipschitz constant one and oscillation \(A\) thus satisfies the whole-area inequality
\[
  \left|\int h\,d\mu_1-\int h\,d\mu_0\right|
       \le \log\kappa+A\,\varepsilon.
\]
Indeed if \(J\in[l,u]=[\kappa^{-1},\kappa]\) is the physical area Jacobian, the pullback of the normalized area has density \(J/m\), with \(m\) its mean under \(\mu_0\). Its total variation distance from \(\mu_0\) is at most \((u-m)(m-l)/(m(u-l))\le(\sqrt u-\sqrt l)/(\sqrt u+\sqrt l)=\varepsilon\), by the chord bound for the convex function \(|J-m|\). The other term comes from evaluating \(h\) at \(T(z)\) and \(z\) with the same measure. Individual branch points have zero area. The same argument applies to every bounded Lipschitz function on the three-punctured sphere with its quotient hyperbolic metric.

For \(h(x)=\min(2,\max(0,x-u))\) the upper bound at one part per million is below \(4.000000000001\) parts per million. Testing \(u=-3,-2,-1,0,1,2\) gives eighteen quantities. For numerical evaluation one can use the Legendre periods \(\tau=iK(1-z)/K(z)\) with \(K(z)=R_F(0,1-z,1)\), continuing the basis modulo two across branch cuts. For real \(0<z<1\), integrating \(ds/\sqrt{s(s-1)(s-z)}\) around the two adjacent real intervals gives this ratio directly by \(s=z\sin^2\theta\) and \(s=1-(1-z)\sin^2\theta\), respectively. Continuation around either puncture preserves the ordered two-torsion points. Reduce the period basis to \(|b|\ge|a|\) and \(|\operatorname{Re}(b/a)|\le1/2\), tracking the two parity vectors. The three energies are \((|a|^2,|b|^2,\min(|a+b|^2,|a-b|^2))/\operatorname{Im}(\bar a b)\), in their tracked classes. For the third class, any odd coefficient of \(b\) with absolute value at least three makes the squared perpendicular component greater than \(\min(|a+b|^2,|a-b|^2)\). The first two classes follow by the same perpendicular component bound. For the square case \(z=1/2\) the sorted energies are \(1,1,2\), and for \(z=\exp(i\pi/3)\) all three equal \(2/\sqrt3\). The fourth-point window itself is exact. Values sampled from a finite mesh need a separate integration and conformal-coordinate error bound to yield a certificate for a physical sphere.

## Enclosures with directly supplied sphere charts

A verified conformal field is unnecessary for a finite test. Suppose explicit degree-one charts from the two physical spheres to round spheres, each mapping its marks to the prescribed three values, have certified dilatations \(K_0,K_1\). Then \(T\) written in these charts has dilatation at most \(K_0\kappa K_1\). In the whole-area bound one can therefore replace \(\log\kappa\) by \(\log K_0+\log\kappa+\log K_1\); the area change term \(A\varepsilon\) still uses only the physical metrics. Continuous piecewise-projective spherical charts suffice. When all their face Jacobians have one strict orientation, the edge incidences and vertex links must also give a homeomorphism. Alternatively an orientation-consistent branched covering of degree one is unbranched. The condition numbers must be evaluated against the physical differential throughout the faces.

One can also bound the variation of a test on a spherical integration cell without interval evaluation of an elliptic integral throughout that cell. Let its images lie within spherical angle \(b\) of a chart direction \(\xi\), and let \(a\) be the least of the three marked angles from \(\xi\). If \(b<a\), stereographic projection from \(-\xi\) sends \(\xi\) to the origin and the cell inside a disk of relative radius \(e=\tan(b/2)/\tan(a/2)<1\) compared with the nearest mark. An arbitrary point \(w\) in this disk is the image of zero under the map \(v\mapsto v+w(1-|v|/R)_+\), with \(R\) the distance of the nearest finite mark in these coordinates. This map fixes all marks and its dilatation is at most \(1/(1-e)\). Indeed its antiholomorphic derivative has modulus at most \(e/2\), its holomorphic derivative has modulus at least \(1-e/2\), and it agrees with the identity outside the disk. It is a homeomorphism since the perturbation is Lipschitz with constant at most \(e<1\). The log-energy test throughout the cell consequently differs from its center value by at most \(-\log(1-e)\); a cell touching a mark can instead use the whole clipped range. The stereographic coordinate used for this bound can differ from the fixed one used to compute the center's period. Conjugating the localized map by the coordinate change preserves its dilatation and its marked-point action.
## Freeing two anchors or all of them

The same test applies when some or all of the four material labels are free. For the two-anchor case take those ordered marks as the first two entries and draw two independent points from normalized physical area. For an entirely unmarked sphere draw all four points independently. In any oriented uniformizing chart send the first three to \(0,1,\infty\); let \(z\) be the resulting coordinate of the fourth, equivalently their ordered cross ratio. Distinctness holds with probability one. The cross ratio removes the initially chosen chart's entire Möbius freedom.

With \(q\) independently drawn entries and the remaining \(4-q\) fixed, write \(I_i\) for the mean of the same bounded test of \(z\) on sphere \(i\). If the fixed labels are respected by a common \(\varepsilon\)-metric registration, then
\[
  |I_1-I_0|\le {\rm Lip}(h)\log\kappa+
       {\rm osc}(h)\big[1-(1-\varepsilon)^q\big].
\]
Take any ordered tuple and its material image. The four-point dilatation bound applies after separately normalizing these two triples. For the integrated test, couple each physical area point under the first change of measure with its new law, with mismatch probability at most \(\varepsilon\) as proved above. Independent copies agree simultaneously with probability at least \((1-\varepsilon)^q\). This proves the inequality. Orientation reversal conjugates the cross ratio and preserves all three parity-period energies. For a clipped log-period of width two the upper bound at one ppm is below **5.999999 ppm** with only two fixed marks and below **9.999989 ppm** with no fixed marks. The genuinely thick two-step sphere has a signed displacement certificate using [only two weighted material points](R940-one-fixed-material-annulus-through-all-the-macro-marks-can-be-made-common-to-arbitrary-precision-at-every-physical-time.md#two-original-marks-suffice-for-both-rigid-signs).

There is also an exact completeness statement if all joint cross-ratio laws are retained. Draw an infinite i.i.d. sequence of physical area points. In a common normalization by its first three, record the ordered coordinates of points \(4,\ldots,n\). If two metric spheres have the same laws for all finite \(n\), their normalized area measures in uniformizing coordinates are Möbius-equivalent. Indeed the joint laws determine the distribution of the entire sequence. Conditional on its first three original points, the empirical measure of the recorded coordinates converges almost surely to the physical area measure in the chosen normalization. Thus the two random normalized measures have the same law. Each such measure lies in its original area measure's Möbius orbit. These orbits are closed relative to the nonatomic probability measures: a divergent sequence of projective matrices, after dividing by their operator norms and taking a subsequence, converges to rank one. Its sphere maps approach one constant off a single point, so their pushforwards of a nonatomic measure approach a Dirac mass. Consequently the common law gives an actual coincident normalized measure. Pulling back by the corresponding Möbius map equates the two normalized metric tensors, since their conformal factor is their area density in that chart. Equal total areas give an isometry. Joint tests of the order-\(n\) normalized list, Lipschitz in the maximum of its punctured-sphere hyperbolic distances, satisfy the same bound with \(q=n\). Selecting only eighteen scalar period functions or only order four gives necessary tests.

For a physical ambient conformal change with length factor \(\lambda_b(X)\), the conformal charts and cross ratios of material points are unchanged. Write \(\omega_b=\lambda_b^2/\int\lambda_b^2\,d\mu\). Then the changed test equals the old tuple integral reweighted by \(\prod_{j=1}^q\omega_b(X_j)\). Wherever the functions depend smoothly on \(b\) with a uniform positive denominator, its exact derivative is \(2\,{\rm Cov}_b(h,\sum_j\partial_b\log\lambda_b(X_j))\). This gives genuine physical directions for these tests, including on the unmarked sphere. A Monte Carlo or finite-element estimate of the area law still requires a posteriori bounds before it can exclude a one-ppm metric.
