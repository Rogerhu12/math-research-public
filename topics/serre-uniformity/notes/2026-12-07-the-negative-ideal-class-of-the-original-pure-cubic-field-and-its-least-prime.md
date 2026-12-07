# The negative ideal class of the pure cubic field at the original marked comparison

Let \(u,v\) be relatively prime positive integers prime to six, with \(u\ne v\). Write \(S=u^2-v^2,\ D=u^2+v^2,\ c=2uv/S\), and put
\[
 C:y^2=x^3-3S^2x+2DS^2,\qquad J=-432S^2/(uv)^2 .
\]
Suppose a rational non-CM elliptic curve of invariant \(J\) has an exceptional \(p>37\) of attained nonsplit-normalizer depth \(h\). Put \(F=\mathbf Q(\gamma)\), where \(\gamma^3=c\) is real. The following statements hold for every such \(p^h\). The character and the integer on the right are fixed by the original \(u,v\).
\[
 \begin{gathered}
 F(\sqrt{1+\gamma^2})/F\text{ is a nontrivial everywhere unramified quadratic extension},\\
 \mathfrak q\text{ negative for this extension},\quad q\mathbf Z=\mathfrak q\cap\mathbf Z
       \quad\Longrightarrow\quad 16q\ge p^{2h},\\
                  p^{2h}\le {128\over9\pi}\sqrt{|\operatorname{disc}F|}.
                                                        \tag{1}
 \end{gathered}
\]
In particular every prime ideal over any \(q<p^{2h}/16\) splits in this *specified* quadratic extension. This statement also holds for a prime ideal of residue degree two or three over \(q\). In (1) one can also bound \(p^{2h}\) by \((128\sqrt3/(3\pi))\prod_{\ell:\,3\nmid v_\ell(c)}\ell\). The small-prime conclusion uses ordinary ideal classes without a ray modulus. The comparison involves a single actual prime power at a time. [R2040](../results/R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) gives an effective bound on the product of *all* original depths with an additional logarithmic factor on this family. The original square-coefficient twist supplies the single-depth bound and the condition on every negative prime ideal. [R2106 and the two-contact certificate](2026-12-07-the-level-972-certificate-for-square-c4-and-a-numerator-cube-away-from-six.md), [the marked full-depth comparison](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md).

## The two blocks

In a true exceptional case \(J\) is not a rational cube. Indeed R2106 requires some \(\ell\ge5\) with \(3\nmid v_\ell S\), and at that prime \(v_\ell J=2v_\ell S\). Since \(J=-1728/c^2\), the field \(F\) is a pure cubic field of signature \((1,1)\), equal to \(\mathbf Q(\sqrt[3]J)\). By R2040 §1, the projective three-torsion of \(C\) gives a full \(S_4\) extension. The four roots of its three-division polynomial correspond to the four lines in \(C[3]\). After division by the leading coefficient this polynomial is
\[
 x^4-6S^2x^2+8DS^2x-3S^4 .
\]
For the partition into two blocks \(\{x_1,x_2\},\{x_3,x_4\}\) the sums of the two blocks are opposites. The three different squared sums \(y\) solve
\[
 y(y-6S^2)^2+12S^4y-64D^2S^4=0,\qquad
              (y-4S^2)^3=64S^4(D^2-S^2).
\]
Their real value is \(4S^2(1+\gamma^2)\). The stabilizer of this partition is \(D_8\); its sign on the two blocks is the character of \(F(\sqrt{1+\gamma^2})/F\). This sign is nontrivial on \(D_8\), so the extension is quadratic.

There is also an unconditional elementary check on the rational three-lines on this parametrized source. Set \(x=SX\) in the quartic. A rational root would satisfy
\[
     (u/v)^2={(X+1)^3(X-3)\over (X-1)^3(X+3)}.
\]
Values \(X=\pm1,\pm3,0\) give no root for the coprime nonzero \(u,v\) under consideration. Otherwise the equation gives \(Y^2=(X^2-1)(X^2-9)\). Set \(Z=2+12/(X-3),\ W=6Y/(X-3)^2\); then
\[
                         W^2=Z(Z+1)(Z+4).
\]
The 2-isogenous curve is \(W^2=Z^3-10Z^2+9Z\). In ordinary rational two-isogeny descent the square-class image for the first curve has order four: the only candidates are \(\pm1,\pm2\), and \(-1\) and \(2\) occur. For the second curve all nonzero coordinates are positive, and the class \(3\) would give \(N^2=3U^4-10U^2V^2+3V^4\) with coprime \(U,V\). Modulo 3 at least one of them is divisible by 3, then the right side has 3-adic valuation one. Thus the second image is trivial, giving rank \(0\) by the two-isogeny formula. Reduction at the good prime 5 injects rational torsion and gives eight points. The eight rational points are infinity, the three roots, and the four points with \(Z=2,-2\). They give only \(X=\pm1,\pm3,0,\infty\) on the smooth projective quartic. In particular the rational three-torsion in the comparison theorem belongs to the CM target. The source \(C\) itself has no rational three-isogeny.

## The ideal character has no bad finite prime

The square classes of \(1+\gamma^2\) and \(1+\gamma^{-2}\) coincide. At any odd prime where \(v(\gamma)\ne0\) one class has a representative in \(1+\mathfrak m\) and is a square. This treats all primes over the odd factors of \(uvS\), including three, since \(3\mid S\) and \(3\nmid uv\). At two use the valuation extending \(v_2(2)=1\). The actual dyadic table on this negative-square branch gives \(w=v_2 S\ge5\). Thus \(v_2(\gamma^{-2})=2(w-1)/3>2\), and Hensel's lemma again gives a square. At the real place \(1+\gamma^2>0\).

At any other prime \(\gamma\) is a unit. The norm of \(1+\gamma^2\) is \(1+c^2=(D/S)^2\), so at odd primes not dividing \(D\) the extension is unramified. If \(q\mid D\), then \(q\nmid6uvS\) and \(c^2=-1\bmod q\). The cubic \(X^3-c\) is separable at \(q\) and its root order is maximal there by its unit discriminant. A root with \(1+X^2=0\) necessarily equals \(-c\). Conversely this root indeed works. There is exactly one prime over \(q\) at which \(1+\gamma^2\) vanishes, it has residue degree one, and its valuation is \(2v_qD\) by the norm formula. The other valuations are zero. Even valuation suffices for the quadratic extension to be unramified at every prime over this odd \(q\). This proves the class-field assertion, and also proves actual splitting at all primes over \(6uvS\).

## Frobenius and the comparison curve

Let the ideal character of the quadratic extension be negative at \(\mathfrak q\mid q\), of residue degree \(f\). The previous section shows \(q\nmid6uvS\). The denominator congruences give \(p\mid S\), so \(q\ne p\). Since the discriminant of \(C\) is supported on \(6uvS\), the curve is good at \(q\) and the projective three-division field is unramified there. Choose an arithmetic Frobenius \(g\) of \(q\) compatible with \(\mathfrak q\). Then \(g^f\) stabilizes the selected partition and exchanges its two blocks. It fixes none of the four lines of \(C[3]\), so \(g\) cannot fix one either. In particular the characteristic polynomial of \(g\) on \(C[3]\) does not have 1 as a root.

The previous marked comparison gives a rational \(A:y^2=x^3+b^2\), of varying \(b\), with \(A[p^h]\simeq C[p^h]\), and with rational point \((0,b)\) of order three. The finite potentially good inertia on \(A\) at \(q\ge5\) has order prime to \(p\); since its action on \(A[p^h]\) is trivial, \(A\) also has good reduction. Its characteristic polynomial at \(q\) has a root 1 modulo 3. Both curves have determinant \(q\) there. Consequently their integer traces differ modulo 3, while their difference is a multiple of \(p^h\). Hasse's bound gives \(p^h\le4\sqrt q\).

Take any ordinary ideal class on which the quadratic character is negative. Minkowski's ideal class bound gives an integral representative of norm \(\le (4/\pi)3!/3^3\sqrt{|\operatorname{disc}F|}\). It has a negative prime factor. Combining this with the preceding bound proves (1). For the stated radical version, write \(F=\mathbf Q(\sqrt[3]{m n^2})\) for coprime positive squarefree \(m,n\), absorbing signs and rational cubes and using all primes, including 2 and 3. The integral lattice with basis \(1,\sqrt[3]{mn^2},(\sqrt[3]{mn^2})^2/n\) has discriminant \(-27(mn)^2\); the field discriminant divides it. This proves the asserted upper bound without a discriminant congruence case distinction.


## Fixed local cubic classes on the actual marked target

Write \(A=A_{b^2}\) as above. Its cubic class satisfies the following simultaneous equalities, with the same \(b\) throughout:
\[
              [b/S]_q=[2v]_q,\qquad q=7,13,37, \qquad
              [b]_3=[S\sqrt{2D}]_3^{\ \pm1},               \tag{2}
\]
where the groups are the rational local multiplicative groups modulo cubes. The sign at three need not be chosen elsewhere; changing the square root in (2) has no effect. These constraints retain the unit class, in addition to the valuation. In particular if one normalizes \(b\) to be a positive cube-free integer, at the three split auxiliary primes its valuation is the unique representative in \(\{0,1,2\}\) of \(v_q S\) modulo three.

For each \(q=7,13,37\) the marked comparison forces \(q\mid S\). Hensel's lemma gives \(b'=S\sqrt{2D}\in\mathbf Q_q\), since \(2D=4v^2\bmod q\). Over a common finite Galois extension containing a cube root \(z\) of \(b'\), the change \(x=z^2X,y=z^3Y\) gives the same smooth reduction \(Y^2=X^3+1\) for \(C\) and \(A_{b'^2}\): the extra coefficient has valuation \(2v_q S/3>0\). The change has the same descent action on the two reductions. Specialization on their prime-to-\(q\) torsion identifies the \(p^h\)-representations over \(\mathbf Q_q\). As \(q\) splits in \(M\), the \(A_{b^2},A_{b'^2}\) representations at this prime factor on two labelled CM lines over \(\mathbf F_{p^2}\) after reduction modulo \(p\). On each line they are twists of the corresponding \(A_1\) character by a character of order dividing three. If the two labels could be interchanged on matching the multisets, cubing would give \(\pi_q^3=\bar\pi_q^3\bmod p\), where \(\pi_q\) is the CM Frobenius on \(A_1\). Up to conjugation and a sixth root of unity it equals \(2+\sqrt{-3},1+2\sqrt{-3},5+2\sqrt{-3}\), respectively. Multiplying by a sixth root changes both cubes by the same sign. Their cube coefficients of \(\sqrt{-3}\) are \(9,-18,126\). No \(p>37\) divides the difference of the two cubes. Thus the labelling is unique, and the two cubic characters coincide on the entire local Galois group. This is equality of \([b]_q,[b']_q\); the unit quotient \(\sqrt{2D}/(2v)\) is a cube since it may be chosen \(1\bmod q\).

At three write \(s=v_3 S\ge1\). Again \(b'=S\sqrt{2D}\) belongs to \(\mathbf Q_3\). Take \(\delta^3=-b'^2,\ \lambda^4=3\delta^2\). Under \(x=\delta+\lambda^2X,\ y=\lambda^3Y\), the \(A_{b'^2}\) equation becomes \(Y^2=X^3+(3\delta/\lambda^2)X^2+X\), with smooth reduction. The linear and constant differences on \(C\) have valuations \(2s/3\) and \(2s/3-1/2\), both positive. The descent translation \((\sigma\delta-\delta)/\lambda^2\) is integral since \(v_3(\zeta_3-1)=1/2\); the scalings and translations on both models coincide. Therefore the two \(p^h\)-modules on \(\mathbf Q_3\) agree. On the inertia of \(M_3\), the base \(A_1\) has scalar image: the same good model uses \(\delta=-1\), a tame fourth root of 3, and the ramified quadratic \(M_3\) cuts the tame inertia index by two. The two cubic twist characters for \(b,b'\) on this group therefore agree up to inversion. The quotient with the chosen sign is an unramified anticyclotomic cubic character of \(M_3\). It is trivial because the ramified quadratic conjugation acts trivially on residual Frobenius and inversely on this cubic character. Finally \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\to M_3^\times/M_3^{\times3}\) is injective by the norm. This proves the last assertion of (2).
