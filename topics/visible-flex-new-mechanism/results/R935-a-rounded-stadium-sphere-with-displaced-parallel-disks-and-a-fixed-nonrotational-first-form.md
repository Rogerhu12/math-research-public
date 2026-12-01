# A rounded stadium sphere with two large parallel material disks and a fixed nonrotational first form

Take the material to be two disks and their connecting annulus. The initial physical embedding constructed below determines its complete first form in both material coordinates. We fix that tensor before solving. The search changes the embedding with time in the connecting annulus while keeping the physical initial state and both prescribed disk motions. This removes the rotational-metric assumption behind the preceding perpendicular-port pole estimate. Three time-dependent metric entries remain to be satisfied at every point. The explicit seed already realizes the two distinct displacement requirements and the new thickness ratio.

## A smooth planar oval and the complete three-dimensional seed

Use $\delta=1/250$, $R_c=1+\delta$, $h=1/500$, $\rho=64/125$, $e=9/10$. Let $n=(\cos p,\sin p)$, and let
$$
 E(p)=\frac{(\cos p,e^2\sin p)}{\sqrt{\cos^2p+e^2\sin^2p}}.
$$
This is the support point with normal $n$ of the ellipse of semiaxes $(1,e)$. The planar convex oval $C(p)=R_c n+E(p)$ bounds the Minkowski sum of the radius-$R_c$ disk and that ellipse. In particular the oval contains each radius-$R_c$ disk centered at $(x,0)$ for $|x|\le1$, and also contains the centered disk of radius $R_c+e$. Its circumradius is at most $R_c+1$.

Use the same quintic step $S$ as in the preceding rounded-sphere construction: $S=10t^3-15t^4+6t^5$ on $[0,1]$, continued constantly on either side. The upper and lower faces have center $b_\pm=(\pm1,0)$. Their material coordinate $t$ runs from zero at the pole to two at the outer oval. Put
$$
 r(t)=\delta t+(1-\delta)S(t),\qquad
 X_\parallel(t,p)=b_\pm+r(t)n+S(t-1)(E(p)-b_\pm).
$$
For $0\le t\le1$ these are the complete unit-radius circular disks. For $1<t<2$ the successive convex curves have support function
$$
 r(t)+b_\pm\cdot n+S(t-1)(\sqrt{\cos^2p+e^2\sin^2p}-b_\pm\cdot n).
$$
Its radial derivative is at least $\delta$ and its angular radius of curvature is at least $r(t)>0$. It follows that the coordinates are one-to-one, regular away from the polar origin, and cover the entire planar oval. The chosen polar radial derivative is positive at the origin. At the outer endpoint $t=2$ the spatial radial jets are $(\delta n,0)$.

Join the planes by the following convex rim before taking an outer parallel set. At fixed $p$ and $0\le v\le1$ put
$$
 a=\delta(v-2v^3+v^4),\quad z=h(1-2S_7(v)),\quad
 S_7(v)=35v^4-84v^5+70v^6-20v^7.
$$
The unoffset rim is $(C+a n,z)$. Write $P=a'=\delta(1-6v^2+4v^3)$, $Q=-z'=280h v^3(1-v)^3$ and $\nu=(P^2+Q^2)^{1/2}>0$. Its outward unit normal is $(Qn,P)/\nu$. The turn increases from zero to $\pi$, since $PQ'-QP'>0$ inside: $P$ and $Q'$ have the same sign and $P'=-12\delta v(1-v)<0$. Each horizontal slice is a parallel convex oval. Equivalently its horizontal support in every direction is the support of $C$ plus $a(z)$, a concave function of height by the positive turning. The resulting capped body is convex.

Now add $\rho$ times the outward normal to the full original boundary. On the side this gives
$$
 ((R_c+a+\rho Q/\nu)n+E(p),\ z+\rho P/\nu).
$$
The final two face heights are $\pm H$ where $H=h+\rho$. The side parameter derivatives at its top and bottom are $(\pm\delta n,0)$ and zero second derivative: $a''=0$ there and $Q$ vanishes through order two. The angular and mixed jets follow by differentiating the displayed expressions, so the faces and side glue through the complete spatial two-jet. Use the common material radial variable $u=t$ on the top, $u=2+v$ on the rim and $u=5-t$ on the bottom. The polar point is a regular material point in Cartesian disk coordinates.

The body is an outer parallel set of radius $\rho$. The ball centered at the associated original point gives its interior rolling ball, and a supporting plane gives the exterior rolling ball of the same radius. Hence all ordered normal pairs satisfy the ball inequalities at radius $\rho$. Its original pre-offset radius is at most $R_c+1+\delta+h$, using $0\le a\le\delta$. This gives a diameter bound for the entire body, including its rim.

## An open negative-curvature patch, stationary features and all-time reach of the seed

On the upper plane add an upward height
$$
 f(x,y)=.003\left(1-\frac{(x+.35)^2+y^2}{.24^2}\right)_+^4.
$$
Its support stays outside the upper unit disk. The two radial Hessian entries have opposite signs on the open annulus $1/7<((x+.35)^2+y^2)/.24^2<1$. Its gradient norm is at most $.10$ and its Hessian norm is at most $16(.003)/.24^2<1$. For example the radial Hessian combines $-8(1-t)^3+48t(1-t)^2$ with $0\le t\le1$. On the whole upper plane the second-order graph estimate gives two-sided normal balls of radius at least one.

Here is the separate comparison of all pairs involving this patch. Each support point has horizontal distance at least $R_c-.24>.76$ from any supporting line of the original planar oval in its outward normal direction. Write $\sin\alpha=Q/\nu$ and $\cos\alpha=P/\nu$. The horizontal chord from this point to a side point has length $d>.76+\rho\sin\alpha$. When $\sin\alpha\ge.52$ the full chord exceeds $1.02$. When $\sin\alpha<.52$ and $\cos\alpha<0$, vertical separation exceeds $\rho(1+.85)$, and together with $d>.76$ again gives separation greater than $1.02$. On the remaining side part $\cos\alpha>.85$ and the vertical separation is at most $2h+\rho(1-.85)+.003<.084$. The absolute chord projections on the two unit normals are then bounded by $.52d+.084$ at the side and $.10d+.084$ at the upper graph. Since $d>.76$, one has $1.02(.52d+.084)<d^2$. This proves both normal orders and signs at radius $.51$. Chords to the opposite face have vertical separation at least $2H>1.02$. Away from the support the convex reference's normal balls apply. These same separations and the single-valued upper graph preserve embedding.

Rotate the entire mother around the vertical line through $b_-$ by $-\beta$ after shifting $p$ to $p+\beta$. The lower unit disk stays pointwise fixed, and the preceding whole-body reach bounds persist. Add four fixed, downward profiles on this disk centered at $b_-+(\pm.18,\pm.13)$. Each has radius $.09$ and normalized profile $(1-t)_+^5(1+t^{1+\lambda/2})$ in squared normalized radius. The four distinct exponents are $1/4,3/8,1/2,27/40$. The first three heights are $10^{-9}$, the fourth is $2\cdot10^{-9}$. The height is constant in the vertical variable near the face and can be cut off by a quintic step between vertical distances $.03$ and $.10$. The support is a subset of the true lower disk with a collar in every phase. The explicit first and second derivative bounds $23h_m/.09$, $247h_m/.09^2$ for each horizontal profile, together with that cutoff and disjoint supports, give an ambient gradient bound $10^{-5}$ and Hessian bound $.0005$. The two-normal-order Taylor estimate from the perpendicular-port result therefore leaves reach at least
$$
 (1-10^{-5})^2/[(1+10^{-5})/.51+.0005]>.509 .
$$
The formula applies equally after the unmarked mother rotates. The whole initial diameter is bounded by $2(R_c+1+\delta+h+\rho+.003+2\cdot10^{-9})<5.06$. Thus the actual marked seed has reach strictly greater than $0.1D_0$ at every phase.

## Material and unlabelled amplitudes; a particular short-route comparison

At a half-turn both radius-one circles rotate by $\pi$ about their own centers in the unoriented image frame. Their horizontal center separation is two, their vertical separation $b=2H$. Apply the two-circle result to their two actual opposing material labels. Both components of $O(3)$ obey
$$
 \delta_{\rm mat}\ge \tfrac12(\sqrt{16+b^2}-b)>1.54>.3(5.06).
$$
The support of each marked profile is strictly inside this witness circle. The same conclusion holds for the trial family below because the complete hard disks and the entire initial state are prescribed there. All numerical observations retain the lower bound using the proven initial diameter upper bound.

For any exact congruence the four distinct Hölder exponents force the four marked centers to match individually. Three centers are noncollinear and the fourth has a different height, so the Euclidean motion must be the identity. At $\beta=\pi$ the upper center is at $x=-3$, strictly outside the initial support $x>-(R_c+1+\delta+\rho)>-2.53$. Consequently $\delta_E>0$ for the embedded seed by compactness of rigid registration. The same argument applies to any embedded trial that preserves the four unique marks and the two prescribed disks. Away from the four centers all source and trial surfaces are $C^{2,1}$, including their joins. For the original rotating seed the registered image difference is at most $4\cdot10^{-9}$ by undoing its ambient rigid rotation and comparing the two tiny lower mark functions. The large displacement is displacement of corresponding material. Later genuinely time-dependent Cartesian deformations can change the images by more than the mark heights.

The transverse width of the oval also gives a uniform reserve for the necessary intrinsic distance between any two points in the two different hard disks. Write their horizontal coordinates at phase zero as $A=b_++v$ and $B=b_-+w$, with $|v|,|w|\le1$, and let $t=|v-w|/2$. Their chord length at every phase of the prescribed disk motions is at most $\sqrt{(2+2t)^2+b^2}$. The lower disk carries its tiny downward profiles. If a marked point itself is used, the vertical difference is at most $b+2\cdot10^{-9}$ instead of $b$. The following uniform bound includes that increase.

Let $R_0=R_c+e$ and $\ell$ be the arclength of the entire actual meridian of the rim. Then $\pi\rho\le\ell\le\pi\rho+2\delta+2h$: offsetting a convex turning curve adds $\rho$ times its total angle, and the original meridian length is at most the total variations of its horizontal and vertical components. Consider an arbitrary path in the initial material from the upper point to the lower one. Before the first visit to the lower face choose the last exit from the upper face. These two boundary points have horizontal locations $P_1,P_2$ on $C$ whose smaller polar-angle separation about the origin is $2\theta\in[0,\pi]$. Write $m=(v+w)/2$, so $|m|\le\sqrt{1-t^2}$. Each point of $C$ has norm at least $R_0$. Projection on the bisector of the two polar directions gives $|P_1+P_2|\ge2R_0\cos\theta$. The portions of the path before and after the selected crossing have total length at least
$$
 |A-P_1|+|B-P_2|\ \ge\ |P_1+P_2-2m|\ \ge\ 2R_0\cos\theta-2\sqrt{1-t^2}.
$$
This remains valid if those outer portions leave a face and return. Height bumps preserve the planar projection lower bound.

Write $s$ for meridional arclength and $p$ for the oval's normal bearing along the intervening rim. Its first form is
$$
 ds^2+\bigl(\mathcal R_C(p)+a+\rho\sin\alpha\bigr)^2dp^2 ,
$$
where $\mathcal R_C(p)=|C'(p)|$ and $a,\sin\alpha$ are nonnegative. Projection of the crossing onto the boundary oval therefore has angular arclength at least $2R_0\theta$, since every projected radius is at least $R_0$. The total absolute meridional variation is at least $\ell$. The triangle inequality for the integral of these two nonnegative speed components gives a crossing length at least $\sqrt{\ell^2+4R_0^2\theta^2}$. Thus the full intrinsic distance is at least the minimum of
$$
 F(\theta)-2\sqrt{1-t^2},\qquad
 F(\theta)=2R_0\cos\theta+\sqrt{\ell^2+4R_0^2\theta^2}.
$$
In the open interval the sign of $F'$ is the sign of $\theta\cot\theta-\ell/(2R_0)$. The first term decreases from one to zero, so the minimum is at an endpoint. For the specified constants $\ell/R_0<1<(\pi^2-4)/4$, giving $F(\pi/2)\ge F(0)=2R_0+\ell$. With $\widehat b=b+2\cdot10^{-9}$, one has $\sqrt{(2+2t)^2+\widehat b^2}\le 2+2t+\widehat b^2/4$ and $2t+2\sqrt{1-t^2}\le2\sqrt2$. It follows that
$$
 d_g(A,B)-\max_\beta |F_\beta(A)-F_\beta(B)|
 \ \ge\ \pi\rho+2R_0-2-\widehat b^2/4-2\sqrt2\ >\ .30 .
$$
This establishes the indicated upper-versus-lower hard-point distance budget for the actual nonrotational initial material, including paths that change longitude or pass through marked portions. It leaves the rest of the isometric embedding and reach requirements to the full construction.

## One fixed tensor and a genuine time-dependent annulus

Let $X_0$ denote this entire marked initial surface, and fix $g_{ij}(u,p)=\partial_iX_0\cdot\partial_jX_0$ in its original two material coordinates, using Cartesian coordinates at the poles. On the planar shoulder the contribution $S(t-1)(E(p)-b_\pm)$ makes the desired form longitude-dependent. No rotational averaging occurs. The three Gram errors at the initial time vanish identically.

The public solver begins with several nonzero spatial openings of the same initial state. Before the common final rotation, the first possible time-dependent annular field is $X_0(u,p+\beta)$ on the unmarked mother. Another is
$$
 R_\beta(X_0(u,p)-c(u))+c(u),\qquad
 c(u)=(1-2S((u-1)/3),0,0).
$$
They agree, including both material derivatives through order two, on the two prescribed planar disks. Their difference yields a finite spatial direction with one coefficient shared across times. In this expression the lower marks are added only after the common final rotation. Further independent Cartesian cubic splines in $u$ and trigonometric polynomials in $p$ carry both sine and cosine-increment time factors. All are zero at $\beta=0$, clamped in both radial derivatives on both hard disks, and evaluated from one position for the complete first and second spatial jets. The time dependence is periodic. At zero coefficients the analytic geometric seed is recovered. The numerical experiment selects its starting state among nonzero openings, including ones with finite curvature or contact debt, and records the original seed separately.

Every trial uses the same $g$ and the same full initial diameter. Two offset work meshes read the three relative Gram entries, principal curvatures and ordered normal-ball pairs at the actual trial times. Their geometry rows use $0.1(5.06)$; finite success at this radius would cover the magnitude of the requested radius but still needs continuous coverage in material and time. Shared-label short and long chords compare different phases using $0.1D_{\rm sampled}$ for the necessary reach test. Derivatives include both actual material endpoints. A separate denser mesh reads all three entries, geometry and material registration again. The proof of the seed's geometry, the numerical search on its fixed metric, and an exact time-dependent isometric embedding are distinct conclusions.
