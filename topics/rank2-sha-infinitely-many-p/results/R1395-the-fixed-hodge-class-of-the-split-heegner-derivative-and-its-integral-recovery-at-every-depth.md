# R1395 — 原分裂环面导数的固定 Hodge 类与全深度整恢复

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md)。以下保留全部证明正文。

# The fixed Hodge class of the split toric derivative and its integral recovery at every depth

Write \(D:y^2=x^3-648\), \(C:y^2=x^3-200\), \(K=\mathbf Q(\sqrt{-3})\). Use the sufficiently large split primes, original embedding of \(K\), and fixed tame level of [the three finite norm shells](../notes/2026-12-08-three-finite-quaternion-norm-shells-for-the-first-digit-and-the-full-split-derivative.md). Work in the original coefficient DVR \(\mathcal O\), unramified at these primes. Normalize the newform \(f=f_C\) by its first coefficient. Put \(a_p(C)=\alpha+\beta\), \(\alpha\beta=p\), \(v_p(\alpha)=0\). Here \(\alpha^2-1\) is a unit. Write \(U(\sum a_t q^t)=\sum a_{pt}q^t\), \(Vf=f(q^p)\), \(f_\alpha=f-\beta Vf\). Use the true bounded ordinary toric quotient \(R(X)\) of the original weight variable. A nonzero \(R'(0)\) implies the finiteness of the whole usual \(\Sha(D/\mathbf Q)[p^\infty]\).

Take the two fixed tame Hecke polynomials \(P_1,P\) of the three-shell calculation. Each gives 1 on the entire \(C\) packet at classical tame weight two, 0 on all other tame packets, and they use disjoint prime supports. Their coefficients, including the denominators, are fixed. Only finitely many primes are excluded. With its original moving first polynomial and the same cross family \(S_\times\), put
\[
 W=\left.\partial_X\{P_1(T;X)(U^2-1)S_\times(X)\}\right|_{X=0},
 \quad J=P(T)(U^2-1)W,\quad J^\sharp=(U-\beta)J.
\]
All three forms have integral Fourier coefficients. We prove the following three statements, retaining the full tame old multiplicity.

* Put \(a=(\alpha^2-1)c B_=(0)R'(0)\), with the actual nonzero old Gram/normalizer scalar \(c\) and the actual diagonal-pivot ordinary reference \(B_=(0)\) of [the whole weight-two form](../notes/2026-12-08-the-original-split-toric-derivative-on-one-weight-two-overconvergent-modular-form.md). The factor multiplying \(R'\) is a unit. On the tame modular curve with the supersingular tubes removed,
\[
 [J^\sharp]=(\alpha-\beta)(\alpha^2-1)(1-\beta/\alpha)a\,[f].
                                                                    \tag{1}
\]
Brackets mean the class of the differential with this Fourier expansion in \(dq/q\). The right side is the pullback of a fixed rational holomorphic line on \(C\). In particular \(R'(0)=0\) if and only if \(J^\sharp=\theta G\), \(\theta=q\,d/dq\), for a single-valued overconvergent weight-zero modular function \(G\) on the ordinary locus.

* For every integer \(r\ge1\) set \(t_r=r(r-1)/2\) and let \(K_r=P^r(U^2-1)^r U^{t_r}\) at **fixed** weight two. In the integral lattice of Fourier series, simultaneously at every index,
\[
        K_r W\equiv (\alpha^2-1)^r\alpha^{t_r}\,a f_\alpha
                  \pmod {p^r}.                                     \tag{2}
\]
The same fixed selector \(P\) works for all \(r\). No slope constant depending on the study prime needs to be estimated.

* Let \(d\) run through the finite set obtained by expanding \(P^rP_1\) in the fixed-weight-two tame Hecke algebra as \(\sum_d c_{r,d} T_d\), with arithmetical normalization. Define a finite sum in the original place by
\[
 B_r=\frac56\sum_{j=0}^{r+1}(-1)^{r+1-j}\binom{r+1}j
  \sum_d c_{r,d}
  \sum_{\substack{x=(a_x+b_x j_B)/\delta\in\mathcal O_B\\
         {\rm Nrd}(x)=4d\,p^{t_r+2j},\ v_x=\bar b_x\in\mathbf Z_p^\times}}
   c_\times(x)\frac{\log_p\langle v_x\rangle}{\log_p(1+p)} .         \tag{3}
\]
Here \(j_B^2=-5,\ \delta^2=-3\), and \(c_\times\) includes the original primitive dyadic shell and both remaining old tests. Then
\[
 B_r \equiv (\alpha^2-1)^r\alpha^{t_r} a\pmod {p^r}.
                                                                    \tag{4}
\]
The first \(r\) with \(B_r\not\equiv0\bmod p^r\), if there is one, is exactly \(1+v_p(R'(0))\). There are \(r+2\) determinant exponents in (3). The first three are the previous first-digit test when \(r=1\).

## The whole ordinary row on the old space

Let \(E(X)\) be the analytic projector onto the whole ordinary CM packet in the original calculation, after shrinking the disk at zero. For the positive test sequence \(n=2(p-1)p^l,\ X_n=(1+p)^n-1\), the projected *classical* harmonic theta is a scalar times the whole normalized CM series with the tame \(2,3,5\) depletions and the same ordinary stabilization. This uses the full Hecke kernel at every integral ideal index in (3)–(4) of the cited weight-two calculation: after fixing a tame automorphic packet, the coefficient at every good index is its Hecke eigenvalue times the same old evaluation. The bad-index coefficients of the depleted series vanish. The wanted characters have constant conductors on this sequence. At \(n=0\) the curve \(C\) has additive reduction at \(2,3,5\); its discriminant has at these primes respective valuations \(10,3,4\) in this integral equation and its \(j\)-invariant is zero. Thus all three primitive Euler factors are already 1. The base of the normalized series is exactly \(f_\alpha\) in the original old realization.

More explicitly, for any fixed index \(m\) the normalized ordinary CM coefficient along this sequence is interpolated by the finite sum
\[
 h_m(X)=\sum_{\substack{N\mathfrak a=m\\
             (\mathfrak a,30\mathfrak p)=1}}
 \Phi(\mathfrak a)(1+X)^{
          \log_p\langle\Phi(\mathfrak a)\rangle/\log_p(1+p)} ,
\]
where \(\Phi\) is the Hecke character of \(C\) in the original embedding and \(\mathfrak p\) is the prime omitted by the ordinary stabilization. Its allowed values are units in this embedding of \(K\) into \(\mathbf Q_p\). Thus \(h_1=1\), \(h_m(0)=[q^m]f_\alpha\). On substituting the analytic unit-cutoff theta for the harmonic theta, the error is \(O_p(p^{n-c_p})\) on the entire ordinary packet, also after either of the fixed tame selectors. This is the original coefficientwise integral cutoff estimate, the ordinary \(U^{s!}\) projection preserving integrality and the remaining projector a bounded polynomial on the ordinary module near zero. In particular it applies separately at each fixed \(m\), not just at \(m=1\).

Put \(Z(X)=P_1(T;X)(U^2-1)S_\times(X)\), \(b(X)=[q]E(X)Z(X)\). For every \(m\), the analytic difference \([q^m]E(X)Z(X)-b(X)h_m(X)\) has valuation at least \(n-O_p(1)\) at \(X_n\). A nonzero germ of fixed finite order there would have valuation \(O_p(1)+O(v_p(X_n))=O_p(1+l)\). Hence each difference vanishes as a germ. The full base vanishing \(Z(0)=0\) on all old and \(p\)-stabilized packets was proved in the three-shell calculation. Differentiation gives
\[
                    E(0)W=b'(0)f_\alpha=a f_\alpha,                \tag{5}
\]
where the last equality is the previously normalized first-coefficient ratio, including its complete old reference. This proves the claimed one-dimensional output even at enlarged tame level.

## Proper cohomology and the elliptic line

Use the logarithmic-overconvergent modular de Rham comparison in [Coleman, Classical and overconvergent modular forms, Theorems 5.1, 5.4 and 6.1](https://www.math.uchicago.edu/~fcale/Files/Cole1.pdf). At weight two it identifies \(M_2^\dagger/\theta M_0^\dagger\) with the first de Rham cohomology of the ordinary wide open, allowing the cusp residues. It identifies \(U\) with \({\rm Ver}\) and gives \({\rm Ver}\,F=p\) for the Frobenius lift \(F\). All cuspidal sources here have zero cusp residues. At a supersingular annulus \(F\) acts on residues as \(p\) times the permutation on supersingular points, by the degree-\(p\) pullback of the annular parameter (Coleman's proof of Theorem 5.2). Thus \({\rm Ver}\) acts by the inverse permutation, with the ordinary coefficient-linear convention. Its square is the diamond permutation associated with the scalar \([-p]\) on tame point markings. On the total trivial-diamond subspace it is the identity on residues. This calculation is in characteristic zero. It places \((U^2-1)W\) in the image of the proper \(H^1_{\rm dR}\), by the exact residue sequence. The tame polynomial \(P\) now selects only the proper \(C\)-packet, on every old copy. One may check this over the complex numbers in proper algebraic de Rham cohomology and extend scalars, since the good Hecke operators are algebraic correspondences. The complex holomorphic and antiholomorphic \(C\) constituents have the same rational good eigenvalues.

On this proper packet the two eigenvalues of \({\rm Ver}\) are \(\alpha,\beta\), distinct. This follows from Eichler–Shimura for the good prime, or the two roots of the Frobenius polynomial on the \(C\)-quotient of the Jacobian and its old copies. The operator \(U-\beta\) kills the entire \(\beta\)-part of the class. The \(\alpha\)-component is represented by the genuine ordinary projection: cohomological comparison commutes with \(U\), and \(U^{s!}\) tends to the same ordinary idempotent on this finite-dimensional component. By (5) the resulting class is \((\alpha-\beta)(\alpha^2-1)a[f_\alpha]\).

It remains to identify the rational line without a choice of a varying crystalline period. Let \(b:X_1(N)\to C\) denote a fixed modular parametrization through the primitive \(C\)-factor, with nonzero rational pullback constant \(b^*\omega_C=c_b f\,dq/q\); the fixed tame degeneracy with unchanged \(q\)-expansion is understood. Since \(C\) has CM by \(\mathcal O_K\) and \(p\) splits, its reduction Frobenius is a CM endomorphism, defined over the unramified coefficient field and lifted by the same endomorphism on \(C\). Its differential is zero on reduction and the two roots of its characteristic polynomial are \(\alpha,\beta\); hence it acts on the holomorphic line by \(\beta\). Functoriality of good-reduction crystalline cohomology gives \(F[f]=\beta[f]\). At weight two the Frobenius pullback of \(f\,dq/q\) has expansion \(p Vf\,dq/q\), with no diamond factor on our character. Therefore \([f_\alpha]=(1-\beta/\alpha)[f]\). All the scalars besides \(a\) in (1) are units. The proper holomorphic class of \(f\) is nonzero and injects into open cohomology. Coleman's quotient now proves the asserted equivalence with a global overconvergent primitive.

For an intrinsic scalar test one can pair (1) with \(b^*(x\omega_C)\) in proper de Rham cohomology. On \(C\), the second-kind differential \(x\omega_C\) has its only pole at \(O\). In the parameter \(t=-x/y\) one has \(\omega_C=(1+O(t^6))dt\) and \(x=t^{-2}+O(t^4)\). Thus the proper cup product of \(\omega_C,x\omega_C\) is 1 in the residue convention \(\operatorname{res}((\int\omega_C)x\omega_C)\), and the pullback pair is multiplied by \(\deg b\). This gives the exact nonzero normalizing denominator \(\deg b/c_b\) for pairing \([f]\) with \(b^*(x\omega_C)\). The annular formula for the *numerator* uses local primitives of \(J^\sharp\,dq/q\) and retains the contributions of **all** deleted supersingular tubes. If \(b^*(x\omega_C)\) has ordinary poles one removes their tubes also and takes their residues, counting a tube only once. Such a local primitive exists on each annulus by residue zero. Its additive constant does not change the answer, since \(b^*(x\omega_C)\) has zero residues. There is no reduction of the numerator to the finite jet at \(O\) in this calculation.

## Uniform integral recovery on the ordinary locus

For fixed \(r\ge1\) put \(n=(p-1)p^{r-1}\), \(x_r=(1+p)^n-1\), \(v_p(x_r)=r\). Coefficientwise \(Z(X)\) is integral and \(Z(0)=0\), so \(Z(x_r)/x_r\equiv W\bmod p^r\). At these exponents all unit powers in the one-coordinate cutoff agree with \(v_x^n\); the nonunit terms have valuation at least \(n\ge2r\). The classical tame harmonic theta of weight \(2+n\) therefore computes \(Z(x_r)\) modulo \(p^{2r}\) when the good varying-weight operators are evaluated at that very weight. Each occurrence of \(U\) may be replaced by \(T_p\) on tame classical forms modulo \(p^{2r}\): their \(q\)-expansions differ by \(p^{n+1}V\langle p\rangle\), and \(U\) preserves integral expansions. The resulting classical form divided by \(x_r\) is integral, by geometric irreducibility and the \(q\)-expansion principle on the smooth proper fine modular curve. It represents \(W\bmod p^r\).

There is also such a tame integral representative for \(f_\alpha\bmod p^r\) in the very same weight. Multiply \(f\) by \(E_{p-1}^{p^{r-1}}\), the normalized Eisenstein lift of the Hasse invariant to this power; its expansion is \(1\bmod p^r\). Use \(f_\alpha=(U-\beta)f/\alpha\) and the same \(T_p\) replacement. More generally any fixed-weight-two good \(T_\ell\) acting on either expansion may now be computed modulo \(p^r\) by the high-weight \(T_\ell\), since \(\ell^n\equiv1\bmod p^r\) for every prime in the fixed support. All polynomials used have integral coefficients at \(p\). These congruences persist under composition, regardless of their lengths. In particular any such operator product applied to \(W-a f_\alpha\) has an integral cuspidal tame representative of weight \(2+n\) modulo \(p^r\).

Set \(K_0=1\) and \(Z_0=W-a f_\alpha\). We prove \(K_rZ_0\equiv0\bmod p^r\) inductively. Suppose \(K_{r-1}Z_0\in p^{r-1}\mathcal O[[q]]\), which is immediate for \(r=1\). Apply the preceding approximation at precision \(r\) to \(K_{r-1}Z_0\); its integral tame representative is divisible by \(p^{r-1}\) as a section by the \(q\)-expansion principle. Reduce the quotient modulo \(p\), divide by \(A^{p^{r-1}}\) (\(A\) the Hasse invariant) and apply Kodaira–Spencer. We get an actual differential on the fine curve with the desired expansion. It is cuspidal, and has poles of order at most \(p^{r-1}\), all supersingular.

On a Laurent differential with pole order \(\le M\), relative Cartier gives order \(\le1+\lfloor(M-1)/p\rfloor\) and preserves regularity everywhere else. Use the coefficient-linear \(\sigma_*C_{\rm abs}\) as in the three-shell calculation, so its \(q\)-expansion is \(U\) even for external coefficients. After \(r-1\) applications the poles are at worst simple. The operator \(U^2-1\) kills all their residues by the same true diamond permutation; the result is a proper holomorphic differential. Applying \(P\) places it in the reduction of the classical tame \(C\) old space. Indeed holomorphic differentials lift on the smooth proper model, and \(P\) is an integral projector on its characteristic-zero tame lattice at these primes. This old residual space is ordinary, since \(U=T_p\bmod p\) acts there by the nonzero scalar \(\alpha\bmod p\).

To see that this particular proper form is zero, return to the genuine characteristic-zero ordinary \(C\)-projection of \(K_rZ_0/p^{r-1}\). It is zero by (5) and commutation on the whole ordinary packet. On integral \(q\)-expansions the ordinary projection by limits of \(U^{s!}\) preserves congruences. On its weight-two classical output, the integral finite selector of (7) of the weight-two comparison isolates \(C\) and preserves congruences as well. The proper mod-\(p\) form just constructed already lies entirely in that residual summand (a tame \(C\) lift and its ordinary stabilization coincide modulo \(p\)). Hence it equals its own projected reduction, which is zero. This completes the induction and proves (2). In particular each new division by \(p\) has been made on a tame classical lift of controlled weight, before dividing by the indicated power of Hasse in characteristic \(p\).

## Finite raw evaluation and scope

All repeated operators \(P\) in (2) act after differentiating, at weight two. When re-expanding \(P^r\) into good integral \(T_d\)'s, repeated primes contribute their genuine weight-two central terms by \(T_\ell T_{\ell^h}=T_{\ell^{h+1}}+\ell T_{\ell^{h-1}}\). Their prime support is disjoint from that of \(P_1\). At an index \(dp^s\) with \(d\) from \(P^r\), all the good operators in the one varying \(P_1(X)\) therefore read only coprime coefficients. Its first application introduces no derivative of a weight-dependent central factor. This gives exactly (3) from the first coefficient of \(K_r W\). The terms at exponent zero when \(r=1\) still use the single physical unit cutoff. Taking the normalized first coefficient \(a_1(f_\alpha)=1\) proves (4) and its first-failure assertion.

The global cohomology test and all the finite sums recover the ordinary derivative at its original place. The estimates are uniform in the depth \(r\) and in the sufficiently large split primes with the given old splitting hypotheses. They leave open whether a finite sum fails its congruence for infinitely many of those primes.
