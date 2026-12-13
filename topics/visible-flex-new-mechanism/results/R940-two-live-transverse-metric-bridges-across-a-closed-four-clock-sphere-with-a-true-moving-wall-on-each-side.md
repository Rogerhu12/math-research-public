# Nonrigid transverse bridges on a closed sphere with four independent clocks

**Proved.** On a smooth closed moving sphere we place a common metric on a connected surface with six complementary disks. The two arms have **independent pairs** of moving bends. At the middle of either arm a full transverse annulus is intrinsically fixed through all clocks. Both its upper and lower bridges join the actual longitudinal walls on open sets. The annulus admits no common rigid placement, even in a neighborhood of either wall attachment. The angular curvature at the junction changes by more than $.22$ between two clocks, and the distance between the two shoulder feet can also be made nonconstant. The two cells on one arm contribute more than $1.012$ and $2.029$ respectively to the motion of the terminal mark in the symmetry direction.

The whole closed family has
$$
          D_0<9.95,\qquad\inf\operatorname{reach}>1,\qquad
          \delta_{\rm mat}>3.041,\qquad\delta_{\rm E}>1.14
$$
and preserves the material area form, volume and integrated mean curvature. The motion bounds use all four clocks from zero to one together. This is a physical insertion of common-metric bridges with **global** two-sided normal control. The six remaining roof disks still have metric error. In particular there is no claim of a one-ppm solution. We leave the high terminal and central rim labels free when considering their later replacement. Prescribing such rigid rims at both ends of a cell is subject to the [earlier short-path problem](R940-each-one-radian-cell-needs-a-different-roof-even-with-arbitrary-turn-distribution-and-a-new-fixed-cross-section.md).

The main ingredients are a two-speed curved axis, an arbitrarily small change of the central meridian and its first derivatives, a nonlinear curvature choice on a thin strip, and a controlled extension of the resulting centerline data. The large change of longitudinal curvature at the feet does not have to be small in these steps.

## Two cells and their sizes

Follow the [rounded elliptical arm](R940-a-rounded-elliptical-U-with-no-active-straight-tail-and-actual-framed-geodesics-at-every-station.md) with the following parameters. Set
$$
 B=2.10,\qquad F=1,\qquad k=.02,\qquad L=2.21,\qquad
 P=.28,\qquad E=.10.
$$
From the central mirror take an initial straight of length $P$, **two** cells and a terminal straight of length $E$. One cell at clock $q$ has consecutive length-curvature pairs
$$
                 (qL,k),\qquad (BF,1/B),\qquad ((1-q)L,k).
$$
Its angle is $\Theta=1.0442$. Each half has length $9$ and the internal station is $J=P+BF+L=4.59$. Start horizontally in the positive $x$ direction of the $xz$ plane on the right. Reflect in $x=0$ on the other side. Use independent clocks in all four cells.

The section is the sum of the vertical segment of half height $.10$, an ellipse with horizontal and vertical semiaxes $.06,1.06$, and a disk of radius $1.01$. Thus its half width is $b=1.07$. It fits into the sum of a vertical segment of half height $H=1.10$ and a disk of radius $b$, by the support estimate in the linked construction. Place this section in each normal plane of the axis, using the terminal revolution, with the same smoothing conventions.

Run the [axis size check](../scripts/r940_size_two_equal_exchanging_cells_meeting_at_a_live_transverse_bridge.js) with no arguments. A V8 run gives

```
{"n":128,"vertices":515,"upper1e7":558997356,"lower1e7":[21530308,10123116,20298745,122501098]}
```

SHA-256 including one LF is `5380c3203a196890d613b3d48d933ef9d28f412630018245e8b273fa316f4f61`. The upper entry reports the squared diameter of the initial axis vertex set with reflection. The four lower entries are the initial horizontal tip coordinate, the separate horizontal movements of the two cells and the final separation of the outer end-section marks, all rounded outwards in units of $10^{-7}$. A cell starting at angle $\alpha$ has horizontal movement
$$
 (1/k-B)\big(\sin(\alpha+kL)-\sin\alpha+\sin(\alpha+F)
                                      -\sin(\alpha+F+kL)\big).
$$
This is used at $\alpha=0,\Theta$. At any intermediate clock the abscissae are at least their initial values, by monotonicity of the angle at each station. The same degree 24 and 25 polynomial estimates as in the linked check give absolute errors below $10^{-8}$ even for squared distances. In detail, angles through $2.089$ cost less than $10^{-13}$ in each sine or cosine by summing the absolute terms and the first omitted term. There are four arc increments with radii at most 50, so coordinate errors are below $10^{-10}$, and the differences of coordinates are below 10. The upper and lower tests in the code have room for these errors.

There are 128 chord subdivisions of each circular interval. The deviation on one arc is at most its radius times the squared angular step divided by eight, below $.00002$. Thus the axis diameter is below $7.48004$. The closed diameter is at most $\sqrt{7.48004^2+4H^2}+2b+o(1)<9.95$. The two terminal mark separations and the final outer points give both stated displacements by the triangle inequality. In particular $12.25-9.95>2(1.14)$, with room for smoothing.

The normal argument of the rounded elliptical arm applies with planar normal radius $2.08<B$. The half-turn range $2.0884$ is below $\pi$. Beyond angle $\pi/2$ the horizontal coordinate on the right is at least the terminal one, initially above $2.153$. Before that angle, after the initial straight, the bound $P+B\sin\theta$ suffices. Thus the two arms and their terminal cones obey the same normal inequalities, and $b+1.004<2.08$. The maximum section curvature is at most $1/1.01$, and the longitudinal curvature magnitude at most $1/(B-b)$. These strict estimates tolerate the chosen smoothings below. The old registration $m=s+a(v)\theta(s)$ with $a(v)$ the signed horizontal profile coordinate gives a common area form, the exact longitudinal walls and all three integral identities as before.

## The junction is genuinely active

We specify the axis smoothing since freezing a little rigid germ at $J$ would remove a key feature of this construction. On the active interval start with curvature $k$ plus $(1/B-k)$ times the sum of the two high-arc indicators convolved with one narrow even Gaussian. Multiply by a smooth cutoff equal to one except in narrow end neighborhoods near $P,9-E$ and zero outside the active interval. Normalize the integral **in each cell** to $\Theta$ by adding small multiples of two fixed smooth bumps of integral one, each compactly inside its own cell and away from $J$ and the end neighborhoods. These corrections are uniformly small, since the smoothing changes the integrals uniformly little. Curvature remains positive throughout the active interval, is real analytic in station on a fixed interval about $J$, and has upper bound $1/B+o(1)$. The whole interval near $J$ has a uniform positive lower bound. Fix the smoothing small enough for all the preceding margins and for the following two strict inequalities.

At clock pair $(1,0)$ both high intervals meet at $J$ and its smoothed curvature exceeds $.47$. At pair $(1/2,1/2)$ both are away from $J$ and its curvature is less than $.022$. Along the simultaneous path the curvature at $(0,0)$ exceeds $.247$, hence the drop to the middle is also above $.22$ by taking the smoothing sufficiently small. Offset curvatures on the two walls change strictly as well. The angular integral condition gives $\theta(J)=\Theta$ for all clocks so far.

Now perturb the two cell integrals by $\lambda q_1$ and $-\lambda q_1$ using the same bumps, where $q_1$ is the first clock on that arm and $\lambda>0$ can be arbitrarily small. The total turn is unchanged. Prescribe the two feet at height $.095$ with the initial offset labels at $J$. At clock one and positive $\lambda$ the two stations cease to agree. Their separation becomes strictly larger than the initial distance $2b_*$ where $b_*$ is the true smoothed half width. Indeed the inverse offset labels have positive derivatives and the two angular increments at $J$ have opposite signs in these labels. For station difference $\Delta$ and midpoint curvature $\kappa$, Taylor expansion of the two opposite parallels gives
$$
           |P_o-P_i|^2=4b_*^2+(1-b_*^2\kappa^2)\Delta^2+o(\Delta^2).
$$
Use $C'=T_\theta$, $n_\theta'=\kappa T_\theta$ and expand symmetrically at the midpoint. The coefficient is positive. The strict curvature changes persist. This perturbation can be chosen after fixing the axis and profile smoothing. It leaves both integral identities based on total turn and the material area form intact.

## A transverse strip whose centerline data approach the old ones

We use the two wall collars, Fermi construction and six controls of the [common metric connector](R940-one-common-negative-metric-joins-the-two-actual-walls-across-the-rounded-ellipse-with-over-1-15-of-travel.md). Here we give the changes that make it possible to insert the connector in a closed surface. Write $s$ in this section for transverse arclength from the inner mark to the outer one over the upper shoulder, and $l$ for the old length. Use the signed distance $z$ in the strip perpendicular to this geodesic. The prescribed transverse curve at $\lambda=0$ is the original meridian at station $J$. It is planar, with a constant longitudinal conormal $P_*$, and its normal curvature $\kappa_0(s)$ is the nonnegative curvature of the smoothed section. The orientation is $N=P_*\times T$ with $T$ the meridian tangent. There are flat subintervals near both ends, and $\kappa_0<.992$ everywhere. The position and tangent at both ends are the ones from the true walls in the zero perturbation limit.

The actual wall germs near the feet are analytic in their longitudinal coordinates, with signed longitudinal curvatures bounded away from zero, negative on the inner side and positive on the outer. Use the two collars with a small outer incidence angle $\epsilon_1$ and small curvature parameter $m_0$ as in the common connector, keeping their widths inside the flat subintervals. Their metric and the incidence are independent of all clocks. The end data and their overlaps in the negative-curvature part give a centerline shape operator
$$
    S=\begin{pmatrix}\kappa&\tau\\ \tau&(\tau^2-m_0^2)/\kappa\end{pmatrix},
                  \qquad \kappa>0 .
$$
We need $\kappa,\tau$ uniformly small throughout the short auxiliary transitions, including on the outer edge where the longitudinal curvature is positive.

First freeze the traces by a smooth stopping inside their overlaps. Write $\nu,-m_0^2/\nu$ for the eigenvalues, $\nu>0$. Use the angle $\varphi$ of the positive eigenvector from $T$, with $|\varphi|<\pi/2$. Then $t=(m_0/\nu)\tan\varphi$ satisfies $|t|<1$ since $\kappa>0$. Interpolate $\nu$ to $m_0$ **keeping $t$ fixed**, and only then rotate the eigendirections to give $\operatorname{diag}(m_0,-m_0)$. All eigenvalue magnitudes retain the strict uniform margin and $\kappa>0$ throughout. On the inner collar the original $\nu=O(m_0^2)$ by the negative longitudinal curvature and determinant, so $\nu\le m_0$ in this interpolation. The entries obey
$$
 \kappa=\frac{(1-t^2)\nu}{1+(\nu t/m_0)^2},\qquad
 |\tau|=\frac{(\nu+m_0^2/\nu)|\nu t/m_0|}{1+(\nu t/m_0)^2}.
$$
These are $O(m_0)$ for $\nu\le m_0$. On the outer edge the positive eigendirection is within $o(\epsilon_1)$ of the longitudinal direction by choosing the collar thickness small after fixing $\epsilon_1,m_0$. The incidence therefore gives $m_0/|t|=O(\epsilon_1)$ at the frozen data, using $\nu$ there bounded above. During the interpolation to $m_0$ the formulas bound both entries by $O(\epsilon_1+m_0)$, since $\nu/(1+(\nu t/m_0)^2)\le m_0/(2|t|)$ and $\nu|\nu t/m_0|/(1+(\nu t/m_0)^2)\le m_0/|t|$. Thus all the auxiliary parts have the required small first row. The known collar traces themselves have this property by the incidence and the short collar bounds.

On the middle use the fixed strip metric
$$
                        dz^2+\cosh^2(m_0 z)\,ds^2 .
$$
After the collars take the first row $(\kappa_0(s)+\epsilon_2,0)$, interpolating from $(m_0,0)$ by ordinary convex interpolation within the two flat parts of the reference profile. Choose $\epsilon_2>0$ small and $m_0$ much smaller than $\epsilon_2$. There is no need for oscillatory controls here. The last entry is $-m_0^2/\kappa$, small on this middle. To correct the endpoint rigid motion take three distinct interior points of the strictly curved top arc, where $\kappa_0$ has a fixed positive lower bound. The rotations about the three parallel conormal lines generate two in-plane translations and a rotation perpendicular to the plane. The rotations about the three tangents give two in-plane angular velocities and the remaining translation. For the latter assertion the three tangents are neither concurrent nor all parallel if one takes the top point and two symmetric nearby points with distinct tangent directions. The tilted tangents meet above the horizontal tangent by strict convexity. These three lines give independent planar line coordinates. Smooth compactly supported normal-curvature and mixed-entry controls centered at the three points retain full rank.

In the limit the reference frame and position fit both target ends exactly. The end-map derivative with respect to these controls is uniformly invertible, since the limiting geometry is the same up to a rigid motion for every clock. The errors in value and derivative tend to zero as $\lambda,\epsilon_1,\epsilon_2,m_0$ and the collar thicknesses tend to zero in the indicated choices. This follows by integrating the frame equations with uniformly small changes of the first row, including on the auxiliary intervals. Thus small smooth correcting parameters give the exact end data for all clocks by the implicit function theorem. On the control supports the last entry $(\tau^2-m_0^2)/\kappa$ stays small and the curvature margin persists. The same argument works after choosing successively smaller parameter values, by the uniform inverse bound. Choose one fixed set of positive values only after imposing the smallness requirements below.

The oriented Gauss–Codazzi continuation in the common-connector proof now gives a genuine exact strip of some positive width uniform over all clocks. The original wall portions are retained, including open overlaps at both ends. With coordinates $s,z$, its immersion $Y$ satisfies at $z=0$
$$
       Y_s=T,\quad Y_z=P_*,\qquad Y_{ss}=\kappa N,\quad Y_{sz}=\tau N .
$$
Consequently its centerline positions and tangents converge to the reference ones, as do the second derivative in $s$ and the first derivative in $s$ of the conormal. We do not require the pure transverse second derivative $Y_{zz}$ to approach that of the original roof.

## Real insertion in every placement

We detail the first-order extension step because the hyperbolic strip width can be much smaller than the initial error in the position of the centerline. On the original side write $v$ for meridian arclength from the same starting height. Its material label is $m=s_{\rm ax}+a(v)\theta(s_{\rm ax})$, with $s_{\rm ax}$ the axis station. Put
$$
                 x=m-J-a(v)\Theta .
$$
At $\lambda=0$ the old meridian at $J$ is exactly $x=0$ for all placements. On either flat end $x$ is signed longitudinal arclength from its mark, also for positive $\lambda$. Use a fixed material coordinate change from $s,z$ to $x,v$ which is $x=z,v=s$ except near the outer end, and there is
$$
   x=(s-l)\sin\epsilon_1+z\cos\epsilon_1,\qquad
   v=l+(s-l)\cos\epsilon_1-z\sin\epsilon_1 .
$$
For instance replace $\epsilon_1$ by a smooth multiple of that angle which equals it near the end. This is a near-identity change on a fixed rectangle. On an extension of the centerline into either wall these formulas agree with ordinary flat development. We must also align the material collars exactly where their geodesic Fermi lines might leave the flat side.

For this purpose replace the indicated change near either endpoint by the **true intrinsic** map to its collar coordinates $x,y$, using $v=y$ at the inner end and $v=l-y$ at the outer. This map is independent of all clocks. To see the uniform bounds, rescale both horizontal and vertical collar coordinates and both geodesic Fermi coordinates by dividing lengths by the collar thickness $\sigma$. In these coordinates the collar metric after the same rescaling has coefficient $J_{\rm col}(\sigma y')$ with
$$
        J_{\rm col}(\sigma y')=1+O(m_0^2\sigma^2)
$$
in each fixed smooth norm on bounded intervals in $y'$. This follows by integrating $\widetilde J''(y')=m_0^2\sigma^2 f(y')^2\widetilde J(y')$ with $\widetilde J(y')=J_{\rm col}(\sigma y')$. The geodesic and normal exponential equations in a fixed small scaled rectangle then give a change differing from the displayed flat formulas by $O(m_0^2\sigma^2)$ in the scaled $C^2$ norm. Use a fixed cutoff there, exact on a still smaller rectangle and vanishing outside. In the unscaled coordinates the error in second derivatives is $O(m_0^2\sigma)$. At the inner end apply the same argument with zero angle. Thus this entire material coordinate change is defined on a **fixed** rectangle, tends to the identity in $C^2$ in the order $(z,s)$, and is a diffeomorphism onto its image. By shrinking the exact strip width, the two seams with the original wall regions lie entirely inside the neighborhoods with exact collar identification. In these neighborhoods all points on the wall side agree exactly with the old placement. Denote the old background immersion in the adjusted material coordinates by $F$.

Set
$$
       U(s)=Y(s,0)-F(s,0),\qquad V(s)=Y_z(s,0)-F_z(s,0).
$$
The background maps come from one fixed smooth family converging with all required derivatives as $\lambda\to0$ before those small coordinate changes. The preceding estimates give, uniformly in the clocks,
$$
                          \|U\|_{C^2}+\|V\|_{C^1}=o(1).              \tag{1}
$$
They vanish on the extensions into the old walls. Extend by zero where needed. For $0<s<l$ let $d(s)=s(l-s)/l$ and take smooth cutoffs $\chi$ supported in $(-1,1)$ and equal to one near zero, and $\varphi$ supported there with integral one. Add to $F$ the displacement
$$
 \chi\!\left(\frac{z}{c_1 d(s)}\right)
       \left[U(s)+z\int\varphi(r)V(s-zr)\,dr\right],                \tag{2}
$$
zero elsewhere, with fixed small $c_1>0$. Its support remains in the unpaid upper region between the two vertical walls. Indeed the centerline meets each wall transversely, with uniformly small deviation from a right angle. The corresponding material width can be fixed before the smallness choice in (1).

Formula (2) realizes both centerline data exactly. Its $C^2$ norm tends to zero by (1). In the twice differentiated integral any occurrence of $zV''(s-zr)$ is integrated by parts in $r$, leaving only a derivative of the fixed kernel factors and $V'$. The uncut displacement and its first derivatives cost $o(1)d^2$ and $o(1)d$ on the support, by vanishing of $U,U',V$ at both ends. The cutoff derivatives are bounded by constants times $d^{-1},d^{-2}$. For fixed choices, smoothness across the vertices of the support follows from flatness to all orders at the ends. The two original walls are thus preserved. Denote the modified background by $F_1$.

Finally inside the true strip replace $F_1$ by
$$
                    F_1+\zeta(z)(Y-F_1).
$$
Take an even smooth logarithmic cutoff equal to one for $|z|$ sufficiently small and zero before the edge of the strip, with $|z\zeta'|+|z^2\zeta''|$ as small as desired. End the construction within the common wall extensions where $Y=F_1$. The two maps agree to first order along $z=0$ so the displacement and first derivatives in this formula cost $O(z^2)$ and $O(|z|)$. After fixing the data, the second form in the transition is arbitrarily close to a convex interpolation of the centerline second forms, by shrinking the outer support and the logarithmic derivative bounds. Their metrics there agree. Thus the absolute principal curvatures remain strictly below one with a uniform margin. The last replacement can be made arbitrarily small in $C^1$, regardless of the width available. The preceding controlled extension was essential for this conclusion.

## Global normal radius and all integral conditions

Use the same construction at both internal stations and reflect it for the lower bridges, with disjoint supports. At every clock the closed result is arbitrarily close in $C^1$ to the fixed smoothed carrier and has a strict curvature bound below one independent of the last choices. In fact the old curvature margin and the connector centerline margins persist through the auxiliary operations and the convex interpolation. These checks are on the actual new closed surface. On short intrinsic pairs the chord lower bound and normal displacement estimate from the linked arm give
$$
       2\rho\,|N(p)\cdot(q-p)|\le |q-p|^2
$$
for some $\rho>1$. One can use a uniform local graph size for this step by the $C^1$ closeness to the fixed background. Pairs away from the diagonal retain the strict inequality at a slightly smaller $\rho>1$ by compactness. The same estimates give immersion and injectivity. Hence the full normal radius exceeds one, including pairs between a bridge and the old roof or the opposite arm. The strict diameter and displacement bounds survive. The moving curvature of each attachment can be read on the unchanged hard wall itself.

We explain the corrections because an additional exact bridge separates the available area controls. On each upper arm the bridge divides the free material into two parts, one toward the middle and one toward the terminal end. For the moment retain a narrow central rigid collar and the terminal caps. Use the same designated exact open subsets at all clocks. Their area forms have no discrepancy. The four equations for an upper arm are constancy of the area on each of the two sides of the bridge, and constancy of the changes of volume and integrated mean curvature relative to the unmodified arm. For the last two use the local differences of the usual integrals over the modified parts. These have compact interior support. Sum over arms and reflections to recover the closed identities. All targets can be taken at the zero clocks.

For one scalar area control use a normal bump in the upper central straight, away from the central collar, with nonzero transverse curvature. For the other three take normal bumps on the terminal side of the bridge with independent first variations in area, volume and integrated mean curvature. Here are details of the choice. Use one longitudinal label well inside the active part of the second cell at the initial time for each of three fixed profile values. The smooth parallel arclength bounds and the common total turn of each cell up to $O(\lambda)$ keep their stations a fixed distance from the cell endpoints. The axis curvature is bounded below there at every clock. At the horizontal top tangent the longitudinal curvature is zero. At two symmetric profile points with tilted normal the transverse curvature $k_1$ is the same but different from its top value $k_2$. For example use normal angles $\pi/4$ and $3\pi/4$ above the horizontal before smoothing, since the curvature radii of the elliptical parallel are strictly different there from the value at the top. The longitudinal principal curvatures $l_1,l_2$ at the two points have opposite strict signs. The three response rows, up to universal nonzero factors and column order, are
$$
   (1,k_1+l_1,k_1l_1),\qquad
   (1,k_1+l_2,k_1l_2),\qquad (1,k_2,0).
$$
The determinant is nonzero by $k_1\ne0$, $k_1\ne k_2$ and $l_1\ne l_2$. This uses the normal first variations with densities $1$, twice the signed mean curvature and the Gaussian curvature, as in the [two-corridor construction](R940-two-isometric-corridors-join-both-complete-caps-of-a-tall-closed-moving-U-through-one-negative-and-one-flat-side.md). Fixed sufficiently narrow bumps preserve invertibility uniformly. These three have no effect on the central-side area. The four derivatives therefore have full rank.

All errors to be corrected can be made uniformly small. The old registration has constant area form, and (2) has small $C^2$ norm on a fixed domain. The last high-derivative insertion occupies arbitrarily small area and has uniformly bounded curvature. The volume and mean curvature errors relative to the old arm tend to zero as well. Control supports can be fixed in advance away from those insertions. The uniform implicit function theorem restores the four integrals by small smooth corrections for every clock, with no changes to the exact pieces or loss of the normal margin. For each resulting free disk use the compactly supported divergence construction in the two-corridor proof to fix its area form throughout, relative to its prescribed collars. The area differences have zero integrals and compact interior support because the adjacent material metrics already agree on open collars. This is only a change of labels in the free interiors.

Finally designate as the common region the two connected equatorial wall passages including the low vertical portions around both end caps, and the upper and lower bridges at the two internal stations. More explicitly, the passages form an annulus whose two boundary components lie near $|y|=.095$ and each pair of transverse strips crosses the corresponding upper or lower disk between the passages. Make the longitudinal boundary slightly inside $.095$ and choose the bridge overlaps within the true open wall intervals. Round off corners within the exact regions. Two disjoint crosscuts of each disk leave three disks, for six in total. The central and terminal high pieces retained for the integral bookkeeping need not be part of this designated region. The global area registration has fixed them as well. For a future common-metric completion one can change all six disk interiors including those extra high pieces.

This placement establishes that nonrigid full transverse annuli can coexist with the actual normal neighborhood and macroscopic displacements. No inference from this statement to isometric fillability of the intervening disks is used.
