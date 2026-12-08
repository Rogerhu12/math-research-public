# A continuous two-focus distance window for the wide-cap U sphere

For the moving U sphere with the 0.50 cap transition let (P_t,Q_t) be its two genuine tips. For every two phases the following strict separation holds:
$$
\max_x\{d_t(P_t,x)+d_t(x,Q_t)\}>9.68892747,
\qquad
\max_y\{|P_{t'}-y|+|y-Q_{t'}|\}<9.454139875 .
$$
The gap exceeds 0.23478759. This proves that the earlier registration-independent comparison of the **largest** distance sums passes for this family. A common pointwise metric and any prescribed registration are separate requirements.

In each of twelve time intervals retain the minimum physical length of both straight arms and of the central straight segment. Collapse the remaining length by a longitudinal 1-Lipschitz map on each product cylinder, and keep the elbows and both caps isometric. The resulting comparison sphere has shorter intrinsic distances. Its two tips and every point on its tube are in the image. Thus a lower bound on its maximum distance sum supplies one on each original sphere in the interval.

The retained triangle potentials from run 47988603412 use integer values in units of 1e-8. Extend them piecewise affinely across the axial-angle material triangle mesh. Reflect across both angular symmetry lines, extend over the near cap by subtracting the meridional distance from the rim, and keep the far cap constant. Rim values are constant on each end. The derivative check uses the exact original metric bounds 0.55 ≤ b ≤ 0.57 and the monotonic curvature ramps. It brackets each exact mesh spacing and each extremal cosine coefficient outward to ten decimal places using 128-bit Arb and then compares the squared gradient as an exact rational to 1.003². The same scaled potential and its longitudinal mirror give the two tip distance lower bounds at a single material witness in each interval. The smallest rational lower bound of all twelve intervals is 24294985641691/2507500000000.

For the upper bound, evaluate each physical axial or cap-meridian station in the half-surface. At fixed local segment fraction and angular material coordinate, both the space point and the two genuine tips are affine functions of the central straight length. Convexity therefore reduces the full time range to its two endpoints. Each sine/cosine primitive along the elbow or cap is enclosed by 1024 midpoint panels and the Lipschitz remainder on every partial integral. For each of the 64 intervals of angular cosine the component squared distances have exact affine dependence on that cosine. Integer square-root ceilings give 9.4292023741 at the axial stations; the all-material meridian remainder contributes at most 0.0249375003. The certificate samples no trial path to obtain the intrinsic lower bound.

Verification used source a88ef21354067eb74bb45e3de0eab6ce8e500e46, blob 9d1fd35ebb9b60bc8c68d6467f85afcc94288804, trigger 0e8c6344495c2f0bd0deb27cc06d9dd163d2b071, run 47992046717, job 147226377907, and the 81,515-byte original potential artifact 16135478045 with SHA256 4fb21204b8f932469d05bd40ccdb0981064a95c5e43e441e7e775046f4a91769. The new 669-byte certificate artifact 16136563672 has SHA256 d3aa6100a0965dcb690b7769092f55e0aec9f894abf6295e4d2554f78398ccef. All twelve stored potentials were verified without rerunning their optimizers.
