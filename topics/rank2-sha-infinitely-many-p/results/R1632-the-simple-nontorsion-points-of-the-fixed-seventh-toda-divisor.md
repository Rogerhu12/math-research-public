# R1632 — The 630 simple nontorsion points of the fixed seventh Toda divisor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-fixed-seventh-toda-divisor-has-630-simple-nontorsion-points-in-one-orbit-modulo-rotation.md)。以下保留全部证明正文。

# The fixed seventh Toda divisor has 630 simple non-torsion points in one orbit modulo the six rotations

For \(E:y^2=x^3+1,\ D=d/dz\), let \(C=\sigma^{90}P_{225}(x^3)\) be the physically normalized coefficient-225 input, and let \(\tau_m=\det(D^{i+j}C)_{i,j<m}\), \(F_m=\tau_m/\sigma^{90m}\). The characteristic-zero zero divisor of \(\tau_7\) consists of 630 distinct non-torsion points. Their images under \(P\mapsto x(P)^3\) form one irreducible orbit of degree 105 over \(\mathbf Q\).

In particular the fixed noncentral factors in the [ordinary multiplicity-seven block of the original Hankel determinant](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md) are tied to non-torsion points on the original uniformizing curve. The central starting determinant is \(\tau_7(0)=\pm h_6^7\), \(h_6=35\cdot6!\).

## The origin disk at seven

At the ordinary prime \(7=\pi b\), the [spectral calculation before the norm comparison](../notes/2026-12-10-the-complete-ordinary-frobenius-return-of-the-original-toda-section-on-the-whole-elliptic-curve.md) gives
\[
             \operatorname{div}_0(\bar\tau_7)
                             =[b]_*[\pi]^*\operatorname{div}_0(\bar C).
\]
Here \(7\nmid90\); the old norm-one trace at seven is a unit on \(C\), as in the [oriented trace on the two physical CM coordinates](../notes/2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md) and the [physical level-seven trace calibration](R1570-the-fixed-tame-weight-two-hecke-component-of-the-original-first-derivative.md). In the spectral calculation \(D^7=aD\) with \(a\ne0\), \(D^6x_*=ax_*\) by the sixth-root rotation, and the connected division constant has sixth power one. These arguments require neither a prime-to-seven zero divisor of \(C\) nor unit individual first-level masses. The latter shortcuts would be inapplicable here.

In the [six-kernel divisor](../notes/2026-12-08-the-six-sigma-factors-of-the-degree-ninety-section-and-the-fixed-ratio-of-the-two-physical-axes.md), the last two kernels have norm seven. One collapses to \(7[O]\) and the other is the reduced \(E[b]\). The other four kernel divisors, counted with their displayed multiplicities, are prime to seven. The origin of the special fibre thus has multiplicity twelve in \(\bar C\); the other six geometric points of \(E[b]\) have multiplicity one each. It follows that \(\bar\tau_7\) has multiplicity \(7(12+6)=126\) at \(O\). Its other residue disks have multiplicity at most 126, as their prime-to-seven preimages in the fixed four divisors retain their orders and the kernel of \([b]\) meets their prime-to-seven group trivially.

The seventh section in the coordinate \(x\) is an even polynomial in \(x^3\). Write \(v=1/x^3\), an integral parameter on the sixfold quotient at the origin. If \(t=-x/y\) is the elliptic parameter, \(t^6=v/(1+v)^3\), so \(v\) and \(t^6\) define the same formal disk. The reciprocal polynomial representing \(F_7\), after clearing its pole of order 105 in \(v\), is primitive at seven, has constant coefficient of valuation seven and distinguished degree 21. The last degree follows from \(126/6\). The constant valuation follows from \(\tau_7(0)=\pm h_6^7\) and \(v_7(h_6)=1\). These data also follow directly by integer polynomial arithmetic below.

A characteristic-zero torsion point in this origin disk has order \(7^r\) on the connected ordinary line. Over the maximal unramified base the primitive points of that order form one inertia orbit of length \(6\cdot7^{r-1}\), each with elliptic parameter valuation \(1/(6\cdot7^{r-1})\). This follows from the height-one ordinary Igusa identification with the formal multiplicative group. Thus on the \(v\)-quotient each complete such orbit contributes \(7^{r-1}\) zeros counted with multiplicity one and contributes one to the constant valuation. Already \(r=3\) is impossible in degree 21. If every zero in this disk were torsion, the numbers \(a,b'\) of order-seven and order-49 orbits counted with multiplicity would satisfy \(a+7b'=21,\ a+b'=7\), which has no integral solution. Moreover \(21-7\not\equiv0\bmod3\): some non-torsion orbit has zero multiplicity prime to three. To see this strengthened assertion, group the zeros on the \(v\)-disk into irreducible factors over the unramified base. Each non-torsion factor contributes its degree minus its integral constant valuation, both multiplied by its multiplicity, to the difference. This proves the non-torsion assertion in this disk directly from the local count.

## Exact global factorization and the fixed support

For complete simplicity and the orbit statement one uses only fixed polynomials. In the coordinate \(x\), with \(G=x^3+1\), generate \(F_0=1,\ F_1=P_{225}(x^3)\) and then
\[
 F_{m-1}F_{m+1}
   =4G(F_m F_m''-(F_m')^2)+6x^2F_m F_m'-90m x F_m^2 .
\]
The primes here are ordinary derivatives with respect to \(x\). This is exactly the integral Toda identity since \(Dx=2y,\ D^2x=6x^2\). Integer polynomial division has zero remainder at every required index. The primitive polynomial for \(F_7\) has \(x\)-degree 315 and is a polynomial of degree 105 in \(x^3\). Its factorization over \(\mathbf Q[x^3]\) is a single irreducible factor of multiplicity one. Its gcd as a polynomial in \(x\) with its derivative is one. Its gcd with the ordinary \(\psi_{49}(x)\) is also one. The latter test therefore excludes torsion at *every* one of the 21 quotient roots in the origin disk. Irreducibility of the quotient then excludes torsion in every geometric fibre: away from the branch points the points above one \(x^3\) form the six rotations; the branch values \(0,-1,\infty\) are excluded by the degree-105 irreducible polynomial and its leading coefficient. This proves the stated count of 630 simple non-torsion points.

For an additional test independent of which rational orbits meet the origin disk, the prime-to-seven part of any torsion zero is killed by 90 by the special-fibre support above. Its formal seven-primary part has order at most 49, since the inertia orbit for order 343 is already larger than every residue disk, including after an unramified extension defining the prime-to-seven part. Hence it would be killed by 4410. The unique irreducible quotient factor does not divide the polynomial for this torsion even after reduction modulo 65537, where its degree stays 105.

The [exact verifier](../scripts/verify_original_seventh_toda_divisor.py) uses the displayed \(F_m\) recurrence and the usual odd and even division-polynomial recurrences. The [squarefreeness and order-49 job](https://github.com/Rogerhu12/math-research-public/actions/runs/48587810322/job/149299071074) has report SHA-256 \(\texttt{78718a872b0d43d60cb1f030214578893fa6e3e6d92ab2609b2c3e8d6379a07f}\). The [irreducibility and order-4410 job](https://github.com/Rogerhu12/math-research-public/actions/runs/48588293897/job/149300802745) has report SHA-256 \(\texttt{0c390549fe7b89d583e1fd18618505d3a4d0e2c40b5dd0e0eeb8186ee7ba8b20}\). The formal-disk degrees, constant valuations and irreducible degrees suffice for the proof; coordinate tables are unnecessary.

## Power classes along the given Mordell–Weil points

Write the same rational function on \(E\) as \(F_7(P)\). Its unique pole is \(O\) of order 630. For each fixed integer \(d>1\) the smooth projective model of \(Y^d=F_7(P)\) is geometrically connected, since a simple zero has full ramification. At each of the 630 zeros its ramification contribution is \(d-1\). The remaining contribution at \(O\) is \(d-\gcd(d,630)\). Riemann–Hurwitz gives
\[
        2g-2=630(d-1)+d-\gcd(d,630).
\]
For example \(g=631\) when \(d=3\). Let \(P\) be a non-torsion point of the original coefficient-225 curve and transport it to \(E\) by its sextic isomorphism over a fixed number field \(L\). Along every infinite set of positive multiples of this actual point the values of \(F_7\), omitting its finitely many zeros and poles, occupy infinitely many classes in \(L^\times/L^{\times d}\). Otherwise finitely many twists of the above curve would contain infinitely many \(L\)-points, contradicting [G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern* (1983), Mordell's theorem](https://doi.org/10.1007/BF01388432). In particular no finite set of places of \(L\) can contain all valuations nonzero modulo \(d\), by the finiteness of the class group and finite generation of the group of units outside that set. This is an exterior support statement for the specified Toda function on actual Mordell–Weil points. It supplies no implication that the angular tangent at any of these residue characteristics is nonzero.