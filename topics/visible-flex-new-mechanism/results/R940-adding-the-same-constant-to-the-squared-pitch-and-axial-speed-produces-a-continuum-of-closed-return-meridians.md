# Adding the same constant to squared pitch and squared axial speed gives complete moving helicoidal return bands

The revised physical screw has a two-parameter family of return surfaces indexed by its time \(h\in[-.245,1.557]\) and a fixed choice \(0\le\gamma\le4\). For every \(\gamma\), the new surface has a complete periodically closed meridian and its full material metric is independent of time. At corresponding material points its **signed mean curvature** equals the original mean curvature. Its two principal curvatures satisfy \(|\kappa_i|<1/.885\) over the entire two-parameter family. A periodic material shear can be chosen separately for the return band and kept fixed during the motion. This leaves all these assertions valid.

## Physical position, periodic closure and full metric

Use the original functions \(j(w)>0,\ K_m(w)>0\), where the material transverse arc variable is \(d\rho=\sqrt{K_m}\,dw\). Write \(J=j^2,\ u=(dj/d\rho)^2,\ T=h^2,\ Y=\omega(h)^2\). The original embedding on the complete screw parameter cylinder has cylindrical radius \(r=\sqrt{J-T}/\omega\), height \(\zeta+h(s+U)\), and angle \(\omega(s+U)\). Its signed transverse derivative \(\zeta'\) switches smoothly at the verified maximum of \(Ju/[(J-T)]\) and obeys \(\zeta'(w+2\pi)=-\zeta'(w)\). Here and below primes on \(\zeta,U\) denote \(w\) derivatives. The original meridian coefficients are \(2\pi\)-periodic. [Original meridian, interval coefficients and unique frequency](../scripts/r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js)

Define
\[
 J_\gamma=J+\gamma,\qquad h_\gamma=\sqrt{h^2+\gamma},\qquad
 \zeta_\gamma'=\sqrt{1+\gamma/J}\,\zeta',\qquad
 U_\gamma'=L_*'(w)-h_\gamma\zeta_\gamma'/J_\gamma .
\]
Here \(L_*\) is any fixed smooth \(4\pi\)-periodic function. The integral of each new transverse derivative over \(4\pi\) is zero, since its part involving \(\zeta'\) is antiperiodic and \(\int L_*'=0\). Choose continuous integration constants. The actual new position is
\[
 X_\gamma=\bigl(r\cos(\omega(s+U_\gamma)),\
                r\sin(\omega(s+U_\gamma)),\
                \zeta_\gamma+h_\gamma(s+U_\gamma)\bigr).
\]
Its axial squared speed is \(\omega^2r^2+h_\gamma^2=J_\gamma\). Its mixed coefficient is \(J_\gamma L_*'\). Subtracting the squared mixed coefficient divided by \(J_\gamma\) from the transverse coefficient gives
\[
 r'^2+\frac{J_\gamma-h_\gamma^2}{J_\gamma}\zeta_\gamma'^2
 =r'^2+\frac{J-h^2}{J}\zeta'^2=K_m.
\]
Thus its first form \(J_\gamma(ds+L_*'dw)^2+K_mdw^2\) is exact for every \(s,w,h\). For \(\gamma>0\) the return pitch passes smoothly through the time where the original pitch vanishes. At \(\gamma=0\) the positive-root convention gives \(|h|\); this assigns the original positive-pitch geometry to both signs of \(h\), and provides continuous time dependence. The opposite root also works. A longitudinal rescaling and overall spatial scaling produce \(J_*=a^2J+b,\ K_{m,*}=c^2K_m,\ h_*^2=a^2h^2+b,\ \omega_*=a\omega/c\), with \(a,c>0,\ b/a^2=\gamma\).

## Mean curvature and the joint two-sided focal bound

Put \(k=-j_{\rho\rho}/j\), the original Gaussian curvature. The lifted warp satisfies
\[
 u_\gamma=Ju/(J+\gamma),\qquad
 k_\gamma=\frac{Jk}{J+\gamma}-\frac{\gamma u}{(J+\gamma)^2}.
\]
The radial component of the oriented surface normal \(N=(X_s\times X_w)/|X_s\times X_w|\) is \(\omega r\zeta'/\sqrt{JK_m}\). The square-root multiplier in \(\zeta_\gamma'\) preserves this radial normal component pointwise, and \(r\) is unchanged. Hence the normal curvature \(q\) along the screw orbit satisfies \(q_\gamma=Jq/(J+\gamma)\). Its square and the square of the mixed shape-operator entry obey
\[
 q^2=\frac{Y(J-T)-Ju}{J^2},\qquad m^2=\frac{TY}{J^2}.
\]
The first follows either by differentiating the axial helix or by subtracting intrinsic geodesic curvature from its spatial curvature. The mixed entry follows by differentiating its moving radial frame. Gauss' equation gives \(q\,\mathrm{tr}S=k+q^2+m^2\). The numerator on the right scales by \(J/(J+\gamma)\) under the lift, because \(J_\gamma k_\gamma-u_\gamma=Jk-u\). The signed trace is therefore unchanged where \(q\ne0\), and at the isolated turning latitudes by continuity.

The calculation uses the previously verified bound \(|\kappa_i|<1/.92\) on the original physical input. It implies \(|\mathrm{tr}S|\le k_0+k/k_0\), \(k_0=1/.92\). Away from a zero of \(D=Y(J-T)-Ju\), one also has the exact identity
\[
       (\mathrm{tr}S)^2=(Jk-u+Y)^2/D .
\]
For each \((w,h)\) cell the evaluator encloses \(k_\gamma\) over 32 closed subintervals of \([0,4]\). With \(c=1/.885\), it verifies \(k_\gamma<c^2\) and \(|\mathrm{tr}S|<c+k_\gamma/c\), either using the old wall or using the displayed identity where the directed lower bound of \(D\) is positive. The latter two inequalities are equivalent to both principal curvatures lying in \((-c,c)\). All combinations of \(w\in[-\pi,\pi]\) and \(T\in[0,1.557^2]\) are covered, including \(T=0\); the other half of the physical meridian has the same squared trace and Gaussian curvature. Increasing \(T\) increases the maximum defining \(Y\), which gives directed endpoint bounds on each time cell.

The run visited **527,754** cells, closing **50,648** by the transferred trace bound and **213,741** by the direct expression, with **zero** unresolved cells. D independently replayed the full directed test, including the original frequency computation. C independently checked the signed trace and the zero-turn continuation. The base input blob is `2bc919093bba73b198cb544d000a2d9ac776a414`. This focal proof applies to the full screw extension and all its restricted open strips. A proposed return on a thick closed surface must additionally control distant feet, initial diameter, orientation and its physical joints. [Reproducible script](../scripts/r940_price_a_continuum_of_closed_meridians_after_adding_the_same_constant_to_the_metric_and_squared_pitch.js)

## Matching the full area-weighted mean-curvature distribution on two distinct bands

At each \(w\) choose a fixed physical screw-coordinate width \(b(w)>0\) for the original strip, and give the lifted strip width \(b(w)\sqrt{J(w)/(J(w)+\gamma)}\). Material points may be paired by copying the relative axial coordinate within their respective intervals. Each strip has a fixed smooth material domain over time. All the local invariants above are independent of the axial coordinate. Since the area elements before tapering are respectively \(\sqrt{JK_m}\,ds\,dw\) and \(\sqrt{(J+\gamma)K_m}\,ds\,dw\), for any bounded Borel function \(F\) the two true integrals of \(F(w,H)\) agree at each time. In particular, at each latitude the two bands contribute equal area and equal integrated mean curvature in the displayed orientations. A closure in which the two displayed normals have opposite outward signs would cancel their two contributions to the signed total mean curvature. The finite-placement calculations use their own widths and outward signs.

## A framed Hopf link in a true initial rigid placement

Take \(\gamma=1/4\) on the lifted band, positive \(h_\gamma\), and original initial pitch \(-.245\). Place the entire return by the first rational quaternion and translation in the [two physical placements](../computations/20261213-two-physical-helicoidal-meridians-in-a-common-directed-initial-placement.json). Its material shear has constant multiplier .59 on the old periodic primitive and adds the six sine/cosine pairs in the same data. These are actual surface changes and rigid placements. No motion of the original band is used to fit the link.

Orient both central circles by increasing \(w\). They form a **Hopf link with linking number \(-1\)**. Both actual strip framings have self-linking number \(-1\). In particular a smooth closed embedded torus contains positive-width parts of both entire initial bands. This conclusion permits prescribing which of the two available normal signs is outward separately on each band, provided the transverse and longitudinal material orientations are chosen consistently.

Project parallel to \(n=(3,5,0)\). On each of 1,024 closed material cells, the evaluator encloses the projected position and its derivative using 131,072 meridian integration cells. It joins rational representatives of the actual endpoint positions by straight segments. For each component and each pair of intervals either the expanded projected boxes are disjoint, or one projected coordinate is strictly monotone on the connecting parameter arc, for both the exact curve and the linear interpolation. This includes a derivative check on each individual interval. Consequently both projected curves are Jordan curves throughout the straight homotopy to their respective polygons. The two components' swept **three-dimensional** boxes are disjoint for all cross pairs.

In the integer projection coordinates \((5x-3y,z,3x+5y)\), exact segment arithmetic for the two oriented polygons gives two crossings. Zero-based cell pairs are \((431,752)\) and \((820,572)\). Both signs are \(-1\) after correcting the orientation of the projected frame. There are no degenerate crossings. This two-crossing diagram with individually simple components represents the negative Hopf link.

To compute each strip's framing, let \(T=X_w,\ N=(X_s\times X_w)/|X_s\times X_w|\). The projection-plane transverse field \(n\times T\) supplies a zero-linking reference because the projection is Jordan. In its oriented normal frame the winding of the actual \(N\) equals the winding of
\[
                 (N\cdot(n\times T),\ N\cdot n).
\]
The conversion to an orthonormal frame multiplies each coordinate by a positive factor. Each interval box for this two-vector and its endpoint polygon avoids the origin. The two integer windings are both \(-1\).

Two parallel oriented \((1,-1)\) curves on a standard embedded torus have precisely this oriented Hopf link and these two torus framings. An ambient isotopy of the core link followed by framed tubular-neighborhood identification matches the two actual transverse strips on sufficiently small positive widths. A fixed half-turn in either normal plane can adjust the designated side without changing its integer framing. Isotopy extension therefore gives the stated initial torus. If the retained compact wider bands are already known embedded and mutually disjoint, shrinking the transverse parameter of each, applying the narrow-band result, and extending the inverse shrink by ambient isotopy recovers those wider bands as well. This topological construction gives no numerical lower bound for the reach of the rest of that torus. C and D independently checked the framed-link implication and the orientation convention. [Directed geometry and exact crossings](../scripts/r940_verify_a_negative_hopf_link_and_the_two_surface_framings_for_the_real_screw_and_its_lifted_return.js)

## One closed torus carries both complete flexible bands throughout the motion

For the first pair of placements in the [physical data](../computations/20261213-two-physical-helicoidal-meridians-in-a-common-directed-initial-placement.json), keep the full axial material intervals $[-.046,.046]$ and $[-.003,.003]$. Their respective pitches are $h$ and $\sqrt{h^2+1/4}$, with $-.245\le h\le1.557$. Interpolate the 37 stored rigid placements of the second band by linear translation and homogeneous quaternion interpolation between neighboring controls. This defines a physical embedding of the disjoint union at every time. The initial diameter of the union is **below 8.265**. Each entire band has its own fixed exact metric on its fixed material interval and complete meridian.

The [directed separation code](../scripts/r940_separate_two_complete_flexible_screw_meridians_at_every_time_and_bound_their_initial_diameter.js) at e96d91af72624bfad3867328a98e61082184488e uses rectangular enclosures of world positions. It integrates the signed meridian height rates and angular corrections over 4,096 meridian cells, with 512 material interval boxes for the world positions. On the last two time spans it uses 16,384 and 1,024 cells respectively. It bounds the frequency and its turning latitude at both ends of the interval in $|h|$, splitting the case in which the interval contains zero. It includes every axial material value in the corresponding interval. For a pair on distinct bands it proves disjointness of at least one world-coordinate interval after the true rigid motion. For two points on the same band it can also separate squared radial coordinates or bound their intrinsic distance from above. For that last test use $(s+L(w),w)$, respectively $(s+L_*(w),w)$, and a linear segment in these coordinates on the complete immersed screw. The displacement of the shear primitive is bounded both by the difference of its interval values and by its derivative times the wrapped meridian separation. Periodicity permits either meridian lift. The complete screw metric is uniformly equivalent to a product metric and has a minimizing geodesic between the two chosen points. Its principal curvatures have absolute value below $1/.885$. A unit-speed geodesic of positive length below $\pi(.885)$ has nonzero space chord, by integration of its tangent along the direction of the midpoint tangent. Thus this test works even if the comparison path extends past an end of the retained band. All 36 closed time spans pass these tests. Applying the directed coordinate bounds to every pair at the initial time gives diameter at most 8.264212530403.

The framed-link construction above now gives a closed embedded torus containing the **entire** initial ribbons. Let $K$ be their convex hull and $\delta>0$. Enclose $K$ by a smooth strictly convex domain whose closure lies in $K+B_\delta$. From an interior point, reparameterize the rays radially by a smooth strictly increasing bounded map equal to the identity on a smaller convex neighborhood of $K$. This embeds space into that domain and fixes the two bands, with their full surface jets. The image of the completing torus has initial diameter below $8.265+2\delta$. Choose $\delta$ sufficiently small to obtain **$D_0<8.266$**. All-time separation gives an isotopy of the two compact annuli. Ambient isotopy extension carries this initial completing torus along them. Apply the extension on the finitely many smooth time intervals and join them continuously in the spatial $C^2$ topology. Equivalently one can thicken the annular collars by compactness before extending. The resulting family of closed embeddings has a uniform positive reach by compactness in $C^2$.

The original-band cloud certificates give endpoint material witnesses greater than 2.86771522 and 2.92508282. They remain on this torus, so both exceed $.3469D_0$. The strict inequalities persist on a terminal time interval. Here $h/\omega$ varies strictly; the [area-packing rule](R940-an-area-packing-rule-for-unmarked-motion-with-arbitrarily-thin-screw-data.md) applies using the finite area of this particular initial completed torus and the common positive area of any compact subband. At some time in that interval the unmarked rigid Hausdorff gap is positive as well. A smooth static metric can be extended from the two disjoint annuli to the whole material torus, giving exact equality with the moving physical metrics on the two annuli. What remains is an extension on the two complementary annuli with the required metric accuracy and the numerical reach $D_0/10$ on that same closed movie. The positive reach provided by isotopy extension has no such numerical estimate.
