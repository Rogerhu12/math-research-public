# A macroscopic fourfold polar disk with an explicit planar-waist shooting equation

**Proved disk.** There exists an embedded \(C^2\) disk with rotational metric, a regular umbilic pole, a flat rotational annulus through material radius \(1.55\), and ordered surface-normal balls of radius \(.16\) for *every* pair of points on the disk. The Hausdorff distance of its entire image from its rotation by \(\pi/4\) exceeds \(.3208\). This bound leaves more than \(.1085\) additional unnormalized support in \(x-.4z\) for a completion of diameter \(4.4\). The nonaxisymmetric height at a small hole is exactly \(r^4p(r)\cos4\theta\), where \(p\) tends to a number in \((.01366,.01369)\). A finite nonconvex shoulder closing to a planar waist and an exact open-grip replacement still have to be constructed.

## A periodic Darboux solution

Put \(g=E\,dr^2+r^2d\theta^2\) and \(z=h+f\cos4\theta\), with \(a=h', b=f'\). The coefficients of \(1,\cos4\theta,\cos^24\theta\) in the height Darboux determinant give, with \(R=r/E,d=b-f/r,W=Rb-16f\),
\[
 G_0=W^2(r-16f^2/r)-16Ra^2 f^2(16-1/E),\quad
 \gamma=16d^2((Ra)^2-W^2)/G_0 ,
\]
\[
 f'=b,\qquad a'=\{16d^2+\gamma(r-16f^2/r)\}/(Ra),\qquad
 b'=-16d(d+\gamma f)/W,\qquad E'=2E\gamma .
\]
These are obtained by the same coefficient comparison and horizontal Cartan development as [R424](../results/R424-exact-finite-amplitude-analytic-annulus-with-complete-image-gap.md), with azimuthal frequency four. In particular the horizontal metric \(g-dz^2\) is flat, and on each parallel the horizontal tangent turns at the rate
\[
 Y=\frac{1-16(a+bc)(f/r)c/[1-16(f/r)^2(1-c^2)]}
 {\sqrt{E[1-16(f/r)^2(1-c^2)]-(a+bc)^2}},\qquad c=\cos4\theta .
\]
Take \(r=1,\ f=.022,\ b=.121,\ E=3.4\). Select the mean-one root of \(Y\) in the interval of radius \(10^{-47}\) centered at
\(1.573517928122735054622103629335035769640541295276263230090942645\).
At its two endpoints the period residuals lie strictly below and above zero, with absolute value \(>1.7120\,10^{-47}\). The 4096 equidistant values are rigorously enclosed by integer arithmetic. For the trapezoidal alias error use the variable \(4\theta\): in the strip of half-width \(.04\), \(|\sin|,|\cos|<1.001\), \(|a+b c|<1.697\), the radicand stays in the disk centered at \(3.4\) of radius \(<2.92\), and \(|Y|<3\). Expanding in the annulus or shifting the Fourier integrals bounds the alias error by \(6/(e^{.04(4096)}-1)<10^{-63}\). The short-angle Taylor shortcut for the initial mesh rotation uses \(|x|<.01\), whose degree-50 sine and cosine Taylor remainders are \(<2^{-224}\). Fourfold periodicity, integrated yaw \(2\pi\), and cancellation of the developed opposite half periods give full Euclidean monodromy equal to the identity. Horizontal development is taken with the positive \(N_z\) branch. Reflection in both alternating symmetry axes fixes the common center; the two azimuthal material axes separated by \(\pi/4\) are also separated by \(\pi/4\) in the horizontal plane.

## Radial verification and the regular pole

Use \(x=\log r,\ t=r^2,\ p=f/r^4,\ v=rb/f-4,\ H=a/r\), and \(F=r^3p,\ d_0=3+v,\ k=4+v,\ w=k/E-16\). Writing
\[
 G=w^2(1-16F^2)-16tH^2(16-1/E)/E,\qquad
 \Gamma=\frac{16d_0^2}{G}\bigl[(H/E)^2-t^2p^2w^2\bigr],
\]
one obtains
\[
 (\log p)_x=v,\quad
 v_x=\frac{d_0}{-w}\left[\frac{v(8+v)-16(E-1)}E+16t\Gamma\right],
 \quad (\log H)_x=\frac{16d_0^2(1/E-256F^2)}G-1,\quad
 E_x=2t E\Gamma .
\]
Here \(K=\Gamma/E\). The rearranged equation for \(v\) avoids subtraction of order-one terms at the pole. The radial integer source encloses these rational equations with independent variable \(r\) through \(r=.01\); each degree-15 Taylor step first encloses the true solution by a Picard box. On every radial box a partition of the full cosine interval encloses the orthonormal shape matrix using
\[
 N_zL=[a'+b'c-\gamma(a+bc)]/E,\quad
 N_zM=-4(b-f/r)\sin4\theta/(r\sqrt E),\quad
 N_zC=[(a+bc)/E-16(f/r)c]/r.
\]
The maximum absolute row sum bounds its operator norm \(k_*\). The combined outward-rounded bounds are
\[
 K>.41680,\quad N_z>.38109,\quad N_zC>.13834,\quad k_*/N_z<6.19350 .
\]
The yaw numerator exceeds \(.39914\) there. At \(r=.01\) the enclosures imply
\[
 .0136713276<p<.0136713282,\quad .0000617003<v<.0000617695,\quad
 .989716027<H<.989716056,\quad 1.0000979537<E<1.0000979539 .
\]

For \(r\le .01\) use the preliminary box \(.013<p<.0145,\ .97<H<1.02,\ |v|<.002,\ .999<E<1.003\). The period remains one by the flat development; at some angle \(Y=1\). With \(U=16F^2(1-c^2)\), \(Z=r(H+tpkc)\), \(n=1-16 ZFc/(1-U)\), this gives \(E=(n^2+Z^2)/(1-U)\). Here \(|n-1|<.24t^2\) and \(.96999\sqrt t<Z<1.02001\sqrt t\); in particular \(1<E<1+1.05t\). With \(w_0=v-12\), \(|w-w_0|<4.21t\), \(|G-w_0^2|<360t\), \(G>143.8\), and \(.90<\Gamma<1.10\). The equations at \(t=0,E=1\) have
\[
 \lambda(v)=\frac{(3+v)(8+v)}{12-v},\qquad
 \mu(v)=\frac{5(24+3v)}{(12-v)^2},
\]
as coefficients of \(v\) in \(v_x\) and \((\log H)_x\), respectively. The displayed bounds give
\[
 |v_x-\lambda(v)v|<11t,\qquad |(\log H)_x-\mu(v)v|<4t,\qquad
 1.9<\lambda(v)<2.1,\quad |\mu(v)|<1 .
\]
For the second inequality use
\(|16d_0^2(1/E-256F^2)/G-16d_0^2/w_0^2|
 \le (16d_0^2/G)[|1/E-256F^2-1|+|G-w_0^2|/w_0^2]\).
For the first one, equivalently compare \(-16d_0(d_0+t\Gamma)/w-kd_0\) with its \(E=1,t=0\) value.
Backward variation of constants yields \(\sup|v|<.000613\) and
\(\int_{-\infty}^{\log(.01)} |v|\,dx<(.000063+11(.0001)/2)/1.9<.000323\), with the same estimates on every finite segment prior to a first exit. Thus changes of \(\log p,\log H\) are \(<.000323,.000523\), respectively. These strict bounds prevent every first exit and give finite positive pole limits, \(v,v_x,(\log H)_x\to0\). The last convergence follows from the integrable forcing and the positive stable exponent in backward time. In the shape entries \(a'=H[1+(\log H)_x],\ b'=tp[k(3+v)+v_x]\), the tail bounds give \(N_z>.9999,\ N_z C>.969,\ k_*/N_z<1.04\) and positive turning. In particular the pole is umbilic. At every small cut the exact nonconstant height and radial trace are \(r^4p\cos4\theta\) and \(r^3p(4+v)\cos4\theta\). After subtracting angular means, the leading entries of \((L,M,C)\) divided by \(r^2\) tend uniformly to \(12p_*(\cos4\theta,-\sin4\theta,-\cos4\theta)\). Indeed the angular variation of \(N_z\) is \(O(r^4)\), whereas the angular numerators come directly from the three displayed shape formulas.

To see regularity in Cartesian material coordinates, \(z_r/r\to H_*\), \(z_{rr}\to H_*\), while \(r^{-1}z_{r\theta},r^{-2}z_{\theta\theta}\) tend to zero. Consequently \(z\) extends \(C^2\). Also \(E-1=O(r^2),E'=O(r)\). The horizontal metric \(g-dz^2\) extends \(C^1\) with identity value and zero first derivatives at the origin. Its development has bounded first derivatives and Hessian \(O(r)\) by the Cartesian Christoffel formula. The first derivative has a common limit at zero (compare two points by radial and circular paths of length \(O(r)\)); the second derivative extends by zero. Thus the actual disk includes its pole. Each projected parallel has positive turning and index one, and the positive horizontal Jacobian gives nested strictly convex projected regions. Indeed each supporting line has a unique point of tangency and its outward support derivative in \(r\) is positive. The disk is a graph over its outer convex region; \(K>0,C>0\) make its height convex.

## Actual flat extension and support

Use the full-angle shrinking-width analytic transition from [R429](../results/R429-finite-flat-collar-on-the-visible-exact-polar-disk.md) at \(r=1\), decreasing \(E'\) from the positive incoming value to zero, then keep \(E\) constant. Its proof applies since \(C,N_z>0\); in the small layer the limiting shapes at fixed angle range between the initial positive shape and its rank-one \(K=0\) counterpart in the positive-semidefinite ordering. Intrinsic and spatial Cauchy traces thereby glue in \(C^2\). In the zero-width model of the subsequent *finite* shoulder put \(A=a/E,W=b/E-16f,B=4(b-f)/\sqrt E,\ D=A+Wc,\ V=D^2+B^2(1-c^2)\). The outward material null ray has \(\cos\beta=D/\sqrt V\), \(\sin\beta=B\sin(4\theta)/\sqrt V\), with direction derivative in the unfolded cone \(\psi'=1/\sqrt E+4B(Ac+W)/V\). At terminal radius \(R_1=1.55\) let
\[
 \ell=\sqrt E\,(\sqrt{\cos^2\beta+R_1^2-1}-\cos\beta),\qquad
 J_0=\cos\beta,\quad J=J_0+\ell\psi'.
\]
The angular integer program gives, throughout the final parallel, \(J>.34037,\ \cos\beta>.84358,\ N_z>.39429\). Along each intervening ray \(J\) is affine, so all its points are regular. The rank-one curvature is \(k=C J_0/(\cos^2\beta\,J)\), with \(C=D/N_z\) at the initial circle. Its maximum \(k/N_z<5.84929\) over the entire shoulder follows by checking the two endpoints on all rays. Material radial directions remain outward with positive vertical component: their angle change has cosine at least \(1/1.55\), the entry radial upward component is at least \((a-b)/\sqrt E\), and the angular vertical component is bounded by \(.088\). The turning determinant of each projected parallel is therefore positive, as at R429, and the whole extended graph is embedded and convex. The strict margins pass to one actual sufficiently small positive transition width. By the all-ordered-pairs vertical section argument of [R426](../results/R426-two-sided-normal-balls-on-the-entire-exact-polar-disk.md), the entire disk has surface-normal balls of radius \(.16\), since \(6.19350(.16)<1\).

For clarity the quarter-sector tangent turns by the integral of \(Y\) with initial tangent along positive \(y\). Its limiting projected speed is \(\sqrt{1-16f^2(1-c^2)}\). The angular program integrates both horizontal components on the first \(\pi/4\) sector with interval bounds, then uses the two symmetry axes to recover their initial supports. At \(1.55\) the limiting narrow support is in \([1.36880,1.36983]\), the wide support in \([1.64456,1.64530]\), and their correlated lower difference exceeds \(.27474808\). These are complete-image supports by convexity and symmetry. The corresponding terminal heights satisfy \(z_X-z_Y=2f+2(.55)b=.1771\). On either axis, a convex graph achieves its maximum in the direction \(x-\lambda z\) on that axis by averaging opposite transverse points. The function then increases to the rim for \(0<\lambda\le.4\), since the larger final axial slope is \((a+b)/\sqrt{E-(a+b)^2}\), with reciprocal \(>.429\). Thus for \(\lambda=.30,.40\) the normalized whole-image support differences after a \(\pi/4\) rotation exceed \(.31405,.32087\), respectively, in the limit. Each sufficiently small fixed transition has difference \(>.3208\) for the latter direction. The source's compact integral gives \(.6015<h(1)-h(0)<.6041\) after adding the tail \(0<\int_0^{.01}rH\,dr<.000051\).

## Exterior target

Let \(\sigma\) be outgoing meridian arclength and \(d\sigma^2+w^2d\theta^2\) its metric. Use the same orthonormal second form entries \(L,M,C\). For \(C>0\) the full Gauss--Codazzi evolution reads
\[
 w'=u,\quad u'=-wK,\quad L=(K+M^2)/C,\qquad
 M_\sigma=L_\theta/w-2uM/w,\quad C_\sigma=M_\theta/w+u(L-C)/w .
\]
At exit from the flat annulus the angle label changes by
\(\theta_1=\theta_0+\sqrt E\,\delta\), with
\(\delta=\arg(\sqrt E+\ell e^{i\beta})\). The true limiting Cauchy fields in label \(\theta_1\) are
\[
 C=k\cos^2(\beta-\delta),\qquad M=-k\sin(\beta-\delta)\cos(\beta-\delta).
\]
They are not sparse Fourier data. If an actual regular continuation attains \(u=0,M(\cdot)=0\) on one outer parallel, then \(\partial_\theta F_\sigma=ue_\theta+wMN=0\), so the parallel lies in a plane orthogonal to a constant unit \(F_\sigma\), vertical by fourfold symmetry. Reflection about that plane glues the two halves in \(C^2\); the mixed derivative is zero there, and the meridional acceleration and angular second derivatives are tangent to that plane. This statement requires an actual whole-circle trace solution and separate global embedding, support, and reach. An everywhere convex reflected completion cannot supply the desired nonrotational closed image. The supplied floating waist script only sets up this shooting condition.

The integer source files are [the radial kernel](2026-12-06-e68bc6c3-amplitude-fourmode-polar.mjs) and [the angular kernel](2026-12-06-e68bc6c3-amplitude-fourmode-shoulder.mjs), importing the arithmetic of R424. Both kernels use BigInt endpoint tests. Their SHA-256 digests are `00d11da0ce4e99d25c4953f6dbdea11d3b6d84f3ad10a508d841e90953df2d44` (radial) and `341c10e1db4ecd705e193d595bb21de3b137ed4c4a28d9026c45b242beb5198e` (angular). Run each with Node. Decimal bounds asserted in the proof are widened from their enclosure endpoints.
