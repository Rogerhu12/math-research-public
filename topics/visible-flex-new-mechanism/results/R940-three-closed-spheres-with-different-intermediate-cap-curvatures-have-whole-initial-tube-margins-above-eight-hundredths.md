# Three full initial normal tubes survive true changes to the intermediate cap

The surface is formed from a reflected waist, a matched quintic splice, a modified intermediate meridian, and two original regular ellipsoidal poles. On the modified segment \(z_b\le z\le z_e\) its actual radius is
\[
 R(z)=R_{\rm ell}(z)+bL^2\,\frac{[4t(1-t)]^3}{12}\,[1+s(2t-1)],
 \qquad L=z_e-z_b,\quad t=(z-z_b)/L .
\]
Here \(z_b=x+.018,\ z_e=z_c+.68H\). Every value, first derivative, and second derivative matches the corresponding adjacent meridian. Each row uses the exact binary parameters of the stored design and the original reflected half-meridian. The complete surface is \(C^2\) with two genuine smooth poles.

| Polar aspect | Bulge \(b\) | Skew \(s\) | Waist radius | Seam height | Diameter upper | Reach lower | Excess over one tenth of diameter |
|---:|---:|---:|---:|---:|---:|---:|---:|
| .68 | −.18 | 0 | 1.7259545484170484 | .42763189321210054 | 4.981111073 | .5793895331 | .0812784258 |
| .68 | −.45 | 0 | 1.6227766254655478 | .45831668865322034 | 4.813846390 | .5842081369 | .1028234980 |
| .72 | −.33 | −1 | 1.5727236884449778 | .44972636233747915 | 4.823785856 | .5957977038 | .1134191183 |

The proof subdivides the quintic meridian and its first two derivatives using their common Bernstein parameter. In each of 4,096 intervals of the modified cap it evaluates the degree-seven polynomial and its derivatives by their exact centered Taylor expansions and adds the original ellipsoid terms with directed arithmetic. These intervals control the true sectional radius, both curvature eigenvalues \(1/[R\sqrt{1+R'^2}]\) and \(-R''/(1+R'^2)^{3/2}\), and the maximum distance to the origin. A separate bound on the cap's quadratic squared norm covers every unmodified polar point. The radius is positive on the interior. The directed maximum absolute principal curvature in the final row is below 1.678422045.

For each offset below the inverse maximal curvature, the parallel meridian retains positive interior radii and strictly increasing height. At fixed height and material azimuth, the offset radius is strictly increasing with signed offset. This gives joint injectivity of all the normal segments, including the two poles. The [earlier directed meridian proof](R939-four-short-ellipsoidal-cap-spheres-have-directed-initial-tubes-and-a-true-closed-standing-mode-on-each-seam-bracket.md) gives the geometric argument. Here the modified cap is a different spatial piece, covered by its own interval inequalities. The assertions in this table concern the initial closed surfaces.

Run **47588621534**, job **145889478384**, used source blob **34d315cc7ef05988981072402536fc8845a43191** and trigger **140ad574fcb069cdbcd56d517ff09ce01c43ca7c**. Artifact **15961472779**, 1283 bytes, SHA-256 **da1f43d456ad05fca70a9fdef3813aaeff9fc48a7ee0fc85c1d1b6e6d55ee624** contains the separate bounds through the splice, through the changed segment, and across the complete body. [Verifier](../scripts/r940_certify_the_complete_initial_tube_after_changing_the_entire_positive_cap_and_retaining_the_true_closed_poles.py). [Physical parameters](../computations/directed-complete-initial-normal-tube-of-the-changed-intermediate-cap-sphere-20261206.json).
