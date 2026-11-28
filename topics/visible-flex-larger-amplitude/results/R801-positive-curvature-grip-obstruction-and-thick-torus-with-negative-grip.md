# R801. A positive-curvature grip obstruction and a different finite-thickness torus with a negative-curvature grip

A reference tube can have a large stroke and enough reach while its declared grip makes exact convergence impossible. The distinction depends on which *material points* are held. We first give an obstruction applying to all three-dimensional $C^2$ isometries for one proposed input. We then give a different preloaded metric and grip, prove a simultaneous quantitative tube and stroke estimate, and identify the remaining metric coefficient on its explicit carrier. That coefficient is not paid by the construction.

## 1. Propagation from a held open subset of an analytic elliptic region

Let $F_0$ be an analytic embedding on a connected material open set $U$ of an initially given surface with analytic metric $g$ and strictly positive Gaussian curvature there. If another $C^2$ isometric immersion $F$ agrees with $F_0$ on a nonempty open subset of $U$, it agrees throughout $U$.

Here is a justification starting at precisely the stated spatial regularity. Use local analytic geodesic coordinates $(x,y)$ with metric $b(x,y)^2dx^2+dy^2$. Such coordinates come from the analytic geodesic equation and initial analytic transversal. At a given point choose a fixed unit vector near a unit normal to $F$ and take the height $z=e\cdot F$. The Gauss formula gives $\nabla_g^2z=(e\cdot n)\operatorname{II}$. At a $C^2$ immersion it gives the Darboux equation
$$
 \det\nabla_g^2 z=W,\qquad W=K\det(g)(1-|\nabla_gz|^2)>0 .
$$
The Gauss equation at this regularity also follows by differentiating the frame equations distributionally; its algebraic curvature terms are continuous, so the equality is pointwise. Change the sign of the height if necessary so its covariant Hessian is positive definite on a small neighborhood. Since $\Gamma^j_{yy}=0$, one has $z_{yy}>0$ there. Write $P=\Gamma^j_{xx} z_j$ and $J=\Gamma^j_{xy} z_j$. Thus
$$
 (z_{xx}-P)z_{yy}-(z_{xy}-J)^2=W .
$$
Change variables from $(x,y)$ to $(x,p=z_y)$, with $u=z-yp$. Then $u_p=-y$, $u_x=z_x$ and $u$ is $C^2$. The equation becomes the ordinary quasilinear elliptic equation
$$
 u_{xx}+2J u_{xp}+(J^2+W)u_{pp}=P.
$$
The coefficients are analytic functions of $(x,p,u_p,u_x)$ and the determinant of the coefficient matrix is $W>0$. On a smaller closed neighborhood the equation is uniformly elliptic. Its coefficients evaluated on the $C^2$ solution are $C^1$; local linear Schauder regularity first gives $C^{2,\alpha}$ and then, by differentiating the equation and bootstrapping, $C^3$ and higher regularity. Interior analytic regularity of the analytic nonlinear elliptic equation gives analytic $u$. Recover $y=-u_p$ by the analytic inverse function theorem since $u_{pp}=-1/z_{yy}\ne0$, and recover $z$. Three linearly independent choices of directions sufficiently close to the original normal give analyticity of the three coordinate functions of $F$. Thus the ordinary analytic identity theorem gives the asserted propagation. This argument concerns exact isometries, not an inequality for arbitrary fields having only small $C^0$ metric error.

A primary account of the interior analytic theorem and its regularity hypotheses is C. B. Morrey, *Multiple Integrals in the Calculus of Variations*, §5.8, pp. 170–176, especially equation (5.8.1) and the ellipticity condition (5.8.2). [Author's text, public university copy](https://www.math.sci.hokudai.ac.jp/~jimbo/morrey.pdf)

## 2. What goes wrong with the original full cross-sectional grip

Take an initially unit circular planar centerline with one tiny smooth-enough concave modification at its rightmost station, entirely inside $|\theta|<.001$. Form its full radius-$a$ tube, $a=.09$. Prescribe as grip the *entire meridian circle* at every centerline station of $|\theta|\le.25$. The argument does not depend on the exact smooth profile of the small modification. Outside it the centerline at time zero is the original unit circle. Use true centerline arclength $s$, and let $v=0$ be the outside radial direction in the normal circle. The open outer half $-\pi/2<v<\pi/2$ away from the single closed modification interval is a connected analytic region of positive curvature. Its intersection with the grip has open interior. Section 1 fixes that whole component pointwise in every exact isometry. The part over the modification was already fixed by the stated grip. Continuity gives the two boundary circles also.

At every remaining material point a meridian arc to one of these fixed points has true intrinsic length at most $\pi a/2$. This same path length holds in both surfaces. Thus every point of either image is at Euclidean distance at most $\pi a/2$ from the common fixed set, giving
$$
 d_H(F(M),F_0(M))\le\pi a/2<.142 .
$$
Here $D_0\ge2.18$ from the unmodified opposite side stations. Therefore this input cannot admit the required $.2D_0$ stroke by any exact $C^2$ isometry with the stated grip. The proof neither assumes that the deformed material meridians remain circles nor restricts the ambient displacement field.

## 3. Another actual input

Use a planar curve first defined by prescribing its radius of curvature in its normal-angle coordinate $\theta$. Let $W$ be symmetric about $\pi/2$ on $[0,\pi]$, vanish on the two end intervals of width $.25$, and equal one on $[.27,\pi-.27]$. On the two intervening strips use the increasing ramp $35x^4-84x^5+70x^6-20x^7$ on $[0,1]$, or its reverse. Extend with period $\pi$. Its integral over that period is $A=\pi-.52$ by ramp symmetry. Let $B$ be the normalized nonnegative function proportional to $(1-((\theta-\pi/2)/.14)^2)_+^6$ on $[0,\pi]$, again extended with period $\pi$, with integral one over the period. For $0\le t\le\pi/2$ define
$$
 R_t(\theta)=1+.8\sin^2 t\,[A B(\theta)-W(\theta)]\ge .2,\qquad
 G_t(\theta)=(1,0)+\int_0^\theta R_t(u)(-\sin u,\cos u)\,du .
$$
The zero first Fourier moments needed for position closure follow from $\pi$-periodicity and antiperiodicity of $(-\sin u,\cos u)$. The perimeter is exactly $2\pi$. The tangent makes one positive turn, with positive speed and curvature $1/R_t$. Indeed for every $\theta_0$ the support projection on $(\cos\theta_0,\sin\theta_0)$ has its unique maximum there, by the derivative sign on the two half periods. Thus this is a strictly convex embedded curve. Its signed parallel curves at inward offsets less than $.2$ and arbitrary outward offsets are embedded by the same normal-angle argument (radius $R_t-q$ or $R_t+q$). Different offset curves are nested because their support functions differ by the offset scalar. This proves that $G_t$ has reach at least $.2$ as a plane curve, and likewise in space by orthogonal projection onto its plane.

Preload the *left* head, away from the intended grip. With $\ell=.001$ and $\eta=(\theta-\pi)/\ell$ in the appropriate local lift, put
$$
 D(\theta)=\frac{\ell^2}{6}(1-\eta^2)_+^6,\qquad
 \gamma_t(\theta)=G_t(\theta)+(D(\theta),0).
$$
Use the periodic extension with a single bump per $2\pi$. This entire piece lies inside a common unit-radius arc about $\theta=\pi$ which moves by translation. Hence the perturbation makes the same change of perimeter at every phase, and the complete curve has one fixed total length $P$. Let $s$ be arclength from $\theta=0$, modulo $P$. The orientation is counterclockwise. Write $T=\gamma_s$, $n=(T_y,-T_x)$ for its planar outward normal, and $\kappa=\det(\gamma_\theta,\gamma_{\theta\theta})/|\gamma_\theta|^3$ for signed curvature. At phase zero the modification changes $D''(\pi)=-2$, so the tangent is $(0,-1)$ and the signed curvature there is $-1$ instead of $+1$. A true open negative-curvature interval of the centerline has been created.

The time-dependent closed torus is now
$$
 X_t(s,v)=\gamma_t(s)+a[\cos v\,n_t(s)+\sin v\,e_Z],\qquad a=.09,\quad v\bmod2\pi .
$$
All coordinates are world coordinates; no phasewise fitting or extra rigid motion follows this definition. Its new initial metric is the exact pullback from $X_0$.

## 4. Signed radius for the entire preloaded curve and tube

One has $|D|\le1.67\,10^{-7}$, $|D'|\le.002$ and $|D''|\le2$. For the last bound use $D''=-2(1-\eta^2)^4(1-11\eta^2)$ on the unit interval of support; its absolute factor before 2 is at most one (differentiate in $\eta^2$). Tangent vector speed was one on the perturbed arc. Thus the difference between its original and modified *unit* tangent or unit normal is less than $.0041$, by normalizing vectors with length at least $.998$.

We prove the directed two-point normal bound at radius $.16$. For an original pair with chord vector $d$ of length $|d|\ge .02$ the convex curve satisfies $|d\cdot n_p|\le |d|^2/(2\cdot.2)$. Its perturbed chord changes by at most $3.34\,10^{-7}$. Its normal-direction pairing increases by at most $.0041|d|+3.34\,10^{-7}$. Meanwhile the difference between the radius-$.16$ and radius-$.2$ bounds on the original chord is $.625|d|^2$. Even after subtracting $2(3.34\,10^{-7})|d|/.32$ for the change of chord in the smaller-radius expression, this surplus exceeds the preceding increase, throughout $|d|\ge .02$.

For shorter original chords with neither endpoint affected, keep the original inequality. If either endpoint is affected, the other lies within $|\theta-\pi|<.023$. To see this, reflect the normal angles about $\pi$ and subtract the translation of the left semicircle head. On its first quarter of the original normal range the absolute vertical departure is nondecreasing in the angular distance from the head, and it equals $\sin|\theta-\pi|$ for that distance up to $.25$. Such an original chord to the changed interval has vertical component greater than $.02$ beyond $.023$. On the opposite half, the horizontal separation from the head is larger than $.9$: by symmetry the quarter-turn stations have horizontal coordinate halfway between the two opposite head coordinates, and the width is at least two by the support computation in Section 5. Near the head use the vertical Cartesian coordinate $\zeta$, translated if necessary. The horizontal graph is a translated signed square root $\pm\sqrt{1-\zeta^2}$ plus the actual $D$ in its inverse angle coordinate. On this short arc
$$
 |X''(\zeta)|\le(1-.023^2)^{-3/2}
          +2(1-.023^2)^{-1}+.002(.023)(1-.023^2)^{-3/2}<3.02 .
$$
Taylor's formula then gives $|(q-p)\cdot n_p|\le(3.02/2)|q-p|^2$. These nearby points cannot coincide because $\zeta$ is strictly monotone. More distant labels remain distinct by the perturbation size, and the same test proves regularity and simplicity at every phase.

Both signs of all planar normals have therefore been controlled at radius $.16$. For space normals the planar projection onto the normal line to the curve only decreases the bound, since all chords are planar. If a point had two closest projections at distance $u<.16$, equal squared distances and this directed bound would yield $|q-p|^2\le(u/.16)|q-p|^2$, impossible. Conversely the normal map is unique in that range; the normal ball inequality compares directly with all other base points. Thus the preloaded curve has full reach at least $.16$.

In its normal bundle the torus normals are radial and the parallel tubed surfaces have normal fiber radius $a+u$. For $|u|<\min(a,.16-a)=.07$, this is positive and strictly below the known curve reach. All signed fiber positions over different base points and different radial lengths are distinct, and the angular coordinate of each nonzero normal vector is unique. Hence
$$
 \operatorname{reach}(X_t)\ge .07\qquad\hbox{for all }t.
$$
The initial curve lies in the radius-$1+1.67\,10^{-7}$ disk about the origin; the initial tube lies in the radius-$1+a+1.67\,10^{-7}$ spatial ball. Two opposite unmodified side stations show $2.18\le D_0<2.181$. In particular $.07>.03D_0$. This is a finite interval with a positive margin; it does not use any limit of sheet thicknesses or corrugation frequencies.

## 5. Diameter, displacement and the actual grip

At $\theta=\pi$ the left head displacement is entirely horizontal. The negative horizontal coordinate changes by
$$
 f_\pi=.8\left[A\int_0^\pi B(u)\sin u\,du-\int_0^\pi W(u)\sin u\,du\right]
 \ge .8[(\pi-.54)\cos(.14)-2\cos(.25)]>.509 .
$$
The right head stays at $(1,0)$ with the same tangent, and the dent at $\pi$ stays the same relative to the moving left head. The displayed lower bound is in fact above $.510$, leaving more than the tiny allowance needed for the dent and the initial-diameter estimate. Taking outside-fiber points on these heads shows both that a final point is more than $.509$ beyond the initial negative-horizontal support and that $D_1-D_0>.509$. Consequently the endpoint Hausdorff distance exceeds $.509>.2D_0$, and its quotient by all Euclidean rigid motions is at least $(D_1-D_0)/2>.2545$.

The designated grip is *only*
$$
 |s|\le .248,\qquad |v-\pi|\le .10 ,
$$
using the signed neighborhoods of the corresponding periodic coordinates. Near $\theta=0$, $s=\theta$ for all the indicated positive and negative stations, because $R_t=1$, the head is fixed, the dent is on the other head, and all total periods agree. The whole grip therefore fixes material points individually. At $v=\pi$ the two extreme stations have separation $2(1-a)\sin(.248)>.446>.2D_0$. This open patch is entirely in the negative Gaussian-curvature region of the initial surface. No positive-curvature component intersects it. On the undented unit-circle part the characteristic slopes in the negative half satisfy $|ds/dv|=\sqrt{a/(|\cos v|(1+a\cos v))}\ge .30$, from the two normal principal curvatures or directly from $\operatorname{II}=0$ on a characteristic tangent. A characteristic travelling from the designated angular interval to either nearest parabolic boundary requires longitudinal displacement at least $.30(\pi/2-.10)>.441$. This exceeds the half-width $.248$ of the held patch, so its elementary two-characteristic domain of dependence does not reach that boundary. This is a statement about the original hyperbolic characteristic geometry; it is not a global existence theorem.

The angular cutoff matters. If every deformed coordinate function were globally analytic in $v$ on each entire meridian, equality on the open angular sector would force that complete meridian to be fixed. The new physical problem imposes no such angular analyticity and releases every material point outside the displayed grip. In a finite approximation actual nonanalytic angularly supported displacement components are available, for instance compactly supported splines. The carrier itself happens to keep more points stationary; this is not a boundary condition on future fields.

## 6. Metric bill and scope

The Frenet identities $T_s=-\kappa n$, $n_s=\kappa T$ give
$$
 (X_t)^*e=(1+a\kappa_t(s)\cos v)^2\,ds^2+a^2\,dv^2 .
$$
Thus two components, the mixed component and the full meridian length component, equal the true initial tensor exactly on every point and phase. The longitudinal component must still be corrected. It can genuinely differ: on the moving curvature plateau where $B=0$ and $W=1$ the true centerline curvature is $1/.2=5$ at the last phase, whereas the corresponding initial arclength stations outside the tiny dent have curvature one. All longitudinal stations start from the same fixed arclength domain; no stage is permitted to refit this metric.

For this tube the initially induced positive total Gaussian curvature equals $2\int |\kappa|\,ds$, by integrating the two principal curvatures against area around each normal fiber. This is strictly greater than $4\pi$ because the embedded planar centerline turns through $2\pi$ and contains a true negatively turning arc. This matters when comparing with the well-known tight-torus rigidity hypothesis requiring positive total curvature $4\pi$; it does not assert the new surface is flexible. For the exact scope of that hypothesis see Q. Han and F.-H. Lin, *On the isometric embedding of torus in R³*, pp. 198–203, especially their statement of Nirenberg's theorem, Theorem 2.3. [Primary paper](https://intlpress.com/site/pub/files/_fulltext/journals/maa/2008/0015/0002/MAA-2008-0015-0002-a006.pdf)

The companion source evaluates $X,X_s,X_v,X_{ss},X_{sv},X_{vv}$ on both full material periods. It integrates the true support-angle track and inverts true arclength. Its numerical quadrature is not an interval certificate. The explicit closed carrier has the required finite reach, grip, whole-image displacement and rigid-motion-quotient separation while paying two of three Gram components. Existence of a continuous strongly moving family with the remaining initial component also paid is open for this input.
