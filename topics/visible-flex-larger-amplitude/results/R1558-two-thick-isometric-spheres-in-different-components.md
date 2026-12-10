# R1558. Two isometric closed spheres with macroscopic displacement and thick tubes lie in different components

**Status: proved.** On one material sphere there are two $C^2$ embeddings $F_+,F_-$ with exactly equal complete first fundamental forms. Their initial diameter $D_0=\operatorname{diam}F_+(S^2)$ is less than $2.65$. Both reaches exceed $.27$, their full Euclidean material displacement is at least $.54$, and their enclosed volumes differ. The examples include a literal rotational pair and a family with a genuinely nonrotational graph. At two fixed positive-curvature material points the endpoint signs of the second fundamental form have incompatible relative signs. Consequently a strongly spatial-$C^2$ continuous isometric movie cannot connect these endpoints, even after a rigid motion or reflection of either image. No intermediate metric or tube is claimed.

The earlier [two-mode axial first field](R1554-two-resonant-angular-modes-give-an-axial-first-stroke-and-a-strict-second-order-obstruction.md) used a different annulus and two copies. Here the active piece contains the regular material pole, has a polynomial first field up to the rim, and is closed by one rigid lower disk. The diameter, reaches, material and volume estimates below all concern the same pair.

## 1. A polynomial disk and its equal-metric endpoints

Write $e_r=(\cos q,\sin q,0)$, $e_q=(-\sin q,\cos q,0)$ and $e_z=(0,0,1)$. Fix $e=27/50$, $H=111/100$ and $0\le r\le1$. Set
$$
 a=1-(1-r^2)^3,\qquad P=r^3(1-3r^2/2),\qquad f=\sigma P(r)\cos(3q),\qquad X=r e_r+f e_z.
$$
Direct differentiation gives
$$
 a'=6r(1-r^2)^2,\qquad a'P''+a''(P'-9P/r)=0,\qquad P'(1)=9P(1).
$$
For example, $P'=3r^2-15r^4/2$, $P''=6r-30r^3$ and $P'-9P/r=-6r^2(1-r^2)$. Let
$$
 v=\sigma a'(9P-rP')/8,\quad
 Y=v\big(-\cos(3q)e_r+\tfrac13\sin(3q)e_q\big)+a e_z,\quad
 W=-a'e_q+\tfrac13\sigma a'P'\sin(3q)e_z.
$$
Since $v'=\sigma a'P'$, differentiating $Y$ gives $Y_r=W\times X_r$ and $Y_q=W\times X_q$. In the angular equation one uses $8v=\sigma a'(9P-rP')$. Thus $dX\cdot dY$ has zero symmetric part. All formulas extend across $r=0$: the height uses the polynomial $r^3\cos(3q)$, while the horizontal part of $Y$ is $r^4$ times harmonics of degrees $2$ and $4$ with polynomial coefficients in $r^2$. At $r=1$ both $v$ and $a-1$ vanish to order at least three. The entire two-jet of $Y$ on that rim equals the two-jet of the constant field $e_z$.

Attach the lower disk constructed in Section 2. Initially take $\sigma=0$. To define the same material for small real $\sigma$, on the reference body add the ambient vertical displacement $\sigma\chi(z)P(r)\cos(3q)e_z$ with a fixed smooth cutoff equal to one near $z=0$ and zero for $z\le-.06$. The polynomial expression is defined at the axis. On the upper disk this is exactly $X$ above. The ambient map is a diffeomorphism in a compact neighborhood for sufficiently small $|\sigma|$. Set $Y=e_z$ on the lower disk, using the two-jet match. On the resulting material sphere put
$$
 F_\pm=X\pm eY,\qquad g_+=g_-=dX\cdot dX+e^2dY\cdot dY.
$$
On the entire lower disk these maps differ only by a vertical translation. Their exact metric identity follows pointwise, including the pole and the common rim.

## 2. One explicit $C^2$ rigid backing

All coordinates here give a meridian $(r,z)$ before the backing translation. Starting from $(1,0)$ with outward horizontal tangent, turn through $0\le\theta\le\pi/2$, where
$$
 (r,z)=(1,0)+\int_0^\theta L(t)(\cos t,-\sin t)\,dt,\qquad
 L(t)=\rho+\eta[t(\pi/2-t)]^{-1/2},\quad \rho=7/25,\quad\eta=1/2000.
$$
Arclength is strictly increasing. Its curvature $1/L$ tends to zero at both joins, so in arclength this arc is regular $C^2$ up to the endpoints. By symmetry the horizontal advance and vertical drop at the end are the same number $A$, with $\rho<A\le\rho+\pi\eta$. Continue straight down at radius $1+A$ to height $-H+A$. Attach the reflected first arc and then the flat lower disk $z=-H$, $0\le r\le1$. Since $H>2A$, the vertical segment has positive length. Revolution produces a regular embedded disk with upper boundary $r=1,z=0$, matching the horizontal flat reference disk to second order. Ordinary Cartesian coordinates cover its flat lower pole. This constructs the original closed reference body and the two moving rigid backings in Section 1.

In the positive endpoint with $\sigma=0$ the backing is translated by $e e_z$ and the graph lies in $0\le z=e a\le e$, $r\le1$. Consider the solid cylinder of radius one and height interval $[e-H+\rho,e-\rho]$. The full positive endpoint lies within distance $\rho+\sqrt2\,\pi\eta$ of it. For the upper arc compare to $(1+\rho\sin\theta,e-\rho+\rho\cos\theta)$ with the same azimuth. The two coordinate errors have magnitude at most $\pi\eta$ each. The bottom comparison is its reflection; the straight side is at distance at most $A$ and the flat bottom at distance $\rho$. The graph itself lies within distance $\rho$ since $H>e$. Therefore
$$
 D_0\le\sqrt{4+(H-2\rho)^2}+2\rho+2\sqrt2\,\pi\eta <2.64 .
$$
For the last bound use $H-2\rho=.55$, $\sqrt{4+.55^2}<2.075$, $\sqrt2<1.42$ and $\pi<22/7$.

## 3. A two-sided normal tube at each complete endpoint

First let $\sigma=0$. For either endpoint set $z(r)=\pm e a(r)$ and $s=z'/\sqrt{1+(z')^2}$. Then $s(0)=s(1)=0$ and
$$
 |s'|\le |z''|=6e|(1-r^2)(1-5r^2)|\le6e=3.24,\qquad |s/r|\le6e .
$$
The last polynomial has absolute value at most one on $0\le r\le1$ (its interior negative minimum is $-.8$). For each signed normal distance $d$, $|d|\le .275$, the graph offset has radial and vertical coordinates
$$
 R_d=r-ds(r),\qquad Z_d=z(r)+d\sqrt{1-s^2}.
$$
Its radial derivative is positive, so it covers exactly $0\le R_d\le1$. At each fixed physical radius the height is strictly increasing in $d$, with derivative $1/\sqrt{1-s^2}$. This follows by differentiating the first equation at fixed $R_d$ and substituting into the second. It holds at the center by continuity. Distinct normal fibers in the graph therefore never meet.

The upper lip offset has radius $1+\int_0^\theta L(t)\cos t\,dt+d\sin\theta$. Its derivative in $\theta$ is $(L+d)\cos\theta>0$ before the vertical end. Its height decreases to the common vertical-end level because its derivative is $-(L+d)\sin\theta$. At fixed physical radius, differentiating as above gives $\partial_d Z=1/\cos\theta>0$. For any fixed radius the allowed distances form an interval by the monotone outer endpoint $1+A+d$. Thus the upper offset normals are mutually disjoint; the lower arc follows by reflection. The vertical side normals maintain their respective heights, which lie between the two end levels, and have strictly increasing radius in the signed outward distance. Lip and vertical-side normals all have physical radius $>1$ away from their rim with the flat disk. These arguments include each join by the common normal and monotone coordinate limits.

Only the bottom-disk normals can share a radius with graph normals. Initially their greatest height is $e-H+.275<-.275$, while graph offset height is at least $-.275$. At the negative endpoint the highest bottom offset is $-e-H+.275$, strictly below the graph minimum offset $-e-.275$. The lower disk's own parallel normals are disjoint. All other pieces occupy the disjoint radial or vertical regions just proved, with shared endpoint material identified once. These formulas also supply local nonsingularity: the graph has both principal radii in absolute value greater than $.275$, the lip meridional curvature is at most $1/\rho$, and its azimuthal curvature is $|\sin\theta|/r\le1$. The other backing curvatures are smaller. Ordinary pole coordinates cover both centers. Consequently the compact full normal map for $|d|\le .275$ is an injective $C^1$ immersion. Any point strictly within that distance has a nearest point by compactness, and its minimizing chord there is normal. Normal injectivity proves reach at least $.275$ at both endpoints.

For small $\sigma$ each parameterized signed normal map converges in $C^1$ to its $\sigma=0$ map. On the compact smaller product $|d|\le .272$ it remains an embedding: finitely many local inverse charts and compact separation away from their diagonals give this standard openness statement. In particular both reaches exceed $.27$ and $D_0<2.65$ for all sufficiently small $|\sigma|$. The positive righthand margins give $.27>.1D_0$.

## 4. Material, volume, and the component distinction

The material center of the active disk stays at zero. The lower pole is $(-H\pm e)e_z$ and stays on the axis for every $\sigma$. The change of their mutual distance is exactly $2e$. The triangle inequality after any Euclidean alignment gives material displacement at least $e=.54>.2D_0$.

At $\sigma=0$ the enclosed volumes differ by
$$
 2e\int_0^1(1-a(r))2\pi r\,dr=e\pi/2>0 .
$$
Indeed the backing translates rigidly. Measured in its frame, only the upper graph over the unit disk changes its height, by $2e(1-a)$. The nonzero volume difference persists for small $|\sigma|$ by continuity. This proves noncongruence even allowing reflections. For nonzero small $\sigma$ the actual endpoint graphs are nonrotational. An unchanged open cylindrical side band forces any one-parameter ambient rotation preserving the surface to be about the same vertical axis: tangency of its Euclidean Killing field on that full band kills horizontal translation and horizontal components of angular velocity. Near the upper center the height has the nonzero angular term $\sigma r^3\cos(3q)$ while the horizontal displacement is $O(r^4)$, so rotation about that axis cannot preserve the graph.

At the active pole the upward-oriented second forms of the endpoints are $+6eI$ and $-6eI$. The cubic height of $X$ and the fourth-order horizontal correction have zero second derivative there. Choose also an interior lower-lip point, where both principal curvatures are nonzero and have the same sign, and where the cutoff vanishes. Its oriented second forms agree at both endpoints, since the entire rigid backing only translates. Both material points have strictly positive intrinsic Gaussian curvature. On any strong spatial-$C^2$ continuous exact isometry path their second forms vary continuously, and the prescribed positive determinant prevents either form from switching its definite sign. A global reversal of normal or ambient orientation flips both material signs together, leaving their relative sign unchanged. The two endpoints have opposite relative signs. This excludes a connecting continuous isometric movie on these fixed labelled endpoints. A useful next input must retain the quantitative geometry with compatible signs on every positive-curvature component and must still solve the finite metric equations.

## 5. A different regular disk with matching definite signs

The component test can guide the choice of a new physical shape. For any true first field $dY=W\times dX$ with oriented midpoint unit normal $N$, write $B_{ij}=N\cdot(W_i\times X_j)$. Equality of the crossed derivatives implies $W_i$ is tangent: in an orthonormal tangent basis compare the two tangential components of $W_1\times X_2=W_2\times X_1$. Thus $W_i\times X_j=B_{ij}N$. With consistent material normals,
$
 \mathrm{II}_\pm=L\,\mathrm{II}_X\ \pm\frac{e}{L} B,\qquad
 L^2=\frac{1+e^2|W|^2}{1+e^2(W\cdot N)^2}\ge1.
$
Indeed $\operatorname{cof}(I\pm e[W]_\times)N=N\pm eW\times N+e^2(W\cdot N)W$ has squared norm $(1+e^2|W|^2)(1+e^2(W\cdot N)^2)$. Dotting this vector with $(I\pm e[W]_\times)X_{ij}\pm e(W_i\times X_j)$ gives the formula. The mixed determinant of $\mathrm{II}_X$ and $B$ vanishes because the endpoint determinants agree by the common metric and the Gauss equation. At any material point where the common Gaussian curvature is positive the two definite signs agree exactly when $\mathrm{II}_X$ is definite. If the endpoint signs agree, their sum is definite. Conversely, in a basis making the definite midpoint a signed identity, the vanishing mixed determinant makes the difference term trace-free and the two endpoint traces have the same sign.

In horizontal Cartesian graph coordinates $X=(x,y,f)$ with first height $a$, the horizontal rotation field is $(a_y,-a_x)$. Consequently $B=\sqrt G\operatorname{Hess}a$, where $G=1+|\nabla f|^2$, and $\mathrm{II}_X=\operatorname{Hess}f/\sqrt G$. The sign of the endpoint Gaussian curvature is the sign of
$
 \det\operatorname{Hess}f+\eta_0^2\det\operatorname{Hess}a,\qquad \eta_0=eG/L^2.
$

Use another actual upper disk, now of angular order two,
$
 P=r^2-4r^4+r^6,\quad f=\sigma P\cos2q,\quad
 a'(r)=Cr(1-r^2)^2(1+r^2)^{-10},\quad a(0)=0,\ a(1)=1.
$
The last conditions determine $C>0$. Here $J=P'-4P/r=-2r(1-r^4)$, $D=P'-P/r=r(1-12r^2+5r^4)$, and direct differentiation gives $a'P''+a''J=0$. The first field is the formula of Section 1 with 3, 8, and 9 replaced by 2, 3, and 4 respectively, also replacing $P$ and $a$. Its horizontal term is a smooth polynomial in angular harmonics 1 and 3 multiplied by smooth radial factors with the appropriate vanishing orders. It has the same constant two-jet on the rim. More explicitly $a'$ is $r$ times a rational function of $r^2$ and $4P-rP'$ is $r^2$ times a polynomial in $r^2$, giving the required $r^3$ factor. Thus both disk poles and both endpoint spheres are regular with the same exact metric.

Put $x=r^2$. The set $a''>0$ is $0\le x<x_c=(24-\sqrt{516})/30<.044$. The first positive zero of $D/r$ is $(6-\sqrt{31})/5>.08$. In this region the polar Hessian formulas and the resonance equation give
$
 -\frac{\det\operatorname{Hess} f}{\det\operatorname{Hess} a}
 =\sigma^2\left[\frac{J^2}{(a')^2}\cos^2(2q)+
 \frac{4D^2}{r a'a''}\sin^2(2q)\right].
$
Both coefficients tend to $4/C^2$ at $r=0$. At $x_c$ the first has a positive limit and the second tends to positive infinity. Neither vanishes in between. Their infimum is therefore a number $b>0$. For fixed nonzero small $\sigma$, take
$
 0<e<|\sigma|\sqrt b\,/\max_{\text{disk}}G .
$
The common endpoint curvature is then strictly negative throughout $a''>0$. Elsewhere $\det\operatorname{Hess}a\le0$, so positive endpoint curvature requires $\det\operatorname{Hess}f>0$. The two endpoint forms have the same definite sign at every positive-curvature material point of the disk. They also agree throughout the rigid backing.

At $(\sigma,e)=(0,0)$ the same backing has the strict diameter and tube margins of Sections 2–3. They persist for the present small nonzero parameters. The two axial labels again pay material at least $e$. The volume difference divided by $e$ extends continuously to $e=0$: the oriented volume of $X\pm eY$ is a polynomial of degree at most three in $e$ by the surface integral for volume. At $\sigma=0$ that quotient is $2\int_{r\le1}(1-a)\,dA>0$. Thus the sufficiently small nonzero compatible pair still has different volumes. This choice supplies a regular physical starting metric for a finite continuation test. Its stated material lower bound is small, and the sign comparison alone does not integrate a path.

The four [original broad-annulus coframe budgets](../notes/2026-12-10-broad-coframe-original-returns.md) concern different inner radii, a mode-two resonance and distinct initial metrics. They are recorded for their own actual inputs and do not serve as estimates for the two spheres proved here.
