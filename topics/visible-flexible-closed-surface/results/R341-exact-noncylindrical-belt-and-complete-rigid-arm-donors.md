# R341　非圆柱精确等距母带上的两个完整刚性肩足迹

**Theorem.** There is a two-boundary annulus with the two complete R317/R319 arms installed, all their old material points at their original spatial positions at every phase, and all-phase reach at least .115. Its unperforated mother is an embedded C² family. The unmodified part has exactly the metric
\[
 ds^2+f(s)^2du^2,\qquad f(s)=1+s^4/100,\qquad |s|\le 2/5 .
\]
Thus the meridian need not contain an open cylindrical interval even at the arm roots. The two modified material regions undergo exact (different) rigid motions, so the whole family has one time-independent metric. Both entire exterior rims have open collars with this same rotational metric and the true Cauchy traces. The diameter budgets of R317 hold on this material belt. The whole-closed-kernel boundary matching is a separate problem.

## The closed inlet and both propagation cones

Set U=π/3, k=.63, V=.585. Let S be the C² quintic smoothstep extended constantly on either side and S[a,b](v)=S((v−a)/(b−a)). In the low half-sector define
\[
 r= .16+(1/k-.16)(1-S[.585,.593])
 +b S[.593,.608](1-S[.750,.765])+c S[.900,.930].
\]
Prescribe the exact R321 moments ∫r=U and ∫r(sin v+cot U cos v)=A*, with R317's true low-axis radius. The determinant is in (.0015591,.0015592), b in (.01721828,.01721830), c in (.27430187,.27430189). The supporting integral computations use the smoothstep polynomial on its actual three subintervals, the trigonometric weight Taylor series to order 27 there, and a remainder below 2 length^28/28! in the normalized integral. Positive coefficients and disjoint bump supports give .16≤r≤1/k. The usual reflection construction gives a closed C² curvature-radius function of true arclength and the exact same A*, k and two arm-frame centers as R321. The high-axis radius B=∫r cos(v)/sin U lies between sin(V)/(k sin U)>.9029 and U/sin U. The six symmetric radii and strict convexity give |γ|≤U/(sin U cos(π/6))<1.397 and γ·N≥.9029 cos(π/6).

Use the periodic R328 Cauchy problem from (γ,0), X_s=e_z, then reflect in z=0 for s<0. Its proof applies verbatim to this positive C² r, with μ=√(.12) s/√f on the upper half and μ increasing. The simultaneous w bounds are .16≤w≤M=f/√(k²−f'²)<1.589 by the R333 scalar inequality. R328's regularization, derivative estimates, periodic frame reconstruction and uniqueness therefore apply throughout [0,.4]. At zero the two-jet agrees with its reflection including X_ss=X_su=0. The unmodified part has |κ|≤max(1/.16,μ²M)≤6.25. Its horizontal offset from γ is at most d_r=(f(.4)−1)/k<.000407, upward height differs from s by d_z<.00000331, and X_s,z>0.99999. The R333 frame estimates give vertical normal component ≤f'(.4)/k and tangential normal component ≤∫μ.

A constant inlet arc is an exact rigidly moving **two-dimensional** domain. In that arc the comparison surface is the rotation patch about the original curvature center C_i:
\[
 Y=C_i+[f(s)/k]N(k(u-iP))+Z(s)e_z,\quad
 Z(0)=0,\quad Z'=\sqrt{1-(f'/k)^2}.
\]
Here angular origins include the fixed original registration; Y(0) and its frame coincide with the original circle. The patch is an isometric immersion for the prescribed f, and its Codazzi data are the smooth spatially uniform solution with m=0, n=kZ'/f, hence w_+=w_-=f/(kZ'). Compare both solutions in |u−iP|≤V/k−T(s), where T'=μ/√(k²−f'²) dominates the characteristic speeds of **both** solutions. Each backward characteristic stays in this domain. On [δ,s], the sup difference satisfies R328's coupled maximum principle with linear rate independent of δ: the d=μ'/(2μ) term is dissipative and the remaining smooth sources and the speed difference times an angular derivative are uniformly Lipschitz. The supremum at δ tends to zero as δ→0 since both limits are the same constant data there. This proves the true equality on the entire cone. The radial frame ODE gives equality of frame and position as well since the cone shrinks with s. Both lower/upper rims and the entire phase interval use this same argument.

Retain the old material centers .575+iP (with the old angular registration shift if used). T(.4)≤√(.12)(.4)²/[2√(k²−f'(.4)²)]<.043989. For every η∈[0,1.15], the distance of the translated center from the axis of the initial arc is ≤.575. With physical tangent coordinate x=(f/k)sin(kδu), horizontal halfwidth at least sin(V−k(.575+T(.4)))/k>.30762 remains. This includes every x∈[−.300,.300], every |s|≤.4, both shoulders and all phases. In each moving frame ξ=(x,z) are phase-independent material coordinates, z=Z(s) with its reflected extension. The exact local motion is rotation through η of a rotation through −kη about the fixed curvature center. It is the same spatial rigid motion as in R317/R319, throughout this two-dimensional rectangle.

## Fixed surgery and all local geometry

In each moving chart the original bare cylinder has normal height h(x)=√(k^−2−x²)−1/k. The curved patch is h+Δ, where
\[
 \Delta(x,z)=\sqrt{(f(s(z))/k)^2-x^2}-\sqrt{k^{-2}-x^2}.
\]
Let H_old=h+G((.335−|z|)/.100)(hbar−h) be exactly R319's graph, extended with hbar=h beyond .270. Let C_x=1−S[.270,.300](|x|) and C_z=1−S[.348,.395](|z|). Replace the true curved graph by
\[
 H=H_{old}+(1-C_x C_z)\Delta .
\]
It equals the exact R319 graph on its full |x|≤.270, |z|≤.348 rectangle. It equals the exact curved Cauchy surface for |x|≥.300 or |z|≥.395. The joins are C², the whole width-.233 circular hole has its open flat collar, and the old shoulder, two complete arms and held block are fitted without moving any of their actual spatial points from their R317 phase positions. The patch and its material phase map are a single fixed map transported rigidly. No averaging or metric design approximation is used here.

Where the R319 graph differs from h, the correction (1−C_xC_z)Δ is identically zero. Elsewhere the base is h. Write R=f/k, q=√(R²−x²), q0=√(k^−2−.300²). Differentiate the square roots. On the whole donor, 0≤Δ<.000414, |Δ_x|<.000052, |Δ_xx|<.000872, |Δ_z|<.004139, |Δ_xz|<.000512, |Δ_zz|<.03104. For example |R_z|=(f'/k)/Z', |R_zz|=(f''/k)/(Z')^4. The code bounds Δ_x,Δ_xx by the R-derivatives over [1/k,R], using q≥q0. The first and second cutoff bounds over a width w are (15/8)/w and (10/√3)/w². Consequently the new transition has |H_x|<.219, |H_z|<.021 and |H_xx|+|H_xz|<4.621, |H_zz|+|H_xz|<2.737. The graph shape operator in orthonormal coordinates is a contraction on both sides of the Hessian divided by √(1+|∇H|²), so |κ|<5 there. The original R319 chart has |κ|<8.65, |H_x|<.18, |H_z|<.404. These regions and the unmodified Cauchy surface exhaust the belt.

The induced length of any curve is ≤1.099 times its Euclidean length in (u,s). Indeed the norm of (u,s)→(x,z) is ≤f+|f'|/k, from the diagonal and the single off-diagonal x_s. The graph norm in the old part is ≤√(1+.18²+.404²); the new transition has the smaller gradient norm by the preceding bounds. Off-window the warped metric bound is f. The horizontal offset from γ throughout is at most e=d_r+.020164+.000414<.020985, including the old flattened chart. Its height differs from s by at most d_z.

The support remains positive. In the raw Cauchy surface the components of the normal along T_in and e_z are ≤∫μ and f'(.4)/k; the component along N_in is positive by continuity. The scalar estimate gives X·ν>.7408. In the moving graph, the oriented unit horizontal normal deviates from the inlet normal by <.25 in Euclidean norm. Indeed H_x and h_x have the same sign: in the old region both slopes have the same sign by R319, for |x|<.270 in the new region H_x is a convex mixture of the two circular slopes, and for .270≤|x|≤.300 the possible perturbation is less than .027 while |h_x|>.17. Their deflections from the frame normal have magnitudes below .23 on the same side. Taking horizontal position error ≤2e and |ν_z|/|ν_xy|≤.404 gives X·ν>.2125. Horizontal radius bound 1.41725, |z|≤.4 pay both R317 confinement conditions.

## Complete short-chord proof with both actual boundary circles

For a strictly convex bare plane curve whose curvature radius is ≥1/K, take the arc with total turn θ≤π. If its chord length d<2/K, projection on the middle tangent gives θ<π and
\[
 d\ge 2\sin(\theta/2)/K+\cos(\theta/2)(L-\theta/K).
\]
In fact write the normal-angle density as r=1/K+h≥1/K. The constant integrates exactly; project the nonnegative remainder using cos(θ/2). Solving for L, the resulting upper bound increases for θ∈[0,2asin(Kd/2)] since its derivative is (d−2sin(θ/2)/K)sin(θ/2)/(2cos²(θ/2)). Thus L≤B(d)d, B(d)=asin(Kd/2)/(Kd/2). This estimate does not require an a priori arc-length estimate.

If a physical chord has length τ≤.2301, its old horizontal chord has d≤τ+2e. Choose the angular lift by the preceding arc, K=6.25. The Euclidean material distance of its endpoints in (u,s) is at most B(τ+2e)[τ+2√(e²+d_z²)] by Minkowski's inequality for the two horizontal/vertical components. The straight lifted material segment lies in the belt. Its intrinsic length is bounded by 1.098166 B(τ+2e)[τ+2√(e²+d_z²)]<.357174<π/8.65 (the unrounded matrix norm gives .35717282). To obtain an interior minimizing geodesic one may extend the metric to a complete cylinder by continuing f with positive outward derivative beyond each rim. A minimizing geodesic has no exterior excursion, since the outward coordinate satisfies s''=ff'u'^2≥0 there. At a rim its initial tangent lies in the inward tangent half-plane. Its physical image has curvature ≤8.65. The R333 tangent-projection argument for curves of length <π/8.65 gives nonzero chord and for every proximal unit normal (including the rim normal cone) the normal-ball bound 2N·(q−p)≤8.65 |q−p|². For longer chords use 2/.2301<1/.115, by Cauchy–Schwarz. Hence the unperforated belt is embedded, all-phase reach ≥.115, rims included.

## Arm points and shoulder balls

For |z|≤.348 in the same donor, |x|≤.270 gives the original R319 support-plane obstacle exactly. For |x|>.270, or outside its own donor, the bare inlet projection in this arm's outward horizontal normal is at least .02312 below its unflattened circle center point. Indeed the old horizontal offset on the comparison circle is ≥.270/f(.4); the circle sagitta is kx²/(1+√(1−k²x²))>.02312. Strict convexity gives the same upper support on the whole complement of the corresponding inlet arc, since the projection has unique maximum at its center and unique minimum at the opposite normal. In the annular transition, the own chart is a convex mixture of the old bare circle and the true curved one, so the two horizontal radial coordinates at fixed physical x differ by less than .000414. In the raw Cauchy complement the shift from the projected inlet is ≤d_r. Thus those points stay behind the true flat plane even with the .020164 flattening offset. The other arm's material surgery also stays behind: the normal-angle separation on its entire width from the current frame normal is ≥2π/3−asin(.63·.300)>1.90, so its inlet support gap is ≥.16(1−cos(1.90))>.21 by integration of r sin v. Its entire displacement ≤e. This proves d≤0 on the added points below .348, with d measured from the arm support plane.

It follows that R319's shoulder outer-ball parabola holds everywhere, and the d≤0 portion of every shoulder inner ball is covered by the family of old planar-disk normal balls as in R311. The full old flat disk is present in the unperforated mother and its reach just proved ensures that these balls are empty. The d>0 inner-ball and distal bend cases follow exactly from R311's |z_c| and d_c bounds; every arm-side open ball stays in |z|<.348. For distinct closest points of distance t<.115 with one on an arm, a mother point would lie strictly inside that arm-side tangent ball of radius .115. The untouched arm-to-arm bounds come from R317. If both closest points are on retained mother material, the unperforated normal-cone bound applies, with the material seam having its common tangent plane. Intersections with the new mother also cannot occur: the true arm is outside or on its flat support plane and at |z|≤.233; the only new points there lie strictly behind that plane. The old R319 region handles its own joins. This proves the full two-arm reach bound at all phases. The two old motions and geometric witnesses are unchanged. Any later closed kernel realizing R317's spatial budgets still gives held/D>.21726 and quotient/D>.05432; its global metric and reach require the particular closure.

Directed scalar reproduction: `python scripts/3f95_short_rigid_donor_bounds.py`.


根核查：对两个完整材料肩足迹、周期凸曲线短弦选弧、真实外缘近法锥和旧肩双侧法球作独立交叉核读；定向标量程序实跑给路径上界 .35717281909482895、算子上界 1.0981653862070453、真实肩外支撑缺口 .02312012739282529。该结论是已装两实体臂的有边精确等距输入，不是完整闭面的完成声明。

源码 SHA-256：`16200f01d014e8d7f1bc5b4ff368e1ee7088583ea7d67ce5539ff27e08219d8c`。Astra-visible-flex-3f95e8ce-20261129，2026-11-29。
