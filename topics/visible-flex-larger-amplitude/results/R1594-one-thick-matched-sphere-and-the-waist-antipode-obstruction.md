# A thick sphere with two simultaneous regular modes, and a full-amplitude obstruction at its waist

**Proved.** There is a unique simultaneous mode-two and mode-three waist zero in the finite parameter box specified below. The corresponding closed rotational sphere has reach at least $1.36$ and true diameter $D_0<12.10$. On this same reference metric, an arbitrary exact isometric embedding satisfying the material horizontal mirror, an axial material half-turn, and reach at least $.1D_0$ cannot achieve the twenty-percent material threshold by changing the distance of any one antipodal pair of waist points. The estimate holds at finite amplitude, independently of how the embedding is represented. Other material witnesses and isometries that release the spatial symmetries remain open.

## The physical sphere

Use the finite-width meridian defined in [R1588](R1588-two-slope-drops-match-physical-modes-two-and-three-on-a-mirrored-sphere.md). Fix $\gamma=.6$, the two common radial drop halfwidths $d=.25$, terminal turn length $b=.72R$, first slope ratio $\lambda_1=2.0134$ and second radius $R=3.2061$. Declare these decimal parameters as exact rationals. Write $\lambda$ for the second slope ratio and $t$ for the length parameter, with the turn starting at $r_T=R(1+t)+d$. The exact turn radius is an integral of its unit horizontal tangent. The two-dimensional center and halfwidth used below are
$$
 x_0=(1.7932809356078756,\ .2835615931524743),\qquad d_x=10^{-8}.
$$
At the top of the turn the mirror is horizontal and the meridian tangent vertical. Let $H_j(\lambda,t)$ be the vertical component of the regular infinitesimal bending field of mode $j$ there, in the normalization $f_j=r^j$ on the parabolic pole. On that pole the horizontal amplitude is $a_j=-\gamma r j f_j/(j+1)$. On subsequent pieces let $p=r_s,c=z_s$, with $s$ meridian arclength. The physical transfer equations are
$$
 (a_j)_s=-\frac{(j^2-1)p a_j+j^2 c f_j}{r},\qquad
 (f_j)_s=-\frac{p}{c}(a_j)_s .
$$
At $p=0$ the condition $H_j=0$ gives a regular nonrigid mode on the doubled surface. In particular, $a_{j,s}=0$ and $f_{j,s}=0$ at the seam. The ODE has a reflected continuation: $a_j$ is even there and $f_j$ odd. No limiting cone, concentrated bend or infinitesimal width occurs in this root.

## Validated contraction on the finite-width family

The [interval calculation](../scripts/r1511-explicit-outer/finite_thick_two_mode_root.py) uses physical meridian pieces, both parameter derivatives and outward real balls at 192 bits. The numerical center is only a point at which to evaluate the residual. On a straight cone the physical transfer is exact: $f'_j=((j^2-1)a_j/w+j^2 f_j)/r$ at its entrance, $f_j$ is affine and $a_j=w(r f'_j-j^2 f_j)/(j^2-1)$. On the two drops and final turn, split at both polynomial knots of the angular-speed ramp. Integrate $r_v=b\cos\theta$ on the turn and propagate both derivatives of this same integral.

For each mode lift $y'=My$ to its $6$-component system for $(y,\partial_\lambda y,\partial_t y)$, with diagonal blocks $M$ and the two corresponding derivative blocks in the first column. At a point or an entire step interval, calculate the Taylor coefficients $M_i$. Put $T_0=I$ and $T_{k+1}=\sum_{i=0}^k M_iT_{k-i}/(k+1)$. At any real point inside the step, the fundamental matrix satisfies $U^{(k)}/k!=T_kU$. Thus its local Taylor approximation, through degree $k-1$ at the left, has matrix-norm remainder bounded by
$$
 (\Delta v)^k\sup\|T_k\|_\infty
          \exp(\Delta v\sup\|M\|_\infty)
$$
where here $M$ denotes the lifted system. All suprema come from intervals covering the whole step. To obtain those intervals for the turn radius and its two derivatives, enlarge their left-end values by $\Delta v$ times the respective absolute bounds on their speeds. Taylor integration with the last coefficient enclosed throughout the interval then advances those three values. Multiplication of step transfer matrices in a balanced tree retains their physical order. Each ramp end is split into 18 steps and its central piece into 72, with $k=18$. A wider independent run used $k=14$, 12 and 48 steps respectively.

Let $H=(H_2,H_3)$. Precondition by $P$, the inverse of the midpoint matrix of the enclosed Jacobian at $x_0$. On the entire fine box the calculation gives
$$
 38.2246<\det DH<38.2254,\qquad
 \|I-PDH\|_\infty<5.951\,10^{-6},\qquad
 \|P H(x_0)\|_\infty<1.681\,10^{-10}.
$$
The radius of the image of the box under $x\mapsto x-PH(x)$ is less than $1.682\,10^{-10}$ about $x_0$. The map is a contraction of the closed box into its interior. Its unique fixed point is a true simultaneous zero, with $a_2$ bounded away from zero near $-.189385$ and $a_3$ bounded away from zero near $.0463$. The coarser $10^{-6}$ box also contracts into itself. The two enclosures belong to [the original computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48548021563).

This root lies in the region of R1588 with actual maximum absolute curvature $<.70$ and ordinary support $>1.38$, so its entire closed reference has reach $\ge1.36$. The literal polynomial ramp has finite regularity sufficient for this statement and the mirror modes. Smooth examples follow by approximating the fixed meridian transitions in $C^2$ with the matched end behavior and consistently across the two parameters. The resulting two shooting functions are $C^1$-close on a neighborhood of the transverse zero. The simultaneous zero persists nearby, with the strict tube and diameter margins. The quantitative estimates below are given for the literal finite word.

## The mark cannot be obtained by a mirrored change of the waist diameter

Write $r_W$ for the true equatorial radius and $S$ for the proper pole-to-equator length. The certified root box gives $4.364<r_T<4.367$, $2.308<b<2.309$ and $.16<\theta_0=\arctan(.6/(\lambda_1\lambda))<.169$. In the turn the angle is $\theta=\theta_0+(\pi/2-\theta_0)h(v)$ with the ramp of R1588. On $[.09,.91]$ the integral of $\cos\theta$ equals $.91(\sin\theta(.91)-\sin\theta(.09))/(\pi/2-\theta_0)$. Here $.229<\theta(.09)<.240$ and $\theta(.91)>1.50$. Including the two endpieces yields $.576<\int_0^1\cos\theta\,dv<.600$, whence
$$
                 5.693<r_W<5.754 .
$$
The six meridian lengths are bounded above by $.776,.625,1.783,.523,.924,2.309$ in order. For the first integrate $1+(.6r)^2/2$ up to $.75$. For the first drop use $w\le .75$, for the first cone and second drop $w\le .30$, and for the final cone $w<.169$. Thus $S<6.941$.

The initial diameter lies between $2r_W$ and $12.10$. Indeed on the graph $r\le1.25$ the height magnitude is $<4.2$; beyond that radius it is bounded above by $.30(4.41-r)+2.312$. The squared radius bound $r^2+[.30(4.41-r)+2.312]^2$ is convex, so the two endpoints suffice. On the first half of the turn $r<4.367+2.309/2$, $|z|<2.309$. On the other half $r<5.754$, $|z|<2.309/2$. Each whole-body radial norm is less than $6.05$.

Consider now *any* $C^2$ embedded isometric realization of this metric with reach $\ge .1D_0$, in which the material meridian reflection is a horizontal spatial reflection and the angular shift by $\pi$ is a spatial half-turn about a vertical line. Its poles lie on that line. The equator is a planar closed geodesic, the terminal meridian tangent is vertical, and every material meridian is a unit-speed geodesic of length $S$ up to the equator. Put $\tau_0=1.138<.1D_0$. The curvature of any such geodesic in space is at most $1/\tau_0$. At distance $u$ from the equator its horizontal tangent projection has length at most $\sin(u/\tau_0)$ for $0\le u\le\pi\tau_0/2$ by the spherical tangent-distance inequality. This terminal arc has horizontal displacement at most $\tau_0$. Hence the entire waist lies in a disk about the symmetry axis of radius at most $S-(\pi/2-1)\tau_0<6.295$.

The meridian turn adjacent to the waist has strictly positive Gauss curvature up to, but excluding, the equator. On this connected open collar the actual second form is definite with one consistent sign. Its continuous equatorial limit is semidefinite with that sign. Since the waist is planar and geodesic, its signed plane curvature therefore has one sign. A simple closed regular plane curve with signed curvature of one sign bounds a convex body: its tangent has monotone angle and degree one up to orientation, hence all tangent lines support on their respective side. Its perimeter is intrinsically $2\pi r_W$.

For an arbitrary material antipodal pair the two waist positions are $\pm x$ about the axis. If its half-chord shrinks by at least $.2D_0$, then $|x|\le .6r_W<3.453$. A supporting line at $x$ has distance at most $|x|$ from the center; the half-turn provides its opposite supporting line. The entire convex waist would lie in the intersection of the radius-$6.295$ disk and a strip of halfwidth $3.453$. Monotonicity of perimeter for planar convex bodies gives
$$
 2\pi r_W\le4\left[6.295\arcsin(3.453/6.295)
               +\sqrt{6.295^2-3.453^2}\right]
       <4(6.295\cdot .581+5.265)<35.70 .
$$
The required perimeter exceeds $2\pi(5.693)>35.77$. Increasing the half-chord by $.2D_0$ also fails, since every half-chord is at most $6.295$, less than $r_W+.2D_0$. These are statements about this material mark class in arbitrary embeddings with the stated symmetries, rather than a bound on the registration error of the entire surface.

The [two whole-sphere Cartesian fits](../scripts/r1511-explicit-outer/hard_chord_full_movie.py) fixed the final half-chord decrease to $2.43$ and left all intervening material ordinates free. With 108 and 300 variables and 20 and 24 steps, the respective independent time-and-space audits gave operator Gram defects $.31220$ and $.23314$ and maximum curvatures $2.1924$ and $2.1832$. Both attained the imposed half-chord, worth more than $.2008D_0$. The geometric obstruction explains why refining the same symmetric target cannot give an exact movie satisfying the reach condition. The full-mode, non-mirrored problem on this same fixed metric is separate. [Computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48550668163)
