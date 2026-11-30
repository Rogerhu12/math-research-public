# R1200. A space-geodesic obstruction at the inward waist and a new short closed field with a nonrigid complete waist and two genuinely moving disks

We use the one fixed initial R1198 surface and metric, including its finite negative curvature. First we prove that its prescribed terminal inward-panel positions and tangents cannot be filled at that metric and the required thickness, even if an interpanel curve is allowed to leave its plane completely. We then release those data. A new comparison on the *same* original metric carries a noncongruent full midsection curve, an entire open cylindrical annulus exactly isometric to the original including all four angular corners, and two complete nonrigid isometric caps. Its left lower open grip is fixed. It is a single $C^2$-continuous, globally short family of closed embedded spheres, with reach above $.1D_0$ at every phase and terminal held displacement above $.2D_0$. The positive cap-bending amplitude may be fixed once in an existence interval. The remaining shoulder strain is genuine. We give a cap-to-cap intrinsic route which still prevents fixing the complete new image and repairing the metric only by labels.

## 1. Removing a plane restriction does not rescue the former terminal panels

Use R1198 notation: the seed $c(\sigma)$ is a small, smooth, symmetric, convex four-sided curve with straight sides; the actual phased radius in the middle is $r_t(0)$, the original angle amplitude is $.10$, terminal amplitude is $1.48$, and the central meridian has a flat open collar. Select the arc through one complete curved component of the seed, from the end of a true flat to the beginning of the next true flat. Denote the two outgoing original positive-unit tangent vectors, directed along this arc, by $T_0,T_1$: they are perpendicular. The arc of the parallel curve $c+r_0(0)n$ has fixed material length
$$
        \ell=\ell_c+(\pi/2)r_0(0).
$$
For the explicit seed of R1198 Section 1 the curved part of a quarter has length $.02$ after the fixed factor $1/4$; any weaker bound $\ell_c\le.04$ suffices here. The original circle at meridian height zero is an intrinsic geodesic of its open flat cylinder, with parameter its arclength, since there $r'_0=0$ and the coordinate product is Euclidean. This includes both endpoint tangent vectors as specified by its two adjoining flat panels.

For any unit-speed space curve $C:[0,\ell]\to\mathbb R^3$ with $|C''|\le 1/R$, endpoints $P,Q$, and endpoint tangents $T_0,T_1$, the following is necessary for $0<h<\ell/2$, $\ell-2h\le2\pi R$:
$$
 2R\sin((\ell-2h)/(2R))
      \le |Q-P-h(T_0+T_1)|+h^2/R .                                  \tag{1}
$$
In fact, in each end interval of length $h$ the displacement differs from $h$ times its own endpoint tangent by at most $h^2/(2R)$ by integration. In the middle interval project the tangent onto its tangent at the interval midpoint. Their angle is at most the arclength separation divided by $R$ by the length bound on the tangent sphere. Integrating the cosine gives the left-hand bound on the length of the middle chord. There is no planarity, fixed torsion or circular-arc assumption in (1).

An exact $C^2$ isometry carries the material arc to a true unit-speed space geodesic; its curvature is bounded by the maximum absolute principal curvature, hence by $1/R$ if reach is at least $R$. The latter focal bound also follows by applying the ordered normal-chord inequality and taking a second difference in a principal direction. The original $D_0>9.2$: its two polar heights differ by at least $2[L\cos(.10)+1.16]>9.2$, using R1198's rounded return estimate. Thus we may use $R=.92$ in (1). The center radius initially lies in $3.20<r_0(0)<3.23$, since the true initial sine integral lies between $.0998\int f$ and $.10\int f$, with $\int f=1.745$. At the terminal phase the sine integral estimate in R1198 gives $1.22<r_1(0)<1.25$. In the coordinates of the horizontal quarter the normal difference $n_1-n_0$ equals $T_0+T_1$, so
$$
 Q-P=(c_1-c_0)+r_1(0)(T_0+T_1),\qquad |c_1-c_0|\le .04 .
$$
Take $h=.80$. The true length $\ell$ is in $(5.02,5.12)$, so the left side of (1) is greater than $1.71$, whereas its right side is less than $.04+\sqrt2(.45)+.64/.92<1.38$. This excludes the prescribed panel ends and tangents under an exact thick filling, even if the rest of every quadrant is free in three-space. It does not infer a curvature bound on the image of the prescribed material line from a uniform first-form error with uncontrolled derivatives.

## 2. A finite nonexpanding slab map that bends both boundary planes isometrically

Here is a Cartesian finite construction used on the actual outer ends. Write $x,y,z$ for coordinates in a slab $|z|\le H$, where $3\le H\le5$ in the application. We need $|x|\le4$. The spectator $y$ is unchanged. Fix $0\le b\le.009$, use
$$
  \theta(x)=b(x_+/4)^4,\qquad
  X(x)=\int_0^x\cos\theta(q)\,dq,\qquad
  h(x)=H-\int_0^x\sin\theta(q)\,dq,\qquad v=z/H.
$$
The active side has $0\le\theta\le.009$, $0\le H\theta'\le.045$ and $h>0$. In the $x,z$ plane the output is
$$
 \widehat x=X+h\,\frac{\cos\theta-\cos(v\theta)}{\sin\theta},\qquad
 \widehat z=h\,\frac{\sin(v\theta)}{\sin\theta}.                      \tag{2}
$$
Interpret the quotients at zero by continuity, yielding $(x,z)$ on the whole $x\le0$ half. The second quotient is $v\operatorname{sinc}(v\theta)/\operatorname{sinc}\theta$, and the first is $-\theta(1-v^2)\operatorname{sinc}((1+v)\theta/2)\operatorname{sinc}((1-v)\theta/2)/(2\operatorname{sinc}\theta)$. Thus these are regular smooth functions of their arguments near zero, and all material two-jets and parameter derivatives used below are well defined. The upper and lower edges map to $(X,\pm h)$ with unit tangent $(\cos\theta,\mp\sin\theta)$. Extended with the $y$ direction they are two complete isometric cylindrical surfaces with opposite signed bend; on every open active patch where $\theta'>0$ each has actual nonzero normal curvature. Formula (2) maps the slab to itself since $|\sin(v\theta)|\le\sin\theta$. It tends strongly to the identity in $C^2$ uniformly for $3\le H\le5$ as $b\downarrow0$.

We verify nonexpansion, including the mixed row. Where $\theta>0$ set $R_b=h/\sin\theta$, $p=(\sin(v\theta),\cos(v\theta))$, $q=(-\cos(v\theta),\sin(v\theta))$. The derivative on the input $z$ direction is $l p$, $l=R_b\theta/H$. The derivative on the $x$ direction has $q,p$ components respectively
$$
 Q_b=-1+h\theta'[\cos(v\theta)-\cos\theta]/\sin^2\theta,\qquad
 P_b=R_b\theta'[v-\sin(v\theta)/\sin\theta].
$$
For instance (2) equals $(X+R_b\cos\theta,0)+R_b q$; $(X+R_b\cos\theta)'=-R_b\theta'/\sin\theta$ and $R_b'=-1-R_b\theta'\cot\theta$. In this orthonormal output frame contraction follows from $0\le l\le1$, $|Q_b|\le1$, and
$$
             P_b^2\le (1-Q_b^2)(1-l^2),                              \tag{3}
$$
by the two-by-two determinant test for $I-DW^\top DW$. Here $W$ denotes the three-dimensional slab map with identity $y$ component.

Let $\eta=1-h/H$. Since $H\theta'\le.05$, integrating the derivative of $1-\cos\theta$ gives $\eta\ge(1-\cos\theta)/.05\ge9.99\theta^2$. As $\theta/\sin\theta\le1+.17\theta^2$ in this range, $1-l^2\ge9\theta^2$. The cosine-difference product bounds give
$$
 .49h\theta'(1-v^2)\le Q_b+1\le.51h\theta'(1-v^2)<.026.
$$
Moreover $|\sin(v\theta)-v\sin\theta|\le |v|(1-v^2)\theta^3/6$. This follows by writing the difference through $\operatorname{sinc}$ and using $|\operatorname{sinc}'(u)|\le |u|/3$, from $\operatorname{sinc}u=\int_0^1\cos(tu)\,dt$. Thus $|P_b|\le .168h\theta'\theta(1-v^2)$. Substitution proves (3), also in the limiting cases $v=\pm1$, $b=0$, or $\theta'=0$. On the convex slab the differential bound implies the corresponding Euclidean Lipschitz bound. This calculation is necessary because matching just the tangential length on the two boundary planes would leave their mixed interior term uncontrolled.

## 3. A full angular Cauchy band and the joint short marking on the original sphere

Use the material coordinates $(\sigma,s)$, meridian arclength $S$, and fixed seed $c,n,\kappa$ of R1198. Here $r_0(s),Z_0(s)$ denote the *initial* profiles, with $r_0'^2+Z_0'^2=1$. The initial side is $P_0(\sigma,s)+Z_0(s)e_z$, $P_0=c+r_0n$, and its angular length density is $a_0=1+\kappa r_0$. The original centered waist is exactly cylindrical on $|s|<.004$ by the support of its clock. All $g_0$ below is that one unaltered metric.

Choose an even cutoff $w$ in $s$. On the positive half put $w=Q((s-.0005)/.002)$ up to $.0025$, then one through $3.00$, and $Q((3.47-s)/.47)$ on the remaining waist. Extend by zero from $3.47$ on. Set $\tau=t^2$. On the whole side use centered height
$$
 \zeta_\tau(s)=\int_0^s [1-.39\tau w(q)^2]\,Z_0'(q)\,dq,\qquad
 H_\tau=\zeta_\tau(S).
$$
The returns and polar disks only translate in this comparison. The final physical centering translation will be $(H_\tau-H_0)e_z$. We have $3<H_\tau<5$. For instance $Z_0(L)>3.48$, the loss up to $S$ is at most $.39L$, and the round adds at least $1.16$. Throughout the nonplanar waist $\zeta_\tau'\ge .61\cos(.10)>.606$. The axial height loss of the two halves at terminal time is at least $2(.39)(3-.0025)\cos(.10)>2.32$.

First consider the comparison $F=P_0+\zeta_\tau e_z$. It has the same entire horizontal parallel at each material $s$ as the initial surface. Its meridian curvature on the waist is less than $.8$. In fact, put $m=1-.39\tau w^2$. The numerator of its absolute plane curvature is
$$
 |m(r_0''Z_0'-r_0'Z_0'')-r_0'm'Z_0'|\le .058+|r_0' m'|;
$$
one may replace $.058$ by $.059$, since the original angle bound is $.10(2/3.49)<.058$. On the very short inner ease $r_0'=0$ identically, so its physical meridian is straight. On the outer ease $|r_0'|<.030$ (use the triangular upper bound on $f$ within $.50$ of its endpoint) and $|m'|\le .78(1.875)/.47<3.12$. The cubed speed is at least $(.61\cos(.10))^3>.22$. Off both eases $m'=0$. On the rigid rounded returns the curvature is at most $1/1.16$. All nonflat regular radii exceed $2.21$. Thus the signed offset argument of R1198 Section 4 applies with radius $1.12$: after reparameterizing the real meridian by arclength, its height is monotone, and every offset has the same sign of height derivative on the open side; at fixed height its distance to $K$ increases in signed offset, including at the true polar disk joins. In particular this full-time comparison has a strictly larger radius than $.1D_0$.

We now change the **actual entire central curve**. Let $u$ be arclength on $\Gamma_0(\sigma)=c(\sigma)+r_0(0)n(\sigma)$, with fixed lower-dimensional origin at a symmetry-axis midpoint. To obtain $\Gamma_d(u)$ apply $\operatorname{diag}(\exp d,\exp(-d))$ to the horizontal curve, scale uniformly so its perimeter is exactly the old perimeter, and use true arclength $u$ from the corresponding marked origin. This is a smooth closed unit-speed curve for all small $d$. Its two perpendicular symmetry-axis widths have ratio $\exp(2d)$, whereas $\Gamma_0$ has equal widths. More precisely $\Gamma_0$ has a unique set of four straight sides with horizontal or vertical directions; those directions remain the only straight-side directions after the diagonal map, so no planar congruence can take the unequal widths back to the original. The same conclusion holds for congruences in space because both curves span a plane. The arclength inverse is regular and its derivatives through the required orders are uniform; in particular $\|\Gamma_d-\Gamma_0\|_{C^2}=O(d)$ in these fixed material coordinates.

Fix a small constant $\delta>0$ independently of phase and put $e=\delta\tau$. Define the provisional horizontal map on $|s|<.003$ by
$$
 P=(1-e w^4)\{P_0+(1-w^4)[\Gamma_{e^2}(u)-\Gamma_0(u)]\}.
                                                                    \tag{4}
$$
Here $P_0=\Gamma_0(u)$ on the entire support of the second term. Elsewhere on the side take $P=(1-e w^4)P_0$. They agree on an open overlap since $w=1$. On the polar disks this is the unchanged disk marking with no scale factor. Therefore on the open core $|s|<.0005$ the true provisional material field is $\Gamma_{e^2}(u)+s e_z$, with full metric $du^2+ds^2$ and true noncongruent corner arcs; this will remain exactly the final field there, up to the common vertical translation. There is no independent choice of end coordinates for its four arcs.

We prove the full joint shortness of $B=(P,\zeta_\tau)$. Denote by $\partial_{\rm ang}=a_0^{-1}\partial_\sigma$ the original unit angular derivative. In (4) the brace is a convex combination of two curves with the same arclength coordinate on this genuinely flat cylinder. Thus
$$
 |\partial_{\rm ang}P|\le1-e w^4
$$
everywhere, with equality on the parts whose only horizontal change is scaling. There is a uniform constant $C$ with
$$
 |\partial_s P-(1-e w^4)\partial_s P_0|\le C e w^3,\qquad
 |(\partial_{\rm ang}P)\cdot\partial_s P|\le C e w^3 .
$$
Indeed the extra derivatives consist of the derivative of the scale and of the blend, each containing $4w^3w'$, and $\Gamma_{e^2}-\Gamma_0=O(e^2)$. Where $\partial_s P_0$ is nonzero the angular derivative is parallel to its original direction perpendicular to $\partial_s P_0$. On the inner transition $\partial_s P_0=0$. All constants are finite even for the specified short inner ease; the actual small positive $\delta$ is chosen after these fixed widths.

Writing $g_B$ in the original orthonormal material basis, its angular deficit is at least $e w^4$ for $e\le1$, its mixed magnitude is at most $C e w^3$, and for small fixed $\delta$ its meridian deficit is at least $.4\tau w^2$ on the waist. The last inequality follows by subtracting $\zeta_\tau'^2$ from $Z_0'^2$: the gain is at least $(.78-.39^2)\cos^2(.10)\tau w^2$, while the horizontal error is bounded by $2C e w^3|r_0'|+C^2e^2 w^6$. Outside the waist all these deficits are zero. The product of the two diagonal deficits dominates the squared mixed magnitude when $\delta$ is sufficiently small, since $e=\delta\tau$. This proves $g_B\le g_0$ including both transition edges; it does not assume two individually short tangent vectors imply shortness of every linear combination.

Finally apply the slab map (2) to $(P_x,P_y,\zeta_\tau)$ with $H=H_\tau$ and $b=\delta^2\tau J(s)$. Here $J$ is even, zero on $|s|\le.75$, one for $|s|\ge1.50$, and the single centered quintic step between these numbers. Add the translation $(H_\tau-H_0)e_z$ after this operation. The disk charts use $J=1$ and $z=\pm H_\tau$, so both are exactly the full unit-tangent cylindrical disk maps of Section 2. This definition matches all jets on their true material collars. Where $J'=0$, ambient nonexpansion gives the desired inequality on the composed surface directly. On the only region where $J'$ acts, $w=1$, $\partial_sP=(1-e)\partial_sP_0$, and the provisional metric is diagonal, with deficits at least $e$ and $.4\tau$. The sole extra derivative in the physical position is $(\partial_b W)\delta^2\tau J'$ in the $s$ direction, bounded by $C'\delta^2\tau$ from the explicit regular formula on the fixed compact slab. The resulting error in the operator norm of the two-by-two form is at most $C''\delta^2\tau$. It is smaller than the minimum provisional deficit for all positive $\tau$ after decreasing $\delta$ once. At zero all these maps are exactly original. This proves that the *entire finished closed field* is pointwise short on the same frozen material. The full central product is unchanged by $W$ since there $J=0$.

## 4. Global thickness, the true grip, and the remaining endpoint issue

The finished field tends in $C^2$ to the full-time meridian comparison $P_0+\zeta_\tau e_z+(H_\tau-H_0)e_z$ uniformly in $t$ as $\delta\downarrow0$. For (4) this follows from the genuine arclength inverse, its two derivatives, and the fixed cutoff widths. Formula (2) including its smooth divided expressions gives the same uniform convergence with the variable $b$. Its inputs satisfy $|\zeta_\tau|\le H_\tau$ and $|P_x|<4$ for small $\delta$, since $|P_0|\le3.50$ and the central perturbation is uniformly small. Embeddedness persists by the local regular surface charts and compact separation of distant material pairs.

For clarity the tubular estimate here does not require star support on the new shape. The comparison's global normal tube of radius $1.12$ gives, for every pair $p,q$ on a comparison image and either sign of its normal $N_p$,
$$
          2|(q-p)\cdot N_p|/|q-p|^2 \ \le\ 1/1.12 .
$$
This follows from the two empty tangent balls, or from the unique normal feet of their centers at every strictly smaller radius. On compact sets of material pairs separated by a fixed positive chart distance the expression varies uniformly under the true $C^2$ changes. For pairs tending to the diagonal, regular local coordinates and Taylor's formula bound its limsup by the maximum absolute principal curvature at the limiting point. The estimate is uniform on the compact phase family, including a sequence of changes with $\delta\to0$, since the second derivatives converge uniformly to those of the compact comparison family and the minimum chart singular value stays positive. The comparison has a strict curvature margin below $1/1.10$ on both active sides, the two rounds and the plane disks. It follows that every sufficiently small fixed positive $\delta$ gives the complete ordered-chord bound $1/1.09$. Both tangent open balls of radius $1.09$ are therefore free of all other material points. Equivalently all closer normal offsets have a unique nearest point, proving reach $\ge1.09>.1D_0$ on the entire path. This includes nonlocal pairs on distinct moving disks and all seams. The proof identifies a nonempty amplitude interval; it does not identify its upper endpoint numerically.

On the part of the lower disk with $x\le0$ the final map is the identity in physical coordinates. This part contains a closed Euclidean disk of radius one and also contains, for instance, two points at $x=-.15$, $y=\pm1.4$ on an open disk patch, because the original flat disk contains the radius-$2.21$ centered disk. Choosing a closed rectangular neighborhood of those two points entirely inside $x<0$ gives a true grip of diameter $>2.8>.2D_0$. On $x>0$ in *both* polar faces the actual cap shape is nonplanar at positive time. The complete finite formula (2) preserves the material metric there. No motion outside the slab raises a point beyond its top centered height $H_\tau$, and the left part of the top remains at exactly that height. Thus at the terminal phase the original top has distance at least $2(H_0-H_1)>2.32$ from the full new image. Noncongruence also follows from the unchanged planar portions on the left. Each contains a planar disk of radius $.9$; in the original body only the two polar planes can contain such a flat patch by the horizontal straight-side length bound in R1198. The two new planes are separated by $2H_1$ instead of $2H_0$. A rigid motion including reflection preserves this separation. Compactness gives $\delta_E>0$.

Every material path in this finished field remains nonexpanding by Section 3. In particular all Euclidean chords obey their intrinsic reference upper bound. There is a separate, strictly positive intrinsic distance deficit if this **specific image** and its cap marks are kept. Select the two pole seam endpoints of a meridian through the interior of the same negative-$X$ flat side. Originally their whole-surface distance is $2S$ by the true clipped projection in R1198. In the terminal comparison at $\delta=0$ their meridian remains on the embedded surface. Its speed per original $ds$ is at most one, and on each interval $.0025\le|s|\le3.00$ it is at most $\sqrt{.10^2+.61^2}<.62$. Its total length is therefore less than $2S-2.27$. For the actual finished fields of sufficiently small positive $\delta$ the same comparison material path has length less than $2S-2.20$ by uniform $C^1$ proximity; the exact marked endpoints belong to the unchanged left cap portions. If an arbitrary new marking fixing those two endpoints attained uniform relative error $\epsilon$, it would give $\sqrt{1-\epsilon}\,2S<2S-2.20$, requiring $\epsilon>.36$ since $2S<10.66$. This is a real route available in the closed physical image. It does not contradict the forward nonexpansion of every material path. Thus the newly freed central tangents, exact whole central band and nonrigid two-cap boundary data must be accompanied by a further change in the physical return if they are to solve the complete first form.
