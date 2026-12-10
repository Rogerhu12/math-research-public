# The full Galois group of the seventh Toda divisor and its independence from the old cubic markings

Let \(E:y^2=x^3+1\), \(K=\mathbf Q(\sqrt{-3})\), and let \(f(U)\) be the actual degree-105 polynomial for the seventh Toda divisor of \(C=\sigma^{90}P_{225}(x^3)\). Set \(d=105\), and let \(L\) be the field over \(K\) of all \(630\) points on this divisor. The [independent CM directions](2026-12-10-independent-cm-directions-in-the-seventh-toda-divisor-and-simultaneous-simple-zeros-on-one-cm-torsion-grid.md) give \(S_d\) on the roots over \(\mathbf Q\), and all independent sign changes on their lifts over \(K\). The entire group over \(K\) is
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