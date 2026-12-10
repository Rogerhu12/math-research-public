# The total exterior denominator of the original seventh Schur masses on each native division layer

Use \(E:y^2=x^3+1,\ K=\mathbf Q(\sqrt{-3})\), and take the [seventh conditional Schur weights](2026-12-10-the-two-schur-complements-of-the-original-ordinary-hankel-array-and-the-fixed-old-residues-of-its-first-return.md) of the original degree-ninety section for \(E_{225}\). Their rational factor is
\[
        G=F_8/F_7,\qquad F_i=\tau_i/\sigma^{90i}.
\]
Its 630 poles off the origin are simple and non-torsion. Write \(Z\) for this set. They have one common positive absolute Néron–Tate height \(H\), normalized by \(\widehat h([n]P)=n^2\widehat h(P)\) and \(\widehat h(P)=h(x(P))/2+O_E(1)\). This follows from [transitivity and the independent CM directions](2026-12-10-independent-cm-directions-in-the-seventh-toda-divisor-and-simultaneous-simple-zeros-on-one-cm-torsion-grid.md).

For a number field \(F\) containing an algebraic number \(w\), define its exterior denominator height at a fixed finite set \(S\) of rational primes and a study prime \(q\) by
\[
 h_{\rm den}^{(S,q)}(w)=\frac1{[F:\mathbf Q]}
   \sum_{\mathfrak l\nmid Sq}\max(0,-v_{\mathfrak l}(w))\log N\mathfrak l .
\]
Use discrete valuations and sum over finite places. The expression is independent of the containing field. A zero contributes zero. There is a fixed \(S\) such that for every sufficiently large \(q=\pi b\equiv31\bmod36,\ b=\bar\pi\), and every \(s\ge1\), each point \(T\) of exact annihilator \((b^s)\) satisfies
\[
 h_{\rm den}^{(S,q)}(G(T))
 =630H+
 O\!\left(\frac{\log(2q^s)(1+\log\log(3q^s))^4}
                   {q^s-q^{s-1}}\right).                              \tag{1}
\]
The constant is uniform in the prime, the depth and the primitive point. The same formula holds for the corresponding physical Schur weight after its common Igusa factor is removed, with \(S\) enlarged by fixed normalization denominators. The cumulative exterior denominator cost of **any one minor**, in every size, of a discrete Gram matrix with these weights on the full punctured \(b^s\)-grid and integral test values is at most
\[
                  630H q^s+
                       O\big(\log(2q^s)(1+\log\log(3q^s))^4\big).      \tag{2}
\]
There is no factor equal to the size of the minor in (2).

## Local intersection on the specified study-prime grid

Choose a fixed number field \(L\) containing \(K\) and \(Z\). Enlarge \(S\) for all collisions of the 630 poles, the bad integral models, collisions of the numerator with these poles and specializations to \(O\). At every remaining place the divisor and the simple local expansions extend over a smooth model. In particular the pole at each point has unit leading coefficient.

For \(P\in Z\) and a nonzero CM integer \(\alpha\), let \(B_\alpha(P)\) denote the denominator ideal from \(x([\alpha]P)=A_\alpha/B_\alpha^2\) in the ideal sense. At good places \(v(B_\alpha(P))\) is the formal-group depth of \([\alpha]P\) if its reduction is \(O\), and zero otherwise. Work in any finite extension containing the full \(b^s\)-division group. For \(v\nmid Sq\) there is the equality of integer valuations
\[
  \sum_{T\ {\rm of\ exact\ annihilator}\ (b^s)}
                   \max(0,-v(G(T)))
       = \sum_{P\in Z}\big(v(B_{b^s}(P))-v(B_{b^{s-1}}(P))\big).     \tag{3}
\]
Indeed if \([b^s]P\) reduces to \(O\), there is a unique \(b^s\)-torsion point \(T_P\) with that reduction, because the kernel is étale. The formal group difference \(P-T_P\) has depth \(v(B_{b^s}(P))\), since the derivative \(b^s\) is a unit. At a primitive \(T_P\) this equals the pole contribution at \(T_P\). A nonprimitive \(T_P\) is already present at the preceding level and the two depths are identical. Nonzero torsion points cannot reduce to the origin here. Distinct poles remain distinct. This proves (3), including all local multiplicities; no assertion that an elliptic Wieferich valuation is one is required.

At a place over \(q\) where \(b\) is connected, \([b]\) is purely inseparable and each \(P\in Z\) has nonzero reduction, so all its \(B_{b^j}(P)\) have valuation zero. At a place over \(q\) where \(b\) is étale, the [progression theorem](2026-12-10-a-single-prime-progression-avoiding-all-native-poles-of-the-seventh-toda-quotient-and-the-rank-at-inflated-hankel-sizes.md) excludes reductions of \(Z\) on the full geometric \(q\)-primary group. Thus both primes over the study prime can be deleted uniformly. Nothing is inferred about a unit value of the native tangent from this local fact.

## The size of the exterior part

For a principal CM ideal, Streng's Theorem 3.21 gives, with the ideal norm on \(L\) normalized by the degree,
\[
  \frac{\log N B_{b^j}(P)}{[L:\mathbf Q]}
   =q^j\widehat h(P)+O_{E,L,P}\big(\log(2q^j)(1+\log\log(3q^j))^4\big).
\]
The CM ideal norm squared in Streng's convention is the degree \(q^j\). His Corollary 3.9 bounds the contribution of the fixed places in \(S\) by a constant plus their valuation of \(N(b^j)\), which is zero for \(q\notin S\). The degree-one term for \(j=0\) is absorbed in the error. These estimates are uniform for the fixed finite set of points \(P\). See [Streng, *Divisibility sequences for elliptic curves with complex multiplication*, §3, Corollary 3.9 and Theorem 3.21](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

After summing (3) over the exterior places we obtain the total \(630H(q^s-q^{s-1})\) plus the error in the numerator of (1). All primitive \(T\) give the same exterior height. To see this, over \(K\) their Galois action is transitive: inertia at the prime \((b)\) already acts through the full unit group of \(\mathcal O_K/(b^s)\). For example a primitive parameter of the connected height-one formal group has valuation \(1/(q^{s-1}(q-1))\) over the unramified local base. This gives the full orbit, and the CM action bounds the degree by precisely that denominator. Since \(G\) is defined over \(K\) and the omitted places lie above rational primes, its conjugates have identical exterior denominator height. This proves (1).

The actual weight contains the transported torsion factor \(\sigma_b(T)^{90}\) in addition to \(G(T)\), as well as the common units away from \(q\) from the conditional scale and the fixed factorials. The division rigidification at a simple kernel zero gives \((\sigma_b(T)^{90})^{q^s}=(b^s/D\psi_{b^s}(T))^{90}\), using the marking at level \(s\). At \(v\nmid Sq\) both \(b^s\) and the derivative are units: the odd division polynomial has unit leading coefficient, simple étale roots off \(O\), and \(T\) does not reduce to a two-torsion branch point. Thus the physical algebraic weight, with the common local Igusa period removed, has the same exterior denominator. The scalar convention includes any fixed primes dividing \(7!\) in \(S\).

Finally, for a finite grid of weights \(w_T\), every square minor of an integral-test Gram matrix \(A\operatorname{diag}(w_T)B\) is multilinear in the distinct weights, by Cauchy–Binet. At each exterior place its negative valuation is bounded by \(\sum_T\max(0,-v(w_T))\). Summing (3) over all levels \(1,\ldots,s\) telescopes to \(B_{b^s}(P)/B_1(P)\) before taking the asymptotic, proving (2). Test entries need only be integral at the exterior places in the common field. The degree of that field does not affect the normalized bound. The passage from the physical large Hankel matrix to this discrete Schur Gram was proved modulo the study prime; (2) bounds the algebraic discrete matrix itself.