# Two physical rim points fix a moving material shift on the genuine ribbon

The complete-annulus harmonic chart, the moduli and the scalar density comparison are already given in [R886](../../visible-flex-larger-amplitude/results/R886-two-rim-harmonic-registration-and-one-whole-connector-curvature-potential.md), [R894](R894-capacity-on-the-entire-physical-cap-and-a-free-double-marked-material.md), and the pinned-annulus theorem. R886 uses full boundary flux profiles to fix the material on both open collars before solving its interior scalar equation. The addition here is the number of independent rim constraints **after** that interior scalar has been matched for two moving surfaces, and the exact continuation of a nonzero shift through both sides of the prescribed ribbon.

Let \(M_0,M_t\) be oriented embedded tori with the same positive-width labelled Frenet ribbon \(P(s,u)\), \(s\in\mathbb R/L\mathbb Z\), of intrinsic metric \((1+u^2)ds^2+du^2\). Assume the core circle is nonseparating on each torus, so cutting along \(u=0\) gives one connected annulus. The inclusion of a positive-width ribbon alone does not supply this topological hypothesis. Order the two resulting copies of the rim and fix the angular sign by increasing \(s\). Assume the annulus charts and maps used below are \(C^2\) up to the boundary; smooth data suffice. Use the following normalization on each cut annulus:
\[
 H_j|_{\partial_-}=0,\quad H_j|_{\partial_+}=1,\quad
 C_j=\int|dH_j|^2dA,\quad c_j=C_j/L,\quad
 dp_j=\pm c_j^{-1}*dH_j,\quad W_j=(p_j,H_j/c_j).
\]
Here \(p_j\) is circle-valued of period \(L\) since the period of the signed conjugate differential before scaling has absolute value \(C_j\). The cylinder has height \(T_j=1/c_j\). In these Euclidean coordinates let
\[
    \Lambda_j(W_j(x))=\frac{c_j^2}{|dH_j(x)|^2},\qquad
    g_j=\Lambda_j(p,z)(dp^2+dz^2).
\]
The definition uses the metric multiplier itself, rather than its square root. An arbitrary additive origin for each \(p_j\) can be absorbed by an angular phase.

Fix a physical arclength shift \(\ell\). An end- and orientation-preserving isometry \(M_0\to M_t\) which agrees with \(P(s,u)\mapsto P(s+\ell,u)\) on the ribbon exists if and only if:

- \(C_t=C_0\), so \(T_t=T_0\).
- There is a single \(\theta\in\mathbb R/L\mathbb Z\) with \(\Lambda_t(p+\theta,z)=\Lambda_0(p,z)\) throughout the cut cylinder, including its boundary by continuity.
- On each of the two rim copies, the one physical base point \(P_0(0,0^\pm)\) maps to \(P_t(\ell,0^\pm)\) in these angular coordinates, i.e.
\[
  p_t(P_t(\ell,0^\pm))=p_0(P_0(0,0^\pm))+\theta \pmod L .
\]

For necessity use uniqueness of harmonic measure under the restricted annular isometry and the preservation of the signed Hodge star. Capacity agrees and the two conjugate circle coordinates differ by one additive constant. For sufficiency the middle condition makes
\[
              A=W_t^{-1}\circ[(p,z)\mapsto(p+\theta,z)]\circ W_0
\]
an isometry of the *entire* cut annuli. Its restrictions to the two rims are orientation-preserving isometries of the genuine arclength circle. Each is therefore \(s\mapsto s+b_\pm\) for a constant, even when both harmonic angular parameterizations on the rim are highly nonuniform. The two base-point equalities give \(b_+=b_-=\ell\). Only after the full scalar equation is imposed does this two-point reduction apply. Since the \(u\)-coordinate lines are unit inward normal geodesics from the appropriate rim (both \(\Gamma^i_{uu}=0\)), the isometry agrees with the genuine physical shift throughout each side of the ribbon. Geodesic uniqueness here may also be seen directly in the smooth specified ribbon metric. Continuing the two germs across the cut now gives the prescribed closed map with matching derivatives. The usual parameter-dependent elliptic regularity or assumed continuous chart dependence gives a continuous family in the corresponding topology when the inputs, angular origins and \(\ell,\theta\) vary continuously. A family of distinct embedded images, and the required global reach, must still be verified for the input tori.

## What a finite scalar error gives

For actual unequal capacities, the canonical all-annulus comparison in these coordinates is \(D_\theta(p,z)=(p+\theta,\alpha z)\), \(\alpha=T_t/T_0=c_0/c_t\). Its true relative Gram eigenvalues are \(R\) and \(R\alpha^2\), \(R=\Lambda_t(D_\theta(p,z))/\Lambda_0(p,z)\), as in R886. If both one-point conditions hold and \(|\log R|\le b\) on both rims, the increasing rim map written in physical arclength \(s\mapsto r_\pm(s)\) satisfies
\[
 e^{-b/2}\le r_\pm'(s)\le e^{b/2},\qquad
 \sup_s|r_\pm(s)-(s+\ell)|\le (L/2)(e^{b/2}-1)
\]
on the lift anchored at \(s=0\). The horizontal Gram coefficient gives the first claim and the shorter circle arc gives the second. A small error and two matched points need not give an exactly glued canonical map.

For a closed approximate map one can use the actual collar correction of R894 or the true-collar repair theorem, with a separate chart \(W_t\) on the target. In particular, on each true rim form the angular discrepancies \(d_\pm(p)\) between the lift of \(W_t\circ P_t(s+\ell,u)\circ P_0^{-1}\circ W_0^{-1}\) and \(D_\theta\); this notation means to use the actual source and target parametrizations of the ribbon. These are periodic functions. Interpolate them linearly with smooth weights in \(z\), constant near both ends, to form \(A_b=(p+\theta+d(p,z),\alpha z)\). On the actual positive-width end collars choose a cutoff from \(A_b\) to the complete genuine chart of the physical shift there. Since the two maps now agree pointwise on the respective rim, cutoff derivatives are multiplied by a difference vanishing there, as in R894. Call the resulting map \(A\). If it has positive Jacobian, maps the interior into the interior and has the prescribed degree-one restrictions to the rims, it is a proper degree-one local diffeomorphism and hence a diffeomorphism. Its physical registration agrees with the specified shift on open collars and therefore glues. To preserve any material witness at nonzero \(u\), the collars on which the physical shift is exact must reach those labels, or the witness must be adjusted with a proved allowance.

For a check using only near-matching density and its modulus, suppose the above \(|\log R|\le b\) holds throughout the uncorrected cylinder, with both one-point matches. Write \(\lambda_{\min}=\min_{\rm target\ rims}\Lambda_t>0\) and \(d_0=L(e^{b/2}-1)/(2\sqrt{\lambda_{\min}})\). Because \(dp_t/ds=1/\sqrt{\Lambda_t}\) on a rim, the two angular discrepancy lifts satisfy \(\|d_\pm\|_\infty\le d_0\). Let \(\omega\) be a uniform modulus of continuity of \(\log\Lambda_t\) in the target's flat cylinder distance. The true shift map in the conformal end charts sends a straight boundary to a straight boundary and is conformal there. Its boundary derivative is \(a(p)I\), \(a(p)>0\), with \(a^2=\Lambda_0/\Lambda_t(A_{\rm true})\). The signs follow from the common angular orientation and the preservation of the interior sides. The displacement from \(D_\theta\) is at most \(d_0\) on that rim, so \(|a-1|\le v=e^{(b+\omega(d_0))/2}-1\). In particular \(|d_\pm'|\le v\).

Choose the interpolation between rims in \(A_b\) flat at the ends with derivative bounded by \(2/T_0\). Then \(\|DA_b-I\|\le v+|\alpha-1|+4d_0/T_0\). On either rim \(A_{\rm true}=A_b\) and \(D(A_{\rm true}-A_b)=\mathrm{diag}(0,a-\alpha)\). For any \(\eta>0\), continuity on the compact rims permits a positive collar where the latter derivative norm is bounded by \(v+|\alpha-1|+\eta\), and the value difference is at most this number times the distance to the rim. With a cutoff derivative bounded by four divided by the collar width, the spliced \(A\) satisfies
\[
 \|DA-I\|\le v+|\alpha-1|+4d_0/T_0+5(v+|\alpha-1|+\eta).
\]
By reducing the collar width one can also ensure \(\|A-D_\theta\|_\infty\le d_0+\eta\). Its height stays inside the actual target cylinder, since it is a convex interpolation of the two valid heights. If the displayed derivative upper is less than one, positivity and the degree-one boundary data supply a diffeomorphism as above. Its corrected log-density discrepancy is bounded by \(b+\omega(d_0+\eta)\). The allowed choice supplies some positive width of exact physical shift. A separately specified larger witness width requires verifying the correction there directly.

In the same flat coordinates the exact relative Gram matrix on the whole annulus is
\[
       \frac{\Lambda_t(A(p,z))}{\Lambda_0(p,z)}\, DA(p,z)^TDA(p,z).
\]
For example, if \(|\log(\Lambda_t(A)/\Lambda_0)|\le b'\) and \(\|DA-I\|\le e<1\) on the regions used for this bound, a uniform defect upper is \(e^{b'}(1+e)^2-1\). Indeed the eigenvalues lie between \(e^{-b'}(1-e)^2\) and \(e^{b'}(1+e)^2\); on genuine shift collars the actual defect is zero. Both \(b'\) and \(e\) pertain to the corrected map, and the unchanged middle can use its two exact eigenvalues instead. The marked base metric may have a large longitudinal density variation. The moving-shape equation matches its entire translated density, so it does not assume that the initial surface itself has a longitudinal Killing field.
