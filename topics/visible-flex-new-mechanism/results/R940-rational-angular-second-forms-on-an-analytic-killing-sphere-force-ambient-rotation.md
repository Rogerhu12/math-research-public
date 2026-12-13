# Rational angular second forms on an analytic Killing sphere force ambient rotation

**Proved.** Suppose a smooth immersed two-sphere has a global intrinsic circle coordinate off its two poles, with metric
$$
 g=J(t)^2(dt^2+d\theta^2),\qquad
 (t,\theta)\in\mathbb R\times(\mathbb R/2\pi\mathbb Z).
$$
In the positively ordered orthonormal frame $E=J^{-1}\partial_\theta$, $D=J^{-1}\partial_t$, write the shape matrix as
$$
 \begin{pmatrix} k&m\\m&n\end{pmatrix}.
$$
Assume $J,k,m,n$ are jointly real analytic on the **open cylinder** and at each fixed $t$ the three entries are rational functions of $z=e^{i\theta}$. Then the intrinsic action is an ambient rotation. There is no assumption of a common denominator, uniform degree or constant pole multiplicities. The embedding coordinates may have infinitely many angular harmonics. There is no restriction on the sign of Gauss curvature.

It suffices to have bounded shape at the two ends, $J\to0$ there, and the stated analytic hypotheses on the cylinder for the conclusion that all three entries are angularly constant. The sphere hypothesis makes the resulting ambient action global with its two fixed points. No analyticity at the two poles is required.

The obstruction is for rational dependence of the **second form on the spatial angle**. It does not address unrestricted analytic functions of the angle, a merely smooth change of type on the cylinder, or a deformation without a global intrinsic circle. The finite-mode conclusion is included below to keep the argument independent of the corresponding [torus resonance calculation](R940-skew-period-resonance-forces-an-infinite-mean-curvature-spectrum-on-a-nonambient-killing-torus.md).

## Analytic dependence of the rational functions

With $\lambda=J'/J$, the equations are
$$
 k_t=m_\theta+\lambda(n-k),\qquad
 m_t=n_\theta-2\lambda m,\qquad
 kn-m^2=K(t).
 \tag{1}
$$
Indeed $\nabla_E E=-(\lambda/J)D$ and $\nabla_D E=0$. All entries are bounded at both ends for a smooth immersed sphere. The conformal coordinate extends to both infinite ends for a regular intrinsic circle metric. In a distance coordinate from either pole the orbit radius has a simple zero and $|dt|$ is distance increment divided by that radius.

Here are details to handle moving and colliding complex poles. For each integer $d\ge0$, test the linear equations in four unknown polynomials of degree at most $d$
$$
 Qk=P_1,\qquad Qm=P_2,\qquad Qn=P_3
$$
at a fixed countable dense set on the unit circle. A nonzero common solution is equivalent to the vanishing of all maximal column-size minors. It necessarily has $Q\ne0$. The corresponding set of real $t$ is closed, and the union over $d$ is the entire line. On a compact interval with interior one such set contains an interval by Baire. Analyticity of each finite minor gives the same degree bound along the entire line.

Choose a maximal collection of independent rows over the field of quotients of real analytic functions of $t$ with complex values. Solving this finite system in that field and clearing denominators gives the identities meromorphically in $t$, since adding any other row does not increase the rank. Cancel common polynomial factors over the field. Except for a discrete set of real $t$, the resulting representation is regular, coprime, and has the generic degrees and multiplicities of roots, by leading coefficients, polynomial Bézout identities and the discriminant of the square-free part. Equivalently one can use the square-free factorization with multiplicities over this field. Locally at an exceptional real time the coefficients are meromorphic in complex $t$. Off the center of a sufficiently small complex disk the distinct roots can be continued as simple branches of the square-free part, avoiding zero and infinity for the nonzero finite roots. If a power of $z$ divides the denominator generically, separate it first.

On any compact real time interval the actual complex poles stay uniformly away from the unit circle. Indeed the original analytic entries extend holomorphically to a common narrow angular strip by compactness. Equality there follows by analytic continuation from the real angles. All these facts are used only for generic times and their limits.

## A law for the location of an angular pole of any order

At a nonzero finite pole choose a local angular lift $\theta=q(t)$ and let $p$ be the largest pole order of the three entries. Denote the coefficients of $(\theta-q)^{-p}$ by $A,B,C$ and the next ones by $A_1,B_1,C_1$, allowing zero coefficients. Put $v=q'$. At order $p+1$ in (1),
$$
 B=-vA,\qquad C=v^2 A,\qquad A\ne0 .
$$
At order $2p-1$ in the determinant identity,
$$
 C_1+2vB_1+v^2A_1=0 .
$$
This holds also for a simple pole with regular next coefficients. At order $p$ in the derivative equations,
$$
 \begin{aligned}
 A'&=-(p-1)(B_1+vA_1)+\lambda(C-A),\\
 B'&=-(p-1)(C_1+vB_1)-2\lambda B .
 \end{aligned}
$$
Adding $v$ times the first equation to the second cancels the entire next order. Thus
$$
 v'=-\lambda v(1+v^2).
 \tag{2}
$$
Besides $v=0,\pm i$, every solution has a nonzero finite constant $c^2$ with
$$
 \frac{J^2v^2}{1+v^2}=c^2,\qquad
 v^2=\frac{c^2}{J^2-c^2}.
 \tag{3}
$$

If the right side is regular at an exceptional time, continue the chosen velocity and its integral $q$ analytically there. The function $e^{iq}$ remains a root of the square-free denominator by the analytic identity after clearing meromorphic coefficients. It is an actual pole at generic times on the other side. This continues the branch even through a collision. At a zero of $J^2-c^2$ we will only need the incoming branches.

## Why no pole can move

A continuous pole branch cannot change the sign of $\operatorname{Im} q$ at finite real time. This follows from uniform angular strip regularity, including at the exceptional times just discussed.

If $v=\pm i$, its integral contradicts this sign at the two infinite ends. If (3) has no zero of $J^2-c^2$ on the real line, the velocity tends to the **same** one of $\pm i$ at both ends. Indeed a single square root can be used on the interval of real values of $J^2$ including zero. Again the imaginary parts of $q$ have opposite signs at the two ends.

Suppose now there are zeros of $J^2-c^2$. Then $c^2>0$ is real. On any interval where $J^2<c^2$, the velocity is purely imaginary of constant sign. At a zero of order at least two the integral of its magnitude diverges from that side. At a simple zero the velocity is an inverse square root and the position is finite. The two incident branches with opposite signs about this finite position must **both** occur. Indeed on a slit complex disk $q=q_0+\sqrt{t-t_0}\,b(t)$ with $b$ analytic and nonzero at the center, by integrating (3). Going once about the center continues the root $e^{iq}$ into the other root, using the meromorphic denominator. They approach the same imaginary part at $t_0$.

For clarity one must also exclude a trajectory confined between two turning times. If an endpoint of its interval is a simple zero, the same square-root continuation supplies branches on the other side. At an endpoint of order at least two the root cannot occur even from the side $J^2>c^2$. In fact on that side $q$ is real up to a fixed imaginary constant and its real part tends monotonically to infinity in magnitude, by (3). Thus $e^{iq}$ has every point of a nondegenerate circle as a limiting value. Multiply the denominator polynomial locally by a common scalar power of $t-t_0$ so the coefficients are holomorphic with at least one nonzero at $t_0$. Its nonzero limiting polynomial cannot have this continuum of zeros.

Here is the full continuation argument. Start on any generic interval carrying the branch in question. Cross every simple zero to the left by the square-root continuation. There are only finitely many real zeros since $J\to0$ and $J$ is real analytic and nonconstant. If an intervening zero has order at least two and is approached in $J^2>c^2$, we have the polynomial contradiction above. Otherwise the procedure reaches an interval of $J^2<c^2$ with left boundary either $-\infty$ or a zero of order at least two. If a simple zero lies immediately to its left one continues across it as already described. On the resulting interval the imaginary integral diverges at the left end. At the right end it also diverges if that endpoint is a multiple zero, forcing a sign change. If the right endpoint is simple, the two incoming branches there have opposite velocities, with imaginary parts tending to opposite infinities at the left end. At the right they meet at a common finite imaginary part. At least one meets the real axis or tends to it at finite time. Either conclusion contradicts the strip. This excludes all nonstationary finite nonzero poles.

## Stationary poles cannot remain

It follows that the nonzero finite roots of the square-free denominator are constant. For example, on one generic interval all of them are constant, hence the corresponding polynomial made monic is constant by meromorphic continuation. The entries now belong to a fixed finite-dimensional vector space of rational functions, including bounded-degree Laurent polynomial parts. All coefficients in any fixed basis are bounded at both ends by equivalence of norms on the real circle, and analytic on the entire real line by interpolation at finitely many real angles. In particular this holds for their Laurent coefficients in the local angular variable at a fixed nonreal pole.

At a stationary pole of order $p$, the above leading coefficients give $B=C=0$, then $C_1=0$. For a simple pole $A'=-\lambda A$, impossible for bounded nonzero $A$ as $J\to0$. For $p\ge2$ let $C_2$ denote the coefficient of $(\theta-q)^{2-p}$ in $n$. At order $2p-2$ the determinant gives $A C_2=B_1^2$. The two equations needed are
$$
 A'=-(p-1)B_1-\lambda A,\qquad
 B_1'=-(p-2)C_2-2\lambda B_1 .
$$
Thus $w=B_1/A$ satisfies $w'=w^2-\lambda w$ locally where $A\ne0$. If $w=0$ identically the same contradiction follows as for a simple pole. Otherwise take $I(t)=\int_0^t ds/J(s)$. Solving for $1/w$ and then $A$ gives
$$
 \frac1w=J(c_0-I),\qquad
 A=c_1 J^{-1}(c_0-I)^{p-1},\qquad c_1\ne0 .
$$
The last identity continues as an analytic identity on the whole real line even through a zero of $A$. Its right side is unbounded at both ends. Hence no stationary pole remains.

## The finite Fourier part

Only Laurent polynomials in $z$ remain. Suppose the largest positive harmonic present is $N$. Denote the coefficients at $N$ by $a,b,c$. The determinant at $2N$ gives $ac=b^2$ and (1) gives
$$
 a'=iN b+\lambda(c-a),\qquad b'=iN c-2\lambda b .
$$
If $a$ vanishes identically, $b,c$ vanish as well. Otherwise $v=-b/a$ is meromorphic along the real line and satisfies (2). For $v=0$ one gets $a=\mathrm{const}/J$. For $v\ne0$,
$$
 \frac{b'}b=-iN v-2\lambda .
$$
At the left end boundedness forces $v\to+i$ and at the right end $v\to-i$. Indeed $J^2 b$ has logarithmic derivative $-iNv$ and must tend to zero at both ends. This already excludes constant $v=\pm i$ and (3) with no turning value.

At a first real zero $t_0$ of $J^2-c_*^2$ in (3), where $c_*^2$ denotes its constant to avoid conflict with the Fourier coefficient, the meromorphic velocity must have a pole. The logarithmic derivative of the analytic $b$ permits only a simple pole with nonnegative integer residue for $b'/b$. But $v$ is positive imaginary on the entire incoming interval by its sign at the left end. Its residue is $-i\gamma$ for some $\gamma>0$, so $b'/b$ has negative residue $-N\gamma$. This is impossible. Reality eliminates the negative harmonics as well.

## Ambient action

All angular shifts preserve both fundamental forms. The Euclidean frame equations then give an orientation-preserving rigid motion taking the original immersion to each shifted one, with a single motion on the connected cylinder by uniqueness. These motions depend continuously on the shift, compose by uniqueness on the nonplanar image and extend to the two poles. The circle fixes their images and is nontrivial by immersion. It is a rotation group. In particular a noncircular plane waist cannot close by this analytic rational prescription, even allowing poles to merge at a change of curvature sign or to have arbitrary initial orders.
