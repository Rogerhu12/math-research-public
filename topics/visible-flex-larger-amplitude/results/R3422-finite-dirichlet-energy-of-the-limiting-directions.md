# R3422. Finite Dirichlet energy at contacts suffices on the whole sphere

The following criterion permits continuous lines with no positive Hölder exponent, and permits repeated directions elsewhere. It uses no intrinsic curvature test, even at flat tangencies.

Use R3242's compact class with geometric margins and the R3190 symmetry, including the trivial group if desired. For each limiting compact set of signed near marks and limiting placement $X$, let $K$ be the common base projection. Use a fixed orientation and choose one point $p_C$ per closed chamber. Write $H_C=(X-p_C)\cdot N$. Suppose

* $H_C>0$ on $K\cap C$. At each double point the two signs have one line each and the lines are distinct.
* There is a closed exceptional set $I$ with $H_C<0$ on $I\cap C$ for each chamber. Off $I$ each sign present marks one line. Locally off $I$ the **orthogonal projector in space** of each sign, on its closed projection relative to this open set, is the restriction of a sum $F+G$ where $F$ is a continuous matrix field of class $W^{1,2}$ in the box and $G$ has a half-Hölder bound on the projection. Either summand can be zero. No estimate common to different limits is required.

The strict tests apply in every incident chamber. The exceptional set can be empty. Then every such limiting marked set admits a strictly descending variation, and the uniform small-error conclusion of R3242 holds. The single-frame statement also applies directly to compact signed marks on any equivariant $C^2$ embedded sphere, using the same symmetry of the marked set. In particular, near contacts need not have differentiable directions merely to test the common divergence.

## A trace estimate with one derivative in measure

Work inside a plane chart. If a measure $\lambda$ has $\lambda(B_r)\le A r$, then a continuous BV function $v$ supported in a smaller box satisfies
$$
 \int |v|\,d\lambda\le C A\, |Dv|(\text{box}).                 \tag{1}
$$
For smooth $v$, take a regular positive level of $|v|$. Each connected component of the superlevel set lies in a ball of radius at most twice its diameter, and its boundary length dominates the diameter by projecting onto a line in a diameter direction. The smooth compact level bounds finitely many components. Sum over them, integrate in the level and use coarea. A local measure can first be restricted to the working box, with the growth constant enlarged for large balls. For continuous BV data use ordinary positive convolution of the compactly supported extension and uniform convergence.

Let $f$ be a continuous $W^{1,2}$ extension on an open box containing a compact subbox $A_0$. For any fixed $D$, the growth assumption gives
$$
 h^{-2}\int_{A_0}\int_{B_{Dh}(z)} |f(z)-f(w)|^2\,d\lambda(w)d\lambda(z)
 \longrightarrow 0.                                         \tag{2}
$$
Cover by lattice squares of side $h$. On a concentric fixed-factor enlarged square $B$ containing each relevant pair, apply (1) to a cutoff of $|f-f_{2B}|^2$ equal to this square on $B$, with cutoff derivative at most $C/h$. Here $f_{2B}$ is the Lebesgue average on the double square. By Cauchy–Schwarz and Poincaré
$$
 \int_B |f-f_{2B}|^2\,d\lambda
 \le CAh\int_{2B}|\nabla f|^2\,dz.
$$
Thus the double integral there is at most $CA^2h^2$ times the same Dirichlet integral, using $\lambda(B)\le CAh$. Sum with bounded overlap. This gives a bound independent of $h$ after scaling. For smooth fields the expression in (2) tends to zero by linear growth. Apply the uniform bound to the difference from smooth approximations in $W^{1,2}$ and then let their energy errors tend to zero. This proves (2). The square in the trace argument is important. Applying (1) merely to the absolute deviation of a continuous BV field would lose a factor of $h$ in this proof.

## First comparison

Use a hypothetical equilibrium, averaging it as in R3190, and use $m,n,\mu,Y$ from R3290. There are no atoms. Indeed a test with prescribed first derivative supported in a shrinking ball and uniformly bounded first derivatives forces the signed stress at an atom to vanish. At a one-sign point its unsigned trace cannot vanish, and at a double point the rank-one directions are independent. Hence the global integration-by-parts error in R2962 tends to zero, with mirror terms as in R3190.

Near $I$ only one sign is present locally, and each incident chamber height stays strictly negative. In the R2962 pair estimate for like contributions, with $d$ the transported material determinant, the signed upper error there is
$$
 -c d^2+Ch|d|\le C'h^2 .
$$
The integrated positive part tends to zero by uniform nonatomicity. This neighborhood can have closure disjoint from $K$. A finite collection of boxes in the simple region covers the remaining compact set. There $\mu$ has local linear growth, including on enlargements chosen within that region, by R3290 and independence. Any two like directions are measured up to sign by their projector difference. The absolute product of the two alternating factors costs at most
$$
 C\left(|F(q)-F(p)|^2+|G(q)-G(p)|^2+h^2\right)
$$
on the common kernel support by the $C^1$ left inverse of $dX$. The integrated kernel pair is bounded by $C/h^2$ for pairs within $Ch$. Thus (2) and the critical bound on $G$ give a bounded total like contribution from the simple boxes. The strict support estimate at $K$ gives a bounded integrated mixed mass product. R3298 (1) and (2) apply on all the simple boxes. In particular along dyadic $h$, for $m$-almost every $p$ there,
$$
 n(B_{Rh}(p))=o(h^{3/2})
$$
simultaneously for all fixed positive integer $R$, and likewise with the signs reversed.

## Eliminate the critical part even in the presence of the energy term

Use (2) to take one dyadic subsequence along which, almost everywhere for the corresponding sign,
$$
 h^{-2}\int_{B_{Rh}(p)}|F(q)-F(p)|^2\,dm(q)\longrightarrow0.    \tag{3}
$$
For example take a summable subsequence of the integrals for a growing finite list of radii, charts and signs. This is only needed on relatively compact simple boxes. The same statements hold with $n$.

Fix such a positive point. In the chart of R3298 the rescaled positive measures divided by $h$ still converge to a multiple of length on the single carried line through zero, possibly zero. This part of R3298 uses only continuity, separation, linear growth and the disappearing opposite mass. In a local choice of orientation write $U(q)=\Psi(F(q)+G(q))$, where $\Psi(P)=Pe/|Pe|$ for a fixed unit vector $e$ whose projection stays separated from zero. In the rescaled first angular difference at $p$ use instead
$$
 \frac{\Psi(F(p)+G(q))-\Psi(F(p)+G(p))}{\sqrt h}.
$$
On each fixed rescaled box this is bounded with a uniform half-Hölder modulus on the rescaled support. The omitted difference tends to zero in $L^2$ of the rescaled mass by (3). Consequently the first angular variation proof of R3298 applies to the displayed differences. To spell out the limit, extend componentwise and extract a locally uniform limit on a further subsequence. Testing the perpendicular components of the divergence equation divided by $\sqrt h$ gives the constant-line transport equation for these components of the limit along the line. The replacement error tends to zero by Cauchy–Schwarz, and the opposite contribution by the preceding ball estimate. The component parallel to $U(p)$ tends uniformly to zero on the supports by unit length. The limit vanishes at zero, hence on the entire line if the line mass is nonzero. If it is zero the bounded displayed differences already have vanishing square integral. This works on every further subsequence.

For integration in $p$ use dominated convergence on the displayed differences by their uniform bound for bounded rescaled distances and linear growth. For the omitted differences use (2) directly. The absolute like integrals therefore tend to zero locally in all the simple boxes, including at double marks, on the one chosen sequence. Together with the one-sided bound near $I$ this forces the integrated mixed product to vanish on that sequence.

Near each point of $K$ both contributions to the potential are mutually singular and their ordinary local smoothings satisfy the absolute Jacobian estimate R3414 (1). Indeed the ball comparison gives the mixed term and the preceding proof bounds both absolute like terms for those kernels. R3414 gives separate closure there. Elsewhere separate closure holds because only one sign can occur locally. This is impossible by the test against $X$ of each nonzero sign. The finite-list and time interpolation argument of R3242 gives the asserted conclusion.

## Normalized strain version

In R3186 uniform spatial precompactness in $C^0$ suffices in place of $C^1$ if every limiting normalized tensor is locally $W^{1,2}$ near all its extreme contacts except the closed set of repeated extremes, with the indicated positive and negative chamber tests on simultaneous and repeated extremes, respectively. Use the full contact sets for these tests. At a simple contact the spectral projector is a smooth function of the tensor and the metric in a local frame with gap bounded away from zero. Conversion to the world projector uses $dX$. These operations preserve the continuous $W^{1,2}$ condition. At a repeated extreme the other sign is absent on a neighborhood. Uniform convergence puts all limiting marks among the extreme contacts. A uniform Dirichlet integral bound on the normalized tensors in addition to the $C^0$ precompactness gives the required local weak derivatives by weak compactness.

For example a line rotating by $1/\log(1/r)$ near a single point of a chart, with angle zero at the point, has finite local Dirichlet integral and fails every positive Hölder bound there. The criterion does not assert that an iteration has bounded normalized energy, or specify the size of the error threshold.
