# R1618. The complete cosine polar-cap movie has reach greater than .4081

**Status: proved.** On the original fixed R1600 disk $x\ge4$, every member of the R1604 true cap movie with boundary height $H_b-\alpha b_R\cos2q$, $0\le\alpha\le .332$, has principal curvatures below $2.450063$ and reach greater than $.4081$. This pays the individual cap's full-time $.1D_0$ requirement since the initial whole sphere satisfies $D_0<3.28$. It applies to both mirrored polar copies under their actual rigid placements. The horizontal member retains the sharper [R1614 bound](R1614-the-true-horizontal-dihedral-polar-disk-has-reach-greater-than-05509.md). The full two-parameter disk $a^2+b_1^2\le .332^2$ also has reach greater than $.3488$ at every point of its parameter space, including the constant-amplitude path to the nonplanar diagonal terminal. Both offset disks at distances $\pm.329$ admit whole-cap support tests using only their true rim. This gives quantitative exclusions against an exterior annulus whenever it clears the supports below. The complete isometric annulus and all of its global contacts remain open.

## A boundary comparison which keeps the original nonconstant heights

Reflect the physical vertical coordinate if necessary to write the true graph as $F=(Y,w)$ with positive second form $h$ and unit normal $n_z=Z>0$. Use $s$ for material arclength on the rim and $\nu$ for its **outward** material unit conormal. Write
$$
 d=w_s,\qquad N=w_\nu,\qquad A=1-d^2,\qquad Z=\sqrt{A-N^2}.
$$
For clarity let $\mathcal L$ be the R1614 positive linearized operator. Put $u=w_q$, $a_*=.12$, $b_*=.22$, $D_*=a_*/2+b_*\sqrt{.438086\cdot .44}$. The proved cap-wide forcing estimates apply to every true height in this cosine family. With $B=b_*(H-H_b)+D_*(w-H_b)$, they give $\mathcal L(\pm u+B)\ge0$ throughout, since $\mathcal L w=2K$.

Both actual horizontal coordinate functions satisfy $\mathcal LY_i=0$. Indeed $\nabla^2Y_i=n_i h$, $\nabla^2 w=Zh$ and $\langle dw,dY_i\rangle=-Zn_i$, while $\operatorname{cof}_g(\nabla^2 w):h=2KZ$. Therefore any spatial horizontal affine function is a comparison solution even before the development $Y$ has been computed. On the edge, the two known traces of $\pm u+B$ are
$$
 f_\pm(q)=\pm w_q(q)+D_*(w(q)-H_b).
$$
They are pure second harmonics. At each fixed boundary mark $q_0$ choose an affine function of $Y$ touching $f_\pm$ there and lying above it on the entire projected rim. Comparison then puts $\pm u+B$ below the same affine function throughout the disk. On taking the outgoing derivative,
$$
 \pm u_\nu\ge a_\pm\cdot Y_\nu-b_* H_\nu-D_*N,
$$
where $a_\pm$ are the supporting affine gradients. This treats the nonconstant boundary values at their full amplitude.

## Explicit affine supports on the true projected rim

Let $t=(\cos\theta,\sin\theta)$, $l=(-\sin\theta,\cos\theta)$, and $\ell=|Y_q|>0$. The projected boundary tangent turns positively once, and the material half-turn acts as a spatial horizontal half-turn around the normalized pole. Hence $Y'(q+\pi)=-Y'(q)$. For a given phase put
$$
 E=\frac{\pi}{2\inf\ell}\sup_q
       \sqrt{\ell_q^2+\ell^2(\theta_q-1)^2}.
$$
For any mark $q_0$ and $|\delta|\le\pi$, in the frame $(t(q_0),l(q_0))$,
$$
 \left|\frac{Y(q_0+\delta)-Y(q_0)}{\ell(q_0)}
       -(\sin\delta,1-\cos\delta)\right|
 \le E(1-\cos\delta).
$$
To prove this, write the tangent in complex form and remove $e^{i\delta}$. The resulting normalized factor equals one at both endpoints of either interval of length $\pi$ starting at the mark, and its derivative has modulus at most $2E/\pi$. Its difference from one is bounded by $(2E/\pi)\min(t,\pi-t)$ for $t=|\delta|$. Integrate and use $\min(t,\pi-t)\le(\pi/2)\sin t$ on $[0,\pi]$. The bound holds with both signs of $\delta$ and is second order at the contact mark.

For either specified $f=f_\pm$ let $M=\alpha |b_R|\sqrt{4+D_*^2}$ be its amplitude. Conditional only on $E<1$, an upper affine support at $q_0$ has gradient
$$
 a=\frac{f_q(q_0)}{\ell(q_0)}t(q_0)+L l(q_0),\qquad
 L=\frac{2(M-f(q_0))+E|f_q(q_0)|}{\ell(q_0)(1-E)} .
$$
Indeed $f(q_0+\delta)=f(q_0)\cos2\delta+\tfrac12 f_q(q_0)\sin2\delta$. After subtraction of $f(q_0)+f_q(q_0)\sin\delta$, the result divided by $1-\cos\delta$ is $-2f(q_0)(1+\cos\delta)-f_q(q_0)\sin\delta\le2(M-f(q_0))$. The tangent-coordinate error costs at most $E|f_q(q_0)|(1-\cos\delta)$. The inward-normal coordinate of the projected chord is at least $\ell(q_0)(1-E)(1-\cos\delta)$. These three inequalities prove the global support, including the coincident limit. One can increase $L$ when taking directed interval upper bounds.

The outward conormal in the horizontal plane is
$$
 Y_\nu=(-dNt-Zl)/\sqrt A .
$$
Let $m_\pm=a_\pm\cdot Y_\nu-b_*H_\nu-D_*N$. The true angular derivative then satisfies $m_+\le u_\nu\le-m_-$. To translate to the actual mixed principal-frame entry, put $c=g_{qq}$, $\mu=\sqrt{c/\det g}$ and $B_g=g_{xq}/c$. The material conormal is $\mu(-\partial_x+B_g\partial_q)$, so
$$
 N_q=u_\nu+(\log\mu)_qN+\mu(B_g)_q w_q,\qquad
 h_{s\nu}=(N_q/\sqrt c-\kappa_gd)/Z,\qquad
 h_{ss}=(w_{ss}+\kappa_gN)/Z .
$$
Here $\kappa_g$ is the positive inward geodesic curvature. The determinant then gives $T=h_{ss}+(K+h_{s\nu}^2)/h_{ss}$.

## Whole-time numerical inequalities for the boundary expressions

All the preceding inequalities apply to the exact cap. To bound their explicit coefficients, use the certified retained R1610 normal words on their seven original intervals, with **outward** center and radius
$$
 N_c=H_\nu+\alpha D_\nu
     -2(e^2-\alpha^2)r(-r')\mu\sum_{j,i}v_{ji}(\alpha)\cos(jq),
 \qquad |N-N_c|\le .022(e^2-\alpha^2)|H_\nu| .
$$
The minus sign comes from the inward conormal of R1606/R1610 and is checked independently by the closed positive-turning integral at every time cell. In the true reconstructed frame,
$$
 \ell=\sqrt{c-w_q^2},\qquad
 \ell_q=(c_q-2w_qw_{qq})/(2\ell),\qquad
 \theta_q=\sqrt c\,(\kappa_g+Nw_{ss}/A)/Z .
$$
All entries except $N$ are given by $g$ and the boundary height. The outward conormal enclosure therefore bounds the complete tangent defect and both affine support comparisons.

| Full amplitude interval | Upper $E$ | Upper boundary $T$ |
|---|---:|---:|
| $[0,.08]$ | .040965 | 1.900861 |
| $[.08,.16]$ | .057880 | 2.033227 |
| $[.16,.24]$ | .072815 | 2.205821 |
| $[.24,.28]$ | .078935 | 2.303880 |
| $[.28,.32]$ | .085263 | 2.418797 |
| $[.32,.331]$ | .086500 | 2.448285 |
| $[.331,.332]$ | .086635 | 2.450063 |

The native directed run uses 24 closed time intervals and 192 closed quarter-boundary segments per row. The two mirror symmetries cover the entire physical boundary. Every box has $h_{ss}>.4927946$; none has a crossed comparison interval. The whole closed-turning integral contains $2\pi$ in all 168 time intervals. The R1614 intrinsic maximum principle moves the trace bound from the boundary to the full cap including the pole. Its geodesic reach criterion applies because the projected domain is convex, the inward material boundary curvature is positive, and $Z\ge\sqrt{.561914}>2/\pi$. This gives $\operatorname{reach}\ge1/2.450063>.4081$ for the entire continuous path. These are true spatial cap shapes for the unchanged full metric.

## Allowing both height modes to rotate

R1610 gives the global bounds $|dw|^2<s_1=.477697$ and, for $r=r(4)$ and independent boundary parameters $(a,b_1)$ of length $\rho\le e$, the outward enclosure
$
 N\in[.96213,1.04387]H_\nu+
 \mu\left[b_R' p_x+2b_R\, (g_{xq}/c)p_y\right],
 \quad p_x=a\cos2q+b_1\sin2q,\quad p_y=a\sin2q-b_1\cos2q .
$
The prime is the actual material $x$ derivative of the latitude height mode at the cut. Here $w-H_b=-b_Rp_x$, $w_q=2b_Rp_y$, $w_{qq}=4b_Rp_x$. The half-turn argument giving the upper affine supports still applies. Separate mirror symmetries of an individual cap are not needed for that argument.

If the angular forcing inequalities hold at squared gradient $s_0$ with constants $\bar a,\bar b$, they hold at $s_1\ge s_0$ with $\bar a(2s_1/s_0-1)$ and $\bar b\sqrt{s_1/s_0}$. For the scalar term compare with the contracted covector of squared norm $s_0$ and with the zero covector: the desired value is $t$ times the first plus $1-t$ times the second, $1\le t\le s_1/s_0$. The tensor term is linear in the covector. Use the resulting constants when constructing $B$ and take $D_*=\bar a_1/2+\bar b_1\sqrt{.44s_1}$.

Eight compact directed parameter sweeps test all relative boundary orientations. In each radius cell $p_x=\rho\cos\beta$, $p_y=\rho\sin\beta$ with a full independent $\beta\in[0,2\pi]$ for every material $q$. Quarter-turn invariance of the metric together with the complete set of boundary phases covers the full material circle. Every radius layer uses 49,152 closed angular and amplitude boxes. With the original $.12,.22$ forcing constants the first seven layers, $0\le\rho\le7e/8$, give $T<2.866703$. The first full calculation of the last layer gave only $T<3.126874$. Its original outcome is retained.

A separate, whole-domain angular computation verifies $\bar a=.045,\bar b=.085$ at $s_0=.438086$: the two polar compact latitude ranges are $[4,5],[5,6]$, Cartesian compact ranges are $[6,7],[7,8],[8,9],[9,10]$, and the remaining Cartesian interval is the complete $x\ge10$ ray. Only the unresolved radial layer $7e/8\le\rho\le e$ needed a second upper-bound calculation. With the improved forcing bounds it has $E<.176734$, $h_{ss}>.4395373$, and $T<2.558472$ on all 49,152 boxes. Thus the full two-parameter disk has $T<2.866703$ throughout every true cap, and $\operatorname{reach}>.3488$ by the R1614 graph criterion with $Z\ge\sqrt{1-.477697}>2/\pi$. On the outer layer alone the stronger estimate is $\operatorname{reach}>.3908$. In particular the true R1610 cap movie rotating the height at constant amplitude $e$ all the way to its nonplanar diagonal mirror has this latter uniform reach, on the same entire disk and full fixed metric.

## Whole-cap supports for an exterior continuation

For $|\sigma|\le .329$ put $F_\sigma=F+\sigma n$. Its tangential differential is $I-\sigma S$ for positive shape operator $S$, hence it is regular with the same oriented normal and positive principal curvatures $\kappa_i/(1-\sigma\kappa_i)$. For every unit direction $k$ with $k_z>-\inf Z$ one has the exact identity
$$
 h_\sigma(k)=\max_{\rm cap} k\cdot F_\sigma
            =\max_q k\cdot(F_{\rm rim}(q)+\sigma n_{\rm rim}(q)).
$$
At an interior stationary point one would have $k=\pm n$. The negative possibility violates the vertical inequality, and $k=+n$ gives a strict local minimum because the offset shape is positive. All quantities on the right are actual rim data. In the present physical convention
$$
 n_{\rm rim}=\big((-dZt+Nl)/\sqrt A,\ Z\big).
$$
In particular $\max_{|\sigma|\le R}h_\sigma(k)=\max_q[k\cdot F_{\rm rim}(q)+R|k\cdot n_{\rm rim}(q)|]$. For a candidate annular point $P$ with normal $n_P$, the strict inequality $k\cdot(P+\sigma n_P)>h_\sigma(k)$ excludes contact of that annular offset point against the **entire** corresponding cap offset. It is enough to use the two signs separately when establishing disjoint embedded endpoint sheets of a closed normal-coordinate cylinder. To test rolling balls directly, $k\cdot P>\max_{|\sigma|\le R}h_\sigma(k)+R$ excludes $P$ from every cap-centered tangent ball. The reciprocal ordered-ball test follows from $k\cdot P-R|k\cdot n_P|>h_0(k)+R$. The separation direction may depend on the annulus point and on the offset.

The support identity applies to the entire two-parameter family. The following numerical bounds use the two material mirror axes of the cosine subfamily and already apply at every cosine amplitude. The pole is vertically below the origin in this convex-height convention, the two material vertical mirror planes are the coordinate planes, and the mean prescribed rim height is zero. Each row encloses the entire indicated physical offset disk:
 
| Offset $\sigma$ | Upper horizontal distance to the pole axis | Upper signed height $w-H_b+\sigma n_z$ |
|---:|---:|---:|
| $-.329$ | 1.182127 | $-.199558$ |
| $0$ | .999129 | .047065 |
| $+.329$ | .842651 | .293737 |

The radius bound uses the exact support identity in every horizontal direction; equivalently no horizontal linear functional has an interior maximum on an offset disk. The upper height uses $k=e_z$. For sharper directional comparisons, the retained source bounds both mirror-axis supports and the diagonal on each time interval, and encloses every azimuth of a quadrant. For example, on $[.331,.332]$ the $+.329$ layer has first-axis support in $[.8309437,.8424922]$, second-axis support in $[.7339842,.7457647]$ and positive diagonal support in $[.7800551,.7982641]$.

The computation encloses $\theta(q)$ by integrals of the displayed true turning rate forward from $\theta(0)=\pi/2$ and backward from $\theta(\pi/2)=\pi$. It intersects the two enclosures. It integrates $Y'_x=\ell\cos\theta$ backward from the second mirror axis and $Y'_y=\ell\sin\theta$ forward from the first. The endpoint offset positions use the true normal interval and the formula above. Signed height and radial maxima on each closed segment are taken before the union over times. Both cap and annulus must first be registered in the same actual spatial frame when applying these tests.

For close material pairs across a smooth join another test is available. If the entire closed candidate has $|\kappa_i|\le1/R$, every pair of intrinsic distance at most $\pi R$ satisfies both rolling inequalities by the midpoint and initial-tangent cone estimates in R1614 (with equality in length obtained by continuity). An explicit material path of length at most $\pi R$ suffices. The global far-pair contact conditions and the two transverse metric rows of a true annulus still have to be checked on the same closed object.

The [reproducible inputs and all original returns](../notes/2026-12-10-r1618-true-polar-affine-supports-and-offsets.md) specify this family's exact physical words, interval budgets and output hashes.
