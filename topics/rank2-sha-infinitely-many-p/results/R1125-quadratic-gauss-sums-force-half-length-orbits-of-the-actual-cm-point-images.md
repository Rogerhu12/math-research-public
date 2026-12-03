# R1125. Quadratic Gauss sums force half-length residual orbits of the actual CM point images

**已证明。** 对每个充分大的研究素数 \(p\)，可以在原标记条件内选一惰辅助素数 \(\ell\ll p^C\)，使原 conductor-800 映射的真实 \(C_p\) 点轨道在模 \(p\) 后有长度至少 \((p+3)/2\)。在惰研究 \(p\) 上，这是 \(k=\mathbf F_{p^2}\) 上的同一循环块。结论在固定 \(K^{\rm ab}\) 中先商掉全部挠点后仍成立。它将 R1124 的固定大小支撑推进到随 \(p\) 线性增长的支撑；原终端导数和完整中央积分尚未由此得到。

## One fixed field and the actual auxiliary orbits

Let \(K\) be one fixed number field containing \(I=\mathbf Q(i)\), all the original tame markings, all fields of definition of the two maps and the Gaussian endomorphisms. Let \(A:y^2=x^3-5x\), and fix an integral representative of either original map \(F=F_{137}\) or \(F_{219}\), by clearing its fixed denominator. Put
\[
 \mathcal M=A(K^{\rm ab})/A(K^{\rm ab})_{\rm tors}.
\]
The canonical height and its bilinear pairing are defined on this torsion-free group.

For every sufficiently large odd study prime \(p\), choose
\[
 \ell\equiv3\pmod4,\qquad \ell\equiv p-1\pmod{p^2},
\]
together with the fixed prime-to-\(p\) ray progression needed for the original markings. These are compatible reduced progressions after the fixed excluded primes are removed. The same Linnik input used in [R1110](R1110-small-height-proves-horizontal-primitivity-of-the-original-scalar-line-units.md) gives such a prime with \(\ell\ll p^C\), for a fixed \(C\). In particular \(p\parallel\ell+1\) and \(p\nmid\ell-1\). No unproved distribution statement for primes in a varying short interval is needed.

The source Gaussian CM elliptic curve and its fixed level are defined over \(K\). Its \(\ell\)-torsion is contained in an abelian extension of \(K\). The CM image has uniformly bounded index in the Gaussian Cartan (equivalently use the good inert Lubin--Tate inertia), so after excluding the fixed divisors of this index its image contains the full order-\(p\) subgroup. Its projection to
\(\mathbf F_{\ell^2}^{\times}/\mathbf F_\ell^\times\) is injective, since \(p\nmid\ell-1\). That subgroup acts freely on the actual \(\ell+1\) cyclic lines. Quotient isogenies transport the fixed tame marking as in the actual inert first-shell construction used in R1124.

Take one such marked node \(s\). There is a finite abelian extension \(L/K\) containing the marked orbit and an automorphism of order \(p\) on it; let \(\sigma\in\operatorname{Gal}(K^{\rm ab}/K)\) be any lift. It acts with period \(p\) on \(P=F(s)\). Different points of this \(p\)-orbit are in different original \(\mu_4\)-orbits: the Gaussian finite action commutes with this Cartan action, and the latter has odd prime order coprime to four. In the chosen inertia embedding this is the same marked algebraic isogeny action, not a substitution of a different target component.

R1124 for two moving nodes now shows that
\[
 R=(\sigma-1)P\ne0\quad\hbox{in }\mathcal M.
\]
Also, with \(T=\sigma-1\) and \(N=1+\sigma+\cdots+\sigma^{p-1}\),
\[
 NR=0,\qquad
 \widehat h(R)\le4\widehat h(P)\ll(\log(2\ell))^2=o(p).
 \tag{1}
\]
The bounds and the field \(K\) are uniform as \(p\) varies. The same argument below works for any actual period-\(p\) orbit satisfying (1); it does not require this particular Linnik choice.

## The integral Gauss-sum operator

Let \(d=(p-1)/2\), write \(\chi(a)=(a/p)\), and set
\[
 G(X)=\sum_{a=1}^{p-1}\chi(a)X^a.
\]
On \(\mathbf Z[C_p]\), let \(^{*}\) invert the group elements. The finite quadratic Gauss-sum identity is
\[
 G^{*}G=p-N. \tag{2}
\]
For example the diagonal coefficient is \(p-1\), and the coefficient at every nonidentity element is \(-1\), by
\(\sum_a\chi(a)\chi(a+h)=-1\) for \(h\ne0\).
This proves (2) as an integral group-ring identity.

At a primitive \(p\)-th root \(\zeta\),
\[
 G(\zeta)^2=\chi(-1)p.
\]
Since \(p\) has just the prime \((1-\zeta)\) in \(\mathbf Z[\zeta]\), of ramification degree \(p-1\), the quotient
\(G(\zeta)/(\zeta-1)^d\) is a cyclotomic integer and a unit. Therefore there are integer polynomials \(U,V\) with
\[
 G(X)=(X-1)^d U(X)+\Phi_p(X)V(X). \tag{3}
\]
One lifts this integer in \(\mathbf Z[\zeta]\) to \(U\), then divides the difference by the monic polynomial \(\Phi_p\). All other prime valuations of the quotient are zero as well, since its square is a unit times \(p/(\zeta-1)^{p-1}\).

## A genuine length growing linearly with the study prime

We claim
\[
 T^dR=T^{(p+1)/2}P\notin p\mathcal M. \tag{4}
\]
If instead \(T^dR=pQ\) in \(\mathcal M\), (3) and \(NR=0\) give
\[
 G(\sigma)R=p\,U(\sigma)Q.
\]
This implication is valid for an arbitrary lift \(\sigma\) to \(K^{\rm ab}\). It only uses \(\Phi_p(\sigma)R=0\); it does not assert \(\sigma^pQ=Q\) or that \(\operatorname{Gal}(K^{\rm ab}/K)\) has an element of order \(p\).

Each \(K\)-Galois automorphism is an isometry of the Néron--Tate pairing. On the actual cyclic span of \(R\), (2) consequently gives
\[
 \widehat h(G(\sigma)R)
  =\langle R,(p-N)R\rangle
  =p\,\widehat h(R)>0.
\]
It follows that
\[
 0<\widehat h(U(\sigma)Q)=\frac{\widehat h(R)}p=o(1).
\]
This contradicts [Baker--Silverman, Theorem 0.1](https://arxiv.org/pdf/math/0312393), which gives a positive lower bound for every nontorsion point of this same \(A(K^{\rm ab})\). Thus (4) holds.

The binomial theorem gives \(T^pP=0\) modulo \(p\mathcal M\), since \(\sigma^pP=P\). The cyclic \(\mathbf F_p[T]\)-module generated by the actual class of \(P\) therefore has nilpotence length at least
\[
 \boxed{\ (p+3)/2\ }.
\]
If \(p\) is inert in \(I\), \(\mathcal O_I/(p)=\mathbf F_{p^2}\), and its cyclic module over \(\mathbf F_{p^2}[T]/(T^p)\) has that same lower bound on length. The reason is that its annihilator is a power of \(T\), determined by the nonzero power in (4). If \(p\) splits, at least one of the two Gaussian residual components has this lower bound. The result is for every sufficiently large study prime, with the actual auxiliary prime chosen above, and for either original row separately.

## The quartic refinement at split study primes

For completeness a further relation between the two split components is available. Let \(p=4a+1\), \((p)=\lambda\bar\lambda\), and choose a quartic character
\(\xi:\mathbf F_p^\times\to\{1,i,-1,-i\}\).
Label the two factors so that its reduction is \(u^a\) modulo \(\lambda\) and \(u^{3a}\) modulo \(\bar\lambda\). Put
\[
 B(X)=\sum_{u=1}^{p-1}\xi(u)X^u.
\]
On writing \(X=1+T\), the coefficient of \(T^j\) modulo \(\lambda\) is
\(\sum_{u\ne0}u^a\binom uj\).
It vanishes for \(j<3a\) because all exponents lie strictly between \(0\) and \(p-1\). At \(j=3a\) it equals \(-1/(3a)!\ne0\).
Modulo \(\bar\lambda\), the corresponding first nonzero index is \(a\).
Thus
\[
 \operatorname{ord}_T(B\bmod\lambda)=3a,\qquad
 \operatorname{ord}_T(B\bmod\bar\lambda)=a. \tag{5}
\]

The adjoint on the actual height space now also conjugates Gaussian endomorphisms. Since \([i]^\dagger=[-i]\), the finite quartic Gauss identity still gives
\[
 B^\dagger B=p-N.
\]
If \(T^{3a}R\in\lambda\mathcal M\) and \(T^aR\in\bar\lambda\mathcal M\), (5) implies
\(B(\sigma)R\in\lambda\mathcal M\cap\bar\lambda\mathcal M=p\mathcal M\).
The equality of the intersection follows from the comaximality of the two Gaussian prime ideals and holds in any \(\mathcal O_I\)-module. The same height calculation contradicts (1). Replacing \(\xi\) by \(\bar\xi\) exchanges the two orientations.

Consequently, if the \(T\)-orbit of \(R\) on one Gaussian component is already killed by \(T^{(p-1)/4}\), its orbit on the other is not killed by \(T^{3(p-1)/4}\).
This is a conditional stronger bound on the second component. Divisibility of \(B(\sigma)R\) by just one \(\lambda\) would give no height contradiction: division by \(\lambda\) divides the canonical height by \(p\), giving exactly \(\widehat h(R)\). The proved contradiction uses divisibility by the rational prime \(p\).

## The remaining original operation

The argument also applies to any actual norm-zero nontorsion elliptic point with canonical height \(o(p)\). A prior prime-to-\(p\) trace would require those properties for that specific trace. The complete tame projection at the study prime and the subsequent original Euler primitive remain to be controlled. Nothing here proves the terminal \(T^{p-2}\) statement or replaces the original Robert-unit Kummer derivative by one of these elliptic points. In particular the logarithmic height of a multiplicative Hall unit cannot be used as a Néron--Tate pairing.

The actual maps, markings, moving two-node independence and uniform height bound are those proved in [R1124](R1124-the-actual-moving-cm-node-images-are-primitive-at-every-large-residual-prime.md). The Gauss identities and their integral divisibility are proved above, and the only global height input is the cited Baker--Silverman theorem over one fixed field.

