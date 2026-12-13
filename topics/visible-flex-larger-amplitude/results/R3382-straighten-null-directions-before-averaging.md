# R3382. Remove the negative-curvature modulus by changing averaging coordinates

**Proved.** Drop the local half-Hölder condition on the two asymptotic fields on $k<0$ in R3370, R3374 and R3378. On the R2151 and B metrics all three criteria still imply uniform small-error descent. In particular in the transverse version there is no requirement on the regularity of the limiting isometries beyond spatial $C^2$. Keep the respective hypotheses at $k=0$ including rank one at null marks. Keep simplicity of the two marks on their projections, orthogonality at double marks, chamber support, symmetry, geometric margins and compactness.

The main point is to straighten both families of asymptotic lines **at a scale chosen independently of the averaging radius**. The straightening coordinates need uniformly bounded derivatives and inverses, and no estimate on their second derivatives.

## Replacing an average

Assume a limiting equilibrium, in the notation of R3370. Use $m,n,\mu=m+n$ for the projected masses, $Y$ for the potential and $J_s=(X-p_C)\cdot(dY_s\times dY_s)$ for the chamber pairing after the global rotational smoothing. Work in positively oriented coordinates on a small box. Fix a Lipschitz multiplier $\zeta$ compactly supported inside it. Allow a family of smooth orientation-preserving charts $\Phi_s$ uniformly bi-Lipschitz there and on a slightly larger box. In each chart average the potential by convolution at radius $s$, then pull the average back. Use a smooth radial nonnegative kernel $K$ supported on the unit disk with integral one and bounded below on the half disk. Center boxes meeting mirrors on their intersection, taking invariant neighborhoods and making them small enough to meet just the mirrors through the center. Average the resulting potential over the finite stabilizer using the action in R3190. Equivalently include all reflected charts with the same kernel, reversing one target coordinate if needed for orientation. The averaged potential $Z_s$ has R3190's mirror boundary condition.

Include coordinate densities just once in the masses. In each chart the flux columns are integrated with scalar weight and material transport
$$
 \det D\Phi_s(x)\,s^{-2} K((\Phi_s(x)-\Phi_s(z))/s),\qquad
 A_s(x,z)=D\Phi_s(x)^{-1}D\Phi_s(z).                            \tag{1}
$$
Indeed contract the flux with the oriented area to get the one-form. Change coordinates in its measure derivative, convolve and pull the one-form back. This gives (1), with the world factors unchanged at their sources $z$. The scalar weights are bounded above and below by constants times $s^{-2}$ on balls of suitable radii, in the sense of an upper majorant and a lower minorant. The material transports are bounded.

We have, for each fixed multiplier,
$$
 \sum_C\int_C\zeta J_s-
 \sum_C\int_C\zeta(X-p_C)\cdot(dZ_s\times dZ_s)=o(1).              \tag{2}
$$
Apply Stokes as in R3370. The mirror integrals vanish. It suffices to show that $(Y_s-Z_s)\times(dY_s+dZ_s)$ tends to zero in $L^1$ on the relevant compact set. We give details because both marks may be null.

At $\mu$-almost every fixed source $p$ the two mass fractions have differentiation limits. If both are positive then $\mu(B_{Cs}(p))/s\to0$ for every fixed $C$. Otherwise blow up at $p$ dividing both pushed masses by $s$ as in R3370. The limiting masses are proportional to their sum with these positive fractions. Indeed use differentiation in mean of the Radon–Nikodym densities against $\mu$ and linear growth on every enlarged ball. The limit is nonzero and has two independent zero directional derivatives by the flux equation and independence of the world marks. This contradicts growth at infinity. Thus $|Y_s(x)-Z_s(x)|=o(1)$ for all $x$ within $Cs$ of such a $p$, by the ordinary $L^1$ Poincaré inequality on an enlarged ball applied to $Y$ and the $O(s^{-2})$ density bounds for both averages.

When only one density fraction is positive, project off its world line at $p$. Its projected flux has variation $o(s)$ in such an enlarged ball by continuity, and the other mass is $o(s)$ by differentiation. The same Poincaré estimate gives $o(1)$ for the projected difference of averages. Without projection it gives $O(1)$ everywhere. Inserting (1) and its bounded rotational analogue, integrate first in $x$ for each source $p$. Its world factor is the line used for the projection, up to an immaterial $O(s)$ for smooth frame rotations. The integrated kernel is bounded. Dominated convergence against the source masses proves (2).

## Nearly straight coordinates

On $k<0$ the function $Q=\sqrt{-k}$ is locally Lipschitz, also across seams, by continuity and the finite analytic pieces. At a pole use the initial expression for $k$ after polar cancellations as in R3326. It is smooth on the cylinder down to radius zero, with $k$ constant there. Thus $k_\theta=O(r)$ and $k_r=O(1)$, giving the same conclusion in a regular chart. Use the two forms of R3266,
$$
 d\nu\ \pm Q\,\nu\times dX .
$$
They are continuous of rank one with distinct asymptotic kernels. Their distributional curls are locally bounded by the product rule including on seams. For each use a scalar component bounded away from zero in some direction.

Use the regularization and graph construction of R3266, stopping before the limit. In suitable coordinates write one chosen component as $P\,dx+R\,dy$ with $R>c>0$ and smooth it on a slightly larger box. Its curl remains uniformly bounded. The graphs of $y'=-P/R$ for the smoothed form have derivatives with respect to their initial values bounded above and below by positive constants by the exponential formula in R3266. Thus the differential of the initial-value coordinate is a positive multiple of the smoothed form with multiplier uniformly bounded above and below. Choose the preliminary regularization so fine that both kernel directions are within $s^2$ of the true ones throughout the box. Take the two initial-value coordinates together with the appropriate orientation. On a smaller fixed convex box they are uniformly bi-Lipschitz. Indeed each row is a bounded positive multiple, bounded away from zero, of a covector in a small cone around a fixed one, with independent central covectors. The same bounds and separation hold for averages of these rows along each segment, proving the lower distance bound.

Consequently $A_s(x,z)$ sends each oriented unit asymptotic direction at $z$ to a positive multiple, bounded above and below, of the same oriented branch at $x$, up to $O(s^2)$. Use continuous orientations on the box. Apply the two rows at $z$ and invert at $x$. One row is $O(s^2)$ on the indicated direction, and the other has fixed sign and is bounded away from zero. This also works for each reflected chart even if a reflection interchanges the branches.

There is a further fact needed at mixed pairs. The **whole matrix** $A_s(x,z)$ can be kept as close to identity as desired by first shrinking the box. In the graph formula of R3266 the ratio $R(0,z)/R(x,y)$ is uniformly close to one by continuity and the uniform approximation. The exponent is bounded by a fixed constant times the box diameter. The graph derivatives are therefore as close as desired to their values for the constant center coefficients. This holds for the submersion differentials in fixed smooth coordinates and for each reflected chart. Inverting at the center costs a fixed constant. This choice is local to each box. On $k>0$ use fixed smooth coordinates.

## Absorption without a Hölder estimate

Fix such a box away from the parabolic set $Z$ and denote by $m_s',n_s'$ the scalar averages using the exact weights in (1), averaged also over the incident reflections. In each chamber the mixed coefficient is strictly negative with magnitude bounded below by a positive constant when both signs occur and $s$ is small. This is R3190 at a double center with identity transport, and the small-box choice preserves the sign even for two different reflected charts. At a center missing a sign take a box avoiding that closed projection.

The absolute like coefficient is bounded by a constant times the world angular distance times the area of the two transported material vectors. The world distance is $o(1)$ by continuity on the closed projection. Consider the positive sign.

* At a center where its normal curvature is nonzero, shrink so $m\le C n$ by the normal equation. The integrated like coefficient against the two weights at $x$ thus costs at most $o(1)m_s'n_s'$.
* At a null positive direction the curvature $k$ is negative. Take its nearby asymptotic branch on the box. The distance from a positive direction at $z$ to this branch is at most $C|L(z)|$, since the relevant zero of normal curvature is simple. By (1) and the straightening estimate the area for two positive sources is at most
$$
 C\big(|L(z)|+|L(z')|+s^2\big).
$$
Since $|L|m=|N|n\le Cn$, the resulting bound is
$$
 o(1)m_s'n_s'+Cs^2(m_s')^2.
$$

The negative sign has the same estimate. The integrated squared terms with $s^2$ vanish by linear growth. For every fixed nonnegative Lipschitz weight compactly supported on this box, (2) now gives
$$
 \sum_C\int_C\zeta J_s\le-c\int\zeta m_s'n_s'+o(1),\qquad c>0.   \tag{3}
$$
The constants can depend on the box.

## Local contradiction

Given any compact set off $Z$, fix a smooth cutoff supported off $Z$ equal to one on the compact set. Apply (3) on a fixed subordinate partition of this cutoff. By (1) the negative terms dominate a positive constant times the integrated product of the two ball averages of radius $c_*s$ on the compact set, for some $c_*>0$. These two constants are independent of all subsequent collars.

Use the strip and point weights from the chosen parabolic argument, supported away from this cutoff. For them keep the rotational averages. On the remaining complement use (3) with a finite partition for each fixed choice of collars, dropping the nonpositive terms there. The global sum is $o_s(1)$ by R3190. Thus the upper limit of the product integral on the compact set is bounded by a fixed constant times the vanishing errors of the parabolic argument. Send the collar parameters to zero in its stated order after taking $s$ to zero. The ball product vanishes locally off $Z$ for all radii tending to zero. This gives R3290's exclusion of double mass with both curvatures nonzero and its contradiction on negative-curvature rectangles where R3270 is available. On $Z$ the zero-mass conclusion of the chosen proof is unchanged. R3274 and R3242 finish as in R3370.

This result removes a limiting regularity assumption. It neither estimates the onset of uniform descent nor shows that successive numerical corrections obey the compactness and contact hypotheses.
