# Every contracted support inequality holds on the shortened nonrotational Smyth disk

Use the true analytic Smyth disk defined by the dyadic $W,c$ in the [registered polar archive](R938-the-registered-positive-polar-disk-is-embedded-and-transverse-to-the-thickness-flow-through-a-half-unit-of-meridian.md), with physical scale $P=0.37$. At any cut of true polar arclength $0<a_*\le0.34$, the outward Gauss map is one-to-one on the closed disk and its image is geodesically convex on the unit sphere. For all points $i,j$ of this disk and every $0\le r<1/3.068$,
$$
 N_i\cdot\big[(X_i-rN_i)-(X_j-rN_j)\big]
 \ \ge\ (1/3.068-r)(1-N_i\cdot N_j).
 \tag{1}
$$
The right side is positive for distinct labels. All radii and curvature constants scale by a uniform spatial homothety in the usual way. In particular, a positive scaling factor $s$ replaces the admissible physical cut by $0.34s$ and the strict support radius by $s/3.068$. This result concerns a genuine truncated hard receiver. The [old wide supporting-plane failure](../notes/2026-12-04-47323866522-the-upper-hard-wide-support-plane-cuts-through-the-registered-lower-rim.md) concerned the different, larger registered rim.

## The entire normal image

Set $E=X_a,\ e=X_u/p$ oriented so $E\times e=N$. Put $h=c/P$, $d=e^{-w}$, $y=\cos 2u$. In the outward radial frame the meridian, mixed and angular entries of $dN$ are
$$
 n=h(1-dy),\qquad m=hd\sin2u,\qquad \ell=h(1+dy).
$$
In particular the two eigenvalues are $h(1\pm d)$. The sign of the mixed entry uses the outgoing $E$. Its sign reverses when the radial tangent is taken towards the pole. The angular frame equations give $E_u=p_a e-pmN$, $e_u=-p_a E-p\ell N$, and $N_u=p(mE+\ell e)$. Consequently
$$
 \frac{\det(N,N_u,N_{uu})}{p^2h^2}
   =p_a(1+2dy+d^2)-2d(d+y).
$$
The earlier pole estimates give $q\le2(1.586)a\le1.079$, $0<w\le W<.1942$, $w\ge .1941-.1955q^2/4>.137$ and $1\ge p_a\ge1-.1955q^2/4>.943$. Thus $d<.873$ and $2d/(1+d)<.933$. The displayed expression is minimized over $y$ at $1$ and is at least $(1+d)[p_a(1+d)-2d]>0$. Also $N_z>0$ and the principal curvatures are positive and less than $3.068$.

Project the normal to the plane by the gnomonic coordinates $N_h/N_z$. Its signed angular curvature numerator has the sign of $\det(N,N_u,N_{uu})$, since it differs by the positive factor $N_z^{-3}$. At the pole the differential of the normal in horizontal coordinates is positive definite. The small projected Gauss circles consequently have turning number one, and the turning number persists at every subsequent radius since the curves remain regular. Each projected boundary is a strictly convex simple oval: its tangent turns strictly monotonically exactly once. Inside each one the projected Gauss map is a local diffeomorphism by positive intrinsic curvature, including the regular material pole. The degree of the outer oval is one in its interior and zero outside. Positivity of the Jacobian therefore gives precisely one inverse in the interior and none outside. This proves the assertion on the Gauss image. Minor great-circle segments map to straight planar segments in this chart.

In Gauss coordinates the support $f(N)=N\cdot X(N)$ has radius tensor $\nabla^2 f+f I=(dN)^{-1}\succeq I/3.068$. Join $N_j$ to $N_i$ by their minor unit-speed great-circle arc of length $\gamma<\pi$ inside the image. Along this arc the scalar $w_0(n)=f(n)-n\cdot X_j$ starts with value and derivative zero and obeys $w_0''+w_0\ge1/3.068$. Integrating against $\sin(\gamma-t)\ge0$ yields $w_0(N_i)\ge(1-\cos\gamma)/3.068$. This is (1). It uses angular convexity of the **Gauss image**, a further property beyond convexity of the disk's horizontal position image.

## A cross-support test for all points of the true receiver at once

Write $r$ for an admissible rolling radius, $B=3.068/s$ for the scaled curvature bound, and $a$ for the scaled physical cut. Put the pole at $H e_z$, and let $C_P=(H-r)e_z$. The contracted disk $C=X-rN$ has radial derivative $(I-r\,dN)E$ of norm at most one, so $|C-C_P|\le a$. Also $N_z\ge \cos(Ba)>0$, $|N_h|\le\sin(Ba)$ and $C_z\le H-r$ by (1) applied with the pole as source. The bound $X_{aa}\cdot e_z\ge-B$ and $X_a(0)\cdot e_z=0$ imply $C_z\ge H-r-Ba^2/2$.

For any left material point with $C_L=X_L-rN_L$, $N_{L,z}\le0$ and $C_{L,z}<H-r$, both orders therefore satisfy
$$
\begin{aligned}
 N_L\cdot(C_L-C)&\ge N_L\cdot(C_L-C_P)
   -\min\{a,\ |N_{L,h}|a+|N_{L,z}|Ba^2/2\},\\
 N\cdot(C-C_L)&\ge \cos(Ba)(H-r-C_{L,z})
                    -\sin(Ba)|C_{L,h}|.
\end{aligned}
\tag{2}
$$
The second line uses $N\cdot(C-C_P)\ge0$ from (1). These tests depend on the complete angular data of the retained left source. They hold for every yaw of the upper Smyth disk about its pole axis and every interior polar radius. The contracted upper center lies inside the ball of radius $\sqrt{(H-r)^2+a^2}$ about the origin whenever $H-r-Ba^2/2\ge0$. Strict bounds at a selected cut persist on slightly enlarged collars. Joining to the specific pointwise lower rim, controlling the rest of the retained shoulder, and choosing a common rotational metric are separate conditions on a completed carrier.