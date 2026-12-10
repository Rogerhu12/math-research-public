# Integral values of both first marked moments and the complete good inert-prime range

For the canonical \(Q_1=\Omega_d/(8d)\) and the exact weights in R294, one has
\[
                  J_{137,1}=256,\qquad J_{219,1}=4096.                 \tag{1}
\]
Consequently at **every** \(p\ge7\), \(p\equiv3\bmod4\), \(p\nmid 2d\), the additive coefficient \([z^{2p-2}]B_1\), or equivalently \(b^*_{2p-2}\) on the identity section, reduces to \(-256/u\) for \(d=137\), and to \(-4096/u\) for \(d=219\) in the indicated cases. The binomial \(u\) is the one in R294. This determines an exact nonzero coefficient, uniform in \(p\), in the first Hecke row. Its residual character is the cubic Tate-twisted character determined there.

## Rationality and a common denominator

Write \(f=8d\), \(Q_c=[c]Q_1\), and \(e_Q=E^*(Q)\). For an \(f\)-torsion point \(Q\) of exact order \(f\), let \(m(A,B)\) be the chord slope (the tangent slope if \(A=B\)) on \(y^2=x^3-d^2x\). The addition formula for \(E^*\) gives
\[
 f e_Q=-\sum_{j=1}^{f-2}m([j]Q,Q),\qquad
 x(Q)e_{T-Q}=-x(Q)e_Q-y(Q).                                         \tag{2}
\]
Indeed summing \(e_{(j+1)Q}-e_{jQ}=e_Q+m([j]Q,Q)\) and using \(e_{-Q}=-e_Q\) gives the first formula. For the second, \(T=(0,0)\), \(e_T=0\), and \(m(T,-Q)=-y(Q)/x(Q)\). No denominator in (2) is identically zero. When \(j=1\) the tangent is defined.

The CM Frobenius at an ideal \(\mathfrak a=(c)\) prime to \(f\) acts on \(E[f]\) by \(\psi_d(\mathfrak a)=\varepsilon(c)c\), in the convention of R294 (taking inverse throughout has the same kernel). The finite character \(\varepsilon=\psi_d^\circ\) restricts to inversion on \(\mu_4\), so \(\varepsilon(\varepsilon(c)c)=1\). In the fixed finite extension \(K(E[f])/K\) the Galois action is \(\mathbf Z[i]\)-linear; the commuting action on the rank-one Gaussian \(f\)-torsion is abelian. The unramified Frobenii generate it. Thus every element acts by \([h]\) with \(\varepsilon(h)=1\). Equations (2) give \(K\)-rational formulas for \(e_Q\) and \(x(Q)e_{T-Q}\) at these torsion points. Permuting \(c\mapsto hc\) in the full sum for \(J\) proves \(J\in K\). By the positive real analytic evaluation in R294, \(J\in\mathbf Q\).

At every finite place in a field realizing \(E[f]\), a point of exact order \(f\) has integral affine coordinates on this integral Weierstrass equation. Indeed a point with nonintegral coordinates lies in the formal group of the equation at its identity, and the latter has no torsion of order prime to the residue characteristic. Each \(Q_c\) has order \(f\), which has at least two distinct rational prime factors. This argument applies even at the bad places. For integral \(Q\) as above, if \([j]Q,[j+1]Q\) both have integral coordinates, then \(m([j]Q,Q)^2=x([j+1]Q)+x([j]Q)+x(Q)\) is integral. If \(V=[j]Q\) has nonintegral coordinates, then \([j-1]Q,[j+1]Q\) both have integral coordinates, since the formal group is a subgroup and \(Q\) is outside it. In the sum (2) group the terms at indices \(j-1,j\). The chord through \([j-1]Q,Q\) passes through \(-V\), so their sum is
\[
      m(-V,Q)+m(V,Q)={-2y(Q)\over x(V)-x(Q)},
\]
which is integral. Such pairs do not overlap. The endpoints \(Q,-Q\) have integral coordinates, so none of the needed pairs crosses the endpoints. Thus \(f e_Q\) is integral at all finite places. With \(\varepsilon(c)\in\mu_4\), (2) shows that
\[
                     H_d J_{d,1}\in\mathbf Z,\qquad H_d=4 f^2 .       \tag{3}
\]

## Rational isolation with all four allowed phases

The period in the Néron parameter satisfies
\[
 \Omega_d={\pi\over \sqrt d\ \mathrm{AGM}(\sqrt2,1)}.
\]
For example the real complete period is \(\int_d^\infty dx/\sqrt{x^3-d^2x}\); rescale \(x=dX\) and apply the complete elliptic integral formula \(\pi/\mathrm{AGM}(\sqrt{e_1-e_3},\sqrt{e_1-e_2})\) with roots \(1,0,-1\). The proof therefore needs only the two six-decimal certified intervals from R257 (3), which are already independent of a torsion ray sum. Combine them with (3) and the formula \(J_{d,1}=d^{3/2}\mathrm{AGM}(\sqrt2,1)^3 L(g_d,2)/\pi^2\) in R294. The resulting *integer* intervals are in the table.

For each \(d\) the computation uses one good split prime \(\ell\), and a specified square root of \(-1\) modulo \(\ell\). The trial-division primality test covers every integer up to \(\sqrt\ell\). Choose the listed \(P\in E_d(\mathbf F_\ell)\). Check \([f]P=0\) and \([f/\lambda]P\ne0\) for every Gaussian prime \(\lambda\mid f\). For \(137\) the odd Gaussian factors are \(11\pm4i\), and for \(219\) they are \(3,3\pm8i\); the dyadic factor is \(1+i\). These checks prove \(\mathrm{Ann}_{\mathbf Z[i]}(P)=(f)\). Since \(\ell\nmid f\), \(P\) and its complex multiplication orbit realize the entire geometric \(f\)-torsion over this finite field.

For \(0\le a,b<f\) in lexicographic order put \(Q=[a]P+[b]iP\); keep \(a+b\) odd and \((a^2+b^2,d)=1\). The primary-unit multiplier \(v\) for \(c=a+bi\) is determined by \(vc\equiv1\bmod (1+i)^3\). For odd \(a\), \(v=1\) if \(a+b\equiv1\bmod4\) and \(v=-1\) otherwise. For even \(a\), \(v=i\) if \(a-b\equiv1\bmod4\) and \(v=-i\) otherwise. Hence \(\varepsilon(c)=v\prod_{l\mid d}((a^2+b^2)/l)\), in agreement with the primary generators and rational discriminant used in R257. Compute \(e_P\) from (2), each \(e_{[a]P}\) by its chord recursion, \(e_{i[b]P}=-i e_{[b]P}\), and \(e_Q\) by addition. Terms on the coordinate axes are included with their own single value. The two axes meet only at zero, so the nontrivial terms have nonzero \(x\)-difference. The finite sum \(S=\sum_c\varepsilon(c)(-x(Q)e_Q-y(Q))\) equals \(4fJ(P)\).

The assignment \(P\leftrightarrow Q_1\) has no predetermined phase. At a place above \(\ell\) realizing the chosen \(i\), there is \(h\in(\mathbf Z[i]/f)^\times\) such that \(P=[h]\operatorname{red}(Q_1)\). Formula (2) is valid under reduction here; indeed good reduction is injective on the entire prime-to-\(\ell\) torsion and the nonzero chord denominators remain so including tangents. It follows by reindexing \(c\mapsto hc\) that \(J(P)=\varepsilon(h)^{-1}[J_{d,1}]_\ell\). Test **each** of the four possible values \(\varepsilon(h)\in\mu_4\). Intersecting with the independent real interval leaves exactly one integer numerator in each case.

| \(d\) | \(\ell\), \(i\bmod\ell\), \(P\) | terms, \(S\), \(J(P)\bmod\ell\) | integer interval for \(H_dJ_{d,1}\) | all possible residues of \(H_dJ_{d,1}\bmod\ell\) | only \(J_{d,1}\) |
|---|---|---|---|---|---|
| 137 | \(1201217,\ 1200121,\ (3,954561)\) | \(591872,\ 1122304,\ 256\) | \([1230044815,1230046156]\) | \(1024,78913,1122304,1200193\) | \(256\) |
| 219 | \(12278017,\ 12274513,\ (630270,10802675)\) | \(1327104,\ 12269825,\ 2074367\) | \([50290752059,50290758993]\) | \(4096,2074367,10203650,12273921\) | \(4096\) |

The supplied standalone Python script uses the group law and integer or rational operations throughout. Its rowwise batch inversions change only the cost. The AGM intervals use six arithmetic–geometric iterations with each square root rounded outwards at denominator \(10^{25}\). For \(\pi\) the code applies Machin's identity to adjacent alternating partial sums. It checks every surviving integer in all four residue classes against the two asserted values. It does not rerun the approximate functional equation. A separate finite-field evaluation was also made in JavaScript, choosing the first generator passing the Gaussian-annihilator tests by scanning the \(x\)-coordinate, and yielded the same two residue sums. The analytic nonvanishing proof and input from the independently certified fixed R257 Hecke values have no dependence on either finite torsion evaluation.

## The full good range

For each good inert \(p\ge7\) with \(p\nmid 2d\), the old \(f\)-torsion is étale over an unramified local extension, and \(T,O,-Q_c\) keep the incidences used in R294. The old \(e_Q\) and \(a_c\) are integral there by (2)–(3) and \(p\nmid f\), and the translated chord is a rational function of the good smooth equation. For the Cartier step of peer R1, one can take \(f\) itself in the normalized function of divisor \(f[-Q]-f[O]\). Over the unramified DVR the two torsion sections remain disjoint. Its relative vertical divisor is a multiple of the irreducible special fiber; multiply by a local constant to remove that multiple without changing its relative logarithmic derivative. Reduction then gives the nonzero rational function with the specified horizontal divisor, and the identity \(L_Q\omega=f^{-1}d\log(\cdot)\) holds on this good fiber. All other operations constructing \(P_p,r\) and computing the residues use only \(2,d,u\) as units. Thus there are no further bad primes in this range. Reduction of (1) in the residue identity of R294 proves the assertion there for each \(p\) in the stated range, without exceptions from unknown norms of marked moments.

This endpoint calibrates the first allowed jet on the chosen original row. The ordinary usual \(\Sha\), the signed mixed receiver at inert primes, and the original two-row Newton leading terms retain the limitations in R294.


## Certificate receipt and read scope

The standalone certificate is [verify-marked-first-cubic-moments.py](../scripts/verify-marked-first-cubic-moments.py), SHA256 b6d16b9c65770e9f460e74c8548a30e5eeae55deea6266485f35f18eb07cea85, 6,357 bytes. The author executed it with exit code zero; the independent global reviewer read the entire script and proof and separately reran it with the same two residue sums and unique surviving integers. The root read all source text and checked the four-phase isolation, formal-group integrality and good-fiber Cartier argument. The previous R257 central-value certificate is an input, not recomputed here. The finite-field primes in the table certify the two fixed rational numbers; they are not new successful study primes for Sha.
