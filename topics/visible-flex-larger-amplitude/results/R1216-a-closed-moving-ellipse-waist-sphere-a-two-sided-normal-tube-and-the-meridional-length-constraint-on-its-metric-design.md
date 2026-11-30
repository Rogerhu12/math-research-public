# R1216. A closed moving ellipse-waist sphere, a two-sided normal tube, and the meridional-length constraint on its metric design

Use the November 30 material-displacement definition. For $D_0=\operatorname{diam}F_0(M)$ the displacement is $\max_t\inf_{A\in E(3)}\sup_{p\in M}|F_t(p)-AF_0(p)|$. The compact manifold here is a sphere with one periodic annulus on either side of an elliptic waist, and one complete disk at either end. There is one analytic geometric specification, with $C^2$ regularity at the four distinguished cap points. Its evaluation source is **scripts/resume_20261130/r1216_ellipse_static_seed.py**, 8,717 bytes, Git a2d9fd14c214f06c2617239ba650ed54840f8641, SHA-256 6131ae57e420b02cd7806262aa2c9cedc77e49a3080f84ac6721b74b3e47c905. This revises the deck representative of the earlier preparation.

The comparison movie has material displacement at least 1, $D_0<4.24$, a strictly positive image displacement modulo all of $E(3)$, and an all-phase two-sided reach greater than $.46$. These bounds apply to the real geometric functions specified below. The starting rotational target metric has too little meridional length for a solution with the stated waist and normal tube, even with relative metric error one part per million. The proposed design allows this length to change while selecting the initial target. Subsequent refinement has to use one frozen target. No solution of the remaining three-row problem, fitted-field tube or completed scientific run is asserted.

## 1. The entire geometric movie

Use the planar ellipse $(2\cos\beta,\sin\beta)$. Its outward normal angle is $\nu$ and its support function and curvature radius are

$$h(\nu)=\sqrt{4\cos^2\nu+\sin^2\nu},\qquad \rho=h+h''=4/h^3\in[.5,4].$$

Let $R_0=L/(2\pi)$ for its perimeter $L$. Use $q\pmod{2\pi}$ as material coordinate. Starting at $(2,0)$ the ellipse arclength is $R_0q$. If $U(q)$ denotes the lifted normal angle, then $U(q+2\pi)=U(q)+2\pi$ and

$$U'=R_0/\rho(U),\qquad U''=-R_0^2\rho'(U)/\rho(U)^3.$$

The numerical inverse is bracketed Newton on the elliptic integral for this increasing arclength. The same reduced representative must enter $U$ and $q$ when computing $U-q$. Reducing only the first argument would introduce a spurious interior twist after crossing the deck. All formulas below respect the deck before any numerical differentiation.

Write $H=.20$, $f=.05$, $R=.48$, $e=.002$, $l=\pi R/2+e$ and $S(v)=10v^3-15v^4+6v^5$ on $[0,1]$, extended constantly at the ends. The nonnegative longitudinal coordinate $w$ runs away from the waist on each half. On $0\le w\le H$ the surface is at height $z=w$ and has transverse support $h-a$, with

$$a(w)=-2\cdot10^{-5}\,64v^3(1-v)^3,\quad v=(w-f)/(H-f)$$

on $f<w<H$, and $a=0$ elsewhere in $[0,H]$. On $w=H+x$, $0\le x\le l$, use
$$a=\int_0^x\sin\theta(d)\,dd,\qquad z=H+\int_0^x\cos\theta(d)\,dd.$$
Here $\theta(0)=0$, $\theta' = S(x/e)/R$ on the first $e$, $1/R$ on the middle interval and $S((l-x)/e)/R$ on the last $e$. In particular $\theta(l)=\pi/2$. Let $a_*=a(H+l)$ and $Z=z(H+l)$. Since $\int_0^l(1-R\theta')\,dx=e$, integrating against $\sin\theta$ and $\cos\theta$ gives $R\le a_*\le R+e$ and $R\le Z-H\le R+e$.

For the horizontal return let $v=w-H-l\in[0,.35]$, $r=.5-v$, $C=1-S(v/.05)$. Its planar support is

$$k(u,w)=r+C\{h(u)-a_*-.5\},\qquad z=Z.$$

On the preceding part put $k=h-a$. Across both pieces use the normal-angle material interpolation

$$u=q+(1-\chi)(U(q)-q),\qquad \chi=S\bigl((w-H)/(l+.05)\bigr).$$

The normal and positive tangent of a supporting line are $n=(\cos u,\sin u)$ and $T=(-\sin u,\cos u)$. At the current geometric point use $p=k n+k_u T$ and $z$ above. The lower half is reflected in $z=0$. Circle $r=.15$ closes onto a full horizontal coordinate disk of radius $.15$ at each end. The lower disk is exactly planar. The upper one has the graph $Z+h_m(x,y)$ specified in §3. The complete phase map substitutes $q+\tau$ for $q$ on both annuli and rotates both cap embeddings in space by $\tau=\pi t/2$ about the vertical axis. Disk material stays in its own original chart. The annular images are unchanged as sets and their material trajectories are genuine.

All transverse level curves are simple. On the vertical and turning part $k+k_{uu}\ge .5-(.48+.002)>.017$. In the planar blend $k+k_{uu}=.5-v+C(\rho-a_*-.5)$. On $v\le .015$ it exceeds $.5-.015-.482>0$. For $.015\le v\le .05$, use $C\le1-S(.3)<.838$, giving a lower bound $.45-.838(.482)>0$. Beyond that, $k+k_{uu}=r\ge.15$. Also $k_w=-1+C'(h-a_*-.5)\le-1$ on the blend because $h-a_*-.5>.017$. Thus the planar levels are strictly nested, sweep out the entire plane region between their edge and the innermost disk, and leave no omitted sector. The nonplanar levels have strictly increasing $z$ before the planar end. The interpolation has $u_q=(1-\chi)U'+\chi>0$. This verifies immersion and embedding of the comparison surface across this parametrization.

## 2. Physical second derivatives and all interfaces

At fixed normal angle on either surface piece, put $J=k+k_{uu}$ and use subscripts for partial derivatives in these coordinates. The uncomposed planar derivatives of $p$ are
$$p_u=JT,\qquad p_w=k_w n+k_{uw}T,\qquad p_{uu}=J_uT-Jn,\qquad p_{uw}=J_w T,\qquad p_{ww}=k_{ww}n+k_{uww}T.$$
Append the height as a third coordinate to get $\mathcal P=(p,z)$. Only its longitudinal derivatives have a height component besides position itself. The material first derivatives are $\mathcal P_u u_q$ and $\mathcal P_w+\mathcal P_u u_w$. The three material second derivatives in $qq,qw,ww$ order are
$$
\mathcal P_{uu}u_q^2+\mathcal P_u u_{qq},\quad
\mathcal P_{uw}u_q+\mathcal P_{uu}u_q u_w+\mathcal P_u u_{qw},\quad
\mathcal P_{ww}+2\mathcal P_{uw}u_w+\mathcal P_{uu}u_w^2+\mathcal P_u u_{ww}.
$$
This is the order of the six outputs of seed_jet. Material-angle substitution at fixed $t$ and the lower reflection act on the same position and both orders of derivatives.

At the waist the two halves agree in the common signed height chart on an open flat cylinder. At $f,H$ the neck perturbation has zero value and both derivatives on its zero side. At the starting turn the inward derivative is zero, the upward derivative 1, and both second derivatives are zero. Both internal easing switches have matching $\theta,\theta',\theta''$. At the horizontal return the angular supports from the two sides, and all their angular derivatives, agree. The one-sided derivatives in $w$ are $k_w=-1$, $k_{uw}=0$, $z_w=0$, and $k_{ww}=k_{uww}=z_{ww}=0$ on both sides, by $\theta(l)=\pi/2,\theta'(l)=0$ and the endpoint properties of $S$. The same angle function is composed on either side of that joint. At $v=.05$ both the angular clock and support clock have stopped to second order. From there to both radius-$.15$ boundaries the map is an actual planar polar chart $(r,q+\tau)$, giving identical physical Cartesian derivatives in the chart overlap with the disks. The cap markers have support inside radius $.12$, hence a planar open collar exists on the disk side. Its center uses Cartesian coordinates, so polar degeneracy is not a material singularity. All positions and two-jets are strongly continuous with phase.

The source uses 48-point Gaussian evaluation on the two eased subintervals, a trigonometric primitive on the middle and a safeguarded 64-step ellipse inverse. Its derivative columns evaluate the analytic derivative formulas just displayed. Floating values are not an interval enclosure or literally the derivative of each finite sequence of quadrature operations. No source-level or grid observation is used to prove the bounds below.

## 3. The closed phases and their material and unlabelled distances

Let $C_*(d)=1-S((d-.08)/.04)$, and on the upper cap put
$$h_m(x,y)=.001\,xy C_*(|(x,y)|)+.001\sum_{j=1}^4 d_j^{\,2+\sigma_j}[1-S(d_j/.006)].$$
Here $d_j$ is the distance from $(0,0),(.04,0),(0,.04),(.04,.04)$ respectively, and the four exponents are $.2,.35,.5,.65$. The bumps have disjoint supports. All points besides their centers admit local $C^{2,1}$ surface charts, including the circle cutoffs and the joins of the geometric pieces. At center $j$ a normal graph expansion has a nonzero $d^{2+\sigma_j}$ term. The vertical direction has nonzero component on the surface normal. In particular the second fundamental form in any regular smooth base-plane chart has a change of order $d^{\sigma_j}$ in a fixed radial direction, with a nonzero leading coefficient. Changing the comparison of tangent planes by a smooth local frame only introduces $O(d)$ error. The pointwise Hölder exponent of the second fundamental form distinguishes the four centers both from all other points and from each other. This is an invariant of the actual image under reflections as well as direct rigid motions.

At the four marked material points their cap heights above $Z$ are $0,0,0,1.6\cdot10^{-6}$ respectively. These points form a tetrahedron of nonzero volume (the determinant is $.04^2\,(1.6\cdot10^{-6})$). Thus a congruence to the true final image would have to equal the actual vertical-axis rotation through $\pi/2$: its action is already determined on four affinely independent points. At $z=0$ the original and final sections are the same ellipse of axes $2,1$, while that rotation interchanges the axes. The compact surfaces are therefore incongruent. The infimum of their Hausdorff distance over $E(3)$ is positive: any sequence driving this distance to zero has bounded translations and a convergent subsequence of orthogonal parts.

The two waist labels $q=0,\pi$ start distance $4$ apart. A quarter of the material perimeter later they are the opposite minor-axis tips and are distance $2$ apart. The triangle inequality for the same two labels gives $\sup_p|F_1(p)-AF_0(p)|\ge1$ for every $A\in E(3)$. No fixed gripping patch is used. For the original image, the unperturbed transverse radius is at most 2 by inward nesting. Adding the neck displacement on the actual elliptical cylinder changes this by at most $.00002$. All heights satisfy $|z|\le .682+.000008$, as follows also from §4. Consequently
$$D_0\le2\sqrt{2.00002^2+.682008^2}<4.24,\qquad \delta_{\rm mat}/D_0>1/4.24>.2358.$$
The small lower bound on shape distance obtained from the tetrahedron is strictly positive without imposing a lower threshold on the volume difference.

## 4. A global normal tube of the analytic comparison movie

First remove the neck perturbation and the four-point upper graph (including its $xy$ term). The remaining boundary $\Sigma$ is the distance-$R$ outer parallel of a convex body. To prove this, use the inward parallel of the turning profile
$$a_c=a+R\cos\theta,\qquad z_c=z-R\sin\theta.$$
Its derivative in $(a,z)$ coordinates is $(1-R\theta')(\sin\theta,\cos\theta)$. The factor is nonnegative. Where both coordinates stop, the stopped interval defines just one point. Elsewhere the slope $da_c/dz_c=\tan\theta$ is nondecreasing. Thus $a_c$ is a single-valued convex, nondecreasing function of $z_c$ up to the endpoint, including a possible corner. It extends over the central cylinder as the constant $R$ and across the reflected half as an even convex function. Moreover $R\le a_c\le R+e$. Let
$$
K_c=\{(p,z_c): |z_c|\le Z-R,\quad n(u)\cdot p+a_c(|z_c|)\le h(u)\ \text{for all }u\}.
$$
This is a convex body with genuine interior. Its horizontal sections have support $h-a_c$: their curvature radii are $\rho-a_c\ge.018$, so these are their actual smooth convex outlines. At the reflected and upper curved shoulders the supporting unit normals are $(\cos\theta\,n,\pm\sin\theta)$. Adding $R$ times the normal to the true support point of $K_c$ gives the original shoulder point. This remains valid across stopped intervals by the supporting slope inequalities of the convex function. Horizontal normals give the cylinder, and vertical normals give the entire planar disks. Conversely these cover the support directions of $K_c+R\overline B$. For nonvertical directions the support point on this body occurs on the constructed surface (along horizontal directions the entire supporting cylinder generator is included). At the vertical directions the entire supported face was included. This proves $\Sigma=\partial(K_c+R\overline B)$.

At every point of $\Sigma$ there is an inward tangent ball of radius $R$ about its corresponding point of $K_c$ and the outer supporting half space is disjoint from the interior. In particular for every ordered pair $x,y\in\Sigma$ and either unit normal at $x$,
$$|\nu_x\cdot(y-x)|\le |y-x|^2/(2R).$$
We give global bounds for adding back the perturbations. For a planar point $p=(p_1,p_2)$ set $v=(p_1/4,p_2)$ and define $V(p)=v h_1(|v|^2)$ with
$$
h_1(s)=
\begin{cases}
s^{-1/2},&s\ge .25,\\
2-4(s-.25)+12(s-.25)^2,&0\le s\le .25 .
\end{cases}
$$
Both derivatives match at the join. The transversely unperturbed cylinder ellipse has $|v|\ge.5$, and $V$ there is its exact outward unit normal. Globally $\|V\|_\infty\le1.875$, $\|DV\|\le8.75$ and $\|D^2V\|\le42$. Inside this follows from $|h_1|\le3.75$, $|h_1'|\le10$, $|h_1''|\le24$ and the first and second product rules for $v h_1(|v|^2)$. Outside, differentiation of the unit vector gives a first bound $1/|v|$ and a second bound $6/|v|^2$. The intervening linear map has operator norm 1.

Put $b(z)=64v_z^3(1-v_z)^3$ where $v_z=(|z|-.05)/.15$ lies in $[0,1]$, and zero otherwise. This has $|b|\le1$, $|b'|<3.5/.15$, $|b''|\le24/.15^2$, obtained by differentiating $(1-(2v_z-1)^2)^3$. The global neck correction is $2\cdot10^{-5}(b(z)V(p),0)$. Its first derivative norm is below $.0011$. Its second derivative norm is bounded by
$$2\cdot10^{-5}[42+2(3.5/.15)(8.75)+(24/.15^2)(1.875)]<.050.$$

For the upper graph choose $\chi_z=S((z-.26)/.18)$, and add $\chi_z h_m(R_{-\tau}p)e_z$ in ambient space. For fixed $t$ this produces exactly the desired rotated physical graph. The bottom is untouched. On the nonflat upper part with $z>.26$ each transverse level encloses the disk of radius $1-a\ge.518$, so no unintended shoulder points meet the graph's compact support. The planar return outside the upper disk also misses it.

Here are explicit bounds for its two derivatives. On the radial cutoff of the first term, $|S'|\le1.875$ and $|S''|<5.78$ give $\|\nabla C_*\|\le46.875$ and $\|\nabla^2 C_*\|<3613$, including the tangential radial-Hessian eigenvalue $|C_*'|/d$ on $d\ge.08$. As $|xy|\le .0072$, $|\nabla(xy)|\le .12$, its Hessian contribution is at most $.001[1+2(.12)(46.875)+.0072(3613)]$. For $d^p[1-S(d/.006)]$, $p=2+\sigma_j$, both eigenvalues of the radial Hessian are bounded by
$$.006^{\,p-2}\,[p(p-1)+2p(1.875)+5.78].$$
For its value and gradient use $.006^p$ and $.006^{p-1}(p+1.875)$. Since the marker regions are disjoint these yield
$$|h_m|<.00000722,\qquad|\nabla h_m|<.00048,\qquad\|\nabla^2h_m\|<.046.$$
The extra height cutoff has $|\chi_z'|\le1.875/.18$ and $|\chi_z''|<5.78/.18^2$. The first derivative of the ambient graph displacement has norm below $.00056$ and its second derivative has norm at most $.046+2(.00048)(1.875/.18)+.00000722(5.78/.18^2)<.058$. The vertical supports of the neck correction and the upper displacement are disjoint. There is therefore a global $C^2$ map $\Phi_\tau=I+U_\tau$ taking the base boundary to the actual phase, with $\|DU_\tau\|<.002$ and $\|D^2U_\tau\|<.06$ for every $\tau$. All these are Euclidean operator or bilinear operator norms and the constants are unchanged by the cap rotation.

For clarity, write $m=.998$, $L_1=1.002$, $L_2=.06$. The map is globally lower Lipschitz with constant $m$ and upper Lipschitz with constant $L_1$. For an actual transformed unit normal $\tilde\nu$ at $\Phi_\tau(x)$, $D\Phi_\tau(x)^T\tilde\nu$ is a normal multiple at $x$ of magnitude at most $L_1$. Taylor's integral remainder on the actual Euclidean segment $[x,y]$ and the preceding supporting-ball estimate give
$$
|\tilde\nu\cdot(\Phi_\tau(y)-\Phi_\tau(x))|
 \le \tfrac12 (L_1/R+L_2)|x-y|^2
 \le \frac{L_1+R L_2}{2R m^2}|\Phi_\tau(y)-\Phi_\tau(x)|^2.
$$
This controls every ordered pair, including different charts and both signs. If a point at distance $s$ had two nearest points then its two equal squared distances, subtracted, would contradict this inequality for $s<Rm^2/(L_1+RL_2)$. Thus
$$\operatorname{reach}(F_t(M))\ge \frac{.48(.998)^2}{1.002+.48(.06)}>.463>.1D_0.$$
The annular material relabelling leaves the actual component images used in this argument unchanged. Any independently fitted static graph requires its own tube estimate.

## 5. A length the metric design must pay

Write a fixed angular-invariant metric on the annulus in its material chart as
$$g=E(w)\,dw^2+2B(w)\,dw\,dq+G(w)\,dq^2,\qquad G>0,\quad E-B^2/G>0.$$
On the lower half cut at a round plane collar $w=w_c$ of actual flat material radius $r_c$ and retain its true unmarked planar disk. The integral
$$P(g)=\int_0^{w_c}\sqrt{E(w)-B(w)^2/G(w)}\,dw+r_c$$
is independent of the constant angle of the incoming waist path. From the two opposite long-axis material points integrate $q'=-B/G$ with starting angles $0,\pi$ out to $w_c$. The resulting endpoints remain antipodal there. Join them by the genuine disk diameter. This is a full path of $g$-length $2P$, including the true circular-cap contribution. The same bound follows on the reflected upper and lower design if only the lower disk is used. Any actual field satisfying $\|g^{-1/2}(I_F-g)g^{-1/2}\|\le\epsilon$ gives physical path length at most $2\sqrt{1+\epsilon}P$. This remains true for an arbitrarily leaning intermediate surface. Choosing $q$ constant instead would unnecessarily increase this upper bound when $B\ne0$.

At the two long-axis points at initial phase the Euclidean chord has length $4$ and both tangent planes are perpendicular to it, because the actual field there is the protected open waist cylinder. Let $r$ be a lower reach bound on that actual closed $C^2$ surface. A shortest unit-speed geodesic between these two labelled points has length $d$, space curvature at most $1/r$ and initial and final tangent making angle $\pi/2$ with the chord direction. For a $C^2$ isometric immersion this curvature bound just uses the physical second fundamental form; the nearest-point definition of reach gives the principal curvature bound from tangent balls. A minimizing geodesic exists on the compact surface, and the $C^1$ induced metric suffices for the minimizing curve's Euler equation and its $C^2$ regularity in a local regular chart.

It suffices to use any stated lower radius $0<r\le4/\pi$. Indeed $d\ge4\ge\pi r$, so the first and last segments of length $\pi r/2$ are disjoint in arclength. On either segment, measured inwards from its own endpoint, the tangent projection on the chord direction is at most $\sin(s/r)$. The projected total is exactly 4. Applying this to $d-4$ gives
$$
2\sqrt{1+\epsilon}\,P(g)\ \ge\ d\ \ge\ 4+2\int_0^{\pi r/2}(1-\sin(s/r))\,ds
=4+r(\pi-2).
$$
For a hypothetical qualifying field with the same actual waist, $D_0\ge4$, hence one may always take $r=.4$ under the current rule. This demands $P(g)>2.2283$ at $\epsilon=10^{-6}$. With a separately certified $r=.46$ at the qualifying field one would require more. The lower bound uses the true shortest physical path, not a curvature estimate on a chosen material line or on a derivative of the metric error.

The entire half-cylinder through $w=f=.05$ is protected, including its boundary tangent planes. Take the same two diametrically opposite long-axis labels at the near face $w=f$ of the lower half-cylinder. Their Euclidean distance is still 4 and the initial and terminal planes still have zero chord component. The lower-cap route now omits length $f$ on each branch because $E=1$, $B=0$ on $0\le w\le f$, while the antipodal passage through the complete lower disk is unchanged. Thus the stronger condition on exactly the same metric and the same surface is
$$
P(g)\ \ge\ f+\frac{2+r(\pi/2-1)}{\sqrt{1+\epsilon}}.
$$
At one part per million this is strictly greater than $2.2783$ for $r=.4$, and strictly greater than $2.3125$ for $r=.46$. The latter implication applies when that larger radius has been paid for the candidate under consideration. The revised proposed pre-freeze design goal is $2.34$; it gives scalar margin in this comparison without supplying an embedding. The weaker waist-center estimate above remains valid by itself.

The source's unaltered starting target has $B=0$, unit $E$ up through the turn, and on the plane $\sqrt E=1-C'(R_0-a_*-.5)$. The bracket is positive, as $R_0\ge1$ and $a_*\le.482$. Integrating to the circle and appending its true radius gives exactly
$$P_{\mathrm{start}}=H+l+R_0-a_*.$$
For an elementary upper bound, $R_0$ is twice the normalized angular mean of $\sqrt{1-\tfrac34\sin^2\beta}$. Bound the square root above by its Taylor polynomial through degree four at zero with negative nonconstant coefficients, namely $1-x/2-x^2/8-x^3/16-5x^4/128$. The means of $\sin^{2j}\beta$ at $j=1,2,3,4$ are $1/2,3/8,5/16,35/128$. Substitution gives $R_0<1.55$. Thus $P_{\mathrm{start}}<.20+.756+1.55-.48<2.028$. Keeping that target frozen rules out every otherwise free return with the protected waist, the specified lower disk and the required normal thickness and metric tolerance.

The proposed co-design chooses three actual functions for a positive-definite rotational target alongside the static physical field. In a Cholesky parametrization $\sqrt{E-B^2/G}=\sqrt{E_{\rm base}}\exp(M_\gamma)$ the integral is directly available as $\int\sqrt{E_{\rm base}}\exp(M_\gamma)\,dw+r_c$. This must increase by a finite amount before a qualifying target can be frozen. A penalty may use the positive part of $4+r(\pi-2)-2\sqrt{1+\epsilon}P$, but measuring a finite quadrature is not a continuous integral certificate. The two angular and longitudinal diagonal rows and the mixed row, the entire dynamic material and shape conditions, and the all-phase normals must then hold for the same fitted world and the same frozen target through refinement. The seed's curvature and displacement estimates do not substitute for these measurements.

This lower bound does not establish rigidity of arbitrary sign-changing cap metrics on a closed sphere. It uses the protected long-axis waist pair, their true tangent planes, the circular lower disk and the specified angular-invariant metric in between. Outside the protected regions the proposed three-dimensional correction can change positions and normals, and the initial metric design can increase $P$. Original R1211 uses a different static body and donor. R1215 diagnoses the much smaller material window of the earlier packet inputs.
