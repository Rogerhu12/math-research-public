# The lower material disk of the positive belt needs a uniform positive amount of negative Gauss curvature

Fix the analytic positive belt and its positive width as in the [initial-disk obstruction](R940-every-small-strain-filling-of-the-positive-belt-has-negative-curvature-in-its-initial-lower-disk.md). For every $e_0\le .03637$ and every fixed upper bound on the initial diameter, there exists $\eta>0$ such that every pair of qualifying endpoint fillings satisfies
$$
       \int_{D_{\rm lower,0}} K_-\,dA_0\ge\eta,\qquad
       \operatorname{area}_0\{x\in D_{\rm lower,0}:K(x)<0\}\ge .303^2\eta.
$$
The assumptions are reach at least $.303$ at both endpoints, the original material labels on the belt and a common relative spectral error at most $e_0$. One part per million is covered. The constant here can depend on the fixed analytic branch, the retained width, the diameter bound and the allowed spectral error. This is a positive gap on integrated curvature, without any modulus of continuity for the second derivatives of a filling.

Use the [convex-hull area and rolling-ball estimates for immersed spheres](R940-negative-gauss-curvature-prices-the-area-error-of-the-convex-hull-even-for-immersed-spheres.md). If there is no qualifying filling the assertion is automatic. Otherwise, suppose the negative curvature masses of the initial lower disks tend to zero. Glue each to one fixed convex upper donor with the same waist. Choose its upper cap strictly positively curved everywhere, retaining the waist. For example the closed convex core construction giving the donor can use a tiny positive round gauge term outside the originally retained strictly convex collar. On the compact angular transition the original transverse Hessian is uniformly positive, so replacing the gauge there by its small perturbation preserves positivity. Outside that transition a positive multiple of the Euclidean norm makes the transverse Hessian strictly positive everywhere; the subsequent outer parallel has principal curvatures below the tube wall. No flat polar data need be kept for this auxiliary immersion. Let $S_j$ be the abstract glued immersed spheres and $C_j$ their convex hulls. Their negative masses are exactly those of the lower disks. They lie in one fixed ball: the initial waist is common in world coordinates, the original diameters are bounded and the donor is fixed.

Take a Hausdorff convergent subsequence of hulls with limit $C$. Each hull is a Minkowski sum $C_{j,0}+r\overline B_1$, $r=.303$; the same is true in the limit by the support function. Each $C_j$ contains the fixed donor upper cap. At every point of the open upper cap its outward normal $n$ must support $C$ at that point. Otherwise, in an open neighborhood of $n$, the fixed positive-curvature chart gives a strict local maximum of each of the corresponding height functions which falls strictly short of the support height of $C$. On a smaller open spherical disk $V$, disjoint from $-V$, the same holds throughout all sufficiently large $j$ by uniform convergence of the support functions. For almost every pair $\{v,-v\}$ with $v\in V$, this local maximum is distinct from both global extrema. The combined signed Gauss multiplicity at the two directions is two, so there must be at least one negative-curvature foot over that pair. The Gauss area formula forces negative mass at least $|V|>0$, contrary to the assumption. Continuity supplies support at the waist itself. This reasoning only uses a fixed open positive normal chart at a time.

It follows that the donor open disk lies on $\partial C$, and remains its entire upper portion. Indeed the planar waist section has boundary the given smooth convex oval, by the prescribed inclined supports there and convexity. The donor patch is embedded in the hull boundary, is open there off the waist by invariance of domain, and its closure fills the connected upper component up to that waist. The lower part of $\partial C$ now satisfies precisely the finite true support constraints and the antipodal inner-ball depth constraint of the initial-disk obstruction. Hence
$$
                      A(\partial C)-A_{\rm upper}<5.02876 .
$$
There is no need to extract a twice differentiable limit of the initial disks or to assert that their second fundamental forms converge strongly.

Convex surface area is continuous under the Hausdorff convergence here. Equation (1) of the convex-hull estimate gives
$$
 \limsup_j A_{{\rm lower},j}
 \le\lim_j A(\partial C_j)-A_{\rm upper}
                +\limsup_j\tfrac32 B^2\int_{S_j}K_-\,dA<5.02876 .
$$
But each actual lower disk needs area at least $5.40845(1-e_0)/(1+e_0)>5.02876$ from its two endpoint boundary coordinates and the signed degree on its southern Gauss cap. The contradiction proves the first assertion. The second follows pointwise from $K_-\le r^{-2}$.

For the diameter-normalized original research problem a fixed initial upper diameter follows from the source principal curvature and the required ten-percent tube. At a peak angular speed near $3.25$, the angular normal curvature is $\sqrt{Q^2-p^2}/R>3$ on the sufficiently fine chosen source. The initial reach is then at most $1/3$, and the diameter is at most $10/3$. Thus a sequence of candidate fillings with the required relative tube cannot evade this conclusion by allowing its diameters to diverge.
