# R1369. A thick complete plane-mirrored sphere containing two prescribed macroscopic spindle disks

For every $a=27/40+t/4096,\ 0\leq t\leq1$, the explicit sphere below contains two disjoint enlarged copies of the prescribed $R=23/20$ spindle disk. A single interval replay bounds the diameter of every member by 2.484, its absolute principal curvatures by 3.521 and its support about one fixed center from below by .635. The entire signed normal product is injective through radius .28. The two disks carry the quarter material clock on exactly the same round disk metric. Eight tracked labels give $\delta_{\rm mat}>.52515>.2D$, and the open spindle patches give $\delta_{\rm E}>0$. The connecting region has an explicit intrinsic-curvature mismatch for the specified clock. This is a geometric recipient and an inverse-problem input.

[R1243](R1243-an-oblique-spherical-spindle-disk-on-a-thick-nonconvex-closed-comparison.md) proves a thick comparison containing a single protected disk and gives a conditional paired estimate for a reflection double. [R1252](R1252-a-true-small-isometric-branch-on-a-thick-closed-sphere-containing-the-macro-spindle-disk.md) places a small genuine fixed-metric flex alongside a single motionless marked spindle. [R1253](R1253-exact-spindle-core-support-and-a-three-variable-continuous-certificate-for-the-frozen-Run158-world.md) specifies sufficient tests for the distinct improper-quarter-turn Run158 construction. Here both complete prescribed disks coexist in an actual plane-reflection double, with the intervening surface and its full geometric budget specified. The image-change argument below uses exactly the already proved [R1251 invariant and finite-area theorem](R1251-two-spindle-disks-bound-the-number-of-material-parameters-giving-the-same-closed-image.md).

## Closed level surface

Take the fixed constants
$$
c=-.255,\quad d=-.095,\quad L=.16,\quad b=.18,\quad
R_b=R+.001,\quad T=.02,\quad h_2=-7/4 .
$$
All terminating decimals in the definition are exact rationals. Write $\xi=c+|x-c|$, and use the scalar functions
$$
 B(t)=3t^2-2t^3,\quad J_1(t)=t^3(1-t/2),\quad
 J_2(t)=t^4(1/4-t/10).
$$
They satisfy $J_1'=B,\ J_2'=J_1$. When $\xi\ge d$, set $V(x)=\xi^2$. For $c\le\xi\le d$, put $v=(\xi-c)/L,\ w=\max(0,(v-1+b)/b)$ and
$$
 k=\frac{-2d/L+b}{1-b/2},\qquad
 v_0=d^2+L^2[k/2-(2+k)b^2J_2(1)],
 \qquad V=v_0+L^2[-kv^2/2+(2+k)b^2J_2(w)].
$$
Its first and second derivatives with respect to $\xi$ are $L[-kv+(2+k)bJ_1(w)]$ and $-k+(2+k)B(w)$. At $d$ these match $2d,2$. The midpoint is exactly even quadratic on a neighborhood.

Let $e_a(u)=\sqrt{1-a^2\sin^2u}$, $I_a(u)=\int_0^u e_a(v)\,dv$, $z_b=I_a(R_b)$. For $0\le z=I_a(u)\le z_b$ take $Q_a(z)=a^2\cos^2u$. Its first two derivatives are
$$
 Q'=-2a^2\cos u\sin u/e_a,\qquad
 Q''=-2a^2[(\cos^2u-\sin^2u)/e_a^2+
                 a^2\cos^2u\sin^2u/e_a^4].
$$
Write $q,p,g$ for its value and these derivatives at $z_b$. For $z=z_b+h$, $0\le h\le T$, define
$$
 Q=q+ph+gh^2/2+(h_2-g)T^2J_2(h/T).
$$
Thereafter use its quadratic Taylor extension at $z_b+T$ with second derivative $h_2$. Extend evenly in $z$. This defines the whole compact level surface
$$
 \Sigma_a=\{V(x)+y^2-Q_a(z)=0\}.
$$
The defining scalar is jointly $C^2$ in space and $a$. The two-jet joins hold for the entire $a$-interval. The tail is negative and decreasing past $z_b+.17$. Its positive-$z$ cap extension decreases, and on the central band $Q\le a^2$. Thus the audit only needs $\xi\le 27/40+1/4096$. The point $o=(c,0,0)$ is inside, with $v_0-a^2<0$.

The original exact disk is
$$
 S_a(s,q)=(a\cos u\cos(\phi/a),a\cos u\sin(\phi/a),I_a(u)),
 \quad \sin u=\sin s\sin q,\quad
 \phi=\operatorname{atan2}(\sin s\cos q,\cos s).
$$
For $0\le s\le R_b$, $|u|,|\phi|\le R_b$, and the first coordinate exceeds $d$. Indeed a negative cosine gives $x\ge a\cos(R_b/a)>d$, as the verifier checks uniformly. Hence the entire enlarged disk lies on this exact level, with first form $ds^2+\sin^2s\,dq^2$. Its reflection in $x=c$ has the same property and lies strictly on the other side. The azimuth width $2R_b/a<2\pi$, and monotonicity of the axial $I_a$ establishes injectivity of the disk including its polar chart.

## All-pair signed tube

Put $Y=Q-V$, $P=Q'$, $H=Q''$, $m=V'$, $n=V''$, $U=m^2,\ W=4Y,\ Z=P^2,\ A=U+W+Z$. On a nonempty chart box $Y\ge0$, the squared gradient is $A$. The sum and product of the two signed principal curvatures, up to a common choice of normal for the sum, are
$$
 T_1=\frac{n(W+Z)+2(U+Z)-H(U+W)}{A^{3/2}},
 \qquad K=\frac{-2HU-nHW+2nZ}{A^2}.
$$
They follow by restricting the Hessian $\operatorname{diag}(n,2,-H)$ to the unit-gradient perpendicular plane. The support for the outward gradient is $((\xi-c)m+2Y-zP)/\sqrt A$ when derivatives of $V$ are taken in the northern $\xi$ coordinate. Reflection gives this same scalar on the south. The squared centered norm is $(\xi-c)^2+Y+z^2$.

Run the C++ verifier below on IEEE binary64, with contraction and fast math disabled. Every basic operation is rounded outwards with adjacent representable bounds, including correctly rounded square roots. Trigonometric bounds enclose the alternating Taylor sums ending at adjacent orders. For $J=\int_0^u\sin^2v\,dv=u/2-\sin u\cos u/2$, it uses
$$
 u-\frac{a^2 J}{1+\sqrt{1-a^2}}\le I_a(u)\le u-\frac{a^2J}{2}.
$$
The input consists of four normalized northern $\xi$ ranges and three normalized positive-$z$ ranges, one parameterized by $u$. Each of the twelve rectangles has $1024^2$ closed boxes. Each box retains the whole $a$ interval. It discards a box only when $\sup(Q-V)<0$ and intersects the remaining $Y$ enclosure with $Y\ge0$. Neither the poles nor the true $y=0$ edges require a division by $y$. The tail end and fixed spherical enlargement are checked separately.

The local replay included 9,914,663 possible-surface boxes and 2,668,249 empty boxes. Rounded away from the reported enclosures, the resulting bounds are
$$
 2\sup|X-o|<2.483243,\quad
 \max|\kappa_i|<3.520099,\quad
 \inf (X-o)\cdot N>.635127,\quad \inf A>.330469.
$$
The complete shape is centrally symmetric because the midpoint reflection and $(y,z)\mapsto(-y,-z)$ are symmetries; $2\sup|X-o|$ equals its diameter.

Here are the global consequences of these local inequalities. Every radial ray starts inside the compact sublevel, ends outside, and meets the regular boundary transversely outwards because $(X-o)\cdot N>0$. A second crossing would require an inward crossing. The boundary is a single embedded radial sphere. For $|z_0|\le .28$, the signed offset $X+z_0N$ is immersive with both differential factors positive, and its outward support is at least $.635127-.28>0$. Its radial projection is a local diffeomorphism from a compact sphere onto $S^2$ and hence a one-sheeted covering. At each fixed direction $\omega$, the offset radius satisfies $\partial_{z_0}\rho=1/(\omega\cdot N)>0$. All different signed offsets are mutually disjoint. The whole normal product is injective and compact nearest-point projection gives $\operatorname{reach}(\Sigma_a)\ge .28$ uniformly.

## Actual material family and eight-label bound

Use radial direction about $o$ as a fixed material sphere initially. On each reference enlarged disk first advance its round polar $q$ by $(\pi/2)\eta(4t)\chi(s)$, where $\eta(v)$ is $10v^3-15v^4+6v^5$ on $[0,1]$, continued by 0 and 1. The cutoff $\chi=1$ through $R$ and vanishes by $R+.0004$, using the same smooth step. This is a diffeomorphism on each disk including the center, and is the identity off the two disks. To vary the image to the new $a$, take on its radial direction sphere the velocity of the true point $S_a(s,q)$ with fixed $s,q$, or its reflected copy, multiplied by a second cutoff. This cutoff is one through $R+.00055$ and zero beyond $R+.0009$. Extend the velocity by zero. The corresponding compactly supported time-dependent field has a diffeomorphic flow, and on each protected disk its flow is exactly the varying labelled disk map. Radial realization on the actual $\Sigma_a$ completes $F_t$. The transition supports are strictly inside the two enlarged exact charts; the resulting family is continuous into $C^2$. R1251 applies to these two genuine open spindle patches on every embedded member and yields $\delta_{\rm E}>0$ over the nonconstant $a$-interval.

Write $x_0=a\cos(R/a),\ x_1=a\cos R,\ y_0=a\sin(R/a),\ z_1=I_a(R)$. Consider both signs at each cardinal axis of the two disks. Relative to $o$ these eight points are $(\pm(x_0-c),\pm y_0,0)$ and $(\pm(x_1-c),0,\pm z_1)$, with the two signs in each type independent. Their means vanish. Under one quarter clock, the two types exchange. The centered cross-covariance has one positive $xx$ entry and a signed transverse swap with absolute entries $y_0(a_0)z_1(a_1)/2,\ z_1(a_0)y_0(a_1)/2$. The orthogonal trace maximum equals the sum of those entries' magnitudes and the $xx$ entry, since a signed swap attains it. The minimum mean squared error is therefore one half the sum of
$$
 (x_1(a_1)-x_0(a_0))^2,\ (x_1(a_0)-x_0(a_1))^2,\quad
 (z_1(a_1)-y_0(a_0))^2,\ (z_1(a_0)-y_0(a_1))^2.
$$
The finite-set maximum bounds its RMS, and the full-surface supremum bounds the finite-set maximum. Interval bounds for the two independent arguments in each difference give $\delta_{\rm mat}>.5251508$ and $\delta_{\rm mat}/D>.21147$. At fixed $a$ the two type errors coincide and the same signed swap attains their common maximum.

## Interface to the isometry problem

The output geodesic data measure a genuine mismatch of this complement. Integrating the level-surface geodesic equation from the exact disk rim gives at phase zero the respective arclengths .16642515, .31771607 and .58268906 to the midpoint for $q=0,\pi/4,\pi/2$. The middle ray's sampled exit tangent differs from the negative axial unit direction by .35875. These three ray evaluations are independent of the uniform interval geometry certificate.

There is also an exact local test. Along $q=0$ the protected spherical continuation remains on $z=0$, with $x=a\cos(s/a)>d$ for a short interval after $R_b$. The strict inequality at $R_b$ already follows from the enlargement check. It has $K=1$. The quarter-shifted axial ray at $q=\pi/2$ is a meridian of $x^2+y^2=Q(z)$ on a neighborhood after $s=R_b$; this curve is geodesic by the $y\mapsto-y$ reflection. Its positive axial coordinate increases at the seam, and $x>d$. If it had $K=1$ on an adjacent interval, the polynomial $Q$ in that interval would satisfy
$$
 4(Q'^2-2QQ'')=(4Q+Q'^2)^2 .
$$
The nonzero quintic leading coefficient from $h_2-g$ makes the two polynomial degrees unequal (at $R_b$, $g>0$). Thus the intrinsic curvatures at the two matching extended geodesics disagree arbitrarily close to that cut. An isometry agreeing with the protected disk clock would have to preserve their arclength and curvature. The full common-metric branch requires a redesigned connecting region; the present certificate supplies a quantitative target for that redesign.

From the topic directory, the reproduction commands are

    g++ -std=c++17 -O2 -ffp-contract=off -fno-fast-math computations/certify_spindle_double.cpp -o /tmp/spindle-tube
    /tmp/spindle-tube 1024
    python computations/spindle_double.py --phase 0 --obj phase0.obj --geodesics 3
    python computations/spindle_double.py --phase .5 --obj phase05.obj
    python computations/spindle_double.py --phase 1 --obj phase1.obj

The Python mesh and geodesic generator uses NumPy and SciPy. Meshes sample the labelled closed comparison; they do not establish a frozen shoulder metric or its refinement.

## Executable identities and replay status

The complete directed verifier is [certify_spindle_double.cpp](../computations/certify_spindle_double.cpp), SHA256 `30d0dcbbb4e703ded6de4b1268d83ab7c318baa31140aba8f12c7407bcf7dce9`. The full material and mesh generator is [spindle_double.py](../computations/spindle_double.py), SHA256 `4684b3ed9ef9ef2bd365eb5796f9bc702d0b15b1b8f1f3885798a57c706558bb`. Both are complete executable definitions with no generated instance arrays required in the repository. The original native full1024 replay exited zero, with the eight-label enclosure `.52515089507620`; the enclosing geometric numbers are given above.

The complete public replay has now also succeeded: [run47719620240](https://github.com/Rogerhu12/math-research-public/actions/runs/47719620240), job146303965636, at source commit `019a584a611f4b041ddcb45a9467de5e351bcce7`. Its full log has been read. All six reported interval outputs, including the box counts and eight-label enclosure, agree with the native run at every displayed digit. Artifact16016093978 is 230745 bytes; ZIP SHA256 is `705ebae7f8e06ef4699a14787ca26c5499fde316d87c280c271223fe9cc533d4`. Each of the three complete material meshes has4514 vertices; phase0, .5 and1 OBJ sizes are respectively337360,337702 and337874 bytes. The public sampled implicit-level residuals are at most $7.06\times10^{-14}$. These are complete comparison meshes and level-surface checks, not a whole-surface isometry certificate. The actual geodesic widths .166425148196039, .31771607159054727 and .58268905932691, and middle normal-exit discrepancy .3587528018003962, also reproduce the stated mismatch.

The mathematical material flow uses the exact solution of the displayed smooth vector field. The Python complementary-label flow uses twelve fourth-order Runge–Kutta steps to sample it; the protected labels are evaluated directly. No claim that this integration error is a whole-surface Gram bound, or that the sampled meshes are exact solutions of the shoulder isometry problem, is made.
