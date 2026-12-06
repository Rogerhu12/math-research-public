# All thirty-two fixed critical factors of the original angular tensor are nonzero

Let $K=\mathbf Q(i)$, $\mathcal O=\mathbf Z[i]$, $\lambda=1+i$ and $\delta=11-4i$. Use the $\mathcal O$ action on $E_1:y^2=x^3-x$ for which $[i](x,y)=(-x,iy)$, with the Néron differential $dx/(2y)$. Write its complex period lattice as $\Omega\mathcal O$, with $\Omega>0$, and let $\rho$ send an ideal prime to2 to its unique generator congruent to $1\bmod\lambda^3$.

Use the exact characters from the [original tensor decomposition](R147-second-supplement-the-dyadic-translates-and-four-cm-factors.md): $\omega$ is the character modulo $\bar\delta$ taking $3$ to $\zeta_{17}$,
$$
 r=\omega^c/\omega,\qquad \tau=\chi_{137}\circ N.
$$

**Theorem.** For every $1\le k\le16$,
$$
 L(\rho r^k,1)\ne0,\qquad L(\rho\tau r^k,1)\ne0. \tag{1}
$$
All 32 numbers
$$
 \frac{548}{\Omega}L(\bar\rho\tau^e r^k,1),
       \qquad e=0,1,\quad1\le k\le16, \tag{2}
$$
are algebraic and nonzero. Consequently there is a single finite set of rational primes outside which all these numbers are units at every prime of their common field of definition.

These are the fixed order17 factors of the original angular tensor. The assertion is independent of the auxiliary ray and the study prime. The proof evaluates their actual algebraic critical values, with the displayed period; it uses no numerical approximation to a complex $L$ value.

## 1. The exact finite algebraic sum

Put $n=548=4\cdot137$ and
$$
 S=\{a\bmod n\mathcal O:
       a\equiv1\bmod\lambda^3,\quad (a,137)=1\}.
$$
For the square lattice $\Lambda=\Omega\mathcal O$, define the periodic real-analytic function
$$
 U(z)=\zeta_\Lambda(z)-\frac{\pi\bar z}{\operatorname{area}(\Lambda)}.
$$
Let $T_0=\Omega/n\bmod\Lambda$, a generator of $E_1[n]$ as an $\mathcal O$ module. We claim the precise identity
$$
 \frac n\Omega L(\bar\rho\tau^e r^k,1)
     =\sum_{a\in S}\tau(a)^e r(a)^k U([a]T_0). \tag{3}
$$

For $\Re s>1/2$, the absolutely convergent series on the left before specialization is
$$
 L(\bar\rho\tau^e r^k,1+s)
   =\sum_{\substack{a\in\mathcal O\\
          a\equiv1\ (\lambda^3)\\(a,137)=1}}
       \frac{\tau(a)^e r(a)^k}{a|a|^{2s}}. \tag{4}
$$
Every ideal prime to2 has exactly one primary generator, so there is no omitted unit multiplicity in (4). Both primes over137 are ramified for each nonzero $k\bmod17$, and multiplying by $\tau^e$ cannot cancel that order17 ramification. The primary condition at2 is exactly that of $\rho$. Thus (4) is the primitive $L$ series in (3).

Grouping by residue modulo $n\mathcal O$ rewrites (4) as
$$
 \frac{\Omega}{n}\left|\frac{\Omega}{n}\right|^{2s}
 \sum_{a\in S}\tau(a)^e r(a)^k
 \sum_{\gamma\in\Lambda}
 \frac{1}{(\Omega a/n+\gamma)|\Omega a/n+\gamma|^{2s}}. \tag{5}
$$
The inner series at $s=0$, by analytic continuation, is $U(\Omega a/n)$. Here the nonholomorphic correction is part of the formula.

For a precise primary reference, use Bannai–Furusho–Kobayashi, *p-adic Eisenstein–Kronecker series for CM elliptic curves and the Kronecker limit formulas*, §2.1, Proposition2.1, Theorem2.5 and the proof of Proposition2.6 ([arXiv:0807.4007v2](https://arxiv.org/pdf/0807.4007)). With their $A=\operatorname{area}(\Lambda)/\pi$, Proposition2.1 at $a=s=1$ gives $K_1^*(u,0,1)=K_1^*(0,u,1)$. Their formula for the latter is $\theta'(u)/\theta(u)-\bar u/A$. For the square lattice the weight-two correction between the reduced theta function and the Weierstrass sigma function is zero: rotation by $i$ multiplies that correction by $i^{-2}=-1$ while preserving the lattice. Hence this expression is exactly $U(u)$.

One can also see the normalization directly. Differentiating the inner analytic continuation in $\bar u$ gives the limit of $-s\sum_\gamma|u+\gamma|^{-2-2s}$, namely $-\pi/\operatorname{area}(\Lambda)$. The continued function is periodic and odd, with residue one at each lattice point. Its difference from $U$ is an odd holomorphic elliptic function and therefore zero. In (5) the real factor tends to1. This proves (3), including its factor $n/\Omega$.

## 2. Algebraicity by a torsion addition chain

Write $P=(x(P),y(P))$ in the Néron equation. If $P,Q$ and $P+Q$ are finite, the Weierstrass addition formula gives
$$
 U(P+Q)=U(P)+U(Q)+m(P,Q),\qquad U(-P)=-U(P), \tag{6}
$$
where $m(P,Q)$ is the usual chord slope, or the tangent slope if $P=Q$. In the present normalization $x=\wp$ and $y=\wp'/2$, so there is no extra factor2 in the slope.

Every $a\in S$ is a unit modulo $n\mathcal O$, so $P=[a]T_0$ has exact rational order $n=548$. Follow the binary addition chain from $P$ to $547P=-P$. If the accumulated expression for $U(jP)$ is $jU(P)+b$, doubling replaces $b$ by
$$
 2b+m(jP,jP),
$$
and adding $P$ replaces it by
$$
 b+m(jP,P).
$$
No intermediate sum in this particular chain equals $O$. At its end (6) yields
$$
 U(P)=-b/548. \tag{7}
$$
All coordinates in (7) are coordinates of actual $548$-torsion points. This proves algebraicity over the fixed torsion field. It also gives a formula reducing at any prime of good reduction prime to548: these torsion points keep their orders, and every chord denominator appearing in the chosen chain remains nonzero unless the operation is the explicitly treated doubling case.

## 3. A complete exact reduction

Take
$$
 q=7806809=547^2+2740^2,\quad
 i_q=3125573,\quad \zeta=1358620,\quad
 T=(3414301,6384875).
$$
The [standalone certificate](../scripts/r149-fixed-order17-critical-values.mjs) verifies primality of $q$ by trial division through its square root, verifies the orders4 and17 of $i_q,\zeta$, and constructs $T\in E_1(\mathbf F_q)$. It then checks
$$
 [548]T=O,\qquad
 [274-274i_q]T\ne O,\qquad
 [44+16i_q]T\ne O,\qquad
 [44-16i_q]T\ne O. \tag{8}
$$
These are exactly $n/\lambda,n/\delta,n/\bar\delta$. Since
$n\mathcal O=\lambda^4\delta\bar\delta\mathcal O$ up to a unit, (8) shows that the annihilator of $T$ is precisely $n\mathcal O$. Thus $T$ generates the entire $\mathcal O/n\mathcal O$ module of $n$-torsion.

This generator legitimately tests (3). Good reduction is an isomorphism on prime-to-$q$ geometric torsion. Any two $\mathcal O/n\mathcal O$ generators differ by a unit $u$. Multiply $u$ by a fourth root of unity so that the product is primary modulo $\lambda^3$, reindex the set $S$ by that product, and use $U([v]P)=v^{-1}U(P)$ for $v\in\mu_4$. The weighted sum changes only by a nonzero root-of-unity factor. Changing the embedding of $\zeta_{17}$ permutes the sixteen indices $k$. The two possible embeddings of $K$ also preserve the complete set of assertions. Nonvanishing of all the displayed residues therefore proves nonvanishing of all the original values (3), with no assumption on an unverified choice of a complex torsion generator.

For $a=x+yi$, let
$$
 j_+=\log_3(x+37y),\qquad j_-=\log_3(x-37y)
       \quad\text{in }\mathbf F_{137}^{\times}.
$$
The certificate verifies that3 generates this group. Since $i=37$ modulo $\delta$ and $i=-37$ modulo $\bar\delta$,
$$
 r(a)=\zeta^{j_+-j_-},\qquad
 \tau(a)=(-1)^{j_++j_-}. \tag{9}
$$
Representatives $0\le x,y<n$ are primary exactly when $x$ is odd, $y$ is even and $x+y\equiv1\bmod4$. Excluding the two zero residues at137 leaves exactly
$$
 |S|=36992=2\cdot136^2.
$$
For each of these terms, (7) is evaluated by the finite-field group law. Summing with (9) gives the following residues in $\mathbf F_q$, in the order of (2), for the generator $T$ just specified.

| $k$ | $e=0$ | $e=1$ |
|---:|---:|---:|
| 1 | 3142689 | 6844754 |
| 2 | 7005125 | 6974379 |
| 3 | 1551322 | 3520546 |
| 4 | 7130591 | 5344491 |
| 5 | 2843308 | 2753246 |
| 6 | 1917863 | 1492858 |
| 7 | 7503328 | 7783547 |
| 8 | 1197949 | 2453987 |
| 9 | 4525884 | 232143 |
| 10 | 5312619 | 1965313 |
| 11 | 6367343 | 5154842 |
| 12 | 7290191 | 2405957 |
| 13 | 6016788 | 1617097 |
| 14 | 3215744 | 698328 |
| 15 | 2365547 | 2690263 |
| 16 | 1558474 | 1142035 |

All entries are nonzero. Since a zero algebraic number has zero reduction wherever its expression is integral, this proves (3) nonzero for both $e$ and all sixteen $k$. Complex conjugation at the real argument1 changes $\bar\rho r^k$ to $\rho r^{-k}$ and preserves $\tau$. This proves (1).

## 4. The almost-all-prime unit assertion and its use

Take one number field containing $E_1[548]$, the roots of unity used above, and all32 values (2). Each value is a nonzero element of this fixed field. Its principal fractional ideal has finite support; the union of the rational primes below those32 finite supports is finite. Outside that union, all32 values have valuation zero at every place. This proves the claimed unit assertion.

This pays the fixed order17 critical-factor input in the actual angular tensor. It does not evaluate either varying-ray factor, the generalized Kato class at its rank-two specialization, or the compatible scalar $c_p$. No nonvanishing for infinitely many study primes is inferred from the fixed factors alone.

## Verification record

The root independently executed all36992 torsion evaluations and all32 character sums in V8; every assertion and every displayed residue passed. The designated global reviewer used an independent two-axis evaluation of the torsion sums, rather than the per-point binary chains in this script, and obtained the same values. The analytic period normalization and the primitive Euler factors were checked against the primary source above.

All finite-field products in the script are exact integers below $q^2<2^{53}$ before reduction; the extended Euclidean inverses and group law use no approximate inversion. The proof is a finite certificate of these32 exact algebraic nonvanishing statements, not a numerical test of the general study-prime conclusion.
