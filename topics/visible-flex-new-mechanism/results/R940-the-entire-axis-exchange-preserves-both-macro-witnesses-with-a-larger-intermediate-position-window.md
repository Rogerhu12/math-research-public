# A whole-clock axis exchange preserves both displacement witnesses

**Proved for the eleven-patch input.** Write $C_t$ for the [complete eleven-patch quartic sphere](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes). Let $Y_t$ be a spatially $C^2$-continuous family of $C^2$ immersions of the same sphere. Assume the three coordinate reflections act as on the reference family. In particular the two opposite short-axis material labels are mapped to opposite points on that axis at every time. Assume the time-reversing axis exchange holds at the two endpoints, so that the terminal half-chord of these labels equals the initial *long*-axis half-chord. The following bounds suffice:
$$
\begin{split}
 \sup_{p,t}\operatorname{dist}(Y_t(p),C_t(M))&\le .00162,\\
 \sup_p|Y_0(p)-C_0(p)|&\le .000075,\\
 |\kappa_i(Y_t)|&\le 1/.29866\quad(i=1,2).
\end{split}
$$
Then $D_0<2.986596$, every $Y_t$ embeds with reach at least $.29866>.1D_0$, and at a single time $\delta_{\rm mat}>.300119D_0$ and $\delta_{\rm E}>0$. The first bound concerns only world positions relative to the *image* of the reference. There is no extra position assumption on intermediate time levels or on the start of the last polynomial link. The common first form remains to be controlled.

The eleven-patch bound puts $C_t$ within $.00014$ of the original 106 ppm physical base. The triangle inequality gives a one-sided distance at most $.00176$ to that base. Apply the [monotone-field tube theorem at window $.001764$](./R940-a-short-chord-growth-bound-and-a-425-millionths-position-window-through-the-whole-motion.md#a-larger-cone-from-a-monotone-vertical-field) to the whole family. The [direct diameter of the original eleven-patch first frame](./R940-tight-initial-diameter-and-a-wider-tube-test-for-the-complete-quartic-motion.md) is less than $2.986446$, giving the stated perturbed diameter by the initial position bound.

Let $A,B$ be the long and short initial half-chords of $Y$. From the [true initial half-chords](./R940-an-all-time-interval-bound-for-the-two-grid-quartic-position-field.md#simultaneous-displacement) and the initial position bound,
$$
 A-B>.89648629622149-2(.000075).
$$
By continuity and the endpoint exchange, the short-axis material pair attains every half-length in $[A-5\,10^{-7},A]$ during the full motion. For any such time the triangle inequality on the two opposite labels gives $\delta_{\rm mat}\ge A-5\,10^{-7}-B>.300119D_0$ after arbitrary Euclidean registration.

All the images are invariant under inversion about the origin. Its center is unique for a nonempty compact set, since two centers would produce a nonzero translation preserving the set. At any nonzero point of the short axis, the two reflections fixing the axis also preserve the bounded side of the embedded sphere. The outward normal is fixed by both, so the point is critical for squared radius restricted to the surface. Select a half-length in the interior of the indicated interval whose square is a regular value of squared radius on the $C^2$ initial sphere. Sard's theorem supplies this value. A rigid congruence fixes the inversion center and would preserve the critical values of squared radius, which rules out congruence at the selected time. The rigid-registration Hausdorff distance is positive by compactness of orthogonal transformations and boundedness of translations along any minimizing sequence.

The same proof allows changes of material coordinates that fix the opposite axial labels and preserve the stated endpoint exchange. In applications the focal bound is a bound on the true second derivatives on the entire surface and time interval.
