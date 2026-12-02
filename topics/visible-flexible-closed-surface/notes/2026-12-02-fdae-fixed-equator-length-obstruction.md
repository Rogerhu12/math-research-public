# The existing equatorial curve is too short for one ppm in the fixed 53d metric

On 38f43166 the entire material equator has the same geometric image in its co-rotating frame at every time. The exact d990fc2e Gaussian correction vanishes there together with its first jet. Thus both physical families have exactly the same equatorial trace and speed. The fixed 53d target is rotational, with constant longitudinal component $G_g$ on this circle. Its prescribed length is $L_g=2\pi\sqrt{G_g}$.

For the true physical trace $C(u)$, define $G_X=|C'(u)|^2$ with the original material label. The independent directed consumer encloses the actual spatial jets throughout the Bernstein time hull and uses exact full-period trigonometric quadrature. With 762 full-circle ordinates and the exact threefold reduction, it gives
\[
 2.20701030216<G_g<2.20701118077,\qquad
 -6.466545\cdot10^{-6}
 < \frac{1}{2\pi}\int_0^{2\pi}\!G_X/G_g\,du-1
 < -5.70837318\cdot10^{-6}.
\]
At the marked body longitudes $0$ and $\pi/3$, the signed relative metric discrepancy is below −16.49192760 ppm and −21.50006092 ppm respectively. Because $G_X$ is the squared tangent speed of the trace, changes of any transverse first or second derivative that leave this parametrized trace fixed cannot restore the one-ppm target.

There is a stronger obstruction for **every reparametrization of the same geometric equator**. Cauchy–Schwarz on the full material period gives
\[
 \frac{L(C)}{L_g}
 =\frac1{2\pi}\int_0^{2\pi}\sqrt{G_X/G_g}\,du
 \le\sqrt{\frac1{2\pi}\int_0^{2\pi}G_X/G_g\,du}
 < .999997145810.
\]
A $C^1$ circle diffeomorphism of degree $+1$ or $-1$ preserves the geometric length by change of variables. If its reparametrized metric met the topic's full relative spectral Gram bound $10^{-6}$, testing the longitudinal coordinate ray would give $G_{\rm new}/G_g\ge 1-10^{-6}$ everywhere. Integration forces $L(C)/L_g\ge\sqrt{1-10^{-6}}>.9999994999998$, contradicting the directed upper bound. The contradiction applies on every time slice. It excludes retaining the same equatorial geometric curve while changing only its longitude parameter or off-equator geometry; it leaves ambient changes to that curve available. Such changes can use the strictly positive margin in the material displacement proof.

The finite quadrature computes the mean of $G_X$, a trigonometric polynomial of degree at most twice the largest Cartesian frequency of the aggregate. It does not assume that the speed itself is a finite polynomial. The displayed length bound follows from the exact Cauchy–Schwarz inequality, independent of any square-root quadrature.

## Reproduction

Use the `COMMON` array and literal R436/38f inputs from the [equatorial Gauss note](2026-12-02-fdae-fixed-equator-trace-and-full-angular-gauss.md).

```sh
F=38f431669ae30b1f8538a6c37b74c0d52020c42e52b3e8eaa15e1b5c1ce03c76
python -u "$S/fdae-r476-equator-trace-obstruction.py" "${COMMON[@]}" --field r476-equator03/released.npz --allow-field "$F" --out r476-equator03/trace-obstruction.json --arc 5120 --angles 762 --test 0 1 0 --test 0 1 1/6
```

The verifier SHA-256 is d15287280f6c3d60e8255f2acf2c30982c5788e64b7aef79d28a8cfb9003ee22. The actual 38f archive is 69b4c49e35176656a404d749ba963c8223cf45d81251d09d04ec8ea2b9d40b13. The cbc, 96ae, 5878, 7bc, a575 and d97e fields also have this same physical equatorial trace because their correction is zero there. The d990 exact field retains it by its explicit formula.

The new sources are in `scripts/` under the hyphenated `fdae-r476-*.py` names, with unchanged bytes and SHA-256. Generated definitions and receipts are recreated by these commands and are not committed.
