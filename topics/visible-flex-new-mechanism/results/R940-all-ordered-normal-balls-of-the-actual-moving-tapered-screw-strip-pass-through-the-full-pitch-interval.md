# Rolling at every ordered pair of the moving screw strip

Both signed normal-ball inequalities at radius \(R=143/200\) hold on the entire tapered screw strip for every pitch \(0\le h\le 5/4\). Together with the [independent return annulus and its separation certificate](./R940-a-new-return-annulus-stays-beyond-two-rolling-radii-from-the-entire-exact-screw-strip-for-the-whole-motion.md), this covers every ordered pair in the union of the two positive-width, exactly isometric pieces. For an annulus with boundary these are the normal balls based on its surface normal. The connecting portions of a closed torus have additional ordered pairs and additional first-form constraints.

Let \(w\) have period \(4\pi\), let \(L=(7/10)\sin(w/2)+(2/5)\sin^7(w/2)\), and set \(r_0=12/5+\sin w\), \(E=r_0^2\) and \(K=\cos^2 w+(64/25)\sin^2(w/2)\). The strip uses \(s=F(w)\sigma\) with \(|\sigma|\le7/20\) and the five-site taper from the preceding paper. Its complete extension in real \(s\) has the fixed metric
\[
r_0(w)^2 d(s+L)^2+K(w)dw^2 .
\]
The world immersion, its normal and both principal curvatures extend to this whole cylinder by screw invariance. Completeness follows since the two metric coefficients have positive upper and lower bounds. The corrected focal certificate on this same object gives \((143/200)\max|\kappa|<.95\), hence \(|\kappa|<1/(3/4)\).

## Short paths in the complete extension

Write \(b=3/4\). When an intrinsic path of length at most \(\pi b\) joins the two material points, the complete cylinder has a minimizing geodesic of length \(\ell\le\pi b\). Its world unit tangent turns by at most \(1/b\) per unit arc length. Set \(\gamma=\ell/(2b)\). For every unit vector \(n\perp T(0)\), the initial angle of \(T(0)\) to \(e=\sin\gamma\,T(0)-\cos\gamma\,n\) is \(\pi/2-\gamma\). At time \(t\), its angle to \(e\) is at most \(\pi/2-\gamma+t/b\le\pi\). Integration of \(T(t)\cdot e\ge\sin(\gamma-t/b)\) gives \(\Delta X\cdot e\ge0\). Consequently the projection of the chord perpendicular to \(T(0)\) has norm at most \(|\Delta X|\sin\gamma\). The projection on \(T(\ell/2)\) gives \(|\Delta X|\ge 2b\sin\gamma\). Thus \(2b|N_p\cdot\Delta X|\le |\Delta X|^2\), including the right-angle endpoint by continuity. The path may leave the physical taper. Its sole use is to bound the Euclidean chord and the initial surface normal of the two actual points.

For each pair of angular boxes the checker uses one periodic lift of the angular difference. A straight segment in coordinates \((s+L,w)\) gives the length upper bound
\[
\sqrt{(\sup r_0)^2(\Delta s+\Delta L)^2+(\sup K)(\Delta w)^2}.
\]
The suprema cover the whole chosen angular arc, including both end boxes. An upper bound at most 2.356 suffices.

## The remaining pairs in world coordinates

Write \(X=(r e^{i\omega(s+U)},\zeta+h(s+U))\). The checker restricts the axial difference to \(|\Delta s|\le(7/20)(\sup F_p+\sup F_q)\) and prices it continuously. In the first foot's cylindrical frame the chord and oriented unit normal are
\[
 d=(r_q\cos(\omega u)-r_p,\ r_q\sin(\omega u),\ \Delta\zeta+hu),\quad u=\Delta s+\Delta U,
\qquad N_p=(-\omega r_p\zeta'_p,-h r'_p,\omega r_p r'_p)/\sqrt{E_pK_p}.
\]
Two independent bounds constrain the same axial derivative. The smooth signed polynomial quotient from the focal proof encloses \(\zeta'\) across the double root. Its interval is intersected with the signed square root supplied by
\[
 (\zeta')^2=E(K-(r')^2)/(E-h^2).
\]
The periodic primitive differences enclose \(\Delta\zeta=\int\zeta'\) and \(\Delta U=\Delta L-h\int\zeta'/E\) on one of the two equivalent arcs. The checker accepts positive lower bounds for \(|d|^2-4R^2\), for \(|d|^2-2R|N_p\cdot d|\), or for both \(|d\pm RN_p|^2-R^2\). The angular boxes are ordered. Each end of every actual pair therefore acts as the normal base in the cover.

| Pitch intervals | Angular intervals | Short-path leaves | Other accepted leaves, including empty tapered intervals | Unresolved |
|---:|---:|---:|---:|---:|
| 192, full pitch range | 512 | 153984 | 285678 | 4 |
| 4 subdivisions of the last pitch interval | 1024 | 3996 | 8382 | 0 |

The four outstanding coarse leaves are all in pitch index 191, at the two pairs of angular indices (199,154) and (455,410). The second line independently covers **all** material and axial pairs in that entire pitch interval. Every accepted geometric far test is strict, and the short-path test pays radius \(3/4>143/200\). Compactness and the finite strict margins therefore permit a uniform small increase of the normal-ball radius on this strip. The return annulus already had strict focal, self-pair and mixed-pair margins. The completed material surface still needs the same fixed first form and the required normal-ball radius on the two connecting parts.

[Interval ledger](../computations/20261212-complete-ordered-rolling-cover-on-the-moving-tapered-screw-band.json) · [Reproducible program](../scripts/r940_certify_all_tapered_screw_strip_pairs_in_the_complete_moving_pitch_family.js)
