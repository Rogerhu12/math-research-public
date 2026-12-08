# R1422 — 两个原有符号全导数的对数theta乘积与特征零有限斜率投影

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-full-signed-derivatives-as-characteristic-zero-finite-slope-projections-of-logarithmic-theta-products.md)。以下保留全部证明正文。

# The full signed derivatives as characteristic-zero projections of logarithmic theta products onto the original weight-two form

Put \(K=\mathbf Q(\sqrt{-3})\). Fix either of the ordered pairs
\[
              (i,j)=(225,25),\qquad (-1800,-200).
\]
The ordering matters in this statement. Use their actual mixed quaternionic functions \(f\) on \(B^\times\), \(B=K+jK,\ j^2=-1\), as in the [transfer to the curve with coefficient 75](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md) and [the two dyadic lines](../notes/2026-12-08-the-two-original-signed-derivatives-on-a-single-dyadic-ball-in-the-transfer-of-the-curve-with-coefficient-75.md). Write \(f_{75}=\sum a_n q^n\) for the normalized classical form of \(y^2=x^3+75\), \(U(\sum b_nq^n)=\sum b_{pn}q^n\), and \(f_{75}^{[M]}=\sum_{(n,M)=1}a_nq^n\). The fixed integer \(M\) contains and is supported on \(2,3,5\). Choose it sufficiently divisible to see the full two old vectors. All statements allow the same fixed finite set of excluded primes as in the signed comparison. At a remaining prime \(p\) inert in \(K\), fix the physical \(p\)-adic embedding and the original principal generator \(\gamma\) of the norm-one group \(T_1\); \(v_p(\log_p\gamma)=1\). Fix a coefficient field containing the finite table, the characters occurring below and their specified \(p\)-adic embeddings.

For \(b=x+jy\in\mathcal O_K+j\mathcal O_K\), use exactly the weight \(W(x,y)\) of (1) of the [complete norm shells](../notes/2026-12-08-the-fixed-weight-two-newform-in-the-complete-quaternion-norm-shells-of-both-supersingular-first-moments.md). It is zero if \((Nx+Ny,M)>1\) and otherwise is the negative of the old-component value \(f((\bar b/p)_{\rm old})\), with the chosen rational-linear projection onto a fixed number field if used in that construction. The bar on \(b\) is quaternionic conjugation. The central \(p\) has no effect. The projection fixes all physical tables and preserves all integral Hecke recurrences. In particular its entries have one fixed denominator. For a \(p\)-unit \(x\) put \(l(x)=\log_p(x/\bar x)\), where the bar now denotes the automorphism of \(K\). Define one series for each original row by
\[
 {\cal A}_{p,W}(q)=
 \sum_{\substack{x,y\in\mathcal O_K\\p\nmid x,\ p\nmid y}}
        W(x,y)\bigl(l(y)-l(x)\bigr)q^{Nx+Ny}.                       \tag{1}
\]
Every coefficient is a finite sum. The exact characteristic-zero identity, with convergence coefficient by coefficient, is
\[
 \boxed{\displaystyle
   \lim_{m\to\infty}(-p)^{-m}U^{2m}{\cal A}_{p,W}
     =24\,\frac{\log_p\gamma}{p}\,{\cal N}_{ij}'(0)\,
                                  f_{75}^{[M]}.}                    \tag{2}
\]
Here \({\cal N}\) is the bounded [ordered signed series](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md). Thus (2) retains derivatives of any finite valuation. For the first row the original quotient derivative is \({\cal N}_{ij}'(0)/(p+1)\), and for the second it is \(-{\cal N}_{ij}'(0)/(p+1)\) in the indicated coordinates. On an explicitly specified positive-density set of inert primes the left hand side is the ordinary-cusp expansion of a finite-slope projection of a genuine weight-two nearly overconvergent form. We give the signed limit first and then construct that form.

## The exact limit at every Fourier coefficient

Let \(T_b=\ker(N:\mathcal O_{K,p}^{\times}\to\mathbf Z_p^\times)\cap(1+p^b\mathcal O_{K,p})\). At even distance \(2m\) the table is \(A_{ij}(\beta,m)=(-1)^m f(g_{\beta,m})\), where \(\beta\) is a slope of norm \(-1\) modulo \(p^{2m}\). The spherical compact factors off \(p\) are implicit. Set
\[
 z_m(s)=\sum_{\lambda\in\alpha\mu_{p+1}} A_{ij}(\lambda\gamma^{-s},m),
 \qquad |s|\le(p^{2m-1}-1)/2 .
\]
Here \(\alpha\) is a Teichmüller lift of norm \(-1\). The first, integral approximation in (10) of the signed series gives
\[
                    p^{1-m}\sum_s sz_m(s)\longrightarrow{\cal N}_{ij}'(0).
                                                                    \tag{3}
\]
In the second ordering the same assertion follows either from the signed group-ring construction applied to the ordered row or by its inversion formula; the inversion of the physical quotient has already been accounted for above. Both tables have mass zero at the center.

For the coefficient numbered \(n=p^a n_0\), \((n_0,p)=1\), a generator \(b\) of a locally primitive right ideal at \(p\) with reduced norm \(p^{2m+a}n_0\) has both \(x,y\) units at \(p\). Conversely these are exactly the elements of that norm allowed in (1). This follows from anisotropy of the residual norm on each individual \(K\)-coordinate. In the split local matrix for \(b\), the image line has slope \(y/x\), and its truncation modulo \(p^{2m}\) is the distance-\(2m\) ancestor of its vertex. At that ancestor,
\[
       l(y)-l(x)=\log_p\bigl((y/x)/\overline{(y/x)}\bigr)
                    \equiv-2s\log_p\gamma \pmod {p^{2m}}.            \tag{4}
\]
Indeed the Teichmüller part has zero logarithm and \(\bar\gamma=\gamma^{-1}\). This uses the actual slope \(y/x\), which has norm \(-1\) to the required precision; no equality of its characteristic-zero norm with \(-1\) is required.

When \((n_0,M)>1\) every summand vanishes. Otherwise the right ideal classes and their multiplicities are exactly those in the complete norm-shell construction. The order is norm-Euclidean and each right ideal has twelve generators. Summing the unramified local ideals away from \(pM\) gives \(a_{n_0} f\), including the full spherical prime-power operators. This follows by the same rational left multiplication by \((b/p^m)^{-1}\) as in the first shell; the difference from \(\bar b/p^m\) is central and right order units preserve the vertex. The Hecke recurrence is used after replacing the logarithm by the common residue (4). The error of this replacement still lies in \(p^{2m}\) times the fixed table lattice after summation. In particular its division by \((-p)^m\) tends to zero.

For clarity, write \(S_a(v)\) for the sum of \(f\) on the descendants at depth \(a\) below an even vertex \(v\), with the other \(p\)-direction at its parent removed. As \(T_p f=a_p f=0\),
\[
     S_0=f(v),\quad S_1=-f(\widehat v),\quad
     S_{2r}=(-p)^r f(v),\quad S_{2r+1}=-(-p)^r f(\widehat v).
\]
For the induction, the sum of forward children at any vertex is minus its parent value, and each parent has \(p\) forward children. The odd pure vertex \(\widehat v\), with all other local components identity, has value zero individually. Indeed our form is extended by zero off the rational translates of the norm-matched subgroup. The global character \(\epsilon_K\circ{\rm nrd}\) is trivial on that subgroup and on rational points but is \(-1\) at the pure odd vertex at an inert prime. The unramified ideals away from \(p\) have already been summed. This argument retains the required zeros at odd powers of \(p\) in the output. For \(a=2r\) the remaining sign is \(W=-f\), the residue in (4) is negative, and \(f(v)=(-1)^m A_{ij}\). The coefficient of the left side of (2), up to the stated error before taking limits, is therefore
\[
 24\,a_{n_0}(-p)^r\frac{\log_p\gamma}{p}\,
                      p^{1-m}\sum_s sz_m(s).
\]
Since \(a_{p^{2r}}=(-p)^r\) and \(a_{p^{2r+1}}=0\), this proves (2). In particular depleting the *factors* in (1) at \(p\) does not delete the coefficients numbered \(p^{2r}n_0\) in the output.

## A finite expansion into genuine old ray characters

The decomposition below takes place before passing to the limit. Put \(\mathfrak f=M\mathcal O_K\) and stratify each coordinate by \(\mathfrak d=(x,\mathfrak f)\). Choose a generator \(d\) of \(\mathfrak d\) of the shape \(2^a\delta^b5^c\), with \(\delta^2=-3\). Then \(x=dt\) with \(t\) in the preimage of the units modulo \(\mathfrak f/\mathfrak d\) and \(l(d)=0\). This includes the stratum \(\mathfrak d=\mathfrak f\). The point zero is already removed by the \(p\)-unit condition. The two-coordinate array on each pair of strata is a function on a product of finite unit groups, so expand it by ordinary finite Fourier inversion. Each character nontrivial on the six global units contributes zero in its unary coordinate, even in the logarithmic sum. Each remaining character is a finite order ray character on ideals, using \(h_K=1\) and the convention \(\chi((t))=\chi(t\bmod\mathfrak f/\mathfrak d)\). Keep its primitive conductor and impose the required additional exclusions separately. For every old prime ideal \(\mathfrak l\) to be excluded at which it is unramified the operator is \(1-\chi(\mathfrak l)V_{N\mathfrak l}\), with \(V_d(q^n)=q^{dn}\). This also works on the logarithmic factor because a generator of each such \(\mathfrak l\) has \(l=0\).

Explicitly put
\[
  G_\chi=\sum_{(\mathfrak a,p\mathfrak f_\chi)=1}
                     \chi(\mathfrak a)q^{N\mathfrak a},
  \qquad
  H_\chi=\sum_{(\mathfrak a,p\mathfrak f_\chi)=1}
               \chi(\mathfrak a)l(a)q^{N\mathfrak a},\quad
                         \mathfrak a=(a).                           \tag{5}
\]
The sums are over nonzero integral ideals. For a stratum indexed by \(d\), write \(P_{\chi,d}=V_{Nd}\prod_{\mathfrak l\mid(\mathfrak f/\mathfrak d),\,\mathfrak l\nmid\mathfrak f_\chi}(1-\chi(\mathfrak l)V_{N\mathfrak l})\). A Fourier coefficient of the old array with characters \(\chi,\chi'\) on strata \(d,d'\) multiplies the genuine row
\[
 36\,\big[(P_{\chi,d}G_\chi)(P_{\chi',d'}H_{\chi'})
                   -(P_{\chi,d}H_\chi)(P_{\chi',d'}G_{\chi'})\big]. \tag{6}
\]
The factor is \(6^2\). This finite prescription includes the residue classes with a nonunit old coordinate. In particular an old prime missing from the residual stratum modulus at an unramified primitive character **stays** in (5). The \(G_\chi\) are the \(p\)-depletions of the primitive holomorphic weight-one norm theta series, including the reducible Eisenstein cases. Applying depletion as the multiplier \(1_{\mathbf Z_p^\times}\) to the full modular series removes its possible constant. If \(\chi=\chi^c\), with \(c\) conjugation on \(K\), then \(H_\chi=0\) by pairing \(\mathfrak a,\bar{\mathfrak a}\). Such a character can still occur as the undifferentiated factor in (6).

## Both stabilizations of the weight-one series

Write \(\rho={\rm Ind}_K^{\mathbf Q}\chi\) for a cuspidal character in (5), \(\psi=\chi/\chi^c\), and \(\epsilon_K\) for the quadratic character of \(K\). The two \(p\)-refinements of its normalized weight-one form \(g\) have eigenvalues \(\alpha,-\alpha\), since \(p\) is inert and good. They are distinct units. Use the ordinary deformation with determinant varying by \(\langle\chi_{\rm cyc}\rangle^s\) at classical weight \(1+s\). For \({\rm ord}(\psi)>2\) the only quadratic self-twist of \(\rho\) is \(\epsilon_K\), by the decomposition
\({\rm ad}^0\rho=\epsilon_K\oplus{\rm Ind}_K^{\mathbf Q}\psi\). In particular this is not a real-induction point with \(p\) split. Bellaïche–Dimitrov, Theorem 1.1, gives a smooth weight-étale branch at each refinement. Denote the two weight derivatives at the point by dots. In q-expansions let \(L_N\) multiply the coefficient numbered \(n\) prime to \(p\) by \(\log_p n\). Then
\[
 c_{\chi,p}H_\chi=
  \frac{\dot g_{\alpha}^{[p]}+\dot g_{-\alpha}^{[p]}}{2}
      -\frac12 L_N G_\chi,\qquad
 c_{\chi,p}=\frac{\log_p u'_\psi+\log_p u_\psi}
                   {2(\log_p u'_\psi-\log_p u_\psi)}\ne0.          \tag{7}
\]
Here \(u_\psi\) is a nonzero element of the \(\psi\)-component in the projective splitting field's units tensored with the character field, chosen as in Darmon–Lauder–Rotger; \(u'_\psi=\tau_p u_\psi\) lies in the \(\psi^{-1}\)-component. The logarithms are taken in their prescribed embedding. Both the sum and difference of these elements are nonzero, since the characters are distinct and the two elements are nonzero. Baker–Brumer, applied to a multiplicatively independent unit basis, gives the indicated nonvanishings after logarithm. This argument does not bound the valuations of \(c_{\chi,p}\).

Here are the complete Fourier and tame-level details of (7). In the \(K\)-induced basis, tensoring the deformation at \(\alpha\) by \(\epsilon_K\), using \(J={\rm diag}(1,-1)\) to return to the same residual representation, gives the ordinary refinement at \(-\alpha\). Averaging its infinitesimal cocycle with the first one retains the diagonal component over \(G_K\). The average has cyclotomic part \(\tfrac12\log_p N\). For a split prime \(\mathfrak l=(a)\), \(\bar{\mathfrak l}=(\bar a)\), equations (24), (26) and the two displayed definitions before Theorem 2.3 of Darmon–Lauder–Rotger give the remaining contribution
\[
 \frac{\log_p u'_\psi+\log_p u_\psi}
      {2(\log_p u'_\psi-\log_p u_\psi)}
 \big(\chi(\mathfrak l)-\chi(\bar{\mathfrak l})\big)\log_p(a/\bar a).
\]
At inert good rational primes the two weight derivatives have opposite sign, and the induced trace vanishes there. Equivalently, the averaged first-order trace is that of induction of the character
\[
 \mathfrak a\longmapsto \chi(\mathfrak a)
 \big(1+s(\tfrac12\log_p N\mathfrak a+c_{\chi,p}l(a))\big),
 \qquad s^2=0 .                                                    \tag{8}
\]
The two additive characters in (8) are unramified away from \(p\); the ideal formula extends by class field theory, since it factors continuously through the \(p\)-ray tower on ideals prime to \(p\) and vanishes on the limiting principal congruence subgroup. Equality of traces at the good primes implies equality of continuous first-order traces on the whole Galois group by Chebotarev. Averaging the two cocycles over the common residual representation indeed gives a first-order representation. At a fixed prime the derivative of the full inverse Euler polynomial depends linearly on the first trace deformation, as can also be seen by taking its formal logarithm. For a good prime this recovers every prime power, including exponent two at inert primes where the cyclotomic determinant varies.

It is essential here to use the **primitive tame-level** families first. For every \(\ell\mid N_g\), Proposition 7.1 of Bellaïche–Dimitrov gives finite inertia in the local family, a rank-one unramified line with Frobenius \(U_\ell\) when there is one, and \(U_\ell=0\) when there is none. Their Theorem 7.2 identifies the full and partial eigencurve germs. These statements also apply to the opposite refinement, whose ordinary deformation is obtained by the quadratic twist in the preceding paragraph. Thus on first-order traces, at every such prime and every exponent \(r\ge1\), compute \({\rm tr}({\rm Fr}_\ell^r\mid V^{I_\ell})\) by averaging \({\rm tr}({\rm Fr}_\ell^r h)\) over a common finite inertia quotient. This operation and the Euler-factor derivative are linear at the common origin. For (8) the infinitesimal characters are themselves unramified there. Consequently its local coefficients give the required average even at \(\ell=3\) with \(\chi\) unramified at \((\delta)\); the local ideal value is \(\chi((\delta))\), \(l(\delta)=0\), and \(\tfrac12\log_p3\) is retained in the norm part. The normalized \(p\)-depletion deletes the remaining Euler coefficient issue at \(p\). Multiplication of prime factors differentiates at their common center, so the same average gives all coefficients. Finally impose the exact operators \(P_{\chi,d}\) of (6). In particular merely twisting a q-expansion by a Dirichlet character, which can annihilate coefficients at its own conductor, is not how the two primitive families were compared. [Darmon–Lauder–Rotger, *First order p-adic deformations of weight one newforms*, §2.2](https://people.maths.ox.ac.uk/lauder/papers/DLR4.pdf), [Bellaïche–Dimitrov, *On the eigencurve at classical weight one points*, Theorems 1.1, 6.2 and §7](https://people.brandeis.edu/~jbellaic/preprint/wt1-eigencurve-duke-final.pdf).

There is one different cuspidal case. If \({\rm ord}(\psi)=2\), the projective field is biquadratic with imaginary subfields \(K,K'\) and real subfield \(F\). Indeed the projective representation is generated by the nontrivial diagonal involution and its exchanging involution. The three nontrivial quadratic characters are the three summands of \({\rm ad}^0\rho\). Choose \(p\) split in \(F\), still inert in \(K\), so inert also in \(K'\). Form the analogous constraint simultaneously for the finitely many such \(F\) occurring in (6). Their compositum is a fixed totally real multiquadratic field disjoint from \(K\). Specifying identity there and conjugation in \(K\) gives a positive-density set of rational primes, by Chebotarev. No such restriction is necessary for (2).

The real-quadratic induction by \(F\) follows from its self-twist: on \(G_F\) the two eigenspaces of the intertwiner are preserved and exchanged by the other coset. The branch at \(\alpha\) is smooth and weight-ramified by Bellaïche–Dimitrov. A nonzero tangent in its weight fiber gives the fixed-weight normalized generalized eigenform \(g^\flat_\alpha\) as in §2 of Darmon–Lauder–Rotger. Only a tangent over the dual numbers is used, independently of the higher ramification degree. Take \(g^\flat_{-\alpha}\) by twisting this precise tangent as above with \(\epsilon_K\). They have zero first coefficient. Then for some nonzero scalar \(d_{\chi,p}\),
\[
           \tfrac12((g^\flat_{\alpha})^{[p]}+
                         (g^\flat_{-\alpha})^{[p]})
                       =d_{\chi,p}H_\chi .                          \tag{9}
\]

To verify that the scalar in (9) is nonzero, use
\({\rm ad}^0\rho=\epsilon_F\oplus\epsilon_K\oplus\epsilon_{K'}\).
The additive cohomology allowed at primes away from \(p\) in these finite characters is unramified after passage to the fixed biquadratic field. This follows either from finite inertia in the family or from the local compact unit groups having no continuous additive \(p\)-adic quotient at \(\ell\ne p\). By class field theory there is no \(\epsilon_F\)-component in the additive characters unramified outside \(p\): the local minus direction is killed by the fundamental real quadratic unit, whose \(p\)-adic logarithm is nonzero. Each imaginary quadratic character gives one dimension. Its local anti-invariant logarithmic direction survives because the global units are torsion, and its restriction to inertia at \(p\) is nonzero. These calculations use characteristic-zero coefficients, so the finite ordinary class groups do not contribute. A generator for \(K\) has its prime-to-\(p\) ideal values \(l(a)\), up to scale.

The nonzero fixed-weight ordinary tangent must contain **both** imaginary summands. If only one occurred, its inertia cocycle, where \(\rho\) is unramified, would be a nonzero scalar multiple of an invertible matrix: the lines \(\epsilon_K,\epsilon_{K'}\) in the adjoint consist of the quadratic self-intertwiners, each invertible by irreducibility. In the ordinary-refinement basis the first-order inertia cocycle is strictly upper triangular, since the ordinary quotient is unramified and the determinant is fixed. This excludes a lone imaginary summand. Twisting and identifying by \(J\) retains the \(\epsilon_K\) line and negates the other imaginary line. The resulting nonzero trace deformation is precisely the induction of \(\chi(1+s d_{\chi,p}l)\). The argument with the full inertia projectors then gives (9) for all prime-to-\(p\) coefficients and all the old imprimitive rows by (6). This use of the generalized eigenform is needed because in the genus case the numerator in (7) can vanish. [Darmon–Lauder–Rotger, *Overconvergent generalised eigenforms of weight one and class fields of real quadratic fields*, §2, (7)–(11)](https://people.maths.ox.ac.uk/lauder/papers/DLR3.pdf), [Bellaïche–Dimitrov, §§2, 6–7](https://people.brandeis.edu/~jbellaic/preprint/wt1-eigencurve-duke-final.pdf).

## A finite-slope class in weight two

At the primes specified above, each \(H_\chi\) has a weight-one nearly overconvergent lift with precisely the Tate-cusp expansion (5). In case (9) it is already a linear combination of fixed-weight overconvergent generalized eigenforms, with \(p\)-depletion. For (7), remove the norm derivative **inside the weight family**. On the ordinary Igusa tower, for the family \(g_\star(1+s)\) at each refinement, apply the function
\[
       x\longmapsto 1_{\mathbf Z_p^\times}(x)
                           \langle x\rangle^{-s/2}                  \tag{10}
\]
by the interpolated Gauss–Manin action of Graham–Pilloni–Rodrigues Jacinto. Theorem 2.5(ii) multiplies the \(n\)-th q-coefficient by this function of \(n\). Theorem 2.11 gives the action on nearly overconvergent forms. The \(s\)-derivative of its restriction at zero is \(\dot g_\star^{[p]}-\tfrac12 L_NG_\chi\). The weight has been corrected along the entire family: in the torus weights \((k;w)\) of §1.1, take the weight of the family to be \((1+s;-s/2)\) in the odd component; applying the power \(-s/2\) of the root \((2;-1)\) leaves \((1;0)\). The even Teichmüller component of (10) is chosen trivial. One can also use the pre-projection product of their Definition 7.11 with target weight 2, inputs \(1+s,1\), and root exponent \(-s/2\). In either convention the resulting product lies in a single fixed weight. The constant determinant frame can be identified on the modular curve via its principal polarization (compare Proposition 6.25). With the usual normalized \(U=p^{-1}U_p^{\rm geom}\) of their Convention 7.1 the action on q-expansions is the \(U\) of (2). The weight correction is applied **before** the fixed old degeneracy operators, so no logarithm of their degrees is inadvertently added. The genuine modular forms lifting the \(G_\chi\) are simply the depleted classical weight-one forms. Taking the finite linear combination (6) constructs a weight-two nearly overconvergent form \(A\) at a common fixed tame level. [Graham–Pilloni–Rodrigues Jacinto, *p-adic interpolation of Gauss–Manin connections on nearly overconvergent modular forms and p-adic L-functions*, Theorems 2.5(ii), 2.11 and 6.21, §§6.6 and 7.3](https://doi.org/10.1112/S0010437X25102479).

For completeness, use the actual finite-slope decomposition of Theorem 6.21 with cutoff \(1/2\) for the normalized operator (equivalently shift the cutoff by the geometric normalizing power). In this fixed-weight specialization the subspace of slopes at most \(1/2\) is finite-dimensional and lies in a finite filtration piece. Cusp expansion on that piece is injective, as also used in the proof of the interpolation formula in §7. The complement tends to zero under \((-U^2/p)^m\) in every fixed cusp coefficient: after passage to the compact Banach realization the remaining spectral radius is strictly smaller than one for this rescaled operator. In the inductive-limit presentation the quotient outside that realization is pointwise \(U\)-nilpotent, as in the proof of Theorem 6.21. On a finite-dimensional space with injective expansion, finitely many coefficient functionals separate points. Therefore (2) gives convergence on the finite-slope part itself. In the generalized eigenspaces of \(-U^2/p\) different from eigenvalue 1 the limit is zero; its terms there must themselves vanish when the slope is at most \(1/2\), since the inverses of the powers on unit-eigenvalue blocks are bounded by the integral binomial coefficients and on expanding blocks tend to zero. In the generalized eigenvalue-1 block, a convergent polynomial sequence of the integer variable \(m\) is constant: pass to sequences tending \(p\)-adically to each integer. Hence no nontrivial Jordan contribution occurs. It follows that the actual projection to the \(U^2=-p\) block equals
\[
             24(\log_p\gamma/p)\,{\cal N}_{ij}'(0)\,f_{75}^{[M]}
                                                                    \tag{11}
\]
in this finite-slope space. Indeed the right side is itself a classical tame old form in the same weight with \(U^2=-p\), and coefficientwise equality identifies it. No specialization of the meromorphic overconvergent projector of Theorem 6.22 at a possible pole is involved.

The logarithmic coefficients in (5) and the projection (11) have different nonvanishing content. Unit logarithm independence in (7) permits division by \(c_{\chi,p}\); the two original signed derivatives depend on the specified coefficient of the complete **sum of products** in (6). The theta derivatives themselves can be nonzero while this coefficient vanishes. In the residual polynomial previously entering the Bol operation one sees \((u^{p+1}-\bar u^{p+1})/p\equiv(p+1)Nu\,l(u)/p\bmod p\) for \(p\)-unit \(u\); this follows by taking the first logarithmic digit of \((u/\bar u)^{p+1}\). The undifferentiated coordinates and their old factors must still be kept. Formula (2) instead gives a characteristic-zero projection controlling the original signed derivative without assuming that its first residual digit is nonzero. Neither (11) nor a generic nonzero Artin tangent proves that one of its two physical coefficients is nonzero for infinitely many study primes.
