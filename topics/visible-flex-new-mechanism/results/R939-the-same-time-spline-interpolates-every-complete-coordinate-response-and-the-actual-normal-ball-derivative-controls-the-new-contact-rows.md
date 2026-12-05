# The existing time spline interpolates every complete coordinate response and gives the full normal-ball rows

This is the extension used by run 47504002325. It does not add a coordinate equation at a new time and does not claim a finite sample proves reach. The complete physical and moving-anchor derivatives on the original nine times were already established and checked in the preceding actual-anchor work; only their interpolation and the newly imposed contact rows are explained here.

## 1. The derivative of the actual interpolated chart

Let the nine original times be fixed and let the actual chart coefficients be \(c_k(a)\), where \(a\) contains the Cartesian physical controls. Let \(S\) denote the very same not-a-knot cubic spline used in the independent physical readings. Because spline interpolation is linear in its data, there are fixed scalar functions \(w_k(t)\) such that
\[
 c(t,a)=\sum_{k=0}^{8}w_k(t)c_k(a),
 \qquad
 D_a c(t,a)=\sum_{k=0}^{8}w_k(t)D_a c_k(a).
\]
The weights are obtained by interpolating the nine rows of the identity matrix with the original spline constructor. This does not approximate the derivative of that finite chart: it is its derivative. The nonlinear coordinate equations are still precisely the original nine equations. This observation does not say that the interpolated chart solves a new coordinate equation at every intermediate time.

The physical world at the extra time is evaluated from its original explicit world and the same Cartesian time basis. Use its actual first form and actual interpolated coordinate Jacobian. The previously proved complete metric response then applies with the displayed interpolated coefficient response and the physical time basis evaluated at \(t\). For the actual anchor reference, pair these points with their inverse-anchor locations and use
\[
 \delta G=\delta H_a+
   \partial G\,(\delta\chi_t-\delta\chi_a).
\]
Both anchor terms are the previously established ones. The anchor remains one actual middle frame of the same candidate. Its already paid physical jets and inverse-chart query are reused; no second physical query is required to assemble a support row.

In the registered implementation the nine original physical clouds and the two former independent layouts produce 43 time/cloud pairs and 61 metric regions, including both infinite tails of every original frame. Their maximum is the merit function. At the restored input it is 0.4484013362346808. The smaller old working value 0.3583591718515169 is retained separately.

## 2. Differentiate the normal of the actual surface

At one source point write \(P=X_s,\ U=X_u,\ A=|P\times U|\) and \(N=(P\times U)/A\). For a second point put \(d=Y-X\). For sign \(\sigma\in\{-1,1\}\), the squared point-ball residual is
\[
 q_\sigma=2\sigma r N\cdot d-|d|^2.
\]
Its complete variation is
\[
 \delta q_\sigma=(2\sigma rN-2d)\cdot(\delta Y-\delta X)
 +2\sigma r\big[(U\times v)\cdot\delta X_s+
                  (v\times P)\cdot\delta X_u\big],
 \qquad
 v=\frac{(I-NN^{T})d}{A}.
\]
Indeed \(\delta N=(I-NN^T)(\delta P\times U+P\times\delta U)/A\), and the scalar triple product gives the two terms. Omitting these terms would freeze the normal and would not differentiate the requested geometry.

The physical Cartesian basis supplies all three displacement entries in this formula exactly. A linearized upper constraint is \(\delta q_\sigma\le-q_\sigma\). Dividing both sides by \(\max\{|d|^2,10^{-8}\}\) changes no inequality and prevents a small positive penetration from disappearing solely because the chord is short. These are first-variation rows. Their satisfaction is not used as a certificate of the finite moved surface.

The initial worst pairs are restored from the saved geometry receipts. New virtual physical directions are searched for additional contacts. One new algebraic directional difference checks this implementation using retained Cartesian jets and no new coordinate solve or physical ODE query. The full coupled actual-anchor difference previously paid is not repeated.

## 3. Complete finite cloud checks after the step

For a fixed source point and sign,
\[
 q_\sigma=r^2-|Y-(X+\sigma rN)|^2.
\]
Thus an exact nearest-neighbour search among all other cloud points finds the maximum residual for this point and sign. The code uses zero approximation tolerance and excludes the source point from the two nearest results. It then reevaluates the selected residual in the original dot-product formula. This reduces the work of an exhaustive finite cloud test without dropping any point or either sign. Ordinary floating point nearest-neighbour results remain numerical, rather than directed interval certificates.

The diameter of a finite point cloud is attained by a pair of vertices of its convex hull. The code therefore checks every pair of those vertices at the initial time. Its sampled diameter still provides only the finite cloud value, not an upper bound on the continuous surface diameter.

Every potentially accepted physical candidate is checked on the original geometry layout and both promoted layouts for actual principal curvature, both signed point-ball residuals and initial diameter. Those gates use \(r=0.716\) and \(D_{\rm gate}=7.16\); they do not allow the previous violating curvature or penetration to persist as an accepted baseline. Acceptance also requires a decrease of the maximum over all 61 metric regions and the existing exact all-time chart certificate. A genuinely new 21-time layout is reserved for independent reading.

## 4. Immutable implementation and scope

Entry blob 708f88a59f5dc03c570b2dcb3e8dfd452e29c99b:
`scripts/r939_include_every_failed_independent_geometry_time_in_the_complete_actual_anchor_sphere_constraints.py`.

Configuration blob 93372c54cb09e0a9022faeee18131db45fe148b5; trigger 296757c15ee3661eca12790300375ac8f70c8f6c; workflow blob 1fcd4ebcbca237986334f1a82aa8a3c808b56ba5. Run 47504002325 / job 145624083381 was actually started. Its numerical outcome must be taken from its subsequent receipt and is not implied by these identities.

The two former validation layouts are now constraints; only the new layout remains independent. The physical reference can still change between candidates. A final fixed reference, continuous metric and tube estimates, converged meshes and all README completion requirements remain necessary.
