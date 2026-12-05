# A quadratic-field lift of the entire original ordinary torsion sum

This note concerns the actual function `g` on the rank-two curve \(E:y^2=x^3+17\) in [R1136](../results/R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md) and [R1138](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md). Its conclusion is a characteristic-zero lift, a precise valuation criterion, and an archimedean estimate for that lift. The required upper bound at infinitely many primes remains open.

Write \(K=\mathbf Q(\sqrt{-3})\), \(\omega=dx/(2y)\), and \(\Lambda=\Omega\mathcal O_K\). Let \(Z(z)=\zeta_\Lambda(z)-\eta_\Lambda(z)\), where \(\eta_\Lambda\) is the real-linear extension of the quasiperiod map. Thus \(Z\) is periodic, odd, and \(Z(uz)=u^{-1}Z(z)\) for \(u\in\mu_6\). It satisfies the zeta addition law since the subtracted function is additive. On the chosen hexagonal lattice the quasiperiod correction is antiholomorphic. Equivalently, the \(\mu_6\)-transformation law kills its holomorphic linear term.

For a large good split \(p\), choose \(\pi=\psi_E(\mathfrak p)\) as in R1138. Set \(\alpha=\bar\pi\), \(k=p-1\), and let \(Q\) have exact order \(p^m\) in \(E[\alpha^m]\). The residue field injection on this étale kernel preserves all orders at \(\mathfrak p\). The Kronecker–Eisenstein function is algebraic at torsion. For the points used here this also follows directly by applying the addition law up to \((p^m-1)Q=-Q\). It expresses \(p^mZ(Q)\) in terms of group-law slopes over \(K(Q)\). The same argument gives Galois equivariance.

## The scalar on the étale kernel

For \(1\le a<p^m\), the addition formula gives
\[
 Z(aQ)-a Z(Q)\in\mathcal O_{\overline K,\mathfrak p}.
\]
For the doubling step the tangent denominator \(2y(Q)\) is a unit. Subsequent chord denominators \(x(jQ)-x(Q)\) are units whenever \(2\le j\le p^m-2\), because the reductions of \(jQ\) and \(\pm Q\) differ.

In fact \(v_{\mathfrak p} Z(Q)=-m\). For level one choose \(F_\alpha\) of divisor \(\sum_{T\in E[\alpha]}[T]-p[O]\). This divisor is principal because the kernel has odd order. Write \(s_\alpha=D_\omega\log F_\alpha\). On the complex torus
\[
 s_\alpha(z)=\alpha Z(\alpha z)-p Z(z).
\]
The antiholomorphic terms cancel. The residues of the two sides against \(\omega\) agree at each point, and oddness removes the additive constant. For oddness of the left side, \(F_\alpha(-P)/F_\alpha(P)\) is constant by its divisor. At \(\mathfrak p\) normalize the vertical valuation of the division function to zero. The special-fibre divisor consists of the distinct kernel points with coefficient one and the coefficient \(1-p\) at \(O\). Thus the reduction of \(s_\alpha\omega\) has a simple pole of residue one at each of these points, including \(O\).

Translation by a generator \(T\) therefore changes the reduced \(s_\alpha\) by a constant. This constant is nonzero. Otherwise \(s_\alpha\) would descend by the separable quotient and the descended function would have one simple pole, which Riemann–Roch forbids on a genus-one curve. In characteristic zero, translation changes \(s_\alpha(P)\) by
\[
 -p\big(Z(T)+(y(P)-y(T))/(x(P)-x(T))\big).
\]
Evaluating at any integral auxiliary point with reduction off the finitely many poles shows that the above constant is the reduction of \(-pZ(T)\). In particular \(v_{\mathfrak p}Z(T)=-1\). Applying the integral addition formula with \(a=p^{m-1}\) gives the asserted valuation at every level.

Consequently, for every unit residue \(a\bmod p^m\),
\[
   a\equiv Z(aQ)/Z(Q)\pmod{p^m}.
\]
The left side can be any integer lift. This result can also be formulated in terms of the fibre coordinate of the canonical torsion lift to the universal vector extension. The proof above uses ordinary chord slopes and a division function.

## The original integral criterion

Define the generator-independent algebraic number
\[
 N_{p,m}=\sum_{P\in E[\alpha^m],\;\operatorname{ord}(P)=p^m}
               Z(P)^k g(P)\in K .
\]
Its summands form a Galois-stable set over \(K\), with equivariant values. In the final self-dual torsion formula of R1138 take \(Q=Q_m/f\) in the étale kernel. For \(m=4\) the criterion reads
\[
  D_\omega^{p-1}g(O)\equiv
     \frac{\delta b^{p-1}}{\bar\pi^4}\,Z(Q)^{-(p-1)}N_{p,4}
      \pmod {p^4W}.
\]
Thus the original sufficient inequality \(v_pD_\omega^{p-1}g(O)<4\) is equivalent to
\[
      v_{\mathfrak p}N_{p,4}+4(p-1)<4.
\]
The same construction recovers R1138 at any precision \(m\le p-1\). The input \(g\) itself remains fixed.

## Nonvanishing over the complex numbers

For fixed \(m\ge2\) and sufficiently large split \(p\),
\[
 N_{p,m}=6Z(z_0)^k g(z_0)(1+O(p^{C_m}\rho^{p})),
 \qquad z_0=\Omega/\alpha^m,
\]
for a fixed \(\rho<1\). The six unit multiples of \(z_0\) give equal terms since \(6\mid k\). The next possible nonzero Eisenstein lattice norm is three. For reduced representatives inside a sufficiently small fixed disk, \(|Z(z)|\le(1+\epsilon)/|z|\). Outside it, \(Z\) is bounded. The original poles of \(g\) are fixed, simple, and of order prime to \(p\). Their distance from any point of the kernel is at least a fixed positive multiple of \(|\alpha|^{-m}\). To see this, use representatives of the difference with denominator \(r\alpha^m\) for a fixed positive integer \(r\) killing the poles. Hence \(|g(P)|=O(p^{m/2})\) on the entire kernel. Finally \(g(z_0)\asymp |z_0|^6\) in absolute value, since R1136 proves that the derivative of order six is nonzero. The lower bound \(|Z(z_0)|=(1+O(p^{-m}))/|z_0|\) and the gap \(\sqrt3\) give the displayed exponential error after summing at most \(p^m\) terms. In particular this precise global lift is nonzero in characteristic zero.

## The opposite prime

At \((\alpha)\) a generator \(Q\) is a formal Lubin–Tate point of order \(p^m\). Put \(e=p^{m-1}(p-1)\). Its formal parameter has valuation \(1/e\). In this completion \(v_\alpha Z(Q)=-1/e\). The following computation may be made after the fixed extension obtained by adjoining the two-torsion, which is unramified at all sufficiently large good primes by prime-to-residue-characteristic specialization. Valuations of elements of the base field are unaltered by this extension. Choose a nonzero fixed two-torsion point \(R\). Its reductions and those of all \(\alpha^jR\) stay nonzero. At this prime the connected kernel of \([\alpha]\) specializes entirely to \(O\). A vertically normalized \(F_\alpha\) has constant nonzero special fibre off \(O\), so \(s_\alpha\) is divisible by \(\alpha\) there. The identity
\[
  s_{\alpha^m}(U)=\alpha^{m-1}s_\alpha(\alpha^{m-1}U)
                    +p\,s_{\alpha^{m-1}}(U)
\]
gives \(s_{\alpha^m}(R+Q)\in\alpha^m\mathcal O\). Since \(Z(\alpha^mR)=0\) by oddness, the division-function formula gives integrality of \(Z(R+Q)\). The chord with \(R\) has valuation \(-1/e\), and \(Z(R)=0\). This proves the claim. Excluding finitely many primes makes the order-six leading coefficient of \(g\) a unit. Thus the single summand \(Z(Q)^kg(Q)\) has valuation \((6-k)/e\).

The primitive points constitute one orbit in the totally ramified Lubin–Tate extension of degree \(e\). The different exponent is \(d=p^{m-1}(m(p-1)-1)\). The local trace-ideal formula gives
\[
       v_\alpha N_{p,m}\ \ge\ 
       \left\lfloor (d+6-k)/e\right\rfloor=m-1
\]
for large \(p\) and \(m\ge2\). Already integrality follows from \((6-k)/e>-1\) and the fact that the sum lies in \(K\). At good primes away from \(p\) and the fixed old support, prime-to-residue-characteristic specialization and the same slope formula give integrality of all summands.

The archimedean asymptotic grows like \(p^{m(k-6)/2}|\Omega|^{-k}\) up to constants depending on the curve. The opposite-prime trace estimate supplies a fixed number of additional digits. Neither estimate bounds the required excess at \(\mathfrak p\). The same archimedean argument applies to rank-four Mordell curves with a corresponding nonzero primitive, whereas the rank alone forces divisibility by \(p^4\) of their original normalized CLS value.

Primary sources include [Coates–Liang–Sujatha](https://arxiv.org/pdf/0901.3832), [Bannai–Kobayashi](https://arxiv.org/abs/math/0610163), [Voloch, Proposition 1 and Section 3](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7911.pdf), and [Fonseca–Matthes on universal vector extensions and canonical torsion lifts](https://arxiv.org/abs/2301.12560).
