# A concrete nonmirror signed-belt input using R1404 and R1405

This note supplies the new physical waist used in the ongoing common-metric shoulder design. It applies the already registered [R1404 SG belt construction](../results/R1404-a-complete-sine-gordon-waist-with-embedded-band-and-normal-neighborhood.md) and [R1405 three-moment waist control](../results/R1405-three-fixed-waist-moments-and-protected-moving-sectors.md); those general results are not new claims here. The reference waist is the explicit one in [R1437](../results/R1437-a-closed-material-map-with-certified-diameter-and-cylindrical-marks.md), defined by weak_variable_cylinder.js with material radius.47, radii of curvature.2/3.5, transition half-width.017 and mixing coefficient.005. The input, strict endpoint noncongruence, quantitative band domain and all original budgets are fixed below. It remains an open-ended band.

## Actual waist and endpoint geometry

Let the reference waist be the R1437 arclength development with material radius 47/100. Write its counterclockwise outward normal as n=(cos φ,sin φ), and T=(-sin φ,cos φ). On .8<φ<1.3 set f=A B_{14,7}((φ-.8)/.5), where B_{14,7}(t)=3432 t^7(1-t)^7. Extend by zero and by π-periodicity. Throughout |A|≤.000006. With primes in φ define
$$\rho_A=\rho_0+f'''+f',\qquad \sigma_A=\sigma_0+f''+f,\qquad \Gamma_A=\Gamma_0+f''T+f'n.$$
Differentiation gives Γ_A'=ρ_A T and σ_A'=ρ_A. The zero extension is C⁶ in f. Outside the two supports both the Cartesian curve and its cumulative arc are the original ones. Thus the total arclength, the material-radius normalization, the two disjoint radius-3.5 arcs and the two R1437 axial intercepts are fixed. The perturbation changes one quadrant and the opposite quadrant. It varies smoothly with A.

The pure weak_asymmetric_true_waist.js reader computes the Bernstein coefficients of (d³/dφ³+d/dφ)B_{14,7} on the supporting interval. It differentiates in physical φ, elevates the third derivative twice to degree 13, adds the first derivative, and subdivides eight times at the dyadic midpoint. The padded interval arithmetic of weak_verified_strip gives the absolute bound 962.181. The increasing original ρ on this support has 0.2096918<ρ<0.2163087, so 0.2<ρ_A<0.223. Consequently 2/7≤κ_A≤5 everywhere for every amplitude. The actual material interval starts above q=.34574688 and ends below .57316931, since f and its derivatives vanish there. In particular the marked clocks q=.3,1.3 and their antipodes have their original positions.

The R1404 periodic sine-Gordon construction and the signed_open_belt proof apply to Γ_A. All estimates in that proof use only the curvature interval, material radius, regular convex waist holonomy and initial vertical transverse vector. They give an embedded |s|≤.11 belt for every A with one metric ds²+.47² cosh²(.43s)dq², and |principal curvature|<5.152. The periodic SG initial labels u_A(φ)=∫₀^φ sqrt(.43²+κ_A²)ρ_A dφ have variable period. Dividing u by its period makes the Duhamel problem a smooth parameter-dependent periodic wave equation on a fixed circle; uniform positive first-form factors and the conserved Euclidean return give a continuous family in the strong spatial-C² topology in the original material coordinates. Take h∈[-.5,.5], A=.000012h, and X_h(s,q)=R_{-h}F_A(s,q+h). All have that same intrinsic metric. The original antipodal-pair estimate at q=.8 gives an endpoint material lower bound greater than .32496169.

The endpoint belt images are noncongruent. In their abstract metric the geodesic equation is s''=r r' q'². A unit-speed closed geodesic cannot have s>0 at a maximum or s<0 at a minimum, so its locus must be the waist. Thus any Euclidean rigid motion taking one belt image onto the other takes their waists onto each other. Strict planar convexity gives each waist the same unique center of central symmetry, and it gives a distinguished exterior normal. Its only open circular arcs of radius 3.5 have their normal midpoints in the directions ±e_y: elsewhere the old density is strictly below 3.5, and the perturbation lies in the interval bounded above by .223. Hence the remaining planar orthogonal part must be diagonal in e_x,e_y. Such a map preserves the support intervals or sends them to the two unperturbed quadrants. In the first case its angle map on those intervals is identity modulo π; in the second case its comparison density is the original one there. At φ=.925 the perturbing (d³/dφ³+d/dφ)B equals 188999811/2097152. The densities with A=+.000006 and A=−.000006 therefore differ under each allowed orthogonal map. Factoring out R_{-h} does not affect this conclusion. On compact belt images, failure of Euclidean congruence gives strictly positive rigid-motion Hausdorff distance by compactness of the orthogonal group and boundedness of any convergent translations.

This argument gives only an open-ended embedded cylinder, including strict geometric endpoint separation. Two positive polar disks and a connecting shoulder with a common metric, all-time thickness for the closed body, and recognition of the distinguished waist or poles in that body are still required.

## Quantitative SG development and physical embedding

Use any of the actual modified waists Γ_A above with arclength $\sigma=.47q$, positive planar curvature $\kappa$ between $2/7$ and $5$, and its simple, strictly convex, closed arclength development $\Gamma_A$ (written $\Gamma$ in this section). This input removes the old open flat cylinder. Set $c=43/100$. The following belt belongs to the new input and has constant curvature $-c^2$ throughout.

Let $du=\sqrt{c^2+\kappa^2}\,d\sigma$. On the resulting periodic $u$ circle solve $\omega_{vv}-\omega_{uu}=-\sin\omega$ with $\omega_0=2\arctan(\kappa/c)$ and $\omega_v=0$ at $v=0$. The Duhamel formula and the global Lipschitz bound for sine give the periodic solution on $|v|\le .1$. Its deviation from the mean of the two translated initial values is at most $v^2/2$. Consequently
$$
\sin(\omega/2)\ge 200/\sqrt{130601}-1/400>.55.
$$
The inequality $\tan(1/400)<1/399$ gives
$$
c\tan(\omega/2)<(5+.43/399)/(1-500/(43\cdot399))<5.152,
\qquad c\cot(\omega/2)<.66 .
$$
In particular $0<\omega<\pi$. R1404's two fundamental forms are regular, with first form $c^{-2}[\cos^2(\omega/2)du^2+\sin^2(\omega/2)dv^2]$ and signed principal curvatures $c\tan(\omega/2),-c\cot(\omega/2)$. Along $v=0$ its $u$ length element is exactly $d\sigma$, and $\omega_v=0$ makes this curve a geodesic. The data $F=\Gamma,e_1=T=\Gamma_\sigma,e_2=e_z,\nu=e_z\times T$ give its entire frame and position, since $T_\sigma=\kappa\nu$. This Euclidean frame and position return around the waist. Flatness of the full Euclidean Gauss–Weingarten connection transports identity holonomy to the other circles and gives one periodic immersion. Every path to $|v|=.1$ has length greater than $.1\cdot .55/.43>1/8$. Thus all normal unit geodesics from the waist exist out to $|s|=1/8$. Their Jacobi lengths have data $(.47,0)$ and satisfy $r''=c^2r$, giving the complete Fermi pullback $ds^2+.47^2\cosh^2(cs)dq^2$. No assertion about the numerical angular interpolant enters this construction.

For injectivity of the physical subbelt $|s|\le .11$, first observe that the plane curve $\Gamma$ has a nearest-point projection $\pi$ on its open radius-$.2$ tubular neighborhood. In its normal angle, the curve at signed offset $\delta$ has radius of curvature $\rho+\delta>0$ and support function $h+\delta$. Each offset is a simple convex curve. The images for distinct offsets are disjoint by strict nesting of their support functions. Existence of a perpendicular nearest point then proves uniqueness. The derivative of the base projection at distance at most $d<.2$ has norm at most $(1-5d)^{-1}$.

Write $U=F_s$, $B=F_q/r$, and let a horizontal subscript denote plane projection. At the waist $U=e_z$ and $B=T$. Along a normal material geodesic $|U_s|<5.152$. On $|s|\le 1/8$, $U_z>1-.645^2/2>.79$, $|U_h|<.645$, and $|F_h-\Gamma(q)|<5.152/(2\cdot64)<.041$. Projecting the straight segment in the plane from $\Gamma(q)$ to $F_h$ bounds the change of base tangent direction by $5\cdot .041/(1-5\cdot .041)<.26$. Also $|B_s|=|m|\le (5.152+.66)/2$, from the two principal curvature bounds, so $\angle(B,T)<.364$ and $|B_z|<.364$. The horizontal tangent at a fixed height $z$ is $r(B_h-U_h B_z/U_z)$. Its scalar product with the tangent $T_\pi$ of the projected base point, divided by $r$, is greater than
$$
1-(.364+.26)^2/2-.645\cdot .364/.79>.50 .
$$
The upper and lower $s=\pm1/8$ circles bracket all heights $|z|\le .11$, since $1/8-5.152^2/(6\cdot 8^3)>.11$. Each such height therefore defines a full circle $s=s(z,q)$, using $U_z>.79$. On that circle the projection to $\Gamma$ is locally orientation preserving and has degree one by homotopy in $z$ to the waist. It is injective. Distinct heights do not intersect. This proves embedding of the subbelt, since every point with $|s|\le.11$ has $|z|\le.11$.

For every phase $h\in[-1/2,1/2]$, the physical maps $R_{-h}F(s,q+h)$ have this same two-dimensional metric and the same embedding conclusion. The two antipodal waist markers at material $q=.8,.8+\pi$ have endpoint radii $|\Gamma(.3)|$ and $|\Gamma(1.3)|$. At any rigid registration the mean of their two squared errors is $|Q-OP|^2+|b|^2$, at least the squared radius difference. The independent 8192-cell arclength brackets give a difference greater than $.32496169$. The preceding nonmirror argument supplies endpoint image noncongruence for the band. Extension to complete polar caps, the whole-sphere common metric and all-time reach still require separate arguments for that same closed body.

## Independent root checks and complete original budgets

The root checked the moving-curve identities, the positive radius bound, fixed arc clocks outside both supports, the variable-period SG reduction, holonomy, quantitative Fermi embedding, the unique closed geodesic argument and the complete remaining orthogonal possibilities. The new construction is an explicit instance of the earlier three-moment method. In particular, a later closed completion must intrinsically identify the relevant waist or use another complete-body noncongruence proof; a belt result cannot be transferred to an unspecified closed surface.

The unchanged eight-subdivision Bernstein interval budget returned supremum 962.1807201818993, base radius interval [0.20969181585898036, 0.21630868394020988], starting clock interval [0.34574688144722765, 0.3457468814473581], and ending clock interval [0.5731693047884673, 0.573169304788634]. Every ordinary imported parent loaded; none was replaced by a stub. Separately, expanding 3432 t^7(1−t)^7 over exact integers, applying 8d³/dt³+2d/dt and evaluating t=1/4 gives exactly 188999811/2097152. This confirms the strict density difference used in the four-case noncongruence argument.

The already completed independent 8192-cell interval mark calculation is retained without rerunning a registered budget: near radius [.587686639417095,.5884000576766376], far radius [.2615741299027941,.262724949312802], material gap>.32496169010429066, sufficient future continuous-D bound1.624808450521445. Both perturbed endpoint markers lie outside the modified support and therefore have exactly these same positions. The pure mark reader is now published beside the actual-waist sources.

The root independently executed all three unchanged original half-period Gauss–Codazzi/Cartesian budgets, amplitude.000006, physical depth.11,24 recorded radial intervals, with the fullπ material half-circle and actual half-turn return. The algorithms enforce no reflection about either planar axis. Every original budget completed naturally in V8; these are not native-run claims.

|angular half-period nodes|radial steps|actual Gram diagnostic|actual sampled C|form C|minimum hoop normal curvature|curvature determinant gap|departure from angular reflection|frame departure|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1024|800|0.00006162932166876235|5.0000000225202905|5|0.2846539864796167|0.05949911011173539|0.042195233288968126|3.896596104668859e-7|
|2048|1600|0.000039042692041309224|6.3701825206282345|5|0.2846702475773353|0.213976937321298|0.04224165458320428|3.8965961191017584e-7|
|4096|3200|0.0000028725035442125267|5.000000000393796|5|0.2846703663029996|0.020941723806253004|0.0422416544660722|3.89659614907778e-7|

The intermediate grid's C6.37018 and larger determinant error are retained. These finite derivatives do not certify the analytic curvature bound or the closed-body error target; the exact SG construction and the proof above supply the stated local theorem. No interval whole-body normal-tube check is claimed. In particular, the finest numerical Gram diagnostic still exceeds1ppm and is not counted as a completed global representation.

### Exact source identities

The two new modules are the actual files from pure packet081e619ee714f72d976a3872745b0874cbfa21aa. The mark reader is from b80a1bc4d3bf51fd2a5ef3e9a1485c9d65cf8eb9. All regular imports used by the root are listed here; existing main parents remain at their original paths.

|path relative to computations/reverse_6b811939/circle_front|UTF-8 bytes|Git blob|
|---|---:|---|
|weak_variable_cylinder.js|3840|8096090441b37c5715486f294f84b183610be466|
|weak_verified_strip.js|10328|6ce95cce54a7ebc46666cc461bc0ff7537be80e0|
|weak_asymmetric_true_waist.js|2006|028690607133f75fbd671c14b69c867869700d2b|
|weak_asymmetric_signed_belt.js|3623|36f132759a8f2cb2fd84f9b28fef8f6424eefd5b|
|coherent_d2_strip.js|1651|1952f0e8fa10df55db95c8875ee61a3f4a69cdb1|
|weak_variable_cold_boundary.js|5511|18ac0b9c33d4028e6a4a96557de5236083998e30|
|explicit_flexible_cap.js|3548|c5fb0a0fb7fa089783117d55f21fb9fd248020dc|
|weak_variable_smooth_radius.js|1572|2cb5fe744de2c3e3c3dae5f957236502e5a7d6d5|
|material.js|2226|3dae1e742b36aeed43f4f2c11417cf76e9ab3b4f|
|hard_prefix.js|1842|d68fa3105c61711428618d4c275f09b63dd90c3e|
|../r389_receiver_core.js|2742|355ca08255b835eff922e124cfc0f035774772ef|
|weak_one_radian_mark.js|719|5e05bb6ea5cc940dd6f04af70b82feea9b9090c8|

The mark reader additionally uses the already reviewed weak_focal_cells.js; its8192-cell result predates this application. The unchanged numerical entry points are `weak_asymmetric_true_waist.bound()` and `weak_asymmetric_signed_belt.run(.000006,Q,steps,.11,24,false)` at the three declared grids. The literal physical algorithms reconstruct their own fields; no generated field or fitted control arrays are stored.

## A sufficient intrinsic marker for a future exact closed realization

Consider the signed belt family proved above on the two sides of a common equatorial waist. Retain on each half a positive-width radial extension of its metric ds²+r(s)²dq², r(s)=.47 cosh(.43s). Retain a strictly positive-curvature polar disk, with a positive-width radial germ as seen from the connecting annulus. Give the entire connecting region 0≤τ≤T the conformal metric exp(2λ)(dτ²+dq²). The scalar τ increases toward the pole. In each of the two open radial end collars λ is exactly the respective specified radial log-radius. Between them impose
$$ \lambda(\tau,q)=L(\tau,q)+b(\tau)\cos(14q). $$
Here L is a real trigonometric polynomial in q of degree at most 12, with C² coefficients in τ. The positive function b on the complete intervening open interval joins zero flatly at both ends. Thus both radial germs and their full jets survive. A specific input uses T=1.08, collar break ratios .02 and .965, z=(τ/T−.02)/.945, and b=0.00025 exp(4−1/[z(1−z)]) on 0<z<1, zero elsewhere. Its remaining L is the fixed three-state joint log-radius, whose controls use only 0,2 and 4. It gives a new whole metric. Neither a coarse solution nor a bound on its Gram error transfers from the previous metric.

For a fixed interior τ suppose that K=C≠0 on an open q arc. The curvature formula gives λ_ττ+λ_qq=−C exp(2λ) there. Both sides have holomorphic extensions on the complex punctured plane under u=exp(iq). The left side is a Laurent polynomial. In the exponent on the right the coefficient of u¹⁴ is b, nonzero. Along a ray on which this leading term has positive real part the right side grows faster than every Laurent polynomial as |u| tends to infinity. The identity theorem extends an identity on the arc to the punctured plane, giving a contradiction. The same argument works for every nonzero constant, without any global analyticity assumption in τ. Nonzero b on every intervening latitude prevents any open patch of curvature identically −.43² there.

Consequently, for this exact closed metric, the open locus on which a neighborhood has constant curvature −.43² has exactly one component. It is the open radial equatorial cylinder up to its two stated collar endpoints. The positive caps and their positive radial germs contribute no points to that locus. Every isometry of a closed realization preserves this component and its waist. Indeed on the cylinder an interior closed geodesic satisfies s''=r r' q'². A positive maximum of s or a negative minimum is impossible on a unit-speed geodesic, and the only possible locus is s=0. The two endpoint waists A=±6·10⁻⁶ of the belt family are not Euclidean congruent, as witnessed by their uniquely labelled antipodal circular arcs and the unequal curvature radii in one normal-angle quadrant. If both endpoint maps are embedded isometric realizations of this exact whole metric and contain the prescribed hard waists, a Euclidean congruence between their images would induce an intrinsic isometry and hence a congruence of these two waist curves. It follows that the two endpoint images have positive rigid-motion Hausdorff distance.

This conclusion is conditional on exact metric realization and embedding. A Gram bound by itself supplies no invariant open set of constant curvature for the actual induced metric of a numerical approximation. The argument gives no closed Gauss solution, finite error estimate, or normal tube. Its specific benefit is that the actual cap eigenvalues, relative material longitude, physical yaw, and axial position may be varied during the exact boundary-value design: endpoint noncongruence already follows from the waist if a genuine solution is obtained.
The root independently checked the curvature equation, Laurent leading coefficient, identity-theorem step and unique-geodesic implication. The real bump is strictly nonzero on the whole open connecting interval. Floating-point evaluation of the supplied reader may underflow near the collar ends; it is a numerical approximation and does not replace the explicit real definition. This new outer-metric condition does not transfer any finite return from the earlier shoulder inputs.
