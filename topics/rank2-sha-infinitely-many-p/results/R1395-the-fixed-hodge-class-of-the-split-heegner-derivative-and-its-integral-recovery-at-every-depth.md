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

---

## Supplement: a single puncture and the exact elliptic integrals at its algebraic poles

This is a supplement to [the fixed Hodge class of the split toric derivative](../notes/2026-12-08-the-fixed-hodge-class-of-the-split-heegner-derivative-and-its-integral-recovery-at-every-depth.md). Keep its notations, split primes, fixed coefficient place, two weight-two forms \(W,J=P(U^2-1)W\), and fixed modular map \(b:X\longrightarrow C:y^2=x^3+d,\ d=-200\). We may use the trivial-diamond modular curve and choose \(b\) to factor through \(X_0(N)\). Via the tame fine cover take \(b^*\omega=c_b f_C\,dq/q\), \(\omega=dx/(2y)\). Put \(D_b=\deg(b)/c_b\) in this convention; when using the fine cover take its degree as well. We exclude the fixed bad primes. Write \(a=(\alpha^2-1)cB_=(0)R'(0)\) as in the Hodge comparison.

For each study prime let \(\pi\in\mathcal O_K\) be the actual reduction Frobenius of \(C/\mathbf F_p\), lifted to this curve by CM. Its action on \(\omega\) is the nonunit \(\beta\). Put
\[
 \lambda=\pi^2-1,\qquad B=[\lambda]\circ b,\qquad X_C=x^3.
\]
The adjoint eigenvalue is \(\bar\lambda=\alpha^2-1\). The endomorphism \([\lambda]\) is finite étale on the good integral elliptic model: its degree \(M=N\lambda=\#C(\mathbf F_{p^2})=(p+1)^2-a_p(C)^2\) is prime to \(p\). Its special-fiber geometric kernel is precisely \(C(\mathbf F_{p^2})\). By [the fixed-center first-digit construction](../notes/2026-12-08-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md), every supersingular image under the fixed \(X_0(N)\)-map \(b\) lies in that group. Consequently all supersingular points of the source map to \(O\) under \(B\) on the special fiber.

## The actual trace to a once-punctured curve

For \(L=W\) or \(J\), use the proper finite map \(B\) to take the trace of the overconvergent differential \(L\,dq/q\) to the ordinary-affine lift of \(C^\circ=C-\{O\}\). More precisely first restrict to the complement of \(B^{-1}(O)\) on the special fiber. This complement is contained in the source ordinary locus. The inverse images of a cofinal system of strict neighborhoods of the target tube eventually lie in any given open strict neighborhood of the source ordinary tube. This follows from finiteness, or by a local parameter at each point above \(O\): on an annulus about its tube the valuation of a target parameter increases with positive local degree when going inward, after shrinking the excess radius. Enlarging the deleted source set by ordinary points causes no new input poles. Trace of differentials is the finite dualizing trace; in particular it introduces no poles at smooth branch points. Fixed tame-level factors in the fine model are unchanged. The resulting differential is defined on an actual strict neighborhood.

Use the idempotent \(\Pi=\frac16\sum_{u\in\mu_6} u^{-1}[u]^*\), where \([u]^*\omega=u\omega\). There is a one-variable overconvergent function \(F_{L,p}\) with
\[
          \Pi B_*(L\,dq/q)=F_{L,p}(X_C)\,\omega .
\]
Indeed the smooth affine coordinate ring of \(C^\circ\) is finite over the polynomial \(X_C\)-line. Its invariants under \(\mu_6\) are exactly the polynomials in \(X_C\), by reduction to the monomials \(x^j\) and \(x^jy\). The same holds with weak completions: it follows from this finite free module presentation and the idempotent of order 6. The original input is integral on the ordinary formal tube at the chosen place. To see this, it is bounded on the ordinary affinoid since it is overconvergent there, and its expansion at the cusp is integral. Clear a scalar denominator; reduction and the \(q\)-expansion at that cusp on the geometrically irreducible ordinary special fiber eliminate every vertical denominator. The same reasoning after division by \(p^s\) compares integral expansions modulo \(p^s\). Equivalently one uses the \(q\)-expansion principle on sections of the ordinary formal model, with the canonical Hodge trivialization in the expansion. Integral trace on dualizing sheaves and the unit denominator 6 give \(F_{L,p}\in\mathcal O\langle X_C\rangle\), as well as overconvergence over the fraction field.

Rigid cohomology of the target with one puncture equals proper \(H^1(C)\), by the residue sequence. Its \(u\)-character for \([u]^*\) is the holomorphic line \([\omega]\), since the other CM character is \(u^{-1}\). The finite trace commutes in cohomology with Frobenius \(F\), hence with \({\rm Ver}=p F^{-1}\), after restricting both source and target to the stated complements. This is functoriality of the trace of a map of good reductions; it can also be verified away from the finite branch set by finite étale trace, then by injectivity upon deleting additional geometric points. The Frobenius is the one induced by absolute special-fiber Frobenius over \(\mathbf F_p\), extended coefficient-linearly, so restriction from the original modular \(U\) gives exactly \({\rm Ver}\). These maps need only commute on cohomology.

For \(L=W\) write the trace class as \(h_W[\omega]\). Applying \(U^2-1\) before the trace gives \((\alpha^2-1)h_W[\omega]\). On the modular side \((U^2-1)W\) already has zero annular residues and lies in proper cohomology. Its complete ordinary \(C\)-projection is \((\alpha^2-1)a f_\alpha\). Trace by \(b\) kills all non-\(C\) proper systems, and after \(\Pi\) kills the remaining opposite CM line. Here the complete ordinary old row, not merely its first coefficient, was proved in the Hodge comparison. Now \(b_*[f_C]=D_b[\omega]\), \([f_\alpha]=(1-\beta/\alpha)[f_C]\), and \([\lambda]_*\omega=\bar\lambda\,\omega\), since pullback acts by \(\lambda\) and the degree is \(\lambda\bar\lambda\). This gives
\[
 \begin{split}
   [F_{W,p}(X_C)\omega]&=h_W[\omega],
       & h_W&=(\alpha^2-1)(1-\beta/\alpha)D_b\,a,\\
   [F_{J,p}(X_C)\omega]&=h_J[\omega],
       & h_J&=(\alpha^2-1)h_W.                                   \tag{1}
 \end{split}
\]
For the second identity insert \(P\) on the proper modular class, where it is the identity on the entire surviving packet. No assertion about \(P\) on nonproper residue classes is needed. The compression map has degree \(M\deg b\), which grows with \(p\); all its residue-tube contributions are included.

## The rational functional and finite inputs at every precision

Define the rational functional on polynomials by
\[
       \mathcal L(X_C^j)=(-d)^j\frac{(1/3)_j}{(5/6)_j}.
\]
On \(C^\circ\) one has
\[
 d(x^{3j+1}y)=\big((6j+5)X_C^{j+1}+(6j+2)d X_C^j\big)\omega.
\]
Hence \([P(X_C)\omega]=\mathcal L(P)[\omega]\) for every polynomial. Every displayed moment is \(p\)-integral: in each block of length \(p^h\), the first numerator and denominator indices in the products \(6j+2\) and \(6j+5\) divisible by \(p^h\) are \((p^h-1)/3\) and \(5(p^h-1)/6\), respectively, since \(p\equiv1\bmod6\). Thus in every initial segment the numerator count is at least the denominator count for every \(h\). The functional extends with norm one to the Gauss-unit Tate algebra. For an overconvergent series its value is also the de Rham class scalar: the reduction of each monomial by the displayed differential equation yields a polynomial primitive of norm at most polynomial in the index. Explicitly a coefficient is a factor \(1/(6i+5)\) times a product of successive ratios \((6t+2)/(6t+5)\) and powers of the unit \(d\); the count discrepancy on any interval is at most one per power \(p^h\), with no terms above \(\log_p(6j+5)\). Exponential decay of an overconvergent input absorbs these losses, giving an overconvergent primitive after subtracting the scalar. In particular
\[
                         \mathcal L(F_{L,p})=h_L.                   \tag{2}
\]

Fix \(r\ge1\), \(m=p^{r-1}\). The Hodge comparison supplied a true tame integral weight \(2+(p-1)m\) lift \(\widetilde L_r\) of the \(q\)-expansion of \(L\) modulo \(p^r\); for \(J\) the extra Hecke actions at this weight preserve that precision. Normalize \(E_{p-1}\) to have constant term 1. The algebraic differential \(\nu_r=\mathrm{KS}(\widetilde L_r/E_{p-1}^m)\) represents \(L\,dq/q\) modulo \(p^r\) on the entire ordinary formal tube. Indeed the denominator is invertible there and its expansion is \(1\bmod p^r\); apply the integral \(q\)-expansion argument above. The zeros \(Q_i\) of \(E_{p-1}\) are the distinct unramified Hensel lifts of its simple supersingular reductions, on the fixed smooth fine curve. There are \(d_N(p-1)\) of them, \(d_N\) the fixed Hodge degree. These lifts, for a fixed \(p\), are the **same at every \(r\)**.

Let \(\Pi B_*\nu_r=F_{L,p,r}(X_C)\omega\), a rational differential. Away from the formal disk of \(O\) it is integral and congruent to the actual trace modulo \(p^r\), by finite dualizing trace on the model. All poles are among the six translates of \(V_i=B(Q_i)\) and have order at most \(m\). At an originally regular branch, trace remains regular, and in characteristic zero an input pole of order \(\le m\) gives a target pole of order at most \(m\) by the local trace formula. Each \(V_i\) reduces to \(O\), over an unramified extension. If \(V_i\ne O\) put \(z_i=x(V_i)^{-3}\); the formal parameter \(s=-x/y\) has \(v_p(s(V_i))\ge1\), so \(v_p(z_i)\ge6\). Combine equal nonzero \(z_i\). The finite poles on the \(X_C\)-line are \(1/z_i\); the rational denominator with constant term 1 is \(D_r(X_C)=\prod_i(1-z_i X_C)^{e_i}\) with \(e_i\le m\). The pole at infinity contributes at most \(m\) to the possible excess of numerator over denominator degree, including the case of some \(V_i=O\). Thus
\[
 F_{L,p,r}=B_r/D_r,\quad
 \deg B_r\le \big(d_N(p-1)+1\big)m,\qquad
 v_p([X_C^j]D_r^{-1})\ge6j.                                      \tag{3}
\]
The boundedness of \(F_{L,p,r}\) on the affine integral tube and the integrality of \(D_r\) give integral numerator coefficients. Therefore, modulo \(p^r\), \(F_{L,p}\) is given by a polynomial of degree at most \((d_N(p-1)+1)m+\lfloor(r-1)/6\rfloor\). Equations (2)–(3) compute its entire scalar to that precision, with no further denominator in the moments. The high-weight theta used for \(\widetilde L_r\) is fixed by \(O_N(p^r)\) initial original norm coefficients, via the degree of the cuspidal Hodge bundle on the fixed tame curve (at all precisions by successive integral reduction). Division by \(X_{(p-1)m}\) in forming the lift requires the higher precision in the Hodge comparison. Operations on the finite spaces, including \(T_p\) and the growing-degree map \(B\), need not take linear time. The exact trace \(F_{L,p}\) is overconvergent; (3) asserts rationality for its genuine finite approximants.

## The elliptic logarithmic part of the same poles

The fixed functional permits an exact characteristic-zero separation of the elliptic integrals of these poles. Let
\[
 G(z)=\sum_{j\ge0}\frac{(1/3)_j}{(5/6)_j}z^j,\qquad
 Z(V)=\frac{y(V)}{x(V)}G(-d/x(V)^3).
\]
The recurrence gives \((1-z)zG'-(1/6+z/3)G=-1/6\). Substituting \(z=-d/x^3\) and using \(y^2=x^3+d\) gives
\[
                         dZ=x\,\omega .
\]
In the formal disk of \(O\) its prescribed primitive has Laurent expansion \(-1/s+O(s^5)\) with zero constant. This is a genuine convergent elliptic integral of the second kind on the indicated punctured disk. The sign follows also from \(y/x=-1/s\).

Write \(F_{L,p,r}\) in partial fractions over the splitting field of the fixed poles at this \(p\). Its polynomial part has rational-functional value in its algebraic coefficient field. For a term \((1-vX_C)^{-k}\), \(v\ne0\), one has
\[
 \mathcal L((1-vX_C)^{-k})=
  \frac{1}{(k-1)!}\left(\frac d{dv}\right)^{k-1}
          \{v^{k-1}G(-dv)\}.
\]
The substitution \(v=x(V)^{-3}\) writes \(G(-dv)=(x(V)/y(V))Z(V)\). Every term in which at least one derivative lands on \(Z\) is algebraic at the marked point by \(dZ=x\omega\). The coefficient of its undifferentiated value is exactly \(-6\) times the residue at \(V\) of \((1-vX_C)^{-k}\omega\). Indeed in the local parameter \(z'=x^{-3}\) the differential is \(\omega=-(x/y)\,dz'/(6z')\); taking the residue at \(z'=v\) gives the claimed derivative of \((z')^{k-1}x/y\). Each nonzero \(v\) corresponds to a free six-point orbit in the punctured formal disk. The residue and \(Z\) transform under mutually inverse characters, so summing all six points replaces the factor 6. We obtain an exact identity
\[
        \mathcal L(F_{L,p,r})=
          A_{L,p,r}-\sum_{V\ne O}
             {\rm res}_{V}\big(F_{L,p,r}\omega\big)\, Z(V),         \tag{4}
\]
where \(A_{L,p,r}\) is algebraic and computable by the given rational operations and polynomial moments. The target poles are from one finite set for all \(r\) at this study prime. If a pole is \(O\) itself its polynomial part is included in \(A_{L,p,r}\).

For \(L=J\) the residue of the **actual** source at every supersingular annulus is exactly zero in characteristic zero. Each \(\nu_r\) has at most the single pole \(Q_i\) in the corresponding source disk. Its individual residue belongs to \(p^r\mathcal O\): expand on the punctured ordinary side of that formal disk; congruent sections on the ordinary formal model give congruent Laurent residues, and the annular residue of \(\nu_r\) is the residue at its one algebraic pole, in the same orientation. One can see boundedness of residue directly in the \(p\)-adic completion of the punctured local Laurent ring, extracting the \(t^{-1}dt\) coefficient; equivalently apply this extraction on each mod-\(p^r\) ordinary overlap and pass to the limit. Branch traces sum these residues, so the same divisibility holds for the residues in (4). At this fixed \(p\) all the finitely many \(Z(V)\) appearing for \(V\ne O\) have finite absolute value. Consequently the entire displayed elliptic-integral sum tends to zero when \(r\to\infty\), and \(h_J=\lim_r A_{J,p,r}\). For \(W\) in place of \(J\), the same proof identifies the limiting residues with the transported *actual* annular residues of \(W\), without claiming they vanish or are algebraic.

Thus the individually identified algebraic pole integrals in the proper normalized calculation do not furnish a surviving elliptic logarithm for an analytic-subgroup-theorem argument. The remaining algebraic finite-precision values have a well-defined \(p\)-adic limit, whose nonvanishing at infinitely many study primes is still open.


## A uniform degree bound and the connected trace at the cubic point

Let \(F=F_{L,p}=\sum f_j X_C^j\). There is a sharper bound than (3) for its reduction, independent of the number of supersingular points:
\[
 \deg(F\bmod p^r)\le\lfloor p^{r-1}/6\rfloor,\qquad
 v_p(f_j)\ge 1+\lfloor\log_p(6j-1)\rfloor\quad(j\ge1).            \tag{5}
\]
To see it, complete the smooth target at its special point \(O\), after extending the unramified base to split the finitely many preimages. Its ring is \(\mathcal O[[s]]\). The finite source over this ring is a product indexed by the special-fiber preimages. In each factor over a supersingular point the only denominator of \(\nu_r\) is the \(m\)-th power of the ideal of its one horizontal Hensel zero \(Q_i\), \(m=p^{r-1}\). The pullback \(s-s_i\), \(s_i=s(BQ_i)\in p\mathcal O\), belongs to this ideal. Thus \((s-s_i)^m\) times the local dualizing trace is regular. On the \(p\)-adically completed punctured Laurent ring the trace itself is already integral: \(s-s_i=s(1-s_i/s)\) is a unit there and the numerator is integral. Consequently we may use \((s-s_i)^m\equiv s^m\bmod p^r\) in that ring even when multiplying by the trace. Indeed for \(1\le t\le m\) its nonleading term has valuation at least \(r-1-v_p(t)+t\ge r\). All remaining factors are regular. The same proof works for the six translates, as \([u]\) preserves the origin parameter up to its unit scalar. The integral differential \(\omega\) is a unit times \(ds\). Thus modulo \(p^r\) the Laurent order of \(F\) is at least \(-m\). Its reduction on the affine curve is already polynomial by (3). The highest nonzero monomial has pole exactly six times its degree, also over \(\mathcal O/p^r\), by its unit leading term. This gives (5), including its asserted coefficient bound by choosing the largest \(p^{r-1}<6j\).

More is true of the primitive. Put \(\mu_j=\mathcal L(X_C^j)\). The exact coefficient recurrence for the derivative of \(xy\sum g_i X_C^i\) gives
\[
 F\omega=h_L\omega+d\!\left(xy\sum_{i\ge0}g_i X_C^i\right),
 \qquad
 g_i=\frac{\sum_{j>i}f_j\mu_j}{(6i+5)\mu_{i+1}}
       \ \in p\mathcal O .                                        \tag{6}
\]
The denominator has valuation \(v_p((6i+2)\mu_i)\). For each \(p^a\), the initial product defining \(\mu_i\) has a surplus of at most one numerator multiple. If \(p^a\mid 6i+2\), the index \(i\) is the first numerator position of its block and the product ending just before it has zero surplus for this \(a\). No \(p^a>6i+2\) contributes. This bounds the valuation of the denominator by \(\lfloor\log_p(6i+2)\rfloor\); the numerator has valuation at least \(1+\lfloor\log_p(6i+5)\rfloor\) by (5). The logarithmic loss preserves overconvergence. Substituting the coefficient formula and its constant term verifies (6).

The connected Frobenius isogeny \([\pi]\) preserves the integral formal affine tube of \(C-\{O\}\) in both inverse-image and direct-image directions. On the special fiber it is relative Frobenius. Its finite flat trace on integral functions lands in \(p\mathcal O\langle C^\circ\rangle\), since the trace on the reduced special fiber is zero at the generic point of its purely inseparable extension, hence everywhere. Trace of differentials commutes with \(d\) in characteristic zero, and \([\pi]_*\omega=\alpha\omega\). Iteration of (6) yields the whole-tube congruence
\[
             \alpha^{-k}[\pi^k]_*(F\omega)\equiv h_L\omega
                                  \pmod {p^{\,k+1}},\quad k\ge0.   \tag{7}
\]
It applies to the original \(W\) as well as \(J\). Let \(T=(0,\sqrt d)\), a chosen nonidentity point of \(C[1-\zeta_3]\). The hypotheses on the split study primes make \(T\) rational on reduction (here \(\sqrt d=10\sqrt{-2}\)). Then \(\pi T=T\) on the characteristic-zero CM model as well, by tame torsion specialization. In particular \(p^{-k}\sum_{U\in C[\pi^k]}F(x(T+U)^3)\equiv h_L\bmod p^{k+1}\). This uses \([\pi^k]^*\omega=\beta^k\omega\) and \(\alpha\beta=p\), with all connected translates in the same ordinary tube.

Set \(\delta=1-\zeta_3,\ \kappa=\lambda/\delta\). The division is integral since \(\lambda T=0\). For the following formulas define
\[
                 G_{\rm src}\omega=[\delta]_*\Pi b_*(L\,dq/q).
\]
On the ordinary complement of \(\delta C(\mathbf F_{p^2})\) this defines a regular integral section, in the sense of restriction used above. At its first digit it is the actual rational differential obtained by using \(\nu_1\); it has at most simple poles at the displayed finite group. Its scalar is invariant under all six units. Commutation of the CM traces and the projection gives \(F\omega=[\kappa]_*(G_{\rm src}\omega)\). On the characteristic-zero prime-to-\(p\) group \(C[\lambda]\), the image of \(\kappa\) is \(C[\delta]\) and its kernel is \(\delta C[\lambda]\): the image of \(\delta\) has index three and has the required cardinality. Hence the two nonzero fibers above \(\pm T\) exhaust the complement, and negation identifies their sums. The trace normalization supplies exactly the factor \(\iota(\kappa)\), the pullback scalar on the chosen differential. In particular (7) becomes
\[
 \frac{1}{2\iota(\kappa)p^k}
 \sum_{V\in C[\lambda]\setminus\delta C[\lambda]}
 \sum_{U\in C[\pi^k]}G_{\rm src}(V+U)\equiv h_L\pmod {p^{k+1}}.   \tag{8}
\]
Indeed \(\kappa\) permutes the connected group. All points in these sums lie in the regular integral domain of \(G_{\rm src}\) by their reductions. For \(k=0\) the left side equals \(F(0)\) exactly. On reduction, for an original point with \((\mathrm{Fr}^2-1)P=T\), its three successive square-Frobenius conjugates are \(P,P+T,P-T\); their images under \(\delta\) agree. The coset in (8) accounts for this actual cubic motion.

## A single fixed tame center for the first digit

There is a positive-density subfamily of the same split study primes on which (8) at \(k=0\) can be evaluated by a residue at one fixed marked point. Choose a sufficiently large auxiliary prime \(\ell\equiv1\bmod12\) and an \(\ell\)-torsion point \(Q\ne O\) in characteristic zero. Require \(\pi\bmod\ell=aI\), where \(a^2=-1\bmod\ell\). These additional Frobenius conditions are compatible with the fixed splitting and any original finite Frobenius conditions. Indeed the CM image over the fixed coefficient/old field contains a fixed congruence subgroup of \((\mathcal O_K\otimes\widehat{\mathbf Z})^\times\), by CM reciprocity. Thus at sufficiently large \(\ell\) its full \(\ell\)-factor can be varied with the fixed old restrictions unchanged. Choosing the scalar ensures stability under the two rational CM orientations; Chebotarev gives positive density. If the original hypotheses include \(H^2\ne1\), the discarded primes \(a_p(C)=\pm1\) have density zero by the same open CM image and the density of a trace fiber modulo growing auxiliary powers (use the Hasse bound for \(a_p\equiv\pm1\bmod p\)). Write \(q=p^2\) in this paragraph and subsequently. We have \(Q^q=-Q,\ T^q=T\), where on points the exponent denotes arithmetic \(q\)-power Frobenius of coordinates.

Define on \(C\)
\[
 f(P)=\frac{y(P)-\sqrt d}{y(P)+\sqrt d},\qquad
 V(P)=f(P-Q)f(P+Q),\qquad e=(q-1)/3 .
\]
These functions are normalized to have value 1 at \(O\) in the case of \(f\) and \(V\); for \(V\) this uses \(f(-P)=1/f(P)\). The divisor of \(f\) is \(3[T]-3[-T]\). The four support points of \(\operatorname{div}V\) are \(T\pm Q,-T\pm Q\), all distinct, and all outside \(C(\mathbf F_q)\). The function \(V\) is \(\mathbf F_q\)-rational and is invertible at every rational point. The divisor \((\operatorname{div}V)/3\) has class \(4T=T\) in \(\operatorname{Pic}^0(C)\); equivalently \(V/f^2\) is a cube, as its divisor divided by three has trivial class and its value at \(O\) is 1. Normalizing a function for this principal divisor at \(O\) gives the stated identity over \(\mathbf F_q\). The reduced Tate pairing identifies the character
\[
           P\longmapsto V(P)^e,\qquad P\in C(\mathbf F_q),
\]
with evaluation against \(T\). Indeed the divisor \([P]-[O]\) avoids the full support, and its two evaluations of \(V\) give the displayed expression. Perfection on \(C(\mathbf F_q)/3\) paired with \(C(\mathbf F_q)[3]\) makes this character nontrivial. Functoriality and \(\bar\delta T=0\) show that its kernel contains \(\delta C(\mathbf F_q)\), which has index three and so is the whole kernel.

Let \(m_\lambda\) have divisor
\(\sum_{P\in C(\mathbf F_q)}[P]-M[O]\).
The group sum is \(O\): by cancellation only the two-primary involutions could contribute, and the \(\mu_3\)-stable subgroup of \(C[2]\) is either zero or all of it. One can normalize a leading coefficient to define the function over \(\mathbf F_q\). At this digit take \(G_{\rm src}\) on the special fiber and put \(H_*=G_{\rm src}(2-V^e-V^{-e})\). The scalar factor vanishes to order at least two wherever the character is trivial. Hence at the possible simple poles of \(G_{\rm src}\) on \(\delta C(\mathbf F_q)\), including \(O\), the product is regular and vanishes. On the two nontrivial cosets it equals \(3 G_{\rm src}\). The residue theorem for \(H_*\,d\log m_\lambda\) now gives
\[
 F(0)=-\frac{1}{6\iota(\kappa)}
       \sum_{S\in\{T+Q,T-Q,-T+Q,-T-Q\}}
                  {\rm res}_{S}(H_*\,d\log m_\lambda)\pmod p.      \tag{9}
\]
There are no further poles. The equalities under negation and \(q\)-Frobenius reduce this sum to twice the trace from \(\mathbf F_{q^2}\) of the residue at \(S=T+Q\), extending externally the fixed old coefficient field in the semilinear comparison. More explicitly, apply \(q\)-Frobenius on geometric data while fixing the old coefficients; the rational maps and the geometric kernels are over \(\mathbf F_q\). When the input coefficients already lie in \(\mathbf F_q\) this is literally the field trace. In general use the linear extension of this operation from the geometric coefficients.

A fixed elliptic cubic cover makes the coefficient and its kernel explicit. The normalization of \(z^3=V(P)\) is connected because \((\operatorname{div}V)/3\) has nontrivial class; it is finite étale and genus one since all multiplicities are divisible by three. Use its point above \(O\) with \(z=1\). At any point above \(S=T+Q\) the variable \(z\) is a uniformizer and \(V=z^3\). Consequently
\[
 {\rm res}_S(H_*\,d\log m_\lambda)
   =-[z^{q-2}]\;G_{\rm src}(P)\,K(P)\frac{\omega}{dz},\qquad
                       K=D_0\log m_\lambda,\quad D_0=2y\,d/dx.    \tag{10}
\]
The result is independent of the chosen point over \(S\). Equivalently the coefficient is the \(q\)-th power of the value of \(C_{\rm abs}^2(zG_{\rm src}\,d\log m_\lambda)/dz\) at that point. This follows by taking the residue of \(z^{-q}(zG_{\rm src}\,d\log m_\lambda)\) and applying the absolute Cartier operator twice, including its action on coefficients.

In fact the moving Miller function itself can be removed from (10). Put \(H=\alpha\bmod p\), \(R=D_0^{p-2}x\). In the function field of \(C/\mathbf F_p\) one has the exact identity
\[
 K(P)=\frac{y(P)+y(P)^q}{x(P)-x(P)^q}-R(P)^p-HR(P).               \tag{11}
\]
Here is a verification including the marking and the constants. For a characteristic-zero point \(U\) of order prime to \(p\), let \(a_U=E_1^*(U)\) in the Néron normalization of this Weierstrass model. Its reduction at any nonidentity prime-to-\(p\) point is integral and Galois-equivariant. For example choose an integer \(c\equiv1\bmod\operatorname{ord}(U)\) with \(p\nmid c(c-1)\), and use \(D_0\log\theta_c(U)=c(c-1)a_U\). The normalized divisor of this smoothing has support in \(C[c]\); even if \(U\) has order dividing \(c-1\), it is outside that support. The resulting logarithmic derivative is integral there on the good model. Its definition commutes with residue-field Frobenius. On reduction
\[
                         a_U^p-Ha_U=R(U).                           \tag{12}
\]
For an algebraic proof, take an integer \(N\) killing \(U\), \(p\nmid N\). A Miller function of divisor \(N[U]-N[O]\) has normalized logarithmic derivative \((g_U-a_U)\omega\), \(g_U(P)=(y(P)+y(U))/(x(P)-x(U))\), by the reduced zeta addition formula. Apply the logarithmic derivative identity \(v^p=Hv-D_0^{p-1}v\), use \(D_0g_U=x(P)-x(P-U)\) and take the constant Laurent coefficient at \(O\); \(R\) is odd, while the explicit quotient \(g_U\) has zero constant term since \(x=s^{-2}+O(s^2),\ y=-s^{-3}+O(s)\). This is the same argument as for the genuine rational-point residues in [the fixed-center comparison](../notes/2026-12-08-one-fixed-cm-center-and-a-linear-number-of-input-coefficients-for-the-physical-split-first-digit.md); it applies over the algebraic closure before imposing any \(q\)-rationality.

The characteristic-zero normalized division function for \([\lambda]\) has divisor \(\sum_{U\in C[\lambda]}[U]-M[O]\) and logarithmic derivative \((\lambda a_{\lambda P}-M a_P)\omega\), using the CM differential embedding for the scalar \(\lambda\). This follows from the complex sigma division formula, or directly because the nonholomorphic terms of the reduced zetas cancel, the residues at every pole agree, and negation eliminates the possible constant holomorphic differential. Since the kernel is étale, the logarithmic derivative specializes to \(d\log m_\lambda\). At a tame marked point off the displayed poles, \([\pi^2]P\) reduces to \(P^q\), and \(a_{[\pi^2]P}\) reduces to \(a_P^q\) by equivariance and prime-to-\(p\) lifting. The addition formula gives \(a_{\lambda P}=a_{[\pi^2]P}-a_P+(y^q+y)/(x^q-x)\) after reduction. Finally \(\iota(\lambda)=-1,\ M=1-H^2\bmod p\), and (12) gives \(a_P^q-H^2a_P=R(P)^p+HR(P)\). Substitution proves (11) on the dense set of prime-to-\(p\) marked points, hence everywhere.

Since \(S^q=T-Q\ne \pm S\), the denominator \(x(S)-x(S^q)\) is a unit. Through the entire coefficient window of (10), \(x(P)^q,y(P)^q\) may therefore be replaced by the fixed coordinates \(x(T-Q),y(T-Q)\); their errors have order at least \(q\) in \(z\). The kernel used in (10) is thus
\[
             g_{T-Q}(P)-R(P)^p-HR(P)\pmod {z^{q-1}}.              \tag{13}
\]
The point and its cubic cover are fixed across this positive-density subfamily. The original \(G_{\rm src}\) still occurs with its complete old projection and the unramified Artin–Schreier term \(R\) varies with \(p\). Equations (9)–(13) establish a first-digit equality at that marked fiber. They give no uniform bound on the valuation of the full toric derivative.

Supplement source: `028e0ceb3f251fbea067a51d98feb2b4235bfb37`, blob `ef64a90ea11c6bb5767f1bb81919e228c6e8d0d8`. The initial supplement source `3b2cff92a30a1865ea3d0920a3f87915111f8324` remains its unchanged prefix. The root and literature agents read the complete added arguments (5)–(13), including the corrected constant-Laurent-coefficient statement, on 2026-12-08. The original result and all complete proof arguments are retained.
