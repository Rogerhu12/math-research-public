# Both waist radii and arbitrary finite planar waist data are locally free

**Proved.** In the planar negative waist case of the [actual static variation theorem](./R940-finite-observations-can-be-varied-on-actual-rotational-metric-spheres-near-either-negative-waist.md), place the waist in its own plane with the two material reflection axes as coordinate axes and their intersection as origin. Let physical material angle $\theta$ increase from the positive first axis and let $R_0$ denote the waist length divided by $2\pi$. The two positive axis intercepts $a,b$ can be prescribed **independently** near their actual values on genuine neighboring closed rotational-metric spheres of the same waist length. This holds even if the optical derivative vanishes on every fixed-metric belt variation.

More generally choose any finite set of distinct material angles in the open quadrant. One may simultaneously prescribe

* both coordinates of each corresponding point, in addition to $a,b$,
* at each of those interior angles, the normal angle and any finite jet of that angle in $\theta$,
* at both axis endpoints, any finite number of odd derivatives of the normal angle.

All values are in a neighborhood of the given ones, with the angular lift fixed. In particular one may prescribe curvature and its permitted derivatives at all these points, using the ordinary arclength coordinate. No other local test on the waist is needed. Strict tube margins persist by taking the neighborhood small. For a nonstationary optical row the entire negative region has exactly the original intrinsic metric, and all intrinsic changes can be put in arbitrarily small polar disks. For a stationary row there can be the one extra profile term starting at second order as in the cited theorem.

## First varying the direction along the waist

The waist is a plane geodesic, with strictly nonzero curvature by the chosen signed chart and simple closed by hypothesis. It is strictly convex. The two meridian reflections act by perpendicular line reflections in its plane. Use its outward normal angle $\psi$, with $\psi(0)=0$ and $\psi(\pi/2)=\pi/2$. The unit tangent is $(-\sin\psi,\cos\psi)$. Set $c=\pi/2$. With $R_0$ held fixed the positions are
$$
          X_1(\theta)=R_0\int_\theta^c \sin\psi\,du,\qquad
          X_2(\theta)=R_0\int_0^\theta \cos\psi\,du .                    \tag{1}
$$
Here the integrands use the angle at $u$. In particular $a=X_1(0)$ and $b=X_2(c)$.

Use arbitrary smooth variations $v=\delta\psi$ odd across both axes. They extend with period $\pi$. The angular second form entry at the waist in material coordinates, up to a fixed normal sign, is $R_0\psi'(\theta)$. Hence the initial geometric data on the computational seam are
$$
           p_A(z)=\pm\frac{R_0\theta_z^2}{s(l,z)}v'(\theta(z)),\qquad
           q_A(z)=0 .
$$
These satisfy the physical period of the [backward test](./R940-one-backward-propagation-from-the-parabolic-circle-tests-the-entire-negative-waist.md). Indeed its planar weight is $\pm s/(R_0\theta_z)$, giving zero integral by periodicity of $v$. Propagation and development in that proof thus give a smooth mirror-even infinitesimal isometry of the closed negative belt. In the symmetric placement the resulting waist variation is the one from (1), since the tangent rotation has derivative $v'$ and the two axes fix the initial angle and translations. No variation of assignment is included in the physical tensor change.

The optical row on this space of $v$ is a smooth integral
$$
                          \int_0^c W(\theta)v'(\theta)\,d\theta
                       = -\int_0^c W'(\theta)v(\theta)\,d\theta           \tag{2}
$$
for a weight $W$ even across both axes. Indeed substitute the initial data into (5) of the backward test, change to material angle and sum over the axis images. In particular $W'(0)=W'(c)=0$. The boundary terms vanish as $v$ is odd at each end.

## Independence on the kernel of the optical row

Suppose a real combination of the asserted coordinate and angle differentials vanishes on the kernel of (2). On all the variations it therefore equals a scalar multiple of (2), including the case when (2) is zero. On the open quadrant the angle-jet differentials at a point are values of $v$ and its derivatives, whereas the position differentials are integrals against bounded densities. Thus the interior jet coefficients must all be zero. For example one can test on shrinking cutoffs of the Taylor monomials centered at the point whose sole nonzero tested derivative there is one. The integrals tend to zero.

By (1) the remaining density from the coordinate terms on each subinterval is
$$
                R_0\left(A\cos\psi(\theta)-B\sin\psi(\theta)\right),
$$
with constant $A,B$ on that subinterval. A first coordinate at an interior point contributes to $A$ only on its right, a second coordinate to $B$ only on its left. At each interior point this density and its first derivative must have the same limits on both sides by (2). The two linear equations on the jumps have determinant of absolute value $\psi'(\theta)>0$ after dividing out $R_0$. Thus neither coefficient jumps and all the interior coordinate coefficients vanish. The two endpoint intercepts remain. At $0$ the equality with a multiple of $W'$ now gives $A=0$, and at $c$ it gives $B=0$. Finally odd Taylor monomials times even cutoffs at each axis separately test its permitted derivatives, so the endpoint jet coefficients also vanish. This proves joint surjectivity on the optical kernel.

## Integration on the actual sphere

Use the actual static variation theorem with sufficiently high finite norms for the observations. Positions and angles in the prescribed frame are smooth observations near the given embedding. For instance the two oriented lines and their origin can be constructed by the two pairs of antipodal marked intercepts, and the lifted normal angle by the nonzero tangent and continuity. In the stationary case the transverse profile of the [turn construction](./R940-a-radial-metric-direction-transverse-to-the-optical-row-at-a-stationary-waist.md) may be required to satisfy $f(0)=0$. In its approximation step subtract the constant value of the approximating even polynomial at zero before the final cutoff. This tends to zero and does not change its second derivative at the turn. The perturbed profile $R+\beta f$ then leaves $R_0$ fixed exactly. All other changed metric terms are away from the waist. Finite-dimensional inversion in the cited theorem now prescribes the asserted values.

For example one may increase $a$ and decrease $b$ by the same small amount while keeping any prescribed finite subset of the above interior data and the endpoint curvature jets at their starting values. The corresponding quarter-shift marked lower bound $|a-b|$ follows already by comparing the two opposite first-axis labels. This increases the absolute difference when $a\ge b$. The argument does not bound the change in the entire sphere's diameter or provide a lower bound on the available increment, and it does not assert continuation to the required ratio.
