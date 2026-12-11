# One signed Gaussian measure controls the whole marked sphere

**Proved.** For mirrored disks in normalized conformal coordinates, signed Gaussian curvature moments alone suffice. The equatorial length is fixed. In addition to an exact equivalence we give a finite uniform error estimate. A tube bound, an area bound and three separated physical points give uniform control of its tail without bounds on derivatives of the curvatures or on a material parametrization. Consequently even weak convergence of the signed measures suffices for uniform metric convergence in these charts. This gives a different physical target from the [conjugate boundary area and harmonic area method](./R940-two-harmonic-conjugates-give-a-single-sharp-boundary-test-and-a-uniform-reconstruction-bound-for-arbitrary-marked-disk-metrics.md).

## Class and normalization

Take actual $C^2$ embedded spheres with a horizontal mirror at a simple waist. The upper disk is perpendicular to the mirror along its entire boundary. A physical half-turn about the vertical axis acts there by a half-period shift of arclength. Mark the waist by oriented arclength with one distinguished starting point and total length $L$ common to the disks.

Work with a regular conformal parametrization $X$ of the closed unit disk onto the upper disk, of class $C^2$ up to the boundary, taking $1$ to the start, with the specified boundary orientation and taking $-z$ to the half-turn of $X(z)$. These charts are a hypothesis or part of the construction. The fixed point is at $0$. An orientation preserving conformal automorphism of the disk commuting with negation fixes zero and is a rotation, so the normalization is unique. For a motion take the parametrizations continuous in spatial $C^2$. The material sphere consists of this disk and its reflection across the unit circle. The physical reflection gives the other half.

Write the metric on the disk as $e^{2u}|dz|^2$, and form just the signed measure
$$
              d\mu(z)=K(X(z))e^{2u(z)}\,d^2 z.
$$
Thus these are integrals of physical Gaussian curvature against test functions of two normalized coordinates, with **physical** area. The boundary angle of the conformal chart need not be proportional to arclength. Exact equality of the metrics in these charts automatically identifies arclength from the start. In the approximate version one may use the conformal sphere itself as material, keeping the distinguished point and its antipode at the prescribed marks.

## Exact formula, including the poles and the gluing

Use $s=\log|z|$ and $\theta=\arg z$ near the circle. The cylindrical logarithmic scale is $v=u+s$. At $s=0$, $X_s$ is vertical, so $X_{s\theta}$ is vertical and $v_s=0$ by differentiating $|X_\theta|^2$. It follows that $X_{ss}$ has zero vertical component by differentiating $|X_s|^2$. Thus the reflection $s\mapsto-s$ and physical reflection glue both coordinate derivatives through order two. This proves the asserted regularity of the material sphere and of the motion at the waist. In the exterior chart the logarithmic scale in plane coordinates is $u(1/\bar z)-2\log|z|$.

On the disk $-\Delta u=K e^{2u}$ and $\partial_r u=-1$ at the waist, hence $\mu(\mathbb D)=2\pi$. These identities hold with distributional Laplacian at this regularity. For example the tangent orthonormal frame $e_1=e^{-u}X_x,e_2=e^{-u}X_y$ has connection $\omega=\langle de_1,e_2\rangle=-u_y\,dx+u_x\,dy$. In $d\omega$ the mixed derivatives cancel distributionally and the products of first derivatives give $-K e^{2u}\,dx\wedge dy$ by the two normal components of the frame derivatives in each coordinate direction. This also follows by smoothing the $C^1$ frame components locally in the product rule. Integration to the boundary uses the continuous gradient, for example with radial cutoffs tending to the disk indicator.

Set
$$
 \Phi_\mu(z)=-\frac{1}{2\pi}\int_{\mathbb D}
     \log\!\left(|z-w|\,|1-z\bar w|\right)\,d\mu(w).
$$
Then
$$
 u(z)=\Phi_\mu(z)+\log L-\log\int_0^{2\pi}
                      \exp(\Phi_\mu(e^{i\theta}))\,d\theta. \tag{1}
$$
Indeed the extended logarithmic scale on the plane has negative Laplacian equal to $\mu$ plus its image by $w\mapsto 1/\bar w$. There is no line mass at the waist because of the derivative matching. Those are exactly the sources of $\Phi_\mu$ by the logarithmic fundamental solution. The integrals are continuous, since for an individual chart the density is bounded and the singularities are locally integrable. Also $\Phi_\mu(z)=\Phi_\mu(1/\bar z)-2\log|z|$ by the mass identity and the two factors of the kernel. Thus the difference is bounded harmonic on the plane and constant. The boundary length gives (1).

In particular equality of the measures is equivalent to equality of the whole marked metrics, after allowing any interior registration respecting the marking. For the reverse implication a marked isometry in the two charts is conformal and commutes with the half-turn on the boundary by the arclength marking. This commutation holds on the disk by uniqueness from boundary values. The starting point removes the remaining rotation. The converse uses (1) on both halves. Even moments suffice by symmetry and polynomial approximation.

For two disks let $P=\Phi_{\mu_t}-\Phi_{\mu_0}$. The log of the ratio of boundary normalization integrals lies between the minimum and maximum of $P$ on the boundary. Hence
$$
  \|u_t-u_0\|_\infty\le\operatorname{osc}_{\overline{\mathbb D}} P .
  \tag{2}
$$
The largest relative Gram error on the **closed** material sphere against the initial metric is at most $\exp(2\operatorname{osc}P)-1$. This uses a single fixed metric for every clock. In particular an upper bound $\frac12\log(1+10^{-6})$ for that oscillation suffices for the error requirement. At a long-to-short axis swap, if the half-chord lengths at the marked antipodal pair are $p_0,q_1$, the displacement after either sign of rigid alignment is at least $|p_0-q_1|$ by the chord triangle inequality. This witness does not require a linear arclength clock on the remaining material boundary.

## A uniform bound supplied by the geometry

Assume reach at least $R>0$, total physical area at most $A_*$ and the three points $X(0),X(1),X(-1)$ pairwise separated by at least $a>0$. At the half-turn fixed point the horizontal projection is on the axis, so a lower bound on the horizontal distance of the marked point to that axis suffices for $a$. These are uniform bounds on the actual spheres. One may choose an area budget in advance: a successful common relative error $\epsilon<1$ forces area at most $(1+\epsilon)/(1-\epsilon)$ times the initial area.

For a center $z$ in the closed unit disk extend $X$ to the plane as above and let $A(r)$ be the area of the image of the plane disk of radius $r$ about $z$, $l(r)$ its boundary length. For $0<r\le r_0=1/3$ at least two of the three specified points are on the outside. Put
$$
    l_0=\min(R,a/4),\qquad B=\max(1,A_*/l_0^2),\qquad
    \alpha=(2\pi B)^{-1}.
$$
We claim $A(r)\le B l(r)^2$. This is immediate for $l(r)\ge l_0$. For $l=l(r)<l_0$ span the boundary curve by the Euclidean cone from a point $b$ of that curve. All its radii are at most $l/2$ by the shorter boundary arc. Its parametrized area is at most $l^2/4$ by integrating the product of radius and the linear factor in the angular derivative. Nearest projection back onto the sphere is defined on the cone and has differential norm at most two there: the normal distance is at most $l/2<R/2$, and the two principal curvatures have absolute value at most $1/R$. These familiar reach implications also follow by considering the two normal tangent balls and differentiating the normal offset parametrization.

The projected cone is a disk filling with area at most $l^2$, contained in the ball of radius $l$ about $b$. It misses at least one of the two outside points by their separation. Consequently it covers the interior side of the curve. Indeed, if it missed one interior point too, the curve would contract on the twice punctured sphere with a puncture on each side. This is impossible already on the parameter sphere: the disk boundary has winding number one about the inside point after sending the outside point to infinity. This proves the claim by the area bound for a parametrized filling.

Conformality and Cauchy–Schwarz give $l(r)^2\le2\pi r A'(r)$. Integrating the resulting differential inequality yields
$$
       A(r)\le A_* (r/r_0)^\alpha .
$$
It holds trivially for larger radii too. In particular, with $C=A_* r_0^{-\alpha}/R^2$,
$$
          |\mu|(B(z,r))\le C r^\alpha .                    \tag{3}
$$
For $|z|,|w|\le1$ both kernel distances are at most two and $|1-z\bar w|\ge|z-w|$. Subtract the constant value of each logarithm at distance two. Integration in radial layers gives
$$
 \int \log(2/|z-w|)\,d|\mu|(w)
       \le\int_0^2 C r^{\alpha-1}\,dr=C2^\alpha/\alpha.
$$
For each of the two logarithms the absolute difference between its shifted values at two centers is bounded by the sum of their absolute values. Therefore
$$
 {\rm osc}\,\Phi_\mu\le H=\frac{2C\,2^\alpha}{\pi\alpha},
 \qquad
 \frac{L}{2\pi}e^{-H}\le e^u\le\frac{L}{2\pi}e^H,
 \qquad
 \left|\frac{d\mu}{d^2z}\right|\le
           M=\frac{L^2}{4\pi^2 R^2}e^{2H}.                  \tag{4}
$$
The two-sided metric bound uses the normalization in (1). The constants from reach alone are deliberately coarse. In a calculation one can replace $M$ by any verified upper bound on the absolute density in the actual normalized charts.

## Finite comparison by polynomial moments

Define a real polynomial in the two center coordinates
$$
 T_N(\mu;z)=\frac{1}{4\pi}
    \sum_{k=1}^N\frac1k\int
        \left[(1-|z-w|^2/4)^k+(1-|1-z\bar w|^2/4)^k\right]\,d\mu(w).
$$
Only moments in $w$ through degree $2N$ are needed. Expanding the two logarithms shows that
$$
 \|\Phi_\mu+2\log 2-T_N(\mu)\|_\infty\le 2M/N .              \tag{5}
$$
Indeed both powers are nonnegative and at most $\exp(-k|z-w|^2/4)$, of plane integral $4\pi/k$. Apply this estimate to the absolute measure for the tail and sum $\sum_{k>N}k^{-2}\le1/N$. In particular the signed expansion is legitimate despite the point singularities. The constant comes from the exact mass $2\pi$.

Thus one may use
$$
 \operatorname{osc}P\ \le\
 \operatorname{osc}T_N(\mu_t-\mu_0)+4(M_t+M_0)/N             \tag{6}
$$
in (2), with individual density bounds. If instead the two signed measures are known to agree to small errors on finitely many monomials, propagate those errors in the polynomial on the right before taking the oscillation. The truncation order can be fixed first, uniformly over shapes obeying the same geometric bounds.

In particular, suppose for a sequence of motions these constants are common and for every fixed monomial the signed moment differences from the reference tend to zero uniformly in time. Each fixed polynomial difference in (6) tends to zero uniformly on the disk and in time. Letting $N$ tend to infinity proves uniform metric convergence. The reference may be one fixed actual initial disk throughout, yielding one fixed comparison metric. If initial disks vary, the estimate alone only gives comparisons against their respective initial disks.

The conclusion requires the physical conformal charts and physical moment estimates. It does not infer them from an unregistered total curvature or from signed masses on arbitrary patches. It does not prove the existence of a motion achieving the matching, and the geometric hypotheses used for the uniform tail must themselves be maintained throughout the motion.

## A second finite evaluation without a kernel expansion

In a physical computation one can extract the moments of the actual logarithmic scale modulo one constant by a two-entry rule. Define
$$
 \begin{aligned}
 b &= (2\pi)^{-1}\int_0^{2\pi} u(e^{i\theta})\,d\theta,\qquad h=u-b,\\
 C_{m,k}&=\int z^m |z|^{2k}\,d\mu,\qquad
 V_{m,k}=\int_{\mathbb D} z^m |z|^{2k} h(z)\,d^2z .
 \end{aligned}
$$
For $m\ge0$ and $k\ge1$,
$$
 4k(k+m)V_{m,k-1}=
 \begin{cases}
 2\pi-C_{0,k},&m=0,\\
 (1+2k/m)C_{m,0}-C_{m,k},&m>0 .
 \end{cases}                                               \tag{7}
$$
In fact for $m>0$ the harmonic test gives $\int_0^{2\pi} e^{im\theta}h(e^{i\theta})\,d\theta=C_{m,0}/m$ by integration by parts with $\partial_r h=-1$. For $m=0$ the boundary integral of $h$ is zero. Apply the same Green identity to $z^m |z|^{2k}$, whose Laplacian is $4k(k+m)z^m|z|^{2k-2}$ and outward derivative is $(2k+m)z^m$ at the circle. This gives (7). The formula also yields a consistency test independent of integration of $h$ against flat disk area: compute the two sides respectively from the metric of the coordinate map and from the physical second form. A finite such comparison tests only the modes involved.
