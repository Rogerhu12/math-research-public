# R2117: a marked obstruction first appearing at any prescribed original prime power

This result retains the actual original exponent \(P=p^h\), with arbitrary \(h\ge2\). The obstruction is imposed at a prime of the original endpoint. Its positive-density assertion concerns the set of eligible primes satisfying the fixed local tests, and does not assert that a global exceptional curve or half with those factors exists.

The complete reconstructed source was read at immutable commit aa762cf018d9b1e035ee04aea504f587ed9053a4, blob 76b862978772f69b2f5dd6f2668d3c7a9d0ecc15: [source](../notes/2026-12-08-a-symplectic-obstruction-first-visible-at-every-original-power.md). It was independently reconstructed after the earlier unpublished cache was lost. The full argument is given here.


Let \(p>37\) be prime, \(h\ge2\), \(P=p^h\). At a proposed original parameter suppose that the signed nonsplit-normalizer conditions hold to the actual depth \(P\). Use \(u=a^{2P},v=b^{2P}\) in the original rational half problem. At a half of \(P_-\) there are distinguished \(XY=b\) and a primitive equation
\[
 U-V=2z^2,\qquad U=3^jX^{4P},\quad V=Y^{4P},\quad
 j\in\{1,5\},\quad (6XY,z)=1,\quad e=(z/3).
\]
A half of \(P_+\) interchanges \(a,b\). An opposite prime for the displayed half is a prime of \(a\). Write
\[
 \begin{split}
 E &: y^2=x^3+4zx^2+2Ux, & F &: y^2=x^3+4x^2+6x,\\
 B &: y^2=x^3+8x^2-2x, & B' &: y^2=x^3-16x^2+72x .
 \end{split}
\]
The rational quotient of \(B\) by \((0,0)\) is \(B'\). A superscript in parentheses denotes the quadratic twist. Set \(R_n=\mathbf Z/p^n\); the squareclass of the multiplier of a Weil-pairing similitude is measured modulo \(p\). Its reduction already determines the class in \(R_n^\times/R_n^{\times2}\).

For every such \(p,h\), a positive-density set of rational primes \(q\equiv1\bmod24P\) has all the following properties:

* The Frobenius on each of \(F[p^{h-1}],B[p^{h-1}]\) is the identity. The full unmarked \(P\)-modules at \(q\) are isomorphic, have the same trace and determinant, and have non-scalar Frobenius. The traces may simultaneously be required to agree modulo \(4P\).
* The rational elements \(2,3\) are \(P\)-th powers and \(3\) is a fourth power in \(\mathbf F_q\). The three norm-one classes described below all vanish at every lower power. At the top their table admits its second row with \(j=1\) and an odd \(m\), and forces exactly this row and this \(j\).
* All local intertwiners at the top between \(F[P]\) and \(B[P]\) have nonsquare multiplier. The actual half, if \(q\mid a\), would require a square multiplier in its forced row. A half of \(P_+\) would require scalar Frobenius on \(F[P]\) at the same \(q\). Hence \(q\mid a\) excludes both original halves. At each lower power the two specifically stated local comparisons allow respectively a symplectic map and scalar Frobenius.

The density describes primes satisfying the simultaneous fixed tests, for every fixed \(p,h\). It makes no existence assumption about a rational exceptional parameter with those primes as factors.

## The type fixed globally by three

The [common-exponent theorem](../notes/2026-12-08-the-common-perfect-power-exponent-in-the-original-half-point-comparison.md) gives an isomorphism \(E[P]\simeq F^{(e)}[P]\) of global Galois modules. Indeed apply that theorem at \(p\) to the base \(b^{P/p}\), so \(P\) divides the resulting prime-to-\(30\) comparison exponent. The actual [local computation at three](../notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md) has multiplicative discriminant valuations \(2j\) and \(2\), with the same splitting sign \(e\). This forces the squareclass \(j\) for **every** global isomorphism in either direction. To see the necessity, remove the common unramified twist and choose Tate bases defined using one primitive \(p\)-th root of unity and the same tame inertia generator. The unipotent parts on the two residual modules have upper-right entries \(2j t,2t\) with \(t\ne0\). An intertwiner preserves the unique invariant line. Writing its diagonal entries as \(x,w\) gives \(x/w=1/j\) in the direction \(E\to F^{(e)}\); hence its determinant \(xw\) has class \(j\). Inverting gives the same squareclass. Lifting the intertwiner cannot alter this necessity.

For \(q\mid a\) with \(q=1\bmod24P\), the [opposite-prime local comparison](../notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md) symplectically identifies \(E[P]\) with \((B')^{(2)}[P]\) if \(U=9V\bmod q\), and with \(B^{(2)}[P]\) if \(9U=V\bmod q\). The twists by \(2\) and \(e=\pm1\) are locally trivial at these \(q\), by coordinate isomorphisms preserving the Weil pairing. In the first row composing with the degree-two isogeny or its inverse multiplies the squareclass by \(2\); the required type between \(F[P]\) and \(B[P]\) is \(2j\) there and \(j\) in the second row. These types refer to the actual branch, so an unmarked isomorphism of the two local modules has not yet tested the condition.

## The units force the row with square type

Fix \(i^2=-1,s_2^2=2,s_3^2=3\) in \(\mathbf F_q\). Put
\[
 g=\frac{1+i s_2}{1-i s_2},\qquad u_2=3+2s_2,\qquad
 u_6=5+2s_2s_3,\qquad
 (A,B_0,C)=([g],[u_2],[u_6])\in V_P^3,\quad
 V_P=\mathbf F_q^\times/\mathbf F_q^{\times P}.
\]
In this additive cyclic group the [two norm ratios](../notes/2026-12-08-three-norm-one-units-at-a-split-opposite-pole.md) at the original half give
\[
 \begin{array}{c|cc}
 U=9V&A=0&mC=\pm2B_0\\
 9U=V& ejA=\pm2B_0&mC=\pm2A .
 \end{array}
\]
Here \(m=2k+1\) is a single odd exponent of the original half. Prescribe the classes relative to one generator to be \(p^{h-1}(2,1,4)\). Independent changes in the initial square roots only invert individual classes, and simultaneous change of the generator scales all three. Thus the following conclusions also hold on the conjugacy orbit of the prescription. Every class vanishes in \(V_{p^{h-1}}\), while \(A\ne0\) in \(V_P\). In row two one obtains \(j=\pm1\bmod p\), forcing \(j=1\) as \(p>37\). The second equation requires \(m=\pm1\bmod p\), allowed by an odd \(m\), for example \(m=1\) with the appropriate sign. We use this only as a necessary row test, without claiming that its parameters lift to a global rational half. The required local multiplier is therefore square.

## An unmarked local module with the opposite type exactly at the top

Fix a nonsquare \(d\in\mathbf F_p^\times\), lift it to \(R_h\), and put \(N=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\). In compatible symplectic bases prescribe the pair of arithmetic Frobenius matrices
\[
 I+p^{h-1}N \quad\text{on }F[P],\qquad
 I+p^{h-1}dN \quad\text{on }B[P].
\]
They have determinant one and trace two; the modules are unramified since \(q\nmid6p\). Modulo \(p^{h-1}\) both matrices are the identity. The diagonal matrix with entries \(d,1\) is an intertwiner at level \(P\). Every top intertwiner \(T\) satisfies \(\bar T N=dN\bar T\) in \(\operatorname{Mat}_2(\mathbf F_p)\). Direct multiplication forces its lower-left entry to be zero and its upper-left entry to be \(d\) times its lower-right entry. Consequently its determinant has class \(d\). Thus the only top multiplier class contradicts the three-adic necessity in the row just forced. For conjugate Frobenius pairs this type remains the same: the two changes of symplectic frames induced by any single global Galois element have the same determinant, its cyclotomic value. The quotient of their determinants is one.

For \(P_+\) the same \(q\mid a\) is a tested pole. The [tested Tate period](../notes/2026-12-08-full-local-frey-torsion-at-the-original-prime-two-and-the-endpoints.md) on the actual split side gives scalar Frobenius on \(F^{(e)}[P]\) exactly when \(2\) is a \(P\)-th power. Indeed the two period classes after the original \(4[2]+3[3]=0\) relation are \(-(36+8j)[2]/3\) and \((4j-18)[2]/3\), whose coefficients are units for \(p>37,j=1,5\). In the original signed-pole dichotomy the class \(q=1\bmod p\) is the split one; \(q=-1\bmod p\) is different at an odd \(p\). Here the \(P\)-power prescription on \(2\) forces the scalar, whereas the prescribed \(F[P]\) Frobenius is non-scalar. At every lower layer it is identity. This tests the other half at the same fixed prime.

## Realizing every depth simultaneously with the rational residue conditions

The [two residual image calculation](../notes/2026-12-08-norm-one-power-residues-at-both-classes-of-inert-opposite-poles.md) gives the full product \(\operatorname{SL}_2(\mathbf F_p)^2\) over \(\mathbf Q(\mu_p)\) on \(F[p],B[p]\). Its individual factors use irreducibility and the transvection at three. The possible projective Goursat relation is excluded by the Frobenius traces \(-2,0\) at five, which have different projective invariants for \(p>37\). This residual product stays full on restriction to \(\mathbf Q(\mu_P)\), since it is perfect and the extension is abelian. At level \(P\) the joint image there is contained in \(\operatorname{SL}_2(R_h)^2\) by the determinant. We give the lifting argument for equality.

Choose in the joint image a lift of \((I+N,I)\). Write the first component as \((I+pA)(I+N)\) modulo \(p^2\). In its \(p\)-th power the conjugates of \(A\) by \((I+N)^i\) have entries polynomial in \(i\) of degree at most two modulo \(p\), because \(N^2=0\). Their sum for \(0\le i<p\) vanishes as \(p>3\). The first component to this precision is \(I+pN\), and the second is \(I\). Conjugating by the residual product and multiplying gives all of \(\mathfrak{sl}_2(\mathbf F_p)\) in the first layer with zero second component: conjugates of \(N\) span it, by the lower triangular unipotents and the matrix interchanging the two lines. Interchanging factors gives the second summand. Taking \(p\)-th powers sends \(I+p^rA\) to \(I+p^{r+1}A\bmod p^{r+2}\) for \(r\ge1\), producing every subsequent pair of graded kernels. Induction on the layer now gives the full finite product.

This product is perfect. Over the local ring \(R_h\), elementary upper and lower unipotents generate \(\operatorname{SL}_2\) by row elimination. Their entries can all be obtained as commutators with \(\mathrm{diag}(2,1/2)\), since \(4-1\) and \(1/4-1\) are units. Thus its division field over \(\mathbf Q(\mu_P)\) has trivial intersection with any solvable Galois extension of that base.

Take \(K=\mathbf Q(\mu_{24P})\). The five classes \(2,3,g,u_2,u_6\) have Kummer group \((\mathbf Z/P)^5\) over \(K\), as proved in the [three-unit theorem](../notes/2026-12-08-three-norm-one-units-at-a-split-opposite-pole.md). Its radical extension is Galois and solvable over \(\mathbf Q\). Adjoin any prescribed finite Galois \(2\)-power extension on which Frobenius is required to be trivial, including the splitting field of \(T^4-3\) and both curves' \(4\)-division fields if desired. The latter have \(2\)-power degree since both curves have rational two-torsion, and the higher reduction kernel is a \(2\)-group. Their compositum over \(K\) leaves all five odd-primary Kummer coordinates independent by coprime degrees. Prescribe the first two to vanish and the last three as above, while fixing \(K\) and the indicated \(2\)-extensions. The Kummer symbols evaluated at split primes are the classes in \(V_P\) relative to the common choice of generator, by the power-residue map \(x\mapsto x^{(q-1)/P}\). Perfectness gives independence of the full two-module Frobenius choice. Chebotarev supplies positive density for the conjugacy class in the joint finite Galois extension. With both \(4\)-division fields split, the traces are two modulo four on each curve, hence agree modulo \(4P\) as asserted.

This proves a failure of the original marked compatibility that first appears at the prescribed power, even with full unmarked compatibility at that power. Its application to a rational parameter requires \(q\) to divide the stated original endpoint.


## Dependence on full prime-power comparison

The common-exponent input above is a full representation theorem, proved in [the common perfect-power exponent](../notes/2026-12-08-the-common-perfect-power-exponent-in-the-original-half-point-comparison.md). To apply it here, regard the original \(P\)-level equation as its \(p\)-level equation with endpoint bases \(a^{p^{h-1}}\) and \(b^{p^{h-1}}\). The gcd of the valuations of the latter endpoint is multiplied by \(p^{h-1}\). Its comparison modulus, the prime-to-\(30\) part of \(p\) times that gcd, is consequently divisible by \(p^h\). The resulting full module isomorphism then restricts to \(P\)-torsion.

This input uses Dahmen--Yazdani, [*Level lowering modulo prime powers and twisted Fermat equations*, Theorem 2 and Remark 4](https://arxiv.org/abs/1009.0284). The conductor factorization, strong residual irreducibility, exact fixed-level form, and unramified coefficient prime are verified in the cited source. The prime-power conclusion here is not deduced from equality of traces modulo \(p\).

For clarity, the elementary lifting and symplectic computations do not rely on a finite search. For \(T=\left(\begin{smallmatrix}a&b\\c&e\end{smallmatrix}\right)\), the equation
\[
 TN=dNT
\]
gives \(c=0\) and \(a=de\). When \(T\) is invertible, its determinant is \(de^2\). At the prescribed top level the original intertwiner equation reduces to this equation modulo \(p\), whereas at every smaller level both Frobenius matrices are the identity. This proves the claimed strict change at that depth. The image lifting uses the vanishing of \(\sum i^r\) in \(\mathbf F_p\) for \(r=0,1,2\), valid for every \(p>3\), and all higher layers follow by \(p\)-th powers. Neither argument places an upper bound on \(h\).

The root audit checked the entire source, the two preceding full local/common-exponent proofs, the residual product and Kummer dependencies, and the primary prime-power level-lowering hypotheses. The conclusions remove endpoint support satisfying the stated marked obstruction; they leave endpoint supports outside that set and the original global existence problem in [open.md](../open.md).
