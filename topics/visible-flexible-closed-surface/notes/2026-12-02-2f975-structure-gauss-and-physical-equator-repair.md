# Intrinsic curvature of the rotational mean and an affine physical equator repair

**Proved identities.** For the true physical waist write $V=X_v$, $U=X_u$, $A=X_{vv}$, $M=X_{vu}$, $L=X_{uu}$ and let angle brackets be normalized azimuthal averages. Put $E=\langle V\cdot V\rangle$, $G=\langle U\cdot U\rangle$. For this D3 family $F$ has zero mean. Differentiating and integrating by parts around the closed longitude gives
$$
 E'=2\langle V\cdot A\rangle,\quad G'=2\langle U\cdot M\rangle,\quad
 G''=2\langle |M|^2-A\cdot L\rangle.
$$
Thus even the second derivative of $G$ can be computed using just the six physical two-jets. With $ds=\sqrt E\,dv$ and $r(s)=\sqrt G$, the intrinsic Gaussian curvature of $ds^2+r(s)^2du^2$ is
$$
 K_{\rm mean}=-r_{ss}/r=-\frac{G''}{2EG}+\frac{(G')^2}{4EG^2}+\frac{G'E'}{4E^2G}.
$$
Since each raw jet is a degree-91 Cartesian Fourier polynomial, all angular means above are exactly recovered in real arithmetic by the midpoint sector rule used here. This avoids numerical second radial differencing.

**Numerical diagnosis.** On the actual d4e5d718 field and the retained $(731,123)$ observation mesh the lower half’s mean-metric material length was 1.6131828234 against the 53d value 1.6124322128; upper 1.6121967207 against 1.6124087198. Their relative differences are .04655% and −.01315%. On the two halves the maximum relative radius differences at equal native material coordinate were .30510% and .41755%. Interpolating the old radius onto the new normalized cumulative arclength reduced the comparisons to .01384% and .01519%. The large pointwise meridian metric change thus has a substantial parametrization component; finite quadrature and linear interpolation do not prove exact equivalence of curves or metrics. At one outer-equatorial site $K_{\rm mean}$ was +.19422933 and the physical Gaussian curvature was −.23148605; at another azimuth at the same equator it was +.96888445. A small Gram discrepancy alone did not enforce pointwise Gauss compatibility.

**Proved physical affine reduction.** On the 256-span quintic with triple central knot the middle three basis evaluations at $q=1/2$ are $(1,4,1)/6$, the derivative is proportional to $(-1,0,1)$ and the second derivative is $(10/3)256^2(1,-2,1)$. These values follow by de Boor recursion on the repeated knot. The scalar spline $b(q)$ with only coefficients $(2,-1,2)/(20\cdot256^2)$ in these three slots obeys $b=b'=0$ and $b''=1$ there. The true physical change
$$
 \widetilde X=X+b(q)D(u)
$$
therefore leaves the entire equatorial position, both tangents, $X_{vu}$, and $X_{uu}$ unchanged; $X_{vv}$ alone gains $W=q_v^2D(u)$. At that circle the whole physical Gaussian curvature changes by
$$
 \delta K_{\rm phys}={ (n\cdot W)(n\cdot L)}/{|V\times U|^2},
$$
and the exact mean curvature *of the metric* changes by
$$
 \delta K_{\rm mean}=
 \frac{\langle L\cdot W\rangle}{EG}
 +\frac{G'\langle V\cdot W\rangle}{2E^2G}.
$$
Both are exactly affine in $D$, without a Taylor remainder. Thus correcting the Gauss mismatch on a whole equator is a linear system in physical shape controls; the corresponding nearby geometric and metric changes are still nonlinear. This is Gaussian curvature throughout, not the surface’s extrinsic mean curvature.

**Numerical physical repair.** For actual b045e9ed choose all 92 D3 angular channels, fit the affine discrepancy on 139 sector midpoints plus both endpoints, and independently evaluate on 319 midpoints plus endpoints. The full physical candidate efd13556 has on the independent ring
$$
 K_{\rm mean}=.6506566165,\qquad .6506563043\le K_{\rm phys}\le .6506569424 .
$$
The independent maximum absolute discrepancy fell from .8970861565 to $3.25831\,10^{-7}$. The recomputed nonlinear position and affine prediction agreed to $3.89\,10^{-14}$ there. The all-chart mesh-four peak **increased** from 15.73136 ppm to 1017.01807 ppm. Its sampled maximum absolute principal curvature, radial support minimum, and two-times maximum radius are 2.6999057554, .4270768050, and 3.6875933739. The exact six-label triangle lower bound is $24492080440112357101617/125000000000000000000000$. This is a physically instantiated restoration step for equatorial Gaussian compatibility. It is not a global Gram reduction; no all-domain normal tube or exact full-circle equality is inferred from the nodes.

The restored coefficients have SHA-256 `efd135564447985747a10f379d8add68095672b5ca86d47de148ddc9fd35765a`, the archive `7be3d77d2d6709286b6f8df4b284cc7bf6f29173ee6fe7d0855c8aff9d68b1e7`. Run with one BLAS thread from the topic directory.

```bash
python -u scripts/2f975-structure-mean-gauss-arclength.py "$parent707d" "$reference53d" "$parent707d" "$free15/free-2.npz" "$free24/accepted-4.npz"
python -u scripts/2f975-structure-equator-gauss-jet.py "$parent707d" "$reference53d" "$free44/accepted-6.npz" "$out"
```

The respective JSONL SHA-256 values are `ae29c5eaa0460d2beddb6faa114054d0f7620bfb99eb6811ee88d3d7ac143264` and `6ccc64183a77fa6894a5d9127fcd06d8ab72e48070402a5393921b8fb18189c4`.

The mean/arclength producer SHA-256 is `132821c88e5430469c0b7c7636fca60cbe4abab91984b48b39eeee9532396984`; the physical equator producer is `42902d120362682c56c4f5414b55ce74825b29e610e7e57072fe610b53895116`.
