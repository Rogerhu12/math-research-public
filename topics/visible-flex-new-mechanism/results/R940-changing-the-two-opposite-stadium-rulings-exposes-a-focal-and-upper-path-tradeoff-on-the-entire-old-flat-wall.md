# Testing opposite rulings along the complete original stadium wall

The fixed reference is the unrotated, plane-cut $d=.18$ stadium cap. Its cylindrical material region starts at $y=1.34$ and ends at a material-dependent height. The four trials use the existing 1,024 hard-ray data at $\tau=.95$ and the true cap section above that wall.

At the receiving geodesic use a horizontal turning angle $\theta$, unit tangent $T=(\sqrt{1-b^2}\cos\theta,b,\sqrt{1-b^2}\sin\theta)$ and material speed $ds=\rho(\theta)d\theta$. In these trials $b=.8\tanh(\sum_{j=1}^4 c_j\sin(2j\theta))$. The density is proportional to the stadium density times $\exp(\sum_{j=1}^4 h_j\cos(2j\theta))$, with its integral set to the actual fixed perimeter. The $\pi$-periodicity and parity close all three components. The two opposite rulings can have different horizontal displacements. We varied these eight real coefficients, the stadium parameter, a material phase and one proper spatial pose. The terminal constraints used the stored whole initial normal-foot map. The higher path tests used five neighboring station pairs at nine material heights.

For a unit-speed receiving curve put $T'=kn$, $V'=-kq n$ and $D=V+qT$. A planar reference wall develops as $Y=C(s)+dD(s)$ at material coordinates $(x,d)=(s+dq(s),d)$. The source followed each ruling to its first intersection $d_*$ with the measured upper material edge. It evaluated $1+dq'$ and the signed focal inequality $rk(1+q^2)\le1+dq'$ at the lower and upper ends. We also used a path across the old upper convex section. Where the proposed angular connecting arc crosses the top of the cylindrical portion, the comparison path first descends to a common available height. That crossing estimate in the numerical screen sampled the intermediate arc. It would require a continuous enclosure for a new positive certificate.

| Trial | Largest of nine hard-ray excesses | Largest signed focal excess | Largest upper-path excess | Lowest sampled upper-edge $1+d_*q'$ |
|---|---:|---:|---:|---:|
| 0 | .202377 | .881248 | .215947 | .271155 |
| 1 | .241124 | .986095 | .176238 | −.025578 |
| 2 | .346135 | 9.703098 | −.594216 | −7.264542 |
| 3 | .259103 | .505438 | .331775 | −.009227 |

The third trial brought its sampled upper chord below all the checked path bounds and folded its material ruling map. The first kept that map regular on the sampled upper edge and exceeded the required principal-curvature bound. All four failed at least one lower hard-ray test. The independent price used 1,536 turning-angle intervals and all 1,024 hard-ray stations. These four numerical failures concern their actual parameters. They give no exclusion for an arbitrary new receiving curve on the same cap.

A necessary integrated check for a regular extension to this whole flat region is
$$
 r\int d_*(s)\,k(s)(1+q(s)^2)\,ds\ \le\ |W|,
$$
where $|W|$ is the intrinsic area swept by these rulings. Indeed, the true nonzero principal curvature has absolute value $k(1+q^2)/(1+dq')$ and the area coordinate Jacobian is $1+dq'$. Integration up to $d_*(s)$ gives the stated bound. The integrand is also $k+|V'|^2/k$ wherever $k>0$. If an affine component is present, the formula applies to disjoint non-affine ruled regions with their true material areas. This area estimate is independent of the finite search.

The [source](../scripts/r940_change_the_actual_opposite_upper_rulings_and_the_turning_angle_clock_to_include_the_full_old_flat_wall_path_in_the_receiver_search.py) is blob `3fafa3cfdbb4960916c909bd7ea8e4f4a53d7dbd` in commit `a40f8fb1045c3687fb049b5a94e5783da56d7c66`. Run 47733841906, job 146349148974, saved all four fields in artifact 16022826948, 773,763 bytes, SHA-256 `72b49d32c2a737cd71258b744c614003c753b264c452e03d329acd0f0d90b25a`.
