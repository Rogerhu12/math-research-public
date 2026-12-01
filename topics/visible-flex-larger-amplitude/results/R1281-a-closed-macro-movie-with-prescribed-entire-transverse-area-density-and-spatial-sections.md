# R1281. A closed macro movie with the prescribed entire transverse area density and genuinely spatial normal sections on the R1277 metric

Write $L$ for the full arclength of the original $.01\sin2q$ center in R1277, $\rho=.30$, $s\in\mathbb R/L\mathbb Z$ for its arclength coordinate, and $\phi=v+\Sigma_0(s)$ for the one fixed Bishop material angle. We construct an independent closed comparison with the same entire initial $F_0$ and both of the same true three-dimensional terminal marks. Their intermediate path is free. The complete $g_{\phi\phi},g_{s\phi}$ match the target, and the third row satisfies the additional *full function* condition
$$
 \int_0^{2\pi}\sqrt{g_{ss}(s,\phi,t)}\,d\phi=2\pi
 \qquad\text{for every }s,t.
\tag{1}
$$
This equals the value for $F_0$ at each $s$ and is equivalent, under the two other exact rows, to prescribing the complete area per longitudinal coordinate. Both small labels are fixed to this comparison when making the transverse sections truly nonplanar. The macroscopic displacement bound is $>.730$, the reach bound is $>.261$, and the Hausdorff quotient is strictly positive. The angular variation of the remaining longitudinal error is unpaid. This construction does not change the R1280 Run164 baseline.

## 1. A finite redistribution of the full center length

The original terminal half chord is
$$
 b=\sqrt{(1-.61/\sqrt2)^2+.30^2(.02)^2/(1+.02^2)}\in(.5686,.570).
$$
Take $n=65536$, $c_n=4^{-n}{2n\choose n}$, $k=1/[(2n+1)c_n]$, and $r_*=(b-k)/(1-k)$. The recurrence $c_{n+1}/c_n=(2n+1)/(2n+2)$ and $(2n+1)^2>4n(n+1)$ give $c_n\ge1/(2\sqrt n)$ by induction. Thus $k<1/256$ and $.5668<r_*<.570$ (using $.5686$ in the numerator of the equivalent expression $b-(1-b)k/(1-k)$).

We prescribe the *planar* center by its radius of curvature as a function of its outward normal angle $\theta$. At progress $a\in[0,1]$ this is
$$
 r_a(\theta)=(1-a)+a\left[r_*+(1-r_*)\cos^{2n}\theta/c_n\right].
\tag{2}
$$
Its mean is one, its period is $\pi$, it is even, and $r_a>.5668$. The closed planar curve is the primitive with derivative $r_a(\theta)(-\sin\theta,\cos\theta)$ and initial point $(b_a,0)$, $b_a=1-a+ab$. Indeed the half-period change in its horizontal coordinate is $-2b_a$ and in its vertical coordinate zero. The full period closes, and the continuously strictly increasing tangent makes the curve embedded and convex. The new planar arclength $u=\int_0^\theta r_a$ runs through $[0,2\pi]$ and its quarter stations correspond to those of $\theta$. The inverse is smooth in every variable. Write $P_a(u)$ for this physical position. Half a period changes its sign.

Over the first half of movie time keep $a=0$ and turn a height phase $\chi$ from $0$ to $\pi/2$. Over the second half hold $\chi=\pi/2$ and increase $a$ from $0$ to $1$. For example use in each half the normalized integral of $\exp[-1/(x(1-x))]$ over $0<x<1$, with its flat endpoint extensions. Before a final time-dependent Euclidean motion the center is
$$
 C_t(u)=\big(P_a(u),\,\epsilon\sin(2u+\chi)\big),\qquad \epsilon=.01.
\tag{3}
$$
The true speed is $\sqrt{1+4\epsilon^2\cos^2(2u+\chi)}$ and its integral over the circle is exactly $L$ at every phase. Its arclength from $u=0$ gives the common material $s$. Half a period is always $L/2$. At $t=0$ this is precisely the R1277 center with its original registration.

Let $h=2\epsilon\cos(2u+\chi)$, $T$ be the true unit tangent, $E$ the inward horizontal planar normal and $D=T\times E$. The frame spin with respect to $u$ equals $(h/\sqrt{1+h^2})\,\theta_u$. A genuine parallel frame $U,V$ is obtained by $U=E\cos P-D\sin P$, $V=E\sin P+D\cos P$, with $P$ the integral of this spin from zero. This primitive is zero at both $u=\pi,2\pi$. In stage one $\theta_u=1$ and a quarter-period shift reverses $h$. In stage two $h=-2\epsilon\sin2u$ changes sign under $u\mapsto\pi-u$ while $\theta_u$ is unchanged. Both integrands repeat with period $\pi$. Thus $U,V$ return as genuine world vectors and, under a half-period change, rotate by $\pi$ about the vertical axis. With $\alpha=\pi t/2$ take
$$
 X_*(s,\phi,t)=C_t(s)+\rho[U_t(s)\cos(\phi+\alpha)+V_t(s)\sin(\phi+\alpha)].
\tag{4}
$$
At $t=0$ the frame starts with the original $N,B$ and is parallel, so this is the complete original immersion in the fixed chart $\phi$. Write $K_1=T_s\cdot U$, $K_2=T_s\cdot V$. Direct differentiation gives the exact metric
$$
 H^2ds^2+\rho^2d\phi^2,\qquad H=1-\rho[K_1\cos(\phi+\alpha)+K_2\sin(\phi+\alpha)] .
\tag{5}
$$
The positive sign of $H$ follows from the tube bound below. Integrating (5) gives (1) identically. Before perturbing circular sections, the residual in $\sqrt{g_{ss}}$ has only its two first Fourier coefficients. The target uses its own original Bishop curvature vector and its initial clock.

At the terminal marks $(0,\pi),(L/2,\pi)$ the center heights equal $\epsilon$, the tangents are horizontal and the offsets are $-\rho e_z$. Rotate horizontally by the angle of $(\lambda,.30(.02)/\sqrt{1+.02^2})$, $\lambda=1-.61/\sqrt2$. This makes the two horizontal positions exactly those in R1277, by the definition of $b$. Translate by $-\epsilon+\rho(1-1/\sqrt{1+.02^2})$ vertically to obtain the two actual terminal positions. Interpolate the rotation angle and translation smoothly from zero, and apply this one Euclidean motion to the entire body at every phase. The material supremum modulo all $E(3)$ still exceeds $.730$.

The terminal major horizontal half-width exceeds $1.24$. Indeed,
$$
 b_y=\int_0^{\pi/2}r_1(\theta)\cos\theta\,d\theta
 \ge r_*+(1-r_*)\frac{\pi}{2}\frac{2n+1}{2n+2}>1.24.
$$
Here $\cos^{2n+1}\ge\cos^{2n+2}$. The two extremal planar positions at these long-axis stations are opposite, and a horizontal outward offset by $\rho$ at each is available on the normal circle. Hence the world diameter at the endpoint exceeds $3.08$, while the true initial diameter is below $2.601$. The Hausdorff distance modulo all Euclidean motions exceeds $.239$.

## 2. The quantitative global normal tube

All physical normal angles in (2) turn through $2\pi$. Subtract the inward offset of radius $d=.5668$ from the planar support parametrization in the sense $P_a+dE$. It is another strictly convex regular curve, with tangent speed $r_a-d>0$ in normal angle. The original curve is its outer parallel, and each intermediate signed parallel with $|z|<d$ is likewise an outer parallel of this same convex core. These parallels are embedded, mutually disjoint, and regular. This gives planar boundary reach at least $d$.

For two points with planar chord of norm $D_p<2d$, the shorter planar arclength $l$ obeys $l\le2d\arcsin(D_p/(2d))\le(\pi/2)D_p$. This is the closed-set reach/metric-distortion theorem of Boissonnat–Lieutier–Wintraecken applied to this closed planar curve. Along that arc use its oriented planar tangent $T_p$ at the first foot, and take signed arclength if the shorter arc runs backwards. The planar normal component of the chord has absolute value at most $D_p^2/(2d)$, by the two tangent open disks. The component in the second true normal direction $(e_z-hT_p)/\sqrt{1+h^2}$ has absolute value at most
$$
 \left(.020+\frac{.010}{d}\right)l^2 < .094 D_p^2 .
$$
Indeed the height has second $u$ derivative of modulus at most $.040$, and the signed difference between arclength and the chord projection on $T_p$ has modulus $\le l^2/(2d)$ by integrating the change of planar tangent, whose derivative is bounded by $1/d$. These two normals are orthonormal. With $D_3$ the space chord length this yields
$$
 \frac{|\operatorname{proj}_{T^\perp}\Delta C_t|}{D_3^2}
 \le\sqrt{(1/(2d))^2+.094^2}<.888 .
$$
For $D_p\ge2d$ the bound $1/(2d)<.888$ follows directly from $|\operatorname{proj}_{T^\perp}\Delta C_t|\le D_3$. The complete ordered chord inequality proves center reach at least $1/(2\cdot.888)>.563$. For example each true signed tangent ball centered at a normal vector of smaller norm has its foot as unique nearest point by expanding the squared chord. The compact center is embedded because its planar projection is. The full radius-$.30$ tube thus has reach $>.263$ by the center normal bundle on $0<\rho+z<.563$. In particular every phase satisfies the new diameter-normalized bound with a strict margin. No curvature derivative of the concentrated support profile was used as a substitute for this distant-foot estimate.

**Primary distance result.** J.-D. Boissonnat, A. Lieutier and M. Wintraecken, *The reach, metric distortion, geodesic convexity and the variation of tangent spaces*, Journal of Applied and Computational Topology 3 (2019), 29–58. [Original publication](https://doi.org/10.1007/s41468-019-00029-8)

## 3. A full-neighborhood transverse inverse at this different comparison

For clarity all computations may be made before the harmless global rigid motion in §1. For any tube with parallel frame over a closed center and common center arclength, (4)–(7) of R1280 apply with $l=\rho$, reference longitudinal coefficient $H$ from (5), and $c_1=-H_\phi/H$. Allow in that construction both profiles $j_1=\cos(\phi+\alpha)$ and $j_2=\sin(\phi+\alpha)$. For $y=p+d_1j_1+d_2j_2$, the equation for $u=p+\mu_1d_1+\mu_2d_2$ is
$$
 u'-n_0u=h_1d_1+h_2d_2+G/A,
 \quad h_j=\mu_j'+C_0\mu_j/A-C_j/A .
$$
Here $C_j=-\int I(B\partial_\phi j_j+\omega_\phi j_j)$ and $\mu_j=\int(I l/a_1)j_j/A$ in the notation of R1280. At the reference $\mu_{j,*}=\rho K_j$ by integration of the differentiated sine primitive in R1280 §3, rotating the two angular components together at any station where $(K_1,K_2)\ne0$. If both are zero the identity follows directly from angular averaging. Take $d_j=d_*h_{j,*}$ in the original construction. Its scalar denominator becomes $\int D\sum_j h_j h_{j,*}>0$ close to the reference as long as $(K_1,K_2)$ is nonconstant in $s$. A constant parallel curvature vector would give a plane circle (or straight line), by the ambient frame ODE. No center (3) is a plane circle. In stage one the distinct horizontal first and vertical second harmonics preclude even planarity. In stage two a plane containing (3) must, by half-period symmetry, have constant height or vertical planar projection contained in a line: adding the plane equations at $u,u+\pi$ and using nonconstant height forces the height coefficient and constant to vanish. Both possibilities are excluded. The positive scalar margin is uniform by compactness in phase. This proves the nearby whole two-row right inverse, with its same finite tame loss.

At the marked stations $U=E$ is horizontal inward and $V=D$. The radial component of each marked half chord is $b_a+\rho\cos\alpha\ge b$. The following observation lets us complete the exact mark variations without changing *any* longitudinal area density to first order. For an angular-only $y(\phi)$ put $W=yE_2-y_\phi n$, with $E_2,n$ the unit angular tangent and radial normal of (4). This field has zero two-row variation by direct differentiation, because its physical parallel frame coordinates are independent of $s$ and $W_\phi\cdot E_2=0$. If $y$ contains only angular frequency two then $W$ has zero angular mean in parallel coordinates. Its derivative $W_s$ is longitudinal and has zero mean longitudinal component. It therefore preserves the full density $\mathcal A(X)(s)=\int|X_s\times X_\phi|\,d\phi$ to first order. The value and first derivative of such a $y$ at $\phi=\pi$ can be chosen independently. In particular one can prescribe that $W$ at this angle equal the parallel vector $-U$ at every $s$. That pair of marked values has nonzero component along the actual marked chord difference. Using this field for the one length component, and rigid motions for the remaining five components, permits arbitrary first-order mark changes while preserving both rows and $\mathcal A(s)$ at the reference. For $D\mathcal P$ near this reference, project the chosen field to the nearby two-row kernel exactly as in R1280 §4. Its mark length coefficient stays separated from zero. This gives a whole-neighborhood right inverse $\mathcal R_X$ for the two row functions and both three-component point outputs.

## 4. Two real half-period masses, then the full density

Let $I_0=[0,L/2]$, $I_1=[L/2,L]$, and $M_j(X)=\int_{I_j}\mathcal A(X)(s)\,ds$. We give two independent physical variations in $\ker D\mathcal P$ at the reference to adjust these masses. This finite control applies at every phase.

* A section-center translation $-U$ has exactly zero transverse-row variation and changes $\mathcal A$ by $2\pi\rho K_1$. Subtract the angular-frequency-two field of §3 equal to $-U$ at the marks; the result has zero mark variation and the same area variation. Both half integrals of $K_1$ are strictly positive. In fact
$$
 \int_{I_j}K_1\,ds
 =\int_{j\pi}^{(j+1)\pi}
 \left[\frac{\theta_u\cos P}{\sqrt{1+h^2}}
       -\frac{h_u\sin P}{1+h^2}\right]du>3 .
$$
Here $|P|\le .02(2\pi)<.126$, $\int\theta_u\,du=\pi$ per half, and $|h_u|\le.04$. These true half integrals are equal by the half-period world symmetry.
* For $f(s)=[1-\cos(2\pi s/L)]/2$ the reparametrization field $fX_s$ preserves the two reference rows: they are $\rho^2$ and zero. It changes the density by $(f\mathcal A)'=2\pi\rho f'$, so its two mass variations are $2\pi\rho$ and $-2\pi\rho$. Correct its marked values by the zero-density angular-frequency-two field and rigid motions of §3. This preserves the two half variations.

If $Z_i$ denote these two directions at the reference, $Z_i-\mathcal R_XD\mathcal P_XZ_i$ lie in the nearby exact linearized kernel. Their $2\times2$ mass matrix remains invertible uniformly in phase. Ordinary matrix inversion after using $\mathcal R_X$ now gives a smooth tame right inverse for the derivative of
$$
 \mathcal J(X)=(\mathcal P(X),M_0(X),M_1(X)).
\tag{6}
$$
The last two entries, like the marks, are functions of phase. The derivatives of $\mathcal A$ involve only one material derivative and smooth algebraic functions on a neighborhood of these immersions. Thus the finite matrix operation has a fixed finite tame loss in the fields, also after differentiating in time.

There are genuine spatial-section variations in this enlarged kernel. Take $x=\sin(2\pi s/L)\cos3\phi$ along $T$ and solve $y_s=-\omega_s x-(H/\rho)x_\phi$ by the half-period antiperiodic primitive in R1280 (8); all its reference coefficients are half-periodic by (3) and its world frame symmetry. Then $xT+yE_2-y_\phi n$ preserves the two rows. Correct its mark variation as in §3, then its two half masses using the two directions above. At $s=L/4$ the resulting $W$ still has coefficient one at $\cos3\phi$ in its $T$ component. The rigid fields at that station have degree at most one in their $T$ component. The first mass control is transverse, and the second contributes longitudinally only $fH$ and the same rigid corrections.

Put $e(t)=\sin(\pi t/4)$. Seek $\widetilde X=X_*+\eta eW+\eta^2e^2Z$ and rescale the difference of (6) by $\eta^2e^2$. The smooth extension used in R1280 §5 applies also to $M_j$: use the exact second-order Taylor integral of their smooth density in the jets. The derivative in $Z$ is $D\mathcal J_{\widetilde X}$ even where $\eta e=0$. At $\eta=0$ cancel $\tfrac12D^2\mathcal J_{X_*}[W,W]$ by the right inverse just proved. Applying Hamilton III.1.1.3 to the augmented parameter/residual as in R1280 yields a smooth family of $Z$ bounded near $\eta=0$. This is one solution on the whole compact phase interval. One may extend a little beyond it and return the design gauges smoothly along the same path to obtain a compact phase circle with all open rank margins, as in R1280. This extension concerns the passive time variable. In particular $\widetilde X_0=F_0$ as an entire immersion. The two metric rows, both point values and both half masses are exactly the prescribed reference values.

For $\widetilde X$ the desired last normalization is now an actual closed reparametrization. Define
$$
 b(s)=\frac1{2\pi\rho}\int_0^s\mathcal A(\widetilde X)(u)\,du .
$$
It has positive derivative, $b(L/2)=L/2$, $b(s+L)=b(s)+L$. Work at each phase with the global diffeomorphism $(s,\phi)\mapsto(b^{-1}(s),\phi)$. Both mark positions stay fixed, both transverse metric rows stay exact and the transformed area density is identically $2\pi\rho$. This proves (1) on the actual world family. The initial map $b$ is the identity. All dependence is smooth. Since $b^{-1}(s)=s+O(\eta e)$, this reparametrization contributes to the first variation only a longitudinal component times $H$ at a fixed station, of angular degree at most one. The actual $\cos3\phi$ coefficient argument on three noncollinear transverse reference points from R1280 §5 therefore still makes the curve at $s=L/4$ nonplanar for every $0<t\le1$ and a sufficiently small fixed $\eta\ne0$. Uniform quadratic remainders follow by smoothness and the explicit scaled form; the inverse clock is the identity plus $\eta e$ times a bounded smooth function. Equivalently perform that coefficient argument at the station $b^{-1}(L/4)$ before this reparametrization, where $\sin(2\pi b^{-1}(L/4)/L)$ stays bounded away from zero.

Uniform $C^2$ proximity to (4) preserves signed normal radius $>.261$ by the compact embedding argument in R1280, applied first to any fixed radius between $.261$ and $.263$. The endpoint diameter separation still proves $\delta_E>.23$ and the two retained marks give $\delta_{\mathrm{mat}}>.730$. The area condition removes the full constant angular coefficient of $\sqrt{g_{ss}}-\sqrt{(g_0)_{ss}}$ at *every* longitude and phase. It neither removes the nonconstant angular modes nor supplies an iteration for them. No comparison of the whole maximum Gram error of (4) with that of the different finite step R1280 is asserted.
