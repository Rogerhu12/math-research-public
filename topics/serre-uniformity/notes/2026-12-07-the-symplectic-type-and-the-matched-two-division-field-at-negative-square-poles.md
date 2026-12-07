# The symplectic type and the matched two-division field at negative square poles

Let \(p^h\) be an attained exceptional nonsplit-Cartan depth, with \(p>37\). Use the negative-square pole setting of [the two rational points](2026-12-07-two-horizontal-tangents-and-the-selmer-group-of-the-original-eisenstein-comparison.md). Thus \(M=\mathbf Q(\zeta_3)\) is the original Cartan field, \(p\equiv2\bmod3\), \(u,v>1\) are coprime, and \((uv,6)=1\). Put
\[
 S=u^2-v^2,\quad D=u^2+v^2,\qquad
 C:y^2=x^3-3S^2x+2DS^2 .
\]
Write \(w=v_2S\ge5\). By [the rational three-kernel result](2026-12-07-a-rational-point-of-order-three-on-the-full-depth-eisenstein-comparison.md) there is a positive cube-free \(b\) and a \(G_{\mathbf Q}\)-module isomorphism \(C[p^h]\simeq A[p^h]\), where \(A:y^2=x^3+b^2\). All statements below concern this same \(A\). The original pole conditions give \(p^h\mid v_q(uv)\) and \(q\equiv\chi_{-3}(q)\bmod p^h\) at every \(q\mid uv\). In particular \(u=x^{p^h},v=y^{p^h}\) for positive coprime integers \(x,y\).

## 1. The local comparison at three determines the global symplectic type

The determinant of every \(G_{\mathbf Q}\)-isomorphism \(C[p^h]\to A[p^h]\), measured in symplectic bases, is a square in \((\mathbf Z/p^h)^\times\).

Set \(b'=S\sqrt{2D}\in\mathbf Q_3\). The square root exists since \(3\mid S\) and \(2D\equiv 4v^2\bmod3\). The comparison in [the cubic descent note, Section 3](2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md) gives \([b]_3=[b']_3\) in \(\mathbf Q_3^\times/\mathbf Q_3^{\times3}\). In particular \(A_{b'^2}:y^2=x^3+b'^2\) is isomorphic to \(A\) over \(\mathbf Q_3\). The isomorphism on \(p^h\)-torsion between \(C\) and \(A_{b'^2}\) used in that comparison preserves the Weil pairing. Indeed both curves have the same smooth special fibre over a common finite extension, with the same descent action. Specialization is an isometry for the prime-to-three Weil pairing, and the identification of the two special fibres is an isomorphism of elliptic curves sending origins to origins. Composing with the rational local isomorphism of the CM models gives a symplectic \(G_{\mathbf Q_3}\)-isomorphism.

To determine its centralizer modulo \(p\), take \(\lambda_0^2=\sqrt{-3}\) and \(L=M_3(\lambda_0)\), of residue field \(\mathbf F_3\). The reference \(A_1:y^2=x^3+1\) has good reduction \(Y^2=X^3-X\) there. Its degree-one Frobenius eigenvalues on the two CM lines have ratio \(-1\), by the count of four points over \(\mathbf F_3\). A cubic twist multiplies that ratio by a cube root of unity. Thus a lift of this Frobenius in \(G_L\) acts on \(A[p]\) by a nonscalar element in the nonsplit Cartan \(\mathbf F_{p^2}^\times\). Its centralizer is that Cartan. An element of \(G_{\mathbf Q_3}\setminus G_{M_3}\) exchanges the two CM lines, so the simultaneous centralizer consists of scalars. Every isomorphism restricted to this decomposition group consequently has the same symplectic type as the isomorphism constructed above. A unit which is a square modulo the odd prime \(p\) is a square modulo \(p^h\).

## 2. Every reversed cubic inertia prime is a quadratic residue

For \(q\ge5,\ 3\nmid v_qS\) put \(s_q=v_qS\). The matching exponents satisfy \(v_qb\equiv \pm s_q\bmod3\). Call the prime reversed if \(v_qb\equiv-s_q\bmod3\). The prime \(p\) cannot be reversed, by its actual local comparison. For every reversed \(q\) one has
\[
                           \left(\frac{q}{p}\right)=1.                    \tag{1}
\]
When \(q\) splits in \(M\), one also has \(q\ge 3p^{2h}/4\).

Indeed \(2D=4v^2+2S\) has a square root in \(\mathbf Q_q\) congruent to \(2v\bmod q\). Write \(b'_q=S\sqrt{2D}\). Over an extension containing \(\lambda^3=b'_q\), both \(C\) and \(A_{b_q'^2}\) reduce under \(x=\lambda^2X,\ y=\lambda^3Y\) to \(Y^2=X^3+1\), with the same descent action. The linear coefficient of the scaled \(C\) has positive valuation \(2s_q/3\). As in Section 1 this identifies their \(p^h\)-torsion symplectically over \(G_{\mathbf Q_q}\). On inertia the cubic twists by \(b\) and \(b'_q\) have opposite nontrivial characters on the specified CM line at a reversed prime. Thus a comparison between them exchanges the two CM lines.

If \(q\) splits, the ratio of the Frobenius eigenvalues of \(A_1\) is \(\pi/\bar\pi\) for an Eisenstein integer of norm \(q\). Both twisting characters have order dividing three. Exchanging the lines therefore gives \((\pi/\bar\pi)^3=1\bmod p^h\). The three roots of unity modulo \(p^h\mathcal O_M\) of order dividing three lift uniquely to \(\mu_3(M)\). Choose \(\epsilon\in\mu_6(M)\) so that \(\epsilon\pi\equiv\overline{\epsilon\pi}\bmod p^h\). If \(\epsilon\pi=X+Y\zeta_3\), then \(p^h\mid Y\) and \(Y\ne0\), since \(q\) is not a rational square. The norm is a nonzero square modulo \(p\) and is at least \(3Y^2/4\), proving both assertions for split \(q\).

If \(q\) is inert, use one symplectic identification over \(\overline{\mathbf Q}_q\) of each twist with \(A_1\), from its actual cube root. These identify the modules with the same \(\mathbf F_{p^2}\)-line modulo \(p\). Write \(\sigma(z)=z^p\). Arithmetic Frobenius on \(A_1[p]\) is \(c\sigma\) with \(N(c)=-q\bmod p\), by its trace zero and determinant \(q\). It acts on the two twists by \(c_1\sigma,c_2\sigma\), where \(c_i/c\in\mu_3\). The line-exchanging local comparison has the form \(a\sigma\), so \(a^{p-1}=c_1^p/c_2\), which belongs to \(c^{p-1}\mu_3\). Since \(3\mid(p+1)/2\), raising this relation to \((p+1)/2\) gives
\[
  \left(\frac{N(a)}p\right)=\left(\frac{N(c)}p\right)
                        =\left(\frac{-q}p\right).
\]
The determinant of \(\sigma\) is \(-1\). The symplectic type of this line-exchanging comparison is therefore \((q/p)\). Section 1 fixes it to \(+1\), proving (1).

## 3. Equality of the two genuine two-division fields

Suppose
\[
                        \mathbf Q(C[2])=\mathbf Q(A[2])
\]
and the common extension of \(M\) has degree three. There is an actual choice
\[
                 F\in\{u+v,u-v\}\quad\hbox{with}\quad[b/S]=[F]
                   \quad\hbox{in }\mathbf Q^\times/\mathbf Q^{\times3}. \tag{2}
\]
For either of the two signs of \(u-v\) this defines the same class. The choice does not vary with the place.

To verify (2), put \(U=u+v,\ V=u-v\) and \(z^3=U/V\). A root of the cubic for \(C[2]\) is \(-S(z+z^{-1})\), by \(S=UV\) and \(z^3+z^{-3}=2D/S\). Its splitting field over \(M\) is \(M(z)\) in the nontrivial case. For \(A\) the splitting field is \(M(\sqrt[3]b)\). Equality says \([b]=[U/V]^{\pm1}\) over \(M\) and also over \(\mathbf Q\), since the quadratic extension preserves injectivity on cubic classes. Dividing by \(S=UV\) gives \([F]=[V]\) or \([U]\).

One then has
\[
             v_2F\equiv1\bmod3,\qquad 3\mid v_3F,\qquad 3\mid v_pF.     \tag{3}
\]
For the first assertion, \(D/2=v^2+S/2\equiv v^2\bmod16\) since \(w\ge5\), so \(b'_2=S\sqrt{2D}\) is in \(\mathbf Q_2\) with valuation \(w+1\). The common good reduction used at 2 is \(Y^2+Y=X^3\) after \(\lambda^3=2b'_2,\ x=\lambda^2X,\ y=\lambda^3(Y+1/2)\). This is also the good model for \(A_{b_2'^2}\); for \(A\) replace \(b'_2\) by \(b\). Equivalently \(A_4:y^2=x^3+16\) is the good reference at 2. Over the unramified quadratic extension the cubic inertia characters in the comparison coincide or are inverse, with a trivial character on one side exactly when the other is trivial. Thus \(v_2 b+1\equiv\pm(w+2)\bmod3\). Subtracting \(w\) gives \(v_2 F\equiv 1\) or \(w\bmod3\). The two possible valuations are exactly 1 and \(w-1\). Their residues have only 1 in common with the allowed pair of residues. At 3, Section 1 gives \(v_3b\equiv v_3S\bmod3\). At \(p\) this follows from the actual good supersingular comparison in the rational three-kernel result.

In particular, when \(w\not\equiv2\bmod3\), \(F\) must be the factor of 2-adic valuation exactly one. The prime divisors 3 and \(p\) divide the same one of \(u+v,u-v\), since the pole conditions give
\[
                  u\equiv\chi_{-3}(u),\quad v\equiv\chi_{-3}(v)
                         \pmod {p^h}.
\]
If \(3\nmid v_3S\) or \(3\nmid v_pS\), (3) forces \(F\) to be the other factor. Consequently
\[
 \left.
 \begin{array}{c}
  w\not\equiv2\bmod3,\\
  3\nmid v_3S\ \text{or}\ 3\nmid v_pS
 \end{array}\right\}
 \quad\Longrightarrow\quad
                   \left(\frac{3}{uv}\right)=+1                       \tag{4}
\]
on the equal-field branch. Indeed the factor of 2-adic valuation one is \(u+v\) exactly when \(u,v\) agree modulo four. The factor prime to 3 is \(u+v\) exactly when \(u,v\) agree modulo three. Agreement of these two tests is \(\chi_{-4}(uv)\chi_{-3}(uv)=+1\). The earlier direct condition on \(p\equiv5\bmod12\) for the full negative-square locus already imposed this particular sign there. Formula (4) also covers \(p\equiv11\bmod12\) on the stated equal-field branch.

## 4. A necessary divisor of the original integer roots

At every \(q\ge5\) dividing \(F\) with \(3\nmid v_qF\), one has \(v_qS=v_qF\) since \((U,V)\mid2\). Equation (2) gives \(v_qb\equiv2v_qF\), so this \(q\) is reversed. In particular \(q\ne p\) and \((q/p)=1\). Write
\[
                 B_F=\frac{|F|}{2^{v_2F}3^{v_3F}p^{v_pF}} .
\]
If \((B_F/p)=-1\), there exists a prime \(q\ge5\), \(q\ne p\), with
\[
 \left(\frac qp\right)=-1,\qquad v_qF\equiv3\bmod6 .
\]
Moreover the same prime divides the original \(x+y\) or \(x-y\) with exactly that valuation, according as \(F=u+v\) or \(u-v\). Indeed \(x/y\bmod q\) has order dividing \(2p^h\). If that order is divisible by \(p\), then \(q\equiv1\bmod p\), which would make \(q\) a square modulo \(p\). Thus \(x/y\equiv-1\) for the plus factor and \(+1\) for the minus factor. The prime is odd and coprime to \(p\), so lifting the exponent gives the valuation equality.

For example, suppose \(p\equiv11\bmod12,\ u,v\equiv2\bmod3,\ v_2(u+v)=1\), and \(w\not\equiv2\bmod3\). Then \(F=u+v\), the numerator \(F/2\) is prime to \(6p\), and \(F/2\equiv-1\bmod p\). A matching of the two two-division fields forces an odd prime occurring to exponent \(3\bmod6\) in \(x+y\). The same conclusion holds with \(w\) unrestricted if instead \(3\nmid v_3S\) or \(3\nmid v_pS\). Thus a square-free or cube-free odd part of \(x+y\) excludes the matched field in this case even when both contact products and the number of split poles are unbounded. If the two-division fields differ, the estimates for that separate case must be applied to their genuine characters. None of the arguments here asserts a bound on \(p\) merely from the absence of a match.

## 5. The sum of the two original points has no rational half

In this and the following section allow \(u,v>0,\ u\ne v\), including \(u=1\) or \(v=1\). Keep \(\gcd(u,v)=1\) and \((uv,6)=1\). The assertions of this section require no exceptional prime. Write \(U=u+v,\ V=u-v\). The horizontal tangent points \(P_+=(S,2vS)\) and \(P_-=(-S,2uS)\) have sum
\[
             P=(V^2,-4uvV)\notin 2C(\mathbf Q).                       \tag{8}
\]
Indeed if \(2Q=P\), the tangent at \(Q\) passes through \(-P\) and has a rational finite slope \(m\). For \(y^2=x^3+A x+B\) and \(P=(x_0,y_0)\), substituting this line in the cubic and requiring a repeated residual intersection gives
\[
 m^4-6x_0m^2-8y_0m-3x_0^2-4A=0.
\]
Set \(k=m/V,\ z_0=U/V\). The equation reads
\[
                (k+1)^3(k-3)+4(2k+3)z_0^2=0.
\]
Neither \(k=-1\) nor \(2k+3=0\) is possible. Then
\[
 X=-2k-2,\qquad Y=4z_0(2k+3)/(k+1),\qquad Y^2=X(X-1)(X+8).
\]

Here the entire rational point computation takes a two-isogeny descent. Write the last cubic as \(X^3+7X^2-8X\), and its quotient by \((0,0)\) as \(X^3-14X^2+81X\). For a curve \(y^2=x^3+a x^2+b x\) the isogeny descent sends a point to \(x\bmod\mathbf Q^{\times2}\), with \((0,0)\) sent to \(b\). Every class has a square-free signed representative \(d\mid b\), and the corresponding equation is \(n^2=d l^4+a l^2h^2+(b/d)h^4\) with coprime \(l,h\). In the first descent the class \(-1\) is impossible modulo three, since \(-l^4+7l^2h^2+8h^4\equiv2\bmod3\) whenever at least one of \(l,h\) is a unit. The class \(-2\) occurs at \((0,0)\), so the image is exactly \(\{1,-2\}\). In the dual descent the factor \(X^2-14X+81\) is everywhere positive on the real line, hence the image is contained in \(\{1,3\}\), and \((3,12)\) supplies the second class. The product of the two image orders is \(4\), giving rank zero by the isogeny descent formula. Good reduction at five has eight points: the roots modulo five are \(0,1,2\), and each of \(3,4\) has two lifts. The kernel of reduction over \(\mathbf Q_5\) has no torsion by the formal logarithm. Thus all rational points are
\[
 O,\ (0,0),\ (1,0),\ (-8,0),\ (4,\pm12),\ (-2,\pm6).
\]
The only nondegenerate parameters are \(z_0=\pm2,\pm1/2\). Since \(u,v>0\), one has \(|z_0|>1\); hence \(u=3v\) or \(v=3u\), contrary to \((uv,6)=1\). This proves (8), even when every pole is split multiplicative.

## 6. The first escaping level is four and its quadratic conductor is explicit

Return to the original exceptional setting. Let \(F=\mathbf Q(z)\) with \(z^3=U/V\). This is the cubic field of a nonzero two-torsion point, with splitting field of group \(S_3\) as in [R2094, Theorem B](../results/R2094-positive-numerator-support-and-the-first-escaping-dyadic-stratum.md). The order-four calculation below more generally needs just this cubicity. The level-four image already escapes every nonsplit Cartan normalizer. Its canonical \(S_4\)-quotient gives the nontrivial quadratic extension
\[
       L=F\bigl(\sqrt{z^4+z^2+1}\bigr),\qquad
       N_{F/\mathbf Q}\mathfrak d_{L/F}=\operatorname{sf}(uv)^2.       \tag{9}
\]
Here \(\operatorname{sf}\) means the positive square-free part. The unique real place splits. In particular, if both \(u\) and \(v\) are squares, the ordinary class number of \(F\) is even. There is no restriction on the size of \(R\), the splitting types of the poles, or the comparison between the two cubic division fields. In the matched case of Section 3 this also determines when the odd-class-number input for the [comparison two-descent](2026-12-07-the-size-and-three-descent-of-the-original-cubic-twist-at-negative-square-poles.md) is unavailable.

To identify the quotient, realize the residual two-dimensional space as \(\mathbf F_4\). The order of \(G=\mathrm{GL}_2(\mathbf Z/4)\) is \(16\cdot6=96\). In this group \(N'=1+2\mathbf F_4\) is normal: conjugation preserves the residual algebra generated by the unique subgroup of order three in \(\mathrm{GL}_2(\mathbf F_2)\). The kernel \(N'\) has order four. The Teichmüller units of order three and conjugation in the unramified quadratic algebra lift a complement \(S_3\), and the quotient is \((M_2(\mathbf F_2)/\mathbf F_4)\rtimes S_3=S_4\) in its affine four-letter action. The nonsplit Cartan normalizer has order \(2\cdot12=24\) and maps to a point stabilizer \(S_3\). The three nonzero residual two-points correspond equivariantly to the three partitions of the four letters into two pairs. Fix one residual point \(T=(e,0)\), where \(e=-S(z+z^{-1})\). Write \(f(X)=X^3-3S^2X+2DS^2\).

For the stabilizer of \(T\), the sign of the permutation of the two cyclic subgroups of order four above \(T\) has square class \(f'(e)\): the two abscissae are \(e\pm\sqrt{f'(e)}\) by the duplication formula in the equation translated to \(T\). Multiply this sign by the determinant character modulo four and the sign of the mod-two permutation. The product descends to the partition stabilizer \(D_8\) in the quotient. In fact \(1+2a\in N'\) exchanges the two lifts exactly when \(a\in\mathbf F_4\setminus\mathbf F_2\), exactly the elements with trace one and determinant \(3\bmod4\). To check the descended character, take a Teichmüller lift of the chosen residual vector as basis element \(1\) in the unramified quadratic algebra. In the basis \((1,\zeta_3)\) its conjugation has matrix \(\left(\begin{smallmatrix}1&-1\\0&-1\end{smallmatrix}\right)\). It fixes both four-lines \(\langle1\rangle,\langle1+2\zeta_3\rangle\), has determinant \(-1\), and transposes two residual vectors. It induces a transposition in \(S_4\) on which the product is \(+1\), and the two transpositions in this \(D_8\) are conjugate in \(D_8\). The product is nontrivial: \(1+2B\) with \(B=\left(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\right)\) exchanges the lifts and has both other signs positive. The resulting character is precisely the sign for interchanging the two blocks of the partition, since their two internal transpositions generate its kernel.

For the original curve the two correcting characters have square classes \(-1\) and \(-3\), respectively. Thus the field over \(F\) for the block interchange has square class
\[
       3 f'(e) \sim e^2-S^2=(S-e)(-S-e).
\]
This is exactly the two-descent class of \(P_++P_-\): ordinary full two-descent over the cubic algebra sends \(Q\) to \(x(Q)-e\), is a homomorphism, and has kernel \(2C(\mathbf Q)\). For completeness, the exact sequence \(0\to C[2]\to\operatorname{Res}_{F/\mathbf Q}\mu_2\xrightarrow{N}\mu_2\to0\) splits by the diagonal copy of \(\mu_2\) since \([F:\mathbf Q]=3\); hence this cubic-algebra test loses no rational Kummer class. Substituting \(e=-S(z+z^{-1})\) yields \(e^2-S^2=(S/z)^2(z^4+z^2+1)\). By (8) this class is nontrivial. A subgroup of \(S_4\) surjecting to the residual \(S_3\) is either all of \(S_4\) or a point-stabilizer complement, since \(S_3\) acts irreducibly on the normal four-group. The intersection of any point stabilizer with any partition stabilizer has order two, generated by an internal transposition. A complement therefore makes the block character trivial. The true quotient is the full \(S_4\), proving the claimed first escaping level.

It remains to compute its actual conductor. Factor
\[
 z^4+z^2+1=(z^2+z+1)(z^2-z+1)
           =\frac{z^3-1}{z-1}\frac{z^3+1}{z+1}.
\]
At an odd place where \(v(z)>0\) both factors are units. Where \(v(z)<0\) they each have valuation \(2v(z)\). These cases include all places over three, since \(U,V\) have opposite divisibility by three. At every other odd prime away from \(uv\) the two factors are units by \(z^3-1=2v/V,\ z^3+1=2u/V\). If \(q\mid v\) then \(q\ge5\), and \(F\) is unramified above \(q\) since \(z^3-1\equiv0\bmod q\) has three distinct roots geometrically. More precisely \(U/V\equiv1\bmod q\), the simple root \(z=1\) gives a distinguished degree-one place, and the other two geometric roots account for total residue degree two. At that distinguished place \(z^2+z+1\) is \(3\bmod q\). On the complementary primes it has valuation exactly \(v_q(v)\); the other factor is everywhere a unit. For \(q\mid u\) the identical computation uses \(z=-1\) and \(z^2-z+1\). Thus a prime with \(v_q(uv)\) odd contributes precisely the complementary square-free divisor of norm \(q^2\), with tame quadratic discriminant exponent one at each of its places.

At 2 replace \(z\) by \(z^{-1}\) if necessary, which multiplies the radicand by a fourth power. Then \(v_2(z)=(w-2)/3\ge1\) with the normalization \(v_2(2)=1\), since \(w\ge5\) and \(\{v_2 U,v_2 V\}=\{1,w-1\}\). The radicand belongs to \(1+4\mathcal O_{F,2}\). Adjoining its square root gives at most an unramified quadratic extension, as follows from the integral equation \(H^2+H=(z^4+z^2)/4\) with unit derivative. Finally \(z^4+z^2+1\) is positive for real \(z\). This proves (9).

The four tangent slopes of Section 5 describe the four halves of \(P\). Their Galois action is an affine \(C[2]\)-action, with the same residual \(S_3\). The corresponding translation cocycle is the Kummer class of \(P\). Thus the cubic resolvent is \(F\), and the field of one slope is a quartic field with full \(S_4\) closure: otherwise the action would have a globally fixed half, as every complement fixes a letter. The block-interchange character of this affine action is the Kummer class evaluated at \(T\) by the Weil pairing. Indeed a translation interchanges the two cosets of the line generated by \(T\) exactly when its pairing with \(T\) is \(-1\); taking the stabilizer of \(T\) gives the same cocycle on the stabilizer, expressed by \(x(P)-e\) in full two-descent. Hence the induced three-dimensional representation is the standard four-letter representation. Its conductor-discriminant formula gives the exact absolute discriminant of the quartic slope field,
\[
      |\operatorname{disc}\mathbf Q(k)|=
      |\operatorname{disc}F|\,\operatorname{sf}(uv)^2.
\]

## 7. The exact denominator factor at the attained exceptional depths

Apply [R2095, equation (1)](../results/R2095-an-effective-linear-conductor-bound-at-the-first-dyadic-exit.md). Let \(P_M\) be the product of the highest attained depths at the exceptional primes for this curve with Cartan field \(M\). Its coefficient \(D\) in that result is \(3\). The positive contact product \(U_{\rm pos}\) is exactly \(R=\prod_{q\ge5,\ 3\nmid v_qS}q\), since \(J=-432 S^2/(uv)^2\) for this two-point family. At a pole \(q\mid uv\), the positive denominator valuation is \(2v_q(uv)\). Section 6 fixes the first escaping level at four, so R2095 uses \(e=m-1=1\) and its factor \(V_e\) is the square-free part of \(uv\). Consequently, with an effectively computable absolute implied constant,
\[
 P_M^2\ll R\,\operatorname{sf}(uv)\log^5\!\bigl(3R\,\operatorname{sf}(uv)\bigr).   \tag{10}
\]
For square \(u,v\) the right side is \(R\log^5(3R)\), independently of every pole, including poles of valuation prime to three. This bound applies also when the two-division fields of \(C\) and its CM comparison agree. It is obtained from the first escaping level and the two specified horizontal tangents, with no assumption on the ordinary class number. The evenness assertion in (9) is a consequence for the pure cubic field of the parameters themselves.

## 8. One denominator product for every positive square \(c_4\)

For a non-CM curve with \(c_4\) a nonzero rational square, use the coprime signed coordinates \(a,b\) of [R2108](../results/R2108-square-c4-at-full-depth-and-fixed-supersingular-reductions.md):
\[
 J=432(a+b)^2/(ab),\quad k=\mathbf Q(\sqrt{3ab}),\qquad
 R_+=\prod_{\substack{q\ge5\\3\nmid v_q(a+b)}}q,\qquad
 W_4=\prod_{\substack{q\ge5\\4\nmid v_q(ab)}}q .
\]
Let \(P_{\rm all}\) be the product of all attained maximal exceptional depths, with \(p>37\). For every \(\epsilon>0\),
\[
              P_{\rm all}^2\ll_\epsilon (R_+ W_4)^{1+\epsilon}.        \tag{11}
\]
The uniform constant in (11) is allowed to be ineffective. On the common-field branch the effective bound (10) holds with \(R=R_+\) and \(\operatorname{sf}(uv)\) replaced by \(W_4\). Poles of valuation divisible by four contribute nothing even if their valuations are prime to three.

Indeed R2108 gives the same Cartan field \(K\) for every exceptional prime of the curve, either \(I=\mathbf Q(i)\) or \(M\). When \(K\ne k\) the identity on \(k\) extends to an element acting nontrivially on this one field \(K\); this includes \(k=\mathbf Q\). Thus [R2098, equation (1)](../results/R2098-simultaneous-noncommon-cartan-quotients-without-even-pole-support.md) takes **all** the attained depths at once. Its positive contact product is \(R_+\), and its sign-field discriminant is at most \(24\prod_{q\ge5,\,2\nmid v_q(ab)}q\le24W_4\). This whole noncommon-field branch was already in R2098 and R2108.

If \(K=k=I\), the two square classes \(J-1728\) and \(J\) agree and equal \([-1]\). Consequently \(J\) is a negative square, and \(v_2J\) is even. The Gaussian row of R2108 therefore requires \(v_2J=6\). The dyadic unit \(s=\sqrt[3]{J}/4\) is \(7\bmod8\), since every odd unit equals its cube modulo eight. The order-eight inertia row of [R2102](../results/R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md) gives the local square class \(-3(s^2+3s+9)\equiv3\bmod8\), inconsistent with \(I_2\).

It remains to take \(K=k=M\). Now \(J=-3X^2,\ J-1728=-3Y^2\) with positive rational \(X,Y\), so \(Y^2-X^2=576\). Equivalently \(J=-432(t-t^{-1})^2\), with \(t=(Y+X)/24=u/v>1\) in lowest terms. In the \(a,b\) coordinates the two coprime absolute values are \(u^2,v^2\), in either order. Thus \(W_4\) is the square-free part of \(uv\) away from six. The curve \(C\) above has this \(J\), and its scalar quadratic twist to the original curve leaves the projective level-four quotient unchanged. R2094 gives the required full residual \(S_3\) on the two-torsion.

The tangent calculation in Section 5 used the prime-to-six hypothesis only at its last step, to remove \(t=3,1/3\). Here those values give \(J=-3072\); the specific curve \(C:y^2=x^3-192x+1280\) has good reduction at five. Its equation modulo five is \(y^2=x^3+3x\), with ten points and trace \(-4\). Five is inert in \(M\), so Frobenius would have trace zero modulo \(p\). The scalar quadratic twist to the given curve cannot alter this test. For every remaining actual input Sections 5–6 give the full mod-four \(S_4\)-quotient even when \(3\mid uv\); only the group calculation and (8) are needed. The first escaping level is four. R2095 then has \(D=3,\,U_{\rm pos}=R_+,\,V_1=W_4\) and proves the effective claim.

When \(W_4>1\) in the common branch, a pole already has valuation \(2\bmod4\), so R2094 previously forced the same first escaping level. The new part of (11) is the absence of every denominator prime on the common \(M\) branch when all its pole valuations away from six are divisible by four. Neither \(R_+\) nor \(W_4\) is bounded across this family.
