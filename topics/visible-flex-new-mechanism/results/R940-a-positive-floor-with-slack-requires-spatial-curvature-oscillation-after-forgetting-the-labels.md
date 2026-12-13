# A positive error floor with slack requires curvature oscillation after forgetting the labels

**Proved.** Use the [fixed polynomial middle sphere and inequalities (1)](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md). For this theorem remove the three imposed coordinate mirrors from the optimization class. Retain the prescribed middle embedding $H$, metric $g=H^*e$, time interval, rational observation time, both displacement tests, diameter and reach bounds, and the reversed-time axis exchange. This is an auxiliary search class for the original question, which does not require the mirrors. The original polynomial seed is still admissible. Translation can be fixed, for example by keeping the $g$-area average of each pose equal to the midpoint average, which is zero. This centering preserves the tests and exchange.

Let $e_*$ be the infimum over all finite polynomial degrees in this class. Suppose a sequence with errors approaching $e_*$ retains uniform strict geometric margins and has the following property, purely about the **unmarked images**. At any time let $N$ be the outward surface normal extended constantly on the normal fibers. Assume
$$
 \sup_{Y}\ \sup_{\substack{z,z'\in Y(M)\\|z-z'|\le r}}
                        |DN(z)-DN(z')|\ \longrightarrow 0
                         \quad(r\downarrow0),                            \tag{1}
$$
where the first supremum uses all poses of all movies of the sequence. Then $e_*=0$. There is no assumption on oscillation of the material derivatives, on the frames or on the time modulus. In particular a positive infimum with the strict margins forces pairs of arbitrarily close spatial points with shape matrices separated by a fixed amount. Even if the material jets rotate or mix on every shrinking scale, that alone cannot explain a positive floor.

This is a conditional descent theorem. It does not give the margins or (1) at a minimizing sequence for the seed. Nor do arbitrarily small errors with fixed data assert $C^2$ convergence to an exact motion.

## Preparing the movie and localizing the two signs

Assume $e_*>0$, so $l=\sqrt{1-e_*}<u=\sqrt{1+e_*}$. Take $h\downarrow0$ and input movies late enough that the excess of maximum squared-speed error above $e_*$ is $o(h^2)$. Work on the first half. Fix the Hessian allowance of the [positive-wave lemma](./R940-positive-waves-even-at-double-compression-with-arbitrarily-small-Hessian-cost.md) sufficiently small for the uniform reach margin. Indeed a spatial change of derivative size $v<1$ and Hessian bound $d$ preserves a tube of radius at least
$$
                  (1-v)^2/\big((1+v)/R+d\big)
$$
from an input tube $R$, by the pulled-back normal ball inequality in the fixed-middle proof. Fix the color count and partition constants of a cubic grid with two time colors as described below. Take $c$, the directional and shape tolerance, and $L$ of the positive-wave lemma with these choices.

First perform the [uniform material heat step](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md) for artificial time $\gamma h^2$ at poses of error at least $3e_*/4$, zero up to $e_*/2$, interpolating between. Choose the fixed $\gamma>0$ small enough that the error cost $C\gamma h^2$ is at most $ch^2/20$. This changes no image. In the heated maps call a spatial unit tangent an upper or lower test if it is the normalized image of a unit material vector for which, respectively,
$$
        |dY(v)|^2-1\ \ge e_*-h,\qquad
        1-|dY(v)|^2\ \ge e_*-h .
$$
Any time having such tests used the full artificial time for small $h$.

We claim that for any fixed $A_0<\infty$, on a spatial ball of radius $A_0h$ at one time having **both** signs, all the tests of each sign in that ball are uniformly close to one line for that sign, with the two lines orthogonal, as $h\to0$. More precisely the least common angular tolerance tends to zero. This is independent of the motion being examined along the chosen sequence.

To prove it, pass to a contrary subsequence, center at one tested point, and rescale the material coordinates by $\sqrt\gamma h$ in orthonormal normal coordinates. All other feet for the ball are in one bounded rescaled disk: small spatial chords admit surface paths of length at most twice the chord, by projecting the segment onto the surface inside the uniform tube. The lower speed bound gives the required material estimate. As in the [parallel-line blow-up](./R940-every-chosen-scale-has-saturated-parallel-line-profiles-in-the-position-limit-set.md), rescale the material flow about that material point through the full artificial time to obtain a planar smooth heat solution on $\mathbb R^2\times(0,1]$. In this argument one only needs the compactness at positive time in that proof, with no selection of uniform position limits. The reference image for the spatial scaling is unchanged by heat, and the position of the center moves $O(\sqrt\gamma h)$. The gradient convergence is uniform on each bounded rescaled disk at final time. Both signs attain their extremal speeds in the limiting map, possibly at different points.

By [planar saturation](./R940-saturation-of-the-planar-diffeomorphism-heat-flow-forces-an-entire-product.md) one material direction and its spatial image are fixed across the whole plane for the first sign. At a point carrying the other sign it must therefore have the perpendicular directions. A second application of the same theorem at that point makes the whole limiting matrix constant, with singular values $l,u$. In particular every upper and lower direction converges into the two indicated lines. This contradicts the contrary choice, proving the claim. The large ratio $A_0/\sqrt\gamma$ is fixed before passage to the limit.

## One simultaneous spatial change

On the ball containing the images use the products of three grids of smooth cutoffs at spacing $Lh$, taking in each direction integer translates of a bump supported in $(-1,1)$ and positive on $[-.6,.6]$, normalized by the square root of the sum of the translated squares. Keep a finite buffer around the ball. Color by the three residues modulo three. There are 27 colors with disjoint closed supports within a color. The derivative constants at spacing $Lh$ are fixed. For any single cell the tests at a given time in its closed support give an assignment of the positive-wave lemma. With both signs use the preceding claim and (1), choosing a slightly smaller tolerance to begin with. In the absence of one sign use a pure or inactive assignment. If no surface point is present no shape data are needed.

These assignments with their fixed directions and shape data remain valid over a small open time interval. Indeed absence of a sign in a fixed closed cell persists by compactness and the closed inequalities defining the tests. The planes, shapes and directions required to be in open tolerances have the same persistence on the surface incidences of that cell, by continuity in spatial $C^2$. If necessary the orthogonal pair in the mixed case is chosen in the tangent plane at a tested point, with only a vanishing change of tolerance. Intersect these time neighborhoods for the finite grid at that time. Subdivide the time interval sufficiently finely that each closed vertex star lies in some such neighborhood. Use the same assigned data on the star. Multiply the spatial cutoffs by nonnegative continuous time cutoffs supported on the vertex stars with sum of squares one, for example the cosine and sine of the linear angle from $0$ to $\pi/2$ on each interval. Color these also by vertex parity. At the endpoints where a weight is zero its spatial support is empty, so this gives the fixed count 54. No time derivative enters any estimate.

Apply the wave lemma to this single partition. In a neighborhood of the middle there are no tests, and one can take every assignment there inactive by a finer subdivision. Now follow the wave change by the homothety of factor $1-ch^2$ on all poses with tests. Use a continuous taper to factor one on a neighborhood of the middle, for instance using the original error with the same thresholds as the heat step. For a tested direction the squared speed relative to its value just after heat is multiplied by a factor bounded above on upper tests and below on lower tests respectively by
$$
 (1-ch^2)^2(1+ch^2),\qquad (1-ch^2)^2(1+3ch^2).
$$
The first is at most $1-.9ch^2$ and the second at least $1+.9ch^2$ for small $h$. All squared speeds before the wave are between $.999$ and $1.001$. The costs $o(h^2)+ch^2/20$ are thus more than paid on the tested signs. Untested signs have a gap at least $h$ before the wave and change by only $O(h^2)$, by the bounded normalized tangential formula in the wave proof and the taper. Consequently the whole movie error is strictly below $e_*$, by at least $ch^2/2$ for small $h$.

The heat and spatial changes move the labels by $O(h)$ in total. The strict marked, image and diameter inequalities survive, and the Hessian allowance gives the tube margin including after homothety. The result is continuous in spatial $C^2$. Restore the centering and the second half by exchange. Approximate uniformly in spatial $C^2$ by a finite polynomial movie, keeping the exact middle, centering and exchange as in the fixed-middle proof. At this stage $h$ is fixed and the error gap and all geometric margins are strict. This contradicts the definition of $e_*$. No symmetry of the spatial waves was assumed.
