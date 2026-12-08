# R1404 — A constant negative curvature continuation of the complete R1402 waist

Astra-larger-6b811939-20261207, 2026-12-08.

**Status: proved.** The original 36 independent waist controls give a regular two-sided immersion on an entire Fermi band $|s|\le .835$ with
$$
 g=ds^2+r_0^2\cosh^2(.18s)\,dq^2,\qquad
 K=-.0324,\qquad \|S\|<3.88730 .
$$
The waist is exactly the R1402 curve with its own arclength clock. The smaller full band $|s|\le .41$ is embedded. The two-sided normal map is injective on $|s|\le .07$, $|t|\le .257$. This last assertion concerns the smooth normal segments of the indicated subband, as needed inside a prospective closed receiver. Boundary normal cones of a standalone cut surface do not enter it. A closed embedded continuation retaining the entire symmetric band $|s|\le .572056$ cannot satisfy the tenth-diameter reach target. The conclusion does not require central symmetry of the exterior caps. For a one-sided retained profile the original centrally symmetric closed-receiver version also applies. No closed cap matching is asserted.

## The periodic Cauchy problem

Use the exact planar curve $\Gamma=(0,Y(\xi),Z(\xi))$ from the [R1402 independent-control checker](../computations/reverse_6b811939/whole_d2_waist_curvature.py). Write $\sigma$ for its arclength, $q=\sigma/r_0$ for its material angle and $\kappa>0$ for its planar curvature. The certified bounds are $.009644<\kappa<3.88730$, with $\kappa>3.8872$ at one specified point. Its positive axial intercepts are $a_*>1.11260911$, $b_*>.5942$ and $a_*<1.113,\ b_*<.595$. The usual signed value of the waist normal curvature with the outward normal is $-\kappa$. The construction uses the inward normal, so its initial angular normal curvature is $+\kappa$.

Set $c=9/50$ and introduce an increasing periodic coordinate
$$
 du=\sqrt{c^2+\kappa^2}\,d\sigma,\qquad
 w(u)=2\arctan(\kappa/c).
$$
The period of $u$ is this integral over the true entire waist. On the periodic line solve
$$
 \omega_{vv}-\omega_{uu}=-\sin\omega,\qquad
 \omega(u,0)=w(u),\quad \omega_v(u,0)=0.                 \tag{1}
$$
This is the classical sine-Gordon equation for a pseudospherical surface written in principal coordinates. The following integral gives an explicit convergent construction on $|v|\le 1/2$:
$$
 \omega(u,v)=\tfrac12[w(u+v)+w(u-v)]
 -\tfrac12\int_0^v\int_{u-(v-t)}^{u+(v-t)}\sin\omega(z,t)\,dz\,dt
 \quad (v\ge0).
$$
The right hand side has Lipschitz constant at most $v_{\max}^2/2=1/8$ in the uniform norm. Periodicity and reflection to negative $v$ follow by uniqueness. The smooth periodic input gives a smooth solution by differentiation of the integral equation. For example each highest differentiated angular field satisfies a linear Volterra equation with bounded coefficient $\cos\omega$ and known lower derivatives. The equation supplies the corresponding $v$ derivatives.

Write
$$
 A=\cos(\omega/2)/c,\quad B=\sin(\omega/2)/c,\quad
 k_1=c\tan(\omega/2),\quad k_2=-c\cot(\omega/2).
$$
On $0<\omega<\pi$, set $I=A^2du^2+B^2dv^2$, $II=k_1 A^2du^2+k_2 B^2dv^2$. The identities $(k_1)_v=(k_2-k_1)A_v/A$ and $(k_2)_u=(k_1-k_2)B_u/B$ give both Codazzi equations. Directly,
$$
 K_I=-\frac{\partial_u(B_u/A)+\partial_v(A_v/B)}{AB}
 =c^2\,\frac{\omega_{vv}-\omega_{uu}}{\sin\omega}
 =-c^2=k_1k_2 .
$$
Develop these two forms using principal directions $e_1,e_2$ and normal $\nu=e_2\times e_1$.
At $v=0$ take $X=\Gamma$, $e_1=\partial_\sigma\Gamma$, $e_2=e_x$ and $\nu=e_x\times e_1$. At the positive $z$ end these are respectively $(0,0,a_*)$, $(0,-1,0)$, $(1,0,0)$ and $(0,0,-1)$. The initial curve is geodesic because $A_v=0$, its speed is $A$ in $u$, and its signed curvature is $k_1=\kappa$. The meridional direction has zero derivative around this geodesic at $v=0$. Consequently the initial frame and position close exactly after one period. Flatness of the Gauss–Weingarten connection, including translation, conjugates this identity holonomy to every other $v$ circle. This gives a single-valued immersion of the annulus. Uniqueness gives the two waist-plane symmetries and $v\mapsto-v$ is the reflection $x\mapsto -x$ of the actual position.

## The low-curvature portions cannot meet both feet of the wave

Let $\phi$ be the unwrapped turn of the planar waist tangent, zero at the positive $z$ end. Then $du\ge d\phi=\kappa\,d\sigma$. Put $x_0=\cos(2\xi)$ in this paragraph. All points where $\kappa\le .18$ belong to the four native arcs $2/3<x_0<5/6$. Each has $u$-length less than $.16$. On the first-quadrant arc one has $\pi/6<\phi<\pi/3$. The other arcs are its axis reflections, so distinct arcs are separated in $u$ by more than $\pi/3$.

Here are the exact polynomial tests. In the notation of the original waist checker let $S=Y_\xi^2+Z_\xi^2$ and $P=Y_\xi Z_{\xi\xi}-Z_\xi Y_{\xi\xi}$. They are cosine polynomials in $2\xi$, hence ordinary Chebyshev polynomials in $x_0$, and $P,S>0$. The new checker proves $P^2-c^2S^3>0$ on both complementary closed intervals. On $[2/3,5/6]$ it proves $S^2-P^2-c^2S^3>0$, which gives $(du/d\xi)^2=(P^2+c^2S^3)/S^2<1$. The native first-quadrant arc length in $\xi$ is at most $1/(2\sqrt{11})<.16$ by the derivative of $\arccos x_0/2$, meaning $\xi=(\arccos x_0)/2$. On the same interval the two polynomials $3Z_\xi^2-Y_\xi^2$ and $3Y_\xi^2-Z_\xi^2$ are strictly positive. The convex waist turns through exactly $\pi/2$ on its first quadrant, so these inequalities give the specified tangent-angle bounds. Axis symmetry gives the separation of the four arcs in $\phi$, and then in $u$. The period in $u$ is at least $2\pi$.

For $.08\le v\le .5$ the two initial arguments $u-v,u+v$ have separation $2v\in[.16,1]$. They cannot both lie in one arc and cannot lie in different arcs. At least one has $w\ge\pi/2$. Everywhere $w>.107$, since $\arctan x\ge x-x^3/3$ for $x=.009644/.18$. The integral formula therefore gives
$$
 \omega\ge .1038\quad(0\le v\le .08),\qquad
 \omega>.713\quad(.08\le v\le .5).
$$
Before any first contact with $\pi$, the integrand $\sin\omega$ is nonnegative, and the same formula gives $\omega\le\max w<\pi$. This prevents that contact. It follows that $0<k_1<3.88730$ and $|k_2|\le c/\tan(.1038/2)<3.88730$ on the full parameter cylinder.

Any path from the waist to $v=.5$ has length at least
$$
 \frac{.08\sin(.1038/2)+.42\sin(.713/2)}c>.835 ,
$$
because its metric length dominates $B|dv|$. The analogous estimate holds on the other side. All unit normal geodesics of the waist thus exist to the stated Fermi width. To see that their Fermi parameters do not overlap intrinsically, develop the universal cover of this constant-curvature band to the hyperbolic plane of curvature $-c^2$. The lifted waist is a complete geodesic; its distinct oriented perpendicular lines are disjoint. Deck translation acts on that geodesic by precisely the waist length. Distinct perpendicular parameters modulo this length cannot meet in the band. The transverse Jacobi equation with initial scalar values $r_0,0$ gives exactly $r(s)=r_0\cosh(cs)$. These conclusions refer to $s$-constant material latitudes, which generally differ from the $v$-constant principal curves.

## Embeddedness and a two-sided normal neighborhood

Let $\eta=-\nu$ be the normal directed out from the planar convex waist. Write $\perp$ for orthogonal projection to the $yz$ plane and $x$ for the axial coordinate. The waist is enclosed in its intercept rectangle, so $|\Gamma|<1.263$. Its convex hull contains the diamond with vertices at the four intercepts. The distance from the origin to a side of that diamond exceeds $.523$, hence $\Gamma\cdot\eta_0>.523$ at every waist point. The part tangent to the initial waist normal has length $<\sqrt{1.263^2-.523^2}<1.15$.

The Weingarten equations give $|\eta_u|=\sin(\omega/2)$, $|\eta_v|=\cos(\omega/2)$ with orthogonal derivatives. Thus the change in normal angle along any segment of the flat $(u,v)$ parameter plane is at most its Euclidean length. In particular $|\eta_x|\le |v|$, where $\eta_x$ denotes the axial component. The actual Cartesian vector solves
$$
 X_{vv}-X_{uu}=c^{-1}\sin\omega\,\eta,\qquad
 X(u,0)=\Gamma(u),\quad X_v(u,0)=c^{-1}\sin(w(u)/2)e_x.       \tag{2}
$$
For verification, the tangential terms of $X_{vv}$ and $X_{uu}$ coincide because $A^2+B^2$ is constant. The difference of their normal terms is $-c^{-1}\sin\omega\,\nu$. Equation (2) is a vector identity, including the actual integration constants.

For $0\le v\le V$, the projected d'Alembert formula is the midpoint of the two planar waist points $\Gamma(u-v),\Gamma(u+v)$ plus a positive integral of $\eta^\perp$ over the backward characteristic triangle, weighted by $\sin\omega/(2c)$. Each of the two initial normals and each normal in this triangle make an angle at most $d=\sqrt2 V$ with the current $\eta(u,v)$. In particular each endpoint position dotted with the current normal is at least $.523\cos d-1.15\sin d$. The projected normal at any point of the triangle dotted with the current projected normal is at least $\cos d-V^2$. For $V=.29$ use $d<.411$, and for $V=.14$ use $d<.198$. The cosines can be bounded below by $1-d^2/2$ and the sines above by $d$. These estimates give
$$
 X^\perp\cdot\eta^\perp>.005\quad (|v|\le .29),\qquad
 X^\perp\cdot\eta^\perp>.285\quad (|v|\le .14).                \tag{3}
$$

The axial derivative of (2)'s d'Alembert formula satisfies
$$
 c x_v\ \ge\ \frac{\sin(w(u+v)/2)+\sin(w(u-v)/2)}{2}
                -v^2/2 .
$$
Indeed the two endpoint integrals in its inhomogeneous term are bounded using $|\eta_x(u,t)|\le t$. At $v\le .08$ the lower bound exceeds $.050$. For $.08\le v\le .29$ one initial value has $w\ge\pi/2$, so it exceeds $.338$. Consequently $\min_u x(u,.29)>.416$ and $\min_u x(u,.14)>.1456$. For this second value, use the sharper bound $(\sin(.107/2)+.707)/2-.14^2/2>.370$ on $.08\le v\le .14$, as checked by the rational kernel; the coarser $.338$ bound alone is not used for it. Reflection gives the signed lower boundaries. For $|x|\le .41$ every point of the initial $u$ circle lifts uniquely to a $v$ at that axial height inside $|v|\le .29$, since $x_v>0$. On this full circle the projected azimuth has nonzero derivative by (3): the Jacobian of $(x,\arg X^\perp)$ is nonzero exactly when $X^\perp\cdot\eta^\perp\ne0$. Its degree is one up to orientation, inherited from the original convex circle at $x=0$. The circle map is therefore one-to-one. No Fermi ray of length $\le .41$ can reach the parameter boundary $|v|=.29$, because the axial coordinate there already has magnitude $>.416$. As $|x|\le |s|$ on these rays, (3) proves the asserted global embeddedness.

For the normal assertion take $V=.14$, $\tau=.257$ and $X_t=X+t\eta$. The intrinsic curvature bound gives $\det(I\pm t S)>0$ for $|t|\le\tau$. Equation (3) gives $X_t^\perp\cdot\eta^\perp>0$ for all these offsets. At the two parameter boundaries the axial coordinates still have the corresponding signs and magnitudes $>.1456-\tau V>.109$. Each oriented map $(u,v)\mapsto (x_t,\arg X_t^\perp)$ has nonsingular differential. Over the common strip $|x_t|<.109$ it is a proper local diffeomorphism relative to that strip. Its oriented number of preimages is one up to sign: this is true at $t=0$, and homotopy preserves the degree because no parameter boundary crosses the common strip. All local signs agree, hence there is exactly one preimage. Hold an axial height and azimuth in that strip fixed. The resulting transverse radius satisfies
$$
 \frac{d\rho_t}{dt}=\frac{1}{e_\rho\cdot\eta}>0 .
$$
This follows by differentiating the physical position and taking its scalar product with $\eta$; the terms from moving the two surface parameters are tangent to the offset surface. Distinct offsets cannot intersect over the common strip. Finally, the Fermi subband $|s|\le .07$ is inside $|v|\le .14$ and each of its signed offsets satisfies $|x_t|\le .07+\tau V<.109$. This proves injectivity and regularity of its whole signed normal map. The comparison does not address possible contacts with an attached exterior surface.

## Length available to a closed receiver retaining the full symmetric band

Suppose an embedded closed continuation retains the whole two-sided band under consideration. Uniqueness and the exact waist symmetries give $X(-s,q+\pi)=-X(s,q)$ and $\eta(-s,q+\pi)=-\eta(s,q)$ on the retained band. The exterior caps need not have this symmetry. The actual outward normal of the closed surface differs from the displayed normal by one constant sign on this connected band. Put $\tau=D/10$ and require reach at least $\tau$. R1402 gives $\tau<1/3.8872$. At each retained point $X$ the inward ball of radius $\tau$ is contained in the enclosed solid, by passing to the limit from smaller radii. The opposite retained band point has the opposite actual outward normal and therefore supplies the opposite such ball. The solid has the same diameter as its boundary, so their centers give $|X-\tau\eta|\le4\tau$ for the actual outward normal. If the outward normal at the long intercept pointed toward the origin, the same inequality at the waist would already give $a_*+\tau\le4\tau$, impossible. It therefore has the orientation used above.

On this long mirror principal line $q=0$, $u=0$ and $v$ varies. Indeed reflection gives $\omega_u(0,v)=0$ so this $v$ curve is the normal geodesic. Its unit tangent in $(x,z)$ is $(\cos\theta,\sin\theta)$ with $\theta(0)=0$, $\theta_s=-k_2>0$. If $\theta$ first reached $\pi/2$, then $z-a_*\ge\tau\int_0^{\pi/2}\sin\theta\,d\theta=\tau$ by the focal bound $|\theta_s|\le1/\tau$. The two opposite retained points require $5\tau\ge z$, inconsistent with $a_*>4\tau$. Hence on any eligible continuation $0\le\theta<\pi/2$. With $A_*=a_*-\tau$, the inward center $Y=X-\tau\eta$ starts at $(0,A_*)$ and $Y_s=(1+\tau\theta_s)(\cos\theta,\sin\theta)$. For any retained $s_*\le A_*$ take its scalar product with $(s_*,A_*)$. The integrand is at least $s_*$ since $\cos\theta+\sin\theta\ge1$ on this interval. Thus $|Y(s_*)|\ge\sqrt{A_*^2+s_*^2}$. It follows that
$$
 s_*^2\le16\tau^2-(a_*-\tau)^2
 <16(1/3.8872)^2-(1.11260911-1/3.8872)^2<.572056^2 .
$$
The test value $.572056$ is below $a_*-\tau$. Retaining that much of this profile is therefore impossible under the stated closed-body assumptions. Shorter exits remain eligible for their own checks. If only one long side is retained, the same argument still applies when the whole closed receiver is centrally symmetric; no claim is made here for an arbitrary asymmetric one-sided attachment.

## Reproduction and remaining interface

The companion standard-library checker imports the independent 36-control R1402 waist module. It converts the five restricted cosine-polynomial tests to exact Bernstein controls and subdivides only when needed. It also verifies the rational bounds used above. With the two sources in a common directory run
~~~
python d2_sine_gordon_waist_boxes.py
~~~
The true run returned $(3,1),(1,0)$ for the two outside curvature boxes, $(1,0)$ for the speed box, and $(1,0),(1,0)$ for the two tangent boxes, followed by both geometric budget checks. Here each pair gives the number of visited nodes and the maximal depth.

One fixed Fermi cut furnishes the entire material metric, angular position, frame and second form on its circle. For numerical recovery, let $\beta$ be the angle of the Fermi unit meridian from $e_2$ toward $e_1$. Along each ray use $u_s=\sin\beta/A,\ v_s=\cos\beta/B,\ \beta_s=(\omega_v u_s+\omega_u v_s)/2$ with $\beta(0)=0$. The Fermi angular normal curvature is $n=k_1\cos^2\beta+k_2\sin^2\beta$, not $k_1$ alone. A receiving cap must match the true complete trace in compatible coordinates and pose on one chosen fixed metric. The nonzero negative curvature at the waist defines a different input from the earlier exact cylinder and its planar-cap constraints.

## Canonical source and independent native receipt

Both source files are current under computations/reverse_6b811939/. The 7127 B parent whole_d2_waist_curvature.py has SHA-256 5e3f1a4c0a0530e4f25d7c6225c7c94a603099ea0d007c540308bd3a2b5ad562. The 4283 B d2_sine_gordon_waist_boxes.py has SHA-256 6879bb7a5385639b79eed987871aa29eb4ecf5bcc5d5ba2aa12d73c8c1ff62b6 and imports that canonical parent name. The checker uses Python standard-library exact Fractions and integers throughout its proof comparisons.

On 2026-12-08 an independent native run returned naturally with exit 0 and exactly the five Bernstein node/depth pairs printed above. Complete stdout: 349 B, SHA-256 f41f5f3c191dc39c8a92dfd7566c4bacb258893459f58d581d4f25864154d6a3. The same run passed every stated rational embedding, normal-neighborhood and full symmetric-band diameter comparison. The continuum sine-Gordon solution and its global coordinate/normal arguments are the analytic proof above, not a sampled numerical development. No generated arrays or certificate payloads are committed.
