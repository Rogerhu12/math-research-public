# R1417 — 原超奇异首数位的单Cartier像、真实标记与完整有限CM jet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-one-cartier-image-of-a-weight-three-gaussian-form-at-the-original-supersingular-point.md)。以下保留全部证明正文。

# One Cartier image of the original weight-three Gaussian form at the supersingular point

Let \(p\equiv5\bmod12\) be sufficiently large. Use either of the scalar-five pairs \((E_{225},E_{5625}), (E_{-200},E_{25})\), or the scalar-one pair \((E_{-648},E_{81})\), with the same actual two unary rows, CM marking, and Néron frames as in the [Gaussian weight-three divided form](../notes/2026-12-08-the-gaussian-weight-three-divided-form-for-the-original-supersingular-first-coefficient.md). The two rows include all their old local weights. Write \(a=f_C\) or \(f_R\), take the interpolated reference \(g_*\) of that paper, and let \(B=B_1(a,g_*)\). This is a holomorphic binary harmonic theta form of weight three. The interpolation changes only the reference slot. Put \(\chi=(c/p)\), for its original rational quadratic coefficient \(c=15\) or \(3\). Write \(K_a\) for the integral weight \(p+2\) divided form (5) there.

Here \(U(\sum h_j q^j)=\sum h_{pj}q^j\), \(\theta=q\,d/dq\), and \(V h(q)=h(q^p)\). We use characteristic \(p\) unless a lift is specified. Put
\[
             C=\tfrac1{12}\theta^{p-2}E_{p+1}.
\]
Our equality in the restricted Hodge line \(\omega^{p+2}\) at the **entire supersingular divisor** is
\[
       K_a|_{\rm ss}=\chi\,U(C\,U_{\rm ord}^{-1} B)|_{\rm ss}.       \tag{1}
\]
The right-hand side uses its holomorphic representative of weight \(p+2\). The inverse in (1) is taken only in the finite span of the indicated tame Gaussian translates of \(B\). Both sides use the same marking. In particular the same test applied to the rank-zero reference is nonzero at the marked supersingular point. For each of the three targets, nonzero at that point gives a finite usual \(p\)-primary Tate–Shafarevich group. The equivalence with \(J_C(p+1)/p\) being a unit, with the original fixed scalars excluded at finitely many primes, follows from (6) of the cited calculation.

## The cusp and the global reductions

One may work initially in a common rational Fourier parameter. Here is a choice on which \(U\) is the usual coefficient operator without any fractional-exponent or diamond convention. Choose an integer \(L\) prime to \(p\) clearing all frequency denominators in these finitely many old Schwartz rows. Replace each series by \(F(L^2\tau)\), and evaluate at the point \(\omega_0/L^2\) with \(\omega_0=(-1+\sqrt{-3})/2\). This is a tame isogeny chart. The restriction in (1) may equivalently be pulled back to it. The Néron frame changes by a tame unit in this pullback. In particular \(C\), \(E_{p+1}\), \(E_{p-1}\), and all Eisenstein series below are pulled back by this same dilation. The operations \(U,V\) commute with it; if writing \(\theta^{p-2}\) *after* the dilation one includes \(L^{-2(p-2)}\). Fourier exponents of all the integral-weight forms are now integers. On a sufficiently small principal tame level the multiplier of each of these forms is trivial. The integral exponents also give invariance under the standard translation \(T\). Since \(\Gamma(M)\) and \(T\) generate \(\Gamma_1(M)\) for this purpose (their images modulo \(M\) are the upper translations), the integral-weight forms descend to a common standard \(\Gamma_1(M)\), \(p\nmid M\). Increase \(M\) if necessary to make the level fine. No tame character decomposition, including division by an order of a diamond group, is used. In a diamond eigenspace the characteristic-zero \(T_p\) has the additional \(p^{k-1}\langle p\rangle V\) term. This term reduces to zero for every weight \(k\ge2\) below. On the stated component its residual \(T_p\) has expansion \(U\).

All reductions of \(K_a\) used here are reductions of regular forms on the compactified tame curve. Before division by \(p\) the bracket and the Eisenstein product are holomorphic including at all cusps. Their transforms at a tame cusp have integral coefficients by the finite Weil action on the prime-to-\(p\) level, with \(p\)-unit Fourier and Haar normalizations. Their integral numerator reduces to zero at the standard expansion by (5) of the preceding paper. On a smooth geometrically integral special-fiber component this gives zero on the whole component by the expansion principle. Consequently division by \(p\) introduces no pole at its generic point or at any cusp. Equivalently one can perform the test at a cusp on each full-level component. On passing to \(\Gamma_1(M)\) this assertion also follows by faithful pullback to fine full level, without dividing by a covering degree. We retain the original rank-zero parameter \(M_{\!*}\) of the interpolated test, with \(v_p(M_{\!*}-1)=1\); it is unrelated to the tame level \(M\).

For a nonzero residual form let its filtration be the least weight in its Hasse congruence class representing the given standard expansion. The Hasse invariant \(A\) has expansion 1 and simple zeros at the supersingular points, so lowering weight by \(p-1\) amounts to divisibility by \(A\). In a fixed weight the expansion is injective. We use the bound
\[
        w(Uh)\ \le\ p+(w(h)-1)/p .                                  \tag{2}
\]
For completeness, \(\theta\) gives a regular form of weight \(k+p+1\) on the same tame curve. For \(h\) in its least weight \(k\), the expansion of \(VUh\) equals that of \(A^{p+1}h-\theta^{p-1}h\) in weight \(k+p^2-1\). The substitution \(q\mapsto q^p\) multiplies filtration by \(p\): it is a \(p\)-th power after applying inverse external coefficient Frobenius at the cusp. That external operation preserves the reduced supersingular divisor, including its possible diamond permutation of the marked points. A form prime to \(A\) in the sense of having a nonzero value at some supersingular point thus remains prime to \(A\) after taking this power. This proves (2). Zero series cause no restriction. This argument applies in each full nebentype space as well as in the undecomposed space. For the prime-to-\(p\) theta and filtration results see [Katz, *A result on modular forms in characteristic p*, pp. 53–61](https://doi.org/10.1007/BFb0063944).

In particular \(U\) takes weight \(p+2\) to filtration at most 3. For input weight \(p^2+2\) the first upper bound is \(2p+1/p\). The next allowed weight above \(p+2\) in the same class is \(2p+1\), so the first image has filtration at most \(p+2\); the second has filtration at most 3. When represented in weight \(p+2\), all these filtration-at-most-3 terms are divisible by \(A\). The bound is uniform in the tame level.

## Removing the ordinary derivative

Write \(E^\circ=(E_{p-1}-1)/p\) at the standard cusp, and let \(\mathcal H_a(X)\) be the one-prime Gaussian ordinary series (7) of the first paper. It retains both Gaussian orientations as separate summands and all tame weights. After reduction,
\[
 K_a=d_0 B+\chi d_1\,\mathcal H'_a(0)-\chi E^\circ B,\qquad
 \mathcal H_a(0)=B,                                                   \tag{3}
\]
where \(d_0=(c^{(p-1)/2}-\chi)/p,\ d_1=((1+p)^{p-1}-1)/p\) are reduced modulo \(p\). These are equalities of expansions; the left side is a global holomorphic form.

Fix \(i\in\mathbf Z_p\), and choose a Gaussian prime \(\pi\) with \(\pi\bar\pi=p\) whose image in this embedding is a nonunit. On each oriented Gaussian summand with \(z=t+im\) or \(t-im\), extracting the coefficients indexed by \(p j\) from the ordinary series is exactly substitution \(z=\bar\pi w\). Indeed \(z\) is required to be a unit at the chosen prime. Since its norm is \(0\bmod p\) in these coefficients, it is divisible by the other Gaussian prime, and division gives a bijection onto the original \(p\)-unit frequencies. Rational denominators away from \(p\) introduce no extra restriction. Regard the full finite weight, extended by zero, as a locally constant compactly supported function of the two rational coordinates. At its finitely many exceptional tame places multiplication by \(\bar\pi\) is integral invertible. Some positive power of this multiplication fixes the function, since it fixes a finite quotient of a lattice containing its support. The same is true simultaneously for the other orientation with its reflected function. At all remaining places the unramified function is fixed. Choose a common exponent \(s\ge2\). The exact expansion identity before reduction is
\[
 U^s\mathcal H_a(X)=u(1+X)^b\mathcal H_a(X),\quad
       u=\bar\pi^{\,2s},\qquad b=s\log_p(\bar\pi)/\log_p(1+p).       \tag{4}
\]
In particular \(u\) is a unit and \(b\in\mathbf Z_p\). No division by \(s\) takes place even if \(p\mid s\). Define \(U_{\rm ord}^{-1}B=u^{-1}U^{s-1}B\) on its periodic span. The definition is independent of \(s\), gives a true weight-three form over the residue field, and retains the entire old test. In oriented coordinates it weights \(z^2\) by the old function at \(\bar\pi^{-1}z\) and by \(\bar\pi^{-2}\), with the \(p\)-unit condition at this same fixed Gaussian place. This is not ordinarily the old function at \(z\).

Von Staudt–Clausen gives \(E^\circ\equiv-2\sum_{j\ge1}\sum_{d\mid j,\,p\nmid d}d^{-1}q^j\). Thus \(U E^\circ=E^\circ\). Moreover
\[
        E^\circ=C+V E^\circ,\qquad C=\theta^{p-2}E_{p+1}/12.
\]
Indeed \(E_{p+1}\equiv E_2\bmod p\) by the Eisenstein congruence, and the \(p\)-depleted coefficient at \(j\) on either side is \(-2\sigma_1(j)/j\). This proves the equality at the original cusp and after the tame dilation. In particular \(C\) is a globally holomorphic form of weight \(p^2-1\).

Applying \(U^s-u\) to (3), (4) shows that the ordinary derivative contributes precisely \(\chi d_1 u b B\), a true weight-three term. On the other hand \(U((Vh)v)=h\,Uv\) for expansions, whence the exact finite telescoping identity
\[
 W:=(U^s-u)(E^\circ B)=
              \sum_{j=0}^{s-1} U^{s-j}(C\,U^jB).                    \tag{5}
\]
Every term on the right is the image of a genuine weight-\(p^2+2\) form. By (2) all have representatives of weight \(p+2\). Only \(j=s-1\) can have nonzero restriction in that weight to the supersingular divisor. Combining (3)–(5) in weight \(p+2\), \(U^sK_a\) and the raised form \(B\) both restrict to zero there, so \(W|_{\rm ss}=\chi u K_a|_{\rm ss}\). This proves (1). In particular the bare ordinary logarithm and \(E^\circ\) have disappeared without either of those expansions being evaluated at a supersingular point.

There is also a symmetric expression for the one remaining shell:
\[
       U(C H)=-\tfrac1{12} U(E_{p+1}\theta^{p-2}H),
             \qquad H=U_{\rm ord}^{-1}B .                            \tag{6}
\]
This is stated before any tame dilation; in the dilated coordinates the derivatives carry the indicated \(L^{-2(p-2)}\). Apply \(U\theta=0\) to a product and move \(p-2\) derivatives successively to the other factor. At a nonzero Fourier index \(j\), \(\theta^{p-2}\) keeps \(H_j/j\) if \(p\nmid j\) and zero otherwise. The resulting Gaussian sum therefore has *both* prime coordinates units, with the factor \(z^2/(c z\bar z)\) at that orientation. Its original reflected partner and every tame weight in (4) remain present. This gives an explicit coefficient extraction from a product and does not drop the crossed frequencies.

## The single local coefficient and its universal factor

We give the local formula as it applies on the fine tame curve. Write \(\Phi\) for arithmetic Frobenius on the external residue coefficients, \(\Phi(z)=z^p\), and write \(\langle p\rangle\) on *points* for multiplication of the tame \(\Gamma_1\) mark by \(p\). For the usual cusp \(({\rm Tate},\zeta_M)\), external Frobenius sends the cusp to \(({\rm Tate},\zeta_M^p)\). Consequently the action on a differential which raises its expansion coefficients to their \(p\)-th powers while keeping this fixed cusp is \(\langle p\rangle^*\Phi\). Indeed one evaluates its \(\Phi\)-conjugate at the \(\Phi\)-conjugate cusp. This specifies a convention without choosing an eigenspace for the diamond. In this convention the physical output point \(P\) in (1) reads an input jet at
\[
                       P'=\Phi^{-1}\langle p\rangle P .
\]
The same operation transports the frames. Passing unnecessarily to a diamond eigenspace can discard this change of marking.

Choose a local unit differential \(\eta\) at \(P'\), and write \(t=A(\eta)\), a parameter there by the simple-zero property. Put \({\rm KS}(\eta^2)=v(t)\,dt\) with \(v(0)\ne0\), using \({\rm KS}((du/u)^2)=dq/q\) on the Tate curve. On the normalization of the Igusa curve take \(x^{p-1}=t\) and the canonical differential \(a_{\rm Ig}=x\eta\). A form \(F\) of weight \(k\) is read as the differential \((F/a_{\rm Ig}^k){\rm KS}(a_{\rm Ig}^2)\). In the coordinate \(x\) this is
\[
                (p-1)x^{p-k}\,F(\eta)\,v(t)\,dx .
\]
At the ordinary cusp it has expansion \(F(q)dq/q\). Apply absolute Cartier, and then \(\langle p\rangle^*\Phi\) as just specified. This produces the expansion \(U F(q)dq/q\), including all its external coefficients. The two meromorphic Igusa differentials with these expansions agree by the expansion principle. Changing the representative of \(UF\) by a power of \(A\) has no effect on its normalized Igusa differential, since \(a_{\rm Ig}^{p-1}=A\).

For \(F=C H\) the input weight is \(p^2+2\). Cartier selects the exponents of \(x\) congruent to \(-1\bmod p\). In \(p-(p^2+2)+(p-1)j\) the first such exponent has \(j=p-1\) and is \(-p-1\); the subsequent ones are larger. Cartier takes that term to \(x^{-2}dx\) times the inverse-Frobenius of its coefficient. For an output represented in weight \(p+2\) this is exactly the term reading its value. More explicitly, on \(P'\) before the external conjugation and tame permutation, the value in the chosen frame is
\[
       \frac{\big([t^{p-1}]\,C(\eta)H(\eta)v(t)\big)^{1/p}}{v(0)} .
                                                                    \tag{7}
\]
The factor \(p-1=-1\) from the change of variable occurs once on either side and cancels. Formula (7), transported as stated and multiplied by \(\chi\), computes (1). The relevant marked point lies over \(j=0\); if a dilation was used, take its image in the original tame isogeny chart for the universal Eisenstein factors. The isogeny is étale on the deformation space.

Here the universal factor in (7) can be determined over the prime field, including its constant coefficient. We first use the undilated chart. Near \(j=0\), trivialize with \(E_6(\eta)=1\) after adjoining a sixth root of a unit, and put \(s_0=E_4(\eta)\). This is a local parameter on the fine curve. Define \(A_0(s_0)=A(s_0,1)\) by writing the level-one Hasse invariant in the standard generators \(E_4,E_6\). Put \(t=A_0(s_0)\). In particular \(A_0(0)=0\) and \(a_0=A_0'(0)\in\mathbf F_p^\times\). Let \(b_0=E_{p+1}(\eta)\). For a level-one homogeneous form \(F\) of weight \(k\), the Ramanujan identities for its two generators give
\[
 (\theta F)(\eta)=\frac{k}{12}(b_0-A_0s_0^2)F(\eta)
              +\frac{A_0(s_0^3-1)}3\,\frac{dF(\eta)}{ds_0}.
\]
Indeed the derivative of the homogeneous polynomial in its second generator, upon setting it to one, is \((kF-4s_0 F')/6\). Take \(F=A\) of weight \(p-1\): \(\theta A=0\), hence
\[
 b_0=A_0s_0^2+4(s_0^3-1)A_0',\qquad
 w(t)=\frac{s_0^3-1}{3}\,A_0'(s_0).
\]
On this chart \((\theta F)(\eta)=\mathcal T_k F(\eta)\), where
\[
       \mathcal T_k f=w(t)\big(t\,df/dt+k f\big),\qquad
       v(t)=1/w(t).
\]
The last equality follows either from the Igusa description of \(\theta\) as differentiation divided by \({\rm KS}(a_{\rm Ig}^2)\), using \(a_{\rm Ig}=t^{1/(p-1)}\eta\), or from the leading derivation in the preceding display in the parameter \(s_0\). Both formulas use the same Tate normalization of Kodaira–Spencer. In the dilated chart \(E_4(L^2\tau),E_6(L^2\tau)\), choose corresponding frames under the isogeny. The local series \(C\) is the pullback of the one below, and the source Kodaira–Spencer factor is \(v(t)/L^2\), since \(d(q^{L^2})/q^{L^2}=L^2dq/q\). This factor is a unit and is retained in (7).

The required truncated series now have the direct description
\[
 C(\eta)=\tfrac1{12}\mathcal T_{p-2}\cdots\mathcal T_1 b_0,\qquad
 C(\eta)(0)=\frac{-4a_0}{12}
       \left(\frac{-a_0}{3}\right)^{p-2}(p-2)!=1\quad\text{in }\mathbf F_p .
                                                                    \tag{8}
\]
Indeed the input weights in succession are \(p+1,2(p+1),\ldots,(p-2)(p+1)\), reducing to \(1,\ldots,p-2\). Evaluating \(\mathcal T_k\) at zero multiplies by \(k w(0)\), and \(b_0(0)=-4a_0\). The last equality follows from Fermat and Wilson. The recursion \(t\,d/dt\) does not lose a term of \(t\)-adic precision. Compositional inversion \(t=A_0(s_0)\) uses the unit \(a_0\); thus (8) determines the entire universal multiplier of the jet in (7) modulo \(t^p\). The formula is unchanged by the sixth-root ambiguity in the claimed constant, since \(6\mid p^2-1\). It leaves the full \(p-1\) jet of the **rotated** Gaussian row \(H\) to be paired with this explicit unit series.

This last distinction matters at this prime. The matrix of multiplication by a Gaussian integer of norm \(p\) does act as an integral endomorphism of the square of the elliptic curve, but the Gaussian field is split at \(p\) and cannot embed into the endomorphism algebra of a supersingular elliptic curve, whose local endomorphism algebra at \(p\) is division. In particular (4) does not identify its change of both Gaussian lattice coordinates with a scalar CM endomorphism of the individual marked elliptic curve. A proof that the coefficient (7) is nonzero at infinitely many original marks for at least one fixed target is still needed.


---

## 完整补篇：联合行列式的单U像与模p²的全部同源迹

本补篇原稿为 [联合两位证明](../notes/2026-12-08-one-gaussian-u-shell-and-one-complete-supersingular-isogeny-sphere-for-both-digits.md)，源提交3835944fd493c11bab1f988f313a6e7544f371fd、blob ed9fae25c5f93418634a8d405e9e09e1b55c9749；根审与两位独审全文通过。保留统一Gaussian逆旧波、全部同源微分标尺、diamond及模p²第二位，未把模p过滤结论冒作模p²结论。

# One Gaussian \(U\)-shell for the joint first residue and one complete supersingular isogeny sphere for both digits

This continues [the joint physical Gaussian bracket, (5)–(8)](../notes/2026-12-08-the-two-physical-hermite-columns-in-a-gaussian-harmonic-theta-form-and-its-integral-cubic-weight-difference.md). Use its actual two degree-360 old rows on \(E:y^2=x^3+1\), the same projected finite input, and a sufficiently large \(p\equiv5\bmod12\). Set \(e=p+1,\ A=E_{p-1},\ c=15,\ \alpha=c^{(p-1)/2}\). The study place is split in the Gaussian plane \(\mathbf Q(i)\) and supersingular on the marked elliptic curve \(E\). For \(0\le j\le3\), let \(H_j\) be the old Gaussian harmonic form of exponent \(N_j=6+j(p-1)\) and weight \(w_j=N_j+1\) in that construction. Define
\[
 F_t=\frac1{p^t}\sum_{j=0}^t(-1)^{t-j}\binom tj A^{t-j}\alpha^{-j}H_j
 \quad(0\le t\le3),\qquad w=w_3=3e+1.
                                                                    \tag{1}
\]
Each is integral and holomorphic of weight \(w_t\) on the prime-to-\(p\) fine level. The original divided form is \(\mathcal K=\alpha^3 F_3\). Its value at the specified CM point, in the Néron frame, is a unit times \(\Delta(e)/p^3\). In particular a value of \(F_3\) nonzero modulo \(p^2\) certifies the usual-primary finiteness conclusion for at least one of the two original curves at this \(p\).

We use the usual \(q\)-coefficient convention \(U(\sum a_nq^n)=\sum a_{pn}q^n,\ V(\sum a_nq^n)=\sum a_nq^{pn}\). One may first replace \(\tau\) by \(M^2\tau\) for a common prime-to-\(p\) multiple of the frequency denominators and take a \(\Gamma_1\) level supporting the resulting integral \(q\)-parameters. Every modular form in the construction is pulled back, including \(A\); the old CM evaluation is now at \(\omega/M^2\) with the transported differential and marking. The degeneration of degree prime to \(p\) preserves the true evaluation and commutes with the \(p\)-isogenies below. Equivalently use the \(q^{1/M'}\) expansions on the common tame full level with compatible cusp and its Hecke action. In the pullback convention the variable \(q\) in \(A,E_{p+1}\) below is replaced throughout by \(q^{M^2}\), and the operator \(\theta\) inside a pullback means the operator before that substitution. All levels and the unramified coefficient rings may depend on \(p\).

## The inverse Gaussian translate of the actual wave

Choose the embedding \(\mathbf Q(i)\hookrightarrow\mathbf Q_p\) used for the harmonic expansion. The Gaussian integers are principal. Let \(\varpi\in\mathbf Z[i]\) have norm \(p\) and map to a unit in this embedding, so that \(\bar\varpi\) has positive valuation. Combine the two complete orientations into one finite tame wave \(\phi(z)\) by the identity
\[
 \frac12\sum_{v,t} b_A(v)b_*(t)\big((t+iv)^N+(t-iv)^N\big)q^{c(t^2+v^2)}
       =\sum_{z\in\mathbf Q(i)}\phi^{(p)}(z)
                     {\bf1}_{\mathcal O_{L,p}}(z)\,z^Nq^{cN_{L/\mathbf Q}(z)},
          \qquad L=\mathbf Q(i).
                                                                    \tag{2}
\]
The tame factor is the half-sum of the wave in \(t,v\) and its conjugated argument in the Gaussian plane. Both coefficients, their phases and their supports are carried along; this change of variable does not conjugate their external algebraic scalars. A possible common unramified Weil unit at \(p\) is absorbed in the tame scalars of the full sum. Thus \(H_j\) has \emph{also} the scalar \(c^{N_j/2}\) times the right side of (2). In particular it is \(c^3\alpha^j\) times that sum.

Define one inverse tame wave, the same for all four exponents,
\[
             \psi^{(p)}(z)=\varpi^{-N_3}\phi^{(p)}(\varpi^{-1}z).
\]
Here the argument is changed only away from \(p\); at \(p\) the factor remains the entire integral spherical lattice. This is again an integral tame binary Schwartz function. Enlarge the common tame level if needed. Denote by \(H'_j\) the harmonic form defined by (2) with \(\psi\), retaining the factor \(c^{N_j/2}\). Define \(F'_t\) by (1) using \(H'_j\). Each \(F'_t\) is integral by the same coefficient proof: at units the difference \(z^{p-1}-A(q)\) contains a factor \(p\), and at a nonunit the factor \(z^6\) contains \(p^6\). Its weight is still \(w_t\). Only \(H'_3\) is being inverted under \(U\) with its own weight normalization. If one instead normalizes each \(H'_j\) by \(\varpi^{-N_j}\), it must be multiplied by \(\varpi^{-(3-j)(p-1)}\) to recover the wave here.

At the top weight we have
\[
                           U H'_3\equiv H_3\pmod {p^{N_3}}.           \tag{3}
\]
In a term whose norm is divisible by \(p\) but whose evaluation \(z\) is a unit, write \(z=\varpi z'\). This is a bijection onto the unit-oriented lattice summands at norm divided by \(p\), and \(\varpi^{N_3}\) cancels the scalar in \(\psi\). The nonunit terms on either side are divisible by \(p^{N_3}\) even when both Gaussian primes divide the original norm. The tame wave, being a rational lattice test invertible at \(p\), has not imposed an extra restriction. The standard tame Hecke operator of weight \(w\) has the additional \(p^{w-1}V\langle p\rangle H'_3\) term on \(q\)-expansions, which is integral times \(p^{N_3}\). Thus (3) holds with \(T_{p,w}\), as a congruence of integral modular forms of the same weight by the expansion principle. This identifies the diamond and its size before CM evaluation. It does not claim an isomorphism of ordinary directions between the original Eisenstein and the auxiliary Gaussian CM fields.

## The second digit in characteristic zero

Let \(x\) denote the marked characteristic-zero CM lift with its chosen integral invariant differential \(\nu\). For every order-\(p\) cyclic subgroup \(D\subset E_x[p]\) let \(\varphi_D:E_x\to E_D=E_x/D\), transport the entire old marking, and choose an integral generating differential \(\nu_D\) on the good quotient. Write \(\varphi_D^*\nu_D=\lambda_D\nu\). Fine-level pullbacks use their corresponding prime-to-\(p\) isogenous curve as above. Then
\[
\boxed{\quad
 F_3(x,\nu)\ \equiv\
 \frac{1}{p^4}\sum_{|D|=p}\lambda_D^{\,3e+1}
 \left(A(E_D,\nu_D)^3 H'_0(E_D,\nu_D)
           +3p\, A(E_D,\nu_D)^2 F'_1(E_D,\nu_D)\right)
                       \pmod{p^2}. \quad}                            \tag{4}
\]
The two displayed sums are separately invariant under the choice of each \(\nu_D\). The complete sum lies in the local unramified ring. In particular divisions in (4) are after the full trace; individual first summands need not be integral.

Here are the valuation and normalization details. The integral CM formal group at \(x\) is unramified of height two with \([p](t)\) reducing to order \(p^2\). Its \(p^2-1\) nonzero \(p\)-torsion parameters all have valuation \(1/(p^2-1)\): the linear coefficient is \(p\), every other coefficient below degree \(p^2\) is in \(p\mathcal O\), and the degree-\(p^2\) coefficient is a unit. Quotients by prime-to-\(p\) maps preserve this assertion in an integral parameter. Over the splitting field the \(p\)-quotient map has special fiber purely inseparable of degree \(p\). Its Weierstrass polynomial on the formal disc has precisely the roots belonging to \(D\); its analytic prefactor is a unit at zero. Differentiating at zero gives
\[
                          v_p\lambda_D=\frac{p-1}{p^2-1}=\frac1e .
\]
The geometric formula for \(T_{p,w}\) on the specified marked component is \(p^{-1}\sum_D\lambda_D^w H'_3(E_D,\nu_D)\). Indeed the differential whose pullback is \(\nu\) equals \(\lambda_D^{-1}\nu_D\); scaling the differential contributes \(\lambda_D^w\). The point \(x\) and coefficients are over an unramified local extension after all tame markings and the indicated roots of p-units have been chosen. As \(A(x)=0\) exactly, \(\alpha^3 F_3(x)=H_3(x)/p^3\). Formula (3) has much higher precision than \(p^5\). Binomial inversion of (1) gives the exact identity
\[
           \alpha^{-3} H'_3=\sum_{a=0}^3 \binom3a p^a A^{3-a}F'_a.
\]
After substituting in the geometric \(T_p\) formula and dividing by \(p^3\), the terms for a given \(a\) have valuation at least \(a-1+1/e\), by integrality of *each* input form on each good quotient. The whole trace for that \(a\) belongs to the unramified coefficient field. For \(a=2,3\), its valuation is therefore at least \(2,3\) respectively, proving (4). The \(a=1\) contribution is in \(p\mathcal O\) after summation and can affect the second digit. The \(a=0\) sum has integral valuation at least zero after summation. Keeping just the original sphere in characteristic zero and these two lower inputs pays the second digit without any assertion about lifting a mod-\(p\) filtration bound to mod \(p^2\).

## The first digit on a single characteristic-\(p\) shell

There is also a separate mod-\(p\) formula requiring only the low Gaussian weight-seven row. We give the filtration argument to specify which of the apparent shells survive. All identities in this section are in the residue field. Set
\[
 E^\circ=(A(q)-1)/p\bmod p,\qquad
 C=E^\circ-VE^\circ=\theta^{p-2}E_{p+1}/12,\qquad
 \theta=q\,d/dq.
\]
The equality for \(C\) is a Fourier identity. The normalized Eisenstein expansions and the usual Bernoulli congruence give
\(E^\circ=-2\sum_{n\ge1}\sum_{d\mid n,\ p\nmid d} d^{-1}q^n\bmod p\), so \(U E^\circ=E^\circ\). Also \(E_{p+1}\equiv E_2\bmod p\) on \(q\)-expansions, and \(n^{-1}\sigma_1(n)=\sum_{d\mid n}1/d\) for \(p\nmid n\), while \(\theta^{p-2}\) removes all the other \(n\). Thus \(C\) is a genuine modular form of natural weight \(p^2-1\) over the residue field, even though \(E^\circ\) alone was specified as a divided Fourier series.

At unit orientations put \(d(z)=(z^{p-1}-1)/p\bmod p\) and let \(D_j\) be the Fourier sum with the weight \(c^3\phi(z)z^6 d(z)^j\). Then
\[
              F_t(q)=\sum_{j=0}^t\binom tj(-E^\circ)^{t-j}D_j,
                \qquad D_0=F_0=H_0 .
\]
The omitted nonunits vanish after every one of the at most three divisions. The Gaussian prime \(\varpi\) acts invertibly on the finitely many tame frequency cosets, including their fixed denominators. Choose \(s\ge2\) divisible by their period and by \(p(p-1)\), enlarged for the common wave as necessary. Then \(\phi^{(p)}(\varpi^s z)=\phi^{(p)}(z)\), \(\varpi^{s(p-1)}\equiv1\bmod p^2\) and \(U^sD_j=uD_j\) with the same \(u=\varpi^{6s}\ne0\bmod p\). Indeed the unit orientation bijection in (3) applies to every power and \(d(\varpi^s z)=d(z)\). This also defines \(U_{\rm ord}^{-1}H_0=u^{-1}U^{s-1}H_0\) independently of such an \(s\) on this finite orbit. More explicitly it is \(\varpi^{-6}\) times the weight-seven sum with tame argument \(\varpi^{-1}z\) and unit orientation, with coefficient \(c^3\). Thus the low row needed here includes the inverse on its *actual* marked wave.

Write \(C_s=E^\circ-V^sE^\circ=\sum_{j=0}^{s-1}V^jC\). By \(U^s((V^s b)a)=b U^s(a)\) coefficientwise and the binomial identity,
\[
              uF_3=\sum_{a=0}^3\binom3a U^s(C_s^a F_{3-a}).          \tag{5}
\]
We evaluate this identity in weight \(w=3p+4\) at \(x\) modulo \(p\). For a form of filtration \(k\), that is, represented in weight \(k\) with the chosen tame character, \(U\) has a representative of weight at most \(p+(k-1)/p\), congruent to \(k\bmod(p-1)\). One proof uses \(VUf=f-\theta^{p-1}f\) on Fourier expansions, aligning the first term by \(A^{p+1}\) in weight \(k+p^2-1\) and undoing the coefficient Frobenius and the standard cusp diamond in the geometric convention. The filtration of \(Vg\) is \(p\) times the minimal filtration of \(g\), because the Hasse zeros on the smooth tame curve are simple, and a \(p\)-th power section at a point multiplies all orders by \(p\). Multiplication by \(A\) restores the specified larger weight without changing the Fourier expansion. A lower-weight representative congruent in weight to \(w\) consequently evaluates to zero *in weight \(w\)* at the supersingular point. These familiar filtration facts are also valid after the stated prime-to-\(p\) degeneracy.

Expand each term of (5) using \(C_s=\sum V^j C\) and move the \(V\)-shifts past \(U\) in increasing order of their indices. At each time \(j\) one multiplies the current Fourier series by \(C^l\) if exactly \(l\) of the chosen indices equal \(j\), then applies one \(U\). Starting from \(F_{3-a}\), suppose the weight before such a step is at most \(7+b(p-1)\), where \(b\) counts the initial \(3-a\) plus the previously used copies of \(C\). One has \(b+l\le3\), and the bound just proved gives after the step
\[
        w_{\min}\ \le\ (l+1)p+b+(6-b-l)/p .
\]
The residue class of the weight is always \(7\bmod(p-1)\). For \(0\le l\le3,\ b+l\le3\), the bound is strictly less than \(7+(l+1)(p-1)\), so the new weight is at most \(7+l(p-1)\). This proves the induction and also deals with every empty time step. A term contributes at \(x\) in weight \(7+3(p-1)\) only if exactly three copies occur at the last time \(s-1\). This requires \(a=3\), and there is one such term. We have proved
\[
       F_3(x)\bmod p=
       \left.U\!\left(C^3\,U_{\rm ord}^{-1}H_0\right)\right|_{w}(x).
                                                                    \tag{6}
\]
The input before this \(U\) has a representative of weight \(3(p^2-1)+7=3p^2+4\); the notation on the right means its representative restored to the displayed target weight. Equations (4) and (6) are different statements: (6) computes the first digit; (4) retains the possible second-digit contribution from \(F'_1\) and the complete characteristic-zero traces. The actual low marked Gaussian row need not be unchanged by the inverse operator. In particular the CM vanishing of an unshifted low row cannot be substituted for the right side. Neither formula yet proves that this marked two-digit value is nonzero for infinitely many study primes.


---

# 完整补证：原等ogeny球的两个各向同性导数、三个整系数及两高系数自动相消

完整源稿提交 d7ba70cd84b2e405fecaa0c3b65c58d7d31f1383，blob 185797defe05ef0fe035d00ed962ea4959b2f68b。原正文与末补全文均经主代理及另外两位代理独立核对。末补确定两位迹中的高 Hermite 项自动相消，只剩原行列式的首系数；不把任何单独高项当作新的非零输入。

# The two physical isotropic derivatives and three integral coefficients on the first isogeny sphere

Let \(p\equiv5\bmod12\) be sufficiently large, \(e=p+1,\ d=e/3\). Use the original two scalar-five degree-360 rows \(s_A,s_B\) on \(E:y^2=x^3+1\) and the fine marking, inverse Gaussian wave and characteristic-zero congruence of [the two-digit isogeny formula](../notes/2026-12-08-one-gaussian-u-shell-and-one-complete-supersingular-isogeny-sphere-for-both-digits.md). We express that congruence with both derivatives on the original marked formal elliptic curve. The three integral coefficients at the end suffice for the *two* physical digits. Their first one comes from the original determinant itself.

Write \(K=\mathbf Q(\sqrt{-3})\), \(\tau_0=\omega=(-1+\sqrt{-3})/2,\ y_0=\Im\omega\). We take the common period conventions \(k_0=2\pi i/\Omega,\ S^2=2c y_0,\ c=15,\ u=2y_0\lambda^2,\ s_i(z)=l_i F_i(\lambda z)\) of [the joint bracket](../notes/2026-12-08-the-two-physical-hermite-columns-in-a-gaussian-harmonic-theta-form-and-its-integral-cubic-weight-difference.md). The variable \(z\) is the Néron Lie parameter. Write \(N_j=6+j(p-1),\ w_j=N_j+1,\ \alpha=c^{(p-1)/2},\ A=E_{p-1}\). The integral forms \(F_3,H'_j\) below are the ones in (1)–(4) of the two-digit formula. The common inverse tame wave has scalar \(\varpi^{-N_3}\), where \(N\varpi=p\) in \(\mathbf Z[i]\) and the chosen image of \(\varpi\) in \(\mathbf Z_p\) is a unit. The complex and \(p\)-adic embeddings of \(i\) are kept in this order throughout. The letters \(F_i\) in \(s_i=l_i F_i(\lambda z)\) denote the original unary oscillator function, distinct from the divided modular form \(F_3\).

Use the integral projection coefficients \(w_\xi\) for the second old row from the three-cluster construction in the joint bracket. Its normalized half-integral slash at the rational stabilizer \(j(\gamma_\xi,\omega)=\xi\) has Jacobi germ \(l_B^{-1}s_B(\xi^{-1}z)\): the chain of covariant derivatives proves this at every even degree, and parity kills every odd degree. At this stage different rational stabilizers may require different larger old levels. Take a common prime-to-\(p\) lattice cover for them and use their specified phases. Put
\[
 G(z)=\sum_\xi w_\xi s_A(iz)s_B(\xi^{-1}z),\qquad
 L_j=\varpi^{N_j-N_3}\frac{k_0^{w_j}}{l_A l_B u^{N_j/2}},
 \qquad \kappa=\frac{4\pi i c}{S\lambda\Omega}.                    \tag{1}
\]
Each \(L_j\) is a study-prime unit in the algebraic coefficient field since \(k_0/(l_A l_B)\) and \(k_0^2/u\) are such units. The factor \(\kappa\) specifies the physical torsion marking. It is a fixed element of \(K^\times\): the periods of the common oscillator in its \(X\)-variable lie in \(2\pi S\mathbf Q+(2\pi i/S)\mathbf Q\), so \(\lambda\Omega/(2\pi S)\in K^\times\), and \(ic/S^2=i/(2y_0)\in K^\times\). Enlarging a common rational period lattice changes at most the rational choice of lattice in this description. On \(p\)-division the rational denominators are inverted. We exclude their prime divisors.

## The two cyclic-trace factors with the physical marking

For a subgroup \(D\) of order \(p\) put \(E_D=E/D\), \(\varphi_D^*\nu_D=\lambda_D\nu\) for integral generating differentials, and set
\[
 a_D=\lambda_D^{p-1}A(E_D,\nu_D),\qquad
 B_{D,j}=\lambda_D^{w_j}H'_j(E_D,\nu_D).
\]
The physical trace identity for either \(j=0,1\) is
\[
 B_{D,j}=L_j\sum_{P\in[\kappa]D}(\partial_z^{\,N_j}G)(P).
                                                                    \tag{2}
\]
The right side means differentiation of the integral formal germ in (1) by the invariant derivation and evaluation in an integral parameter. In particular a Lie logarithm is never substituted for a division point. We give the normalizations and the convergence proof.

First use the upper quotient associated with \((\omega+b)/p\) in the basis \((\omega,1)\). Choose the integral lift \(b\bmod p\) divisible by the auxiliary tame levels and the squares of the frequency denominators. Its differential on the standard complex uniformization pulls back unchanged. In the characteristic-zero series of \(H'_j((\omega+b)/p)\) change the Gaussian variable to \(\varpi(t+iv)\). The wave away from \(p\) becomes the actual old \(\phi^{(p)}\), with scalar \(\varpi^{N_j-N_3}\). The local lattice is now \(\varpi^{-1}\mathcal O_{\mathbf Q(i),p}\). In the two split coordinates \(z_+=t+iv,\ z_-=t-iv\) it has coset representatives \((0,2h)\), with \(h\in p^{-1}\mathbf Z_p/\mathbf Z_p\). In the \((v,t)\) coordinates these are \((ih,h)\). Their quadratic norm is exactly zero in \(\mathbf Q_p\). Thus in the upper unipotent the only local phase is the linear character attached to pairing the coset and the integral variable. No residual half-quadratic phase is discarded. For a rational realization choose the two shifts congruent to \((ih,h)\) modulo \(p\mathbf Z_p^2\) and divisible at all finite old places to the prescribed precision; changing a lift by \(p\) in a character at denominator \(p\) preserves the Weyl lift, including its central phase. Integral coset representatives can then be changed freely with the Weyl covariance. The old rational frequency factors are just those of the two original unary transforms. In (2) of the preceding paper the reflected first wave can be replaced, even after translation, by the even part of the physical unary wave. The original wave has even parity, preserved under the metaplectic slash. Equivalently retain the two reflected terms and use \(s_A(-z)=s_A(z)\) on their translated germs with direction and point reflected together.

Here is a direct archimedean check which also determines the subgroup, independent of conventions for identifying the residue tangent line. A unary frequency shift by \(h\) introduces the constant and linear terms from \(c(\omega+b)(m+h)^2\) and \(S(m+h)X\) in the Jacobi series, whose real Gaussian prefactor is \(e^{-X^2/(8\pi)}\). Relative to the original Jacobi function at \(X+X_h\), \(X_h=4\pi i c(\omega+b)h/S\), the remaining linear and constant exponents are
\[
 X\big(X_h/(4\pi)+Sh\big)=-\bar X_h X/(4\pi),\qquad
 2\pi i c(\omega+b)h^2+X_h^2/(8\pi)=-|X_h|^2/(8\pi).
\]
These identities use \(S^2=2c y_0\). They give exactly the reduced Weyl translate with its half-phase. The old integral shift by \(b\) is trivial by the tame choice above. Hence the physical subgroup is \([\kappa]D\), with first coordinate \(iP\) and second \(P\) on \(p\)-division using the selected root \(i\in\mathbf Z_p\). When a rational stabilizer is present, the Jacobi variable is transformed in that coordinate by \(\xi^{-1}\), with the same reduced translation on the common cover. The norm of \(\xi\) is one, so its conjugate Gaussian multiplier transforms with the inverse unitary change; there is no new linear exponent. Taking representatives divisible by the denominators of \(\xi\) on the tame cover realizes this statement on the canonical \(p^2\)-labels too.

The remaining quotient is the one with complex parameter \(p\omega\). Its analytic summand is \(p^{w_j}\langle p\rangle H'_j(p\omega)\). In the binary theta realization the diamond at a good \(p\) sends the tame wave \(\psi^{(p)}(z)\) to \(\chi_{-4}(p)\psi^{(p)}(pz)\). Indeed take a rational modular representative with lower-right entry \(p\) modulo the common level and off-diagonal entries zero modulo that level. Its inverse at the old places acts by \({\rm diag}(p,p^{-1})\) on the wave, hence by the binary Weil scaling of the argument by \(p\), with the discriminant character of \(c(t^2+v^2)\). At places dividing the level the absolute values of this unit are one. The product of the local quadratic signs is the discriminant character \(\chi_{-4}(p)=1\). The spherical prime-to-level components are fixed. This is also the usual diamond convention of the \(p^{w_j-1}V\langle p\rangle\) term before multiplying the Hecke trace by \(p\). Substituting \(z=\bar\varpi y\) for the old frequency \(y\) in this summand leaves the scalar \(p\varpi^{N_j-N_3}\) and the entire original wave with local condition \(t+iv=0\bmod p\). The unnormalized sum of \(p\) pure modulations on the line \((ih,h)\) is precisely \(p\) times that indicator. A shift by pure modulation \(e^{4\pi i c h m}\) gives \(X_h=4\pi i c h/S\) and the same reduced Weyl normalization by direct substitution. This gives \([\kappa]D\) also at the last branch. These calculations can be done at the common full tame level with fractional \(q\)-exponents. Pulling back to clear denominators by a prime-to-\(p\) dilation transports both the level frame and the \(p\)-isogenies and gives the same result.

On each translated pair take the derivative in the complex direction \((i,1)\). Its two Gaussian prefactors cancel since \(i^2+1=0\). The remaining \(N_j\)-th derivative yields \((S\lambda)^{N_j}(t+iv)^{N_j}\) on each shifted frequency. Restoring \(c^{N_j/2}\), the two original \(l_i\) and the Néron modular weight gives exactly \(L_j\) in (1). This proves (2) with the reduced translated sections and their true derivatives. We next identify them with the integral formal function in (1).

## Translation on the original connected division labels

Let \(B=S_Z^{360}\) be the common normalized rigidifier at the fixed 2-torsion of the original curve, \(B(0)=1\), and write the original sections as \(B f_A,B f_B\). Their elliptic quotients are integral on the origin disc at every sufficiently large prime. For any fixed \(\xi\), choose algebraic integers \(a_\nu,b_\nu\in\mathcal O_K\) tending at \(p\) to \(i,\xi^{-1}\) respectively, congruent to one on the old rigidifying modulus. The normalized elliptic germs
\[
 R_\nu(z)=s_A(a_\nu z)s_B(b_\nu z)B(z)^{-n_\nu},\qquad
                n_\nu=N a_\nu+N b_\nu,
\]
are integral in an integral parameter at zero. Indeed each \(B(az)/B(z)^{Na}\) is the normalized multiplication function, with integral origin value and horizontal divisor avoiding the good origin, as proved in [the complementary Hermite calculation](../notes/2026-12-08-principal-changes-of-the-tangent-frame-and-all-complementary-hermite-coefficients-in-a-self-product.md). The two elliptic quotients after multiplication are integral there as well. Since \(N_{K_p/\mathbf Q_p}(i)=-1\), \(n_\nu\to0\). The coefficients of \(R_\nu\) tend in any fixed degree to those of \(s_A(iz)s_B(\xi^{-1}z)\). This proves integrality of (1), as \(w_\xi\) also are integral. Formal invariant derivatives of every fixed order preserve this integrality.

For clarity this passage to the limit respects *the whole jet* at \(P\). For complex \(a,b\in\mathcal O_K\) and a full Weyl lift \(P\), the reduced translation of \(s_A(a z)s_B(b z)\) equals the product of the two reduced translations at \(aP,bP\), evaluated in Lie directions \(a,b\), using on the left the polarization \(360(Na+Nb)\). This follows by multiplying the two explicit reduced exponents above and using \(\overline{aP}\,a=Na\,\bar P\). It holds with the actual unreduced representatives, hence with the corresponding reduced Weyl lifts. For sufficiently large \(\nu\) these numerator labels have exactly the required classes modulo \(p^2\), including the prime-to-\(p\) labeling on a common cover of the \(\xi\)'s. Divide on the translated side by the \(n_\nu\)-th power of the reduced translate of \(B\). The result is \(R_\nu(P+z)\). Since \(P\) is in the origin disc, the coefficients through any fixed order of this last germ converge to the translated coefficients of \(G_\xi(P+z)\). For example in the integral addition-law parameter this follows by first truncating the integral \(R_\nu\), uniformly on a closed subdisc of radius strictly between \(|t(P)|\) and one. Any finite change of parameter back to the Néron Lie derivative is continuous.

The reduced translate of \(B\) has principal-unit constant at this marked label by the same normalization used for the opposite products. Its remaining finite jets, divided by that constant, are over the local algebraic coefficient field: the first translated logarithmic derivative of the sigma factor is the algebraic reduced zeta value at its nonzero torsion translate, and successive derivatives are the rational Weierstrass derivatives there. The reduced torsion zeta value itself follows from the distribution identity for \(D\log\theta_h\) with an integer \(h\equiv1\) modulo the order of that marked torsion point, \(h\ne0,1\), namely division by \(h^2-h\) in characteristic zero. The rigidifier has no zero at this odd primary label. Consequently the discarded power has constant tending to one and every fixed positive jet tending to zero: take the finite binomial expansion of its nonconstant part with exponent \(n_\nu\to0\). On the other side the reduced translated numerator labels are fixed, so passage to the limit in their finite Lie directions gives the desired derivatives in directions \(i,\xi^{-1}\). This proves (2) with actual formal evaluations, including every term of the translated connection. At \(P=O\) it reduces to ordinary differentiation. In fact this term is zero for both \(j\), since the projected second section has zero jets below \(e\), the first has order six, and \(N_1=e+4<e+6\).

## Three integral coefficients and the common leading column

Let \(F\) be a finite unramified base for the integral old values, the selected \(p\)-adic unit constants and the CM reduction, enlarged unramified as necessary. On the original formal curve choose the integral angular uniformizer
\[
 w(t)=\frac1{p^2-1}\sum_{v\in\mu_{p^2-1}}v^{-1}[v](t).
\]
It satisfies \(w([v]P)=v w(P)\) and \(z=w+O(w^{p^2})\) coefficientwise in characteristic zero. For a nonzero generator \(P\) of \([\kappa]D\) put \(x_D=w(P)^{p-1},\ X_D=x_D^3\). All the \(p-1\) nonzero points in a line differ by unique \(\mu_{p-1}\) multipliers, so \(x_D\) is independent of the generator. Every nonzero division point has valuation \(v_pw(P)=1/(p^2-1)\). Its \(p^2-1\) rotations exhaust the nonzero division, and inertia acts transitively by the CM height-two division field (equivalently the first division Weierstrass polynomial is Eisenstein). Thus
\[
     x_D^e=q_0\in F,\qquad v_p(q_0)=1,\qquad
     \mathcal O_{F(D)}=\mathcal O_F[x_D].
\]
Indeed all \(x_D\) are the \(e\) distinct roots of the Eisenstein equation \(x^e-q_0=0\); the value \(a_D\) below is defined over the very same field, as it was obtained by pulling a modular section back to the specified original marking and differential. The factor \([\kappa]\) commutes with the CM inertia.

We need only a lower bound at the quotient. In an integral generating differential over the field of the subgroup, \(A(E_D,\nu_D)\) reduces to zero, since that quotient still has supersingular reduction. A generating differential over the valuation ring exists by taking the finite flat closure of \(D\) and its good quotient. Its nonzero maximal-ideal elements have valuation at least \(1/e\). Together with \(v_p\lambda_D=1/e\) this gives \(v_p(a_D)\ge(e-1)/e\), including the possibility \(a_D=0\). Therefore \(x_D a_D/p\) is integral. Its conjugates are obtained by moving \(D\), so there is a unique polynomial in \(x_D\) of degree less than \(e\) with coefficients in \(\mathcal O_F\) representing it on the entire sphere. For a rational CM unit \(v\in\mu_6\), \(a_{vD}=v^{-(p-1)}a_D\) by pullback of the level-one weight \(p-1\) form; this also follows by homothety of the quotient lattices. Old data in \(H'_j\) do not enter this weight. Now \(x_{vD}=v^{p-1}x_D\), and these factors fill \(\mu_3\). Uniqueness in the monogenic basis gives a polynomial \(E_*(X)\in\mathcal O_F[X]\) of degree \(<d\) such that
\[
                           a_D=p\,x_D^{-1}E_*(X_D).                 \tag{3}
\]
This polynomial belongs only to the weight \(p-1\) Eisenstein input on the marked isogeny sphere.

Let \(\mathcal D\) denote the invariant derivative in the \(w\) chart. The reductions of \(\mathcal D^p\) on the rational curve and on its completed local ring both vanish. On the rational curve this is supersingularity and the usual identity \(\mathcal D^p={\rm Ha}\,\mathcal D\); on the completed local ring \(\mathcal D^p\) is a continuous derivation in characteristic \(p\) and kills an integral rational uniformizer and the coefficient field. Thus \(\mathcal D^{p+5}G/p\) belongs to \(\mathcal O_F[[w]]\). Define \(T_0,T_1\in\mathcal O_F[[X]]\) by
\[
 \begin{split}
 x^3T_0(x^3)&=\sum_{m\ge0}[w^{m(p-1)}]\mathcal D^6G\,x^m,\\
 x^2T_1(x^3)&=\sum_{m\ge0}[w^{m(p-1)}]\big(\mathcal D^{p+5}G/p\big)\,x^m.
 \end{split}                                                        \tag{4}
\]
Indeed the original \(G\) is \(\mu_6\)-invariant. For the first row this requires \(m\equiv0\bmod3\), and its constant term vanishes. The second requires \(m\equiv2\bmod3\), since \(p-1\equiv4\bmod6,\ p+5\equiv4\bmod6\). Averaging over the \(p-1\) nonzero points of each physical line in (2) takes exactly the coefficients in (4). The origin term was already seen to vanish. Consequently on the original sphere the two factors \(B_{D,0},B_{D,1}\) equal, respectively,
\[
 (p-1)L_0 x_D^3 T_0(X_D),\qquad
 (p-1)L_1\,p\,x_D^2 T_1(X_D).
\]

Expanding \(pF'_1=\alpha^{-1}H'_1-AH'_0\) in the characteristic-zero two-digit formula gives \(p^4F_3(\omega)\equiv\sum_D(3\alpha^{-1}a_D^2 B_{D,1}-2a_D^3 B_{D,0})\bmod p^6\) in the Néron frame. Insert (3)–(4) and put
\[
   P_*(X)=3\alpha^{-1}L_1 E_*(X)^2T_1(X)-2L_0 E_*(X)^3T_0(X).
\]
Since \(X_D\) runs with multiplicity three through the \(d\) roots of \(X^d=q_0\), one obtains
\[
 \boxed{\qquad p F_3(\omega)\equiv
       e(p-1)\sum_{j=0}^2 q_0^j[X^{jd}]P_*(X)\pmod {p^3}.\qquad}    \tag{5}
\]
All coefficients are integral before this last extraction. Each term with \(j\ge3\) is thereby divisible by \(p^3\); the reference has not been removed by evaluating a quotient at an individual branch. The same criterion as in the two-digit formula is that the sum in (5) have valuation strictly below three, which would suffice for the whole usual primary conclusion on one of the two original curves at this \(p\).

There is an exact check on the order-zero term. Put \(g=[z^{3e}]G=-\Delta(e)/(e!(2e)!)\). Only second-slot degrees \(e,2e\) can contribute by the actual integral old projection, the missing top degree multiplying \(s_A(0)=0\); the factors \(i^e=-1\) and \(i^{2e}=1\) fix the displayed sign. Since \(3e<p^2\), one has \(g=[w^{3e}]G\in\mathcal O_F\). The first two surviving Lie orders in (4) are \(3(p-1)+6=3e\) and \(2(p-1)+p+5=3e\). Thus, with falling factorials,
\[
       T_0(0)=(3e)_{\underline 6}\,g,\qquad
       T_1(0)=(3e)_{\underline{p+5}}\,g/p.                           \tag{6}
\]
Both multipliers have valuation one: the first range contains \(3p\) and the second contains \(2p,3p\) before its single division. In particular the order-zero term uses the same physical higher determinant. Controlling it alone yields no upper bound. The \(d\) and \(2d\) coefficients in (5) retain their integral corrections from the full isogeny weight and the two translated Hermite rows; their noncancellation at infinitude of study primes remains open.

## Supplement. The Eisenstein contribution on the original curve and the cancellation of the two higher isogeny coefficients

Keep the curve, finite markings and the progression \(p\equiv5\bmod12\) of [the two actual isotropic derivatives on the isogeny sphere, (1)–(6)](../notes/2026-12-08-the-two-original-isotropic-derivatives-and-three-integral-coefficients-on-the-first-isogeny-sphere.md). Assume \(p\) is sufficiently large, in particular \(p>11\). Put \(k=p-1,\ e=p+1,\ M=p^2-1,\ d=e/3\). We give the Eisenstein multiplier in that construction by a Laurent series on the *original* \(E_1\); we also determine which coefficients of the original section actually survive both digits of the trace. The apparent new coefficients at large degree cancel. This calculation explains why nonvanishing of just one such term does not settle the original determinant.

### The universal weight from a single pole

In the fixed Néron uniformization \(\Lambda=\Omega\mathcal O_K\) the quotient subgroup changes the lattice to its superlattice with cosets \(Q+\Lambda,\ Q\in D\). For an even \(k>2\) the weight-\(k\) normalized Eisenstein form in that differential is \(-k!/B_k\) times the absolutely convergent sum of the inverse \(k\)-th powers of the nonzero lattice elements. Indeed the usual normalization divides by \(2\zeta(k)\), and the Néron modular frame contributes \((2\pi i)^k\). The sign follows from \((2\pi i)^k/(2\zeta(k))=-k!/B_k\). For \(Q\ne O\), differentiating the Weierstrass series for \(x=\wp\) gives that coset sum as \(\mathcal D^{k-2}x(Q)/(k-1)!\). The \(O\)-coset contributes zero since \(\Lambda\) has the sixth-root symmetry and \(6\nmid k\). Thus exactly in characteristic zero,
\[
              a_D=-\frac{k}{B_k}\sum_{Q\in D\setminus O}\mathcal D^{k-2}x(Q).
                                                                    \tag{1}
\]
The formula uses the pullback differential in the definition of \(a_D\) and so includes the isogeny factor. The identities for the underlying series are [DLMF 23.2.4](https://dlmf.nist.gov/23.2.E4) and [25.6.2](https://dlmf.nist.gov/25.6.E2).

We take a strict Honda parameter \(Y\) on the original Néron formal group such that \([-p]Y=Y^{p^2}-pY\). To see existence directly, in a rational good parameter the reduction of \([-p]\) is the square of absolute Frobenius on this \(a_p=0\) curve, so its series \(g(t)\in\mathbf Z_p[[t]]\) reduces to \(t^{p^2}\) and has derivative \(-p\). Solve \(Y(g(t))=Y(t)^{p^2}-pY(t)\) successively from \(Y=t+\cdots\). At degree \(n>1\) the linear coefficient is \((-p)^n+p\), of valuation one, and the known error is divisible by \(p\) since the lower polynomial has rational \(p\)-integral coefficients. This gives the strict integral solution and inverse. For each \(v\in\mu_M\) the transferred endomorphism commuting with this series and of derivative \(v\) is uniquely \(vY\), by the same degree-wise uniqueness in characteristic zero. In particular \(Y(P)^M=p\) exactly for a primitive \(P\in E[p]\).

Let \(\gamma\) be the Teichmüller lift in \(\mu_M\) of \(\kappa^{-1}\bmod p\) from the previous paper. For all \(P\in[\kappa]D\), \([\gamma]P=[\kappa^{-1}]P\) because their difference belongs to \(p\mathcal O_{K,p}\). This replacement is made on the *division points*, before choosing a formal interpolation for the rational function in (1). It does not assert that the endomorphisms have identical germs. Define the integral series
\[
 E(X)=-\frac{k^2}{pB_k}
       \sum_{m\ge0} [Y^{(3m-1)k}]
             \big((\mathcal D^{k-2}x)([\gamma]Y)\big)\,X^m.          \tag{2}
\]
The Laurent series before extraction is integral with pole order \(k\) and leading coefficient \((k-1)!\gamma^{-k}\), since \(x=Y^{-2}+\cdots\). Also \(pB_k\equiv-1\bmod p\) by von Staudt–Clausen. Averaging over the \(k\) generators of the marked line in (1) selects exponents divisible by \(k\); the sixth-root character of \(\mathcal D^{k-2}x\) further selects the displayed residue class. With \(x_D=Y(P)^k,\ X_D=x_D^3\) this gives exactly \(a_D=p x_D^{-1}E(X_D)\). Thus the polynomial \(E_*\) in (3) of the preceding note can be replaced throughout its trace by the power series \(E\) of (2). The coefficients of the polynomial and of the series are not asserted to agree prior to reduction by \(X^d-p\). In particular
\[
 b=E(0)=-\frac{k^2(k-1)!}{pB_k}\gamma^{-k}
      \equiv\kappa^k\bmod p.                                         \tag{3}
\]
All traces may now be taken with \(X_D^d=p\).

The second old angular projection can, if desired, be taken exactly in the completed field. Namely in the formulas replace the finite projected graph by
\[
       G(Y)=\frac1e\sum_{\rho\in\mu_e}
                       s_A(iz(Y))s_B(\rho z(Y)).                    \tag{4}
\]
In this expression only the integral *paired* germs are evaluated away from zero. To verify its use in the two-digit geometric formula, approximate each \(\rho^{-1}\) \(p\)-adically by rational norm-one \(\xi\in K^\times\) of prime-to-\(p\) denominator, using the rational parametrization of the norm-one conic (and the point at infinity). In each finite set take the original normalized slashes \(g_\xi\) with coefficient \(1/e\). Each intermediate Gaussian wave still admits the integral binomial cubic and the two-digit isogeny formula: its proof at units, its spherical \(p\)-component and the global integrality of its holomorphic prime-to-\(p\) translates did not use the Lagrange moment identities. The old-level fields used at a finite stage are unramified at \(p\) after the indicated good exclusions. At zero the Gaussian top weight depends on finitely many covariant derivatives, which converge to the projection onto the orders divisible by \(e\). In computing its degree \(3e\) only the orders \(e,2e\) of the second row contribute, by the two zero masses. At every \(p\)-division label the derivatives of the paired germ converge by the integral multiplication-function proof of (2) of the preceding note: the true \(p^2\)-marked translates are fixed once the approximation is sufficiently precise, and their jets are polynomial in the convergent direction. Equivalently the integral paired germs converge coefficientwise, and their values and differentiated values converge uniformly on a closed subdisc containing this finite sphere. These limits are at fixed \(p\) in a complete valued field; the congruences modulo \(p^2\) are closed. The limit therefore gives the original divided determinant with (4), including its higher angular coefficients. Formula (4) removes auxiliary growing tame levels from the final local input. The subsequent calculation applies both to it and to the earlier three-cluster projection.

### Coefficients before the two traces

Write \(T_0,T_1\) for (4) of the previous note in parameter \(Y\). Let
\[
  W=\alpha^{-1} L_1/L_0=(\varpi\kappa/(2c))^k,\qquad
  P(X)=3W E(X)^2 T_1(X)-2E(X)^3 T_0(X).                             \tag{5}
\]
Here \(\kappa^2=4c k_0^2/u\) follows from the explicit period in (1) of that note. Since \(\varpi/(2c)\) is a rational \(p\)-adic unit at the selected Gaussian embedding, \(W\equiv b\bmod p\) and \(\alpha^{-3}L_3/L_0=W^3\). If \(g=[Y^{3e}]G=-\Delta(e)/(e!(2e)!)\), the exact CM value is \(F_3(\omega)=L_0W^3 (3e)!g/p^3\). The two-digit trace becomes
\[
  pW^3(3e)!g/p^3\equiv ek\{P(0)+p[X^d]P+p^2[X^{2d}]P\}
                        \pmod {p^3}.                                 \tag{6}
\]
First, \([X^d]P\in p\mathcal O\). Indeed, from the falling factorials of the preceding note, \(T_0(0)/p\equiv T_1(0)/p\equiv36g\bmod p\). Explicitly the three residues
\[
  (3e)!/p^3,\quad (3e)_{\underline6}/p,\quad
                     (3e)_{\underline{p+5}}/p^2
                  \quad\text{are}\quad -36,\ 36,\ 36 .
\]
For the first split the three full factorial blocks by Wilson; for the third divide also by \((2p-2)!/p\equiv-1\). Thus \(ekP(0)/p\equiv-36W^3g\bmod p\), in agreement with the left side after division by \(p\).

We now show the stronger facts that
\[
 [X^{2d}]P\in p\mathcal O,\qquad
 [X^d]P\bmod p^2\text{ depends only on }g
       \text{ among the coefficients of }G.                         \tag{7}
\]
The second statement includes the coefficient \( [Y^{M+3e}]G\), which might have been expected to survive the first trace. Both parts retain the Eisenstein coefficients and their ordinary first corrections.

Here are details of the required finite Honda differential calculation. With \(z'(Y)=h(Y)\) the invariant differential has integral coefficients, constant one, and further exponents divisible by \(M\). Differentiation of the formal logarithm identity yields
\[
 h(Y)=(1-pY^M)h(Y^{p^2}-pY).
\]
In degrees \(<3M\), the second factor is one modulo \(p^3\): a possible nonconstant term is a multiple of \(Y^{aM}(Y^M-p)^{aM}\) for \(a\ge1\), and the relevant binomial powers have index at most two. Consequently \(\mathcal D=h^{-1}\partial_Y\equiv(1+pY^M)\partial_Y\bmod p^2\) on this truncation. All the extra degrees required by the derivatives below, including the initial Laurent pole of \(x\), stay below \(3M\). For integral series,
\[
          \mathcal D^{p+5}/p\equiv
                \partial_Y^{p+5}/p-Y^{p k}\partial_Y^6
                       \pmod p                                     \tag{8}
\]
in the required range. In fact the first-order term in \(\mathcal D^p\) modulo \(p^2\), after division by \(p\), is
\(\sum_{j=0}^{p-1}\partial_Y^j (Y^M\partial_Y)\partial_Y^{p-1-j}\) modulo \(p\). In characteristic \(p\) this is the iterated commutator \({\rm ad}(\partial_Y)^{p-1}(Y^M\partial_Y)=(\partial_Y^{p-1}Y^M)\partial_Y=-Y^{pk}\partial_Y\). Multiplying by \(\mathcal D^5\) now reduces to \(\partial_Y^5\), which commutes with \(Y^{pk}\bmod p\). The divided ordinary derivative is integral termwise.

For \(0\le m\le2d\), (2) and ordinary differentiation modulo \(p\) imply
\[
           [X^m]E\equiv0\bmod p\quad
                    \text{unless }m=0,\ d,\ 2d-1.                  \tag{9}
\]
Indeed the Laurent input degree for \(\partial_Y^{p-3}\) is \((3m-1)k+p-3\equiv-2-3m\bmod p\). Its falling factorial of length \(p-3\) can survive only in residue degrees \(-3,-2,-1\). Hence \(3m\equiv1,0,-1\bmod p\). The indicated list follows from \(3d=p+1\). Composition by \(\gamma\) only multiplies the extracted coefficient by the corresponding Teichmüller power.

The ordinary derivative part of both coefficients \(T_{0,m},T_{1,m}\) reads the *same* degree \(n_m=3mk+3e\) of \(G\), with the respective multipliers
\((n_m)_{\underline6},(n_m)_{\underline{p+5}}/p\).
The second term in (8) contributes \(-T_{0,m-d}\bmod p\), interpreted as zero below index \(d\), since \(p k= (3d-1)k\). At \(m=0,1,d,2d\), the residues \(n_m\bmod p\) are respectively \(3,0,2,1\). The length-six falling factorial is zero modulo \(p\), and the length-\((p+5)\) one has at least two multiples of \(p\). The possible subtraction for \(m=d,2d\) is also zero. Thus both \(T\)'s vanish at these four indices modulo \(p\). By (9), the coefficient of \(X^{2d}\) in (5) can only use exactly these four \(T\) indices. This proves the first assertion of (7).

For \(0\le m<d\), one has \(T_{1,m}\equiv T_{0,m}\bmod p\). For \(m<d-1\) the ratio between the two ordinary falling factorial multipliers, after factoring the common length-six one, is \((ak)_{\underline{k}}/p\) with \(a=3m+3\), \(3\le a<p\). This is \(1\bmod p\): the interval omits the nonzero residue \(1-a\) and contains the single multiple \((a-1)p\). For \(m=d-1\), \(n_m=p^2+5\); both multipliers vanish modulo \(p\), since the longer interval contains \(p^2\) even after division. There is no contribution from the correction in (8) in this range.

It follows that in \([X^d]P\bmod p^2\) one may replace every \(E\) by its constant \(b\). For indices \(1\le m<d\) this follows by (9) and the linear coefficient \(6b(WT_1-b T_0)\equiv0\bmod p\) below \(d\); terms using two such factors have two powers of \(p\). The possible \(E_d\) occurs only linearly against the constant of that same expression, which is in \(p^2\) by \(T_1(0)/p\equiv T_0(0)/p\) and \(W\equiv b\). We obtain
\[
            [X^d]P\equiv b^2(3W T_{1,d}-2b T_{0,d})\pmod {p^2}.
\]
In characteristic zero \(\mathcal D= h(Y)^{-1}\partial_Y\) has coefficient degrees in \(M\mathbf Z_{\ge0}\). Thus \(T_{j,d}\) can involve only degrees \(M+3e\) and \(3e\) of \(G\); the multipliers on degree \(M+3e\) are exactly the two ordinary falling factorials, with no higher-order corrections. At \(n=M+3e=(p+1)(p+2)\) the length-six one has valuation one. The ratio of the length-\((p+5)\) one divided by \(p\) to it is
\((n-6)_{\underline k}/p\equiv2/3\bmod p\): here \(n-6=(p+4)k\), the omitted residue is \(-3\) and the single multiple of \(p\) is \((p+2)p\). Hence \(3W\cdot(2/3)-2b\equiv0\bmod p\) cancels this degree to precision \(p^2\). The only surviving input is \(g\), proving (7). This is a cancellation in the physical trace, independent of any hypothesis on the two Tate–Shafarevich groups. Inferring a new obstruction to their simultaneous largeness from one of the larger Hermite degrees prior to its inclusion in the full trace would miss this cancellation.

