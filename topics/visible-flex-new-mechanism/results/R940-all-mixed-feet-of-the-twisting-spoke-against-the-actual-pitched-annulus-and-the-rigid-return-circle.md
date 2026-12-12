# All mixed normal balls along the true spoke

Take the screw annulus of `3433ec72` and the return and straight spoke in the limiting moving frame of `dd65223a`. Radius \(R=.700\) works for every ordered pair consisting of a point of the spoke core and a point of either the full old annulus or the new return core, with the normals specified in the construction. Distinct points have strict inequalities. At each of the two common ends the proof gives a positive normalized quadratic margin as both feet approach that end. The normal of the spoke rotates about its straight direction \(D\) and is everywhere perpendicular to it, so the spoke against itself has zero normal numerator. Combined with `5608f0ef` this settles all mixed core contacts for the whole pitch interval. It includes self-contact for the old positive-width annulus. Extending the result to the actual positive-width connected sheet and filling the rest of the closed surface require separate arguments.

## A normalized ordered test at a meeting point

At the boundary station \(p\) put \(\rho=\max(2.4(s-s_p),2|w-w_p|)\). Use a straight material segment from \(p\) to \(q\), with increment \(\rho d\), on the analytically continued screw. In the chosen neighborhood the taper is exactly \(1/5\), so \(s\ge s_p=-.07\). All normals below use the orientation equal to the outlet normal \(N_0\) at \(p\). Define
\[
 U=\int_0^1 dX\,d,\quad W=\int_0^1 dN\,d,\quad
 V_0=\int_0^1(1-u)N_0\cdot d^2X[d,d]\,du,\quad
 V_1=\int_0^1u N(q)\cdot d^2X[d,d]\,du .
\]
Here the jets in the integrands are taken along that same segment. For the physical spoke point \(\lambda D\) let \(t=\lambda/\rho\). Write its normal as \(aN_0+\sin\phi\,J\), with fixed unit \(J\perp N_0,D\) in this frame, and put \(c=\sin\phi/\lambda\), using zero on the initial flat segment. The divided squared separation is \(|U-tD|^2\). Up to the choice of overall sign the two normal numerators divided by \(\rho^2\) are \(V_1+tW\cdot D\) and \(aV_0+ctJ\cdot U\). The identities follow by integrating the two first derivatives from their respective endpoints, where the appropriate normal is perpendicular to the derivative.

For an interval of allowed \(t\), each of the two signs gives a quadratic. If its numerator is \(C+tB\), the lower bound comes from minimizing \(t^2-2t(U\cdot D\pm RB)+|U|^2\mp2RC\). The center is clipped to the actual interval, using its upper endpoint enclosure for a rigorous lower polynomial when \(t\ge0\). This avoids dividing a computed normal numerator by a small measured chord. The same derivation applies at the circle join, using signed angle as the material coordinate and direction \(-D\) from its endpoint.

The near calculation covers \(\rho\le3/8\) and every spoke coordinate, using the actual first and second meridian derivatives on that chart. Bounding all normalized directions costs three interval sides, because the first coordinate is nonnegative. In the far calculation the near shortcut has strict smaller cutoffs on both coordinates. Every remaining pair is enclosed using the physical vectors, either by a separation above \(2R\) or by both direct normal-dot tests. The old angular primitive quadrature uses the integrated slope-width correction of `5608f0ef`.

| Cover | Coarse accepted | Refined accepted | Final unresolved |
|---|---:|---:|---:|
| Old annulus and spoke, normalized near cells | 15,217 | 29,568 | 0 |
| Old annulus and spoke, direct ordinary cells | 747,483 | 1,018,742 | 0 |
| Return circle and spoke | 30 normalized angular cells and 4,574 direct cells | — | 0 |

Eleven full coarse pitch intervals were revisited in the near cover and 43 in the direct cover. The lower normalized margins on the two near passes were respectively \(>.00055\) and \(>.04932\). At the rigid return endpoint the corresponding margin exceeds .55479. The final enclosure concerns the circular normal field before it is replaced very near the joining point by the straight extrusion of the circle; the change in its derivative at the common point needs the local joining estimate. The complete list of refined intervals and code are attached to this result.