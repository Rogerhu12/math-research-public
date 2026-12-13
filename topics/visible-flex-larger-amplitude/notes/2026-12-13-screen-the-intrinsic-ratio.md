# The intrinsic ratio test at simple curvature zeros

The intrinsic sufficient condition (1) of R3374 appears too strong on both fixed spheres. This is a numerical screening result. It does not certify a violation, test the actual kernel of a limiting second form, or imply an obstruction to bending. The R3378 argument bypasses the sign test.

Use the initial physical positions of R2151 and B with their fixed induced metrics, the native radial cells, common refinements and the polar cancellations in R3326. In the script below use the default angular and radial probes of `diagnostics` on each cell, without joining neighboring roots or deduplicating them. At a regular root use the unit normal toward increasing Gaussian curvature $k$. With $T$ the unit tangent and $d=|\nabla k|$, the geodesic curvature is
$$
 \kappa=-\nabla^2 k(T,T)/d.
$$
Indeed differentiate $k$ twice along the arclength parametrized level arc. Report $-\kappa\,3.025^2/d$ with the one-sided cell derivatives. The desired inequality would require this ratio below one. In order of the four parts, counts and some of the largest computed examples are

Initial map | Chart | Probe rows | Rows at or above one | Radius and angle of example | Ratio
---|---|---:|---:|---|---:
R2151 | Shoulder | 2180 | 336 | 1.94301606, .94186420 | 2.773
R2151 | Disk | 2908 | 2827 | .50938196, .82733063 | 2102.69
B | Shoulder | 2396 | 388 | 1.94274660, .95720401 | 2.724
B | Disk | 3830 | 2800 | .54237733, .61052435 | 7290.92

In particular the large values on the disk depend on small gradients. None of the quoted counts is an arclength fraction. The separate case of an isolated tangency remains covered by R3374 independently of this numerical screen.

[Run 49116655650 source](https://github.com/Rogerhu12/math-research-public/commit/2192da1d1423c002bd1b75a44532e740154ba24b), parts 0–3. Report SHA-256 in part order

```
6217baa9f58b4dd6ba58dbe9f25111ff2637a4d17c4c98d2786d3b84e82585e9
42514fe5b8ffeb2cd513b795d8f9467db56340ac5142b35c1041dd4785d65a48
1012db4f7a811578da24aadac31aa9db9ee3b4266a4b69a1da43f7f31961c4c9
1adf6aea2057f9618b2806bb582281e5ca36a89769795cc3e4ca6b43cd4b4c81
```
