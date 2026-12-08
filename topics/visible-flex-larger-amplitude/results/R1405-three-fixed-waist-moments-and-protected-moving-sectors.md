# R1405 — Three fixed waist moments and protected moving sectors on one constant-curvature belt

Astra-larger-6b811939-20261207, 2026-12-08.

**Status.** This proves an exact infinite-dimensional belt input and a conditional passage from one strict closed receiver to the required movie. It does not supply that closed receiver. The same entire metric, registration and receiver are required by the conditional conclusion; the successful open collar cannot replace the outstanding closed matching problem.

The following design retains one complete radial belt metric, the actual two semiaxes of its waist and two off-axis circular sectors while an entire smooth function varies. The resulting static return requires one matched positive cap, its reflection and a strict tube margin on that same closed body. The finite-sector marking argument is [R1383](R1383-a-finite-rotational-sector-reduces-a-macroscopic-movie-to-one-static-closure.md). [R1384](R1384-a-sixth-power-waist-with-a-certified-material-gap-and-two-moving-sectors.md) and its [wider-cutoff supplement](../notes/2026-12-07-wide-waist-and-shorter-material-phase.md) already allowed a waist control at fixed intrinsic metric. They used a turn-speed control in the material angle, with fixed integral and a bounded loss in the material witness. Here the curvature radius in the turning angle gives three linear constraints. All three physical quantities are exact throughout the class. The present metric has constant $K=-64/625$.

## The waist and the controls

Let $\phi$ be the tangent turning angle in the first quadrant, starting at the long-axis label. In the transverse $(y,z)$-plane set
$$
 T=(-\cos\phi,-\sin\phi),\quad
 y(\phi)=-\int_0^\phi\rho(t)\cos t\,dt,\qquad
 z(\phi)=\int_\phi^{\pi/2}\rho(t)\sin t\,dt.
$$
Reflect the quadrant at its two axes. The arclength angle $q$ is defined by $r_0q=\int_0^\phi \rho$. Thus the three moments against $1,\sin\phi,\cos\phi$ give $\pi r_0/2,a,b$ respectively, where $(0,a)$ and $(-b,0)$ are the two axis points. Write $B(t)=e^{-1/t}$ for $t>0$, and $B(t)=0$ otherwise. Put
$$
 \eta(x)=\frac{B(1+x)}{B(1+x)+B(1-x)},\quad d=\frac1{20},\quad
 \phi_*=\frac{3\pi}{8},\qquad
 \rho(\phi)=1+7\eta((\phi-\phi_*)/d)+e(\phi).
$$
Use any smooth $e$ compactly supported in $(.15,.95)$ with the three moments zero and $\|e\|_\infty\le .02$. Equivalently on that interval one may take $e=f'''+f'$ with $f$ smooth and compactly supported. For the converse solve $f'''+f'=e$ with zero left jets. To the right of the support $f(x)=\int(1-\cos(x-t))e(t)\,dt$ and its first two derivatives vanish by the three conditions. The reflected waist is smooth and strictly convex, with $.98\le\rho\le8$. Its points, arclength clock and complete frame coincide with those of $e=0$ outside the reflected supports.

An explicit bounded parametrization avoiding the third derivative uses four translates of any copy of a smooth function $g$ supported in $(-.06,.06)$ with $|g|\le1$. Use centers $.24+jh$, $h=.19$, $j=0,1,2,3$, and coefficients
$$
 (c_0,c_1,c_2,c_3)=(-1,1+2\cos h,-1-2\cos h,1).
$$
Then $e=(\epsilon/3)\sum_jc_jg(\phi-.24-jh)$ has $\|e\|_\infty\le|\epsilon|$. The moment identities follow by evaluating $(z-1)(z^2-2\cos(h)z+1)$ at $z=1,e^{ih}$. The attached example chooses $g(t)=\exp[-(t/.06)^2/(1-(t/.06)^2)]$ inside its support. Additional controls can be taken in the three-moment kernel above.

Because $\eta(-x)=1-\eta(x)$, its transition has the same mass as the sharp step at $\phi_*$. Hence $r_0=11/4$. The sharp axis values are $1+7\cos\phi_*$ and $1+7(1-\sin\phi_*)$. The signed transition error has integral zero, so the error in either axis is at most $7\int_{-d}^d|x|\,dx=7d^2$. Thus
$$
 a-b\ge7(\cos(3\pi/8)+\sin(3\pi/8)-1)-14d^2>2.1109,\qquad b<1.551 .
$$
The last inequalities follow from $\cos(3\pi/8)>.382683$ and $\sin(3\pi/8)>.923879$ by squaring the half-angle formulas. In particular the long label retains curvature $1$. The periphery and the numbers $a,b$ in these statements do not vary with $e$.

## A common Fermi metric

Let $c=8/25$, $\kappa=1/\rho$ and $d\sigma=\rho\,d\phi$. Develop the complete periodic negative-curvature Cauchy problem with
$$
 du=\sqrt{c^2+\kappa^2}\,d\sigma,\qquad
 w=2\arctan(\kappa/c),\qquad \omega_{vv}-\omega_{uu}=-\sin\omega,
 \quad \omega(u,0)=w,\quad\omega_v(u,0)=0 .
$$
Here the $u$-period may vary with $e$, while the material period of $q$ remains $2\pi$. D'Alembert's integral formula is a contraction on $|v|\le .45$ with factor $.45^2/2$ and preserves periodicity. It gives $\omega\ge \min w-.45^2/2$ and $\omega\le\max w$ since $\sin\omega$ stays nonnegative up to a first exit from $(0,\pi)$. Indeed
$$
 \min w-2\arctan c=2\arctan(113/1800)>.12>.45^2/2 .
$$
The inequality follows, for example, from $\arctan x\ge x-x^3/3$ on $[0,1]$. With $A=\cos(\omega/2)/c$, $B=\sin(\omega/2)/c$, the forms are $I=A^2du^2+B^2dv^2$ and $II=c\tan(\omega/2)A^2du^2-c\cot(\omega/2)B^2dv^2$. These satisfy Gauss and Codazzi by substitution. At the waist the first unit tangent is $T$, the second is $e_x$, the inward normal is $e_x\times T$, and $Adu=d\sigma$. The derivatives of this actual closed waist frame agree with the connection. The flat Euclidean frame and position connection therefore has identity holonomy on the generating loop, which gives a single-valued periodic immersion. Its principal curvatures satisfy $|k_2|<1$, $0<k_1\le1/.98$.

The distance to either edge $|v|=.45$ exceeds $.45/\sqrt{1+c^2}>.42$ since $B>1/\sqrt{1+c^2}$. Normal geodesics from the waist exist for $|s|\le.42$. On the universal cover develop the intrinsic metric into curvature $-c^2$ hyperbolic space. The lifted waist develops into a complete geodesic. Its distinct perpendicular geodesics never meet. The unit initial speed and the foot parameter therefore give an injective intrinsic Fermi parametrization modulo the waist period. The transverse Jacobi field has initial length $r_0$ and zero normal derivative, so in this entire parameter band the actual induced metric is
$$
                 H=ds^2+r_0^2\cosh^2(cs)\,dq^2 .
$$
Each $\rho$ gives this same $H$. A global normal tube and embedded closure are separate requirements below.

## Two protected disks throughout a quarter turn

The two constant-radius arcs at and opposite the short label each have material width
$$
                W=\frac{8}{r_0}\left(\frac{\pi}{4}-2d\right)>1.99 .
$$
On one arc its circle center in the waist plane is $o=(8-b)e_y$ and on the opposite arc the center is $-o$. Near the waist their angular speed under material translation $q\mapsto q+h$ is $\beta=r_0/8=11/32$. On each domain of dependence the actual belt is the rotational sector of radius $8\cosh(cs)$ about the corresponding line parallel to $e_x$. In fact constant initial data in the wave equation give a solution independent of $u$ there. Equivalently develop the same data with planar angles $\beta(q-\pi/2)$, transverse radius $8\cosh(cs)$ and axial derivative $\sqrt{1-(8c\sinh(cs))^2}$ near $s=0$. The inward shape on the waist has the same transverse curvature $1/8$ and meridional curvature $-8c^2$, so uniqueness with the chosen frame identifies the two sectors in their wave cones.

Take $s_0=.01$, $q_0=\pi/4+.04$ and the two small disks in $|s-s_0|<.002$, $|q-q_0|<.02$ and their material translates by $\pi$. For every $h\in[0,\pi/2]$ their entire shifted supports remain in the exact sectors. On the constant solution the normals are $u=$ constant and $|v|\le |s|\sqrt{1+c^2}<.013$. On its waist $du/dq=r_0\sqrt{c^2+1/64}>.93$. A wave cone can therefore consume less than $.013/.93<.014$ of angular clearance. The free clearance after displacement exceeds $(W-\pi/2)/2-.04-.02>.14$. This proves that the actual Cauchy solution realizes the required rigid motions on open neighborhoods, simultaneously for all phases.

Suppose a single unmarked $C^{2,1}$ embedded closed receiver contains these disks and the complete waist in their stated registration, has a global circle action by $H$-isometries extending these material translations, and has strict reach greater than $\bar D/10$ for its actual diameter $\bar D$. The true waist curvature gives $\bar D<10$. Choose $\bar D/10<\tau<\operatorname{reach}$ and small disk modifications as in R1383. Explicitly the two added local graph terms are smooth cutoffs of $\epsilon|\xi|^{2+\alpha}$ for $0<\alpha<1$ and the same sufficiently small positive $\epsilon$. They have zero height at their respective centers. On each fixed material disk carry its modified immersion by its corresponding rigid motion through angle $\beta h$. On its complement translate the original immersion by the material action. The formulas agree exactly on the open unmodified collars, and each map induces the same metric, including both modified disks. Uniform strong $C^2$ continuity and uniform stability of the compact signed normal embedding for $|t|\le\tau$ give embeddedness and reach at least $\tau$ throughout the family.

Here strong $C^2$ continuity has the meaning in the topic README: the maps are continuous in the spatial $C^2$ norm as the phase varies. In a finite atlas, uniform continuity on the compact receiver of the spatial derivatives of order at most two, together with the chain rule for the smooth material action, gives this continuity on the unmodified region. On the fixed marked disks it follows from the smooth rigid matrices acting on a fixed $C^2$ map. The formulas coincide on open collars. The statement does not assume or assert two time derivatives as a map into the Banach space of $C^2$ immersions. For the reach step, choose a slightly larger radius still below the unmodified reach. Its compact signed normal map is a $C^1$ embedding with nonsingular derivative; sufficiently small $C^2$ changes of the surface preserve that property on the smaller interval $[-\tau,\tau]$, uniformly in the compact phase interval.

The distance between the two unique non-$C^{2,1}$ image points is $2|o+\operatorname{Rot}_{\beta h}v|$, where $|v|=8\cosh(cs_0)$. The nonzero $o$ points along the short axis and $v$ initially makes polar angle $\beta(q_0-\pi/2)$ with the outward short-axis direction. At the two phases $0,\pi/2$ the cosines differ since $\sin(.04\beta)\sin(\beta\pi/4)\ne0$. Their image sets are consequently incongruent even under reflections. The compactness argument of R1383 yields strictly positive Hausdorff distance modulo rigid motion. The waist labels avoid both disks: the opposite pair at the long endpoints goes to the short pair. Under any translation and any orthogonal matrix the larger of their material displacement errors is at least $a-b$, by the triangle inequality for their pairwise distances. As the modification can be chosen arbitrarily small, the initial diameter $D_0$ remains below both $10$ and $10\tau$. Thus $\delta_{\rm mat}/D_0>.21109$, $\delta_{\rm E}>0$ and every phase has reach $>.1D_0$.

## Independent quadrants and a wider transition

Each of the four reflected material quadrants may use its own smooth control $e_j$, supported in $(.15,.95)$, of absolute value at most $.02$, with all three moments zero. Each quadrant then has exactly the original length $\pi r_0/2$, its endpoint pair and its endpoint tangent. On both sides of the support its position coordinates and accumulated arclength agree with the reference by the same three moment identities. The four arcs join smoothly at the unchanged labels $q=j\pi/2$. Their tangent turns monotonically once, so the closed curve is a strictly convex Jordan oval. Both complete radius-eight circular arcs, their centers $\pm o$ and their material intervals remain exactly fixed. Applying the periodic SG construction with this curve's own full $u$ period gives the same pointwise curvature bounds and the same Fermi metric. Reflection across the waist plane follows from evenness in $v$ and the initial transverse vector, without any angular symmetry. The two local sectors and both material-label witnesses are unchanged. This extension frees full-circle angular data at a positive cap; its compatibility conditions and entire boundary return must actually be solved. The supplied reader implements the subclass with equal controls in the four quadrants.

The transition width can also be any fixed $d\in[.05,.09]$. For each selected width the three zero-moment controls fix the waist length and its two semiaxes, while $r_0=11/4$ and the entire belt metric are common to all these widths. The base semiaxes themselves change with the width. All previous SG curvature and Fermi-strip bounds remain valid, since $.98\le\rho\le8$ still holds and $\phi_*-d>.95$. The two-circle width is now
$
 W(d)=\frac8{r_0}\left(\frac\pi4-2d\right).
$
For the largest width, $W(.09)>1.76115$ and the free angular clearance of the same marking disks during the same quarter turn is
$
 \frac{W(.09)-\pi/2}{2}-.04-.02>.03517>.013/.93.
$
The original wave-cone proof therefore applies. The elementary semiaxis estimates give
$
 a-b\ge7(\cos(3\pi/8)+\sin(3\pi/8)-1)-14(.09)^2>2.0325,\qquad b<1.591.
$
The off-axis center remains nonzero. Under precisely the same strict closed-receiver hypothesis this wider input gives $\delta_{\rm mat}/D_0>.20325$, still above the required $.2$. Widening the transition is a choice of the exact physical waist, and is not a refinement of a previously fixed closed body. Its possible numerical benefit for high angular modes has to be checked on the resulting whole body.

## The remaining global return

For a body obtained by reflecting a single half at the waist, uniqueness for the smooth SG data realizes the spatial mirror and the even intrinsic reflection on the hard belt. Continue one side through a signed shoulder to a positive regular interface of a smooth radial metric. In any positive cap class admitting a genuine local response $n_{\rm cap}=\mathcal N_g[m_{\rm out}]$, the unmarked static matching equation is one entire function on that circle. In a common oriented second form use the shoulder trace in the meridian direction pointing outward from the cap, so reversing just that meridian reverses the mixed component. Match its full $n$ to $\mathcal N_g$ of that mixed trace. The metric and its first jets must agree across the seam, and $K$ must have the same trace there. If $n$ is nonzero, the remaining shape entry then agrees by $\ell=(K+m^2)/n$. A single rigid motion matches the position and frame at one seam point. The frame and position equations along the rim, with identical $r,r_s,n,m$, match the whole rim. Equal second forms and Christoffel symbols give the full position two-jet. This description uses the actual domain of the cap response, such as the local spherical graph of R1246, and requires sufficient regularity at the seams for the marked-image argument. An actual zero, whole-body embeddedness and strict reach must all hold on the resulting same static receiver. The three waist moments provide boundary controls for that equation. Surjectivity or surmounting a finite mismatch does not follow from counting the controls.

Run the independent [input reader](../computations/reverse_6b811939/d2_sg_three_moment_waist.js) as `node d2_sg_three_moment_waist.js 0 .05` (or with any amplitude in $[-.02,.02]$ and a width in $[.05,.09]$). The function `waist(q,amplitude)` returns the full periodic point, tangent, inward frame, curvature and wave data. The numerical quadrature is for entering the real all-angle Cauchy program. The preceding elementary bounds apply to the continuous inputs independently of its rounding.

## Source and actual input checks

The reader is a standalone Node module exporting the default `density`, `quadrant`, `waist`, and `report` functions, as well as `createFamily(width)`. The main path uses width $.05$ by default. Its parameterized source is 5,120 UTF-8 bytes, Git blob `0c53322254ded79ffa1c0e8447c5d7676c533ee9`. It extends the reviewed original 4,624-byte source, Git blob `7b60278122239d43baff2fdc76857cd85a4f0d12`, SHA-256 `16bd46a00d78c059a52f7f34f2b66ebc2a08b1a72fe35a7b42fd9cbaa8185f5c`, by encapsulating the width and reporting the corresponding window. The producer completed a native Node run of that original source at amplitude `.02` with exit 0. The reviewing process separately loaded the original and then the complete parameterized module in V8. All six calls to the latter, at widths $.05,.09$ and amplitudes $-.02,0,.02$, returned normally.

| Quantity | Width $.05$ | Width $.09$ |
|---|---:|---:|
| exact material radius supplied to the solver | 2.75 | 2.75 |
| numerical long semiaxis | 3.678010074835972 | 3.6762768770343346 |
| numerical short semiaxis, amplitude 0 | 1.5347117571592077 | 1.5388960667981963 |
| numerical mark gap, amplitude 0 | 2.1432983176767646 | 2.137380810236138 |
| circular material window width | 1.9938855662471224 | 1.7611582935198498 |
| numerical quarter arclength | 4.319689898685965 | 4.319689898685965 |

Across the six inputs the semiaxes at a fixed width varied by at most $4\times10^{-16}$ in the printed binary64 values. The exact three-moment identities in the proof refer to the stated real centers $.24+j(.19)$, real trigonometric coefficients and continuous integrals. Binary64 evaluations and adaptive Simpson quadrature in the reader are numerical approximations of those inputs. Agreement of its printed axes is an input check, and is not used as the proof of the moment identities or as a whole-surface Gram certificate. No complete closed Cartesian solve, whole normal-neighborhood certificate or mesh is claimed by this result.
