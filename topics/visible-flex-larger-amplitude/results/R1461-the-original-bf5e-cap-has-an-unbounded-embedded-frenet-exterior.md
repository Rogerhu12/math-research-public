# R1461 — The complete original bf5e polar cap has an unbounded embedded Frenet exterior

**已证明 / proved, 2026-12-09, Astra-larger-6b811939-20261207.** The actual R293/R298 polar cap, with its original nonround bf5e rim and full Frenet continuation, extends to every native radius $r\ge R$ as one embedded graph over the horizontal plane. Its cone Jacobian stays above $.560$, its original support stays above $1.182390$, and its horizontal normal component is below $.178$. This supplies arbitrary receiving radii on that same physical cap. It does not construct a connecting shoulder or a new closed solution.

## 1. Exact historical object and inherited inputs

The complete independent 128-control input is
[the original joint-full72-axis-return.json](../../visible-flex-held-10pct/scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/keep-shared-shoulder/joint-full72-axis-return.json),
Git blob7495004dc5de6fb997c3d194d0a11fac1e899d1c. Its canonical scientific SHA256 is bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9. The hexadecimal coefficients are used as exact binary rationals.

We use the already proved complete results:

- [R291, Original high-mode common response](../../visible-flex-held-10pct/results/R291-original-high-mode-common-response.md), including its original bf5e conical bounds.
- [R293, The complete bf5e cap below the original tolerance](../../visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md).
- [R295, Full-circle original developable terminal series](../../visible-flex-held-10pct/results/R295-full-circle-original-developable-terminal-series.md), for the actual complete-angle Frenet formulas and branch.
- [R298, The complete bf5e marked closed family](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md), for the original physical cap geometry.

Their immutable proof blobs are respectively ca50d56e3234f2417f46008908f010d2e41683d2,8a6e858c5495beb8ca7fb6b13fbadef4328d675f,fea0a5119d4487d19b88172e6e38b3aab27bf820,f3871fa7f74ef066d31f2d7b1e3b850b37bc88b9. We do not rerun or replace those budgets.

Set
$$R=\frac{5314247560297185}{18014398509481984},\quad
W=\frac{2304076008151647}{36028797018963968},\quad S=\sqrt{1+W^2}.$$
In the capward proper coordinate, $r_s=-1/S$. The exterior's exact metric is $ds^2+r^2dq^2$. The original complete cap keeps its certified relative metric error at most $5.21965\times10^{-12}$; we do not relabel that bound as exact equality. The same whole-rim Cartesian two-jet is retained, as in [R1415](R1415-full-rim-height-return-and-the-positive-cap-curvature-disk.md).

At the original certified native circle $r=.62$, the historical bounds include
$$J(r=.62)>.769549,\qquad |\kappa_{\rm cone}|<.400457.$$
The original polar part has $X\cdot\nu>1.182390$, $z>0$, horizontal radius below $.297$, and principal absolute curvatures below $3.283270$. Here $\nu$ is the outward, upward-pointing normal. The actual R295 nondegenerate branch is used throughout.

## 2. The complete angular inverse persists for every radius

Use R295's real generator parameter $\theta_0$ and its smooth periodic coefficient $b(\theta_0)$. With
$$u=\sqrt{1+(1-R^2/r^2)b^2}\ge1,\qquad
D(\theta_0)=\frac{S b_{\theta_0}}{1+b^2},$$
the full angular Jacobian is
$$J=1+D(\theta_0)\left(1-\frac{R}{ru}\right). \tag{1}$$
At an angle with $D<0$, the bracket at $r=.62$ is at least $1-R/.62$. Its published lower Jacobian therefore implies
$$D>-\frac{1-.769549}{1-R/.62}>-.440.$$
For all $r\ge R$ the bracket in (1) lies in $[0,1)$. Hence
$$J>.560 \quad\hbox{for every }r\ge R. \tag{2}$$
Angles with $D\ge0$ instead give $J\ge1$. The periodic map has degree one, inherited from the original rim, so (2) gives a unique smooth full-circle inverse at every finite radius. No circular replacement of the nonround rim is made.

## 3. Curvature and support along the true generators

Let $\kappa_{\rm cone}(R,\theta_0)$ denote the nonzero principal curvature of the actual developable at its original rim. The R295 trace formula simplifies to
$$
\frac{\kappa_{\rm cone}(r,\theta_0)}
     {\kappa_{\rm cone}(R,\theta_0)}
 =\frac{R}{rJu}. \tag{3}
$$
In particular the trace numerator's factor $(u^2+v_0^2)/u$ equals $(1+b^2)/u$, which accounts for the extra $u$ in (3). For $r\ge.62$, (2) gives
$$\frac{R}{rJu}<.850.$$
More generally,
$rJu=(1+D)\sqrt{(1+b^2)r^2-b^2R^2}-DR.$
Since $D>-.440$, this denominator increases strictly with $r$. Thus the magnitude of the nonzero curvature decreases strictly along each original generator. The original $r=R$ whole-cap bound gives $|\kappa_{\rm cone}|<3.283270$ everywhere; the certified circle at $.62$ gives the stronger $|\kappa_{\rm cone}|<.400457$ for every $r\ge.62$. The second principal curvature is zero. These conclusions require no interpretation of a recorded endpoint value as a bound for preceding circles.

The physical unit normal is constant on each genuine straight generator, and the generator direction is tangent to its plane. Thus $X\cdot\nu$ is constant along it. The original support bound consequently remains valid on the entire exterior:
$$X\cdot\nu>1.182390. \tag{4}$$

## 4. A quantitative normal bound from all original Fourier coefficients

The pure integer kernel [bf5e_infinite_cone_check.js](../scripts/bf5e_infinite_cone_check.js) uses 200 fixed binary places. It reads all supplied Fourier coefficients, subtracts $R(\cos\theta,\sin\theta,0)$ from the horizontal curve, and takes the complete coefficient absolute sums for derivative orders $0,1,2$.

The following strict upper bounds, in millionths, are certified:

| Component | Order 0 | Order 1 | Order 2 |
|---|---:|---:|---:|
| $x$ remainder | 101 | 152 | 304 |
| $y$ remainder | 157 | 237 | 482 |
| $z$ oscillation | 2474 | 4981 | 10116 |

The constant vertical placement is separate from the oscillation. For the raw curve $\gamma$, the horizontal first and second derivative errors are therefore below $.000290$ and $.000580$. The complete sums imply
$$.294710<|\gamma'|<.295340,\quad
|\gamma''|<.295760,\quad
|\gamma'_z|<.005,\quad|\gamma''_z|<.0102.$$
Its Frenet curvature is below $3.406$. If $B_f$ is the raw Frenet binormal, then
$$
|(B_f)_h|\le
\frac{.005(R+.000580)+.0102(R+.000290)}
 {R^2-R(.000290+.000580)-.000290\cdot.000580}<.052. \tag{5}
$$
The denominator bounds the positive axial component of $\gamma'\times\gamma''$.

Let $\mu$ be the exact mean raw speed. Then $.294710<\mu<.295340$. In the actual R295 normal decomposition the principal-normal coefficient has absolute value
$$\sqrt{1-(S\mu\kappa)^{-2}}<.126.$$
Reality and the nonzero branch are inherited from the original conical certificate; the upper bound follows directly from the just stated upper bounds for $S,\mu,\kappa$. Combining it with (5) gives
$$|\nu_h|<.126+.052=.178<.180. \tag{6}$$
The normal is constant on each straight generator, so (6) holds on the whole exterior. The adjusted physical rim's vertical oscillation about its raw-angle mean is below
$$\frac{R}{.294710}(.002474)<.0026. \tag{7}$$

All nine coefficient sums and the scalar integer comparisons were completed in the original 200-bit calculation; no scientific rerun is made for registration. Its complete independent input and exact kernel are retained. From this topic directory, reproduce with:

~~~sh
node scripts/bf5e_infinite_cone_check.js ../visible-flex-held-10pct/scripts/resume_980f70e5/parameters/common-lobatto48-raw128-r64-full/keep-shared-shoulder/joint-full72-axis-return.json
~~~

Kernel SHA256: b3d2980f5b2394d2bc8dd22c8dd1e5d3072a8d4d6c08df52da68d1decce3b54e. The kernel also retains its original ancillary finite-placement comparisons; no numerical profile, mesh or fitted control array is added to this topic.

## 5. Global graph and embeddedness

On the original cap, $z>0$, $X\cdot\nu>1.182390$ and $|X_h|<.297$ force $\nu_z>0$: otherwise $X\cdot\nu\le|X_h|$. Compactness makes this positive bound uniform. On the exterior, the original upward normal stays constant along every generator, and (6) is stronger still.

Include the whole original polar disk. The combined cap and infinite exterior is a connected surface without boundary, topologically a plane. Horizontal projection is a local diffeomorphism everywhere because $\nu_z>0$. It is proper. Indeed the generator formula has the form
$$X=X_R+S t(A_0+bT),\qquad
t^2(1+b^2)=r^2-R^2-2Rt,\qquad0\le t\le r,$$
where $A_0,T$ are orthonormal. Its displacement length tends to infinity uniformly as $r\to\infty$. A vector in a plane whose unit normal has vertical component at least $\eta>0$ has horizontal projection of length at least $\eta$ times its own length. The bounded original rim cannot cancel this uniform divergence.

A proper local diffeomorphism into the plane is open and closed, hence surjective, and is a covering map. Its connected source covers a simply connected target, so it is a global diffeomorphism. This proves that the actual entire surface is a graph and that every finite subcap and receiving circle embeds. The argument uses the full polar cap; an annulus with boundary alone would not justify this covering conclusion.

## 6. Finite receiving-radius bounds and their scope

After a similarity of scale $\sigma>0$, place the rim's mean axial height at $z_0$. For any native cutoff $\rho\ge R$, the true material radial curves have length $\sigma S(\rho-R)$. Equations (6)–(7) give, throughout the exterior portion,
$$|X_h|\le\sigma[.297+S(\rho-R)],$$
$$|z|\le|z_0|+\sigma[.0026+.180S(\rho-R)].$$
The second inequality uses that every tangent unit vector has vertical component at most $|\nu_h|$. These are genuine whole-circle, continuous bounds. The polar interior keeps its own original geometry under that same similarity and translation; its radius must be counted separately.

The result enlarges the available physical receiving circle while preserving the original cap, its exact conical metric and its literal interface. The missing shoulder, whole-body diameter, closed normal tube, all-time material map and full common metric remain unpaid.
