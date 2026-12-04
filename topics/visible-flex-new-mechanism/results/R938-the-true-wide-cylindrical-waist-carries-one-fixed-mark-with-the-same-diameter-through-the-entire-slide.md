# A true low-curvature arc of the wide cylindrical waist carries one fixed mark through every material phase

**Conditional transfer for the wide waist.** Suppose a closed static carrier retains the actual cylindrical waist of seam halfheight $0.01$ and has the required rotational metric. If its reach exceeds one tenth of its diameter with strict room, the material motion, visible-image distinction and diameter can all be paid on this carrier, even for an asymmetric exterior. The same statement applies to a refinement sequence with a common reach margin. It uses neither a separate cap pose nor a centered ball bound on the unknown exterior. For a horizontal mirror which exchanges the two material hemispheres, the original target reach $D/10$ suffices even at equality. The complete isometric annulus, its registration and the original whole-surface reach are hypotheses. [True wide waist and its two circular arcs](R938-a-wider-smooth-waist-keeps-the-macroscopic-axis-gap-and-controls-its-high-angular-modes.md)

Let $\rho_t$, $0\le t\le T=\pi/2$, be the angular isometries of a fixed smooth material metric $g$, with ordinary smooth rotations in any pole charts. For an exact solution use one embedded $C^2$ map $X$ inducing $g$. For a fixed-target refinement use embeddings $X_j$ on the same material, with the same waist $X_j(z,u)=(\Gamma(u),z)$ at $|z|<0.01$, and errors $\varepsilon_j=\|X_j^*e-g\|_{g,\infty}$. Assume $g=dz^2+du^2$ on the true open waist. The spatial radius of curvature of the high circular waist arcs is $R=0.31$ and the low arcs have curvature $b=0.21$ and length greater than $2.01$ in the unit-speed label $u$. The two axial support values satisfy $A-B>0.9323$. Write $D_j=\operatorname{diam} X_j(M)$ and assume a common $\eta>0$ such that
$$
 \operatorname{reach}X_j(M)\ge D_j/10+\eta .
$$
The high circular arc bounds this reach from above by $R$. Hence $D_j<3.1$. The two long-axis points also give $D_j\ge2A>1.8646$.

### A fixed patch and an unchanged diameter

Center the angular itinerary of length $T$ in either low circular arc and let $u_0$ be its starting label. A patch $|u-u_0|<0.01$, $|z-0.003|<0.001$ and its entire sweep lie in the cylinder. The true ambient motion there is rotation $A_t$ about a vertical line at angular speed $b$. Choose a nonnegative smooth bump $\chi\le1$ in this patch, positive on a smaller open set. With $a=1/b$ and $e_r$ the horizontal unit vector pointing away from the chosen circle's center, replace the starting patch $P$ by $P_* = P-\mu\chi e_r$ for one fixed $\mu>0$.

Take $\mu<a(1-\cos(0.06b))$. At each marked label the midpoint of the two original waist points at the same height and material offsets $\pm0.06$ is exactly $P-a(1-\cos(0.06b))e_r$. Both neighbors remain on the true circular arc at every phase since $2(0.06+0.01)+T<2.01$. Thus every displaced point lies in the convex hull of the original static image, at every time. Furthermore, every original affected point $x$ lies on the straight vertical segment between the two original points $x\pm0.004e_z$. For any original point $y$ the parallelogram identity gives
$$
 |x-y|^2\le D_j^2-0.004^2 .
$$
No diameter endpoint is removed. The compact convex hull has the same diameter as its original compact surface, so the marked diameter equals $D_j$ at every phase and every level.

Use $Y_{j,t}=A_tP_*$ on the marked material patch and $Y_{j,t}=X_j\circ\rho_t$ elsewhere. These agree on a common open collar. The maps are strongly $C^2$-continuous in time, and the metric $g_*$ obtained by replacing $g$ by $P_*^*e$ on the bump is independent of $j,t$. Their whole-time Gram error is bounded by $\varepsilon_j$ and is exactly zero on the moving mark. The four labels giving the two axial chords have height zero and are untouched. Their distance changes from $2A$ to $2B$ at the common terminal phase. The triangle inequality after any rigid alignment gives
$$
 \delta_{\rm mat}\ge A-B>0.9323>0.3D_j .
$$

### One size for the full tube and all refinements

Here is a fixed positive size, including when $D_j$ varies with the numerical level. Use the material rectangle $V'=\{|u-u_0|<0.02,\ |z-0.003|<0.003\}$. The support has true intrinsic distance at least $\delta=0.001$ from its boundary. With $r_*=0.18<D_j/10$, the reach–distance bound gives
$$
 c_0=2r_*\sin\bigl(\min(\delta,\pi r_*)/(2r_*)\bigr)>0
$$
as a lower bound for every original spatial chord from an affected point to a point outside the moved $V'$. Indeed a path going outside first pays the intrinsic buffer on the true patch. [Uniform far-chord bound and its reach–distance source](R938-one-smooth-moving-bump-and-a-uniform-reach-buffer-transfer-a-static-carrier-to-all-refinements.md)

Let $M_i=1+\sup\|D^i(\chi e_r)\|$ for $i=1,2$ in the arclength and height coordinates, using Euclidean operator norms. Set
$$
 C_0=\frac{8}{r_*c_0}+\frac{20M_1}{c_0}+\frac8{c_0^2},\qquad
 \mu=\frac12\min\left\{a(1-\cos(0.06b)),\frac{0.05}{M_1},
 \frac1{M_2},\frac{c_0}{10},\frac{\eta}{2(0.31)^2 C_0}\right\}.
$$
Write $R_j=D_j/10+\eta$ and $r_j=D_j/10+\eta/2$. All $R_j\le0.31$. On the true cylinder the two original tangent columns are orthonormal. An operator variation $\mu M_1<0.05$ changes their cross product by at most $2\mu M_1+(\mu M_1)^2$ and the unit normal by less than $5\mu M_1$. For an affected ordered pair of old chord length at least $c_0$, the new inverse normal-ball radius is at most
$$
 \frac{1/R_j+10\mu M_1/c_0+4\mu/c_0^2}{(1-2\mu/c_0)^2}
 \le\frac1{R_j}+\mu C_0<\frac1{r_j}.
$$
Here $(1-x)^{-2}\le1+4x$ and $(1-x)^{-2}\le2$ for $0\le x\le1/5$.

For an affected pair of shorter chord length, both points belong to the same rigid copy of $V'$. Let $d$ be their distance in its planar $(u,z)$ coordinates. The true cylinder chord is at least $0.99d$, by its exact sine formula and $b|\Delta u|<0.01$. Its marked chord is at least $0.94d$. Taylor's formula along the straight material segment and normal orthogonality bound twice its normal component by $(b+\mu M_2)d^2$. The inverse normal-ball quotient is therefore below $1.21/0.94^2<1/0.31$. These same chord bounds give injectivity for affected pairs, and the first derivative estimate preserves immersion. Unaffected pairs retain the original tube. Thus every marked phase and level has reach at least $r_j$.

For a reproducible profile put $\chi=\chi_0((u-u_0)/0.01)\chi_0((z-0.003)/0.001)$, where $\chi_0(x)=\exp(1-1/(1-x^2))$ on $|x|<1$ and is zero elsewhere. Upper bounds on $M_1,M_2$ may replace the suprema. The physical volume of the displaced layer is
$$
 v=\int\left(\mu\chi-\frac{\mu^2\chi^2}{2a}\right)\,du\,dz>4.9\,10^{-6}\mu .
$$
The middle halves of the support coordinates give an area $10^{-5}$ and $\chi\ge\exp(-2/3)>1/2$ there. This supplies one common nonzero mark size and volume from the static tube margin.

### Unregistered images with a common positive distance bound

Let $\Omega_j$ be the unmarked bounded solid of volume $V_j$ and centroid $o_j$. The little solid between the two patch graphs has a fixed positive volume $v$ and starting centroid $c$. It is moved by $A_t$. According to the side of the original embedded surface, this solid is either removed or added. For addition the time-dependent term of the central moment $J(\Omega)=\int_\Omega|x-\bar x_\Omega|^2dx$ is $vV_j|A_t c-o_j|^2/(V_j+v)$. For removal it is $-vV_j|A_t c-o_j|^2/(V_j-v)$. This follows by expanding the central moment of a disjoint union, or subtracting its raw moments. The absolute coefficient is at least $vV_j/(V_j+v)$ in both cases.

A point on the low waist circle is at horizontal distance $a=1/b$ from the rotation axis. Each $o_j$ lies in the convex hull of the original boundary, hence within distance $D_j$ of that point. Its own horizontal distance from the axis is at least $a-D_j>1.66$. The horizontal distance of $c$ from the axis exceeds $4.7$ by the support and amplitude bounds. Write $\alpha=bT/2=0.21\pi/4$. The three observations at $0,T/2,T$ sample a cosine at $\theta-\alpha,\theta,\theta+\alpha$. Their range is at least $(1-\cos\alpha)/\sqrt2$, by comparing the endpoint difference and the midpoint minus the endpoint average. At least one observation differs from the first by half this range. As $1-\cos\alpha>0.0135$, at one of the two fixed nonzero phases
$$
 |J(\Omega_{j,t})-J(\Omega_{j,0})|>
 0.073\,\frac{vV_j}{V_j+v}.
$$
The material displacement and the image displacement may attain their respective bounds at different phases.

For example, put $V_{\min}=|B_{r_*/2}|$ and $A_{\max}=4|B_{3.1+r_*/2}|/r_*$. Each unmarked body contains a ball of radius $r_*/2$. Each marked boundary has area at most $A_{\max}$: its open two-sided tube of width $r_*/2$ has volume at least $r_*\,\mathrm{area}/4$ by the normal Jacobian, and fits in a ball of radius $3.1+r_*/2$ about any boundary point. The central-moment Hausdorff inequality therefore gives the following lower bound, uniform in $j$:
$$
 \delta_{\rm E}\ \ge\ \min\left\{\frac{r_*}{4},\
 \frac{8(0.073)vV_{\min}}
 {25 A_{\max}(3.1+r_*/4)^2(V_{\min}+v)}\right\}>0 .
$$
[Central-moment Hausdorff inequality](R938-one-smooth-moving-bump-and-a-uniform-reach-buffer-transfer-a-static-carrier-to-all-refinements.md)

The bump can be defined by any fixed smooth compactly supported profile and its actual volume reported with the chosen height. The bound distinguishes the full physical images under translations and reflections. Increasing the image displacement while retaining the full tube requires checking the admissible mark size on the realized surface. The currently tested Cartesian annuli retain substantial off-axis metric and rolling-ball defects. The transfer above applies after the required true static carrier or fixed-metric refinement has been furnished.

## A protected horizontal slab allows equality in the global reach requirement

Suppose instead that each static carrier only satisfies $\operatorname{reach}X_j(M)\ge r_j=D_j/10$. Assume that the intersection with a fixed open slab $|z|<z_0$, where $0.004<z_0\le0.01$, is exactly the corresponding true waist cylinder. The surface away from the waist can meet its radius-$r_j$ rolling balls, and can have a focal point at distance $r_j$. The following argument gives a common, strictly positive mark size under these hypotheses. A direct whole-surface height bound or the reflection argument below supplies this slab condition.

The unchanged high arc gives $0.18<r_j\le R=0.31$, $D_j\le3.1$. Use the same $V',c_0$ and profile. For an affected pair with original chord shorter than $c_0$, the preceding cylinder Taylor bound is already strictly stronger than $1/r_j$. For the other pairs it suffices to enclose their parameters in a compact set. In coordinates centered on the waist take $x$ in the compact swept support, $r\in[0.18,0.31]$, $|y-x|\in[c_0,3.1]$, and a unit vector $n_y$. Impose the closure of the slab constraint: either $y$ is on the fixed waist $|z|\le0.01$, or $|y_z|\ge z_0$. For every point $w$ in the fixed cylinder $|z|\le0.009$ with horizontal radial unit normal $N_w$ to the plane convex curve, impose the four old-ball inequalities
$$
 |y-w\pm rN_w|\ge r,\qquad |y-w\pm r n_y|\ge r .
$$
Here “radial” means normal to the planar waist at the given label, not direction from the world's origin. On the selected circular arc it is $e_r$ up to sign. These are closed constraints in fixed finite-dimensional variables, and every relevant original pair belongs to the set, regardless of its order as source and target.

None of the four squared ball gaps can vanish at $w=x$. For a ball centered at $x\pm rN_x$ containing $y$ on its boundary, vary the center smoothly with the two coordinates of $x$. The squared distance has a minimum there. The two derivatives of the center span the tangent plane of the cylinder: they are $e_z$ and $(1\pm rb)$ times the unit circle tangent, with the sign chosen for the normal. It follows that $y_z=x_z$ and $y=x\pm2rN_x$, since the zero chord is excluded. Conversely, a ball centered at $y\pm r n_y$ touching $x$ has its center at $x\pm rN_x$: vary $x$ on the actual waist to get the tangency. Then $y$ touches a ball centered at $x\pm rN_x$ and the same conclusion follows.

The slab puts such a $y$ on the known planar section at height $x_z$. At that height the ball centered at $x\pm rN_x$ is tangent to the true curve at $y$ as well. To see this without assuming any surface smoothness in a limit, its center in the reverse case is also $y\pm rn_y$; in the forward case use the actual fixed waist's own ball inequality against every waist label. The latter inequality holds throughout the range $r\le R$ directly: the planar oval has radius of curvature $\rho\ge R$ everywhere, so it is the parallel curve of a convex body at radius $R$. Equivalently, subtract $R$ from its support function; its second derivative plus itself is $\rho-R\ge0$, hence this is the support function of a convex body. Extruding the curve preserves both ball inequalities. Thus the two points on the section are the opposite supporting points with support normal $N_x$. Their projected separation is
$$
 \int_0^\pi \rho(\theta+s)\sin s\,ds>2R .
$$
The inequality is strict since $x$ lies in the interior of the low-curvature arc, where $\rho=1/b>R$. This contradicts $|y-x|=2r\le2R$.

Let $m>0$ be the minimum of the four squared gaps at $w=x$ over this compact set. If the set is empty the far tests are vacuous. For any nonempty set, all its ingredients are the fixed waist, the width $z_0$, and the known constants. No global curvature derivatives of the unknown family enter. For a fully finite lower certification one can take increasingly dense finite subsets of the $w$ constraints and use rigorous interval subdivision of the compact variables. A positive lower bound follows eventually from compactness, continuity and the strict limit result. No such numerical certificate or slab check is claimed for a particular current Cartesian output.

Use the earlier mark-size formula with its last, $\eta$-dependent entry replaced by
$$
 \frac{m}{2(3.41)(2+1.55 M_1)} .
$$
The old center-to-target distance is at most $3.41$. Its vector changes by at most $(2+1.55M_1)\mu$ using the uniform normal estimate and $r\le0.31$. The loss of squared distance is bounded by twice their product. The factor $1/2$ outside the minimum leaves strict room. Far affected pairs therefore keep both true normal balls of radius $r_j$. The previous bounds preserve immersion and injectivity and pay all near pairs. Unaffected pairs retain the original radius, including equality. The common marked family has the *same exact diameter* at every time, reach at least $0.1D_j$, and the previous two quantitative amplitude conclusions. This variant replaces the extra global reach margin by an independently checkable property of a thin physical slab.


## Horizontal reflection gives the protected slab from the original reach

Suppose the unmarked position intertwines a material involution exchanging the two hemispheres bounded by the waist with the Euclidean reflection $(x,y,z)\mapsto(x,y,-z)$. Keep the entire cylindrical collar $|z|<a=0.01$ in its true material coordinates. On every refinement level assume the original global reach is at least $r_j=D_j/10$.

For a material point outside this collar, any path to its reflected point crosses the waist. On each side it must traverse the complete cylinder from height $a$ to zero in absolute value. More precisely, one can use the last crossing at any collar level $a'<a$ before reaching the waist and the first crossing on the other side, and then let $a'\uparrow a$. The length in the induced metric on each cylinder is at least the vertical displacement. Thus the two points have intrinsic distance at least $2a$, including the limiting collar boundaries. Their Euclidean separation is $2|z|$. If $|z|<r_j$, the reach distortion bound gives
$$
 2a\le 2r_j\arcsin(|z|/r_j),\qquad
 |z|\ge r_j\sin(a/r_j)\ge a-\frac{a^3}{6(0.18)^2}>0.00999 .
$$
If $|z|\ge r_j$, the same lower height bound follows from $r_j>0.18$. Consequently $z_0=0.0099$ satisfies the preceding theorem on the entire original closed carrier, uniformly over the sequence. It applies to both free annuli, shoulders and caps independently of their meridional turning or angular shape. [Reach and intrinsic metric distortion, Theorem 1](https://doi.org/10.1007/s41468-019-00029-8)

For this reflected route a single fixed mark therefore suffices under the original, non-strict global reach and diameter hypotheses. No symmetry of the individual upper annulus about vertical planes, nor any central inversion, is required. Exact horizontal reflection and the true full collar matter. The curved annulus and its continuous registration, the fixed common metric and the unmarked reach of the whole closed carrier still have to be obtained on the same object.
