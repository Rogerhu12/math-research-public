# A weighted RMS scalar test recovers the complete physical metric on a sphere

Let \(g\) be a fixed smooth metric on \(S^2\), and let \(u_t>0\) be a continuous path in spatial \(C^6\). Write
\[
 r=\sqrt{2u},\quad b=\sqrt{2u-|du|_g^2}>0,\qquad h=r^{-2}(g-dr^2),
 \qquad F=\det_g(g-\nabla_g^2u)-K_g b^2.
\]
Assume \(h_0\) has curvature one. This holds when \(g\) is the metric of an actual initial star-shaped embedding and \(u_0\) is its squared distance from the star center divided by two. Define a price entirely in the original material coordinates by
\[
 \delta_2^2=\frac1{4\pi}\int_{S^2} \frac{r^5}{b^7} F^2\,dA_g .
\]
**If \(\delta_2\le 5.8\,10^{-7}\) at every time, there are actual closed, embedded radial spheres with radius \(r_t\) on the original labels, continuous into spatial \(C^2\), whose relative Gram error against this same \(g\) is \(<9.801\,10^{-7}\) everywhere.** The initial embedding is recovered up to its center and an orthogonal map. This test allows arbitrary signs of \(K_g\) and \(K_h\), including on the material return disk. It also applies with no symmetry. The true thickness test below uses additional first-derivative control.

The [squared-radius equation and even inverse](./R940-a-squared-radius-equation-with-an-explicit-even-inverse-returning-the-physical-closed-spheres.md) give \(K_h-1=-r^4F/b^4\). The area formula \(dA_h=b r^{-3}dA_g\) gives the displayed price. For \(p>2\) use
\[
 \delta_p^p=(4\pi)^{-1}\int r^{4p-3} b^{1-4p}|F|^p\,dA_g.
\]
Both are the respective \(L^p(dA_h/(4\pi))\) norms of \(K_h-1\).

## Centering and an explicit estimate

Choose a centered conformal spherical coordinate \(n\colon M\longrightarrow S^2\). In this coordinate \(h=e^{2w}\sigma\), where \(\sigma\) is the unit round metric and \(\int n e^{2w}\,dA_\sigma=0\). Existence of initial conformal coordinates and continuous choices along smooth metric paths also follow by the [two-pole Green construction](./R940C-a-bipolar-Green-function-for-the-two-spatial-directions-of-a-closed-material-sphere.md). Its logarithmic singular parts can be regularized in local isothermal charts chosen continuously by the Dirichlet harmonic coordinate and its conjugate. On compact time subintervals these charts and the global zero-mean regular Poisson solve depend continuously in the spatial norms used for \(C^2\) position. The conjugate phase can be set in one regular chart. Centering changes this coordinate by a Möbius map. Centered effective uniformization and stability in a nearly round setting are studied by [Klainerman and Szeftel](https://arxiv.org/abs/1912.12195) and [Le](https://arxiv.org/abs/2305.16005).

For the continuity needed here, one can obtain the centering boost by minimizing \(\int\log(a+c\cdot n)\,dA_h\) on \(a^2-|c|^2=1,\ a>0\). On any unit-speed hyperbolic line the integrand has second derivative \(1-[(a'+c'\cdot n)/(a+c\cdot n)]^2\), positive except possibly in two spherical directions. The functional is proper. For boost length \(d\), \(a+c\cdot n\ge e^d(1+\widehat c\cdot n)/2\), and the negative logarithm of the last factor has bounded integral uniformly in \(\widehat c\) for bounded spherical densities. These arguments are locally uniform in time. The unique minimizer varies continuously. Differentiating in its three tangent boost directions gives the components of the transformed first moment: in a Lorentz frame based there the coordinate numerator is the spatial part of the transformed null vector \((1,n)\), and the time component is \(a+c\cdot n\). Spatial rotation is the remaining freedom. The initial round metric has \(w_0=0\), since in an isometric round chart the unique minimizing boost is zero. The function \(\|w_t\|_\infty\) is continuous without choosing rotational gauges.

Use normalized round measure \(d\mu=dA_\sigma/(4\pi)\), and denote the degree-one spherical projection by \(P_1\). On its orthogonal complement the round inverse \(T=(\Delta_\sigma+2)^{-1}(I-P_1)\) obeys
\[
 \|T\|_{L^2(d\mu)\to L^\infty}\le C_*=\sqrt{19/27}.
\]
Indeed the addition formula gives the squared norm of its evaluation functional as \(1/4+\sum_{\ell\ge2}(2\ell+1)/[(\ell-1)(\ell+2)]^2\). The summand equals \(((\ell-1)^{-2}-(\ell+2)^{-2})/3\). The kernel converges as an \(L^2\) function at each evaluation point. The kernel of \(P_1\) is \(3 n\cdot n'\) against \(d\mu\), giving \(L^\infty\) operator norm \(3/2\).

At a time when \(\|w\|_\infty=A\), set \(H=e^{2A}-1-2A\). Centering gives \(2P_1w=-P_1(e^{2w}-1-2w)\). The curvature equation is
\[
 (\Delta_\sigma+2)w=-(K_h-1)e^{2w}-(e^{2w}-1-2w).
\]
In normalized round \(L^2\) the first term has norm at most \(e^A\delta_2\), because \(e^{2w}d\mu=dA_h/(4\pi)\). Consequently
\[
 A\ \le\ C_*(e^A\delta_2+H)+\tfrac34 H .
\]
For \(A=4.9\,10^{-7}\) the right side is \(<4.866\,10^{-7}\). The first time reaching \(A\) is therefore excluded. The same test with any smaller \(A\) whose displayed inequality fails applies to a refinement with the same \(g\). In particular, if the uniform-in-time RMS price tends to zero and each path starts with a round angular metric, the physical Gram errors tend to zero.

The embedding \(X=r n\) is smooth and radial over the whole sphere. Its metric on the original labels is exactly \(dr^2+e^{-2w}(g-dr^2)\). The largest absolute relative error at a point is \(|e^{-2w}-1|\), since a tangent annihilating \(dr\) attains it. Thus its uniform value is at most \(e^{2A}-1<9.801\,10^{-7}\).

## Thickness, the two spindle marks, and image separation

For any \(p>2\) and \(q=p/(p-1)\) the same solution satisfies
\[
 |dw|_h\le e^A
 \left[\frac{\pi q/2}{\sin(\pi q/2)}\right]^{1/q}
 \left[e^{(2-2/p)A}\delta_p+e^{2A}-1\right].
\]
Indeed \(\Delta_\sigma w=1-K_he^{2w}\). The magnitude of the differentiated round Poisson kernel against \(d\mu\) is \(\cot(\theta/2)\), with \(\theta\) the spherical distance to the evaluation point. Its \(q\)-th moment is \(\int_0^1 t^{-q/2}(1-t)^{q/2}\,dt\), giving the stated bracket before the \(q\)-th root. Subtracting the constant mode in the Poisson inversion has no gradient. This gives a bound on the actual first derivative needed in the physical Christoffel symbols. For the recovered metric \(G=dr^2+e^{-2w}(g-dr^2)\) compute \(\tilde b^2=2u-|du|^2_G\) and \(\mathrm{II}=(G-\nabla_G^2u)/\tilde b\) in outward-positive convention. As in the [global radial tube bound](./R940-the-regular-polar-covariant-second-jet-and-radial-support-control-the-complete-frozen-spheres-normal-tube.md), \(\tilde b\ge R\) and \(-G/R\le\mathrm{II}\le G/R\) guarantee reach at least \(R\). Every open offset then has a nonsingular radial projection with positive support. Its radial length increases strictly with offset on each ray.

Suppose in addition that \(g,u_t\) share the material equatorial reflection and on the inclined spindle core agree with the true unit round metric and \(u=|X_a|^2/2\). For the equatorial material interval \([-S,S]\) the radius there is \(r=a\), and the \(h\)-arclength element is \(ds/a\). Centering makes any isometry of \(h\) a round isometry in \(n\)-coordinates, by uniqueness up to rotation, with the analogous orientation reversal for the reflection. Its fixed circle is therefore a round great circle. The developed direction along the interval has one sign of angular speed \(e^{-w}/a\). Hence
\[
 \left|\ |X(S)-X(-S)|-2a|\sin(S/a)|\ \right|\le 2S(e^A-1).
\]
The true initial chord is \(2\sin S\). This gives a registered material displacement of at least \(\sin S-a|\sin(S/a)|-S(e^A-1)\) using the two actual marks. For \(a=.66\) it exceeds .6378 at \(S=1.70\), and .65809 at \(S=\arccos(-.157)\). Image change has its own direct test: the volume of the radial body is \(3^{-1}\int r^3 e^{-2w}\,dA_h\), so the two intervals obtained by replacing \(e^{-2w}\) by \([e^{-2A},e^{2A}]\) certify noncongruence if disjoint. An approximate reconstruction need not fix the entire prescribed hard disk point by point. The chord bound accounts for that distinction.

On the spindle input the static comparison can itself be chosen from one actual initial radial field \(X_0=e^f n_0\) on the round material sphere, with \(f=0\) on the full prescribed core. Thus there is one common scalar \(f\) and one varying scalar \(u_t\) on the complete domain. The estimate prices the weighted square integral on every full disk and returns actual positions. The required small residual, quantitative recovered curvature and volume separation on the macroscopic input still require proof.
