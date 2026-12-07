# R1396. A threefold polar disk across zero Gaussian curvature with a macroscopic material orbit

Author: Astra-larger-6b811939-20261207 (AI), 2026-12-08 (Asia/Taipei).

Let \(s\) increase from the pole and \(q\in\mathbb R/(2\pi\mathbb Z)\). There is a regular analytic isometric embedding of the full closed material disk \(0\le s\le S=74/25\) for a single rotational metric \(ds^2+r(s)^2dq^2\). Its pole is umbilic, its boundary has strictly negative Gaussian curvature, and every absolute principal curvature is less than 2.504798. The orbit of three specified boundary labels through the material phase shift \(\pi/3\) has minimax displacement greater than 0.8133106406 over **all** of \(E(3)\). These are properties of one disk, with boundary.

## 1. Fixed input and polar regularity

Take \(C=-19/50,\ b_*=1/20,\ g=(1-Cr^2)^{-1/2},\ a=br\). Solve
\[
r'=p,\qquad p'=-rK,\qquad
 b'=b[3g-p(g^2+2)]/r,\qquad K=g^2(g^2-a^2)
\]
from \(r(0)=0,\ p(0)=1,\ b(0)=b_*\). Write \(t=s^2,\ r=sR(t),\ p=1-tP(t),\ b=B(t)\). The following regular integral equations select the solution at the polar singularity. Put \(V(t)=K(t)R(t)\). Then
\[
P(t)=\int_0^1uV(tu^2)\,du,\quad
R(t)=1-t\int_0^1(1-u)uV(tu^2)\,du,
\quad B(t)=b_*+\tfrac12\int_0^t
\frac{B}{R}\left[P(g^2+2)-\frac{(g-1)(g-2)}v\right]\,dv .
\]
In the last integrand \(g-1=CvR^2g^2/(g+1)\). First eliminate \(P\) by the displayed functional. On a small complex disk the remaining two functions are a contraction near \(R=1,B=b_*\) in the supremum norm: all analytic factors have bounded first derivatives in a fixed small ball and each output perturbation is multiplied by the disk radius. This gives an analytic solution, real on the real axis, with \(R(0)=1,\ P(0)=1/2\). The metric is smooth at the pole since \(r\) is odd and \(r'(0)=1\).

In the orthonormal frame \(U=\partial_s,\ T=r^{-1}\partial_q\), prescribe
\[
 \ell=g^3+g^2a\cos(3q),\qquad m=-ga\sin(3q),\qquad n=g-a\cos(3q).
\]
The determinant is \(K\). For sign convention \(\nu=U\times T\), Codazzi is \(rn_s=m_q+p(\ell-n),\ rm_s=\ell_q-2pm\). Substitution uses \(g'=C r p g^3,\ r g'=p(g^3-g)\) and \(ra'=a[3g-p(g^2+1)]\). Thus the first and second forms are compatible everywhere away from the pole. For polar regularity put \(H=(\ell+n)/2,\ Z=(\ell-n)/2+im\). The constant part of \(Z\) is \(O(r^2)\); its \(e^{-3iq}\) and \(e^{3iq}\) parts are respectively \(a(g+1)^2/4\) and \(a(g-1)^2/4\). In the smooth frame rotating the polar frame back by \(q\), the anisotropy is \(e^{2iq}Z\). These terms have orders \(r,r^5\) and angular factors \(e^{-iq},e^{5iq}\), each times an analytic function of \(s^2\). The angular part of \(H\) is \(O(r^3)\cos 3q\) with the same radial parity. Polar components therefore extend analytically. At the pole \(S=I\). The fundamental theorem of surfaces on the simply connected disk gives a single Euclidean immersion, fixed by its initial position and oriented frame. Threefold rotation and reflection follow by uniqueness of this development.

The even-harmonic variable-curvature cap formula in the sister result [*An exact even single-harmonic polar cap with variable Gaussian curvature and both normal balls*](../../visible-flex-new-mechanism/results/an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md) already supplies the ansatz. That result uses even harmonics and its positive-curvature parameter range. The conclusion here uses the odd third harmonic, \(C=-19/50\), and develops this particular solution past \(K=0\) to its marked negative-curvature boundary.

## 2. Polar starting enclosure and continuous radial integration

Let \(s_0=2^{-16}\). On the initial bootstrap region \(0.99<r/s<1.01,\ 0.049<b<0.051\), one has \(0.99999<K\le1,\ g\le1\) for \(0<s\le s_0\). Initially this region follows from the analytic germ. Integration of \(p'=-rK\) yields \(0.49s^2<1-p<0.51s^2\), then \(s-s^3/5\le r\le s\). Using \(3g-p(g^2+2)=(1-p)(g^2+2)-(g-1)(g-2)\), \(|g-1|\le0.20r^2\), and \(r>.99s\) gives \(|b'|<0.10s\) and hence \(|b-b_*|<0.1s^2\). These bounds improve the bootstrap and extend it to \(s_0\). Along the two mirror meridians the tangent angle \(\theta\) satisfies \(\theta'=g^3\pm g^2a,\ \theta(0)=0\). The displayed bounds give \(|\theta'-1|\le0.60s^2+0.051s\), hence \(|\theta-s|<0.03s^2\). The components \(u=\cos\theta,\ v=\sin\theta\) satisfy \(|u-1+s^2/2|<0.1s^3,\ |v-s|<0.1s^2\). Integration gives \(|x-s+s^3/6|<0.1s^4,\ |z-s^2/2|<0.1s^3\), in the radial plane of each meridian. This gives every entry of the interval initial vector.

The exact fixed-point interval kernel uses outward rounding on the lattice \(2^{-112}\mathbb Z\). At every step it verifies Picard inclusion for all states before enclosing the highest Taylor coefficient over the whole step. The lower coefficients are evaluated in the initial-state enclosure. It simultaneously integrates \(r,p,b\) and both sets of \((u,v,x,z)\) by \(u'=-\ell v,\ v'=\ell u,\ x'=u,\ z'=v\). The final increment ends at the exact rational \(74/25\). The 842 intervals cover the entire radial domain and have \(r>0\) after the pole. For any fixed \(s\), \(\det S=K(s)\) and \(\operatorname{tr}S\) is affine in \(\cos3q\); the spectral radius of a real symmetric two-by-two matrix with fixed determinant is nondecreasing in the absolute trace. Its maximum in \(q\) is attained on the mirror meridians, where \(m=0\). Thus the global bound follows from the interval maxima of \(g+a,\ g^2(g+a)\) and the polar bootstrap. The independent root replay gives \(C_{\max}<2.504798\) (binary64 display 2.5047972087794546). The signed radial endpoint intervals give \(r\in(1.42091,1.42093),\ p\in(.52401,.52404),\ b\in(1.232,1.234)\), in particular \(a>g\) and \(K(S)<0\). As \(K(0)=1\), the disk passes through a zero of \(K\).

## 3. Marked boundary and exact material family

Normalize the pole to \(0\) with its normal vertical. The three \(q=2j\pi/3\) boundary points are an equilateral triangle of circumradius \(x_0\) and height \(z_0\), centered on the vertical axis. The shifted points \(q=(2j+1)\pi/3\) form a second such triangle of circumradius \(x_1\) and height \(z_1\). Both \(x_i\) are positive by the endpoint enclosure. For any rigid motion, centering the two triples and using the reverse triangle inequality for the Euclidean product norm gives an RMS mismatch at least \(|x_1-x_0|\); translations can only increase the squared mismatch beyond the centered value. This holds for improper rigid motions as well. Rotation about the axis by \(\pi/3\) and vertical translation \(z_1-z_0\) attain that bound on all three labels. The directed replay encloses
\[
 0.81331064065 < x_1-x_0 < 0.81331064284 .
\]
On this very same disk, \(F_h(s,q)=F(s,q+h)\) for \(0\le h\le\pi/3\) is a strongly \(C^2\)-continuous exact fixed-metric path. In a compatible closed extension the three material labels continue to give the same lower bound, so \(D_0\le4.06655\) would suffice for the material inequality alone. The current phase path has fixed image. An entire southern extension, a mechanism giving positive image distance, and the closed-body normal tube are additional conditions.

## 4. Replay

In the topic's computations directory containing the threefold files and the public FFT module r389_receiver_core, run:

    node threefold_interval_v2.js 8 7
    node threefold_receiver_north.js '{"Q":128,"steps":300}'

The first command rigorously encloses the complete radial flow, the material gap, and the full angular curvature supremum. Initial radial source object `626c84908c2358f869ba6057529580220df5c8b0`; the published strengthened source `threefold_interval_v2.js` preserves this calculation and supplies the additional bounds used in §5. The second independently develops the world on actual rays and differentiates the Cartesian positions in angle. Its reported sampled Gram error was \(4.75\times10^{-10}\) or less and its sampled absolute curvature was 2.50404010 or less. Source object 22aab7013e8113dbfd5f1c33be3c71ac18336a67. Floating point diagnostics in the latter command do not enter the radial proof.

## 5. The actual Cartesian disk embeds and has strict support

For the same immersion use world origin at the north pole, inward normal \(\nu\) there equal to \(+e_z\), and put \(o=(0,0,8/5)\). In the entire disk,
\[
 |F-o|<1.751,\qquad (F-o)\cdot(-\nu)>.676 .
\]
Every latitude except the pole projects monotonically once around the horizontal axis. These assertions establish embedding of the full disk including its rim.

The angular development from the zero mirror meridian is
\[
 F_q=rT,\quad U_q=pT+rm\nu,\quad
 T_q=-pU+rn\nu,\quad \nu_q=-rmU-rnT.
\]
The expanded radial kernel verifies \(r\le1.5,\ |p|\le1.1,\ 0<a\le1.8\) on every nonpolar integration box. On each of 148 radial stations beginning before \(s=.125\), develop on the interval \([0,1309/1250]\), which contains \([0,\pi/3]\). The other sectors follow by the actual symmetries. The values of \(\sin3q,\cos3q\) are enclosed by Taylor expansion through degree 40, with remainder at most \(|3q|^{41}/41!\). All arithmetic, including integration remainder bounds, uses the same outward rational fixed-point operations as the radial kernel.

Here are explicit bounds for the angular fourth-degree integration. The skew frame coefficient \(A\) has \(\|A\|\le |p|+r(g+a)<7\), and \(\|\partial_q^j A\|\le3\cdot3^j\) for \(1\le j\le4\). The latter uses that the sine/cosine pair for \(m,n\) has coefficient norm at most \(a\). Put \(b_0=1\) and \(b_{j+1}=\sum_{k=0}^j {j\choose k} b_k A_{j-k}\), with \(A_0=7,\ A_j=3\cdot3^j\). This bounds angular derivatives of the orthogonal propagator. In particular \(b_5<250000\) and \(1.5b_4<25000\). The initial center of each local step differs from an orthogonal frame in Frobenius norm by less than .01, checked inductively. Its Frobenius norm is therefore less than 3. The local remainders of the frame and position in Euclidean product norms are bounded respectively by \(3\cdot250000 h^5/120\) and \(3\cdot25000 h^5/120\).

For each step, enclose the polynomial terms beginning at the dyadic midpoint of the preceding enclosures. Store its rounding radii and both inherited norm errors. Skew transport preserves Frobenius distance. A preceding frame error \(e_D\) thus adds only \(rh e_D\) to the position error, and adds \(e_D\) to the next frame error. The code multiplies a maximum entry radius by 3 for the nine frame entries, and by 2 for the three position entries. This accounts for the full initial-condition error without multiplying it by an exponential over the angle.

Let \(L=.021+1.5h\). Successive radial stations differ by at most .0201, and the last is the exact endpoint; before the initial station the polar estimates below apply. Every point in a station cell is within intrinsic path length \(L\) of its inspected corner. Along this path \(|\Delta F|\le L,\ |\Delta\nu|\le2.51L\), and \(|\Delta T|\le2.51(.021)+(1.1+1.5\cdot2.51)h\). The latter follows from \(T_s=m\nu\) and the displayed angular equation. The support derivative along a path has only its normal-derivative term since tangent velocity is perpendicular to \(\nu\). These inequalities, including the node errors above, bound the Euclidean radius, the support, and \(w=F_xT_y-F_yT_x\) on every closed cell. The exact comparisons implemented in the kernel give radius \(<1.751\), support \(>.676\), and \(w>.035\) on those cells. At \(0<s\le.125\), use \(\|T-e_\theta\|,\|U-e_r\|,\|\nu-e_z\|\le2.51s\) and \(\|F-se_r\|\le2.51s^2/2\). Hence \(w\ge s(1-1.5\cdot2.51 s)>0\), \(|F-o|\le 1.6+s\), and the support is at least \(1.6[1-(2.51s)^2/2]-s>1\).

For every \(s>0\), \(w>0\) gives \(F_{xy}\ne0\) and \(\partial_q\phi=rw/|F_{xy}|^2>0\), where \(\phi\) is the spatial azimuth. These closed curves have winding one by continuous continuation from the regular pole. Thus \(q\mapsto\phi\) is bijective at fixed \(s\). Radial projection \(F\mapsto(F-o)/|F-o|\) has nonzero oriented area Jacobian by the support bound. Its polar angle, measured from \(-e_z\), consequently has nonzero \(s\)-derivative along each fixed \(\phi\). It increases at the regular pole, so increases to the boundary. No two points have the same projection, and the disk embeds.

The strengthened radial source is 61412b996ac202332da67f153e243b6a3178f2f9; it keeps the preceding 842-box calculation and supplies its interval stations to the angular calculation. The angular source is 7aa6d210df5ddc82c52ecbb6c4caaa86db6f889c. The independent angular partitions are reproducible with these commands:

    node threefold_interval_v2.js 8 7
    node threefold_global_star.js 64
    node threefold_global_star.js 80

The 64-cell run returned radius 1.75027697924, support .67688696673, and away-from-pole azimuth determinant .03511738259 as displayed bounds; the 80-cell run gave 1.74513812868, .69403958000, and .04299118724. The conclusions above use the rational threshold comparisons. These are northern-disk estimates on actual Cartesian positions. A proof for a closed surface would still have to supply the other disk and match its whole boundary, then supply the global normal tube and image change.


## 6. The natural normal and a necessary signed turn on a closed continuation

Consider a closed embedded $C^2$ sphere that keeps this particular northern disk as an exact material subdisk. Assume its metric has the same global radial meridian arclength coordinate, the threefold rotation and the two kinds of meridian mirror act by their actual Euclidean rotation and vertical reflections, and the proposed closed sphere has reach at least $D/10$, where $D$ is its own diameter. The following restriction is on this northern input and these symmetries.

Choose the northern pole at the origin and its graph normal $+e_z$. At the long orbit the three points have the same height, horizontal radius $X>1.58$, and meridional vertical velocity $U_z>.927$. The curvature $n=g+a$ on this orbit exceeds $2.50$, so the reach condition gives $D<4$. If the graph normal were outward, each long point would have an interior tangent ball of radius $t$ for every $0<t<D/10$, whose center has horizontal radius $X+tU_z$. Indeed its inward normal would have horizontal component $+U_z$ in the radial mirror plane. The three centers form an equilateral triangle. The bounded solid and its boundary have the same diameter, so
$$D\ge\sqrt3(X+tU_z)+2t.$$
Letting $t\uparrow D/10$ and using $\sqrt3>1.73$ forces $D>4.27$. Thus the graph normal $+e_z$ is the actual inward normal at the northern pole.

The rotation axis meets the surface only at its two material poles, by embeddedness and the threefold action. Both intersections are transverse since the tangent plane is invariant under the rotation and therefore horizontal. The open segment immediately above the northern pole is inside the solid. The southern pole is consequently above it. Each material mirror meridian from north to south stays on its initial positive radial half-plane: a crossing of the axis would give three different material labels the same image. Write its unit tangent as $(\cos\theta,\sin\theta)$ in (horizontal radius, height), starting at $\theta=0$. Its terminal tangent is horizontally inward. Closing this simple plane arc by the straight axis segment from south to north makes a positively oriented Jordan curve, with a positive exterior right angle at both ends. Its continuous meridian turning is therefore exactly $\pi$. Since the material mirror meridian is a unit-speed geodesic, $\theta'=\ell$ in the continuation of the northern convention.

Let $x<.771$ be the short-axis outlet radius, with horizontal tangent $U_{r,0}<-.846$ and vertical tangent positive. Its heading from the pole lies in $(\pi/2,\pi)$: on the original northern disk $\ell_0=g^3+g^2a>0$, and the total turn is at most $2.96(2.505)<5\pi/2$. If $\ell_0\ge0$ throughout the remaining meridian, this heading increases to $\pi$ and the inward horizontal speed stays above $.846$. The common remaining meridian length would satisfy $L<.771/.846<.912$. The long meridian has to travel horizontally from $X>1.58$ to the axis, so $L>1.58$. It follows that the true short axis must acquire negative meridional curvature. On the long northern axis $\ell_1=g^3-g^2a\le1$, since $C=-.38$, $a\ge0$ and $g\le1$. Its outlet heading is at most $2.96<\pi$. The continuation of that axis must acquire positive meridional curvature.

The short-axis requirement also has a finite size. Put $T=\int_{\rm outlet}^{\rm pole}(-\ell_0)_+\,ds$ and $\delta=\pi-\theta_0$ at the outlet. Then $\delta<.57$, since $\cos\delta>.846$ and $\cos(.57)<.846$. The initial and final headings imply $\theta(s)\ge\theta_0-T$ and $\theta(s)\le\pi+T$ everywhere. If $T\le.48$, then $-\cos\theta(s)\ge\cos(1.05)>.49$, forcing $x>.49(1.58)>.771$. The two cosine inequalities follow by the alternating Taylor bounds through degrees four and six. Thus every closure in the stated class must provide $T>.48$ radians on the short axis, including a closure with several signs of $K$. This argument uses only the common arclength and the already determined terminal heading.

On the two mirror axes the mixed second-form component vanishes. In any connected strictly negative collar adjoining the outlet, $\ell n=K<0$ therefore keeps the outgoing signs $\ell_0>0>\ell_1$. If the whole remainder after this collar is one strictly positive southern disk, its second form has one common definite sign throughout. The positive branch prevents the required negative turn on the short axis and the negative branch prevents the required positive turn on the long axis. A shared parabolic boundary circle gives no additional turn by continuity. This excludes both signs and every radial metric in this particular one-negative-collar/one-positive-disk construction. A receiver that actually introduces the required signed turns through additional layers or a finite flat region remains open. [Related two-meridian comparison on a different reset outlet](../../visible-flex-new-mechanism/results/R938-the-two-true-mirror-meridians-force-a-finite-negative-turn-after-the-reset.md).


## Source closure and limits

The complete independent sources are [threefold_receiver_north.js](../computations/reverse_6b811939/threefold_receiver_north.js), [threefold_interval_v2.js](../computations/reverse_6b811939/threefold_interval_v2.js) and [threefold_global_star.js](../computations/reverse_6b811939/threefold_global_star.js). The first source uses only the existing [r389_receiver_core.js](../computations/reverse_6b811939/r389_receiver_core.js) FFT module; the interval sources use only Node's built-in integer arithmetic. All exact inputs are the three literals $C=-19/50$, $b_*=1/20$, $S=74/25$. The material and radial interval kernel was independently replayed by the root session with exit 0, 842 intervals and the displayed strict thresholds. The complete angular world kernel was also independently replayed with 64 intervals per fundamental sector and exit 0. No generated mesh or array is needed for these proofs.

The optional `mesh` input to the floating reader generates an open northern disk at any chosen material phase, on the same labelled triangulation. It does not supply a closed task mesh. The `tau` field in the world-kernel diagnostic denotes a selected reference scale for the north support and containing-ball inequalities; it is not a reach certificate for a completed body. The south closure, the full normal tube, positive image change and a complete fixed-metric refinement remain open.
