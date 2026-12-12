# R2535. Exact elimination of every nonvertical persistent characteristic curve on four complete native bands

Use original R2151 shoulder radial cells 54 and 158, containing $x=.25$ and the R2495 worst shoulder, and disk radial cells 159 and 82, containing respectively $r/R=.8019022051627388$ and .3. For each full azimuthal band and each native time slab, a common characteristic direction throughout the slab can project only onto finitely many material points and finitely many full complex radial fibers. **No component varying in material radius survives**, over the algebraic closure. In particular an exceptional real arc with varying radius is excluded from these four entire bands. Vertical fibers must be examined separately even if they contribute only a real subarc.

| Chart, zero-based native index | Actual radial interval, rounded for display |
|---|---|
|Shoulder 54|[.2482683149189937,.2543908821740222]|
|Shoulder 158|[1.3430790989899348,1.3571875035144951]|
|Disk 159|[.9462231675868314,.9522326650190983]|
|Disk 82|[.3519203007048836,.3592803530712380]|

**Fiber proof.** At four true clocks $t=a+(b-a)j/8,\ j=1,3,5,7$, on each original slab $[a,b]$, use $z=e^{iq}$ and the unnormalized second form $N_{\mu\nu}=(P_r\times P_q)\cdot P_{\mu\nu}$. Its entries are Laurent polynomials in $z$ with polynomial dependence on native radius. The two horizontal coordinates have angular frequency at most 57, the vertical coordinate at most 56. Each determinant uses all three physical axes. Multiplication by $z^{170}$ therefore gives a polynomial of degree $\le340$. For each of the six pose pairs the binary-quadratic homogeneous resultant has degree $\le1360$ in $z$ after clearing these Laurent poles. A persistent material label must annul all six polynomials.

At the exact radial midpoint all six polynomials attain the upper degree **1360**, and their common monic gcd equals **1**, after reducing in a finite field. This happens for all 12 band/slab combinations. Take $p=65537$ on the first two slabs and $p=786433$ on the third, where a dyadic time-weight denominator prevented specialization at the smaller prime. The code maps $i$ to a verified fourth root of unity and all saved binary64 numbers to their exact dyadic images. It reconstructs the repaired six shoulder rows, disk radial Jacobi recurrence, native Hermite knot, seam jet and actual barycentric weights in that field. Products of integer matrix entry counts and squared moduli are bounded below signed 64-bit overflow. The trials use no floating curvature or approximate polynomial gcd.

Here is the specialization argument. Homogenize the six $z$-polynomials to degree 1360. In the certified fiber at least one retains full degree, hence there is no common projective point at infinity. The gcd excludes a common affine point. Over the algebraic closure of the residue field some linear combination of the six is nonzero at every projective root of the first full-degree polynomial: finitely many proper linear hyperplanes cannot cover the coefficient space. Thus the homogeneous resultant with a linear combination using indeterminate coefficients is a nonzero polynomial after the certified specialization. It cannot be identically zero in characteristic zero over $\mathbb Q(i)(r)$. A common curve component with nonconstant $r$ would give a common root in the algebraic closure of that function field and force the latter resultant to vanish identically. This contradiction excludes all such components. Finite unions of lower-dimensional algebraic subsets on each native band leave only points and vertical fibers. R2539 tests vertical fibers on the real material intervals by independent directed meridional polynomials. R2551 applies the nonvertical computation to the remaining native bands.

[Immutable modular program and source recovery](https://github.com/Rogerhu12/math-research-public/blob/49aa60c746fbd39d5bf2d7c79ba82cdaa0dea6b8/.github/workflows/larger-6b811939-modular-exclusion-of-curved-persistent-material-characteristic-components.yml) · [Twelve completed public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48949354944). SHA-256 of the complete modular reports in band/slab order:

0. `2b2ba4a6e40ed0d18b3db455a0feca6c07d44e7129e7a2439e37fc27b7594c16`
1. `171eaaa71d4fd7c59b295657cde96feb11c385912a7df47c0c66652603760bdc`
2. `3a4883f656ee9bae05071bc0139d52655911e72bcde4d040090683722d49d42e`
3. `0a36076524c340f956b2101ff71cd9c4018e376b502b87758d2cdbf8ab49ea8e`
4. `1cc1328470b9c5f1a684a054698bd539e512f10b9adf8bfdc5c2a8af32bc5f09`
5. `15ff867f489795c7b8ef232a2fd4fbcde931239e3afb3359ca279602a0794622`
6. `e3826de56945a3cc905bf582359245e45503680a0f7ff1f87b24909b548bc857`
7. `bb2e354838753a5966f2d7b8e02ecec0285c74a6ed181160090276aca98561ac`
8. `e60deb5f035b56292422edf8b6d3de7f8fc92234089fb6037e84d5ea01aa3d53`
9. `0e60700830f315427682ffa0ea4978727c2e26b990f656f15a872031b2b06aff`
10. `0dd9324feab4debe595fd58e9290805cb574d58d75567fda73c3771fd2ffc3b9`
11. `baa65048e5995e8749799b65cd8e99c6c6834ade759b742f2eca98649bd857be`
