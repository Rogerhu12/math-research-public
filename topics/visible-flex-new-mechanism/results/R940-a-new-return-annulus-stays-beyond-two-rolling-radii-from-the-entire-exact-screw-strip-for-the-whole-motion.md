# Two exact torus bands remain more than two rolling radii apart for the complete motion

A changed initial screw strip and a separately moving circular return annulus have a strictly positive all-time separation beyond 1.430, twice the test radius 0.715. Every mixed ordered normal-ball test between the two positive-width pieces holds at every time. The initial union has diameter below 7.15, and a genuine final mixed chord exceeds 7.75520882. The two retained marked discrepancies exceed 2.37932834. The ambiently completed moving torus can therefore have both marked discrepancies above 0.3327D_0, and unmarked displacement above 0.30260 in absolute units, or 0.04232D_0. Its static first form is exact on both positive-width components. The curvature and rolling of the connecting annuli and their full first forms still require a construction.

## Tapered but exactly isometric old piece

Start with the [widened closed-transverse screw strip](./R940-an-exact-screw-band-can-be-widened-at-its-two-crossing-strands-and-an-oblique-return-ribbon-has-six-independent-rigid-controls-in-each-gap.md). Write (x=72w/(4\pi)) modulo 36 and use periodic angular distance (d_j(x)) to (j\in\{6,9,10,11,26\}). Put

    t_j = clamp((d_j−7/25)/3,0,1),    S(t)=10t³−15t⁴+6t⁵,
    F(w)=1−(4/5)∏ S(t_j),             s=F(w)σ,   |σ|≤7/20.

This C² positive taper is constant near every cut in the periodic distance function. Its first form is the same static tensor pulled back by this one fixed material map. Every foot of the original two signed witnesses and the initial diameter-lower-bound pair lies in a plateau F=1. At the initial time the complete *untapered* old piece passes both ordered rolling signs at R=.730. A meridional interval cover closes 49,932 off-diagonal pairs and 1,904 local graph pairs. The radial and normal angular Lipschitz bounds in this wider screw chart are respectively 3.1 and 3.6. The planar meridional curvature factor at .730 is below .907922. Restriction transfers these tests to the tapered old piece.

## Return placement and entire two-way separation

The new circle has radius 53/25. In the cylindrical world frame rotated by the actual old azimuth at w=2π and translated vertically by its actual height use the 33 integer rows in the data. Each row specifies the three center coordinates and a nonzero axis vector with denominator one million. Interpolate both linearly in pitch between (h_j=5j/128), and normalize the axis. A continuous proper frame with that axis exists over the whole time interval. Attach the prescribed twisted normal (n=e\cos\beta+t\sin\beta) and ruling (L=T\times n+T/16), where (T=e'(u)). This full return band moves rigidly, so its complete positive-width material metric is fixed. Its focal fraction at radius .715 on the center circle is below .859719, and its own distinct center-circle pairs satisfy the rolling inequality with radius 2.12. Strict focal and off-diagonal margins therefore persist on a common small width. For further true shape freedom the six compact controls of the preceding paper have determinant in [.1635335085,.1635338363] for this circle and a true uniform signed control interval containing (−.62993294,1.57301881).

For every old point x let (D=x-O), with O the return center and t its unit axis. The squared closest distance to the whole return circle is

    (D·t)² + (|D×t|−53/25)².

The farthest distance changes the minus to a plus. The checker uses both meridional routes from w=2π (the primitives close), adds the exact angular shift (2/5)sin⁷(w/2), and encloses the complete positive and negative σ intervals. The world speed with respect to the original s is exactly the original radius (2.4+\sin w). This pays the last axial subdivision error. A smaller upper aperture is used only when the true taper is bounded on that entire cell. The rational pose interpolants are enclosed before normalizing the axis.

| Pitch/material resolutions | Blocks checked | Passed leaves | Unresolved leaves before refinement |
|---|---:|---:|---:|
| 256 / 1,024 | 32 | 1,071,301 | 592,973 |
| 512 / 2,048 | 20 | 2,647,033 | 233,957 |
| 1,024 / 4,096 | 6 | 2,370,954 | 31,816 |
| 2,048 / 8,192 | 1 | 1,053,866 | 0 |

The first refinement covers complete failed blocks, and the subsequent refinements cover every pitch interval with any failed cell. Consequently some passed leaves are counted at two resolutions. The last block covers pitch indices 2016 through 2047. Every retained terminal lower bound strictly exceeds 1.430. Compactness then supplies a single positive width on the return annulus for which all cross-piece distances still exceed 1.430. In particular a short two-leg path forced by two initial sub-diameter chords to the return circle cannot occur as it did for the former placement.

At h=0 direct interval evaluation yields a largest initial mixed chord below 7.139993 and a smallest one above 1.4307157. Old-old diameter is below 6.976110, circle-circle diameter is 4.24. The return spanning disk has exactly one transverse crossing of the initial old middle loop, in angular cell 2622/8192. Together with the old unknotted diagram, unchanged by this widening, and the equal framings −1 this is the framed Hopf link. Shrinking the two embedded annuli to their framed cores at the level of ambient isotopy and reversing this shrinking on a standard torus gives an embedded initial torus containing both complete pieces. Ambient isotopy extends the prescribed film of the two disjoint annuli. Compress the remaining initial surface within a small convex enlargement of the pieces as in the preceding placement result to ensure (D_0<7.15). The real old foot (w/(4\pi)=111/128,s=0) at h=1.25 has a chord to the new circle in [7.755208823,7.768952949]. This proves the claimed unmarked and signed bounds on the completed torus. Compression is used only for the initial diameter.

## Curvature on the whole genuine screw family

Let (x=-\tan(w/2)), (B=1+x²,P=12B-10x,D=P²-25h²B²), (M=25(1-x²)²+64x²B). The maximum condition in the screw construction makes the degree-eight polynomial

    ω² D M − 25 P² (1−x²)²

divisible by ((x-x_*)²), including at h=0. The derivative and value vanish exactly at the certified maximizer. Take the homogeneous degree-six quotient Q at ((-\sin(w/2),\cos(w/2))). Synthetic division with the enclosing values of (x_*,\omega) avoids division by a vanishing meridional slope. With (p=12+5\sin w) the signed smooth axial derivative becomes

    ζ′ = [p/(5ω(p²−25h²))] [sin(w/2)+x* cos(w/2)] √Q.

The checker differentiates this expression in w. The first 196,608 (pitch, transverse coordinate) cells give Q>949.78. The second half of the transverse circle follows by the exact sign symmetry. In the ((\tau=s+U,w)) chart the immersion is ((r\cos\omega\tau,r\sin\omega\tau,\zeta+h\tau)). The metric entries are (E=\omega²r²+h²,F=h\zeta',G=r'²+\zeta'²). For (q=\omega r, D_a=\sqrt{EK}), the three second-form entries are

    ( ω q² ζ′ , −hωr′² , q(r′ζ″−ζ′r″) ) / D_a.

The Gaussian curvature follows directly from (E=(2.4+\sin w)²) and the common transverse K. Enclose the trace and use the two real characteristic roots. Over the complete surface family, both signs at R=.715 obey R|κ|<.950000. **Correction to the first version.** For an interval [l,u], the absolute upper endpoint of the trace is max(−l,u). The original trace code used the other endpoints. All two-piece distance, diameter and topology tests were independent of that helper. Applying the corrected trace bound to the complete original set of cells, then subdividing only failed cells in both material and pitch, gives the following exact proof of the .95 focal window.

| Pitch resolution | Transverse resolution | Checked cells | Requiring fine subdivision |
|---:|---:|---:|---:|
| 192 | 2,048 | 196,608 | 23,821 |
| 384 | 4,096 | 95,284 | 25,026 |
| 768 | 8,192 | 100,104 | 8,953 |
| 1,536 | 16,384 | 35,812 | 0 |

Every failed parent contributes four children. The maximum over all accepted leaves is .949999581240 (rounded up). At the final level the maximum is .949897119990 (rounded up).

Purely local bounds also apply to the complete continuation in real s. For two material points joined in that continuation by a path of length at most (\pi R/2), take an intrinsic shortest geodesic of length ℓ. Its world curvature is at most 1/R. Schur's chord bound and the initial normal projection bound give

    |ΔX| ≥ 2R sin(ℓ/(2R)),    |N₀·ΔX| ≤ R(1−cos(ℓ/R)),

so both rolling signs hold for these pairs. The near-pair gate extends to any ℓ≤πR. Write α=ℓ/(2R). For every unit n orthogonal to the starting tangent T₀, the projection of the unit tangent at τ on sin(α)T₀−cos(α)n is at least sin(α−τ/R), since τ/R≤π/2+α. Integrating gives zero on the right and bounds the transverse chord by sin(α) times its length. Projection on the midpoint tangent gives the required chord lower bound directly. Thus only pairs outside this longer intrinsic window need explicit nonlocal testing.

All remaining old-old nonlocal pairs still need verification for positive pitches. This construction has not certified reach (D_0/10) or the global fixed metric on the two connecting parts of the closed torus.

[Poses and complete interval results](../computations/20261212-tapered-screw-and-independent-return-full-time-distance-and-two-focal-receipts.json) · [Reproducible checker](../scripts/r940_enclose_the_complete_motion_of_two_separately_realized_torus_bands_beyond_the_full_double_radius.js)
