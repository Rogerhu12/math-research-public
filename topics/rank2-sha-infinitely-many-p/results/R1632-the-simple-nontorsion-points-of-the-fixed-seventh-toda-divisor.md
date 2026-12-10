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

## 补证：Independent CM directions on one torsion grid

完整补证原稿见 [来源笔记](../notes/2026-12-10-independent-cm-directions-in-the-seventh-toda-divisor-and-simultaneous-simple-zeros-on-one-cm-torsion-grid.md)。以下保留全部证明正文。

# Independent CM directions in the seventh Toda divisor and simultaneous simple zeros on one CM torsion grid

Use \(E:y^2=x^3+1,\ K=\mathbf Q(\sqrt{-3}),\ \mathcal O=\mathcal O_K\). Let \(f(U)\) be the primitive degree-105 polynomial for the [fixed seventh Toda divisor of the coefficient-225 section](../notes/2026-12-10-the-fixed-seventh-toda-divisor-has-630-simple-nontorsion-points-in-one-orbit-modulo-rotation.md). Let \(P_1,\ldots,P_d,\ d=105\), be one lift of each of its roots \(U_i=x(P_i)^3\). Each is non-torsion. These points are pairwise orthogonal of equal positive Néron–Tate height and independent over \(\mathcal O\). This gives 210 rationally independent directions over the fixed field \(L\) containing all the marked points and \(K\).

## The permutation group and the independent signs

The irreducible polynomial \(f\) is squarefree at 13 and 83 with full degree. Its factor degrees at those primes, respectively, are
\[
                 (1,3,3,39,59),\qquad(1,2,9,93).
\]
The first Frobenius therefore has a power that is a 59-cycle and fixes the remaining roots. A nontrivial transitive block system would have both its number of blocks and its block size at most \(105/3\); a 59-cycle cannot act on the blocks or inside a block of this size. Thus the group is primitive. An odd power of the second Frobenius gives an isolated transposition. The normal subgroup generated by its conjugates is the product of symmetric groups on the components of the graph of these transpositions. Primitivity forces that graph to be connected. The Galois group on the 105 roots is \(S_{105}\); over \(K\) it contains \(A_{105}\).

There is more information in the same prime 13. It splits in \(K\), and the sixfold lift is described by \(x^3=U,\ y^2=U+1\). Both right-hand sides are units on every residue orbit. Write \(M=\operatorname{lcm}(1,3,3,39,59)\). On a cycle of length \(e\) the action of \(\operatorname{Frob}_{13}^M\) on \((x,y)\) is by the two factors
\[
 \left(N_{\mathbf F_{13^e}/\mathbf F_{13}}(U)^{4M/e},
       N_{\mathbf F_{13^e}/\mathbf F_{13}}(1+U)^{6M/e}\right).
\]
For a monic factor \(g\) of degree \(e\) the two norms are \((-1)^e g(0),(-1)^e g(-1)\). The actual triples of degree and factors in \(\mathbf F_{13}\) are
\[
          (1,1,1),\ (3,3,-1),\ (3,9,1),\ (39,3,1),\ (59,1,1).
\]
Cubing kills all cubic rotations. It changes \(y\) to \(-y\) at exactly three of the labels and fixes all other lifted points. This element fixes \(K\). Conjugation under the alternating group on the labels supplies a sign change on any specified triple. Two triples with two common entries give a change on any prescribed pair, and a pair contained in a triple gives a change on a singleton. Hence the actual Galois group contains an automorphism fixing \(K\), negating \(P_i\) and fixing every \(P_j,\ j\ne i\), for each \(i\). This statement is independent of the initial choice among the six lifts.

Apply these automorphisms to an \(\mathcal O\)-linear relation modulo torsion. Subtraction forces each \(2[a_i]P_i\) to be torsion, hence every \(a_i=0\). They also give zero Néron–Tate pairings between \([a_i]P_i\) and \([a_j]P_j\) for \(i\ne j\). Galois transitivity up to sixth roots gives the common height \(H>0\). In particular
\[
            \widehat h\left(\sum [a_i]P_i\right)
                            =H\sum_{i=1}^{105}N_{K/\mathbf Q}(a_i).
\]
The [division and factorization script](../scripts/verify_original_seventh_toda_divisor.py) checks the two factor-degree lists in [the permutation job](https://github.com/Rogerhu12/math-research-public/actions/runs/48588925762/job/149303072362), with report SHA-256 \(\texttt{7262177a57b45b85d6c465e8a6f97ddaf3558a18120a4b5702b3cc8f6852784b}\). The [rotation job](https://github.com/Rogerhu12/math-research-public/actions/runs/48589501776/job/149305134158) checks the lifted factors above, with report SHA-256 \(\texttt{9f76271101d21bd45a31ac4be3b0b9c36a486cb473ef4ae2da349ad9e26e9ca0}\).

## Independent reductions of the actual zeros

Take \(L/\mathbf Q\) finite Galois containing all these points and \(K\). For every sufficiently large inert rational prime \(r\), there is a positive-density set of rational primes \(\ell\) splitting completely in \(L\) with the following property. Writing \([\pi_\ell]\) for arithmetic Frobenius on \(E_{\mathbf F_\ell}\), put
\[
                    \beta_\ell=(\pi_\ell-1)/r .
\]
This is an integral CM endomorphism prime to \(r\). Exactly one of the 105 rotation classes belongs to \(E[\beta_\ell]\) after reduction. For any fixed subset of labels the same Frobenius construction realizes that subset at a marked place, including all or none.

Here are the field details. Omit \(r\) ramified in \(L\) and the finite divisors of the index of saturation of the \(\mathcal O\)-span of the \(P_i\) in the Mordell–Weil lattice of \(E(L)\). Then their classes are independent over \(\mathbf F_{r^2}\) modulo \(rE(L)\). The image on \(E[r^2]\) over \(L\) is \((\mathcal O/r^2)^\times\). It suffices to see this on inertia at a place over \(r\). The height-two CM formal group over the unramified base has any primitive \(r^2\)-division parameter of valuation \(1/(r^2(r^2-1))\): the two successive Newton polygons for multiplication by \(r\) give \(1/(r^2-1)\) and then this value. Indeed modulo \(r\) multiplication has initial degree \(r^2\) with unit coefficient, while its linear coefficient has valuation one. The denominator of the valuation gives the full order of the indicated unit group, which is already an upper bound by the CM action.

The joint Kummer group of the \(r\)-division points of all \(P_i\) over \(L(E[r])\) is \((E[r])^d\). Its image is an \(\mathbf F_{r^2}\)-subspace by conjugation by all residual CM scalars. A proper subspace would annihilate a nonzero linear combination of the points modulo \(r\). That combination would be divisible by \(r\) over \(L(E[r])\), hence over \(L\), since the quotient Galois group has order prime to \(r\) and \(H^1\) on \(E[r]\) vanishes. This contradicts independence modulo \(r\). This Kummer extension is disjoint from \(L(E[r^2])\) over \(L(E[r])\): a common quotient of the translation group has trivial scalar conjugation in the abelian CM torsion extension, whereas a scalar different from one has invertible difference from one on the full translation group.

One can now prescribe Frobenius to act by \(1+r b\bmod r^2\) with \(b\ne0\bmod r\), and to have zero Kummer translations exactly at the desired labels. Apply Chebotarev in the normal compositum over \(\mathbf Q\), marking a place to specify the representative. The primes split completely in \(L\). Reduction identifies the vanishing translations with membership of the reductions in \(rE(\mathbf F_\ell)\). The order of the full rational point group is prime to \(\ell\) for all sufficiently large such primes: the group contains rational three-torsion and Hasse allows only \(\ell\) itself as a possible multiple of \(\ell\) in its order for large \(\ell\). We have \(E(\mathbf F_\ell)=E[\pi_\ell-1]=E[r]\oplus E[\beta_\ell]\), proving the stated criterion. For the property “exactly one” without specifying its name, the relative density among primes split completely in \(L\) is
\[
       \frac{1}{r^2}\cdot\frac{105}{r^2}
                           (1-r^{-2})^{104}
\]
when both the exact \(r\)-depth and the indicated Kummer signature are required.

## A common grid with simple roots at all selected primes

For a nonzero integral CM endomorphism \(\alpha\), let \(K_\alpha(U)\) be the monic polynomial on the distinct \(x^3\)-coordinates of \(E[\alpha]\setminus\{O\}\), taking each six-rotation orbit just once, including smaller orbits when they occur. It is defined over \(K\). At a good place of residue characteristic prime to \(6N\alpha\) all its roots are integral and the reduction remains squarefree, by the distinct étale reductions and the description of the fibres of \(x^3\). The exact polynomial to which the following statement applies is
\[
            \mathcal R_\alpha(Y)
                    =\operatorname{Res}_U(K_\alpha(U),Y-f(U)).
\]
No torsion kernel in characteristic zero meets \(f=0\), so \(\mathcal R_\alpha(0)\ne0\). With \(\alpha=\beta_\ell\), zero is a simple root of its reduction at each of the primes just constructed.

In fact one and the same \(\alpha_X\) works at all such primes \(\ell\in[X,2X]\). Take a generator of the least common multiple of their ideals \((\beta_\ell)\). These ideals are prime to \(r\) and have norm at most \((2X+O(\sqrt X))/r^2<X\). Thus \(\alpha_X\) is prime to every rational \(\ell\) in the interval. Each previously selected zero lies in the enlarged kernel; none of the other classes can enter it because their nonzero \(r\)-primary component is retained. This proves simplicity simultaneously without assigning separate input polynomials to the different primes. The prime ideal theorem in \(K\), applied to every prime-ideal power of norm at most \((2X+O(\sqrt X))/r^2\), gives
\[
                        \log N(\alpha_X)\le(2+o(1))X/r^2 .
\]
The selected primes have positive fixed density for each fixed allowed \(r\). The statement gives a simple *root in \(Y\)* of the same nonzero rationally marked resultant after reduction at those places. Valuation one of the specialized value at \(Y=0\) would require more information. The varying auxiliary kernel \(\ker\alpha_X\) also differs from the study prime's prescribed opposite primary kernel in the native logarithmic tangent.

## 补证：The full Galois group and the old cubic markings

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-full-galois-group-of-the-seventh-toda-divisor-and-its-independence-from-the-old-cubic-markings.md)。以下保留全部证明正文。

# The full Galois group of the seventh Toda divisor and its independence from the old cubic markings

Let \(E:y^2=x^3+1\), \(K=\mathbf Q(\sqrt{-3})\), and let \(f(U)\) be the actual degree-105 polynomial for the seventh Toda divisor of \(C=\sigma^{90}P_{225}(x^3)\). Set \(d=105\), and let \(L\) be the field over \(K\) of all \(630\) points on this divisor. The [independent CM directions](../notes/2026-12-10-independent-cm-directions-in-the-seventh-toda-divisor-and-simultaneous-simple-zeros-on-one-cm-torsion-grid.md) give \(S_d\) on the roots over \(\mathbf Q\), and all independent sign changes on their lifts over \(K\). The entire group over \(K\) is
\[
                     \operatorname{Gal}(L/K)=\mu_6^{\,d}\rtimes S_d.       \tag{1}
\]
It is linearly disjoint from \(K(\sqrt[3]{2},\sqrt[3]{3},\sqrt[3]{5})\) over \(K\). In particular the reduction statistics of the original divisor can be conditioned on the old cubic characters for both \(225=15^2\) and \(5625=75^2\).

## Cubic rotations and the total cubic character

The coordinate \(U=x^3\) separates the rotation classes. Over a root \(U_i\) the lift is \(x_i^3=U_i,\ y_i^2=1+U_i\); all six rotations are defined over \(K\). At the split prime 19 the factor degrees are
\[
                     1,\ 1,\ 3,\ 3,\ 3,\ 9,\ 18,\ 67 .
\]
The reduction has full degree, is squarefree, and has odd Frobenius sign. Thus the image on the \(U_i\) over \(K\), which already contains \(A_d\), is \(S_d\). At 13 a power of Frobenius in the diagonal subgroup has cubic coordinates of at least two different values, as given by the rotation table in the linked proof. Squaring removes its sign coordinates and leaves at least two different cubic coordinates. In additive coordinates \(\mathbf F_3^d\), subtract a conjugate under a permutation interchanging two unequal entries. The difference is a nonzero multiple of \(e_i-e_j\); lifting the permutation to the full group introduces no change in its action on the diagonal subgroup. Hence this subgroup contains the full cubic augmentation hyperplane. It also contains every independent sign change by the triple argument at 13.

The remaining cubic coordinate is the product of the rotations. Any one choice \(x_i\) gives
\[
           \left(\prod_i x_i\right)^3
            = D_3=(-1)^d f(0)/\operatorname{lc}(f).
\]
The computed value has \(v_7(D_3)=1\bmod3\). Thus \(K(\sqrt[3]{D_3})/K\) is cyclic of degree three and ramified at the primes over 7. If the cubic diagonal had zero sum throughout, the Galois character on \(\prod_i x_i\) would factor through \(S_d\). This is impossible since \(S_d\) has no quotient of order three. Removing the sign coordinates of a diagonal element whose cubic sum is nonzero and adjoining the augmentation hyperplane gives every cubic vector. This proves (1). The scalar-class computation uses the [same division script](../scripts/verify_original_seventh_toda_divisor.py) on the original \(F_7\), checking \(v_7\bmod3\) after cancellation of the leading coefficient. The [exact computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48591870718/job/149313700523) gives report SHA-256 \(\texttt{9407cabd41921677a2af3ea0e16c9fdceeb3d95ec9fcba10ddbeb11a07a3dfb0}\).

The abelianization of (1) is \(\mu_6\times\{\pm1\}\), by taking the product of all rotations and the permutation sign. There is just one cyclic cubic subfield, the ramified field just determined. Every subfield of the stated old cubic extension is unramified above 7. A nontrivial intersection would have a cyclic cubic quotient, so the intersection is \(K\).

## Exact reduction probabilities with the old characters retained

Remove the finitely many bad, ramified or colliding primes. Among primes of \(K\) of degree one, also after restricting to any one old cubic Frobenius class, the density of places with exactly \(k\) distinct rotation classes of seventh-divisor points on \(E(\mathbf F_\ell)\) is
\[
       \frac{1}{6^k k!}\sum_{j=0}^{d-k}\frac{(-1)^j}{6^j j!},
                              \qquad 0\le k\le d .                       \tag{2}
\]
Indeed a class contributes iff its label is fixed by the permutation and its rotation is one. For a prescribed subset of \(u\) labels the probability of this event on all of them is \((d-u)!/(6^u d!)\). Inclusion-exclusion gives (2). K-prime labels specify the orientation of the old cubic characters; the pair of conjugate K-primes above a split rational prime has conjugate old labels. In particular the case \(k=1\) is a strictly positive fixed density independent of all the indicated old characters.

If \(\pi_\ell\) is the CM arithmetic Frobenius, \(E(\mathbf F_\ell)=E[\pi_\ell-1]\) at these split primes. For large \(\ell\), \(\ell\nmid N(\pi_\ell-1)\): rational three-torsion on \(E\) and Hasse exclude the sole possible positive multiple \(\ell\) of \(\ell\) in the Hasse interval. Thus (2) counts exactly the multiplicity of zero in the reduction of
\[
             \prod_{U\in x^3(E[\pi_\ell-1]\setminus\{O\})}(Y-f(U)),
\]
with each distinct \(U\) used once. In particular \(k=1\) gives a simple root over the residue field. The value of this polynomial at \(Y=0\) is nonzero in characteristic zero, by non-torsion of every marked point.

The simultaneous common-grid result in the linked source can likewise prescribe any one of the old character classes. Indeed put \(L'=L(\sqrt[3]{2},\sqrt[3]{3},\sqrt[3]{5})\). For an allowed auxiliary inert \(r>3\), chosen unramified here, \(L(E[r^2])/L\) is already generated by inertia at \(r\), hence is disjoint from \(L'/L\). Over \(L(E[r^2])\) the translation extension for the \(r\)-division points has \(r\)-power degree and is disjoint from the base-changed old cubic extension. Thus a Frobenius over \(K\) can be specified to fix \(L\), to take any allowable old value, and to give the previous exact \(r\)-depth and Kummer translations. Chebotarev gives the same relative \(r\)-probability conditional on the first two specifications. The construction of one \(r\)-unit CM ideal whose grid has a single vanishing orbit at every selected prime in a dyadic interval is unchanged.

These field and density statements give a single reduced zero of an auxiliary complete grid while retaining the original cubic characters. The specified study-prime grid for the ordinary angular tangent has order a power of that study prime; it is a different finite group.

## 补证：The two Schur complements and the fixed old residues

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-two-schur-complements-of-the-original-ordinary-hankel-array-and-the-fixed-old-residues-of-its-first-return.md)。以下保留全部证明正文。

# The two Schur complements of the original ordinary Hankel array and the fixed old residues of its first return

Let \(q=\pi b\) be a sufficiently large split prime, \(\pi\) the connected place, \(b=\bar\pi\), and let \(N=q^s\). Write \(C=\sigma^{90}P\), \(P=P_{225}(x^3)\), on \(E:y^2=x^3+1\), with \(h_i=D^iC(0),\ D=d/dz\). Denote by \(\mu\) the full ordinary Igusa measure of \(C\), by \(\Omega\) its unit period and by \(\tau_m(z)=\det(D^{i+j}C(z))_{i,j<m}\) the true Toda section. With empty determinant one, set
\[
    \Delta_m=\det\left(\int\binom xi\binom xj\,d\mu\right)_{i,j<m}
             =\Omega^{m(m-1)}\tau_m(0)\big/\prod_{i<m}(i!)^2 .
\]
All residue statements below take place at the connected ordinary place. Write \(m_j=\mu(j+N\mathbf Z_q)\). The [actual cylinder and block formulas](../notes/2026-12-10-the-exact-product-of-the-original-additive-masses-and-a-block-law-for-the-same-hankel-determinants.md) give \(m_0=0\), and all \(m_j,\ 1\le j<N\), are units. The computations use the original numerator and no auxiliary reference measure.

## The incomplete block over all opposite-ray labels

Let \(t+1<q,\ 0\le r\le N\). Suppose \(\Delta_{tN}\) is a unit. At each \(j\in\mathbf Z/N\) push the restriction of \(\mu\) on that cylinder forward by \(v=(x-j)/N\). Write \(\Delta^{(j)}_t\) for its \(t\)-row binomial Gram determinant. Then
\[
 \frac{\Delta_{tN+r}}{\Delta_{tN}}\equiv
 \det\left(\sum_{j=0}^{N-1}\binom ji\binom jk\,w_{j,t}\right)_{0\le i,k<r},
 \qquad
     w_{j,t}=\frac{\Delta^{(j)}_{t+1}}{\Delta^{(j)}_t}.                 \tag{1}
\]
The quotient on the right is integral at all labels by the complete-block formula. To verify (1), order the tests by \(i=a+Nl\). Lucas gives \(\binom{x}{a+Nl}\equiv\binom ja\binom vl\) on the \(j\)-th cylinder. For each \(l<t\), all \(N\) tests occur and the Pascal matrix on \(j=0,\ldots,N-1\) is unit triangular. Separate them by cylinder. Orthogonal elimination of these first \(t\) rows on each cylinder against its next test \(\binom vt\) leaves the scalar \(w_{j,t}\). The last \(r\) tests retain precisely the coefficients \(\binom ji,\ i<r\). This proves (1) even when some residual weights vanish.

In the original torsion frame at \(Q_j\in E[b^s]\), the [opposite isogeny](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) and the complete-block formula give explicitly
\[
       w_{j,t}=\kappa^s
          \frac{(\Omega/b^{2s})^{2t}}{(t!)^2}\,
                    (\tau_{t+1}/\tau_t)^{Q_j}(0),
                      \qquad \kappa=\eta_C(b)/b.                     \tag{2}
\]
Indeed the exponential transform on the conditional variable is \(\kappa^s e^{-jz/N}C^{Q_j}(\Omega z/b^{2s})\). A common exponential shifts a moment and leaves the two unit-diagonal triangular determinants equal to one. The ratio of consecutive determinants retains one copy of the rigidified theta line and the two displayed leading factors.

In particular \(t=7\) is available at every depth for a density-one subset of split primes by the cited complete-block theorem. The meromorphic section in (2) then has exactly 630 simple poles over characteristic zero. The [seventh divisor](../notes/2026-12-10-the-fixed-seventh-toda-divisor-has-630-simple-nontorsion-points-in-one-orbit-modulo-rotation.md) has 630 simple zeros away from the origin. At every such zero \(A\), the Toda identity gives
\[
                    \tau_6(A)\tau_8(A)=-(D\tau_7(A))^2\ne0 .
\]
In a fixed analytic theta frame the principal coefficient with respect to \(z-z_A\) is \(-D\tau_7(A)/\tau_6(A)\). Thus none of the poles is cancelled in the weights of the actual incomplete Gram matrix. The distinct poles and their orders persist away from finitely many primes.

## Complementary rows at the top of the first complete grid

Write \(M=N-1\). For \(0\le k<q-1,\ k\le M\), one has
\[
  \frac{\Delta_{M-k}}{\Delta_M}\equiv
   \left(\prod_{i=1}^k(i!)^{-2}\right)
     \det\left(\sum_{a=1}^{N-1}\frac{(a\bmod q)^{i+j+2}}{m_a}\right)_{0\le i,j<k}.
                                                                        \tag{3}
\]
Use \(\binom{x-1}{i}\) as the integral unit-triangular change of basis on each initial segment. The full evaluation matrix at \(a=1,\ldots,N-1\) is now the square unit-triangular Pascal matrix \(B_{a,i}=\binom{a-1}{i}\). The Gram matrix reduced modulo \(q\) is \(B^{\mathsf t}\operatorname{diag}(m_a)B\). The complement identity for its principal minors takes the final \(k\) rows and columns of its inverse. For \(i=N-2-h,\ 0\le h<k\), the corresponding row of \(B^{-1}\) has entries \((-1)^{i-a+1}\binom{i}{a-1}\). Reducing \((1+Z)^{N-2-h}\) through degree \(N-2\) identifies this with \((-1)^{h+1}\binom{a+h}{h+1}\). Signs and reversal of order cancel between the two axes. Since \(k<q-1\) these last polynomials form a triangular basis of the span of \(a,\ldots,a^k\), with leading coefficients \(1/(h+1)!\). This proves (3).

Set \(S_{6u,s}=\sum_{a=1}^{N-1}(a\bmod q)^{6u}/m_a\bmod q\). Exact invariance of \(\mu\) under multiplication by \(\mu_6\) makes every positive nonmultiple-of-six reciprocal moment zero. Consequently (3) at \(k=5\) equals \(S_{6,s}^5/\prod_{i=1}^5(i!)^2\). At \(k=6\) it equals \(S_{6,s}^5 S_{12,s}/\prod_{i=1}^6(i!)^2\). The first five rows pair on their reverse diagonal, whose sign is positive. Thus these two unscaled characteristic-zero determinants attain their factorial lower bound exactly under the indicated nonvanishing tests.

## The complete depth-one reciprocal moments from fixed old residues

For this part take \(s=1,\ q>97\). Let \(\psi_b\) be the CM division function normalized by \(\sigma(bw)/\sigma(w)^q\). Let \(c_\pi\) be the nonzero constant reduction of \(\psi_\pi\). For \(1\le u\le15\), the following fixed-support residue expression evaluates the complete moment in (3). Set
\[
   G_u=(D^2\psi_b)^{6u}(D\psi_b)^{90-6u},
   \qquad
   e_u=\frac{\Omega^{6u}(-45/b)^{6u}}
                    {\kappa\,c_\pi^{90}b^{90}} .
\]
All these scalars and functions are specialized at \(\pi\). With \(\mathcal C\) the Cartier operator relative to the perfect residue field, one has
\[
  S_{6u,1}=e_u\sum_{0\ne T\in E[b]}\frac{G_u(T)}{P(T)^q}
       =-e_u\left(\sum_{A\in\{O\}\cup\{P=0\}}
          \operatorname{Res}_A\frac{\mathcal C(G_u\,d\log\psi_b)}{P}\right)^q .    \tag{4}
\]
In particular the only local reads on the right outside \(O\) use at most the second jet of the Cartier differential at each of the fixed old zeros. Its quotient by \(P\) has at most a simple pole at \(O\). The numerator still depends on the actual \(b\); the residues in (4) include all fixed old zeros.

For the calculation use the [full ordinary Frobenius return](../notes/2026-12-10-the-complete-ordinary-frobenius-return-of-the-original-toda-section-on-the-whole-elliptic-curve.md). On the étale cover \(z=[b]w\) the spectral weight is \(\kappa H\), the spectral variable is \(X=D_z\log H\), and the Igusa moment variable on the fibre at \(O\) is \(\Omega X\). The last identity also follows by comparing all the moments at \(O\) of the two finite spectral measures: the roots after multiplying by the Igusa period are precisely \(\mathbf F_q\), since the height-one formal-group isomorphism gives \(\Omega^{q-1}a=1\) for \(D^q=aD\). Vandermonde uniqueness then identifies their individual weights. On the special fibre \([\pi]\) is Frobenius and
\[
        H(w)=\frac{c_\pi^{90}P(w)^q}
                         {\psi_b(w)^{90}(x([b]w)+1)^{45}} .
\]
At \(w=T+t\) with \(0\ne T\in E[b]\), in a local parameter with invariant differential normalized at the point and with zero quadratic change from the additive coordinate, \(\psi_b\) has first two coefficients \(D\psi_b(T)\), \(D^2\psi_b(T)/2\). The other denominator factor has leading term \((bt)^{-90}\) and zero next coefficient relative to it. Thus
\[
 H(T)=c_\pi^{90}b^{90}P(T)^q/(D\psi_b(T))^{90},\quad
       X(T)=-\frac{45}{b}\frac{D^2\psi_b(T)}{D\psi_b(T)} .
\]
These two terms give the first identity in (4). All nonzero \(b\)-division points are simple zeros of \(\psi_b\), disjoint from \(\{P=0\}\). The residue theorem applied to \(G_u\,d\log\psi_b/P^q\) transfers their sum to the indicated fixed points. The identities \(\mathcal C(g^q\alpha)=g\mathcal C(\alpha)\) and \(\operatorname{Res}\mathcal C(\alpha)=(\operatorname{Res}\alpha)^{1/q}\) give the second identity.

Away from \(O\) the six-factor divisor bounds the largest multiplicity of \(P\) by three. Indeed the only common nonzero points of the \(3\sqrt{-3}\) and \(2\sqrt{-3}\) kernels are in \(E[\sqrt{-3}]\); the norm-five-squared and two norm-seven factors are disjoint from them and each other away from \(O\). The differential inside Cartier is regular at these old zeros. At \(O\), \(\psi_b\) has leading order \(1-q\) in \(t=-x/y\); all subsequent terms differ by multiples of six by rotation. Also \(Dt=1+O(t^6)\). Thus \(D\psi_b\) has pole order at most \(q\), and \(D^2\psi_b\) at most \(q-5\), since its apparent leading derivative vanishes in characteristic \(q\). It follows that \(G_u\,d\log\psi_b\) has pole order at most \(90q-30u+1\). After Cartier the pole order is at most \(1+\lfloor(90q-30u)/q\rfloor\le90\). Dividing by \(P\), of pole order 84, leaves a differential with pole order at most six. It is rotation invariant: the weights of the two derivatives in \(G_u\) give a multiple of six, Cartier preserves invariance, and \(P\) is invariant. A rotation-invariant differential in the uniformizer \(t\) has exponents congruent to \(-1\bmod6\), so the only possible pole remaining at the origin is simple. The residue sum may cancel; (4) specifies the precise arithmetic quantity for the first two complementary tests without assuming their nonvanishing.