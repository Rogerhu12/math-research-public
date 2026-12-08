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
