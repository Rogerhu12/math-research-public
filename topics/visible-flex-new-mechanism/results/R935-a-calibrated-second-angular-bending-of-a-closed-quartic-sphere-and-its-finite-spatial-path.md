# A closed quartic with a calibrated second angular bending and a finite material path

Write $z\in[-1,1]$, $p\in\mathbb R/2\pi\mathbb Z$, $b\in[1/16,1]$, $U=b+(1-b)z^2$, $P=(1-z^2)U$ and $\rho=\sqrt P$. Take the entire regular closed surface $X=(\rho\cos p,\rho\sin p,z)$. The two poles have their ordinary smooth disk coordinates. The quartic equation $x^2+y^2=P(z)$ is regular there since $P'(\pm1)=\mp2$. The initial diameter is exactly two: $P+z^2=1-(1-b)(1-z^2)^2$, and the poles realize the diameter. In the polar coordinate $z=\cos s$ the embedding uses $\sin s\sqrt U$ and $\cos s$. Its full fixed metric is $g_b=(1+\rho'^2)\,dz^2+P\,dp^2$ away from the poles, extended by the embedding to the two polar disks.

## A sign crossing for the lowest twofold spatial velocity

Cohn-Vossen's angular separation concerns an infinitesimal bending. At frequency $m=2$, seek
$$
 V=a(z)\cos(2p)e_r-\tfrac12a(z)\sin(2p)e_p+c(z)\cos(2p)e_z.
$$
The $pp$, $zp$, $zz$ equations $\operatorname{sym}(dX^\top dV)=0$ give the displayed azimuthal component, then $c=-(\rho a'+3\rho'a)/4$ and $c'=-\rho'a'$. Their remaining equation is exactly $\rho a''+3\rho''a=0$. The rigid velocities have angular orders zero and one in this moving cylindrical frame. The original theory already distinguishes this separation from higher-order or finite existence. [Cohn-Vossen (1930)](https://doi.org/10.1007/BF01782336), [Sabitov (2014)](https://doi.org/10.1070/SM2014v205n12ABEH004440).

On $H^1_0(-1,1)$ consider the lowest Rayleigh value of
$$
 {\cal Q}_b(a)=\int_{-1}^1 \left(a'^2-3\frac{\rho''}{\rho}a^2\right)dz .
$$
Indeed $\rho''/\rho=-(1-z^2)^{-2}+b(1-b)/U^2-2(1-b)z^2/[(1-z^2)U]$. The inverse-square term is positive in the energy and is controlled on this domain by the one-dimensional Hardy inequality. The remaining singular term in the energy is nonnegative and grows at most as $1/(1-|z|)$. The remaining bounded negative coefficient is uniformly bounded on the closed $b$ interval. The forms are closed, coercive after a common $L^2$ shift, and continuous in $b$ in the common form norm. Compactness into $L^2$ and the variational principle give continuous lowest eigenvalue. At $b=1$ the lowest value is strictly positive. At $b=1/16$ the test $a=1-z^2$ gives on the positive half
$$
 \int_0^1\left(\frac{46}5-2z^2-\frac{256}{5(1+15z^2)^2}\right)dz
 =\frac{104}{15}-\frac{128}{5\sqrt{15}}\arctan\sqrt{15}<0 .
$$
Here $\sqrt{15}>1+\sqrt2$, $\arctan\sqrt{15}>3\pi/8$, $\sqrt{15}<4$, and $\pi>3$. Therefore a lowest-eigenvalue zero exists in $(1/16,1)$. One precise selection bisects an interval with negative and positive lowest eigenvalues at its left and right endpoints, retaining the sign change and taking an exact zero if encountered. The limit is $b_*$. At a zero the positive normalized eigenfunction is even by uniqueness of the positive ground state. Positivity in the interior follows also by nonnegative minimization and ODE uniqueness at an interior zero. Its simplicity follows by the constant Wronskian and the regular endpoint behavior.

The two indicial exponents at each endpoint are $3/2,-1/2$. Frobenius at each regular singular point gives the larger-exponent solution $(1\mp z)^{3/2}$ times an analytic nonvanishing function. A second independent solution is obtained by reduction of order and has leading exponent $-1/2$. The form domain therefore selects precisely the first one. In particular $a=(1-z^2)^{3/2}A(z)$ for a real analytic $A$ on the closed interval. Its horizontal components have frequencies one and three, both multiplied by the cubic polar radius and smooth factors. The vertical component is $(1-z^2)$ times a smooth factor times $\cos2p$. These expressions extend smoothly across both ordinary disk charts. Thus $V$ is a genuine nonrigid velocity of the entire closed sphere.

## An image change measured without marks

Let $J=\int_\Omega(x^2-y^2)\,dV$ for the enclosed body. At the original surface its derivative along the preceding velocity is
$$
 J'=\pi\int_{-1}^1\rho^3(a-\rho'c)\,dz
 =\pi\int_{-1}^1\rho^3(1-P''/8)a\,dz>0 .
$$
The first equality follows from the outward area element $\rho(e_r-\rho'e_z)$. Integration by parts in the term $\rho^4\rho'a'/4$ gives the second equality, with zero endpoint term. Here $P''=2(1-2b)-12(1-b)z^2\le2$. The initial center of mass is zero. Centering the moment tensor does not change this first derivative. Its horizontal $2\times2$ block at time zero is scalar, and its mixed vertical moments vanish. The first variation of that block under any infinitesimal rigid motion is zero. More explicitly, if the third eigenvalue is distinct, the derivatives of the eigenvalues in the double eigenspace are the eigenvalues of the horizontal restriction, which cannot both vanish because $J'>0$. If all three initial eigenvalues coincide the full symmetric derivative cannot vanish either. It follows that sufficiently small nonzero times of any $C^1$ path starting with this velocity change the inertia eigenvalue multiset and hence give strictly positive image discrepancy, even after allowing reflections. This statement includes the simple linear motion but gives it no finite isometry. Its metric is exactly $g_{b_*}+t^2dV^\top dV$.

## Every ordered initial rolling-ball test in two meridian variables

For source height $z$, target height $w$, and their bearing difference $\alpha$, put $Y=\sqrt{P(z)P(w)}\cos\alpha$, $\delta=w-z$, and $g=\sqrt{4P(z)+P'(z)^2}$. The unnormalized normal is $(2\rho e_r,-P')$. The square chord is $P(z)+P(w)-2Y+\delta^2$ and the normal numerator is $2Y-2P(z)-P'(z)\delta$. Both ordered inequalities $|2\tau(2Y-2P(z)-P'(z)\delta)|\le g|d|^2$ are affine in $Y$ after choosing the sign. The whole bearing range is decided by its two endpoints, with a source at either pole included. An equivalent form is useful to avoid diagonal losses. With $A=1-2b-(1-b)(3z^2+2zw+w^2)$, the normal numerator is $-\lvert d_h\rvert^2+A\delta^2$. For $\delta\ne0$ the ratio after dividing the numerator and denominator by $\delta^2$ is $|u-A|/(u+1)$, $u=|d_h|^2/\delta^2$. Its maximum for $u$ at or above its minimum is bounded by the larger of one and its value at the minimum. At equal bearing that minimum equals
$$
 u_{\min}=\frac{\{(z+w)[1-2b-(1-b)(z^2+w^2)]\}^2}{(\sqrt{P(z)}+\sqrt{P(w)})^2}.
$$
Equal-height chords have ratio one before division by $g$. In particular a strict lower enclosure for $g-2\tau$ and the separated or divided bound verify every ordered pair. The code may use these inequalities to certify a frozen binary $b$ or a whole bracket of $b$ by outward rational subdivision. A remaining interval is reported as pending. Strict satisfaction for a slightly larger $\tau$ gives an open $C^2$ margin. For a given regular closed embedded surface the two-sided tangent-ball formula bounds reach. Later spatial candidates require their own rolling tests.

## Actual finite bodies and the material reference

The public calculation calibrates two successive even Galerkin families in $a=(1-z^2)^{3/2}A$, freezes the finer binary parameter once, and records its exact hexadecimal representation and a hash of the whole metric definition. The continuum parameter $b_*$ is defined by the sign crossing above. A finite root of the numerical matrices is a separate reproducible input. Its velocity is read on independent quadrature and polar chart labels. The finite position starts at exactly $X_b$ with the corresponding physical three Gram entries; a twofold seed and full three-dimensional smooth scalar polynomial corrections are applied to the position itself. Both signed loading directions, ordered normal-ball partners, principal curvatures, inertia data and both components of rigid material registration are measured on actual positions. A finite nonzero residual in any such step remains recorded. The first spatial segment retains a nonzero linear multiple of the seed and turns on its Cartesian correction quadratically in the load. Its derivative with respect to load therefore has the proved moment splitting whenever the stored polynomial is certified positive. A smooth time clock through stored knots supplies a common physical path. The degree-four Gram Bernstein coefficients bound the first segment at each prescribed material label. The Gram of any later affine segment is an exact convex interpolation of its endpoint Grams minus $t(1-t)d(\Delta X)^\top d(\Delta X)$. This permits time subdivision without assuming that the intermediate metrics equal either endpoint. Full spatial covering, all-time reach, and refinement of the same metric to solver accuracy are independent requirements.
