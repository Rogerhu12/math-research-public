# R2119 — Counting the attained tame types in simultaneous level lowering at all pole orders

Let \(E/\mathbf Q\) be non-CM, with nonintegral \(J=j(E)\). For its genuine positive contacts put
\[
 U=\prod_{\substack{q\ge5,\ v_qJ>0\\3\nmid v_qJ}}q,\qquad
 R=\prod_{\substack{q\ge5,\ v_q(J-1728)>0\\2\nmid v_q(J-1728)}}q,\qquad S=UR .
\]
The two factors are squarefree and coprime. There is no restriction on the primes or valuations in the denominator of \(J\). Consider any nonempty finite set of actual exceptional primes \(p>37\) of \(E\), of quotient characters \(\chi_p\), and arbitrary attained nonsplit Cartan depths \(p^{h_p}\). Write \(P=\prod_p p^{h_p}\), \(P_\chi=\prod_{\chi_p=\chi}p^{h_p}\), and
\[
             a_p=\min_{v_qJ<0}v_p(-v_qJ)\ge h_p,\qquad G=\prod_p p^{a_p}.
\]
The minimum is over all original poles, including those of very deep order. The observations and finite local levels below are those of the original curve and apply also when \(p\mid S\).

There exists one observed positive integer \(C\) with
\[
 \log C\ \ll\ \log(2S)\prod_{q\mid S}(q+\epsilon_q),\qquad
 \epsilon_q=\begin{cases}-1&q=-1\bmod e_q,\\+1&q=1\bmod e_q,\end{cases}         \tag{1}
\]
where \(e_q=3,4,6\) are the tame inertia orders of the single normalized curve below. The choices \(e=3,6\) give the same sign for an odd \(q\). There is an effective absolute implied constant. If \(M=G/\gcd(G,C)>1\), one integral-invariant rational elliptic companion \(A\) at the genuine potential-good conductor realizes \(E_0[M]\simeq A[M]\), including all the surviving original quotient fields and depths.

In particular, for all \(U,R>1\) and all \(\varepsilon>0\),
\[
 \boxed{\quad \log P\ll\log(2S)\prod_{q\mid S}(q+\epsilon_q)
                     \ll_\varepsilon (UR)^{1+\varepsilon} .\quad}    \tag{2}
\]
For arbitrary \(U,R\), allowing either or both to be one, if \(\chi_{\rm max}\) is any attained character for which \(P_\chi\) is largest,
\[
            \log(P/P_{\chi_{\rm max}})
                   \ll\log(2S)\prod_{q\mid S}(q+\epsilon_q).         \tag{3}
\]
If \(U>1\), (3) holds with \(P_{\chi_{\rm max}}\) replaced by the product over the specific quadratic field \(\mathbf Q(\sqrt{-3})\), interpreted as one when absent. The same holds with \(\mathbf Q(i)\) when \(R\) contains two primes or a prime outside \(\{7,11,19,43,67,163\}\). The exclusions and bounds are simultaneous for arbitrary finite sets and hence for all the original primes. The right side of (2) is at most \(O(S\log(2S)\prod_{q\mid S}(1+1/q))\); the displayed \(\varepsilon\)-bound needs only the elementary divisor bound.

The starting separation argument in [R2118, two positive contact supports and one observed Hecke loss, §§6–8](./R2118-the-two-positive-contact-supports-and-one-observed-Hecke-loss.md) counts a space of dimension on the scale of \(S^2\). The improvement comes from the actual local types on the whole characteristic-zero spectrum of each integral deformation order. Just using their conductor exponents would not give (1).

## 1. An explicit common list of local types

Set \(B=2^8 3^5,\ L=BS^2\). Use the one twist \(E_0\) of the cited result: good outside \(6S\) and the genuine poles, multiplicative at every pole, and at each \(q\mid S\) of tame potentially good inertia order \(e_q\in\{3,4,6\}\). Write \(N_{\rm pg}\mid L\) for its actual potential-good part of the conductor. Each \(q\mid S\) has exponent two. The minimal finite-level point and faithful integral Hecke realizations for every \(p^{a_p}\) are given in [R2118, one lower elliptic curve for the original finite representations, §§2, 8–10](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md). We specify the precise local feature of that input used here.

For \(q\mid S,\ q\ne p\), reduction modulo \(p\) is an isomorphism on the original finite inertia image since \(p>37\). The minimal lift condition for the point with all Tate poles removed requires reduction to be an isomorphism on its whole lifted finite inertia. Thus every characteristic-zero component of that minimal algebra has, after undoing the common auxiliary Teichmüller twist, the same unordered pair of inertia characters as \(E_0\). Elementwise this can be checked on a generator of the tame cyclic quotient, since the two prime-to-\(p\) eigenvalues are their unique Teichmüller lifts; the kernels are the same on \(I_q\). At \(q=p\mid S\) the component is potentially Barsotti–Tate of the specific characteristic-zero type used in §9 of the cited proof (the actual tame type of \(E_0\), after its auxiliary twist is removed). That fixed-type input is needed at \(p\); prime-to-\(p\) Tate-module reduction there would not establish it. At every original pole the components are unramified since the point has \(\Sigma(p)=\varnothing\). The characteristic-zero newforms all have weight two, trivial character, and levels dividing \(L\). There is no unrestricted factor at an original pole.

For each \(q\mid S\) the unordered pair is \(\{\eta_q,\eta_q^{-1}\}\), where \(\eta_q\) has order \(e_q\). The two characters are distinct. A change of embedding of all algebraic numbers fixes this unordered pair since the primitive powers of a character of exact order 3, 4 or 6 are the character and its inverse. Thus the full list \(\mathcal F\) of normalized embedded trivial-nebentypus newforms at levels dividing \(L\) with these particular tame types at **every** \(q\mid S\) is Galois stable. Count each system just once, without degeneracy multiplicities. One may allow all the levels at 2 and 3 dividing \(B\); this costs an absolute constant below. The list contains the components from every residual characteristic-\(p\) problem simultaneously. This argument uses no shared choice of a \(p\)-adic embedding at different \(p\)'s.

Here are the finite representations used in counting this list. Put \(G_q=\mathrm{GL}_2(\mathbf F_q)\), \(T_q\) its diagonal torus, \(K_q(1)=\ker(\mathrm{GL}_2(\mathbf Z_q)\to G_q)\). For each \(f\in\mathcal F\), the finite \(G_q\)-representation of \(K_q(1)\)-invariants in its local representation is one fixed \(V_q\), as follows.

* If \(q=1\bmod e_q\), the distinct inertia lines are Frobenius-stable, giving a principal series with two level-one characters whose unit restrictions are \(\eta_q,\eta_q^{-1}\) via reciprocity. Restriction of the induced model to \(\mathrm{GL}_2(\mathbf Z_q)\) and then \(K_q(1)\)-invariants gives exactly the finite induction of these two characters from the Borel of \(G_q\), of dimension \(q+1\). This calculation uses Iwasawa decomposition; the unramified parts disappear on the maximal compact.
* If \(q=-1\bmod e_q\), Frobenius interchanges the lines. The resulting depth-zero supercuspidal has \(K_q(1)\)-invariants the finite cuspidal representation attached to the character of \(\mathbf F_{q^2}^\times\) extending this inertia datum under reciprocity, up to residue Frobenius. Equivalently use the unit restriction of the Weil character of the unramified quadratic extension. It has dimension \(q-1\). In the usual compact induction from the inflated finite cuspidal type extended to the center times the maximal compact, the noncentral Cartan-decomposition cosets would require a nonzero finite unipotent invariant and contribute nothing to \(K_q(1)\)-invariants.
  
In both cases the center acts trivially. The inertial type descriptions, including the exact unit characters, are in Caraiani–Emerton–Gee–Savitt, [*Components of moduli stacks of two-dimensional Galois representations*, §1.4](https://www.ma.imperial.ac.uk/~tsg/Index_files/cegsC.pdf#page=6). For the characteristic-zero local compatibility see Carayol as formulated by Loeffler–Weinstein, [*On the computation of local components of a newform*, §1](https://math.stanford.edu/~conrad/JLseminar/refs/LW.pdf). The finite models are given in Mercuri–Schoof, [*Modular forms invariant under non-split Cartan subgroups*, §§2–6](https://reneschoof.github.io/mcom3503.pdf#page=4).

The \(T_q\)-fixed line in \(V_q\) is one dimensional. For the principal series the torus orbits on \(\mathbf P^1(\mathbf F_q)\) consist of \(0,\infty,\mathbf F_q^\times\). The first two have nontrivial diagonal stabilizer character, and the third has only the center as stabilizer. For a finite cuspidal, restriction to upper unipotents has each nontrivial additive frequency once and no trivial frequency; the torus is transitive on the nontrivial frequencies and the center acts trivially. These facts compute the fixed dimension without assuming irreducibility after restriction to \(\mathrm{SL}_2(\mathbf F_q)\).

## 2. A bound for the number of embedded eigenforms

Put \(W=\bigotimes_{q\mid S}V_q\) and choose \(v\in W\) the tensor of nonzero vectors in the \(T_q\)-fixed lines. Let \(\Gamma_b=\Gamma(B)\subset\mathrm{SL}_2(\mathbf Z)\), and \(\Gamma'=\Gamma(BS)\). They are torsion free. Since \((B,S)=1\), reduction of \(\Gamma_b\) at \(S\) induces
\[
      \Gamma_b/\Gamma'\simeq H_S=\prod_{q\mid S}\mathrm{SL}_2(\mathbf F_q).
\]
For \(S=1\), \(W\) is the trivial representation. There is an injection of the vector space with basis \(\mathcal F\) into
\[
         \operatorname{Hom}_{H_S}\big(W,H^1(\Gamma',\mathbf C)\big).
                                                                    \tag{4}
\]
Here \(W\) is restricted to \(H_S\); no assertion of irreducibility after that restriction is made.

To construct (4), start with the actual normalized newvector of \(f\). The differential \(g_f(z)\,dz=f(z/S)\,dz\) is invariant under \(\Gamma'\): conjugation by \(\operatorname{diag}(1,S)\) divides the upper-right matrix entry by \(S\) and multiplies the lower-left entry by \(S\). At \(q\mid S\) the preimage of the split diagonal group conjugates into \(K_0(q^2)\); the normalized newvector is fixed there since the nebentypus is trivial. Thus after the translation giving \(g_f\) its local vector is in the unique \(T_q\)-fixed line above. Local diagonal factors from \(S/q\) are units and do not change that line. At \(2,3\) it is sufficient to retain full congruence of level \(B\), so the available bad newvectors are all allowed.

The adelic local orbit under \(\prod G_q\) of this vector realizes \(W\) tensored with fixed vectors at the other places. Map the abstract \(v\) to this particular vector, with the scalar chosen so that its classical connected coordinate is \(g_f\). Projection of the orbit to the chosen complex component gives an \(H_S\)-equivariant map into the holomorphic differentials at \(\Gamma'\), since \(\Gamma_b\) preserves that component; determinant-one matrices on the finite factors are realized by the quotient \(\Gamma_b/\Gamma'\). If one uses a right finite-group action, take inverses in the map to left representations throughout. Weight-two cuspidal differentials on the compact curve inject into \(H^1(\Gamma',\mathbf C)\): first use complex de Rham cohomology on the compactification and then restriction to the noncompact curve (removing finitely many points preserves injectivity in degree one). The resulting map sends \(v\) to the nonzero class of \(f(z/S)\,dz\).

The classes obtained by evaluating at \(v\) for different embedded \(f\)'s are linearly independent. Indeed the corresponding normalized newforms, all viewed at common level \(L\), are independent: distinct systems have distinct Hecke characters outside the primes of \(L\) by strong multiplicity one. Scaling \(z\mapsto z/S\) preserves their independence and the differential-to-cohomology map is injective. This proves (4), including when only some constituents of \(W|_{H_S}\) survive projection to one component. Nothing is divided by the dimensions of any irreducible summands.

Use the inflation–restriction sequence for \(\Gamma'\triangleleft\Gamma_b\) with coefficient module \(W^\vee\). Its finite quotient \(H_S\) is in characteristic zero, so degrees one and two of its cohomology vanish by averaging. Since \(\Gamma'\) acts trivially on the coefficients, it follows that
\[
 \operatorname{Hom}_{H_S}\big(W,H^1(\Gamma',\mathbf C)\big)
       \simeq H^1(\Gamma_b,W^\vee).
\]
The latter has dimension at most \(d_b\dim W\), where \(d_b\) is the size of any fixed finite generating set for \(\Gamma(B)\), since a one-cocycle is determined by its values on the generators. An effective absolute choice is \(d_b=1+2[\mathrm{SL}_2(\mathbf Z):\Gamma(B)]\) by Schreier's bound. Consequently
\[
                      b=\#\mathcal F\le d_b\prod_{q\mid S}(q+\epsilon_q).
                                                                    \tag{5}
\]
All embeddings were counted. In particular (5) is already a bound on the sum of the degrees of the relevant coefficient fields.

## 3. Spending the smaller list once, at every original prime and depth

We recall the short separation and observation construction so that (1) can be used without an assumption on residual primes inside the test interval. There is an absolute polynomial bound \(Y=(2L)^{O(1)}\) such that every pair of distinct embedded newforms in \(\mathcal F\) differs at three distinct prime coordinates \(r\le Y,\ r\nmid L\). To see this, deplete all Fourier coefficients at multiples of primes dividing \(L\) by the operators \(1-V_rU_r\) after raising to level \(L\). This takes the level to a divisor of \(L\operatorname{rad} L\). After each of two newly found differing good primes \(s\), deplete its multiples by \(1-a_s(f)V_s+sV_s^2\). The level increases by at most \(s^2\). Strong multiplicity one keeps the depleted difference nonzero; the weight-two valence bound yields a difference in its first \(O(n\prod_{r\mid n}(1+1/r))\) coefficients at the new level \(n\), and good-prime multiplicativity gives a differing prime there. Three repetitions produce the asserted polynomial bound, as calculated explicitly in the cited R2118 §7.

At each such probe use the original elliptic integer \(t_r=a_r(E_0)\) if good, and the signed \(t_r=\pm(r+1)\) if multiplicative. At most one individual embedded eigenform has at most one mismatch with these observations; it is rational by Galois stability of the list. For every other orbit \(\mathcal O\) choose two distinct mismatching good-coordinate primes \(r_{\mathcal O,1},r_{\mathcal O,2}\), where “good-coordinate” means outside \(L\); the original curve is allowed a genuine pole there. Form
\[
 C=\prod_{\mathcal O}\prod_{i=1,2}\left|
       \prod_{f\in\mathcal O}(t_{r_{\mathcal O,i}}-a_{r_{\mathcal O,i}}(f))
                                                    \right|.
\]
These are positive integer norms. Since \(|t_r|\le r+1\) and \(|a_r(f)|\le2\sqrt r\) for all complex embeddings, \(\log C\le2b\log(4(Y+1))\). Formula (5) gives (1).

In the minimal integral algebra at \(p\), select a mismatching coordinate different from \(p\) in each nonexceptional orbit. The product of the corresponding orbit polynomials in the universal Hecke operators vanishes on all characteristic-zero components except the possible rational survivor. Integral characteristic-zero faithfulness of the deformation order is the previously proved input in §1; there is no reduction of a characteristic-zero idempotent with uncontrolled denominator. On the original finite point this polynomial product evaluates to an integer divisor up to sign of \(C\), by the actual traces \(t_r\). If there is no rational survivor in this order, it forces \(p^{a_p}\mid C\). Otherwise the product times the difference of any universal Galois trace and the trace of that rational survivor vanishes. It forces equality of all traces modulo \(p^{a_p-v_p C}\) whenever the exponent is positive. Absolute residual irreducibility then gives equality of the two finite Galois modules; the rational newform is the same one before choosing \(p\). The original level-lowering theorem identifies its elliptic curve \(A\) with integral invariant and conductor \(N_{\rm pg}\), good at every genuine original pole. Hence \(E_0[M]\simeq A[M]\) simultaneously as asserted.

The retained product \(P'=\prod_p p^{\min(h_p,v_pM)}\) satisfies \(P\mid C P'\) by comparing valuations. When \(A\) is non-CM its retained normalizer depths have the original quotient characters. Apply [the one-coefficient theorem for every attained integral Cartan depth](./R2119-one-fourier-coefficient-bounds-all-attained-integral-cartan-depths.md) to this actual integral companion and to the full retained product \(P'\). With one fixed positive \(\varepsilon\), it gives
\[
 \log P'\ll\log(2N_{\rm pg})\ll\log(2S).
\]
The constant is absolute and the estimate simultaneously includes every retained original quotient field and depth. Since \(P\mid CP'\), the observation cost (1) absorbs this term. Therefore the bound on all of \(P\) holds whenever the surviving \(A\) is non-CM. This replaces the earlier character-by-character exponent in the source note; no bound on the number of distinct characters is needed for this step.

When \(U,R>1\) the same recovered curve \(A\) cannot have CM. Its inertia has an element of order divisible by three on \(U\) and by four on \(R\): the non-residual places follow by faithful finite inertia, and a retained residual place follows by its own specified type. In the CM field \(F\) the inertia intersected with \(G_F\) on \(U\) has order divisible by three, so the CM units force \(F=\mathbf Q(\sqrt{-3})\). This field is unramified at every \(q\mid R\), where inertia of order four would have to be in its six roots of unity, impossible. This proves (2), including the alternative \(M=1\).

With only one or no positive support, a CM survivor still has one CM field, and every retained original quotient field must equal it. This last fact is part of the common-module theorem: the residual projective rotations of order greater than two determine the unique projective dihedral rotation subgroup and its quadratic field; primes dividing the CM-order discriminant cannot give the original absolutely irreducible nonsplit representation. Thus all other clusters together divide \(C\). Removing a largest cluster can only further decrease their product. This proves (3), also in the non-CM and \(M=1\) cases already bounded. For \(U>1\) the same CM-unit argument specifies \(\mathbf Q(\sqrt{-3})\). For \(R>1\), a CM survivor outside \(\mathbf Q(i)\) would need every \(q\mid R\) to ramify in its CM field, since otherwise a fourth root of unity would lie in that field. A rational CM elliptic curve has class-number-one CM field and the only possible odd ramified primes at least five are \(7,11,19,43,67,163\), with at most one for each such field. This proves the other specified-field conclusion. The remaining CM cluster in a one-contact family and the unbounded size of \(UR\) are genuine open cases for absolute uniformity.

## Scope and verification of the input

The prime-to-residual minimal condition used above is equality of the entire finite inertia quotient, not just equality of conductor exponents. At a residual prime in \(S\), the actual lattice lies in the fixed potentially Barsotti–Tate type. These are precisely the two cases in [the integral descent theorem](./R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md), §§2 and 9. The relevant primary statements were directly checked in [Conrad–Diamond–Taylor](https://math.stanford.edu/~conrad/papers/cdtmaster.pdf), the definition in §1.3, the second strong-acceptability clause in §1.2, Corollary 5.1.2 and Theorem 5.4.2(1), together with [Savitt's corrected version](https://math.jhu.edu/~savitt/papers/pdfs/cdt_corrected.pdf), Theorem 6.23(2),(3) and Theorem 6.24. The cohomology count (4)–(5) uses the complete tensor representation and remains valid if its restriction to determinant-one groups is reducible. Its evaluation at the same \(v\) detects each embedded form, so no eigenform degree or connected-component multiplicity is omitted.
