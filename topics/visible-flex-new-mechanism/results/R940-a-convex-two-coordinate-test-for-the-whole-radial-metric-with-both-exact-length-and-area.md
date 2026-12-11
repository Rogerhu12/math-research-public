# A simultaneous convex test for radial speed and area on the actual material chart

**Proved.** For the direct [arclength-oval](./R940-a-five-mode-intrinsic-curvature-oval-for-the-two-mirror-reconstruction-has-both-large-material-signs.md) problem one need not guess the common profile, even if its total meridian length and area are both specified. This test uses all three components with their signs and does not change the material map. The variable for the second coordinate is the area density divided by a fixed angular scale. The off-diagonal term can be large compared with the target accuracy.

## Pointwise test and witnesses

Use a fixed material strip $0\le s\le L$ from waist to pole and angular parameter $\psi$ of period $2\pi$. Let $w$ be a smooth positive angular scale on $[0,L)$ with a simple zero at $L$. Suppose the physical Grams in the directions $\partial_s,w^{-1}\partial_\psi$ are
$$
 M(s,\alpha)=\begin{pmatrix} a&b\\ b&c\end{pmatrix}>0,\qquad
 \alpha=(t,\psi)
$$
continuous on the compact product, including directional limits at the pole. Extra sheets such as the other cap can be included among the indices. Fix $0<e<1$. Write a radial comparison metric as
$$
 g=x^2ds^2+w^2(d/x)^2d\psi^2,\qquad x>0,\quad d>0 .
$$
Thus the meridian length and area of one cap divided by $2\pi$ are respectively $\int x$ and $\int wd$. The normalized Gram of $g$ is $D=\operatorname{diag}(x^2,d^2/x^2)$.

At fixed $s$ let $B_s$ be the set of pairs $(x,d)$ with $(1-e)D\preceq M\preceq(1+e)D$ simultaneously for all indices. For each single matrix write $(A,B,C)=(a,b,c)/(1+e)$ and $(P,Q,R)=(a,b,c)/(1-e)$. For the strict version the constraints from this matrix are exactly
$$
 \sqrt A<x<\sqrt P,\quad R-Q^2/(P-x^2)>0,\qquad
 x\sqrt{C+B^2/(x^2-A)}<d<x\sqrt{R-Q^2/(P-x^2)} .
$$
These are the two one-dimensional Schur complements. In the closed test allow equality and take a zero-over-zero term as zero when the numerator vanishes, as is also immediate by diagonalizing the already diagonal inequality in that case. Nonzero numerator excludes the singular endpoint.

Each such region is convex in **these same two coordinates**. The lower function is the Euclidean norm of $(\sqrt C\,x, |B|x/\sqrt{x^2-A})$. Both entries are nonnegative convex functions on the interval since the second derivative of $x/\sqrt{x^2-A}$ is $3Ax/(x^2-A)^{5/2}$. For the upper function $h(x)=\sqrt{R-Q^2/(P-x^2)}$ is nonnegative, nonincreasing and concave where defined, by composition with the increasing concave square root. Hence $xh(x)$ is concave by $2h'+xh''\le0$, with continuity at finite endpoints. The zero cross term gives linear bounds. Intersections preserve convexity. Positive definiteness and compactness put every nonempty set in a fixed compact rectangle inside the positive quadrant, by the diagonal entries alone.

In particular a strict violation of the **closed** whole-latitude bound (empty $B_s$) has a certificate using at most three actual matrices, even for continuous time and angle. Indeed compactness reduces to a finite empty subfamily. For completeness take a minimal one of size $n$. For each omission choose a point in the remaining intersection. If $n\ge4$, four of those points are affinely dependent in the plane. Splitting positive and negative coefficients and normalizing gives the same point in the convex hulls of two disjoint nonempty subsets. For every constraint one of these two subsets consists entirely of points satisfying it. Their common hull point satisfies everything, a contradiction. This certificate concerns a radial metric in the given chart. It does not rule out an unrelated registration.

Taking the maximum lower envelope $l_s$ and minimum upper envelope $u_s$ over all indices leaves just one interval of trial $x$ with $l_s\le u_s$, including the domain restrictions above. The exact lower envelope of possible relative errors, with no moment constraints, can therefore be located by monotone feasibility in $e$ at each $s$. Equality at a limiting tolerance need not yield a smooth selection.

## Both prescribed integrals with endpoint jets

Assume now that at each $s$ some pair satisfies all inequalities *strictly*. Prescribe smooth endpoint germs of $(x,d)$ with strict inequalities at the endpoints, making $g$ regular there. They may be imposed on arbitrarily small neighborhoods. The target $(m,A_*)$ is realizable by one smooth strict pair agreeing with these germs, with $\int_0^L x=m$, $\int_0^L wd=A_*$, **if and only if** for every unit vector $(p,q)$,
$$
 p m+q A_* < \int_0^L H_s(p,q)\,ds,\qquad
 H_s(p,q)=\max_{(x,d)\in B_s}\{p x+q w(s)d\}.
$$
For $q\ge0$ the maximization uses $d=u_s(x)$, for $q<0$ it uses $l_s(x)$. In either case only a concave scalar maximization over an interval remains. Without prescribed integrals, pointwise strict feasibility and the endpoint hypotheses already suffice.

Here is the proof with the strict and regularity issues included. A strict pair at one point works on a neighborhood by uniform continuity in the compact index. Mix a closed pair there with any strict one at that point to approximate the closed pair by strict ones. This uses the explicit strict inequalities and convexity just proved, including any endpoint where the cross term is zero. Consequently $H_s$ is continuous in $s$ for fixed direction. Upper semicontinuity follows by taking convergent maximizers in the common rectangle and using the closed matrix inequalities. Lower semicontinuity follows by these nearby constant strict approximations.

The set $U$ of moments of smooth strict sections with the specified endpoint germs is nonempty by a smooth partition of unity using locally strict constant sections and the two endpoint sections, with only the latter active sufficiently close to their respective ends. It is convex by pointwise mixing. It is open in the plane. Indeed strictness of one such section has uniform slack, and adding independent multiples of a nonnegative nonzero interior bump to $x,d$ changes the two integrals independently since $w>0$ there. In particular its moments obey the strict direction bounds.

For the reverse implication the support function of $U$ is exactly the stated integral. The upper bound is immediate. At each interior point use a constant strictly feasible pair within $\delta$ of the pointwise maximum and then an open neighborhood where the error stays below $2\delta$. On a compact inner interval these neighborhoods together with small endpoint strips cover the domain. Use the endpoint germs on those strips and a subordinate smooth partition as before. Pointwise error on the strips is uniformly bounded by the common rectangle and the boundedness of $w$. Shrinking their total length and then $\delta$ proves the reverse support bound. A point outside the nonempty open convex set $U$ has a separating linear functional, allowing equality at a boundary point. The strict tests exclude it. This proves the criterion without an assumption of smooth maximizing selectors.

## Application to literal polar positions

Take $s=L v$, $\phi=\psi+\pi t/2$, $r=L-s$, $w(0)=C$, $w=r+O(r^3)$ at the pole. For the upper sheet use the waist and polar expansions
$$
 F=O_t(\phi)+s Z-\tfrac12 K_0 s^2\rho_t(\phi)N_t(\phi)+O(s^3),
$$
$$
 F=(r\cos\phi,r\sin\phi,H_t)
  -\tfrac12\sigma r^2(\cosh\eta_t+\sinh\eta_t\cos2\phi)Z+O(r^3).
$$
Here $Z$ is the vertical unit vector, $N_t$ the outward planar normal and $\rho_t=C/\theta'$. Remainders in these lines are a cubed radial variable times functions with bounded joint derivatives through order two in radius and angle, continuous with these derivatives in time. This holds for the endpoint polynomials with clamped spline corrections vanishing to order three and finite Fourier series. At the waist the mirror extension matches the full two-jet. At the pole the quadratic form has coefficients $\sigma e^{\eta_t},\sigma e^{-\eta_t}$ before rotation, so its determinant is exactly $\sigma^2$. In polar Cartesian coordinates each derivative through order two of the remainder is $O(r^{3-j})$ at order $j$ by the radial and $r^{-1}$ angular derivative formula. Hence the completed map is $C^2$, continuously in time, with regular polar differential. Both endpoint normalized Grams are the identity. In particular one may take $x=1$ and $wd=C(1-K_0s^2/2)$ near the waist, $x=1$ and $wd=\sin(\sigma r)/\sigma$ near the pole for $\sigma>0$, with smooth radial metric on both ends. Choose $w$ smooth with these endpoint forms if desired.

This also explains why a common speed estimated by averaging logarithms, or a particular spline $J$, need not measure the optimum for a fixed returned physical field. The test does not imply that any one of the numerical returns passes at one part per million. Angular positivity, the spatial tube and genuine improvement at fixed metric in refinement remain independent tasks.

## Computing the sharp unconstrained window by a single convex minimization

For the same normalized physical matrices at a fixed $s$, write $x^2=d e^{-v}$, $d^2/x^2=d e^v$. Define
$$
 A=a e^v,\quad C=c e^{-v},\quad \Delta=ac-b^2,\quad
 H=\tfrac12[A+C+\sqrt{(A-C)^2+4b^2}],\qquad
 P(v)=\max_\alpha\log H,\quad Q(v)=\max_\alpha \log(H/\Delta).
$$
Before division by $d$ the two relative eigenvalues at an index are $H$ and $\Delta/H$. The best common $d$ at given $v$ is exactly $(e^P+e^{-Q})/2$, by balancing the two extreme deviations. Thus the best possible error on the latitude is
$$
 e_*=\tanh\!\left(\tfrac12\min_{v\in\mathbb R}(P(v)+Q(v))\right).
$$
Both envelopes are convex. Indeed $\log H$ is a constant plus $\operatorname{arcosh}((A+C)/(2\sqrt\Delta))$. Away from degeneracy its derivative and second derivative are
$$
 (A-C)/\sqrt{(A-C)^2+4b^2},\qquad
 4b^2(A+C)/((A-C)^2+4b^2)^{3/2}.
$$
When $b=0$ we simply have a maximum of two affine functions, with either slope allowed and the entire subgradient interval at the tie. Subtracting $\log\Delta$ has no effect on slopes. Each active pair, one index for $P$ and one for $Q$, gives a subgradient by adding the indicated slopes. Every minimizer is in the closed range hull of the centers $\tfrac12\log(c/a)$ since both envelopes strictly decrease on the left and strictly increase on the right. A negative subgradient discards points to the left, a positive subgradient discards points to the right, and zero proves optimality. The final bracket width is an absolute error bound for $e_*$ when evaluating anywhere in that bracket since the objective before the hyperbolic tangent is 1-Lipschitz. In particular each single matrix already forces $e_*\ge |b|/\sqrt{ac}$, by evaluation at its own center.

For regular endpoint data with normalized Grams equal to the identity at both ends, and endpoint germs matching them there, the supremum of the pointwise minima over $s$ is precisely the infimum among all smooth radial comparison metrics with those germs and no integral constraints. The lower bound is pointwise. For any larger tolerance below one, strict feasibility and the smooth mixing argument above furnish the matching upper bound. This assertion does not equate the infimum with the error for a particular fixed profile. A discretized collection of indices supplies a lower bound at the exact matrices of those indices. To turn a floating point estimate into a certified lower bound requires enclosures for the entries and scalar evaluation as well.
