# Directed physical positions, normals and interpolation errors on the entire nonreal disk

The native world surface at \(0\le P\le4\) has been transported on all 257 radial stations and 1024 periodic angular rays. The actual stored world vector balls have radii at most \(1.569\,10^{-5}\) for position and \(9.27\,10^{-6}\) for normal. For either signed tangent center \(A=X\pm0.88N\), the point-error radius is at most \(2.385\,10^{-5}\). Relative to the **true** four vertices of each material rectangle, the continuous center has distance at most \(1.5703\,10^{-4}\) from its bilinear barycenter. The associated four-point probability has conditional variance at most \(3.8309\,10^{-4}\). These bounds concern the complete native disk. The extra nonradial shoulder has a different evolution.

## Enclosing three-dimensional transport

Keep \(Z=P_s^2\), \(v=Z^{-1/2}\), \(w=(1-\kappa P^2)^{-1/2}\) and the native complex coefficient \(b\), with \(\kappa=1/10+i/25\). Along a ray, the axial angular velocity of its orthogonal frame in radial coordinates is
\[
 \omega(P)=\big(\operatorname{Im}(bv e^{2iu}),\operatorname{Re}(bw v e^{2iu}),0\big).
\]
The radial complex ODE and the removable regular pole use the analytic bounds of the previous directed donor calculation. We enclose \(v,bv,bwv\), their radial derivatives through order two, and \(B=\|S\|\). The finest upper bound for \(B\) on the full domain is 1.00010042. The first interval uses the regular variable \(P^2\). All subsequent radial state enclosures use the endpoint Taylor remainder on a Picard box, then a midpoint state on each even group of steps. Norm bounds use upper bounds of absolute values before squaring.

Here is the second-order rotation estimate. Let the stored constant angular velocity be \(\bar\omega\), differing from the true midpoint value by at most \(e\). Let \(B_0,B_1,B_2\) bound the norms of the velocity and its first and second derivatives over a group of width \(h\), and increase \(B_0\) if necessary to bound \(|\bar\omega|\). Variation of constants expresses the difference of the endpoint rotations as an integral of the velocity error, multiplied by orthogonal matrices on either side. Replacing those matrices by their initial or final identities costs at most \(h^2B_0(e+hB_1/2)\). The integrated error has norm at most \(he+h^3B_2/24\) by the symmetric midpoint remainder. The explicit unit-quaternion step rotates by \(4\arctan(h|\bar\omega|/4)\), with an additional angular error at most \((h|\bar\omega|)^3/48\). Operator errors accumulate additively since both factors are orthogonal. For \(X_P=vT\) the endpoint trapezoid has integral error at most
\[
 \frac {h^3}{12}\left(\|v''\|+2\|v'\|B_0+\|v\|(B_1+B_0^2)\right).
\]
The errors of the two endpoint tangent frames and the two recorded values of \(v\) are added separately. The first polar group uses a first-order bound with its full interval velocity. The true angular symmetries transport each computed quadrant to the others. An odd quarter-turn reverses the ambient orientation, and therefore acts on the normal with one additional minus sign. All finalized coordinates and Euclidean error radii are stored as integers in units of \(10^{-8}\).

## Center interpolation

With \(T=X_s,E=X_u/P\) and positive convention \(II=N\cdot D^2 X\), the center \(A=X-RN\) satisfies
\[
 A_P=v[(1+Rn)T+RmE],\qquad A_u=P[RmT+(1+Rk)E].
\]
The opposite sign uses \(R\mapsto-R\). Differentiate with \(T_P=vnN,\ E_P=vmN,\ T_u=P_sE+PmN,\ E_u=-P_sT+PkN\). The source bounds \(|\partial_P n|\le|(bw)'|\), \(|\partial_P m|\le|b'|\), \(|\partial_u m|\le2|b|\) and \(|\partial_u k|\le2|b/w|\) give the recorded upper bounds on \(|A_P|,|A_u|,|A_{PP}|,|A_{uu}|\). If the rectangle has widths \(h_P,h_u\), applying the usual one-dimensional linear interpolation remainder twice gives an error bounded by \((h_P^2\|A_{PP}\|+h_u^2\|A_{uu}\|)/8\). The two independent Bernoulli choices of rectangle endpoints give variance bounded by \((h_P^2\|A_P\|^2+h_u^2\|A_u\|^2)/4\), by successive conditional variance and Jensen's inequality. The complete table retains per-radial-bin bounds and the actual pointwise position and normal error radii.

The file belongs to the **257-by-1024 source bank**. Its interpolation error cannot be assigned to the coarser 17,507-site finite skin in a separate calculation. For a transfer to that other set one must prove the actual matching cover or recompute the all-space criterion with the new sites.

Run 47759615833, job 146430795531, science 16.364603381 seconds. Source blob 4eced804f8bbd31955f724f8873892c24e3935b4, configuration 0322341656d4784e0ff2331f642a1d7b59723fdd. The initial attempt encountered an indeterminate norm enclosure while converting a derivative bound to an outward integer; that attempt did not produce the source bank. The completed run computes the norms from upper endpoints. Artifact 16032744711, 5739680 bytes, SHA-256 44f86b9686c6b5c436cda11dd20b446a49190809d08dd4ddb5f0059ec9e9515f.
