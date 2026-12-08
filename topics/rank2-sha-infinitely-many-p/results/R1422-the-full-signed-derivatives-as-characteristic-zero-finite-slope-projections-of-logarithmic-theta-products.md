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


---

## 同号补篇：全部旧频率的固定旁因子与完整 wild 圆盘

以下完整保留已交叉审校的增强证明（源稿提交 d6660ef2b8acc7b9e7da8658d53322e97cde5fe7，blob ee8450d7bd515218fe72e848befcc5e778fcc03b）。

# The fixed toric factor of every surviving ray frequency and the full wild specialization of the weight-two shell

Take the two ordered quaternionic rows \(W\) of [the characteristic-zero logarithmic projections](../notes/2026-12-08-the-full-signed-derivatives-as-characteristic-zero-finite-slope-projections-of-logarithmic-theta-products.md). Their finite base characters as *adelic* characters are respectively \(\Omega=\theta_{75}/\theta_{25}\) and \(\Omega=\theta_{75}/\theta_{-200}\). Thus \(\theta_{75}\Omega\) and \(\theta_{75}/\Omega\) are respectively the first and second true unitary CM characters of the chosen row. We specify below both the residue and ideal conventions. Every nonzero pair of characters in the complete old Fourier expansion has the same varying dihedral summand in its tensor product. The complementary summand has nonzero central Rankin value. In particular the reducible weight-one characters allowed by the general old-modulus Fourier inversion are absent in the original projected sum.

## Two commuting actions on each actual old stratum

Use \(K=\mathbf Q(\sqrt{-3})\), \(c\) its conjugation, \(B=K+jK\), \(b=x+jy\), and \(W(x,y)\) equal to the negative of the old quaternionic value \(f(\bar b_{\rm old})\) whenever \(Nb\) is an old unit, zero otherwise. The central \(p\)-scaling in the original definition drops out. In using the rational-linear projection of this table, enlarge the fixed coefficient field \(L\) to contain the physical table values and the finite old character values; take the projection to be \(L\)-linear on their finite-dimensional \(L\)-span together with the raw values and \(L\) itself. Such a projection fixing \(L\) exists by linear algebra. It preserves all physical rows and commutes with all finite character averages in this note. This choice avoids transferring a complex toric eigenrelation through a map linear only over \(\mathbf Q\). The argument that a zero complex period remains zero after projection will be sufficient.

Put \(C=\prod_{v\mid M}\mathcal O_{K,v}^{\times}\); use probability Haar on it. Superscript \(c\) denotes precomposition by conjugation. Fix the two old gcd strata \(d,d'\) with \(x=da,\ y=d'a'\). In the Fourier inversion on the unit residues of \(a,a'\), write \(\chi_{\rm res},\chi'_{\rm res}\) for the two characters *multiplying* the terms of the expansion. Thus the projection to such a term uses their inverses as integration weights. Each is pulled back to \(C\) via its own residual stratum modulus. For a nonzero contribution after summing the individual unaries, both characters are trivial on global \(\mu_6\). By \(h_K=1\), they define ideal characters by
\[
 \chi((a))=\chi_{\rm res}(a_{\rm old}),\qquad
 \chi'((a))=\chi'_{\rm res}(a_{\rm old})
                       \quad \big((a,M)=1\big).                    \tag{1}
\]
For an adelic finite character such as \(\Omega\), denote by \(\Omega_{\rm id}\) its ideal character taking each good prime ideal to its local uniformizer value. The principal idele formula is then
\[
                 \Omega_{\rm id}((a))=\Omega_{\rm old}(a)^{-1}.
                                                                    \tag{2}
\]
It has no archimedean factor. Both \(\Omega\) and \(\Omega_{\rm id}\) are anticyclotomic and trivial on rational ideles or rational principal ideals prime to the respective conductor.

First use \(b\mapsto ub\) for \(u\in C\). Its two coordinates are \(ux,\bar u y\) and its conjugate is \(\bar b\bar u\). The actual right compact toric line of \(f\) has eigencharacter \(\Omega_{\rm old}^{-1}\). This is (4) of [the transfer to \(E_{75}\)](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md), with the second row obtained from (1) of [the dyadic comparison](../notes/2026-12-08-the-two-original-signed-derivatives-on-a-single-dyadic-ball-in-the-transfer-of-the-curve-with-coefficient-75.md). It follows, including on the zero norm-supported strata, that
\[
      W(ux,\bar u y)=\Omega_{\rm old}(\bar u)^{-1}W(x,y).
\]
The action preserves both gcd strata. Hence every nonzero Fourier coefficient satisfies
\[
   \chi_{\rm res}(\chi'_{\rm res})^c=\Omega_{\rm old},\qquad
           \chi(\chi')^c=\Omega_{\rm id}^{-1},\qquad
           \Lambda:=\chi\chi'=\Omega_{\rm id}\,\chi/\chi^c.         \tag{3}
\]
The inverse in the middle equality comes from (2). In particular \(\Lambda\) is anticyclotomic. Equivalently, the adelic character corresponding to each ideal character in (1), with its good uniformizer values, has the *inverse* of its residue character on \(C\).

Next use \(b\mapsto bu\), whose coordinates are \(xu,yu\) and whose conjugate is \(\bar u\bar b\). For each fixed allowed \(b\), the simultaneous character projection containing the selected pair is
\[
 \begin{split}
 \int_C W(xu,yu)(\chi_{\rm res}\chi'_{\rm res})(u)^{-1}\,du
  = -{\rm pr}_L\int_{K^\times\backslash\mathbf A_K^\times/
                                 \mathbf A_{\mathbf Q}^\times}
                  f(t\,\bar b_{\rm old})\,\Lambda_{\rm ad}(t)^{-1}\,dt .
                                                               \tag{4}
 \end{split}
\]
Here \(\Lambda_{\rm ad}\) has ideal character \(\Lambda\), \(dt\) has mass one, and the integrand on the right uses the old idele which is \(\bar b_v\) at \(v\mid M\) and identity elsewhere. For a norm-nonunit stratum take the left side to be zero, without evaluating an invertible matrix at a prohibited point; only norm units are needed in (4). To verify (4), represent the global torus quotient using integral unit representatives at every finite place, which is possible because every ideal is principal. The archimedean torus acts trivially on \(f\) and on the finite character. The integral unit factors outside \(M\) fix the spherical vectors and the character, including at a good study prime. Ambiguities by rational unit ideles and global \(\mu_6\) act trivially on the whole integrand. Therefore integration on \(C\) pushes probability measure to the required integral. With \(t=\bar u\) on \(C\), the weight on the left becomes \((\chi_{\rm res}\chi'_{\rm res})(t)\), which is \(\Lambda_{\rm ad}(t)^{-1}\). This verifies the orientation. The factors \(\bar b_{\rm old}\) remain on the **right** of the embedded torus in this integral. In particular it is the global toric period of the actual automorphic translate \(R(\bar b_{\rm old})f\).

If a given double Fourier coefficient survives, its projection to this simultaneous character cannot vanish identically, since the two coordinate unit group averages commute. Thus for at least one \(b\) the right side of (4) is nonzero, which implies the corresponding complex toric period was nonzero before application of \({\rm pr}_L\). Waldspurger's formula for a vector in the fixed definite representation (pair the vector with its Hermitian dual) gives
\[
 L(1/2,\pi_{75,K}\otimes\Lambda_{\rm ad}^{-1})\ne0,\qquad
 L_K(1/2,\theta_{75}\Lambda_{\rm ad})\,
 L_K(1/2,\theta_{75}\Lambda_{\rm ad}^{-1})\ne0.                    \tag{5}
\]
For the second expression use \(\theta_{75}^c=\theta_{75}^{-1}\) in the unitary model and conjugate the other factor by the field automorphism. The unitary central point corresponds to \(1\) in elliptic-curve normalization. The implication only uses the direction from a nonzero period to the nonzero central value for the indicated translate; no assumed primitivity of its value enters. [Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, §2, (2.1) and §1.3](https://arxiv.org/abs/1408.1733).

It follows that \(\Lambda\ne\Omega_{\rm id}^{\pm1}\). At these two characters, (5) would include the base curve of rank two (\(E_{225}\) or \(E_{-200}\)), whose central value is zero. This last vanishing also follows directly from the established two independent rational points and the rank-zero direction of the CM central-value theorem. By (3), if \(\chi=\chi^c\) then \(\Lambda=\Omega_{\rm id}\); if \(\chi'=(\chi')^c\) then \(\Lambda=\Omega_{\rm id}^{-1}\). Both cases are eliminated. Thus the products actually contributing in (6) of the preceding note have two cuspidal dihedral factors, and all their complementary Rankin central values in (5) are nonzero. This conclusion concerns every nonzero old coefficient; it does not require every frequency satisfying (3) and (5) to occur. It does not discard the possible cuspidal characters of projective Klein-four type.

## The full angular family in the open unit disk

At an inert study prime set \(\sigma(a)=\log_p(a/\bar a)/(2\log_p\gamma)\in\mathbf Z_p\) for \(a\in\mathcal O_{K,p}^\times\). Indeed both logarithms lie in the same trace-zero \(p\)-adic line, and \(\log_p\gamma\) generates the integral lattice \(p\mathcal O_{K,p}^{-}\). Put \(X=1+T\) and define a coefficientwise bounded series
\[
 {\cal B}_{p,W}(X;q)=
    \sum_{p\nmid x,y}W(x,y)\,X^{\sigma(x)-\sigma(y)}q^{Nx+Ny}.
                                                                    \tag{6}
\]
Here \(p\nmid x,y\) means that both are units, and \(X^\sigma\) uses integral binomial coefficients. Its \(T\)-derivative at zero is \(-{\cal A}_{p,W}/(2\log_p\gamma)\). Define the even-exponent cyclotomic product on the open disk by
\[
              D_p^+(X)=\prod_{j\ge1}\Phi_{p^{2j}}(X)/p.
\]
This product converges on every closed subdisk \(|T|\le r<1\): \(X^{p^n}-1\) tends to zero there with norm \(O_r(p^{-n})\) in absolute-value notation \(|p|=p^{-1}\), by the binomial theorem or the \(p\)-adic logarithm after finitely many initial powers. The normalized cyclotomic factors therefore tend uniformly to one. One then has the analytic shell identity
\[
 \lim_{m\to\infty}(-p)^{-m}U^{2m}{\cal B}_{p,W}(X;q)
      =-\frac{12}{p}\,D_p^+(X)\,{\cal N}_{ij}(T)\,f_{75}^{[M]}.    \tag{7}
\]
Convergence for each fixed q-coefficient is uniform on the indicated closed subdisks.

In fact on an ancestor of label \(\lambda\gamma^{-s}\) the exponent \(\sigma(x)-\sigma(y)\) is congruent to the balanced integer \(s\) modulo \(p^{2m-1}\). The difference between \(X^{\sigma(x)-\sigma(y)}\) and \(X^s\) has supremum norm at most \(\|X^{p^{2m-1}}-1\|_r\), since binomial coefficients of a \(p\)-adic integer are integral. After division by \(p^m\) this error tends uniformly to zero. The replacement permits the same twelve-generator sum, away-from-\(p\) Hecke sum and exact descendant recurrence as in (2) of the logarithmic projections. For \(a_{n_0}a_{p^a}\) at a coefficient \(p^a n_0\) prime to \(M\), the finite factor is now \(-12 p^{-m} Z_{ij,m}(X)\), with the original balanced Laurent lift, since \(W=-f\). Formula (7) of [the ordered signed distribution](../notes/2026-12-08-the-fixed-projective-hecke-table-and-the-integral-signed-first-derivative-of-the-opposite-periods.md) gives
\[
     Z_{ij,m}(X)-C_{m-1}(X){\cal N}_{ij}(T)
                  \in (X^{p^{2m-1}}-1)\mathcal O[[T]],\qquad
       C_{m-1}(X)=\prod_{j=1}^{m-1}\Phi_{p^{2j}}(X),
\]
after one fixed denominator if required. The norm of this error divided by \(p^m\) again tends to zero. This proves (7), including the factor \(p^{-1}\) from \(m-1\) normalized factors. At \(T=0\) the ordered mixed augmentation is zero and \(D_p^+(1)=1\). Differentiating the locally uniform identity recovers the factor \(+24\log_p\gamma/p\) in the characteristic-zero logarithmic formula.

Finally, in the ideal-character convention of (1), let \(\kappa_X((a))=X^{\sigma(a)}\) for \(a\) prime to \(pM\). This extends to the \(p\)-ray character on integral ideals prime to \(p\): the global units have zero logarithm and the field has class number one. On each coefficient of (6) the corresponding character pair is
\((\chi\kappa_X,\chi'\kappa_X^{-1})\). Mackey's tensor formula, valid also over any characteristic-zero coefficient ring in which these characters take values, gives
\[
 {\rm Ind}(\chi\kappa_X)\otimes{\rm Ind}(\chi'\kappa_X^{-1})
       \simeq {\rm Ind}(\Lambda)\ \oplus\
                    {\rm Ind}(\Omega_{\rm id}^{-1}\kappa_X^2).     \tag{8}
\]
Indeed the same-embedding product has its two twists cancel, while conjugation in the other constituent inverts \(\kappa_X\). At \(X=\xi(\gamma)\) of finite order, \(\kappa_X^2((a))=\xi(a/\bar a)\) (the Teichmüller part is ignored). This is the ideal value of the global character whose local \(p\)-unit value is \(\xi(\bar a/a)\). Thus the second summand of (8) is exactly the inverse, as an inducing character, of the physical period character \(\Omega(\xi^\natural)^{-1}\) in (5) of the transfer. Inducing either of these two conjugate characters yields the same two-dimensional representation. The two underlying CM factors receive opposite wild twists. The first summand instead stays fixed on the entire disk and satisfies (5). At finite \(X\) the factors in (6) are actual weight-one norm theta forms with the stipulated depletions, so their product is a classical weight-two form at finite, possibly enlarged \(p\)-level. In particular (7) specializes to the characteristic-zero limit of that finite-level form with all unramified prime-power coefficients; the limit can vanish, in particular at the positive even cyclotomic exponents.

For general \(X\), (6)–(8) are statements on completed coefficient series and their ray characters. The preceding note constructs the nearly overconvergent lift of their first derivative on its specified positive-density set. An eigencurve or a global reciprocity law for the entire varying anticyclotomic induction is not needed for (7). The nonzero central value of the constant summand in (8) leaves the first derivative of the *moving* summand undetermined. In particular it has not yet given infinitely many primes with nonzero physical \({\cal N}'_{ij}(0)\).


---

## 同号补篇：从任一存活固定旁角色恢复完整原级数

以下保留经根及两peer全文独审的原证明（源稿提交 9f30e114f5b2f90ff6b77c2c9df23cd8b4ff4faa，blob be03ff1fe697b7c0f2e68789c39fff6ddb534451）。

# Recovering the original signed series from one fixed companion toric character

Fix either mixed row of the [full weight-two shell](../notes/2026-12-08-the-fixed-toric-factor-of-every-ray-frequency-and-the-full-wild-weight-two-shell.md). Write \(B=K+jK,\ j^2=-1,\ K=\mathbf Q(\sqrt{-3})\), \(\mathcal O=\mathcal O_K+j\mathcal O_K\), \(f=f^B_{75}\) for the particular quaternionic function of this row, and \(\Omega\) for its right old torus character inverted. Its left finite torus Fourier coefficients are indexed by \(\Lambda=\chi\chi'\) in ideal notation. The complete old row can be replaced by any one of its surviving \(\Lambda\)-parts after a fixed tame Hecke projection. The multiplier in this replacement is a strictly positive algebraic number independent of the study prime and of the wild parameter.

## A finite class space and the old type

Enlarge a fixed principal congruence at \(2,3,5\) to see the two given functions, their local compact translates below, and the toric character values. Work with trivial central character and weight zero at infinity. Denote by \(H\) the product of the images of the three old maximal compact groups \(\mathcal O_{B,\ell}^\times\) modulo the local centers. At 3 one may enlarge the old factor to \(B_3^\times/\mathbf Q_3^\times\), which is compact because \(B_3\) is division. Write \(H'\) for the resulting product. Then \(H'/H\) has order two. It is represented by the old components of the rational element \(\delta=\sqrt{-3}\), of reduced norm three. This element is an old unit at 2 and 5 and a unit in every good spherical compact. Its action at infinity is trivial. The old field torus \(K_\ell^\times/\mathbf Q_\ell^\times\) is entirely in \(H'_\ell\) at each old place, including the class of the ramified uniformizer.

Up to the common finite level, the definite class set is \(\Gamma\backslash H=\Gamma'\backslash H'\), where \(\Gamma\) is the projective image of \(\mathcal O^\times=\mu_6\cup j\mu_6\), and \(\Gamma'=\langle\Gamma,\delta_{\rm old}\rangle\). To see this, the principal right ideal property of \(\mathcal O\) gives the first presentation on absorbing all good spherical factors. A rational stabilizer of the integral class is a unit after rational-central rescaling: even determinant valuations at each place can be cleared by a rational scalar, and a rational element locally integral of everywhere unit norm has norm one. With the larger group at 3, the remaining norm after rescaling can also be 3. The division order has one maximal ideal generated by \(\delta\); removing this factor gives a unit of \(\mathcal O\). Finally \(\delta\) normalizes \(\Gamma\), fixing \(\mu_6\) and taking \(j\) to \(-j\). This gives the second presentation and the same probability measure on the class set. In making it a finite set choose a sufficiently deep normal congruence kernel stable under \(H'\). It may be intersected with its \(\delta\)-conjugate; all choices remain fixed.

Let \(V\) be the fixed-level, good-spherical part of the Jacquet–Langlands representation of \(E_{75}\) on this class set. Multiplicity one identifies it with the corresponding tensor product of local spaces in a single automorphic copy. The actual vector \(v\) has right-character \(\Omega^{-1}\) for the product of the three full compact old field tori; the other local factors are on the prescribed one-dimensional lines. The space of vectors of that character in \(V\) has dimension one, by local toric multiplicity one at each old place. Since \(H'\) is compact, the span of the \(H'\)-translates of \(v\) is an irreducible representation \(\tau\) and \(\tau\) occurs in \(V\) once. Indeed decompose \(V\) under \(H'\); if two irreducible constituents, counted with multiplicity, carried the displayed character, the dimension of its simultaneous torus eigenspace would be at least two. This argument uses the full local torus, in particular its uniformizer at 3. It works for the second dyadic row as well as the first, although their local test vectors differ.

In a unitary model for \(\tau\) write the restriction of the actual function as \(f(g)=\langle\tau(g)v,w\rangle\), \(g\in H'\), choosing the Hermitian form linear in the first variable. The evaluation vector \(w\) is \(\Gamma'\)-invariant. The one-dimensionality just proved also shows that the values of \(f\), up to a common scalar, are algebraic: they solve the finite class-space eigenvalue equations, the spherical traces of \(E_{75}\), and the old torus character conditions, all over \(\overline{\mathbf Q}\). Finitely many of these equations cut out the same line. The normalization of the signed construction has a nonzero algebraic even-sphere entry at some study prime and some finite layer, since the original mixed toric evaluations are nonzero at some primitive character. That value evaluates the same function at a point of the finite class space. It fixes its common scalar algebraically. Alternatively all the ratios of norms below are unchanged by that scalar and can be computed on the algebraic line. The coefficient field may be enlarged once. The rational-linear table projection in the earlier construction may thus fix this algebraic normalization throughout. [The full transfer and its nonzero primitive periods](../notes/2026-12-08-the-mixed-signed-gross-period-in-the-true-quaternionic-transfer-of-the-rational-curve-with-coefficient-75.md), [the second ordered transfer and its away-from-2 line](../notes/2026-12-08-the-two-original-signed-derivatives-on-a-single-dyadic-ball-in-the-transfer-of-the-curve-with-coefficient-75.md).

## Projection of the left period

Let \(F_\Lambda(b)\) be the simultaneous-coordinate projection (4) of the preceding note, including its minus sign, for \(b=x+jy\) of old unit norm. It is zero when the old norm is a nonunit. Let \(w_\Lambda\) be the corresponding compact unit-torus projection of \(w\): equivalently define it by the identity
\[
                F_\Lambda(b)=-\langle \tau(\bar b_{\rm old})v,w_\Lambda\rangle .
\]
This is an ordinary orthogonal character projector for probability Haar, since the variable in (4) acts on the left of \(\bar b\) and the finite character is unitary. In particular \(\langle w,w_\Lambda\rangle=\|w_\Lambda\|^2\). The use of the adjoint in the Hermitian pairing may be bypassed by taking the defining integral literally. Whenever a frequency survives in the full old expansion at this \(\Lambda\), \(w_\Lambda\ne0\). Also \(w_\Lambda\) is \(\delta\)-invariant: \(\delta\) is in the same old field torus as the units used in its projection and fixes \(w\).

In the full wild theta series replace \(w_\Lambda\) by \(w_\Lambda^\Gamma=|\Gamma|^{-1}\sum_{u\in\Gamma}\tau(u)w_\Lambda\). This does not change a single q-coefficient for any \(X=1+T\). Multiplication of \(b\) on the right by an order unit permutes the summed generators at fixed norm. For \(u\in\mu_6\) it leaves \(y/x\) unchanged, and for \(u=j\) the slope becomes \(-1/\overline{(y/x)}\). In the latter case the ratio of the slope to its conjugate is exactly unchanged. In both cases the weight \(X^{\sigma(x)-\sigma(y)}\), the two \(p\)-unit conditions, and the old-norm support are preserved. With the bars on quaternion products this generator average is precisely the indicated left average on the evaluation vector. As \(\delta\) normalizes \(\Gamma\), \(w_\Lambda^\Gamma\) is fixed by \(\Gamma'\). Therefore
\[
                 f_\Lambda(g)=\langle\tau(g)v,w_\Lambda^\Gamma\rangle
\]
is an actual function on the same global class set \(\Gamma'\backslash H'\) at the same fixed level, spherical at all good primes. In general it need not already be in \(V\).

Choose a fixed good-Hecke projector \(P_{75}\) onto \(V\) in this finite-dimensional space. It can be taken to be a polynomial with rational coefficients in the operators \(T_\ell\) for finitely many good rational primes. Indeed these operators are commuting self-adjoint integral correspondences with trivial central character. The eigensystem of \(E_{75}\) separates its representation from every other one by strong multiplicity one. For each other system choose a distinct trace; interpolation on the resulting finite set of systems gives the orthogonal projector and Galois invariance gives rational coefficients. This works also for the one-dimensional quaternionic characters. Exclude from the study primes the finitely many \(\ell\) and any coefficient denominators.

On functions on \(\Gamma'\backslash H'\), with normalized Haar, one has exactly
\[
        P_{75} f_\Lambda=c_\Lambda f,\qquad
                      c_\Lambda=\frac{\|w_\Lambda\|^2}{\|w\|^2}>0
                            \quad(w_\Lambda\ne0).                   \tag{1}
\]
In fact \(P_{75}\) commutes with the right action of \(H'\), and the \(\tau\)-part of its image has multiplicity one. Inner products against the full set of matrix coefficients \(g\mapsto\langle\tau(g)v',w\rangle\), \(v'\in\tau\), give (1) by Schur orthogonality: the factor on the evaluation-vector side is \(\langle w,w_\Lambda^\Gamma\rangle=\langle w,w_\Lambda\rangle=\|w_\Lambda\|^2\). All inner products may be taken on \(H'\) because these functions descend. Other \(H'\)-types are orthogonal. The norm ratio is algebraic by the finite algebraic model with its averaged invariant Hermitian metric. For fixed old data it is a unit at all sufficiently large study primes. Here positivity is an assertion at the chosen complex embedding, and is used solely for nonvanishing.

## Intertwining on the original variable shells

Define \({\cal B}_u(X;q)\) by (6) of the preceding note for any function \(u\) on the finite class set, with \(W=-u(\bar b_{\rm old})\) on old-unit norm and zero elsewhere. In particular \({\cal B}_{f_\Lambda}\) is the individual companion series just obtained from (4), including all of its true old strata. On q-expansions use the fixed polynomial \(P^{\,q}_{75}\) with each \(T_\ell\) acting by its weight-two rule \(a_n\mapsto a_{\ell n}+\ell a_{n/\ell}\). Every row has trivial combined tame diamond: the two simultaneous inducing characters give \(\chi\chi'=\Lambda\) anticyclotomic, and the two copies of the quadratic field character in their induced determinants cancel. The angular twists are trivial on rational scalars. At finite wild \(X\) this is the actual modular Hecke operator on the classical product. At arbitrary \(X\) it defines the same fixed linear operation on formal q-expansions.

For fixed \(n\), uniformly on each closed subdisk within \(|T|<1\), one has
\[
 (-p)^{-m}[q^{p^{2m}n}]
     \big(P^{\,q}_{75}{\cal B}_{u}(X;q)-{\cal B}_{P_{75}u}(X;q)\big)
                                    \longrightarrow 0.             \tag{2}
\]
Here one may use (2) for the trivial combined-diamond rows just described; the proof only requires the displayed coefficient rule. In the coefficient of norm \(p^{2m+a}n_0\), replace \(X^{\sigma(x)-\sigma(y)}\) by \(X^s\) at its distance-\(2m\) ancestor. The error divided by \(p^m\) tends uniformly to zero as in (7) of the preceding note. The twelve generators of each ideal have common ancestor, and the sum of all ideals away from \(p\) is the **operator** \(T_{n_0}\) on \(u\) evaluated at the \(p\)-vertex; no eigensystem is required at this step. The stable ancestor makes the local \(p\)-descendants commute with every away-from-\(p\) operation. Since
\[
                    T_\ell T_{n_0}=T_{\ell n_0}+\ell T_{n_0/\ell}
\]
with the usual zero convention, this gives (2) for each \(T_\ell\), including repeated prime powers in \(n_0\). For a fixed polynomial the number and sizes of the additional coefficient indices are bounded independently of \(m\), so the same estimate proves (2) for the polynomial. Coefficients at norms divisible by an old prime vanish throughout. This argument does not require the different angular labels at finite \(m\) to agree after arbitrary quaternion translations.

Combining (1), (2) and the preceding analytic shell formula gives for every surviving \(\Lambda\)
\[
 \boxed{\displaystyle
 \lim_{m\to\infty}(-p)^{-m}U^{2m}P^{\,q}_{75}{\cal B}_{f_\Lambda}(X;q)
   =-\frac{12c_\Lambda}{p}\,D_p^+(X)\,{\cal N}_{ij}(T)\,
                                                      f_{75}^{[M]}.} \tag{3}
\]
The convergence is coefficientwise uniformly on closed subdisks. Consequently the full first derivative of \(P^{\,q}_{75}{\cal B}_{f_\Lambda}\) after the logarithmic normalization has \(U^2=-p\) projection \(24c_\Lambda(\log_p\gamma/p){\cal N}_{ij}'(0)f_{75}^{[M]}\) on the positive-density set of the nearly overconvergent realization. This follows by differentiating (3), or by applying its ancestor argument to the logarithm and then using the finite-slope argument. In particular different complementary \(\Lambda\)'s cannot cancel an additional first-order contribution: each individual surviving \(\Lambda\) already has precisely the physical signed derivative up to the fixed nonzero factor (1). This does not assert that the derivative itself is nonzero.

For a fixed such \(\Lambda\), equations (3) of the preceding note prescribe both \(\chi\chi'\) and \(\chi(\chi')^c\). Therefore any two surviving pairs with this \(\Lambda\) differ by mutually inverse twists \((\nu,\nu^{-1})\), with \(\nu=\nu^c\). This invariant finite character of \(G_K\) extends to a finite character of \(G_{\mathbf Q}\): extend it on the coset of complex conjugation using \(c^2=1\) and invariance; the two choices differ by \(\epsilon_K\). By abelian class field theory it is a Dirichlet character, unramified away from the old primes. Thus the pairs, with their actual old translates and exclusions, have the same triple-product Galois representation after cancellation of these two Dirichlet twists. Its constant dihedral summand has the nonzero central value proved by (4)–(5) of the preceding note. The remaining summand at the origin contains the specified rank-two curve and its rank-zero reference. A formula detecting a nonzero derivative on this particular summand for infinitely many primes is still needed.


---

## 同号补篇：逐个旧频率与一个固定原始 theta 乘积的恢复公式

以下保留全部原证明（源稿提交 c5033ef1a6c7bbea357526c87a908a63b831702c，blob a5b06208daad78a160f937bcd48cba18f9056f27；根及两peer独审通过）。

# Every nonzero individual old Fourier coefficient recovers the full physical signed series

Fix either of the two ordered tables \(W(x,y)\) for \((225,25)\) and \((-1800,-200)\) in the [finite ray-frequency decomposition](../notes/2026-12-08-the-fixed-toric-factor-of-every-ray-frequency-and-the-full-wild-weight-two-shell.md). Let \(f=f_{75}^B\), \(\Omega\), \(H\subset H'\), \(\Gamma\subset\Gamma'\) and \(P_{75}\) have their normalizations in [the single companion projection](../notes/2026-12-08-recovering-the-original-signed-series-from-one-fixed-companion-toric-character.md). We use its algebraic model and one complex embedding for the inner products below. Enlarge its fixed field to contain all finite character values. This note identifies the coefficient for each pair of old characters on each individual pair of gcd strata. It also isolates a single product of primitive CM forms at two fixed degeneracy indices.

Let \(\mathscr O=\prod_{\ell\mid M}(\mathcal O_{K,\ell}+j\mathcal O_{K,\ell})\) with its probability additive Haar measure \(dz\), and let \(D\) be its subset of old-unit reduced norm. Thus for \(z=x+jy\) we have \(W(z)=-f(\bar z)\) on \(D\), and \(W=0\) on its complement. The old table is defined on a fixed finite congruence quotient. Integrals may all be computed by counts on a sufficiently deep fixed quotient. Both coordinates in this note are ordered. There is no interchange of the coordinates in forming the finite Fourier coefficient.

## The single stratum as a genuine definite class function

Let \(S\) be the product of two exact gcd strata from the decomposition. Write \(x=a u,\ y=b v\) with generators of the gcd ideals of the shape \(2^h\delta^k5^\ell\), \(\delta=\sqrt{-3}\). The residues of \(u,v\) run independently through the units modulo the two remaining old ideals, with the uniform measures. Given a pair of old finite characters trivial on the global units, put
\[
 h(z)=\mathbf1_S(z)\chi(u)\chi'(v),\qquad
 A_h=\frac{1}{\operatorname{vol}(S)}\int_{\mathscr O}W(z)\overline{h(z)}\,dz .
                                                                    \tag{1}
\]
These are the actual coefficients prior to introducing the restriction to \(p\)-units at the study prime. Throughout suppose \(A_h\ne0\). In the residue notation of the decomposition, left multiplication \(z\mapsto t z\) by old field units sends \((x,y)\mapsto(tx,\bar t y)\). Accordingly
\[
          h(tz)=\chi(t)\chi'(\bar t)h(z)
                        =\Omega_{\rm old}(\bar t)^{-1}h(z).         \tag{2}
\]
Indeed the first multiplier is a character and the coefficient integral against \(W(tz)=\Omega_{\rm old}(\bar t)^{-1}W(z)\) is nonzero. In particular \(h\) is invariant under multiplication by central old rational units. Extend it by zero when necessary to a function on the whole additive order.

Restrict \(-h(z)\) to \(z\in D\) and use the argument \(g=\bar z\) to regard it as a function on \(H\). Taking the quotient by central units makes this well-defined by (2). Average that function on the left over \(\Gamma\), obtaining a function \(u_h\) on \(\Gamma\backslash H\). The corresponding operation on \(h\) averages the changes of variable \(z\mapsto z\epsilon\) by order units. This leaves the wild theta series of \(\mathbf1_D h\) unchanged at every coefficient. For \(\epsilon\in\mu_6\) the slope \(y/x\) is unchanged, and for \(\epsilon=j\) it becomes \(-1/\overline{y/x}\). Thus \(l(y)-l(x)\), both \(p\)-unit restrictions and \(X^{\sigma(x)-\sigma(y)}\) all survive this averaging. Here \(\sigma(x)=\log_p(x/\bar x)/(2\log_p\gamma)\) and \(\gamma\) is the specified anticyclotomic generator. The right character (2) of \(u_h\) is unchanged by a left average.

The full ramified torus at 3 also acts with its required character. For this it is important to use the global \(\delta\) and its components at all old primes. Conjugation by \(\delta\) acts by \((x,y)\mapsto (x,-y)\), so preserves \(h\) by \(\chi'((-1))=1\). It normalizes the group of order units. Thus \(u_h\) is invariant under conjugation by \(\delta_{\rm old}\). On extending from \(\Gamma\backslash H\) to \(\Gamma'\backslash H'\) by left \(\delta_{\rm old}\)-invariance, this implies right invariance under that same element. The required product \(\Omega_{\rm old}(\delta_{\rm old})\) is one: \(\delta\) is principal, the infinity character is trivial, and at every other prime \(\delta\) is an unramified unit. Equation (2) has already specified all unit components, in particular those at 2 and 5. Consequently it fixes the individual eigencharacter on the local uniformizer at 3 as well. These arguments apply to either dyadic row, without interchanging the two characters there.

It follows from \(H'\)-equivariance that \(P_{75}u_h\) lies on the specified full right torus line in the \(\pi_{75}\)-space, hence is proportional to \(f\). At the good places both vectors are spherical and at infinity they have weight zero. At each of \(2,3,5\) local toric multiplicity one gives dimension at most one with the full right character, while \(f\) shows that the dimension is one. Choose a single normal congruence kernel on \(H'\) for the finitely many \(h\)'s. The fixed rational polynomial in good Hecke operators realizing \(P_{75}\) may be chosen on this enlarged finite class space.

## The multiplier with every old norm condition retained

Haar probability on \(H\) is the pushforward of \(\mathbf1_D\,dz/\operatorname{vol}(D)\). Indeed left or right multiplication by a local order unit acts by an additive automorphism of the integral quaternion lattice with determinant a unit; the restriction to \(D\) is invariant. Conjugation \(z\mapsto\bar z\) preserves it. The quotient class space has this same probability law. Since \(f\) is already invariant under the left order units, averaging in the inner product against \(f\) can be omitted. With Hermitian product linear in its first variable, (1) gives
\[
 \langle u_h,f\rangle
    =\frac1{\operatorname{vol}(D)}\int_D h(z)\overline{W(z)}\,dz
    =\frac{\operatorname{vol}(S)}{\operatorname{vol}(D)}\overline{A_h}.
\]
Orthogonal projection to the right eigenspace therefore gives the explicit equality
\[
 P_{75}(A_h u_h)=c_h f,\qquad
 c_h=\frac{\operatorname{vol}(S)|A_h|^2}
              {\int_{\mathscr O}|W(z)|^2\,dz}>0 .                 \tag{3}
\]
This is a fixed nonzero algebraic number. All its defining volumes are rational and all the inner products are finite sums. The conjugations in (1)–(3) are in the fixed complex model, prior to the chosen physical embedding. In particular \(c_h\) is a unit at all sufficiently large study primes. This formula does not require the separate \(h\)'s to be orthogonal after restriction to \(D\). At 5 the reduced norm of two unit coordinates can be a nonunit; the extension of \(W\) by zero is precisely what gives the second equality in the inner-product formula.

Let \(\mathrm{dep}_M\) on an output \(q\)-series keep just the indices prime to \(M\), equivalently apply \(\prod_{\ell\mid M}(1-V_\ell U_\ell)\). Let \({\cal B}_h\) denote the full angular sum with coefficient \(h\), including the individual \(p\)-unit restrictions. Then
\[
 \mathrm{dep}_M{\cal B}_h={\cal B}_{u_h},\qquad
 \lim_{m\to\infty}(-p)^{-m} U^{2m}P_{75}^{\,q}
         \mathrm{dep}_M\big(A_h{\cal B}_h(X;q)\big)
  =-\frac{12}{p}c_h D_p^+(X)\,{\cal N}_{ij}(X-1)\,f_{75}^{[M]} . \tag{4}
\]
The first equality is coefficientwise, since \(n=Nx+Ny=\operatorname{nrd}z\). The second is the single-companion note's general ancestor intertwining, valid for every class function on this finite class set, followed by (3). Its convergence is uniform coefficientwise on every closed subdisk of \(|X-1|<1\). The old output restriction cannot in general be removed for a single basis element. The fixed good Hecke polynomial and \(U_p\) preserve this restriction because their primes are outside \(M\). This also shows that any one nonzero actual frequency on any one pair of old strata suffices. Its two unary forms are cuspidal by the fixed toric-factor theorem.

## Two fixed primitive theta degeneracies

For a primitive ideal character define
\[
 G_\chi(X;q)=\sum_{(\mathfrak a,p\mathfrak f_\chi)=1}
           \chi(\mathfrak a)X^{\sigma(a)}q^{N\mathfrak a},
                         \qquad (a)=\mathfrak a .
\]
The sum is over nonzero integral ideals, and the angular coordinate is independent of the generator. With the previously specified old operators \(P_{\chi,a}\) and \(P_{\chi',b}\) one has
\[
 {\cal B}_h(X;q)=36\,(P_{\chi,a}G_\chi(X;q))\,
                        (P_{\chi',b}G_{\chi'}(X^{-1};q)).          \tag{5}
\]
Every removed old Euler factor has the form \(1-\chi(\mathfrak l)V_{N\mathfrak l}\); each generator of the relevant prime ideals has zero angular logarithm. Expand the two finite operators in (5). Each resulting term, including its constant coefficient and the factor \(36\) when desired, is a product of two individually \(p\)-depleted primitive theta series with fixed dilations \(V_{Nd_1},V_{Nd_2}\). For each such term the preceding descent to the class space still applies after the output restriction. More explicitly its array, without fixed scalars, is the product of the two divisibility conditions \(d_i\mid x_i\), of the two primitive restrictions \((x_i/d_i,\mathfrak f_{\chi_i})=1\), and of \(\chi_1(x/d_1)\chi_2(y/d_2)\) on these domains. Each factor is a function modulo a fixed old modulus, including when an old nonconductor prime divides \(x_i/d_i\). It obeys (2), is invariant under the same \(\delta\)-conjugation, and all \(d_i\) have zero angular logarithm. Hence the \(\Gamma\)-averaged array gives, after \(P_{75}\), a fixed scalar multiple of \(f\). One may compute the multiplier for an array \(k\) including its own scalar by
\[
               \frac{\int_D k(z)\overline{W(z)}\,dz}
                    {\int_D|W(z)|^2\,dz}.                         \tag{6}
\]
Individual multipliers after expanding the two Euler polynomials need not be positive. Their sum, with \(A_h\) and the same generator normalizations throughout, is (3) by linearity. Thus at least one single pair of dilations for this fixed pair of primitive characters has nonzero multiplier. A pair can be selected by the finite old calculation (6), independently of \(p\). The positive result (3) is stronger when keeping the original full Euler operators intact.

On the set of primes allowing the genuine fixed-weight logarithmic realization, differentiating (4) gives the nearly overconvergent finite-slope identity for the ordered difference \(G_\chi H_{\chi'}-H_\chi G_{\chi'}\) with the same old operations: its projected \(U^2=-p\) term is \(24c_h(\log_p\gamma/p)\mathcal N_{ij}'(0)f_{75}^{[M]}\) if the original coefficient \(A_h\) and the full two operators of (5) are retained. A single primitive dilation with nonzero multiplier gives the same formula with its multiplier from (6). The fixed nonzero factors remove cancellations between different old frequencies as an independent obstruction. A proof that a physical derivative is nonzero for infinitely many study primes remains open.
