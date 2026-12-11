# A spatial geodesic waist with a common hyperbolic collar and two-sided normal clearance

**Proved for an annulus.** One can keep the arclength oval at the two extreme times and open an additional family of nonplanar waist data between them. This does not require dividing an arbitrary variation in the vertical slope by the small planar turning rate. The following family has an exactly common metric on a fixed open neighborhood of the waist for the entire deformation. The actual normal segments of half-length $.300$ there embed jointly for each time. In particular the upper and lower sides are allowed to be different when compared across a plane.

For **any** extension to a motion of embedded closed surfaces with $D_0\le3$ and the indicated parameterized collar, the two displacement requirements hold together. This statement about the displacements does not assume isometry outside the collar. It needs neither a defect in the length of an interpolated waist nor a theorem identifying the waist by a mirror plane. Constructing both ends of the surface with the same metric and maintaining the normal tube through the attached parts remains open.

## The extra degrees of freedom

Write $C=1.0477$, $x=C\phi$, $u=1-2t$. Use the arclength data
$$
 \alpha=\phi+\sum_{j=1}^5 w_j \frac{\sin(2j\phi)}{2j},\qquad
 w=(1.2862u,.6673,.25u,.0567,.0038u),\qquad p=\alpha_\phi.
$$
At $u=1$, in $z=(1+\cos(2\phi))/2$ the degree-five Bernstein coefficients of $p$ are
$$
 (.184,.20592,.31688,.29096,.38096,3.264).
$$
The other end replaces $z$ by $1-z$. Thus $.184\le p\le3.264$ on the whole motion.

Take $b$ antiperiodic under $\phi\mapsto\phi+\pi$, with
$|b|\le.02$, $|b_\phi|\le.06$. For a specific motion use
$$
 b=.02\,\max(0,1-(u/.98)^2)^3\cos(3(\phi-\pi/4)).
$$
More generally finite odd Fourier series satisfying these inequalities with continuously varying coefficients are allowed in the collar construction. Use the **antiperiodic primitive**
$$
 h_\phi=p b,\qquad h(\phi)=-\tfrac12\int_\phi^{\phi+\pi} p(v)b(v)\,dv .
$$
Hence $|h|\le.01\pi$, since the half-turn integral of $p$ is $\pi$. Write $c=\operatorname{sech}h$, $d=\tanh h$, $N=(\cos\alpha,\sin\alpha,0)$, $P=(-\sin\alpha,\cos\alpha,0)$ and $Z=e_3$. Put
$$
 T=cP+dZ,\quad M=-dP+cZ,\quad
 B=\frac{M+bN}{\sqrt{1+b^2}},\qquad
 n=T\times B=\frac{N-bM}{\sqrt{1+b^2}} .
$$
The waist $\gamma$ has $\gamma_x=T$, $\gamma(\phi+\pi)=-\gamma(\phi)$. Equivalently it is minus half the integral of $CT$ over the next half turn. Its horizontal projection is strictly convex because its tangent angle winds once with positive speed. Under the material half turn $T,n$ reverse sign and $B$ stays unchanged.

Direct differentiation gives
$$
 T_x=-\kappa n,\qquad B_x=\tau n,\qquad
 \kappa=\frac{c p\sqrt{1+b^2}}C,\qquad
 \tau=\frac{b_\phi/(1+b^2)+p d}C .
$$
In particular no derivative of $1/p$ appears in the twist. The signed geodesic curvature vanishes. At nonzero coefficient of the displayed third harmonic the waist is not planar. Its tangent cannot lie in a vertical plane. A different planar relation would imply $\sinh h=A\sin\alpha+D\cos\alpha$, hence $b\cosh h=A\cos\alpha-D\sin\alpha$. The left side has six zeros per turn, the right side has two unless identically zero. Both alternatives are impossible.

## Exact material collar

Use signed transverse distance $s$, $w(s)=\cosh(s/2)$, $K=-1/4$. Prescribe
$$
 I=ds^2+w(s)^2dx^2,\qquad X(0,x)=\gamma,\quad X_s(0,x)=B.
$$
Use $\ell,m,a$ for the angular, mixed and transverse normal curvatures in the orthonormal frame $(T,B)$. Set
$$
 \ell(0,x)=-\kappa,\quad m(0,x)=\tau,\quad a=(K+m^2)/\ell.
$$
Integrate the analytic first-order system
$$
 \partial_s\ell=\frac{\partial_x m+w'(a-\ell)}{w},\qquad
 \partial_s m=\frac{\partial_x a-2w'm}{w}.
$$
The right side is analytic in the unknowns and their first $x$ derivatives on $\ell\ne0$. The initial denominator is uniformly separated from zero. Local analytic existence and uniqueness follow by the Cauchy–Kovalevskaya theorem (Sophie von Kowalevsky, [Zur Theorie der partiellen Differentialgleichungen](https://doi.org/10.1515/9783112342428-001), 1875, pp. 1–32). For uniformity, regard the finitely many Fourier coefficients as additional analytic coordinates, with no differentiation in them. A finite cover of their compact parameter set times the material circle gives a positive common width. Local solutions agree by uniqueness and are periodic. Intersecting that set with a continuous path of parameters preserves continuity in every spatial derivative on a smaller compact strip.

To check reconstruction including periods, evolve the actual initial frame in $s$ by
$$
 T_s=m n,\qquad B_s=a n,\qquad n_s=-mT-aB .
$$
The evolution is skew and the spatial equations
$$
 T_x=-w'B+w\ell n,\qquad B_x=w'T+w m n,\qquad n_x=-w(\ell T+mB)
$$
hold at zero. The mixed derivative conditions are precisely $(w\ell)_s=m_x+w'a$, $(w m)_s=a_x-w'm$ and $-w''/w=\ell a-m^2$. Consequently the spatial equation defects obey a homogeneous linear system in $s$ with zero initial data. Integrating $X_s=B$ from $\gamma$ now gives $X_x=wT$ since $(wT)_s=B_x$. Periodicity holds directly by the transverse integration. The metric above follows identically.

The map $-X(-s,x+\pi C)$ has the same Cauchy data, frame convention and equations. Uniqueness therefore gives the antipodal gluing law
$$
 X(s,x)=-X(-s,x+\pi C).
$$
In particular the data for a northern Cartesian disk can be clamped through third order with
$$
 X_s=B,\qquad X_{ss}=a n,\qquad
 X_{sss}=a_s n-a mT-a^2B
$$
on the seam. For use with the prescribed metric take $a_s=(2m a_x-a m_x)/\ell$ there. These are the jets of actual isometric maps. They need no equality between the two caps after a horizontal plane reflection.

## A normal-tube margin on an actual strip

At the seam $c>.9995$, $.175<\kappa<3.117$ and $|\tau|<.156$. Thus $0<a<.25/.175$ and the absolute principal curvatures are below $3.273$ by row sums. We prove a global secant estimate there as well. Let $\Delta$ be a spatial waist chord with horizontal projection $H$ and use a normal at one endpoint.

The planar radius of curvature is $Cc/p>.32$. For the projected curve
$$
 |H\cdot N|\le |H|^2/(2\cdot .32).
$$
Indeed at the base point the disk of radius $.32$ centered $.32$ inwards is contained in every supporting half-plane. Integrate the projection of the tangent onto the final normal over the shorter turning arc of angle $\theta\le\pi$ to get a support difference at least $.32(1-\cos\theta)$. The disk inclusion gives the inequality by squaring. If $|\Delta|\ge.22$ then
$$
 |\Delta\cdot n|/|\Delta|^2\le1/.64+.02/.22<1.654 .
$$

Otherwise projecting onto the tangent at the midpoint in turning angle gives $|H|\ge .64\sin(\theta/2)$, and on the entire chosen arc this projection of $T$ is at least $.9995\cos(\theta/2)$. The spatial arc length $L$ is below
$$
 \frac{.22}{.9995\sqrt{1-(.22/.64)^2}}<.235 .
$$
Since $|T_x|\le k=3.117$, one has $|\Delta\cdot n|\le k L^2/2$ and $|\Delta|^2\ge L^2(1-k^2 L^2/12)$ by integrating $T(y)\cdot T(z)\ge1-k^2(y-z)^2/2$. The short-chord ratio is below $1.632$.

After decreasing the common strip width, for every two distinct points of the strip, with chord $\Delta$ and unit normal at the first point, we therefore have
$$
 |\Delta\cdot n|/|\Delta|^2<1/(2\cdot .301).
$$
Otherwise take a sequence of widths tending to zero. If the limiting waist parameters differ, horizontal injectivity and the estimates just proved give a contradiction. For coincident limiting parameters a uniform second-order Taylor expansion in a regular chart bounds the upper limit by $3.273/2$ even for directions leaving the seam. The same compactness argument gives injectivity of the strip itself, using local regularity in the latter case. For $|r|\le .300$, expansion of $|\Delta-rn|^2$ gives strict separation from $r^2$. Thus each such normal point has a unique foot in the strip. The focal bound persists, so the entire restricted normal map is embedded. This concerns normal segments based on the strip. When attaching disks one must still prevent interference from and between the new points.

## Displacement with no planar recovery assumption

Use the specific motion above. On the first waist choose the opposite material points at $0,\pi$. Their initial half separation $A$ and the final half separation $D$ are the two planar integrals
$$
 (A,D)=C\int_0^{\pi/2}(\sin\alpha,\cos\alpha)\,d\phi\qquad (u=1).
$$
This follows by the axis symmetries and the exchange of axes at $u=-1$. For reproducibility, the two 256-panel midpoint sums lie respectively in $(1.42311134,1.42311136)$ and $(.52101732,.52101734)$. Here is integer arithmetic to reproduce the enclosures.

```python
Q = 10**32
pi = 314159265358979323846264338327950
def trig(x):
    a, y, z = Q, 0, Q
    for i in range(1, 111):
        a = a*x//(i*Q)
        if i%4 == 1: y += a
        if i%4 == 3: y -= a
        if i%4 == 0: z += a
        if i%4 == 2: z -= a
    return y, z

v = w = 0
for j in range(256):
    x = pi*(2*j+1)//1024
    y = x
    for k, a in enumerate([12862,6673,2500,567,38], 1):
        y += a*trig(2*k*x)[0]//(20000*k)
    b, c = trig(y)
    v += b
    w += c
print([10477*pi*t//(5120000*Q) for t in (v,w)])
```

The scaled value of $\pi$ is low by less than two units. It can be checked by the alternating series in $16\arctan(1/5)-4\arctan(1/239)$ through 30 terms. At argument magnitudes below $16$ Taylor remainder is bounded by $16^{111}/111!$. A single rounding error in a series term contributes at most $e^{16}/Q$ in the sum of subsequent absolute errors since the succeeding denominators dominate the factorials. Even accumulating 110 such errors, propagating through the five linear coefficients and using unit Lipschitz constants for sine and cosine gives less than $10^{-19}$ error in each sum. The second derivatives of both full integrands have modulus at most
$$
 C(3.264^2+\sum_j 2j|w_j|)<19,
$$
giving midpoint quadrature errors below $.000047$. In particular $A-D>.9019$. Every rigid alignment with either sign must incur at least this half-chord difference by the triangle inequality. Hence for any extension with $D_0\le3$ the marked condition holds strictly throughout some final open time interval.

The noncongruence argument applies to an arbitrary initial closed extension. In the last part of the path $b=0$ and the maximum spatial curvature of the waist is $(1+.6673+.0567+|u|(1.2862+.25+.0038))/C$. The upper bound by summing absolute values is attained on an axis. This maximum is strictly increasing towards the end.

If the images were congruent at such a time, the initial surface would contain an embedded closed geodesic with the given curvature maximum and an open collar with metric $ds^2+\cosh^2(s/2)dx^2$. There can be at most countably many distinct such geodesic images on that surface. Indeed inside any one such open collar the only closed geodesic image is its waist. Along a geodesic the signed transverse coordinate satisfies $\ddot s=w w'\dot x^2$. A positive maximum or negative minimum contradicts this equation at nonzero speed. Hence in the Hausdorff metric each of the indicated curves is isolated among the collection, since a compact waist has positive distance to the complement of its own open collar. Compact subsets of a compact surface form a separable metric space by finite approximations from a countable dense set, and any discrete subspace is countable. No regularity of geodesic flow outside the collars is needed.

Consequently all but countably many times in the indicated final interval have noncongruent images. The infimum over rigid alignments of the Hausdorff distance is then strictly positive by compactness of the orthogonal group and boundedness of translations along a minimizing sequence. Both witnesses occur at a common time. The initial diameter, the global metric outside the annulus and the rest of the tube must all be paid by the same extension.
