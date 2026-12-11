# R1926. Planar clock bands without a circular boundary and cubic departure from an oval waist

**Proved for $C^2$ immersions, including freely tilting section planes.** Consider a connected material band $I\times S^1$ with
$$
             g=ds^2+\rho(s)^2dq^2,\qquad \rho>0 ,
$$
where $q$ has period $2\pi$. Suppose every latitude of a $C^2$ isometric immersion is an embedded planar curve. Its plane may depend on $s$. Then either all latitudes are circles with the same axis, or the entire band is a right cylinder with one fixed planar cross section. The latter may be noncircular. In particular a static shoulder whose intrinsic circle action joins a noncircular planar orbit to a circular orbit must have a **nonempty open interval of nonplanar orbits**. No sign, nonvanishing order or analyticity hypothesis on the Gaussian curvature is used.

The case with one circular boundary, including moving planes, was already proved in [R1057](R1057-an-exact-registered-annulus-between-tilted-circles-must-have-a-nonplanar-angular-curve.md). Here no section is prescribed and no complete convex section is needed. The local calculation even excludes tilting on an open angular patch with $\rho'\ne0$. The last section gives a quantitative nonplanarity law when only **one** turning orbit is planar.

## Intrinsic phase coordinates

This applies when a band moves by an intrinsic circle action followed by an ambient rotation. On any regular interval of orbits take the periodic orbit parameter $q$ and a transverse coordinate $u$. Invariance gives metric coefficients $E,f,G$ depending on $u$ only. Replacing $q$ by $q+\int f/G\,du$ and using $ds=\sqrt{E-f^2/G}\,du$ gives the form above, without changing the orbits. For a $C^2$ parameterization these changes are $C^2$. We only assume the regularity of $\rho$ given by the metric, initially $C^1$.

## A local obstruction to tilting

Write $P$ for the immersion and use an oriented orthonormal frame $e_1,e_2$ in the moving plane with unit normal $N$. Locally the plane is $C^2$ in $s$, by choosing three noncollinear marked points on each section. Rotate the frame within the plane so
$$
            e_i'=b_i N,\qquad N'=-b_1 e_1-b_2 e_2 .
$$
This chooses a frame with no in-plane rotation and $b$ is $C^1$. One may take an origin $O(s)$ in the plane with $O'$ perpendicular to it. For example if the plane is $N\cdot X=d$, solve $O'=(d'-N'\cdot O)N$ with the initial point in the initial plane.

On an angular chart let $T=P_q/\rho$, let $n$ be the planar normal such that in moving coordinates $n=(\cos\alpha,\sin\alpha)$ and $T=(-\sin\alpha,\cos\alpha)$. Write $P_s=v n+wN$ with $v^2+w^2=1$. The identity $(P_s)_q\cdot T=\rho'$ yields
$$
               v\alpha_q=\rho' .
$$
On any interval where $k=\rho'/\rho\ne0$ we have $v\ne0$ and may use $\alpha$ in place of $q$ locally. In that chart
$$
       P_\alpha=(v/k)T,\qquad
       w_\alpha=(v/k)b\cdot T .
$$
The second relation follows by differentiating $N\cdot P_q=0$ in $s$. Here $w$ is unchanged by adding a tangential term to the $s$ derivative.

Take a $C^1$ lift $v=\cos\beta,w=\sin\beta$ on a small rectangle. Thus
$$
       \beta_\alpha=(b/k)\cdot T,\qquad
       \beta=C(s)+B(s)\cdot n,\qquad B=b/k .
$$
Both $C,B$ are $C^1$, by evaluating the angle at three fixed values of $\alpha$ giving an invertible system. If $b$ were nonzero at some point of the interval, a nonzero component of $B$ there would imply that $k$ too is $C^1$ nearby. Work on that smaller rectangle.

The planar support coordinate $h=(P-O)\cdot n$ obeys
$$
                   h_s=v,\qquad h+h_{\alpha\alpha}=v/k .
$$
Indeed the derivative at fixed $\alpha$ differs from the original one by a multiple of $T$ and the derivative of $n$ at fixed $\alpha$ is normal to the plane. Also $h_\alpha=(P-O)\cdot T$. Hence $\partial_s(v/k)=v+v_{\alpha\alpha}$. This interchange of derivatives is valid first in distributions, with both resulting expressions continuous. Substitution and $\beta_{\alpha\alpha}=-(\beta-C)$ give
$$
 \big(\beta_s+k(\beta-C)\big)\sin\beta
       +\big(k'/k+k(1-\beta_\alpha^2)\big)\cos\beta=0 .              \tag{1}
$$

For a fixed such $s$, both parenthesized coefficients are Laurent polynomials in $z=\exp(i\alpha)$. Since $B\ne0$ is real, $\beta$ is a Laurent polynomial with a genuine pole at zero. Writing (1) in exponentials would express $\exp(2i\beta)$ as a rational function on an arc, unless both coefficients vanish identically. By analytic continuation this is impossible, since the exponential has an essential singularity at zero. But $\beta_\alpha^2$ has nonzero second harmonic, so the second coefficient cannot vanish. This contradiction proves $b=0$ wherever $\rho'\ne0$.

In those intervals $w$ depends only on $s$, so the nonzero $v$ also does. Then $\alpha_q=\rho'/v$ is constant on each orbit. Embeddedness forces a single turn. Each section is a circle. The center has no in-plane velocity since both the plane velocity and the normal speed are constant along the circle, and $P_s\cdot T=0$ rules out time-dependent material rotation in the fixed plane coordinates.

## Zero derivative intervals and arbitrary closed transition sets

On a latitude with $\rho'=0$, choose an arc of nonzero planar curvature. Such an arc exists on every regular closed planar curve. There $v=0$, $w=\pm1$ with fixed sign. Differentiating the plane equation shows that $w$ is affine in the planar position with gradient $b$. A nonconstant affine function cannot be constant on a curved arc, hence $b=0$ and $w$ is the same sign on the entire orbit. Thus $P_s$ is a constant normal on that orbit. This includes sections with straight subarcs.

We now know that the planes are parallel on the entire band. On each open interval of $\rho'=0$ the cross section is translated unchanged along the plane normal. If there is a noncircular section, noncircularity is open by continuity and closedness of circles among these regular sections. On its maximal open interval of noncircularity all sections must therefore be translations of one fixed curve. An endpoint within the band would have the same translated noncircular section, a contradiction. Hence the whole band is a cylinder in this case.

Otherwise all sections are circles. Their centers are $C^1$, for example by averaging the positions over $q$. The centers have zero horizontal derivative at every $s$ by the two preceding arguments, including on arbitrary closed zero sets of $\rho'$. This yields a common axis. Finally, planarity itself is closed under limits of the sections, by taking limits of the normals, so any necessary nonplanar section persists on an open interval.

The argument addresses the static common-metric shoulder for a continuous material clock. It does not prohibit an orbit family whose spatial sections actually leave moving planes. Merely tilting or translating planar curves in a spatial reconstruction cannot realize that shoulder.

## Cubic departure from a noncircular geodesic oval

Drop all planarity assumptions except at $s=0$. Assume $\rho'(0)=0$, $K(0)\ne0$ and the orbit $P(0,q)=\gamma(q)$ is a strictly convex noncircular planar oval with positive curvature $\kappa(q)$. Let $d(s)$ be its successor's least maximum Euclidean distance to any plane, allowing both translation and tilt. For $s\downarrow0$,
$$
   d(s)=\frac{K(0)^2s^3}{6}\,
         \operatorname{dist}_{C^0}\left(\kappa^{-2},
                  \operatorname{span}\{1,\gamma_1,\gamma_2\}\right)+o(s^3).
$$
Here $\gamma_1,\gamma_2$ are orthonormal coordinates in the initial plane. The coefficient is **strictly positive**, so every sufficiently close successor must be nonplanar. The statement holds for the opposite side with $|s|^3$. For a centrally symmetric oval the distance factor equals $(\max\kappa^{-2}-\min\kappa^{-2})/2$ by averaging opposite points.

Indeed the initial planar curvature is nonzero and the orbit is geodesic, so $P_s(0,q)$ is a constant unit normal $e$ to the orbit plane. The mixed second form vanishes by taking its angular derivative. The normal curvature of the orbit has absolute value $\kappa$. The Gauss equation therefore yields $|P_{ss}(0,q)|^2=K(0)^2/\kappa(q)^2$, since the transverse lines are unit geodesics. The $C^2$ Taylor estimate for $P_s$ is uniform in $q$. Now use the unit-speed identity
$$
    e\cdot P_s=1-\tfrac12 |P_s-e|^2
$$
and integrate. With the initial plane at height zero this gives
$$
    e\cdot P=s-\tfrac16 s^3 K(0)^2/\kappa^2+o(s^3),
    \qquad P_{\rm horizontal}=\gamma+O(s^2).
$$
No third spatial derivatives were assumed. Planes of height $s$ plus an affine function of the horizontal coordinates times $s^3$ give the upper bound. Conversely take planes attaining the optimum or within $o(s^3)$, thus at distance $O(s^3)$. Evaluate differences at three fixed noncollinear marked points. Their limiting horizontal differences span the plane, so the horizontal part of the unit plane normal is $O(s^3)$. After fixing the sign, the vertical component is $1+O(s^6)$ and the constant term differs from the height $s$ by $O(s^3)$. Substitution in the uniform expansion proves the lower bound.

Finally, if $\kappa^{-2}=a+v\cdot\gamma$ were affine, the same affine function would be positive on the closed bounded convex region $\Omega$ enclosed by the oval. With $\nu$ the outward planar normal and $dl$ arclength,
$$
 0=\int_{\partial\Omega}\kappa\nu\,dl
  =-\tfrac12 v\int_\Omega (a+v\cdot X)^{-3/2}\,dX .
$$
The first equality integrates the derivative of the unit tangent and the second is the divergence theorem. Thus $v=0$, forcing a circle. The finite-dimensional subspace in the formula is closed, so a noncircular oval has a positive coefficient. This test is for nonzero initial $K$. At the end of an exactly cylindrical strip with a $C^2$ join that coefficient vanishes, and the cubic estimate alone does not decide the subsequent motion.
