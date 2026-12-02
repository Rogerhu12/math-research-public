# One explicit closed family with the exact fixed-metric Gauss curvature on the whole equator

On the 38f43166 closed space-time family, the whole equatorial tangential second form is separated from zero. This permits an explicit new physical position with **exact prescribed Gaussian curvature on the complete material equator, at every time**. The new position retains a verified global $C^2$ embedding, visible material displacement and strictly positive endpoint image distance. The fixed first fundamental form remains an unsolved global constraint.

## Definition and exact identity

Let $q$ be the continuous signed-direction normalized meridian arclength, with common equator $q_*=1/2$, and let $u$ be body longitude. In one actual curved radial coordinate $x$ on the equator, write $V=X_x$, $U=X_u$, $n=V\times U$, $S=|n|^2$, $L=n\cdot X_{xx}$, $M=n\cdot X_{xu}$ and $H=n\cdot X_{uu}$. Define $q_x^2=|dX_{\rm bare}/dx|^2/L_{\rm bare}^2$ using the original bare meridian speed and its full true length; this is the derivative of the actual global material coordinate, not the deformed surface speed. With $K_g$ from the frozen 53d metric at the equator let
\[
 A=K_g S^2-(LH-M^2),\qquad P(u)=\frac{nA}{S H q_x^2}.
\]
The numerator and denominator are trigonometric polynomials. The 38f all-angle directed receipt gives $13.13048<S<13.45679$, $2.68450<|H|<12.69418$ and $|A|<.316473$. The same three central rows at every Bernstein slot make the physical equatorial two-jet time independent in the co-rotating frame. Reversing the meridian orientation reverses both $n$ and $H$ and leaves $P$ invariant.

Choose $w=1/512$, $s=q-q_*$ and
\[
 f(q)=\tfrac12 s^2(1-s^2/w^2)_+^3,\qquad
 Y_t=X_t+f(q) R_h P(u_{\rm mat}-h),\qquad h=\pi t/3,
\]
on the single untrimmed waist coordinate and use the original physical position elsewhere. The support lies strictly in the interior of the two joined curved charts. The added function and its two derivatives vanish on both edges of support. At the seam $f=f'=0$, $f''=1$, so the entire position and first jet, the mixed second derivative and the angular second derivative agree with those of $X_t$. Only the radial second derivative changes by $q_x^2 R_hP$. Consequently the new second-form numerator satisfies
\[
 (L+q_x^2 n\cdot P)H-M^2=LH-M^2+A=K_g S^2.
\]
Thus $K(Y_t)=K_g$ on every longitude of the equator at every time. Both $q$-side limits are the same explicit $C^2$ section of the global meridian coordinate. This exact identity is independent of the grid or floating-point profile evaluation.

## Global geometry for this exact position

Each Cartesian equatorial jet has angular degree at most $d=76$. Bounds for $n,A,SH$ and the classical trigonometric Bernstein derivative inequality give
\[
 \|P\|_\infty\le \sup q_x^{-2}\frac{\sqrt{S_{\max}}\,\max |A|}{S_{\min}\min|H|}=P_0,
 \qquad
 \|P'\|_\infty\le dP_0\left(10+7\frac{S_{\max}\max|H|}{S_{\min}\min|H|}\right).
\]
The three relevant polynomial degree bounds are $2d$ for $n$, $8d$ for $A$ and $7d$ for $SH$. Applying the scalar derivative inequality to every fixed projection yields the Euclidean vector bound for $n'$. Directed meridian quadrature gives $q_x^{-2}<1.727567022$. Rational calculations give $P_0<.056897945$ and $\|P'\|_\infty<189.935390$.

Since $|f|\le w^2/2$ and $|f'|\le4w$, the whole-family additional position norm is below $.000000108525$ and the additional intrinsic derivative norm relative to the previously certified R436 background is below $.000505994$. Combining these with the actual 38f bounds yields total intrinsic perturbation below $.086852266$. The same short-chord projection and long-chord perturbation arguments as for the 38f parent prove embeddedness for all time. The exact zero equatorial trace preserves all six material witness positions. The static marking centers lie outside this support, and the endpoint image witness remains strictly separated. Specifically,
\[
 D<3.695445363,\qquad \delta_{\rm mat}/D>.05012116644,\qquad
 \delta_E>0,
\]
with endpoint image-witness distance greater than $.15772848767$. These conclusions concern the specified exact analytic position. No lower reach bound for it has been derived.

The independent numerical spatial observer evaluates both trigonometric polynomial parts of $P$, their first and second angular derivatives and the quotient rule in Cartesian coordinates, then includes all six spatial jets of $fP$. A disjoint 777-angle seam check had error below $10^{-9}$. On the nine retained material times and eleven complete spatial grids the full Gram peak was **1641.40648968 ppm**, the largest absolute principal curvature was **2.675261725** and the largest absolute Gauss difference anywhere was **.23279081593**. The parent full-grid peak discrepancy .23279365491 and its negligible reduction locate the remaining mismatch away from the now exact equator.

## Reproduction and identities

The explicit field definition is identified by SHA-256 d990fc2e14c9d4890d2ae3b66545b5b4ade4ee066c966e85a26d34700a5e9819. The directed producer verifies hashes of the parent native field and its actual all-time uniform and geometry certificates, checks equality of its central native temporal rows, then evaluates the new bounds. Use the [38f note](2026-12-02-fdae-fixed-equator-trace-and-full-angular-gauss.md) for those inputs and its `COMMON` array.

```sh
F=38f431669ae30b1f8538a6c37b74c0d52020c42e52b3e8eaa15e1b5c1ce03c76
python -u "$S/fdae-r476-exact-equatorial-patch.py" --scripts "$S" --field r476-equator03/released.npz --reference "$P/metric.npz" --uniform r476-equator03/uniform.json --geometry r476-equator03/geometry.json --out r476-equator03/exact-patch.json --width 1/512 --arc 2560
python -u "$S/fdae-r476-patch-observer.py" "${COMMON[@]}" --field r476-equator03/released.npz --allow-field "$F" --definition r476-equator03/exact-patch.json --out r476-equator03/exact-observer.json --times 9 --new-grid 1069 211 .6289 --curvature 2.665 --metric .00152 --gauss .04 --pool 120
```

| Source or prerequisite | SHA-256 |
|---|---|
| r476_exact_equatorial_patch.py | b900bf941df3ad61ceeafbb9d73dc2204f2c07a9d02cf568cb66543e3ab045c0 |
| r476_patch_observer.py | 0c52db10e2e1cea81b32c04b418209602220c17f9fd80f9d95e5d52c09679595 |
| 38f whole-time angular input receipt | 0f3a3c8d88685566d4af6304bb61e00dd86bf95415b6ecacd1d8e8c9de583df1 |
| 38f whole-time geometry input receipt | d8576174b2a0770bc80503047b3c72cc6010d5f01305e595d6ed6f03ce06dfcc |

The new sources are in `scripts/` under the hyphenated `fdae-r476-*.py` names, with unchanged bytes and SHA-256. Generated definitions and receipts are recreated by these commands and are not committed.
