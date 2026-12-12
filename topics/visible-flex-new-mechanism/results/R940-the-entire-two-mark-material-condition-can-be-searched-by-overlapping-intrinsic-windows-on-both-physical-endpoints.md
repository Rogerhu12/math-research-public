# A single surviving chord and an exhaustive search over both physical endpoints

The two-step thick sphere admits a strict material-displacement witness with just two equal-weight points, but their original distance windows are disjoint. [Actual directed coordinates and lengths](R940-one-fixed-material-annulus-through-all-the-macro-marks-can-be-made-common-to-arbitrary-precision-at-every-physical-time.md#two-original-marks-suffice-for-both-rigid-signs). A replacement can use **any two labelled points in each endpoint**, with no restriction on which other points the eventual material map matches.

On each closed physical endpoint form a finite list of pairs \((i,j)\). Store a Euclidean chord \(c\) and lower and upper intrinsic distances \(L,U\). For example, the world chord and its two endpoint tangent cones give lower bounds; a chain of actual world points with successive chords below twice a verified reach gives an upper bound by summing \(2r\arcsin(c_e/(2r))\). On a tentative changed surface such chain bounds can instead be conditional on the reach demanded of that surface.

Set \(k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}\). For two endpoint pairs to be compatible with the common tensor, it is necessary that \(L_1\le k U_0\) and \(L_0\le k U_1\). Their two-sign material witness has size \(|c_0-c_1|/2\). Sort the initial pair list by \(U_0\) in increasing order. While advancing through it insert terminal pairs in increasing order of \(L_1\), whenever \(L_1\le kU_0\). Maintain the minimum and maximum terminal chord over every suffix of the terminal \(U_1\) coordinates. Querying \(U_1\ge L_0/k\) now gives exactly the two required chord extrema for this initial pair. Including both signs of \(c_0-c_1\) and scanning the whole initial list gives the maximum possible two-point witness among **all** window-compatible candidates in the two finite lists. An indexed prefix tree on the decreasing \(U_1\) ranks takes \(O(m\log m)\) time for lists of at most \(m\) pairs. This exhausts pair correspondences up to the supplied intrinsic bounds; it does not assume the matrix of shortest graph paths equals the true distance.

For a continuous upper test, suppose every surface point has an assigned sampled point within proven intrinsic distance \(e_i\) on endpoint \(i\). Every true pair distance and every world chord differs from the corresponding sampled quantity by at most \(2e_i\). Expand the sampled intrinsic intervals by \(2e_i\) on each side and add \(e_0+e_1\) to the maximum computed witness. The result bounds every continuous two-label witness compatible with those endpoint images. A verified Euclidean covering radius \(h_i<2r_i\) suffices, using \(e_i=2r_i\arcsin(h_i/(2r_i))\). Sampled extrema without this covering and directed geometry are finite design data.

## A genuine conformal world change

The special conformal maps
\[
 \Psi_b(X)=\frac{X+b|X|^2}{D_b(X)},\qquad
 D_b(X)=1+2b\cdot X+|b|^2|X|^2
\]
give the identity at \(b=0\). Away from their pole they have length factor \(1/D_b(X)\), and the two-point chord factor is \((D_b(X)D_b(Y))^{-1/2}\). For an additional scale \(s>0\) put \(\lambda=s/D_b\). The physical area and the two principal curvatures change by
\[
 dA'=\lambda^2 dA,\qquad
 k'_i=\bigl(k_i-N\cdot\nabla\log D_b\bigr)/\lambda
\]
with the outer positive-sphere convention \(S=dN\). The shape-operator formula follows from the connection of the ambient metric \(\lambda^2g_{\rm Eucl}\). The choice \(s=(A_*/\int D_b^{-2}dA)^{1/2}\) restores the target physical area. An endpoint total mean-curvature condition then imposes one further scalar equation on \(b\). Numerical roots of this equation require integral error control. Chord changes are actual changes of the physical images.

If a parent sphere has two tangent balls of radius \(R\) at \(X\) with centers \(C=X\pm RN\), and its pole lies outside their closures, \(\Psi_b\) followed by scale \(s\) maps them to two balls of radii
\[
      sR/(D_b(C)-|b|^2 R^2).
\]
Completing the square in the sphere equation gives this formula; the denominator is positive by the pole condition. Their images remain tangent on opposite sides of the mapped surface. A uniform positive lower bound of these radii therefore gives a two-sided rolling-ball bound for the new physical sphere. A larger desired tube still needs its own verification. [Physical pair sweep, mean curvature and changed spheres](../scripts/r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally.py).


## Exhaustive finite return on the actual two endpoints

The independent material grids contain 2,565 points per endpoint and \(3,288,330\) pairs each. The sweep checks the exact finite combinatorics of approximately \(1.08\times10^{13}\) correspondences. The shortcut weights and tangent corrections in this run are floating-point diagnostic values conditional on radius .70537. On a smaller subsample the two extrema agreed with explicit enumeration. At the two angular chart poles we independently differentiated the same Cartesian position at steps .00006 and .00003, with maximum difference below \(6.1\,10^{-8}\) on the two endpoint surfaces. No pole rows were dropped.

With zero allowance the greatest half-chord contraction is 2.02790088 (initial indices 1867/2410, terminal 592/2198 on the saved fine array). The corresponding chords are 6.80634486 and 2.75054310. The initial intrinsic window is [7.04764838,7.45933660] and the terminal one [3.24428097,7.04997693]: only .00233 of overlap remains even in this finite test. The greatest half-chord expansion is 1.78158190. The required physical value is 2.12992937. For allowances .04, .10, .18 and .27 on both sides, the contraction extrema are 2.05455557, 2.09296203, 2.13987397 and 2.18233627. These values do not include a certified continuous covering radius.

We also physically changed the terminal sphere at 24 nonzero parameters, preserving finite quadrature area by a positive scale and solving the total-mean-curvature equation on each selected ray. The best coarse raw contraction is 2.12407369 at \(b=(-.00718669,-.02972939,-.03758605)\), scale 1.04103020. This misses the threshold and its independently sampled scaled focal peak is 1.17135175. The full geometric score selects \(b=0\); the unchanged fine audit was therefore repeated identically. A small angular sample of altered endpoints has not been promoted to a no-go theorem. The next change must enlarge a registered chord difference while keeping the two distance windows compatible after new shortest paths are admitted. The scalar output selects no new whole-tube witness.

Reproducible numerical data: native run 48934954180, artifact 16600230875, ZIP SHA-256 57aa7c8f56296d8341146d995cd07b5127b5174a3421f91650c5b71ae781c942, member `exhaustive-newly-matched-physical-sphere-chords.npz`. The [actual controls](../computations/20261212-exhaustive-physical-chord-windows-on-the-complete-two-step-sphere-and-its-conformal-changes.json) and [complete solver](../scripts/r940_match_all_endpoint_pairs_by_their_intrinsic_intervals_and_move_the_endpoint_conformally.py) reproduce the selected surfaces and both mesh audits.
