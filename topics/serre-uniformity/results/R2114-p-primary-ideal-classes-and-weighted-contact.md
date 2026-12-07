# R2114 应用附页：原二分三次域的两枚 p 主理想类与加权接触

**状态：已证明；尚未给出绝对异常素数界。** 本页沿用[R2114](R2114-fourth-power-contact-growth-from-the-two-actual-two-division-fields.md)的同一原负平方模型；不假设原二分域与 CM 靶的二分域匹配，也不假设 \(uv\) 是平方。冻结源 `ce71f418bab4fa39d1c3d893ead16781a64e8b83` / blob `e3825a92d1f97294059dc4fb4c636625247500bc`，26149字符 root 全文独核。

两枚实际理想的阶给新消费者。局部非剩余检测必须先在完整 \(P\) 级保留局部类，再取其抽象循环商；把原 Kummer 层先缩小可能错误地消掉检测。后面的加权不等式只用单位秩一和这两枚指定类的指数，并保留大立方分支。

## Two explicit ideal classes in the pure cubic field of the original two-division point

Let \(u,v\) be distinct positive coprime integers prime to six, \(U=u+v,\ V=u-v,\ S=UV,\ D=u^2+v^2,\ t=U/V\). Suppose \(J=-432S^2/(uv)^2\) has an actual exceptional nonsplit-normalizer level \(P=p^h,\ p>37\), for a non-CM rational curve. Write \(M=\mathbf Q(\omega)\), \(\omega=\zeta_3\), and \(F=\mathbf Q(z)\), where \(z=\sqrt[3]t\) is real. This is the cubic field of a nonzero two-point of \(y^2=x^3-3S^2x+2DS^2\). The [two linear contact theorem](../notes/2026-12-07-a-separate-active-prime-in-each-linear-factor-at-negative-square-poles.md) gives a prime outside six of noncube valuation in each of \(U,V\), so \(F\) is a cubic field of signature \((1,1)\). Its ordinary ideal class group is meant throughout. No equality of two-division fields between this curve and its CM comparator is assumed.

The pole conditions give \(u=x^P,v=y^P\), \(p\equiv2\bmod3\), \(p\nmid uv\), and \(q\equiv\chi_M(q)\bmod P\) for each prime \(q\mid uv\). Multiplication gives \(x,y\equiv\pm1\bmod P\), and lifting the exponent gives
\[
               s=v_p(S)=h+v_p(x^2-y^2)\ \ge 2h .
\]
The [Tate parameter condition](../notes/2026-12-07-the-tate-unit-at-negative-square-poles-and-an-obstruction-beyond-the-cm-rays.md) also gives \(432\in\mathbf F_q^{\times P}\) at every split pole \(q\mid uv\). Only the specified local consequences of the exceptional level are used. In particular an ideal-class condition deduced here need not suffice for the existence of an exceptional curve.

Two consequences at the full attained exponent are as follows.

1. If \(u\) and \(v\) each have a prime divisor split in \(M\) at which \(2\) is not a \(p\)th power, then \(F\) has an ideal class of order \(P\).
2. Suppose \(q\mid D\), \(q\equiv1\bmod12P\), and \(2\) and \(2+\sqrt3\) are both non-\(p\)th powers in \(\mathbf F_q^\times\). Then \(F\) has an ideal class of order \(P\). Either square root of three may be used. All the poles may be inert in \(M\) for this test.

Thus if the ordinary class number of the actual field \(F\) is prime to \(p\), each of these combinations excludes \(p\) already at its first layer. At depth \(h\), insufficient exponent in the actual class group excludes that depth. There is no bound on the positive-contact radical \(R\), the number of poles, or the height of the parameter. The last section gives intermediate orders, including a test using a single split pole and the local depth at \(p\).

### Principal \(P\)th powers of fractional ideals

Take the two actual field elements
\[
                 H_-=\frac{(z-1)^3}{t-1},
              \qquad H_+=\frac{(z+1)^3}{t+1}.                               \tag{1}
\]
They have norm one. For \(q\mid v\) let \(\mathfrak q_+\) be the degree-one prime corresponding to the simple residue root \(z=1\). For \(q\mid u\) take \(\mathfrak q_-\) corresponding to \(z=-1\). All such \(q\) are at least five and unramified in \(F\); \(t\) is a unit, and the defining cubic is separable in the residue field. Define
\[
 \mathfrak a_-=\prod_{q\mid y}\frac{\mathfrak q_+^{\,3v_q(y)}}{(q)^{v_q(y)}},
 \qquad
 \mathfrak a_+=\prod_{q\mid x}\frac{\mathfrak q_-^{\,3v_q(x)}}{(q)^{v_q(x)}} .
\]
Then \((H_\pm)=\mathfrak a_\pm^P\). At \(q\mid v\), \(t-1=2v/V\), with valuation \(v_q(v)\), and \(z^2+z+1\) is a unit at the root \(z=1\). This gives \(v_{\mathfrak q_+}(z-1)=v_q(v)\), while \(z-1\) is a unit at the remaining primes over \(q\). Interchanging \(u,v\) and the two residue roots gives the other formula. At any odd prime of \(S\) precisely one of \(U,V\) has positive valuation, so \(v(z)\ne0\) and both ratios (1) are units. The same conclusion holds at \(2\), where the valuations of \(U,V\) are \(1\) and at least two in some order. The prime \(3\) divides \(S\). Outside \(6uvS\) the units \(t-1=2v/V,\ t+1=2u/V\) give units in (1). This verifies the ideal equalities at every place.

Let \(\mathcal V_P(F)\subset F^\times/F^{\times P}\) be the subgroup of classes with valuations divisible by \(P\) everywhere finite. Taking the class of the \(P\)th root of the fractional ideal gives the exact sequence
\[
 1\longrightarrow\mathcal O_F^\times/\mathcal O_F^{\times P}
 \longrightarrow\mathcal V_P(F)\longrightarrow\mathrm{Cl}(F)[P]
 \longrightarrow 1 .                                                        \tag{2}
\]
The first group is cyclic, since \(F\) has unit rank one and its roots of unity have order prime to \(p\). Write \(\mathcal H=\langle H_-,H_+\rangle\) in this sequence. If it admits a quotient \((\mathbf Z/p^e)^2\), its image in the class group has exponent at least \(p^e\). Indeed the image of \(\mathcal H\) intersected with the unit kernel removes at most one cyclic subgroup of that quotient. A quotient of \((\mathbf Z/p^e)^2\) by a cyclic subgroup still maps onto \(\mathbf Z/p^e\): choose a primitive linear form annihilating its generator, dividing out the common \(p\)-power of its two coordinates first. Thus the conclusion gives a class of the stated exact order inside \(\langle[\mathfrak a_-],[\mathfrak a_+]\rangle\). It does not rely on class-number size alone. In particular at least one of these two specified classes has order divisible by \(p^e\).

### Two split poles and the rational residue root

Use additive notation for local \(P\)-power classes. At \(q\mid v\) split in \(M\), take the rational embedding \(F\hookrightarrow\mathbf Q_q\) with \(z\equiv1\bmod q\). For \(t-1=2v/V\) its class is \([2]\): the rational number \(v\) is a \(P\)th power, \(V/u\) is a principal unit, and \(u\) is a \(P\)th power. The principal units are \(P\)-divisible. The identity \((z-1)(z^2+z+1)=t-1\) now gives
\[
        [H_-]=2[2]-3[3]=6[2],\qquad [H_+]=2[2] .
\]
The equality uses \(4[2]+3[3]=[432]=0\), at this very pole and at the full depth \(P\). The second component follows by the unit reduction \(H_+\equiv4\). At \(q\mid u\) split in \(M\) choose \(z\equiv-1\); \(t+1=2u/V\) has class \([2]\) since \(V\equiv-v\), and \(-1\) is a \(P\)th power. The two values exchange. In particular the vanishing numerator has been divided by its actual denominator and the remaining unit evaluated.

Identify the cyclic group generated by the local residue class of \(2\) with \(\mathbf Z/p^{k_q}\) by sending that class to \(1\). Here \(p^{k_q}\) is its order in \(\mathbf F_q^\times/\mathbf F_q^{\times P}\), and \(q\equiv1\bmod P\). It equals \(P\) whenever \(2\) is a non-\(p\)th power. A prime on each side gives the two rows \((6,2),(2,6)\) on the ordered generators in (1). Their determinant is \(32\), a unit at \(p\), proving the first assertion using (2).

### A single good contact at \(1728\)

For an odd \(q\mid D\), \(U,V\) are units and \(t^2\equiv-1\bmod q\), in particular \(q=1\bmod4\). Such a \(q\) is different from \(p\): at \(p\), \(u,v\equiv\pm1\bmod p\), so \(D\equiv2\). At the root \(z=-t\) of \(X^3-t\) both entries (1) reduce to \(-2\). This gives a row proportional to \((1,1)\), reading the class of \(2\) in the residue field. If \(q\equiv1\bmod3\) the other two roots are \(-t\omega,-t\omega^2\). At these roots
\[
                H_-/H_+ = -(2+\sqrt3)^{\pm3}\pmod q.                         \tag{3}
\]
To verify the sign, do the calculation first in \(\mathbf Q(i,\omega)=\mathbf Q(\zeta_{12})\) with \(t=i,\ z=-i\omega=\zeta_{12}\). Then \((z-1)/(z+1)=i(2-\sqrt3)\) and \((t+1)/(t-1)=-i\). At \(z=-i\omega^2\) the other expression follows by conjugating over \(\mathbf Q(i)\). Replacing \(t=i\) by \(-i\) conjugates the same formulas. They can be reduced since \(q\ne2,3\). Thus one local row has identical coordinates equal to the class of \(2\), and the coordinate difference of the next row equals, up to sign, three times the class of \(2+\sqrt3\). When \(q\equiv1\bmod12P\) and both specified residues are non-\(p\)th powers, their coordinates in the cyclic residue quotient are nonzero modulo \(p\). The two rows form an invertible matrix over \(\mathbf Z/P\). This proves the second assertion. Inverting the unit \(2+\sqrt3\) changes no order or nonvanishing condition.

A first-layer variant allows these two detections to occur at different primes of \(D\). Suppose \(p\nmid h_F\), so the image of \(\mathcal H\) in \(F^\times/F^{\times p}\) lies on a single unit line by (2) with \(P=p\). If \(2\) is a non-\(p\)th power at one \(q\mid D\) with \(q=1\bmod p\), the common nonzero value at \(z=-t\) forces \([H_-]=[H_+]\) globally on that line. It follows that \((z-1)/(z+1)\) is a \(p\)th power in \(F\): their ratio is its cube times \(u/v\), a \(p\)th power. Thus (3) forces \(2+\sqrt3\) to be a \(p\)th power at **every** \(q'\mid D,\ q'=1\bmod12p\), and the split-pole rows force \(2\) to be a \(p\)th power at **every** split pole. This uses the same rational relation on the two global generators at all the places.

### Intermediate depths

Let \(k_u,k_v\) be the maximum \(k_q\) at split poles of the respective coordinates (zero if none). Let \(k_D\) be the maximum order exponent of the class of \(2\) over primes of \(D\), using the residue group modulo \(P\) and the embeddings with \(z=-t\). Finally let
\[
                        k_p=\max(0,h-\lfloor(s-1)/3\rfloor).
\]
At any place over \(p\), choose \(Z=z\) or \(z^{-1}\) of positive valuation \(s/3\), with \(v(p)=1\). In either case \(H_\pm=(1\pm Z)^3/(1\pm Z^3)\). The logarithm of \(H_+\) has exact depth \(s/3\). The product \(H_+H_-=(1-Z^2)^3/(1-Z^6)\) has logarithm of depth \(2s/3\). The local ramification index is at most three, so \(\log,\exp\) are inverse on the maximal ideal for \(p>37\). The residue units have order prime to \(p\). Hence the first class has order \(p^{k_p}\) modulo \(P\)th powers, and the product is a \(P\)th power since \(s\ge2h\) gives \(2s/3-h\ge h/3>1/(p-1)\). In coordinates with generator \([H_+]\) the local row is \((-1,1)\).

The four available row directions are now \((2,6),(6,2),(1,1),(-1,1)\) with the respective exponents \(k_u,k_v,k_D,k_p\). Any pair has determinant a unit at \(p\). For \(e\) the second largest of those four exponents, \(\langle[\mathfrak a_-],[\mathfrak a_+]\rangle\) contains an element of order \(p^e\). Keep the global level \(P\) when using a shortened local exponent: first identify the subgroup generated by the indicated local element with its abstract cyclic group and only then quotient by \(p^e\). Reducing the original Kummer level before this operation could lose local order. For \(h=1,\ 2\le s\le3\), one non-\(p\)th-power \(2\) at either a split pole or a prime of \(D\) therefore forces an ordinary \(p\)-class.

The field \(F\), its two fractional ideals, and their orders depend on the single original rational parameter. The ordinary \(p\)-classes here are separate from the unramified quadratic characters of this cubic field and from the two-division comparison of its Galois closure with the CM curve. They give an effective test when the exponent of the indicated ideal subgroup is known; in the absence of such a bound the residue tests assert divisibility, not an exclusion of all primes.


For several exceptional primes use the same field, not separate height bounds. The product of all the detected powers \(p^e\) divides \(\exp\mathrm{Cl}(F)\), hence \(h_F\). If \(P_{\rm all}\) is the product of the attained levels, the common rational \(P_{\rm all}\)th roots of \(u,v\) give one pair of fractional ideals by the formulas above; the ideals for the individual \(P\) are their \(P_{\rm all}/P\) powers, prime to the particular \(p\). This also locates the detected prime factors in the exponent of one specified ideal subgroup. For a crude effective size comparison, choose a signed cube-free representative \(a_1a_2^2\) for \(t\bmod\mathbf Q^{\times3}\) with \(a_1,a_2\) square-free and coprime. The integral basis candidates \(1,\gamma,\gamma^2/a_2\), \(\gamma^3=a_1a_2^2\), span an integral order of discriminant \(-27a_1^2a_2^2\). As \(|a_1a_2|\le6R\), every ideal class has an integral representative of norm \(O(R)\) by Minkowski. The number of ideals of norm at most \(X\) is at most \(\sum_{n\le X}d_3(n)\ll X(1+\log X)^2\), by comparing local Euler factors in degree three. Thus the detected product is at most \(O(R(1+\log R)^2)\). The ideal-order tests above remain applicable with arbitrarily large \(R\); the size estimate is only one way to consume them.


### A large cube in the primitive cyclotomic factor or an ideal class of full order

Here no residue-symbol tests are required. Let \(H=\max(u,v)\) and let \(E\) be the exponent of the subgroup generated by the two displayed ideal classes at the attained level \(P\). In particular \(E\mid P\). Put
\[
 X=\frac{|x^{2P}-y^{2P}|}{P|x^2-y^2|},\qquad
 A=\prod_{\substack{q\mid X\\3\nmid v_qX}}q^{v_qX},\qquad X=A L^3 .
\]
The factors \(A,L\) are coprime. The integer \(X\) is prime to \(p(x^2-y^2)\). Indeed at a prime of \(x^2-y^2\) the geometric sum has valuation zero outside \(p\), and at \(p\) it has valuation exactly \(h\) by lifting the exponent. Every prime \(q\mid X\) satisfies \(q\equiv1\bmod p\), since the nonidentity residue \(x^2/y^2\) has order a positive power of \(p\). Also
\[
 X\ \ge\ H^{\,2-2/P}/P
\]
by retaining the largest term of the positive geometric sum. Here the word primitive refers to primes absent from \(x^2-y^2\); their orders can be proper powers dividing \(P\).

The following inequality uses the exponent of the two specified classes:
\[
                 \log A\ \le\ 4\sqrt{E/P}\log(16H)+3\log2.                    \tag{4}
\]
Consequently **if \(L^3\le H^{5/4}\), the indicated subgroup of the ordinary class group of \(F\) has an element of exact order \(P\)**. Otherwise there is a divisor of \(X\) exceeding \(H^{5/4}\) made up entirely of primes \(1\bmod p\) whose full valuations in \(X\) are multiples of three. The condition includes the case of cube-free \(X\). It imposes no bound on the number of its prime divisors. If an independent computation gives \(E<P\), this is an explicit necessary lower bound on the cube part of the original Fermat difference.

To prove (4), write the invariant factors of the group \(\mathcal H\) from (2) as \(p^i,p^j\), with \(h\ge i\ge j\ge0\). The cyclic unit kernel can remove at most one generator from its quotient \((\mathbf Z/p^j)^2\), so \(p^j\le E\) and \(|\mathcal H|\le P E\). Consider the pairs \((a,b)\) with both coordinates between zero and \(\lfloor\sqrt{|\mathcal H|}\rfloor\), inclusive. There are more pairs than elements of the group. Subtract two pairs with the same value to obtain a nonzero pair with \(\max(|a|,|b|)\le\sqrt{PE}\) and
\[
                          H_-^aH_+^b=\gamma^P,\qquad \gamma\in F^\times .
\]
The two generators are multiplicatively independent before reduction modulo powers. When both endpoints exceed one, take valuations at a pole of each endpoint using their disjoint fractional ideal supports. When one endpoint is one, the other support first kills its exponent. The remaining generator is a positive real number different from one, as follows directly from \((z\pm1)^3\ne z^3\pm1\) for \(z\notin\{0,\pm1\}\). Thus \(\gamma\ne1\). Its norm is one.

Consider \(q\mid A\). It is distinct from \(2,3,p\). The noncube valuation of \(t\) makes \(q\) totally ramified in \(F\), with a unique prime \(\mathfrak q\), residue field \(\mathbf F_q\), and normalized valuation \(v_{\mathfrak q}(q)=3\). Take \(Z=z\) or \(1/z\) so that \(v_{\mathfrak q}(Z)>0\). In fact \(v_{\mathfrak q}(Z)=v_qX\). The elements \(H_\pm\) belong to \(1+Z\mathcal O_{F_{\mathfrak q}}\) by their formulas in the intermediate-depth section. Reduction gives \(\bar\gamma^P=1\). Reduction of the norm gives \(\bar\gamma^3=1\), so \(\bar\gamma=1\). As \(q\ne p\), the power \(P\) acts bijectively on every positive-depth principal unit group. Hence \(v_{\mathfrak q}(\gamma-1)\ge v_qX\) and \(v_q N_{F/\mathbf Q}(\gamma-1)\ge v_qX\). This estimates the positive valuations of a nonzero rational norm and works even for nonintegral \(\gamma\). For the absolute logarithmic height \(h_{\rm abs}\),
\[
 \log A\le h_{\rm abs}\big(N_{F/\mathbf Q}(\gamma-1)\big)
        \le 3h_{\rm abs}(\gamma)+3\log2 .
\]
The cancelled rational maps \(H_\pm=(z\pm1)^2/(z^2\mp z+1)\) have degree two and archimedean coefficient sums at most four. At a nonarchimedean place their coefficients are integral. Evaluating the two homogeneous quadratics therefore gives
\[
 h_{\rm abs}(H_\pm)\le2h_{\rm abs}(z)+\log4
   \le \tfrac23\log(2H)+\log4
   =\tfrac23\log(16H).
\]
Use the height of the relation and divide by \(P\) to obtain (4).

If \(E<P\), then \(\sqrt{E/P}\le1/\sqrt p\). At least one endpoint has a pole. Its prime \(q\) is odd and congruent to \(1\) or \(-1\bmod P\), so \(q\ge2P-1\), and \(H\ge(2P-1)^P\). It follows from (4) that
\[
 \frac{\log L^3}{\log H}
 \ \ge\ 2-\frac{2}{P}-\frac{4}{\sqrt p}
   -\frac{\log P+(4/\sqrt p)\log16+3\log2}{P\log(2P-1)}
 \ >\ \frac54 .
\]
For example \(P\ge p\ge41\) gives \(2/P\le2/41,\ 4/\sqrt p<5/8\). In the last fraction bound \(\log P/\log(2P-1)\le1\), \(\log(2P-1)>4\), and \((5/8)\log16+3\log2<4\); it is at most \(2/41\). The resulting lower bound \(2-4/41-5/8\) exceeds \(5/4\). This proves the claimed full-order alternative at every allowed prime.

There is also a local refinement of (4) before discarding primes of \(x^2-y^2\). For \(q\ge5,\ q\ne p,\ q\mid S\) and \(3\nmid v_qS\), the same total-ramification argument contributes \(v_qS\) to \(v_q N(\gamma-1)\). If \(3\mid v_qS\), the prime is unramified in \(F\). At each place of residue degree \(f\) with \(p\nmid q^f-1\) the reduction of \(\gamma^P=H_-^aH_+^b\) gives \(\bar\gamma=1\) and contributes at least \(f v_qS/3\). In particular \(q\not\equiv\pm1\bmod p\) gives the entire \(v_qS\), since \(f\le3\) and \(3\nmid p-1\). An unramified inert prime of degree three also gives the entire contribution when \(q\equiv1\bmod p\). Indeed \(v_p(q^3-1)=v_p(q-1)\), so its residue \(P\)th roots of unity already belong to \(\mathbf F_q\). The norm-one condition gives \(\bar\gamma^3=1\) there. These conclusions use the prime \(p\) rather than the possibly larger residue modulus \(P\).


### Splitting fields of the primes carrying the large cube

There is a restriction on the primes in that cube which uses the marked \(2\)-division fields and the actual CM comparison. Put \(L_C=\mathbf Q(C[2])=MF\), and let \(L_b=\mathbf Q(A_b[2])=M(\sqrt[3]b)\), where the rational cubic twist \(A_b:y^2=x^3+b^2\) is the one having the actual \(P\)-torsion comparison for \(C\). Denote by \(M((P))\) the ordinary ray class field of \(M\) of modulus \(P\mathcal O_M\). Use the top factor
\[
 X_*=\frac{|x^{2P}-y^{2P}|}{p\,|x^{2P/p}-y^{2P/p}|}.
\]
It has no prime in common with \(p(x^{2P/p}-y^{2P/p})\) by the valuation argument above. At any \(q\mid X_*\) the order of \(x^2/y^2\) in \(\mathbf F_q^\times\) is exactly \(P\), so \(q\equiv1\bmod P\). We have \(X_*\ge H^{2-2/p}/p\).

Let \(G_*\) be the full product of the prime powers \(q^{v_q X_*}\) with \(3\mid v_qX_*\) for which **at least one** of the following holds:

* \(q\) splits completely in \(L_C L_b\).
* \(q\) splits completely in \(L_C M((P))\).

These are ordinary splitting conditions in the two specified composite fields. For every attained level,
\[
 \log(X_*/G_*)\ \le\ \tfrac32\log27+
                      24\sqrt{E/P}\log(16H).                                \tag{5}
\]
Thus if the indicated ideal subgroup lacks an element of order \(P\), the part with those splitting properties is at least \(H^{2-O(1/\sqrt p)}\) as \(p\) increases. Every counted prime has valuation divisible by three in \(X_*\). The two alternatives can overlap. If the two original two-division fields are equal, splitting in \(L_C\) already gives the first alternative.

For the discriminant estimate take the nonrational \(\gamma\) constructed for (4). Use the normalized valuation \(v(q)=1\) in a local normal closure. If \(q\mid X_*\) is totally ramified in \(F\), each of the three conjugates of \(\gamma\) has the same residue. The congruence for their \(P\)th powers holds to depth at least \(v_qX_*/3\), since each \(z\) or its inverse has exactly that valuation and each \(H_\pm\) is congruent to one to that depth. The quotient of two conjugates has residue one. As \(q\ne p\), their difference has valuation at least \(v_qX_*/3\). This conclusion holds for all three pairs.

Suppose \(3\mid v_qX_*\). The local unit obtained after rescaling \(z\) has separable defining cubic modulo \(q\), so the algebra is unramified. If \(F\) has splitting type \((3)\) or \((1,2)\), each Frobenius orbit of residue degrees three or two has a common residue for the conjugates of \(\gamma\). Indeed these residues are \(P\)th roots of one and \(\mu_P\subset\mathbf F_q^\times\). Distinct conjugates in that orbit consequently have differences of valuation at least \(v_qX_*/3\) by the same derivative argument. There are three such pairs in type \((3)\) and one in type \((1,2)\). The only remaining unramified type is \((1,1,1)\), which means complete splitting in the normal closure \(L_C\).

Write \(f_\gamma\) for the primitive integral minimal polynomial of \(\gamma\). It has degree three. At each of the primes just used every conjugate of \(\gamma\) is a unit, so the leading coefficient is also a unit by primitivity. Its nonzero integral discriminant thus receives valuation at least \(2v_qX_*/3\) at each relevant \(q\). For the upper bound write the cubic discriminant as the square of a Vandermonde determinant times the fourth power of the leading coefficient. A row \((1,\gamma_i,\gamma_i^2)\) has complex Euclidean norm at most \(\sqrt3\max(1,|\gamma_i|)^2\); Hadamard gives
\[
 |\operatorname{disc}(f_\gamma)|\ \le\ 27\exp(12 h_{\rm abs}(\gamma)).
\]
In particular the logarithm of the product of the full valuations at the totally ramified and nonsplit primes of \(X_*\) is at most \((3/2)\log27+18h_{\rm abs}(\gamma)\). This argument retains every prime of type \((1,2)\), including a primitive prime inert in \(M\). The bound for the height of \(\gamma\) in (4) is \((4/3)\sqrt{E/P}\log(16H)\).

It remains to verify that all completely split primes in \(L_C\) occurring here enter \(G_*\). At such a prime \(t\) is a local cube. Put \(b'_q=S\sqrt{2D}\), choosing the square root congruent to \(2v\bmod q\). This exists because \(2D=4v^2+2S\). If \(q\mid U\), the ratio \(b'_q/t=V^2\sqrt{2D}\) is a unit congruent to \((2v)^3\). If \(q\mid V\), use \(b'_qt=U^2\sqrt{2D}\) instead; it has the same cube residue. In both cases \(b'_q\) is a local cube. The comparison of the good special fibres from the [symplectic comparison](../notes/2026-12-07-the-symplectic-type-and-the-matched-two-division-field-at-negative-square-poles.md) gives \(C[P]\simeq A_1[P]\) over \(\mathbf Q_q\). If \(b\) is a local cube then \(q\) splits in \(L_b\). Otherwise its valuation must still be divisible by three: the local module is unramified and a nontrivial cubic inertia element on \(A_b[P]\) acts faithfully. The nontrivial unramified cubic twist multiplies the two eigenvalues of \(A_1\) by \(\chi,\chi^{-1}\) for \(\chi\in\mu_3\setminus\{1\}\). A CM Frobenius \(\pi\in\mathcal O_M\) generates a prime of norm \(q\). Equality of the two traces gives
\[
       \pi+\bar\pi\equiv\chi\pi+\chi^{-1}\bar\pi\bmod P,\qquad
       \pi\equiv\chi^{-1}\bar\pi\bmod P .
\]
The second congruence follows because \(\chi-1\) is a unit at \(p\). Since \(q\equiv1\bmod P\), it gives \(\pi^2\equiv\chi^{-1}\bmod P\). The roots of \(X^6-1\) are the reductions of the actual six units of \(M\), with unique lifts since \(p>3\). A unit multiple of \(\pi\) is therefore one modulo \(P\). The conjugate ideal satisfies the same congruence with the conjugate generator, giving complete splitting in \(M((P))\). In this second case \(q\ge P^2-P+1\). Indeed write the generator as \(1+P\alpha\). If \(\alpha\) is a nonreal unit then \(\operatorname{Tr}\alpha\ge-1\), and if \(N\alpha\ge3\) use \(|1+P\alpha|\ge P\sqrt3-1\). The real integral choices have square norm. This proves (5) without choosing a new comparison for each ideal.

At modest \(p\) a single nonzero local test can give a stronger estimate with denominator \(p\) in place of \(\sqrt p\). Suppose \(E<P\). Then the image of each \(H_\pm\) in \(F^\times/F^{\times p}\) belongs to the same cyclic unit image: the associated ideal at level \(p\) has class \([\mathfrak a_\pm]^{P/p}=1\). If a split pole of either coordinate has \(2\) non-\(p\)th-power, the two computed local entries show that \(H_-/H_+^3\), or \(H_+/H_-^3\), is a \(p\)th power in \(F\). Use its root for \(\gamma\) above, now of height at most \(8\log(16H)/(3p)\). If \(2\) is a non-\(p\)th power at a prime of \(D\) congruent to one modulo \(p\), the first-layer argument gives \(\eta=(z-1)/(z+1)=\gamma^p\). Here \(h_{\rm abs}(\gamma)\le \log(16H)/(3p)\). At the primes of \(X_*\), all conjugates of \(\eta\) are congruent to the same \(1\) or \(-1\) to depth \(v_qX_*/3\); the \(p\)th roots of either residue belong to \(\mathbf F_q\). The discriminant proof therefore applies without a norm-one condition on this \(\gamma\). Finally if \(s=2\) or \(3\), the row at \(p\) is \((-1,1)\) at the first layer. Thus \(H_-H_+\) has a \(p\)th root of height at most \(4\log(16H)/(3p)\). Each root used here is nonrational: the norm-one functions are multiplicatively independent as above, and \(\eta\) is a nonconstant invertible fractional linear function of \(z\).

In these three respective cases the factor \(24\sqrt{E/P}\) in (5) can be replaced by \(48/p,\ 6/p,\ 24/p\). In particular a single indicated residue test, even with no test on the other coordinate, already forces primes splitting in one of the two stated composite fields in the top factor for **every** \(p>37\) if \(E<P\). For the weakest of the three bounds use \(H\ge(2P-1)^P\), \(p\ge41\), and \(X_*\ge H^{2-2/p}/p\) to see that the upper bound is strictly smaller than \(\log X_*\). The local refinement assumes that the exponent of the indicated ideal subgroup is strictly smaller than \(P\). There is no incompatibility in general between the two splitting conditions and the existence of large prime divisors of \(X_*\).


## 覆盖与仍需处理的原输入

以上探针指向普通类群中两枚实际理想类，保留完整 P 级再取局部循环商；各个已检测的阶不能以缩低 Kummer 层来消去。Fermat 商的加权不等式给完整 P 阶或大立方部分；大立方部分进一步必须在原二分域与实际 CM 二分域、或普通 P 射线域的复合中完全分裂。满足全部这些真实分裂条件的任大参数仍未排除。没有指定类群指数的独立上界时，仅有指数或导子的增长不构成矛盾；本页未宣称绝对异常素数界。
