# One fixed material foliation admits two exact convex cones for the entire angular registration and latitude radius

Let a physical annulus carry the positive first form $I$ of its actual immersion. Fix a regular annular coordinate $w$ such that $(w,u)$ is an oriented degree-one cylinder chart, and a positive radial lapse $\lambda(w)$. Consider every oriented lift $\theta(w,u+2\pi)=\theta(w,u)+2\pi$ and every positive function $z(w)=1/p(w)$. At $0<\varepsilon<1$ the two-sided material requirement is
$$
 (1-\varepsilon)g\preceq I\preceq(1+\varepsilon)g,\qquad
 g=\lambda^2dw^2+z^{-2}d\theta^2.                                      \tag{1}
$$
The admissible pairs $(\theta,z)$ form a convex set. It includes finite angular displacements and arbitrary changes of the reciprocal latitude radius. Values and derivatives of both unknowns on true open collars can be imposed by affine constraints. This construction applies at either sign of the actual Gauss curvature.

## The pointwise cones

Write $I=E\,dw^2+2F\,dw\,du+G\,du^2$, $D=EG-F^2>0$, $b=|dw|_I=\sqrt{G/D}$, and orient the Hodge star by $dw\wedge du>0$. Then
$$
 \beta=*dw=(F\,dw+G\,du)/\sqrt D,\qquad
 \xi=b(\theta_w-F\theta_u/G),\qquad \eta=\theta_u/\sqrt G .
$$
The last two entries are the components of $d\theta$ in the physical orthonormal coframe $(dw/b,\beta/b)$. Set $s=\lambda b$, $m=1/(1+\varepsilon)$, $M=1/(1-\varepsilon)$. At every point it is necessary that $m\le s^2\le M$. At an interior value of $s^2$, (1) and positive orientation are equivalent to
$$
 \left\|\left(\frac{\xi}{\sqrt{M-s^2}},\frac{\eta}{\sqrt M}\right)\right\|_2\le z,
 \qquad
 \left\|\left(\sqrt m\,z,\sqrt{\frac m{s^2-m}}\,\xi\right)\right\|_2\le\eta.       \tag{2}
$$
At either endpoint $s^2=m,M$ the conditions are $\xi=0$ and $\sqrt m\,z\le\eta\le\sqrt M\,z$. At $\varepsilon=0$ these reduce everywhere to $s=1$, $\xi=0$, $\eta=z$. In particular the orientation follows from $z>0$ and the lower cone. Integration of $\theta_u>0$ around a full period makes the angular change a global diffeomorphism on each circle, and the prescribed $w$ gives the complete annulus map.

Indeed, the normalized target differential has matrix
$$
 B=\begin{pmatrix}s&0\\ \xi/z&\eta/z\end{pmatrix}.
$$
Inequality (1) bounds both squared singular values of $B$ between $m$ and $M$. Taking the two determinants of $M I_2-BB^T$ and $BB^T-m I_2$ and retaining the orientation yields precisely (2). A zero first diagonal minor in a positive semidefinite $2\times2$ matrix forces its off-diagonal entry to vanish, yielding the endpoint formula. The expressions $\xi,\eta$ are linear in the angular lift and the two cones are convex in $(\xi,\eta,z)$. Every solution of (1) in the fixed foliation and lapse therefore enters the same system.

For a proposed lapse alone the pointwise lower bound is
$$
 \varepsilon\ \ge\ \sup |s^{-2}-1|.
$$
Even if the lapse is free, any one fixed leaf with extreme positive $b^2$ values $l,h$ requires $\varepsilon\ge(h-l)/(h+l)$. Thus a large transverse-speed variation on a true leaf already requires changing the material foliation or the physical position. Applying this test to points from different leaves requires an additional variation enclosure.

Fixing the conformal modulus $T$ imposes the affine equality $\int\lambda z\,dw=T$. The area of the comparison annulus is $2\pi\int\lambda/z\,dw$. An upper area bound is convex in $z$. A sufficient lower bound at a chosen positive $z_0$ follows by replacing $1/z$ with the affine lower tangent $2/z_0-z/z_0^2$. A finite representation may impose the exact positive-radius collar and a full angular period at each radius. Sampling (2) gives finite constraints. Enclosures on all cells, with the true material and geometric derivatives, are required for a uniform conclusion.

## A positive angular lift supplied by the actual foliation

There is also a constructive choice with a single scalar shear. Put $k(w)=2\pi/\int_0^{2\pi}\beta_u(w,v)\,dv$, $y(w)=\int k(w)\,dw$, and define
$$
 I_0(w,u)=\int_0^u k(w)\beta_u(w,v)\,dv,\qquad
 \theta=c(w)+I_0(w,u).
$$
This lift has positive angular derivative and degree one. Write $r=\partial_w I_0-k\beta_w$, $t=(c'+r)/k$, and $\sigma=1/(kb)$. Direct substitution gives
$$
 I=\sigma^2\{dy^2+(d\theta-t\,dy)^2\}.                              \tag{3}
$$
For target $p(y)^2(dy^2+d\theta^2)$ the eigenvalues are $(\sigma/p)^2 d^{\pm2}$, where $d=(\sqrt{4+t^2}+|t|)/2$. In particular, at each given $p$ and $\varepsilon$, put
$$
 d_* =\min\left(\frac{p\sqrt{1+\varepsilon}}{\sigma},
                  \frac{\sigma}{p\sqrt{1-\varepsilon}}\right).
$$
This positive lift attains (1) if $d_*\ge1$ everywhere and there is a scalar $c'(w)$ in the intersection over every point on that leaf of
$$
 [-r-k(d_*-1/d_*),\ -r+k(d_*-1/d_*)].
$$
The lift must also have the required two boundary traces. If only the relative constant phase is prescribed, its integral constraint is $\int c'\,dw=\Delta c+2\pi j$ on one common integer branch. Intersections of intervals give their full attainable integral interval for measurable selections. With smooth inputs and uniform interior slack one can smooth a selection, recover its integral by an interior bump, and retain fixed open collars.

For an exact rotational form with this radial foliation and an orientation-preserving true material angle, $d\theta=(\lambda/p)*dw$. Its period forces $k=\lambda/p$. Then $\sigma=p$ and $r$ is independent of $u$, with $c'=-r$. This also gives a positive angular initializer on a general regular foliation. To glue prescribed angular labels on the hard collars one can blend their positive angular density and $k\beta_u$ with radial weights, each of the two densities having integral $2\pi$. The full cones (2) still apply to that lift, including the transition. If only $C^2$ position is given, the initializer defined by first derivatives need only be $C^1$. On open sets with strict margins its positive density and radial primitive can be approximated in $C^1$ by smooth positive data while retaining already smooth collar data.

The two-cone result tests or fits the metric on the specified physical position. Its principal curvature, ordered normal balls, diameter and material displacement must be read on the actual surface. A simultaneous change of the radial foliation changes $E,F,G$ and gives a new problem. The uniform estimates on the final common reference and the complete time family remain separate requirements.

## The curvature of the same radial target

Let $z=z_0 d$, where $z_0=1/p_0$ and $d$ is positive. Primes below denote $w$ derivatives. Define
$$
 A=d''-\{2(\log z_0)'+(\log\lambda)'\}d'.
$$
The rotational Gauss curvature $K=-p^{-1}\lambda^{-1}(p'/\lambda)'$ satisfies
$$
 \lambda^2(K-K_0)=A/d-2(d'/d)^2.                                   \tag{4}
$$
Consequently a prescribed lower bound $K\ge K_-$ for the new target is equivalent to the affine matrix inequality
$$
 \begin{pmatrix}(K_0-K_-)\lambda^2d+A&\sqrt2\,d'\\
                 \sqrt2\,d'&d\end{pmatrix}\succeq0 .
$$
For an upper bound $K\le K_+$, fix any real field $t_0(w)$. The affine sufficient condition is
$$
 A-4t_0d'+2t_0^2d\le(K_+-K_0)\lambda^2d.
$$
Indeed, the omitted term $2(d'-t_0d)^2/d$ is nonnegative. Taking $t_0=d'_{\rm old}/d_{\rm old}$ gives equality of both the value and the first variation at a chosen positive old field. These true finite-amplitude restrictions on $d$ can be included with (2), the hard collars, and the modulus equality in a single convex calculation. They constrain the target curvature. The spatial second form and the Gauss–Codazzi compatibility of the candidate immersion on this target require their own tests.
