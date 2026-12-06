# Oblique focal quadratics separated from a moving polar cap

A high focal peak on the 61-stage spindle lies close to the upper hard polar disk. Its Euclidean distance from the disk limits the radius of a round patch. The following patch has independently controlled extent along the cap approach direction and its perpendicular plane.

For a nonzero vector (a), a number (\gamma\ge1) and a center (C), define the symmetric linear map (P=I+(\gamma-1)aa^T/(a\cdot a)). Let (d=X-C), fix a direction (v) and a displacement direction (e), and set

$$ f(X)=\tfrac12(v\cdot d)^2\left(1-\|Pd\|^2/R^2\right)_+^5,\qquad Y(X)=X+c e f(X). $$

The physical semiaxes are (R,R,R/\gamma). At (C), (f=0), (Df=0) and (D^2f=vv^T). Pull back the isotropic quadratic in the variable (Pd) with direction (P^{-T}v). The Euclidean gradient bound is (3R\gamma\|P^{-T}v\|^2/16). If the isotropic Hessian is between (mI) and (I) for unit direction, the full Hessian here lies between (m\|P^{-T}v\|^2P^TP) and (\|P^{-T}v\|^2P^TP). The bound on the first derivative contributes to the global derivative estimate for a sum of compact fields by multiplying it by (|c|\|e\|). The spherical support graph remains valid since every ellipsoid lies in the Euclidean ball of radius (R). In particular, a uniform derivative bound below one makes the resulting ambient map a global diffeomorphism.

For fixed (a) and (v) the factor in the first derivative bound has the explicit form

$$\gamma\|P^{-T}v\|^2=\gamma\|v_\perp\|^2+\gamma^{-1}\|v_\parallel\|^2.$$

Optimizing this expression alone can give too little room in another principal direction. The registered proposal compares several axial compressions using the true cap clearance and both tangent principal directions at the focal site. Each proposal retains its actual center, axis, compression and field radius.

## Hard cap and the time interval

Suppose a polar parameter cell has actual spatial corners (V_1,\ldots,V_4). Suppose every true point of the cell is within (\delta) of their convex hull. Then every point of the transformed cell lies within (\gamma\delta) of the convex hull of (P(V_i-C)). In the moving spindle the ruled quadrilateral interpolation estimate giving (\delta) uses the complete registered cap including its pole. For any family of directions (n_j) of norm at most one, the following gives a lower bound for the entire cell:
$$ \max_j \min_{i=1,\ldots,4} n_j\cdot P(V_i-C)-\gamma\delta. $$
The family may include the normalized directions of convex combinations of the four transformed corners. Independently, (\|P(V-C)\|\ge\|V-C\|) makes (|\overline V-C|-\max_i|V_i-\overline V|) a lower bound on the distance to the transformed convex hull. Taking its maximum with the directional bound and then subtracting (\gamma\delta) preserves validity. Applying the same subtraction after the maximum introduces at most extra conservatism for the Euclidean bound. A tree can skip cells whose midpoint distance minus their Euclidean enclosing radius exceeds the clipped target plus (\gamma\delta). Keeping the latter Euclidean lower bound in the computed maximum ensures that the clipping value is already attained where a cell leaves the tree.

For each stored physical stage and each actual time, evaluate this bound against all true cap cells, or against the clipped subset just described. A continuous scalar cutoff is zero at or below the saved field radius plus a safety distance, and equals one when the bound has a further positive margin. It multiplies the time weight of that complete support group. The positive coefficients for the stagewise global invertibility bound only decrease. Thus the full registered cap has an open neighborhood where the active field vanishes. The competing time weights and all finite maxima and minima are continuous. Together with compact spatial fields of class at least (C^2), this gives continuity of the family in the spatial (C^2) topology. Reflected lower copies use the reflected support directions and the same norm inequalities.

The actual implementation with the complete normal-chord test is `r940_repair_the_remaining_polar_focal_peak_by_an_ellipsoidal_quadratic_compressed_toward_the_true_cap_with_every_short_and_long_ordered_chord.py`, blob `137e35feedd45f326c01548d41594b57e4edb580`. It computes bounds and physical trial metrics with floating-point coordinates. A directed certificate for every physical parameter cell also requires enclosures of the input corner positions and interpolation errors. The finite short-chord comparisons resolve both normal orders on four chord-length intervals between 0.0001 and 0.055, with a separate far test. Unresolved chords below the first cutoff and pairs between unsampled points still require a continuous argument.
