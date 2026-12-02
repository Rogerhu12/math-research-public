# An exact equatorial Gauss repair using a tangential second jet

**Proved.** The actual closed co-rotating waist with input `efd135564447985747a10f379d8add68095672b5ca86d47de148ddc9fd35765a` admits a physical $C^2$ position correction, supported at its outer equator, for which **the Gaussian curvature at every longitude of that circle equals the intrinsic Gaussian curvature of its own rotational mean metric at that circle**. The equatorial position and full first jet stay unchanged. Thus the original material triangle lower bound $24492080440112357101617/125000000000000000000000$ survives. This is one compatibility condition along an entire circle. The fixed-metric and global normal-tube conditions are still open for this new physical field.

Use $V,U,A,M,L=X_v,X_u,X_{vv},X_{vu},X_{uu}$ as in [the polynomial physical repair](2026-12-02-2f975-structure-gauss-and-physical-equator-repair.md). Write $e=|V|^2$, $f=V\cdot U$, $g=|U|^2$, $d=eg-f^2$, $E=\langle e\rangle$, $G=\langle g\rangle$ and $G'=2\langle U\cdot M\rangle$. The physical Gaussian curvature is $k$, the Gaussian curvature of the angular-mean metric is $c$, and $n$ is either consistent unit normal. All quantities on the right below are evaluated on the original efd13556 outer equator. Let
$$
 N=n\cdot L,\quad h_1=V\cdot L+\frac{G'}{2E}e,\qquad h_2=U\cdot L+\frac{G'}{2E}f,
 \qquad D_h=\langle h_1^2+h_2^2\rangle.
$$
The following is a single explicit change to the equatorial $X_{vv}$, in physical Cartesian coordinates:
$$
 W=\frac{(c-k)d}{N}n-
   \frac{\langle(c-k)d\rangle}{D_h}(h_1 V+h_2 U).
$$
There is no limiting parameter in its definition. The first summand makes the physical curvature equal to $c$ at every longitude, since $\delta k=(n\cdot W)N/d$. A tangential summand has no contribution to that numerator. The mean curvature *of the metric* changes by the linear functional
$$
 EG\,\delta c=\left\langle \left(L+\frac{G'}{2E}V\right)\cdot W\right\rangle.
$$
The normal summand contributes $\langle(c-k)d\rangle$ to the right, the second summand contributes its negative, and neither calculation has a nonlinear remainder. Consequently $k_{\rm new}=c_{\rm new}=c$ identically along the equator. The longitude functions are smooth: the unmarked circle is entirely on the finite trigonometric outer chart and the denominators do not vanish. The corrections commute with the threefold and reflection actions since the normal term is independent of the consistent normal sign and the second term is built by tangent contractions. The native waist coordinate $q$ has a nonzero constant equatorial $|q_v|$ at fixed chart. Taking $\Delta X(v,u)=b(q)W(u)/q_v(1/2)^2$ with the specific three-control spline from the polynomial repair produces that second jet. Compose the same rotating physical angular convention at all times. Both sides use the same arclength coordinate and common Cartesian position data, so the correction matches at the equator through order two. Its compact support misses the four static marks.

## Full-circle nondegeneracy on the actual input

The [directed equatorial test](../scripts/2f975-structure-equator-functional-gates.py) reads the actual efd field, computes all true midpoint radial spline controls, uses $q=1/2$ exactly, and bounds their first derivative by the directed full meridian arclength $3.2119902379<L_0<3.2119902927$. The exact shooting equation sets the outer $P(1)=0$, and the original outward root interval supplies the remaining native height coefficient. In the upper native meridian orientation, with 4096 equidistant full-circle nodes and 4096 base arclength divisions, the full-circle bounds were
$$
  -11.522605 < (V\times U)\cdot L < -2.849365,\qquad
  1.1616939\,10^{-7}<D_h<1.1779144\,10^{-7}.
$$
The orientation used in the numerical position observer may flip the first scalar’s sign; neither gate depends on that sign. For $Z=(V\times U)\cdot L$ the degree is at most 273 in Cartesian components. If $a=\tfrac12(273\pi/4096)^2$, the second derivative Bernstein bound at each extremum yields $\|Z\|_\infty\le \max_j |Z(u_j)|/(1-a)$ and encloses the global signed minimum and maximum by their nodal extrema plus $a\|Z\|_\infty$. Directed $\pi<22/7$ suffices for that allowance. The nonzero scalar triple product ensures both regular tangents and $N\ne0$ everywhere. The full-circle average $D_h$ integrates trigonometric polynomials of degree at most 364 exactly in real arithmetic; the program encloses the floating evaluation and total sum outward. Hence the displayed positive lower bound belongs to the complete mathematical average, not to one selected azimuth, and justifies division.

## Conditioning and size of the physical change

**Numerical evidence.** Choosing an unknown target $c_*$ but using only a normal change would require
$$
 (c_*-c)\big(EG-\langle d\rangle\big)=\langle(c-k)d\rangle .
$$
Evaluate its denominator as $\langle f^2-(e-E)(g-G)\rangle$ to avoid subtracting nearly equal order-one numbers. The retained efd input gave $-7.18453\,10^{-12}$; its numerator was $-1.45661\,10^{-8}$. The normal-only target was about $2028.07$, with required second-jet peak $24911.77$. These are numerical evaluations, not a certified lower bound against every normal construction. They explain why the extra tangential jet in the formula matters for this source.

The [size and geometry evaluator](../scripts/2f975-structure-equator-exact-function.py) computes the closed formula at two full-circle resolutions, 2048 and 4096, and applies its Fourier representation to the original fourth off-ring site set (731 by 123 plus endpoints). At 4096, the physical normal component had peak $4.003\cdot10^{-6}$, the tangential component $.000235530$ and the combined second-jet increment $.000235534$. The angular function actually multiplied by $b(q)$ has observed order-0, 1 and 2 maxima respectively $.000406900,.01338451,.79360647$. These are sampled size estimates. They are distinguished from the directed nondegeneracy proof above. The unrepaired ring of this efd parent already had $k$ within approximately $3.3\,10^{-7}$ of $c$. After the functional correction its $k_{\rm new}=c_{\rm new}$ is exact in the continuum by the identity, independent of the sampling resolution.

The fourth-layout free-mean Gram peak was 1016.91871 ppm and maximum sampled absolute principal curvature 2.6999057554. The one-ppm full metric threshold remains open and independent. The exact function is reconstructed by its formula and parent, rather than by treating the FFT as the mathematical field.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scripts/2f975-structure-equator-functional-gates.py "$efd" --nodes 4096 --arc 4096
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python -u scripts/2f975-structure-equator-exact-function.py "$parent707d" "$reference53d" "$efd" --n 4096 --field-grid 731 123
```

The directed-test script/output SHA-256 are `c11972674cae2e5581c77413a4a470e2ed7ad43aa098f20fd1e006fdb18c7393` / `095c6bb62637d58f342711c2dab4c13626b786d40584aeeadc75fb2e49e8b2ca`. The functional observer script/output are `b7d73c697a143ed1a03bd35cbabc4e0774498e0701aa7fad7596951b883cce6b` / `beabb05fa7fc61b5da07e4fe09b784ea8ce888f3854b928f64423a0fa497fc0e`.
