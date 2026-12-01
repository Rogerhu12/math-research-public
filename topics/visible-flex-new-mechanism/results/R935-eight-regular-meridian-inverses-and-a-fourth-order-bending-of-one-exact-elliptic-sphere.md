# Eight regular meridian inverses and a fourth-order bending of one exact elliptic sphere

Put $S=1-z^2$, $P(z)=\rho(z)^2=(1-z^2)(b+(1-b)z^2)$ on the auxiliary circular meridian. Use the true calibrated threefold ground $b=b_{3,*}$ and the material with $L=(\operatorname{diag}(21/25+q_*,21/25-q_*,1))^{-1/2}$ at the positive zero of the elliptic cubic. Both quantities are defined by their continuum equations. The directed bounds in the previous [elliptic two-phase calculation](R935-higher-polar-wronskians-and-two-independent-elliptic-first-bending-phases.md) apply to these parameters. The fixed metric is induced by the single exact surface $X_L=L X$, with $X=(\rho\cos p,\rho\sin p,z)$. The proof below uses the center-side half of previously stored enclosures. It gives smooth whole-sphere corrections through order four, with uniform error of order five at small load.

## A one-sided exclusion on the interior meridian

For Fourier frequency $k>1$ and even meridian parity let $f$ be a radial component of a homogeneous infinitesimal bending of $X$. The equations and the center condition reduce to
$$
4P^2 f''+(k^2-1)H f=0,\qquad H=2PP''-(P')^2,\qquad f'(0)=0.
$$
The even solution space is one-dimensional at the ordinary point $z=0$. Its continuation to the north pole must satisfy $f=O(S^{(k+1)/2})$ for a smooth homogeneous bending. Indeed the angular displacement is $-f/k$ in the homogeneous system. The horizontal Cartesian mode of order $k+1$ therefore has nonzero constant factor $(1-1/k)f$. A smooth Cartesian field on the polar disk has its $(k+1)$st angular coefficient of order $S^{(k+1)/2}$ or smaller in magnitude. Equivalently, the indicial powers of $1-z$ in the equation for $f$ are $(1+k)/2$ and $(1-k)/2$.

For $0<z<1$, the identity $H'=2PP'''=-48(1-b)zP<0$ holds. At $c=1/\sqrt2$ one has $P''(c)=2b-4<0$ and hence $H(c)<0$. For $c\le z<1$ the differential equation has the form $f''=V(z)f$, $V>0$. If $f(c)f'(c)>0$, after multiplication by a single sign one has $f(c)>0,f'(c)>0$. As long as $f>0$ its derivative strictly increases. It follows by continuation that $f(z)\ge f(c)>0$ all the way toward the pole. This excludes the required regular power, without computing or comparing a solution propagated inward from the pole.

The previously calculated center-side solution is written $f=S^{(k+1)/2}A(v)$, $v=z^2$. At the recorded interior point $v=1/2$, the two output components are $[r,1]$ where $r=A/A_v$. Every division used to change the projective representative had a denominator bounded away from zero. In particular the orientation of the representative is immaterial. At this point
$$
\frac{f'}{f}=2c\big(1/r-(k+1)\big).
$$
Any enclosure $0<r<1/(k+1)$ proves the required sign.

## The eight enclosures already computed

The table lists the two rational endpoints of $r$ from the first center-side attempt for each frequency over the entire stored interval for $b_{3,*}$. All entries below are copied from the original data. Each lower numerator is positive and each upper numerator multiplied by 20 is smaller than its denominator. Thus $0<r<1/20$ simultaneously. The largest $k+1$ is 19.

| Frequency $k$ | Lower endpoint of $r$ | Upper endpoint of $r$ |
| --- | --- | --- |
| 9 | 432160425839638359192158344319431/10384593717069655257060992658440192 | 216080212920557390551045231905199/5192296858534827628530496329220096 |
| 10 | 777195910683691204137546233372193/20769187434139310514121985316880384 | 97149488835817798337621303432005/2596148429267413814265248164610048 |
| 11 | 706084907910892035699321521643839/20769187434139310514121985316880384 | 706084907913966951889756674767229/20769187434139310514121985316880384 |
| 12 | 161732595127714676669971199686133/5192296858534827628530496329220096 | 646930380515151240099171492803981/20769187434139310514121985316880384 |
| 13 | 596942510295610338180169766707351/20769187434139310514121985316880384 | 596942510309662785278116566005881/20769187434139310514121985316880384 |
| 14 | 554139164253295138424828872736079/20769187434139310514121985316880384 | 138534791130408934371904042817731/5192296858534827628530496329220096 |
| 16 | 60582391638114787676441410378739/2596148429267413814265248164610048 | 242329566554534520933831914937961/10384593717069655257060992658440192 |
| 18 | 430677031911420047523122572069493/20769187434139310514121985316880384 | 215338515962588063026147831459787/10384593717069655257060992658440192 |

The source run was [46608818879, job 142508438989](https://github.com/Rogerhu12/math-research-public/actions/runs/46608818879/job/142508438989). Its artifact 15467462605 consists of 7289 bytes with SHA-256 `de1c15fae5668a050995bb2bc3f5889519b7c7b10679078085dfe1b624dafae3`. The read-only step in [46612397759, job 142520676397](https://github.com/Rogerhu12/math-research-public/actions/runs/46612397759/job/142520676397) printed both components of both transports and the Wronskian for each original attempt. For all sixteen attempts the analytic transfer completed. The interval from the pole side straddled zero in both coordinates, and the resulting Wronskian enclosure straddled zero. The one-sided exclusion uses only the enclosed center trajectory together with the monotonicity proved above. It requires no repeat of any quadrature, eigenvalue computation or Taylor propagation.

## Consequences on the exact noncircular material

For clarity the frequencies 5 and 7 here denote $z$-even meridian solutions. In the half-meridian energy form $Q_k(v)=\int(|v'|^2-(k^2-1)(\rho''/\rho)v^2)$ the earlier [frequency-eight one-point bound](R935-elliptic-horizontal-sections-and-the-threefold-cubic-of-a-closed-material.md) gives strict positivity on a codimension-one subspace for every $k\le8$ with $(k^2-1)M<1$. For $k=4,5,6,7,8$ the true threefold ground belongs to the common energy form domain and gives $Q_k(a_3)=(1-(k^2-1)/8)\int |a_3'|^2<0$. Hence the first eigenvalue is negative and the second is positive in the even space. For $k=2$, $Q_2=(3/8)Q_3+(5/8)\int|v'|^2$ is strictly coercive there. This establishes the low-frequency inverses without appealing to a meridian-odd tilt calculation.

For the two reflection-symmetric choices of phase, the true cubic work vanishes at the same positive $q_*$. The angular frequency three compatibility condition at third order is exactly that work. All higher cubic channels $9,11,13$ and quartic channels $10,12,14,16,18$ have now been excluded from the regular homogeneous spectrum. Frequency three is absent in the fourth-order forcing. Frequency one admits a twice integrated particular modulo rigid motions, and the zero harmonic is solved by a meridian primitive. On the remaining channels the regular boundary inverse is available. More explicitly, subtract the smooth local particular at each polar disk as in the linked two-phase result, invert on the regular even meridian energy domain against the resulting compactly supported forcing, and add the polar fields back. Analyticity at the ordinary meridian and the regular polar extension give smooth global Cartesian coefficients. Fix the homogeneous parts by the reflection-compatible gauge in the two-phase result.

In each phase this constructs $W_1=V,W_2,W_3,W_4$ for which
$$
Y_t=L X+L^{-T}\sum_{j=1}^4t^jW_j,\qquad
\sup_M\big\|g^{-1/2}(dY_t^\top dY_t-g)g^{-1/2}\big\|_{\rm op}\le C|t|^5
$$
on a neighborhood of $0$, with one unchanged $g=d(LX)^\top d(LX)$. Indeed all coefficients through degree four in the exact Gram polynomial vanish and the remaining coefficient fields are smooth on the compact sphere. The interval for the true cubic root and the strict middle reach margin are the ones certified in the original parameter job. Embedding and the strict reach-to-diameter inequality persist on a sufficiently short segment by the previously proved compact $C^2$ stability estimate. The changing image can be checked directly by a centered volume moment. Write the positive threefold meridian ground as $a(z)>0$. Its real velocity has cylindrical components
$
a\cos(3p-\alpha),\qquad -\frac a3\sin(3p-\alpha),\qquad
c\cos(3p-\alpha),\qquad
c=-\frac{8\rho'a+\rho a'}9 .
$
Here $\alpha=0$ or $\pi/2$. Let $\ell(x)=(L^{-1}x)_1+i(L^{-1}x)_2$ and $I(t)=\int_{\Omega_t}\ell(x-\bar x_t)^3\,dx$, where $\bar x_t$ is the volume centroid. At the centrally symmetric middle the whole centered cubic tensor vanishes. Also $\int_{\Omega_0}\ell(x)^2\,dx=0$ by the circular auxiliary domain, so differentiating the centering does not add a term. The outward area vector before applying $L$ is $\rho(e_r-\rho'e_z)\,dp\,dz$. Pairing it with $P V$ shows that the traceless $q$ terms have only frequencies one and five and integrate to zero against $e^{3ip}$. Consequently, one integration by parts gives
$
I'(0)=\pi\det L\,e^{i\alpha}
 \int_{-1}^1 a\rho^4
 \left(\sigma+\frac{(\rho')^2}{3}-\frac{\rho\rho''}{9}\right)\,dz .
$
The endpoint term $\rho^5\rho'a$ vanishes by its regular polar orders. Since
$\rho\rho''=P''/2-(P')^2/(4P)\le 1-2b<1$ and $\sigma=21/25>1/9$, the integrand is strictly positive in the interior. Thus the centered cubic tensor becomes nonzero in either phase. Every rigid image, including an improper one, of the middle still has zero tensor, which proves a changing unlabelled image on a short segment.

 The first material speed is nonrigid. In particular its distance from the finite-dimensional space of Euclidean Killing fields along $LX$ is positive in the uniform norm. The aligned label displacement has a positive first-order coefficient: any rigid approximation with $O(t)$ error is $O(t)$ from the identity on four affinely independent labels, and dividing a convergent subsequence of its isometry parameters by $t$ gives a Killing field at the limit. The coefficient is the distance to that space by the matching rigid upper estimate. The improper component stays a positive distance from the identity on those four fixed labels.

The small-load interval and $C$ furnished by this argument are existential. The required macroscopic material displacement relative to the same actual initial diameter, uniform metric convergence at that displacement, and reach on a path to it remain open. The finite three-dimensional continuations at observed nonzero loads retain their own tensor hashes, costs and measured discrepancies.

## All phases of the two-dimensional first-speed space

The same construction works for each complex first amplitude $w=|w|e^{i\alpha}$, with a common material tensor. In the circular auxiliary frame the two complex components of the first velocity have weights $+3,-3$. The fixed ambient matrix $L^{-1}L^{-T}$ in this frame has weights $0,+2,-2$. Use the rotation-equivariant, real linear meridian inverse on each sine and cosine copy, with the usual rigid and ground normalizations. It exists through the required channels by the preceding proof. A term of the complex cubic work at frequency $+3$ then has first-amplitude weight $3j$, $j=-3,-1,1,3$, and matrix weight $2h$, $|h|\le2$. The equation $3j+2h=3$ has only $j=1,h=0$. The cubic work is therefore a single scalar multiple of $|w|^2w$. Reflection in a principal horizontal axis makes that scalar real, and its value vanishes at the calibrated $q_*$. This proves compatibility for all $w$ at once. At degree four the angular indices remain even and the null frequency three cannot occur.

There can now be a zero-harmonic mixed forcing, because a general first phase need not preserve the original reflection plane. In addition to the usual axisymmetric radial and vertical primitive, its angular component $q_0(z)e_p$ satisfies $\rho q_0'-\rho'q_0=D_0$. After subtracting local smooth particular fields at both poles, $D_0$ has compact support in the meridian interior. Integrating $(q_0/\rho)'=D_0/\rho^2$ gives a field equal to a constant multiple of $\rho e_p$ near each end. Each such tail is an axial rigid-rotation field and extends smoothly over its respective pole. There is no prescribed relative endpoint rotation. The other real harmonics use the same signed inverses already proved. Thus the smooth coefficients depend homogeneously and polynomially on the real and imaginary parts of $w$ at each order through four. The uniform fifth-order Gram remainder may be chosen uniform over $|w|=1$ by compactness. The centered moment computation above gives the same strictly positive real factor times $e^{i\alpha}$ in every phase. This yields genuine image change for every nonzero first velocity in the plane.
