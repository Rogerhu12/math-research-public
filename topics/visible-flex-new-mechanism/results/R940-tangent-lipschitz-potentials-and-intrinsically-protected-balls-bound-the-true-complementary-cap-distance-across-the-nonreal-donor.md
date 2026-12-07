# Tangent Lipschitz potentials on the complementary cap

Consider the fixed $C^4$ closed initial surface containing the genuine hard disk $P\le3999/1000$. Its certified reach is at least $0.814$. For the two material rim angles $496\cdot2\pi/1024$ and $0$, the distance **within the closed complementary cap**, allowing paths on its boundary, satisfies
$$
 d_{\rm cap}\ge\frac{53765753337447}{8198697779200}>6.55784.
$$
The directed terminal world-chord upper bound for the same materials is $5.15777923583984375$. Thus every complete traversal of the free cap between this particular pair is long enough. The lower bound concerns the complementary cap. On the complete initial surface, paths may enter the native hard disk.

## Surface and normal enclosures

Reuse the registered complete cover of 17,306 cubes of side $1/8$ and its six Freudenthal tetrahedra per cube. At each cube center $z$ the native-continuum and free-site primal and dual witnesses enclose the initial unregularized function $R_i F$ and its gradient. The latter has Lipschitz constant one. On each of the six individual tetrahedra the linear term attains its extremes at the four corners. The quadratic Taylor remainder and the directed error of the linear term enter separately. The bounds include the $4\cdot10^{-23}$ distance from the fixed regularization to the raw zero level. A strict sign removes the entire tetrahedron. There are 69,197 remaining candidates on the full closed surface.

For each candidate use an integer vector $A$, positive error radius $e$ and lattice size $Q=6553600$. The raw gradient at the reference point is enclosed by the preceding primal-dual gradient bound. Propagating to the entire tetrahedron costs its world circumradius about the chosen cube center. Rounding the nominal vector, allowing the position displacement and including the smoothing normal error $2\cdot10^{-11}$ gives the angle bound $\sin\theta\le e/|A|$ between the smooth surface normal and $A$. If $e\ge |A|$, the full Euclidean gradient is used.

Let $d$ be the triple of consecutive integer potential differences in the tetrahedron. Its coordinates and the entries of $A$ are written in the same permutation of the world axes. When $e<|A|$, put
$$
 L=\max\!\left(0,\frac{|d\cdot A|\lfloor\sqrt{|A|^2-e^2}\rfloor-
                   e\lceil|d\times A|\rceil}{|A|^2}\right).
$$
The absolute normal component of $d$ at every actual surface point in the tetrahedron is at least $L$. Therefore $\sqrt{|d|^2-\lfloor L\rfloor^2}$ is an upper bound on the norm of its tangential component. The ceiling of the largest such bound rescales the integer nodal values into a one-Lipschitz potential along the actual surface. The position uncertainty at a material evaluation may have a normal component. Its endpoint allowance consequently uses the largest **full spatial** gradient on the enclosing volume. Fractions in the final distance difference are exact; floating-point optimization only chooses the nodal integers.

## Removing tetrahedra wholly inside the protected disk

A path from an interior hard point $p$ to the complementary cap must first meet the rim $\Gamma$. The rotational disk metric gives its minimum required intrinsic travel before that first meeting as $\ell(p)=s(3.999)-s(P(p))$. Each registered radial interval has the same meridian length at every angle. On each interval the largest available directed world-chord lower bound is thus a lower bound for that meridian length. Summing these bounds up to $P=4$ and subtracting $0.001$ gives a genuine lower bound $L_p\le\ell(p)$.

Put $r=\lfloor0.814Q\rfloor/Q$. Every surface point within the open Euclidean ball of radius
$$
  2r\sin\!\left(\min\{1.5,L_p/(2r)\}\right)
$$
around $p$ lies in the protected disk, by the short-chord intrinsic estimate from reach. A cube is discarded from the complementary-cap calculation only if its farthest corner, with the hard-center position error included, lies strictly inside such a ball. This leaves 56,447 candidate tetrahedra on which the complementary-cap tangential gradient must be controlled. The integer potential on their parent volume remains continuous across every shared face.

For the first mixed radial pair, $(3.75,504)$ and $(3.999,1016)$ in the same angular-index convention, use the **whole-surface** set of 69,197 tetrahedra. The new bound is $d_0\ge40399164865797/8204641894400>4.92394$, improving the earlier $4.87995942$. The terminal chord enclosure for this pair still overlaps the certified interval for the initial distance.

Run 47776912346, job 146486253858, retains both integer potentials, the exact per-tetrahedron content/normal data, and the protected-cube indicators. Artifact 16040298596 has 779,744 bytes and SHA-256 3191f8957c7ede4af86c597dbc04bb2b3a8330d83e7cfdd167fcc3a529d99a94. The C++ source blob is 635f1ce7088df1d1d6b10baffc2d557b9b904beb, the Python source blob is b866fbce49a77dc18fbfaeb792c6eba5c50e8b21, and the parameter blob is 9963448f4fc22307c08fa59d98beb762a29337b4.

[Whole-volume intrinsic calibration](R940-integer-lipschitz-potentials-on-an-enclosing-volume-give-intrinsic-distance-lower-bounds-for-the-complete-smoothed-nonreal-cap.md) · [Reduction of all hard material tests to the free cap and its rim](R940-the-full-hard-disk-length-test-reduces-exactly-to-its-rim-and-an-Enneper-circle-has-a-uniform-free-near-angle-window.md)
