# Every simple essential boundary of a nonaxisymmetric radial minimal annulus meets asymptotic directions

The genuine nonaxisymmetric minimal annulus now used as a negative-curvature patch has an interface obstruction that survives arbitrary wiggling of a simple boundary. The obstruction is to treating an entire boundary as a uniformly noncharacteristic Cauchy curve. It does not exclude a full boundary-value construction or a different initial surface.

## The explicit annulus and its Hopf differential

Use the Weierstrass data
\[
 g(z)=z^m,\qquad \omega=c z^{-k-1}\,dz,\qquad c>0,
\]
on \(\mathbb C^*\), where \(m,k\) are positive integers, \(0<k<2m\), and \(k\ne m\). The real part of
\[
 \int \left((1-g^2)/2,\ i(1+g^2)/2,\ g\right)\omega
\]
has single-valued real coordinates: the three primitive exponents are \(-k,2m-k,m-k\), all nonzero. In particular, no logarithmic period is being silently discarded in the nonaxisymmetric case.

With \(z=\rho e^{iu}\), its metric is radial, with conformal factor
\[
 \Lambda(\rho)=\frac c2\rho^{-k-1}(1+\rho^{2m}).
\]
The tangent bundle has a global material Cartesian frame on \(\mathbb C^*\). In that frame the complex trace-free second form, equivalently the Hopf quadratic differential, is
\[
 Q(z)\,dz^2=C z^{m-k-2}\,dz^2,\qquad C\ne0.                  \tag{1}
\]
For the stated standard normalization \(C=-cm/2\); the winding argument only uses that it is a fixed nonzero constant. The second form on a real tangent \(v\) is \(2\operatorname{Re}(Q(z)v^2)\), up to simultaneously reversing the chosen unit normal. Minimality makes the mean trace zero. The Gauss curvature is strictly negative for every \(0<\rho<\infty\).

The patch under current study has \(m=4,k=1\):
\[
 X_h=-\frac c2(\overline z^{-1}+z^7/7),\qquad
 X_z=\frac c3\operatorname{Re}z^3,\qquad Q=-2cz\,dz^2 .
\]
Its coordinate latitude has
\[
 II(\partial_u,\partial_u)=4c\rho^3\cos3u
\]
with the displayed normal orientation. These six zero directions are not a peculiarity of choosing a circular interface.

## Every simple essential interface has the same obstruction

Let \(\Gamma:S^1\to\mathbb C^*\) be any regular \(C^2\) simple closed curve that is essential in the annulus, with counterclockwise orientation. Thus its winding about zero is one. The turning tangent theorem for a regular simple plane curve gives
\[
 \deg(\Gamma'/|\Gamma'|)=1.
\]
Since neither \(Q(\Gamma)\) nor \(\Gamma'\) vanishes, the complex function
\[
 q_\Gamma(t)=Q(\Gamma(t))\,\Gamma'(t)^2
\]
is continuous and never zero. Its winding is
\[
 \deg(q_\Gamma/|q_\Gamma|)
 =(m-k-2)\deg(\Gamma/|\Gamma|)
       +2\deg(\Gamma'/|\Gamma'|)
 =m-k .                                                     \tag{2}
\]
Reversing the curve reverses the degree and leaves its absolute value unchanged.

If a continuous circle-valued function has nonzero degree \(d\), every prescribed phase has at least \(|d|\) distinct preimages. One elementary way to see this is to lift its argument to a real continuous function with net increment \(2\pi d\), then use the intermediate value theorem at \(|d|\) successive levels, choosing the initial parameter away from that phase. Apply this separately to the phases \(i\) and \(-i\). They have disjoint preimage sets. Hence
\[
 \boxed{\quad
 \#\{t:II(\Gamma',\Gamma')=0\}\ \ge\ 2|m-k| .
 \quad}                                                     \tag{3}
\]
If the zero set is infinite, the assertion is understood literally as this finite lower bound; no assumption of simple zeros is needed.

For \(m=4,k=1\), **every simple essential closed interface has at least six asymptotic tangencies**. A radially wavy circle, a non-star-shaped Jordan curve, or a change of angular registration does not remove them.

## Consequence for a global Cauchy extension

An interface at which the normal-curvature coefficient \(II(\Gamma',\Gamma')\) vanishes cannot be treated by the usual uniformly noncharacteristic Cauchy theorem for the corresponding scalar isometric-embedding equation. Formula (3) rules out fixing that issue merely by moving the simple interface within this same strictly negative-curvature minimal patch.

This statement does not assert that no continuation exists. A full boundary-value solution, a correct treatment of characteristic points, a patch with different winding, or a genuinely different transition may work. It identifies exactly what a claimed whole-interface continuation would have to address.


## A three-harmonic taper is forced back onto the same minimal power law

There is also a direct algebraic warning for a proposed transition that merely damps the explicit Fourier coefficients. Consider real functions on a meridian interval, with \(A,B>0\), and
\[
 X_h(s,u)=-A(s)e^{iu}-B(s)e^{inu},\qquad
 X_z(s,u)=h(s)+C(s)\cos(ju),\qquad n=2j+1,\quad j\ge1 .
\]
Assume its entire first metric is independent of \(u\). This assumption concerns this fixed-phase ansatz; arbitrary additional harmonics or a moving spatial frame are not included.

The \(\cos(2ju)\) coefficient of \(|X_u|^2\) is
\(2nAB-j^2C^2/2\), hence
\[
 C^2=4nAB/j^2>0.                                             \tag{4}
\]
The two sine coefficients of \(X_s\cdot X_u\) are
\[
 -jh'C,\qquad AB'-nA'B-jCC'/2.
\]
They both vanish. Thus \(h'=0\). Differentiating (4) and substituting in the second coefficient gives
\[
 AB'+nA'B=0,\qquad
 \boxed{\,B A^n=\hbox{one positive constant}.\,}               \tag{5}
\]
It follows that \(C\) is a nonzero constant times \(A^{-j}\). The remaining nonconstant coefficient of \(|X_s|^2\) is
\(2A'B'+(C')^2/2\); it vanishes automatically by (4)--(5).
If \(A'=0\), the other derivatives \(B',C',h'\) also vanish, so the map would not be immersed there. A regular member therefore only reparameterizes the same power-law profile. These are exactly the corresponding Weierstrass power laws, allowing a constant positive factor in \(g_W\).

In particular, at a finite positive horizontal radius it is impossible to taper \(B\) and \(C\) smoothly to zero while keeping this three-harmonic ansatz and an angularly independent metric. The invariant in (5) would have to change from positive to zero. This excludes that particular inexpensive gluing prescription; it does not exclude a genuine transition with additional angular components or a different geometric construction.

## A second obstruction to reaching this patch by an exact flex of the old radial donor

Fix one material annulus with a strictly negative Gaussian curvature on an essential loop, and consider a family of \(C^2\) exact isometric immersions continuous in the \(C^2\) topology. Along that loop their complex trace-free second forms never vanish: an umbilic would have \(K=H^2\ge0\), contrary to the fixed negative intrinsic curvature. Therefore the degree of the normalized trace-free form in any one fixed material frame is unchanged through the family.

For a surface of revolution with this radial metric, the meridian and latitude are principal directions, so the trace-free form in the fixed radial orthonormal frame is a nonzero real function of the meridian alone. It has angular winding zero. For the minimal patch (1), that same radial-frame expression has angular phase \((m-k)u\), and winding \(m-k\). In the \(m=4,k=1\) case these are zero and three.

Thus an exact \(C^2\)-continuous isometric movie whose initial member is the old rotational donor cannot reach this nonaxisymmetric minimal patch on that fixed negative-curvature material band. This does not depend on how large the time interval or the allowed displacement is. It does not use a nonzero time derivative of the movie.

This is **not** an exclusion of taking the minimal patch itself as part of a genuinely new initial surface. It does mean that the old local inverse-function deformation of a rotational donor cannot simply be asserted to continue to it. If principal winding changes across a spatial transition in a newly designed surface, that transition must contain zeros of the trace-free second form. Such a zero is an actual umbilic; on a zero-Gauss-curvature station it must be a truly flat second form. A positive-curvature transition may instead contain nonflat umbilics. Merely writing a smooth radial interpolation of the first metric does not construct these required spatial events.

All degree statements here concern exact fixed metrics. A small \(C^0\) discrepancy of pullback metrics alone gives no control of their Gaussian curvatures and does not justify transferring this invariant to an approximate numerical candidate.
