# R1968 — Four fixed quadratic twists give every remaining old two-adic translation of the original point family

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-four-fixed-quadratic-twists-give-every-remaining-old-two-adic-translation-of-the-original-point-family.md)。以下保留全部证明正文。

# Four fixed quadratic twists give every remaining old two-adic translation of the original point family

Let \(E=E_1\) be \(y^2=x^3+225\), with conductor \(N=24300\), and put
\[
 E_d:\ y^2=x^3+225d^3,\qquad d\in\{1,-1,2,-2\}.
\]
This note gives exact morphism identities for the old translations of denominator at most eight. It keeps the auxiliary phase, the target isomorphism, and the fixed rational normalization factors. No rank assertion about a new twist is needed for these identities.

Use \(M_0=96N\), as in R1960. For each \(d\), choose a rational modular parametrization
\[
 Y_d:X_0(N_d)\longrightarrow E_d
\]
that sends all cusps to zero. With \(\omega_d=dx/(2y)\), write
\[
                         Y_d^*\omega_d=c_df_d(z)\,dz,\qquad c_d\in\mathbf Q^\times.
 \tag{1}
\]
The same common factor \(2\pi i\) may be included in all four formulas. It cancels from every ratio below. Here \(f_d\) is the normalized newform and \(Y_1=Y\).

## 1. The four conductors and the existing common level

At two the representation attached to \(E\) has conductor exponent two and no inertia invariants. The curve has potentially good additive reduction, so that representation has finite inertia. The conductor formula gives Swan conductor zero. Thus it is tamely ramified at two.

The quadratic characters for \(d=-1,2,-2\) have conductors \(4,8,8\). Their positive ramification break is larger than the tame break. Tensoring the two-dimensional representation with such a character gives
\[
                       a_2(E_d)=2a_2(\chi_d).
\]
Indeed it has no invariants and its Swan conductor is twice that of the character. At the odd primes the characters are unramified, so they do not change the conductor. Therefore
\[
                 N_1=N,\qquad N_{-1}=4N,\qquad N_2=N_{-2}=16N.
 \tag{2}
\]
All four divide \(M_0\).

For an integer \(j\), translation \(z\mapsto z+j/8\) defines a map from the full \(\Gamma(M_0)\) curve to \(X_0(N)\). To verify this, conjugate an element of \(\Gamma(M_0)\) by
\(\left(\begin{smallmatrix}1&j/8\\0&1\end{smallmatrix}\right)\).
The upper-right entry has possible denominators eight and sixty-four, both dividing \(M_0\). Its lower-left entry is unchanged and remains divisible by \(N\). This proves the required containment. The translations of denominator three used in R1966 can be included as well. Their combined denominator divides twenty-four, whose square divides \(M_0\).

The maps \(Y_d\) also pull back to this same full curve, by (2). Thus no moving level is introduced.

## 2. Fourier identities with every coefficient fixed

Write
\[
 \chi_{-1}=\chi_{-4},\qquad \chi_2=\chi_8,\qquad\chi_{-2}=\chi_{-8}.
\]
The coefficients of \(f_E\) at even indices vanish. The quadratic-twist forms consequently satisfy
\[
                            f_d=f_E\otimes\chi_d
\]
as full Fourier series. The local factor at two remains one after the twists in (2).

For translation by a quarter,
\[
                        f_E(z+\tfrac14)=i f_{-1}(z).              \tag{3}
\]
For odd \(j\), finite Fourier inversion on \((\mathbf Z/8)^\times\) gives
\[
 f_E(z+\tfrac j8)
     =\frac{\sqrt2}{2}\chi_2(j)f_2(z)
           +\frac{\sqrt{-2}}{2}\chi_{-2}(j)f_{-2}(z).              \tag{4}
\]
We fix \(\sqrt{-2}=i\sqrt2\). The primitive Gauss sums are
\[
                         \tau(\chi_8)=2\sqrt2,\qquad
                         \tau(\chi_{-8})=2\sqrt{-2}.
\]
The trivial and conductor-four characters have zero Gauss sum at an odd numerator modulo eight. Equations (3) and (4) follow coefficient by coefficient. Translations by an integer or by a half give \(f_E\) and \(-f_E\), respectively. These formulas exhaust every numerator modulo eight.

For each \(d\) define
\[
 \iota_d:E_d\longrightarrow E,\qquad
                  (x,y)\longmapsto\left(\frac{x}{d},
                                         \frac{y}{d\sqrt d}\right).
\]
It is an isomorphism over \(\mathbf Q(\sqrt d)\), and
\[
                              \iota_d^*\omega_1=\sqrt d\,\omega_d.
\]
The differential comparison in (1), (3), and (4), followed by the value at infinity, gives the following identities in the rational vector space of morphisms from the common curve to \(E\),
\[
 \boxed{\quad
 Y(z+\tfrac14)=\frac{c_1}{c_{-1}}\,\iota_{-1}Y_{-1}(z),
 \quad}                                                           \tag{5}
\]
and, for odd \(j\),
\[
 \boxed{\quad
 Y(z+\tfrac j8)
       =\frac{c_1}{2c_2}\chi_2(j)\,\iota_2Y_2(z)
         +\frac{c_1}{2c_{-2}}\chi_{-2}(j)\,\iota_{-2}Y_{-2}(z).
 \quad}                                                           \tag{6}
\]
There is no period comparison left implicit in these statements. The four differential factors \(c_d\) are the fixed rational factors of the chosen parametrizations.

To read (5) and (6) as literal elliptic-point equalities, choose one fixed positive integer \(A\) clearing their rational coefficients. Multiply their left sides by \(A\) and each right-hand coefficient by \(A\). All the resulting coefficients are integers. Equality of differentials then makes the difference a constant morphism, and every summand is zero at infinity. The constant is zero. Thus only this fixed finite set of denominator primes needs to be discarded in a mod-\(p\) use.

## 3. The exact auxiliary phase

Let \(n\) be a squarefree auxiliary product prime to \(6N\), with its actual quotient lines. Transport those lines through the old translation. On every Hecke branch, translation by \(j/8\) changes to translation by \(jn/8\), after the corresponding permutation of the branches.

At one prime \(s\), the branch \(z\mapsto sz\) gives \(js\). A branch \(z\mapsto(z+a)/s\) gives \(js^{-1}\bmod8\). Every odd unit is its own inverse modulo eight, so these agree. Iteration proves the assertion for \(n\).

Consequently the point identities at auxiliary degree \(n\) are (5) and (6) with their character coefficients multiplied by
\[
                                  \chi_d(n).                      \tag{7}
\]
For example, at an odd numerator \(j\),
\[
 A Y_n(z+\tfrac j8)
   =\frac{Ac_1}{2c_2}\chi_2(jn)\,\iota_2Y_{2,n}(z)
      +\frac{Ac_1}{2c_{-2}}\chi_{-2}(jn)\,\iota_{-2}Y_{-2,n}(z).
 \tag{8}
\]
This is an integral point equality with the fixed clearing integer \(A\).

In the original progression \(q\equiv-1\bmod120p\), one has
\[
                  \chi_2(q)=1,\qquad
                  \chi_{-1}(q)=\chi_{-2}(q)=-1.
\]
Thus one auxiliary changes the signs of the \(-1\) and \(-2\) terms, and two such auxiliaries preserve all the signs. For a general auxiliary prime it is the actual value in (7) that must be retained. Inertness in \(\mathbf Q(\sqrt{-3})\) alone would not determine these three values.

The isogenies identifying the line torsors are \(F\)-linear, so their actual local ring class generators retain the original direction. Only origins may translate. Since
\(a_s(E_d)=\chi_d(s)a_s(E)=0\), every family on the right has the same exact zero sum at each auxiliary. These zero sums, or zero row and column sums for two auxiliaries, pay the origin changes modulo \(pE_d\).

## 4. Every depth at two up to three has a fixed translation on one component

The old depth formula of R1960 allows
\(d_2=0,1,2,3\). With the selected eigenline orientation, a split torus chain of depth \(d_2>0\) is obtained from its horizontal chain by translation
\[
                            z\longmapsto z+\frac{j}{2^{d_2}},
                           \qquad j\in(\mathbf Z/2^{d_2})^\times.
 \tag{9}
\]
This follows by expressing the source lattice in an eigenbasis. Its off-diagonal entry has denominator \(2^{d_2}\). Its numerator modulo that denominator is a unit. The integral part preserves the horizontal old marking. The target lattice in the length-two old chain has depth \(\max(0,d_2-2)\), exactly as in R1960.

The branches in (9) number \(2^{d_2-1}\), the old ring class degree. For \(d_2\le3\), every unit modulo \(2^{d_2}\) has square one. Hence a split torus element \(\operatorname{diag}(u,v)\) acts on the branch numerator by
\[
                             u/v\equiv uv\pmod{2^{d_2}}.
\]
This is the same factor that it gives the ordered Weil pairing. The determinant image of the centralizer consists exactly of the square units modulo \(2^{d_2}\). A specified Weil pairing component therefore selects precisely one of these branches over each horizontal CM class. As the class changes, correcting the component changes its numerator by the same factor. The selected numerator \(j\) is fixed across the whole horizontal packet.

The proof is the same determinant and branch-label calculation used at three in R1966, now using the exponent-two unit group modulo eight. No choice of independent labels at different CM classes is made.

The field of the point identity can be checked explicitly as well. If \(c'\) is odd, then for \(1\le d_2\le3\),
\[
                    H_{2^{d_2}c'}=H_{c'}(\mu_{2^{d_2}}).
\]
The cyclotomic norm character is trivial on the local conductor-\(2^{d_2}\) units, because their norm is a square modulo \(2^{d_2}\), hence one. Thus the indicated cyclotomic extension lies in the ring class extension. The latter has degree \(2^{d_2-1}\). The former has the same degree, since \(F\) splits at two and \(H_{c'}/F\) is unramified there, whereas every nontrivial subextension of \(\mathbf Q(\mu_{2^{d_2}})\) is ramified at two. This proves equality. At depth two the field therefore contains \(i\), and at depth three it contains \(i,\sqrt2,\sqrt{-2}\). The target isomorphisms in (5) and (6), and the divided horizontal points to which they are applied, lie in the original auxiliary ring class field.

At three the only possible nonhorizontal depth is one, and its chosen component contributes the fixed \(S_3^k\) action from R1966. At five the marking is already horizontal. The selected horizontal chain extends canonically along its fixed split eigenline to the longer cyclic markings of each \(N_d\) in (2). Thus all \(Y_d\) on the right of (5) and (6) are evaluated on genuine horizontal packets for their own levels.

This identifies the original marked moment, on a single component and at every allowed old depth, with the fixed combination in (5) or (6), together with its already determined factor from \(S_2\) or \(S_3\). Each complete horizontal class occurs with the same full-basis multiplicity
\[
                  \frac{|\ker(\det\mid Z_{H_N}(T_t))|}{2},
\]
as in R1966. This factor is a unit at study primes. The original local generators, origin corrections, and the auxiliary phase (7) remain part of the identity.

## 5. The conductor-three self-twist has an explicit rational isogeny

The eight quadratic characters of conductor dividing twenty-four reduce to the preceding four curves through an actual degree-three isogeny. Write \(a=225d^3\). Then
\[
 \eta_d:E_d\longrightarrow E_{-3d},\qquad
 (x,y)\longmapsto
 \left(\frac{x^3+4a}{x^2},\frac{y(x^3-8a)}{x^3}\right)             \tag{10}
\]
extends over the missing points to a rational isogeny of degree three. Direct differentiation gives
\[
                              \eta_d^*\omega_{-3d}=\omega_d.
\]
Its target coefficient is \(-27a=225(-3d)^3\). With compatible square roots,
\[
                         \iota_{-3d}\eta_d=[\sqrt{-3}]\,\iota_d.   \tag{11}
\]
Both maps in (11) preserve the origin and have the same differential, which proves the equality.

For every study prime, (10) identifies the corresponding \(p\)-primary Selmer and Tate--Shafarevich groups. It also fixes the integral realization needed to remove the conductor-three quadratic character. Equality of two \(L\)-functions is not being used as a replacement for this map.

## 6. A nonempty cyclotomic coset separates six individual old characters

There is a further trace consequence using only \(E\). Let \(v\in(\mathbf Z/M_0)^\times\) be seven at \(2^7\), and one at \(3^6,5^2\). Then
\[
 \mathcal C_v=\{\gamma\in G_{\mathbf Q(E[p])}\mid\chi_{M_0}(\gamma)=v\}
 \tag{12}
\]
is nonempty. The representation \(E[p]\) is tame at two by Section 1, and adding odd roots of unity keeps it tame. Every nontrivial subextension of \(\mathbf Q(\mu_{2^7})/\mathbf Q\) is totally and wildly ramified there. Hence
\[
 \mathbf Q(E[p],\mu_{3^6 5^2})\cap\mathbf Q(\mu_{2^7})=\mathbf Q,
\]
which supplies the prescribed cyclotomic action while fixing the other field.

Choose \(D_v=\operatorname{diag}(a,b)\) of determinant \(v\), with \(a=1\) at \(2^7\), \(a=2\) at \(3^6,5^2\), and \(b=v/a\). Its difference valuations are \((1,1,0)\), and its trace has two-adic valuation three. For every \(t\), put \(T_t=u(t)D_v\).

The ordinary calculation of R1960 applies to this determinant and gives old source depths at most one at two and three, for every \(t\). Thus the single-component argument of R1966 uses only \(Y S_2=-Y\) and \(Y S_3=[\zeta_3]Y\). Since \(\det T_t=\chi_{M_0}(\gamma)\), the operation \(u_{T_t^{-1}}^*\gamma\) preserves the chosen component. Under the original bad-Selmer hypothesis it follows that
\[
 [V]\operatorname{tr}\bigl(u_{T_t^{-1}}^*\gamma
                                  \mid\mathcal H_{V,c}\bigr)=0,
             \qquad t\in\mathbf Z/M_0,\quad\gamma\in\mathcal C_v.    \tag{13}
\]
The principal cancellation uses the exact inverse of R1966. The nonsplit packets retain their original horizontal moment and sign. The genuine two-auxiliary assertion has its original negative two-factor qualification.

Put \(U=\{u(t)\}\) and \(U_6=\{u(6s)\}\). Exactly the six characters of \(U/U_6\) can contribute, because the difference valuations are \((1,1,0)\). Fourier inversion with \(t=0,\ldots,5\) isolates each one. In an old-equivariant trivialization of the all-component module, let \(\delta(\gamma)\) be the first-order Galois action. The composition below preserves the indicated character space on one component, and
\[
 \boxed{\quad
 \operatorname{tr}\bigl(u_{D_v^{-1}}^*\delta(\gamma)
                                      \mid(\mathcal H_c)_\chi\bigr)=0,
       \qquad\chi\in\widehat{U/U_6},\quad\gamma\in\mathcal C_v.
 \quad}                                                            \tag{14}
\]
These are individual characters on this actual Galois coset. They are not the four-character sums on \(\Gamma_0\) in R1966.

Insert the common-inertia element \(z_a\) of R1947. Since \(I_q\subset\Gamma_0\), each term of \(z_a\gamma\) stays in (12). Subtract \(a\) times (14) from its identity for \(z_a\gamma\). The first-order inertia action is \(-\partial(a)C\). Taking \(\partial(a)\) to be a unit gives
\[
 \boxed{\quad
 \operatorname{tr}\bigl(u_{D_v^{-1}}^*C\,\sigma(\gamma)
                                      \mid(\mathcal H_c)_\chi\bigr)=0,
       \qquad\chi\in\widehat{U/U_6},\quad\gamma\in\mathcal C_v.
 \quad}                                                            \tag{15}
\]
The same calculation uses the genuine \(\mathcal M_r\) in the applicable two-auxiliary construction.

Fix \(\gamma_0\in\mathcal C_v\). Then (15) is the trace of \(C Z_0\sigma(\eta)\), with the actual invertible operator \(Z_0=u_{D_v^{-1}}^*\sigma(\gamma_0)\) and \(\eta\in\Gamma_0\). This operator normalizes the image of \(\Gamma_0\). Its action on the real Galois constituents is retained. It is not replaced by an arbitrary full matrix, and a nonzero diagonal of \(C Z_0\) is not presumed.

## 7. The arithmetic scope

The identities give a fixed four-curve realization of the old genus contributions. They have no varying denominator and use the same original auxiliary moments. If the required horizontal divisibility is known for every curve that occurs in a displayed combination, then the original component moment is divisible by \(p\), away from the fixed clearing integer. This is a direct point-level implication.

This note does not prove that all four curves have rank two, or that the original strict-Selmer vanishing hypothesis is available for each of them. A rank-zero curve cannot be omitted from (6) just because its usual \(p\)-primary is known to vanish. Its derived auxiliary moments are separate arithmetic quantities. Any use of rank information, a change of the strict-Selmer dimension bound, or a projection removing one of these summands must be supplied explicitly.

Similarly, the fixed morphism identities do not prove a nonzero diagonal Galois projection of the inertia operator. They provide the original geometric and integral comparisons that a further argument would need.
