# R1565. Two exactly deforming disks on a thick folded sphere with intrinsic room between their rims

**Status: proved for the initial closed sphere and its two moving hard disks.** The prescribed disk movie is exact on its full time interval. At the prescribed final phase the fixed initial metric and target reach are incompatible. The obstruction uses the two endpoint tangents of a single material meridian.

## A closed nonconvex initial surface

Take $\rho=8/25$, $\eta=1/2000$, $b=39/100$ and $T=\pi/2$. Use arclength along the upper half of a profile in cylindrical $(r,z)$ coordinates. A quarter turn uses
$$
 L(\theta)=\rho+\eta[\theta(T-\theta)]^{-1/2},
 \quad C(\theta)=\int_0^\theta L(t)\cos t\,dt,
 \quad S(\theta)=\int_0^\theta L(t)\sin t\,dt.
$$
Put $A=C(T)=S(T)$ and $Q=\int_0^T L=\rho\pi/2+\pi\eta$. Symmetry gives $\rho<A<\rho+\pi\eta<.322$. Although $L$ diverges at the ends, arclength makes each arc regular, of unit speed and curvature $1/L$ tending to zero there. Start at the boundary $(1,1)$ of a horizontal unit disk. In the order shown, attach

1. two consecutive quarter turns $(1+C,1-S)$ and $(1+A-S,1-A-C)$ finishing at $(1,1-2A)$ with inward horizontal tangent;
2. a horizontal annular shelf to $(b+A,1-2A)$;
3. an inner quarter turn $(b+A-C,1-2A-S)$ finishing at $(b,1-3A)$ with downward tangent;
4. a vertical line of radius $b$ to the symmetry plane $z=0$.

Reflect the construction across that plane, including the full lower disk. Rotation about the vertical axis gives an embedded closed $C^2$ sphere $S_0$. Each arc has zero curvature at both joins, all join tangents agree, and the two poles are ordinary flat disk centers. Its folded upper plate and shelf belong to distinct material regions.

Write $K$ for the solid cylinder of radius one between levels $-1+\rho,1-\rho$. The rounded outer half-turn is within $\rho+\sqrt2\pi\eta$ of $K$. On each quarter compare its two coordinate increments with those of the corresponding radius-$\rho$ circle; each partial integral of the additional curvature radius costs at most $\pi\eta$. On the second quarter the sharper global estimate follows from the reflected first quarter about the horizontal line $z=1-A$: its circular center height differs from $1-\rho$ by at most $A-\rho$. Alternatively, on this second quarter $z\le1-A<1-\rho$ and $1\le r\le1+A$, so its distance to $K$ is at most $A$. The other segments have radius at most one and lie either in $K$ or at distance $\rho$ from it. Thus
$$
 \operatorname{diam}S_0\le\sqrt{4+(2-2\rho)^2}+2\rho+2\sqrt2\pi\eta<3.065.
 \tag{1}
$$

The complete two-sided normal map is injective and nonsingular for $|d|\le.319$. On the top disk the offset has height $1+d$ and radius at most one. On the outer half-turn with tangent $(\cos\theta,-\sin\theta)$ for $0<\theta<\pi$, the offset uses normal $(\sin\theta,\cos\theta)$ and speed $L+d$ (the second quarter uses its own copy of $L$). For each $d$ its height decreases strictly from $1+d$ to $1-2A-d$, and its radius is strictly above one in the interior. The latter follows by integrating $(L+d)\cos\theta$ on its first quarter and reflecting the second. At any fixed physical height in its domain its radius increases strictly with $d$, with derivative $1/\sin\theta$. The admissible distances are an interval since the two endpoint heights move in opposite directions.

On the shelf the offset radius ranges from $b+A$ to one and its height is $1-2A-d$. On the inner turn the outward normal is $(\sin\theta,-\cos\theta)$ and its arclength-in-angle speed is $L-d>0$. Its radius decreases strictly from $b+A$ to $b+d>0$ and the height decreases from $1-2A-d$ to $1-3A$. For fixed physical height the admissible distances are an interval, and the radius derivative is again $1/\sin\theta$. On the neck the offset stays at its material height and its radius is $b+d$. The two turns occupy disjoint radial regions. The two parallel top disk and shelf offsets have disjoint heights since $2A>2(.319)$. The inner turn reaches no top-disk offset for the same reason, and the neck, both upper turns, and their lower reflections occupy their stated ordered height ranges except at identified joins. The top and bottom disks, shelves and central sections have no remaining intersection: the top shelf and inner turn have heights above the upper neck endpoint, and their lower reflections are below the lower endpoint. Each of the individual normal maps is nonsingular by the displayed offset speeds and positive radii, with the usual Cartesian charts on both disk centers. At a common rim the two smooth parametrizations use the same normal at the same material point. Compactness and the normal necessary condition at any closest point give $\operatorname{reach}(S_0)\ge.319$.

## Two complete finite disk motions

Set $\epsilon=10^{-5}$, $\delta=\epsilon/\sqrt2$. On the material unit disk with coordinates $\xi,\eta_0$, write $x=\xi/\sqrt2$, $y=\eta_0$, $f(x)=x+4\epsilon x^4$ and $g(y)=-\epsilon y^4$. For $1/10\le p\le1$ define
$$
 U_p(x)=\int_0^x\sqrt{1+(1-p^2)f'(s)^2}\,ds,\qquad
 V_p(y)=\int_0^y\sqrt{1+(1-p^{-2})g'(s)^2}\,ds.
$$
Rotate the $xz$ coordinates by the proper rotation taking $(1/\sqrt2,0,1/\sqrt2)$ to $(1,0,0)$. The upper world position after this rotation is
$$
 T_p(\xi,\eta_0)=\left(\frac{U_p+pf+g/p}{\sqrt2},\ V_p,  1+\frac{-U_p+pf+g/p}{\sqrt2}\right).
 \tag{2}
$$
The lower disk is the reflection of (2) in $z=0$, with the same material parameters. Both square roots are positive. The first is at least one and the second exceeds $.999999$ since $|g'|\le4\epsilon$. Before the rigid rotation the three Gram entries in $(x,y)$ are exactly $1+f'^2,f'g',1+g'^2$ for every $p$. This gives an actual smooth finite family of embeddings on each complete disk. It is the ordinary finite translation-surface formula, used on two disks rather than as a periodic sum of closed curves.

At $p=1$ these exact disks are both contained in the same closed initial surface $\Phi(S_0)$, where
$$
 \Phi(X,Y,Z)=(X+\delta h,Y,Z(1+\delta h)),\qquad h=X^4-Y^4.
 \tag{3}
$$
On the entire convex cylinder $X^2+Y^2\le1.34^2$, $|Z|\le1$, one has $|h|<3.23$, $\|Dh\|<13.7$, $\|D^2 h\|<21.55$. Hence $\|D\Phi-I\|<23\delta$ and $\operatorname{Lip}(D\Phi)<59\delta$. Write $m=1-23\delta$, $M_1=1+23\delta$, $L_2=59\delta$. The map is bi-Lipschitz on this cylinder with lower and upper constants $m,M_1$. Its image sphere has
$$
 D_0<3.07,\qquad \operatorname{reach}(\Phi(S_0))\ge
 \frac{m^2}{M_1/.319+L_2}>.318>.1D_0 .
 \tag{4}
$$
For the reach estimate, at two original material points $a,b$, the normal component at $a$ of $b-a$ has magnitude at most $|b-a|^2/(2\cdot.319)$ by the preexisting normal ball. Taylor's formula for $\Phi$, its derivative bound and the fact that $D\Phi$ carries the tangent plane to the new tangent plane give a new normal component at most $(M_1/.319+L_2)|b-a|^2/2$. The new chord has length at least $m|b-a|$. The resulting two-sided normal-ball inequality excludes any competing nearest point at strictly smaller distance. This proves (4) on the actual complete initial surface.

## Geometry of the moving pieces and material displacement

At zero quartic coefficient (2) is just the rigid tilted disk $(a_p\xi,\eta_0,1-s_p\xi)$, with
$$
 a_p=(\sqrt{2-p^2}+p)/2,\quad s_p=(\sqrt{2-p^2}-p)/2,\quad a_p^2+s_p^2=1,
 \quad 0\le s_p<.656 .
$$
For the stated nonzero $\epsilon$ each actual position differs from this affine disk by less than $.0003$, uniformly in $p,\xi,\eta_0$. Indeed the square-root defining $U_p'$ is a 1-Lipschitz function of $f'$, so the $U$ error is at most $4\epsilon |x|^4\le\epsilon$. The $V$ error is bounded by $99(4\epsilon)^2$ after rationalizing its square root. The height before rotation changes by at most $11\epsilon$. Rigid rotation preserves these Euclidean estimates. The two pieces therefore have separation greater than $.687$ for all times. The graph over $(U_p,V_p)$ before rotation has diagonal second derivatives $pf''/(U_p')^4$ and $p^{-1}g''/(V_p')^4$. They are less than $.0013$ in absolute value on the entire containing coordinate rectangle. Taylor's inequality on that rectangle proves the two-sided normal-chord bound with inverse radius $.0013$ for each individual disk. Between disks the chord length itself exceeds $.687$, giving a common ordered normal-chord radius greater than $.343$ for all physical hard pieces. This statement concerns these two disks and does not certify any intermediate connecting annulus.

Take the corresponding material marks $\xi=1,\eta_0=0$ on the two disks. Their mutual distance is twice the upper mark height. Since $f'(x)\ge1$ for $x\ge0$, the drop of the upper mark between $p=1$ and $p=.1$ is at least
$$
 (\sqrt{1.99}-.1)/2>.655 .
$$
Even after any Euclidean alignment, the largest labelled displacement over the two marks is at least half the change in their mutual distance. This pays $.655>.2D_0$ with the same initial (4).

Each crossing between any upper-disk point and any lower-disk point in the original material sphere has intrinsic length greater than $3.65$. In $S_0$, arclength $s$ on the full meridian is 1-Lipschitz in the intrinsic metric away from the horizontally filled caps. Every such curve crosses the entire connecting meridian, of length
$$
 2[3Q+1-b-A+1-3A]=6Q+4-2b-8A>3.65.
$$
More explicitly $Q>.32(3.14)/2$ and $A<.322$ give a lower bound $3.6584$ even before the extra $\pi\eta$ in $Q$. The lower Lipschitz factor $m$ of (3) leaves the bound $3.65$ strict. On the other hand any cross-disk spatial distance at any prescribed time is less than $3.34$. For unit support direction $(n_x,n_y,z)$ with $z\ge0$, the largest difference for the affine tilted disks is at most
$$
 2z+\sqrt{(a_p n_x-s_pz)^2+n_y^2}
 +\sqrt{(a_p n_x+s_pz)^2+n_y^2}
 \le2z+2\sqrt{1-(1-.66^2)z^2}
 \le\sqrt{4+4/(1-.66^2)} .
$$
Directions with negative vertical component only decrease the first term after reversing the horizontal maximizers. The perturbation adds less than $.0006$. Thus every cross-disk material pair clears this necessary intrinsic distance inequality. This excess meridian length is why the inner shelves are present.

There is also a genuine unmarked consequence for any successful continuation of these two disks. On the interior upper disk its fixed metric has Gaussian curvature
$$
 K=\frac{f''g''}{(1+f'^2+g'^2)^2}.
$$
The zero set near its center consists precisely of two transverse smooth arcs, $x=0$ and $y=0$. Their crossing is isolated among crossings locally. The identity component of the isometry group fixes that material point, because its orbit in the set of crossings is connected and the point is isolated there. It preserves both tangent lines, so its differential at the point is the identity. For a smooth metric on this open patch point-and-frame fixation forces fixation of a neighborhood. For the whole initial $C^2$ surface one can alternatively propagate this fixation using local minimizing geodesics. In this example the coefficients are $C^{1,1}$ in arclength charts: $1/L$ is Lipschitz in arclength at each join and the other coefficients have bounded derivatives there. The geodesic equation therefore has local uniqueness, and every point is reached by a minimizing geodesic on the compact connected surface. Hence the identity component is trivial. The isometry group is finite: its action near this patch with an isolated crossing admits only a finite set of first derivatives once the crossing is fixed, so the identity is isolated in the compact isometry group. To see this last assertion without a group regularity assumption, isometries converging uniformly to the identity eventually fix the crossing, act on its tangent plane by one of finitely many orthogonal maps preserving the two lines, and are then globally determined by their first derivative there. All these local derivatives exist on the smooth patch by standard Riemannian isometry regularity. A continuous movie with every unmarked image congruent to the initial one would therefore have its labelled Euclidean congruence class in a finite set, hence constant. The two-mark lower bound excludes this. The following material-curve obstruction nevertheless rules out this specific vertical opening.

## The fixed metric cannot support the final opening at the required reach

Take the upper and lower marks $\xi=-1,\eta_0=0$ and the material meridian joining them down the connecting annulus at azimuth $\pi$. Its initial length in $\Phi(S_0)$ is less than $3.70$, since before (3) it is $6Q+4-2b-8A$, with $Q<.505$, $A>.32$, and (3) increases length by less than $M_1$. The opposite-diameter upper and lower disk marks at $p=1$ give $D_0\ge\sqrt{4+(2+2\delta)^2}>2.8$.

Its intrinsic geodesic curvature is uniformly less than $.002$ on the initial metric. In $S_0$ this unit-speed meridian is a geodesic with ambient curvature at most $1/\rho$. If $n$ is its old unit surface normal and $w$ an old unit tangent, then $|d\Phi(n)\cdot d\Phi(w)|\le 2(23\delta)+(23\delta)^2=M_1^2-1$. Hence the projection of $d\Phi(n)$ onto the new tangent plane is bounded by $(M_1^2-1)/m$. The transformed acceleration from the ambient second derivative of $\Phi$ has magnitude at most $L_2$. Projecting into the tangent direction perpendicular to the transformed unit tangent, and dividing by the squared speed, proves
$$
 |\kappa_g|\le [L_2+(M_1^2-1)/(m\rho)]/m^2<.002.
$$
This includes the joins by continuity. On any other isometric $C^2$ realization with reach at least $.1D_0$, its normal curvature is bounded by $1/(.1D_0)$. Therefore its spatial unit tangent turns at speed at most $1/.28+.002<3.58$ in material arclength.

At $p=.1$ both forward tangents of this downward-oriented connecting curve, one when it first leaves the upper disk and one when it finally arrives at the lower disk, have upward component greater than $1/2$. Indeed at $x=-1/\sqrt2$ set $j=f'(x)=1-4\sqrt2\epsilon$, so $.9999<j<1$. The upward component at either end is
$$
 \frac{\sqrt{1+.99j^2}-.1j}{\sqrt{2(1+j^2)}}>\frac{1.4-.1}{2}>\tfrac12 .
$$
The endpoint derivatives of the annulus are fixed by the isometric material metric and the prescribed hard pieces. More explicitly the upper and lower boundary tangent planes are fixed by a spatial $C^1$ weld. In each plane the unit transverse meridian direction has its prescribed scalar product with the material rim tangent. Of its two possibilities the outward continuation at the upper rim and the inward continuation at the lower rim are forced by local regular embedding. These are just the hard-disk radial tangents used above. The material radial derivative and rim derivative on the original seam agree on both sides in the glued smooth coordinates, which gives the same conclusion directly.

The vertical endpoint drop exceeds $3.30$: in the affine disk it is $2+2s_{.1}=2+\sqrt{1.99}-.1>3.31$, and the nonzero quartic perturbation changes it by less than $.0006$. Write $v$ for the fixed downward unit vector. The angles from the curve's endpoint unit tangents to $v$ exceed $\beta=2\pi/3$. Put $k=3.58$. The angle from $v$ is at least $\beta-ks$ at arclength $s$ from either end as long as this bound is positive. The two endpoint intervals of length $\beta/k$ are disjoint, since the total arclength is at least the vertical drop. Integrating the downward component of the unit tangent, the inevitable loss relative to the full arclength is at least
$$
 2\int_0^{\beta/k}[1-\cos(\beta-ks)]\,ds
 =2(\beta-\sin\beta)/k>2/3.58>.55 .
$$
Consequently the drop is less than $3.70-.55=3.15$, contradicting the actual drop above $3.30$. This is an endpoint obstruction without any time differentiability assumption. A changed initial annulus, including a fitted common displacement which changes its intrinsic metric, has to pay its own meridian length, geodesic curvature, diameter and full normal tube. The theorem only excludes the specified fixed initial metric and hard endpoint. Relative tangential motion or a genuinely different high-side meridian are separate physical inputs.

