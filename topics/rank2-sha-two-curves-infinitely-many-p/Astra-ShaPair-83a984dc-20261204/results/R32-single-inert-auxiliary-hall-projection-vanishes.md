# R32 — the original Hall projection at a single inert auxiliary vanishes identically

**状态：已证明的中间结论。** 这精确限定 R25 的单个惰性辅助族：两个前低矩的整除性在这里无须 usual-Sha 假设；它不排除分裂 Gaussian 辅助或两个移动辅助的混合测试。

The negative sign of the original anticyclotomic twists is consistent with the previously registered [mother-topic R1082 prime-order-angle theorem](../../../rank2-sha-infinitely-many-p/results/R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md). Here the new assertion is its exact realization on the original Robert divisor, all single inert auxiliary Hall cosets, and their integral binomial consequences; the mother theorem's nonzero derivative is not reproved or claimed as new.

## The actual marked function and lattice sum

Let \(E:y^2=x^3-x\), \(K=\mathbf Q(i)\), \(d=137,219\). Let \(f_d\) be the actual marked logarithmic derivative of R25. For any sufficiently large rational \(q\equiv3\bmod4\) put \(G_q=(\mathcal O_K/q)^\times\) and \(H_q=\mathbf F_q^\times\langle1+i\rangle\subset G_q\). The order of \(H_q\) is \(4(q-1)\): \((1+i)^2=2i\) is not a rational scalar modulo an inert odd \(q\), and \((1+i)^4=-4\). Then
\[
              \sum_{h\in H_q} f_d([h]S)=0
                  \qquad(0\ne S\in E[q])
\]
in characteristic zero, for each original row. In particular all odd-\(p\) anticyclotomic Hall averages at a single inert \(q\) with \(p\mid q+1\) vanish before any reduction.

Write the complex lattice as \(\beta\mathbf Z[i]\) with the specified real period. Let \(\gamma=(1-i)^3\) and \(T=\beta/(d\gamma)\). The divisor from a091/R28(4) is \(2\sum_g\chi(g)([g'T]-[-g'T])\), where \(g\in(\mathcal O_K/d)^\times,\ g'\equiv g\bmod d,\ g'\equiv1\bmod\gamma,\ \chi(g)=(N(g)/d)\). In the invariant differential frame write \(Z_\Lambda(t)=\zeta_\Lambda(t)-c_\Lambda\bar t\) for the completed periodic zeta function on the square lattice. We have
\[
 f_d(P)=c+\sum_A n_A Z_\Lambda(P-A)
\]
by comparing principal parts and using \(\sum_A n_A=0\) to cancel the antiholomorphic term. The precise constant will drop out of every nontrivial character sum. In the normalized square lattice,
\[
 Z_{\mathcal O}(z)=\left.\sum_{\omega\in\mathcal O}
  (z+\omega)^{-1}|z+\omega|^{-2s}\right|_{s=0}^{\rm AC}.
\]
This is the value \(K_1^*(z,0,1)\) in Bannai–Kobayashi–Tsuji, Ann. Sci. ENS 43 (2010), (2.2), Proposition 2.4, and Theorem 2.9 with \(w_0=0\), taking its constant term and using (1.2)–(1.4). Square-lattice symmetry makes \(e_2^*=0\). The series is absolutely convergent for \(\Re(s)>1/2\). [Primary source](https://smf.emath.fr/system/files/2017-08/ens_ann-sc_43_185-234.pdf).

Choose \(S_0=\beta/q\); any other nonzero \(S\) is a unit multiplier away. Let \(\theta\) be a nontrivial complex character of \(G_q/H_q\). It is trivial on Gaussian scalar units and defines a ray Hecke character of conductor exactly \((q)\); it is also trivial on rational nonzero scalars. In particular \(\theta^c=\theta^{-1}\). Consider \(\sum_u\theta(u) f_d(uS_0)\). The nontrivial character kills the constant. The two signed translates in the divisor yield equal contributions after \(u\mapsto-u\), using \(\theta(-1)=1\) and the oddness of \(Z\). In the positive-residue translate the argument divided by \(\beta\) is \(u/q-g'/(d\gamma)\). Write \(\mathfrak m_0=d\gamma q\) as an actual Gaussian generator. Its numerator
\[
           k=u d\gamma-qg'
\]
has residue \(1\bmod\gamma\), because \(q\equiv-1\bmod4\); its residue modulo \(d\) is \(-qg\) and its residue modulo \(q\) is \(u d\gamma\). Thus \(\chi_d(N k)=\chi(g)\) and \(\theta(k)=\theta(u)\), using \(\theta(d)=\theta(\gamma)=1\). Conversely CRT matches each coprime residue class \(k\bmod d\gamma q\) with \(k\equiv1\bmod\gamma\) to exactly one pair \((u,g)\). Homothety changes the convergent lattice series by \(\mathfrak m_0|\mathfrak m_0|^{2s}/\beta\). Summing over the CRT residues and continuing to \(s=0\) gives
\[
 \sum_{u\in G_q}\theta(u) f_d(u S_0)
    = \frac{4 d\gamma q}{\beta}
              L(\overline{\psi_d}\theta,1).
\]
Indeed each ideal prime to \(d\gamma q\) has exactly one dyadic-primary generator, and \(\overline{\psi_d}((k))/N(k)=\chi_d(N k)/k\). This fixes the additive frame, the primitive ray character, and the original \(d\)-row. For a changed initial labelled \(S\) there is just the corresponding nonzero character scalar.

## The root number, including the two-primary factor

To compute the central sign put \(\eta=\overline{\psi_d}/\sqrt{N}\). The conductor of \(\eta\) is exactly \((d)(1+i)^3\) by a091/R28. Its global root number is \(+1\) for both original curves. At finite places away from \(q\), the new character \(\theta\) is unramified, so the ratio of the old local root numbers is \(\theta(\mathfrak f_d\mathfrak D_K)=1\): the different is \((1+i)^2\) and both \(d,1+i\) are killed by \(\theta\). This follows by using a uniformizer of order \(a(\eta_v)+v(\mathfrak D_K)\) in Tate's local formula. The infinite factor stays the same. At \(q\) the old unitary character is unramified and has \(\eta((q))=-1\), from the primary generator \(-q\) and the square norm \(q^2\) in the quadratic twist. The local character \(\theta_q\) has conductor exponent one and \(\theta_q(q)=1\): the global principal idele \(q\), with trivial components at infinity and unramified unit arguments at every other prime, gives this last equality. The conductor-one finite-field Gauss sum has normalized value 1. For either the residual character or its inverse, sum over the \(\mathbf F_q^\times\)-lines in \(\mathbf F_{q^2}^\times\). The additive trace on the unique trace-zero line \(i\mathbf F_q\) contributes \(q-1\), and all other lines contribute \(-1\). The nontrivial multiplicative character sums to zero over the lines, and \(\theta(i)=1\). The result is \(q\), canceled by the local normalizing factor \(q^{-1}\). The new local sign is therefore \(-1\). This proves \(W(\eta\theta)=-1\). The functional equation is self-dual after conjugating ideals, since \((\eta\theta)^c=(\eta\theta)^{-1}\). Thus \(L(\overline{\psi_d}\theta,1)=0\). [Local formulas (2.42), (2.43)](https://math.bu.edu/people/rohrlich/pcmi.pdf).

For completeness, a nontrivial ring-class character trivial on \(\mathbf F_q^\times\) and \(i\) has \(\theta(1+i)\in\{\pm1\}\), because \((1+i)^2=2i\). Its finite Gauss sum at \(q\) is still \(q\) and the old local contribution is \(\theta(1+i)^5\). Thus its sign is \(-\theta(1+i)\). Characters with \(\theta(1+i)=-1\) are permitted by this sign calculation, without an assertion that their central value is nonzero. When \(q\equiv3\bmod8\), the specific quadratic genus character \(\theta(v)=(N_{\mathbf F_{q^2}/\mathbf F_q}v/q)\) has this value. This separate 2-primary component does not occur in the odd-\(p\) trivial-Hall projection.

## Fourier inversion and the original binomial moments

For the trivial character the full sum is zero by [R26](R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md)'s original norm calculation. Fourier inversion now proves that the sum on each \(H_q\)-coset vanishes. Let \(p\) be an odd divisor of \(q+1\), and let \(e=v_p(q+1)\). On any \(H_q\)-coset the actual cyclic indices \(j\) used in R25 have the same residue modulo \(p^e\); this uses no freedom in the original generator \(r\). For \(0\le k<p\), the polynomial \(\binom{j}{k}\) is integral over \(\mathbf Z_p\), and thus constant modulo \(p^e\) on that coset. With the integral multiplier \(C\) of [R25](R25-two-original-binomial-moments-at-one-auxiliary-prime.md) we have unconditionally \(C B_{d,q,k}\in p^e\mathcal O_H\). For the sufficiently large primes to which R25's content ceiling applies, \(k=1,2\) both have content of exact \(p\)-valuation \(e\). More generally the trace idempotent of \(H_q\) kills \(f_d(S)\) identically; over \(\mathbf Z_p\) it is defined because \(p\nmid|H_q|\). On its complementary summand \(\sigma-1\) is invertible: modulo \(p\) its eigencharacters have nontrivial prime-to-\(p\) restriction to \(H_q\), and hence their \(\sigma\)-eigenvalue differs from 1. Consequently \(Cf_d(S)\) has cyclic primitives of arbitrary depth integral at these \(p\). These may be taken in the actual algebraic field localized away from \(p\): the inverse of \(\sigma-1\) on the complementary finite free summand is a rational matrix with determinant a \(p\)-unit, so no new completion-only algebraic value is being substituted. These statements concern the literal jets and moments of one inert auxiliary; the split-Gaussian auxiliaries, and the usual Selmer groups, require separate arguments.

## Review record and precise scope

The root independently checked the primary CRT substitution, the factor \(4d\gamma q/\beta\), the finite-field Gauss sum by its rational lines, and the exact hypotheses in the cited primary formulas. The residue indices in an \(H_q\)-coset differ by multiples of \((q+1)/4\), explaining their congruence modulo \(p^{v_p(q+1)}\). The scalar-inverse argument uses \(p\nmid4(q-1)\), not an illegal division by the full auxiliary degree.

The ordinary study-prime restriction in R25 is unnecessary for the characteristic-zero identity and its integral consequences proved here. Its pre-existing class-group implication stays valid; this calculation shows that, for this single inert auxiliary family, those particular zero tests are automatically satisfied. No assertion about the usual Selmer dimension or a successful original study prime follows.
