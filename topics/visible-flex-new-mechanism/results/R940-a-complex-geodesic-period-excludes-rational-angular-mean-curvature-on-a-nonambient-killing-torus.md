# A complex geodesic period excludes rational angular mean curvature on a nonambient Killing torus

**Proved.** Consider a real analytic immersed torus in Euclidean three-space with the real analytic metric and periods
$$
 f(x)^2(dx^2+du^2),\qquad
 X(x,u+2\pi)=X(x,u),\qquad X(x+L,u)=X(x,u+\gamma),
$$
where $f$ is positive and $L$-periodic. Suppose the signed mean curvature $H$ at each fixed real $x$ is a rational function of $e^{iu}$. Then every material shift of $u$ is induced by an ambient rotation. The degree, multiplicities, pole locations and skew $\gamma$ are unrestricted. There is no rationality hypothesis on the embedding coordinates or the other entries of the second form.

The obstruction uses the **translation** of the immersed frame after a geodesic period. At the nearest angular pole the continued geodesic would have constant unit tangent throughout a period of strictly positive length. A small imaginary shift of the transverse coordinate separates even coincident angular poles. Before proving the rational statement, we give the period test also for other analytic candidates.

## A necessary condition on a whole complex family of geodesics

Write $A,B,C$ for the $xx,xu,uu$ entries of the second form in coordinate vectors. Put $z=f'/f$. The [Gauss and Codazzi equations](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) are
$$
 AC-B^2=-f^2 z',\qquad B_x=A_u,\qquad C_x=B_u+z(A+C). \tag{1}
$$
Take a real periodic solution $q'=-zq(1+q^2)$ with $Q(x)=\int_0^x q$ and $Q(P)=m\gamma\bmod 2\pi$ for some $P=mL$, $m$ a positive integer. Here $q$ has period $L$. For any real $\tau$ the curve $u=\tau-Q(x)$ closes over $P$. With $v=(1,-q)$, $\ell=f\sqrt{1+q^2}$, it is a geodesic of speed $\ell$. Indeed $\nabla_v v=z(1-q^2)v$. The orthonormal tangent frame $T=v/\ell$, $W=(q,1)/\ell$ is parallel along it. Denote the immersed vectors by the same letters, and the unit normal by $N$.

Use the quantities
$$
 D=B-qC,\quad E=A-2qB+q^2 C,\quad
 a=E/\ell,\quad b=(qE+(1+q^2)D)/\ell
$$
evaluated on this curve. In a normalized initial frame the equations and the displacement are
$$
 T'=aN,\quad W'=bN,\quad N'=-aT-bW,\qquad
 \int_0^P\ell T\,dx=0 . \tag{2}
$$
The test continues to complex parameters as follows. Replace $x$ by $s+ih$, $0\le s\le P$, with $h$ small and real. At first keep $\tau$ real. Analyticity on the compact real torus permits this change, including in the period identity. One can also continue a common complex shift of the integration interval from real shifts. Now continue $\tau$ wherever $a,b$ are holomorphic on the whole contour in the component reached from the real axis. Equation (2) with fixed initial vectors $e_1,e_2,e_3$ still gives zero displacement, by analytic dependence for the linear system, for instance by the convergent iterated integrals. Only $a,b,\ell$ need to continue. No continuation of the full immersion to the endpoint of this process is assumed.

In particular, with all integrals over $0\le s\le P$ and $S=\int_0^P\ell(x)\,dx>0$ on the real axis, one must have
$$
 S \le
 \int_0^P |\ell(s+ih)| \int_0^s |a(t)|
 \exp\!\left(\int_0^t \sqrt{(\operatorname{Im}a)^2+(\operatorname{Im}b)^2}\,dr\right)dt\,ds . \tag{3}
$$
Here $a,b$ are on the shifted contour. The operator norm of the Hermitian part of the skew coefficient matrix in (2) is the square root in (3), by its three eigenvalues. Differentiating the squared norm of a row solution bounds the frame operator norm by the exponential. Integrate $T'=aN$ from $e_1$ and subtract the zero displacement in (2) from $S e_1$. The integral of $\ell$ on the shifted contour is still $S$ by periodicity. This proves (3) even for nonrational data. In particular it precludes a uniform limit $a\to0$ with bounded $b$.

## Rational mean determines rational second form

We work with rational functions of $\zeta=e^{iu}$ whose coefficients are meromorphic in $x$ near the real line. The hypothesis gives such a representation for $H$. For completeness, test $H Q_0=P_0$ on a countable dense set of real angles, in unknown polynomial coefficients of degree at most $d$. Having a nontrivial solution is the closed condition of vanishing of all full column-size minors. A solution has $Q_0\ne0$. These sets cover a compact $x$ interval as $d$ increases. By Baire some degree works on an interval, hence on the real line by analytic continuation of each minor. Solve over the meromorphic coefficient field using a maximal independent set of rows. Cancellation and a monic denominator give a unique reduced rational function. Periodicity with the skew holds as a rational identity. Differentiation preserves this field and the skew.

A skew-periodic rational function $Y$ in this field killed by either $\partial_+=\partial_x+i\partial_u$ or $\partial_-=\partial_x-i\partial_u$ is constant. Indeed $\partial_\pm=\partial_x\mp\zeta\partial_\zeta$, so the function at $x+L$ is obtained from that at $x$ by multiplying the argument by $e^{\pm L}$. The formula follows locally by characteristics and continues meromorphically. The skew instead multiplies the argument by $e^{i\gamma}$. Invariance of a rational function under the resulting dilation forces constancy, for example by the Laurent series at zero.

Set
$$
 U=(A-C)/2-i B,\quad R=f^4(H^2-K),\quad K=-z'/f^2,\qquad h_0=f^2\partial_- H .
$$
Then $U\overline U=R$ and $\partial_+ U=h_0$ by (1). If $R$ vanishes identically there is nothing to prove about $U$. Otherwise use these as identities of analytic germs allowing division by nonzero functions. With
$$
 a_0=(\partial_-R)/R,\qquad b_0=f^2(\partial_+H)/R
$$
we get $\partial_- U=a_0 U-b_0 U^2$. Commuting derivatives gives
$$
 -(\partial_+b_0)U^2+(\partial_+a_0-2b_0h_0)U
 +a_0 h_0-\partial_- h_0=0 . \tag{4}
$$
If the polynomial is identically zero, $\partial_+ b_0=0$ forces $b_0$ constant. The identity $\partial_+H=b_0 R/f^2$ integrates over the torus to give $b_0=0$, since $R\ge0$ and is positive somewhere. Thus $H$ is constant and $U$ is constant too, by the homogeneous Cauchy equation on the compact torus.

Otherwise (4) makes $U$ rational or quadratic over the field. In the irreducible quadratic case the other root $U_*$ also satisfies $\partial_+ U_*=h_0$. Indeed derivations extend uniquely to a separable algebraic extension by differentiating the minimal polynomial, so they commute with its root exchange. But $(U-U_*)^2$ is the rational skew-periodic discriminant divided by the squared leading coefficient, killed by $\partial_+$. It must be constant, splitting the quadratic over the field. This contradiction gives rationality of $U$, hence of $A,B,C$ by conjugation on the real circle and the trace. The identities hold meromorphically even across isolated exceptional $x$ by analytic continuation.

## Velocities of nonzero finite poles

Use the [angular pole calculation for a sphere](R940-rational-angular-second-forms-on-an-analytic-killing-sphere-force-ambient-rotation.md) up to its velocity equation. We include the details needed for the two periodic directions. A reduced common denominator for $A,B,C$ has meromorphic coefficients. Separate any generic power of $\zeta$ at zero. Outside discrete exceptional $x$ the other roots continue locally as distinct branches of the square-free part, each with fixed multiplicity and an actual pole of at least one entry. This follows by polynomial gcd and discriminant over the coefficient field, clearing the finitely many denominators. The exceptional set is periodic by the skew. The poles stay a uniform angular distance from the real circle by joint analyticity and compactness.

At a branch $u=p(x)$ put $q=-p'$ and denote by $A_j,B_j,C_j$ the Laurent coefficients of $(u-p)^{-j}$. Write $n\ge1$ for the largest order. At order $n+1$ in (1),
$$
 B_n=q C_n,\qquad A_n=q^2 C_n,\qquad C_n\ne0.
$$
At order $2n-1$ in the determinant,
$$
 A_{n-1}-2qB_{n-1}+q^2 C_{n-1}=0.
$$
For a simple pole this involves the regular values. At order $n$ the two derivative equations give
$$
 B_n'=-(n-1)(A_{n-1}-qB_{n-1}),\quad
 C_n'=-(n-1)(B_{n-1}-qC_{n-1})+z(1+q^2)C_n .
$$
Subtracting $q$ times the second from the first yields $q'=-zq(1+q^2)$. Apart from $0,\pm i$ the solutions satisfy
$$
 q^2=c^2/(f^2-c^2) \tag{5}
$$
for a fixed nonzero complex $c^2$. Wherever this expression is regular the velocity and its integral continue through exceptional $x$, and the continued exponential $e^{ip}$ remains a denominator root by the analytic identity. At generic values it is an actual pole. These arguments apply to any incoming pole trajectory.

If there is no real zero of $f^2-c^2$, one square root on the interval of values of $f^2$ makes $q$ periodic. A nonreal velocity has imaginary part of constant strict sign by uniqueness in the real ODE. Its integral contradicts the strip free of poles on the whole real line. The constant velocities $\pm i$ are excluded likewise.

Suppose instead (5) has a real singularity. Then $c^2>0$ is real. The function $f$ is nonconstant, since a flat metric is impossible on a compact immersion by a positive curvature point at a farthest distance from any fixed exterior point. The real zeros of $f^2-c^2$ are isolated and repeat periodically. At a simple zero the integral is of the form $p_0+\sqrt{x-x_0}\,b_1(x)$ with $b_1$ analytic and nonzero at $x_0$. Both branches are roots of the denominator by continuation once around the center, and both are available on each side. At a multiple zero approached from $f^2>c^2$, the real part of $p$ diverges monotonically with fixed imaginary part. The exponential has a whole circle of limiting values. Clearing powers of $x-x_0$ in the denominator polynomial locally to obtain a nonzero limiting polynomial rules this out.

Thus it suffices to exclude an interval with $f^2<c^2$ carrying a branch. The velocity is purely imaginary of fixed sign. At a multiple endpoint its absolute integral diverges. Two such endpoints would force a real-axis crossing. With just one multiple endpoint the opposite branches at the simple endpoint approach opposite imaginary infinities toward the multiple one. At least one violates the pole-free strip. Finally, between two simple endpoints the imaginary parts change by $\pm d$, for the same $d>0$ in absolute value. Among the finitely many incoming positions at the left endpoint for this $c^2$ choose the largest imaginary part. Both signs leave that point, so one reaches the right endpoint higher by $d$. There the opposite branch returns to the left another $d$ higher, a contradiction. This exhausts all possibilities, since an interval with $f^2>c^2$ either has a forbidden multiple endpoint or continues at a simple endpoint to the other sign.

Consequently every nonzero finite pole moves with a **real**, periodic $q$, including possibly zero. Its imaginary height is fixed. After some integer multiple $P=mL$ the branch comes back with the required skew, $Q(P)=m\gamma\bmod 2\pi$. Indeed translation by one transverse period and correction for skew permute finitely many branches at a generic real base point. Here the velocities are regular throughout and their continuations through an isolated collision have already been specified.

## All the singular terms at a branch have a common direction

For one such branch put $w=u+Q(x)$ and compute using (1) at fixed $w$. With $D,E$ from (2), $g=z(1+q^2)$ and $j=-2zq^2$,
$$
 \dot D=jD+(\partial_w-zq)E,\qquad
 \dot C=gC+(\partial_w+2zq)D+zE,\qquad EC-D^2=-f^2 z'. \tag{6}
$$
The pole is at fixed $w=p(0)$, using any regular base point as origin. Laurent coefficients there are meromorphic in $x$ even across a collision. To see this, substitute the analytic root in the usual derivative formulas for the coefficients at a pole of known generic order, allowing division by the nonzero meromorphic factors from the other roots. The coefficients are periodic over $P$ by the skew. In particular all conclusions obtained meromorphically extend through any isolated exceptions.

Suppose $D$ has a pole of generic order $r$. Then $1\le r\le n-1$ and $E$ has order at most $2r-n$. Use indices on the coefficients of $D,E$ as on $C$. First suppose $r=n-1$. From (6),
$$
 E_{r-1}=D_r^2/C_n,\qquad
 \dot C_n=g C_n-rD_r,\quad
 \dot D_r=j D_r-(r-1)D_r^2/C_n .
$$
Thus $V=C_n/D_r$ satisfies $\dot V=(g-j)V-1$. The functions $g,j$ have integral zero over $P$. For $q\ne0$ use $g=-q'/q$ and $j=2(z-g)$, and for $q=0$ use $g=z,j=0$. The integrating factor $\exp(-\int_0^x(g-j))$ is positive and periodic. The meromorphic $V$ cannot have poles on the real line by its regular linear equation. After multiplication by the factor its derivative integrates to a strictly negative value over a period, impossible.

If $r\le n-2$, the order of $E$ is at most $r-2$ and
$$
 \dot D_r=jD_r,\qquad
 \dot C_{r+1}=g C_{r+1}-r D_r.
$$
The first coefficient is a nonzero complex constant times a positive periodic factor. Multiplication of the second equation by $\exp(-\int_0^x g)$ gives the same contradiction on integration. We have proved that $D$ is regular at the chosen pole, and $E$ vanishes there to order at least $n$ by the determinant. Moreover every principal coefficient of $C$ solves $\dot C_k=g C_k$ for $1\le k\le n$, so these coefficients have no collision singularities.

## Using the nearest pole despite possible collisions

If any finite nonzero pole remains, by reality there is one at positive imaginary height in the $u$ coordinate. Among all branches of the smallest such height $d$ select the **largest** real slope $q$. Real solutions of the slope equation either coincide or stay strictly ordered. Write $p_*=p(0)$ for the selected branch. All roots and slope functions continue to a common small complex neighborhood of a real interval of length $P$, taking the origin at a generic point. For every other branch write $q_i,Q_i,p_{i*}$ for its analogous data. In the variable $\tau=w$ its location is
$$
 \tau=p_{i*}+Q(x)-Q_i(x)\pmod{2\pi}.
$$
Move to $x=s+ih$ with fixed sufficiently small $h>0$. For any branch of the same height with smaller slope, $\operatorname{Im}(Q-Q_i)(s+ih)>0$ uniformly over $0\le s\le P$. This follows by differentiation in $h$ at zero and the positive minimum of $q-q_i$. Branches of equal slope stay at their distinct fixed positions. Those of strictly greater positive height remain above $d$, and negative ones below zero. This description uses only finitely many roots modulo the angular period.

Choose $h$ also small enough that no exceptional coefficient, degree or root singularity lies on the contour. Such a strip exists off the real axis by meromorphicity and compactness. The root list continues there and is complete by the generic degree. The shifted equations (2) therefore have holomorphic coefficients along the vertical $\tau$ segment from $\operatorname{Re}p_*$ to $p_*$, including its endpoint. At that endpoint the apparent singularities in $D,E$ are removable by (6), with $E=0$ along the entire contour. Compactness gives a common neighborhood of the segment. In particular $a\to0$ uniformly and $b$ stays bounded. This contradicts (3). Equivalently, (2) at the endpoint gives displacement $S e_1$.

## Conclusion for the material motion

The remaining functions have only Laurent polynomial terms in $\zeta$, of bounded degree by the common meromorphic representation. The bound extends to all real $x$ by continuity of angular Fourier coefficients. The [finite-spectrum theorem with both periods](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md) now makes every angular shift an ambient rotation. Hence a nonambient material motion generated by such an analytic circle on a torus must go outside angular rational mean curvature. The period inequality (3) remains available in searches using more general analytic data. This argument gives no uniform positive strain threshold for unrestricted approximations and does not rule out exact deformations without a global intrinsic circle.
