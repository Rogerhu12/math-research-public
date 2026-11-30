# The transverse curvature equation on the full broad shoulder and a finite whole-image correction

Keep the radius-.90 material, both fixed disks, and the actual seam markings from the broad-shoulder search. Let its prescribed material metric be $m(y)^2\,dy^2+D(y)^2\,dp^2$. The new conditions operate on the entire proposed embedded annulus and on both reflected bodies. No choice of D or m is made during the solve.

## One additional equation for the closed latitudes

Write V=X_y, P=X_p, A=X_pp, l=|P|, T=P/l and k=(I−TT^t)A/l², the signed vector curvature. The formula is regular for all l>0, including points with k=0. Write F=V·P and C=V·k+D_y/D. Differentiating the actual material immersion twice gives

$$
(l/D)_y=D^{-1}\partial_p(F/l)-(l/D)C.
$$

Indeed l_y=T·X_yp and the derivative of V·T in p equals T·X_yp+lV·k. The proof requires only a C² immersion and positive D. If F=0 and C=0 on the whole annulus, one entire boundary with l=D determines l=D everywhere. Conversely an exact isometry gives C=0. Together with |V|=m these two scalar conditions are equivalent to the prescribed three coefficients for each time with the correct hard boundary. The proof uses no initial-value solvability or uniqueness at a change of curvature sign.

For a uniform version let L(y)=sup_p |C(y,p)|, J(y)=sup_p |∂_p(F/l)|/D. For each p integrate the first-order identity for l/D−1. If it vanishes on the first rim, at any y its absolute value is bounded by exp(∫₀ʸL)∫₀ʸ(J+L). An initial error contributes its supremum times exp(∫₀ʸL). These are integrals of pointwise upper bounds over the real material. Knowing the numerical values only at the solver grid does not supply them. Averaging the identity over the angle gives the separate exact balance (mean(l/D))_y=−mean((l/D) C).

Set D_s=D_y/m. Where |k|>0, a necessary condition for an exact space curve serving as this prescribed latitude is |D_s|≤D|k|. On a strict component its unit radial tangent is

$$
 -\frac{D_s}{D|k|}\frac{k}{|k|}
 +\epsilon\sqrt{1-\frac{D_s^2}{D^2|k|^2}}\left(T\mathbin{\times}\frac{k}{|k|}\right).
$$

The sign is continuous on each strict component of an exact model. A zero curvature point requires D_s=0. The solver keeps the equation C on every regular latitude point. It records all slope violations on the current shape and their shape columns. On the valid subset a finite linear predictor uses the nearer signed velocity as a proposal. Each new shape pays all three Gram coefficients and the curvature or contact costs again.

For independent Cartesian variation Z and an arbitrary frozen vector t, put t_perp=t−(t·T)T and A_perp=A−(A·T)T. The coefficients of Z_p and Z_pp in t·δk are

$$
 -[(T\cdot A)t_\perp+(T\cdot t)A_\perp]/l^3
 -2(t\cdot k)T/l,\qquad t_\perp/l^2.
$$

The radial coefficient in δ(V·k) is k. Thus the true C row needs only Z_y, Z_p and Z_pp even though it measures how the metric changes along a whole latitude. The finite system retains both independent training grids, the exact frozen finite radius derivative, the signed diameter and contact rows, and the full Cartesian trial. The independently sampled third grid contributes no solve row.

## A finite triangle inequality for the macroscopic witness

Use the actual triangulated phases zero and pi on each fitting grid. Freeze an actual source vertex p and let T_j be all triangles of the opposite finite shell, including both disks and reflected sides. At the current position let w_j be its closest point in T_j, d_j=|p−w_j|>0 and n_j=(p−w_j)/d_j. Euclidean projection on a convex triangle gives n_j·(p−v)≥d_j for each of its vertices v. Degenerate triangles can use their closed segment or vertex in this argument.

Take genuinely Cartesian, hard-clamped perturbations U_k at every phase. Their coefficients z_{k,+},z_{k,−} are nonnegative and sum to at most one. The actual displacement U is the resulting convex combination of zero and ±U_k; this remains true after reflection and prescribed phase rotation. Given a trial diameter ceiling B, impose, for each needed triangle vertex v,

$$
 n_j\cdot[(p+U(p))-(v+U(v))]\ge .30B+\zeta .
$$

These are affine inequalities. They apply to the whole deformed triangle by convexity. A triangle whose current d_j minus max_k|U_k(p)| minus max_{k,v in T_j}|U_k(v)| exceeds the largest allowed right side stays clear uniformly, and can be omitted. All source and target indices in this construction are actual spatial vertices with their material labels.

For a pair of phase-zero vertices write d=x_i−x_j, e_k=U_k(x_i)−U_k(x_j). Convexity of squared Euclidean norm gives

$$
 |d+U(x_i)-U(x_j)|^2\le |d|^2+
 \sum_{k,\sigma} z_{k,\sigma}(2\sigma d\cdot e_k+|e_k|^2).
$$

Impose this affine upper bound ≤B² for each pair that might reach B. Remaining pairs have |d|+max_k|U_k(x_i)|+max_k|U_k(x_j)|≤B. The diameter of a union of planar triangles is realized by a pair of vertices, since every point in each triangle is a convex combination of its vertices. Feasibility with ζ≥0 therefore gives the requested bound between these particular finite images and their finite phase-zero diameter. It gives one direction of the Hausdorff maximum, which suffices. It is applied separately with an actual witness on each grid. The linear program is evaluated in floating arithmetic and reports its maximum equality or inequality discrepancy; one must still measure the changed finite body. A continuous conclusion additionally requires covering the smooth patches, controlling triangle-to-patch error and comparing against the true phase-zero diameter. On a C² parameter triangle of diameter h with Hessian operator bound M in that chart, barycentric Taylor interpolation bounds pointwise spatial error by Mh²/2. Thus separate uniform mesh errors e_0,e_pi give a continuous diameter upper bound D_PL+2e_0; a phase-zero vertex witness at distance d_PL from the opposite triangulation gives a smooth opposite distance ≥d_PL−e_pi. Actual directed estimates over all charts and rounded comparisons would be needed to use this last statement as a certificate.

## A real endpoint pose left free by the grip

The entire waist and its open vertical collar lie outside the two gripped disks. The physical center .55 in the initial broad-shoulder world is independent of the fixed meridian speed and the material circumference. Translate this entire waist by a fixed horizontal vector d in the phase-zero body. On the free bridge add d times a C² clamped function chi(y) equal to one on an open neighborhood of its first rim and zero on an open neighborhood of every upper cut and grip. At phase beta rotate that vector by the prescribed minus-beta angle. Reflect the same horizontal translation at the common equator. The lower join on both sides has the displaced trace and the same first and second derivatives; the upper piece and both marked disks have their original complete traces. The two closed disks remain one allowable disconnected grip. This changes the original physical waist pose and retains exactly the same prescribed target tensor everywhere. The induced radial and mixed coefficients in the transition change and are measured against that target.

For the incremental displacement the three unnormalized coefficients change by 2chi' d·X_y+chi'^2|d|², chi' d·X_p, and zero. The transverse squared speed changes by 2chi' d·W+chi'^2(|d|²−(d·X_p)²/G). Thus the lower pose supplies true transverse motion in the interior. The former hard-chord check used the original waist center. For each new cumulative displacement a, the bound on its horizontal end-to-end chord becomes .66+|a|+1.65 sin(delta/2), while the same intrinsic winding argument and .88 vertical bound still apply. The new public rational check uses the larger rigorous |a_x|+|a_y| and repeats all 128 angular ranges for this actual pose. The solve independently measures the resulting diameter, curvature, both orders and signs of the ball inequalities, grip and complete phase-to-phase distances. It carries the actual restored 23-operation pose, consisting of 21 spatial updates and two material registrations, as the zero-increment comparison.

## Correcting a measured principal curvature without changing the metric at that point

The preceding public run 46347624077 restored eleven true Cartesian updates and accepted nine more Cartesian updates, one finite whole-latitude pose and two pure material reparametrizations. This gives 21 spatial updates and 23 operations in total. The independent final grid found relative Gram error .6234321852 and two-phase separation .9639528424 against .9603040484. Its curvature times the required radius was 1.09409159, with a negative sampled normal-ball slack. This candidate remained infeasible. At (y,p)=(.5159238595,.9297416096) the signed curvatures were approximately .78555 and 11.39318.

At a measured point let v be a unit principal direction in its material metric h, a=hv its dual covector, and N the unit normal with the orientation used to measure curvature. In its interior periodic coordinate rectangle set s=a·(y−y0,p−p0) with the local angle lift. Let W be a product of two nonnegative clamped windows (1−r²)_+^4 supported inside this rectangle and centered at (y0,p0). For width sigma>0 add

$$
 \lambda\sigma^2(1-\exp[-s^2/(2\sigma^2)])W N .
$$

The value and both first derivatives vanish exactly at the center; hence the tangent plane, h, both material tangents and the normal stay fixed there. Its second fundamental form changes by exactly lambda a tensor a. It shifts that one principal curvature by lambda and retains the other principal direction and curvature, including on an initially multiple eigenspace with a chosen unit vector. Separated rectangles can be corrected simultaneously. The support may create other curvature extrema and the diameter may move; both signed curvature bounds and both signed ordered-ball inequalities are recomputed on the complete finite body. Previous high-curvature coordinates become named training points, and a new third grid supplies an independent test.
