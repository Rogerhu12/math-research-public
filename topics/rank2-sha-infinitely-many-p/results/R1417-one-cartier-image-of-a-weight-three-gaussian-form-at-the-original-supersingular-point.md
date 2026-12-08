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
