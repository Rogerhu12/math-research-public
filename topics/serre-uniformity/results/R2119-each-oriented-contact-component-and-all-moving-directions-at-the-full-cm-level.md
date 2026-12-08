# Every oriented contact component and a simultaneous moving-target bound at the full five-field level

Use the actual five-field comparison with the common minimal models from [the exact-level theorem](../results/R2119-the-exact-largest-simultaneous-cm-level-in-the-five-fields.md) and [the oriented-contact theorem](../results/R2119-two-oriented-cm-contacts-and-their-common-projective-frobenius.md). Thus \(k=\mathbf Q(\sqrt{-d})\) for \(d=11,19,43,67,163\), \(A\) has CM by \(\mathcal O_k\), \(\Delta_A=-d^3\), and \(E/\mathbf Q\) is non-CM with a nonempty true pole set. Write \(a=c_4(A), b=c_6(A), \alpha=-a/48,\beta=-b/864\), and fix the ordered pairs of two-division roots under the unique original marking. Take
\[
 N=\gcd_{q\ {\rm pole}}n_q,\quad n_q=-v_qj(E),\quad
 n=N/2,\quad Y=\prod_{q\ {\rm pole}}q^{n_q/N}>1 .
\]
The original inputs give \(N\ge82,\ 2\mid N\), all poles prime to \(6d\), and every pole \(q\ge N-1\). Indeed the exact-level pole formulas give \(q=-1\bmod N\) at inert poles and the stronger quadratic bound at split poles. Write \(w=\sqrt{\Delta_E/\Delta_A}=d^{3h}Y^n>0\) with \(h\in\{0,1\}\). No choice of a small divisor of \(N\) occurs below.

[The signed two-root calculation](R2119-the-fixed-cubic-norm-and-the-actual-dyadic-orientation-of-both-contacts.md) gives the irreducible roots \(r_i\) of \(x^3+\alpha x+\beta\) and the matched roots
\[
 e_i=t r_i+z(r_i^2+2\alpha/3),\qquad
 t^3+\alpha t z^2+\beta z^3=\eta w,\quad \eta=\pm1 .
\]
Put \((12t,z)=\lambda(X,Z)\) with coprime integers \(X,Z\), \(\lambda\in\mathbf Q^\times\). There are only the two choices differing by an overall sign. The following monic integral binary cubic is fixed for each reference:
\[
             F(U,V)=U^3-3aUV^2-2bV^3.
\]
It has the three distinct roots \(12r_i\) on the affine line. Let \(\mathrm{rad}(m)=\prod_{q\mid |m|}q\) for a nonzero rational integer \(m\), with \(\mathrm{rad}(\pm1)=1\).

**Simultaneously for all rational testing directions.** There are absolute effective \(C,c>0\) such that for every primitive integer pair \((u,v)\) with \(D'=uZ-vX\ne0\),
\[
       N\le C\,\mathrm{rad}\bigl(6d F(u,v) D'\bigr)^c.              \tag{1}
\]
The constants are independent of the direction, its height, its choice after the input is given, the pole set and every valuation. The same pair \((X,Z)\) works throughout. When \(D'=0\), one has the simpler \(N\le1+\mathrm{rad}(F(u,v))\). Equivalently one can use the smallest of these bounds over arbitrary, even varying, collections of directions. The factor \(\mathrm{rad}(F(u,v))\) in (1) is charged for a moving direction.

**The six actual oriented components.** Let \(K=k(A[2])\), a fixed degree-six field. Up to scalars supported on a fixed set of places, the three linear factors of \(C_{-\eta}\), the rational factor of \(C_\eta\), and the two remaining factors of \(C_\eta\) are respectively
\[
\begin{split}
 r_i X/12+\alpha Z/3\quad (1\le i\le3),\qquad Z,\qquad
 X/12+Z\left(3\beta/(2\alpha)\pm d\sqrt{-d}/(24\alpha)\right).
\end{split}                                                        \tag{2}
\]
Clear fixed denominators for each linear form. Outside an effectively computable fixed finite set \(\Sigma_d\), their supports as ideals of \(K\) are pairwise disjoint. For each of the six forms \(\ell\),
\[
   N\le C_1\!
     \left(\prod_{\mathfrak q\notin\Sigma_d,\ \mathfrak q\mid\ell(X,Z)}
                                      \mathrm N\mathfrak q\right)^{c_1}. \tag{3}
\]
The constants here are also absolute and effective. There are three disjoint sets of **rational** primes, belonging respectively to \(C_{-\eta}\), the individual linear factor \(z\), and the remaining quotient \(C_\eta/z\). For each set the product of its primes outside the fixed exceptional set is \(\gg N^{c_2}\) with an effective absolute \(c_2>0\). All primes in the third set split in \(k\). This applies also if every local contact twist at the support being tested is correct. A fixed finite set of allowed primes on any one of the three blocks therefore bounds the full original \(N\) effectively. The other blocks and every true pole can vary.

## 1. A primitive equation on the actual point

For \(q\nmid6d\), the three roots \(r_i\) are integral with all differences units at primes over \(q\), since the short discriminant of \(A\) is a unit there. The three \(e_i\) are integral because the normalized \(E\) is integral on short equations outside six. Inverting the Vandermonde evaluation matrix shows \(t,z\) integral there. If \(q\) divides both coefficients then every \(e_i\) is divisible by \(q\) in the integral closure, whence \(c_4(E)\) is divisible by \(q\); also \(q\mid w\) from the cubic equation. Outside \(6d\) the latter is possible precisely at a genuine pole. The normalized model is multiplicative at each such pole and has \(c_4(E)\) a unit. This contradiction shows \(\lambda\) is a rational unit outside \(6d\). Therefore
\[
               F(X,Z)=W Y^n,\qquad W=12^3\eta d^{3h}/\lambda^3
                       \ \in\mathbf Z,\quad
                 \mathrm{supp}(W)\subseteq\{2,3,d\}.                \tag{4}
\]
The integrality of \(W\) follows from integrality of \(F(X,Z)\) and from \(Y\) being prime to \(6d\). In particular \(\gcd(Y,Z)=1\) by monicity and primitivity. Equation (4) uses the absolute pole gcd, including its dyadic and triadic factors.

## 2. The theorem with coefficients of unbounded height

We use [K. Győry, I. Pink, Á. Pintér, *Power values of polynomials and binomial Thue–Mahler equations*, Publ. Math. Debrecen 65 (2004), pp. 341–362, §1, Theorem 2, p. 344, (7)](https://publi.math.unideb.hu/paper/980/download/10_5486_PMD_2004_3312.pdf#page=4). For a number field \(K_0\), \(S\) in that statement is the set of **nonzero algebraic integers** all of whose prime ideal divisors belong to a chosen finite list. Its \(Q\) is the absolute norm of the product of those distinct prime ideals. Given a monic integral binary form \(G\) of degree \(m\), let \(k_0\ge2\) denote the number of distinct roots of \(G(U,1)\), and \(L\) its splitting field over \(K_0\). The discriminant of the squarefree monic part must be in \(S\). For \(G(x,z)=b_0 y^e\) with \(xz\ne0,\ x\in\mathcal O_{K_0},\ z,b_0\in S,\ y\in\mathcal O_{K_0}\setminus\mathcal O_{K_0}^\times,\ y\notin S,\ e\ge2\), the theorem gives \(e\le c_5Q^{c_6}\). This is the \(\mu=0\) case, so the extra reduced-form or common-valuation assumptions for \(y\in S\) are unused. Crucially, the theorem specifies that \(c_5,c_6\) depend only on \(m,k_0,[K_0:\mathbf Q]\) and the **field discriminant of \(L\)**. They do not depend on the heights of the coefficients of \(G\), or on the discriminant of the varying polynomial except as included in the prime list. The proof on pp. 358–359, (53)–(56), describes that dependence. We will preserve the actual splitting field, rather than infer this conclusion just because some discriminant ratios are squares.

For (1), choose \(u_1,v_1\in\mathbf Z\) with \(u v_1-v u_1=1\), and write
\[
                 (X,Z)=(u x+u_1 D',\ v x+v_1D').
\]
Changing the second column by a multiple of the first ensures \(x\ne0\) whenever \(D'\ne0\), and does not change \(D'\). The resulting cubic \(G(T,V)=F(uT+u_1V,vT+v_1V)\) has leading coefficient \(A_0=F(u,v)\ne0\) by irreducibility. Its discriminant equals that of \(F\) because the determinant of the change is one. Define
\[
             \widetilde G(T,V)=A_0^2G(T/A_0,V).
\]
It is monic integral, with discriminant \(A_0^2\operatorname{disc}(F)\). Indeed its affine roots are the roots of \(G(T,1)\) multiplied by \(A_0\). They are invertible rational fractional-linear transforms of the original three roots; none of the three maps to infinity since \(A_0\ne0\). The splitting field over \(\mathbf Q\) is consequently the same fixed \(K\) for every pair \((u,v)\) and every permitted complementary column.

Use the rational primes dividing \(6d A_0D'\). These cover the discriminant since \(\operatorname{disc}(F)=108(a^3-b^2)=108\cdot1728\Delta_A\); they cover the coefficient and the second argument in
\[
        \widetilde G(A_0x,D')=A_0^2 W Y^n .
\]
If \(Y\) has a prime divisor outside that list, the theorem gives (1), adjusting the constant by the factor two from \(N=2n\). If it has none, any prime divisor \(q\) of \(Y>1\) belongs to the list. Since \(q\ge N-1\), the radical in (1) is then already at least \(N-1\). If \(D'=0\), the two primitive points are equal up to sign and \(q\mid F(u,v)\) by (4). There are only five reference fields, so taking a maximum of their constants proves the claimed uniformity throughout.

## 3. Six separate components at a common parameter

Each of the factors in (2) is noncuspidal, i.e. its zero in \(\mathbf P^1(\overline{\mathbf Q})\) is distinct from every zero of \(F\). In fact at a common zero one has \(\omega=0\) as well as \(c_6(E)\mp\eta wb=0\), interpreted as binary forms on the pencil of traceless roots. Then \(c_6=0\) and the short discriminant is zero, giving \(c_4=0\). This forces all three \(e_i=0\). Evaluation at the three distinct \(r_i\) forces \(t=z=0\), which is not a projective point. Equivalently in this binary-form calculation one uses \(C_{-\eta}=c_6+\omega b,\ C_\eta=c_6-\omega b\) as polynomial functions, so there is no absolute value or discontinuous choice of \(w\) in this argument. The two signed cubics are disjoint as well: a common zero gives \(\omega=0\) since \(b\ne0\). Within the first cubic the \(r_i\) are distinct, \(\alpha\ne0\), and each \(r_i\ne0\) since \(\beta\ne0\). Within the second, \(\pm d\sqrt{-d}/(24\alpha)\) are distinct and the two affine forms differ from \(Z\). Thus all six projective points in (2) are distinct.

For any one fixed \(\ell\) in (2), choose an invertible linear change over \(K\) having second coordinate \(\ell(X,Z)\); multiply the whole matrix by a fixed integer so both output coordinates are integral. Include its determinant, any denominators, and the scaling factors in a fixed Galois-stable set of primes \(\Sigma_d\) of \(K\). Multiplying the transformed cubic by a fixed integer clears all its coefficients, and the leading coefficient is nonzero by the noncuspidal assertion. Apply the same monic normalization as in §2 and enlarge \(\Sigma_d\) to include the leading coefficient, discriminants, and any factors from (4). The resulting identity is
\[
             \widehat G(x',z')=b'Y^n
\]
with \(b'\ne0\) integral supported on \(\Sigma_d\) and \(z'\) equal to \(\ell(X,Z)\) up to a fixed scalar. To obtain \(x'\ne0\) at all inputs one may shear the complementary coordinate by an integer multiple of \(z'\) before monic normalization. This translation leaves the leading coefficient and discriminant fixed and its inverse matrix integral away from the same fixed list. The three transformed roots generate exactly \(K\) over this base because the original \(F\) already splits in \(K\). None of the actual \(\ell(X,Z)\) vanish since a zero would give \(j(E)=j(A)\) by the contact identity (and the input is non-CM).

Choose all prime ideals in \(\Sigma_d\) and those outside it dividing \(z'\). If \(Y\) has a prime ideal outside this list, GPP Theorem 2 gives (3). Alternatively suppose every prime ideal over every \(q\mid Y\) lies in the list. If \(q\) lies outside the fixed rational primes below \(\Sigma_d\), at least one prime ideal dividing \(z'\) has norm at least \(q\ge N-1\). If all rational prime factors of \(Y\) are in that fixed list, the same pole lower bound bounds \(N\) by a fixed constant. This proves (3) also in this case without using the \(y\in S\) branch of the cited theorem. The explicit normalization allows the finite part of the coefficients over \(K\) to have arbitrary valuations at the fixed primes.

Include in \(\Sigma_d\) the pairwise determinants of all six forms and the resultants with \(F\), as well as \(6d\,a b\). Primitivity of the rational pair \((X,Z)\) implies it is primitive at every prime ideal of \(K\). Distinct fixed forms cannot then vanish modulo the same prime ideal outside \(\Sigma_d\). They also do not vanish at a true cusp prime at which \(F(X,Z)\) vanishes. Applying (3) in this single enlarged set proves the simultaneous and pairwise disjoint ideal statements.

The three orbits of (2) under \(\mathrm{Gal}(K/\mathbf Q)\) have sizes \(3,1,2\). Their rational products agree respectively with \(C_{-\eta}, z, C_\eta/z\) away from the fixed rational list: the formula for matched roots supplies only the scalar \(\lambda\), a unit outside \(6d\), and the fixed norm constants. Each product is integral away from that set. A rational prime dividing two different products would give, at any prime ideal above it, a zero of a form in both disjoint orbits, which we have excluded. The radical norm for any one ideal block is bounded by the sixth power of the rational radical of its orbit product. Hence all three rational blocks separately satisfy their claimed lower bound. At a rational prime remaining inert in \(k\), the two conjugate coefficients \(3\beta/(2\alpha)\pm d\sqrt{-d}/(24\alpha)\) are distinct conjugate nonrational residues in \(\mathbf F_{q^2}\). A rational nonzero pair \((X,Z)\bmod q\) cannot make either corresponding form vanish there. This proves the splitting assertion for the third block.

Earlier [R2023](../results/R2023-second-original-frey-curve-and-fixed-non-cm-comparison-packets.md) uses the same GPP theorem on a different signed cube-parameter branch, bounding a single original prime by the support of one endpoint of its second Frey equation. [R2099](../results/R2099-two-effective-support-bounds-with-no-denominator-primes.md) bounds the original Cartan product in terms of either entire original \(c_4,c_6\) support. The [two squarefree factors](../results/R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md) concern the Eisenstein half-point branch, and the [shallow dyadic support](../results/R2118-fourth-power-growth-of-the-shallowest-dyadic-pole-support.md) counts true denominator primes. The sets in (3) instead belong to the individual matched CM-contact components and avoid those poles outside a fixed list. All six sets can grow. The estimates do not by themselves give a support-independent upper bound for \(N\).

## 4. Independent audit

Root and the global worker read this full proof independently. Both directly checked the published GPP Theorem 2, its integral support convention, its y outside S hypothesis, and the dependence of its constants in (53)–(56). The monic normalization was recomputed: if G(T,V)=A₀T³+g₁T²V+g₂TV²+g₃V³, then A₀²G(T/A₀,V)=T³+g₁T²V+A₀g₂TV²+A₀²g₃V³; its discriminant is A₀² disc(G). The inverse fractional linear transform recovers each old root from each new root, proving equality of splitting fields in both directions even while the testing direction changes.

The primitive parameter, fixed support of W, the case with all pole primes in S, the six distinct noncuspidal forms, and the passage from their disjoint prime-ideal supports to three disjoint rational supports were separately checked. The final quadratic orbit cannot vanish over an inert rational residue field outside the fixed set. No bound on the number of such primes, no assertion that a local contact has the wrong twist, and no support-independent bound on N is used or inferred.
