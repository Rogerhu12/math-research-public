# R1998 — A fixed weight-two Euler calculation at split exterior primes for the entire marked projection

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-fixed-weight-two-euler-returns-at-every-regular-split-exterior-prime-of-the-marked-projection.md)。以下保留全部证明正文。

# A fixed weight-two Euler calculation at split exterior primes for the entire marked projection

Keep \(K,N,N_0,w_c,\Pi_r,M_{c,p}\) of [the exterior integrality theorem](../notes/2026-12-11-simultaneous-exterior-integrality-and-split-prime-divisibility-of-the-same-marked-cm-projection.md), with \(r=p+1\) and \(p\) inert. We give the complete exterior value even when the split prime has a nontrivial old rotation. It involves only fixed weight-two cusp projections of fixed products of weight-one forms and elementary factors at the exterior prime. This gives, for each old ray, a finite alternative between universal zero and density-one nonzero **at that exterior prime**, uniformly in the study weight on its stride.

Work at a sufficiently large split exterior prime \(l=\pi\bar\pi\), choose a generator and place at which \(\pi\) is a nonunit, and suppose \(l-1\mid r\). A fixed finite coefficient extension contains the character values used below. It is unramified at all retained \(l\). Let \(f\) denote one weight-two CM Hecke constituent of the full target, with its entire tame old space, including the degeneracies. Let \(\alpha=\psi((\bar\pi))\) be its unit Euler root and \(\beta=\psi((\pi))\) its other root, orienting the algebraic inducing character to infinity type \((1,0)\). Then \(\alpha\beta=l\varepsilon_f(l)\). Require
\[
                      \alpha^2\not\equiv\varepsilon_f(l)\pmod l                   \tag{1}
\]
for each constituent under consideration. The preceding Hida proof, word for word with (1) as the exclusion of an \(l\)-new Steinberg neighbor, shows that the full corresponding Petersson projection is integral also on this ray. In that proof one can refine to the *full* away-eigensystem of \(f\) and its Galois/place realization, retaining every copy of each packet. Fixed distinct tame weight-two systems meet modulo only finitely many \(l\). A finite sum recovers the required restricted-Hecke component.

Here is the fixed input for the calculation. Let \(\mathcal V\) be the finite function space on \(\mathcal O_K/180\). For \(u\) a unit of this finite ring let \(L_u h(a)=h(ua)\); write \(g_h=\sum_{a\in\mathcal O_K}h(a)q^{Na}\), with the zero vector included. Decompose the literal \(w_c\in\mathcal V\otimes\mathcal V\) in an eigenbasis for the two separate unit actions:
\[
          w_c=\sum_j d_j\,h_j\otimes s_j,\qquad
          L_u h_j=\chi_j(u)h_j,\qquad L_u s_j=\nu_j(u)s_j.
\]
The whole residue ring is used, including functions supported on nonunit strata. There is a fixed denominator for this single old change of basis; omit its primes. Split all tame nebentypus components if necessary, or use the complete determinant-component collection. For a term put \(G=g_{h_j},H=g_{s_j}\), and set
\[
      x=\chi_j(\pi),\quad x'=\chi_j(\bar\pi),\quad
      y=\nu_j(\pi),\quad y'=\nu_j(\bar\pi).
\]
The stable full \(\Gamma_1\)-level realization as in the preceding proof may be used throughout. For \(l\) outside the level, these weight-one theta series satisfy the exact coefficient relations
\[
      U_lG=(x+x')G-xx' V_l G,\qquad
      U_lH=(y+y')H-yy' V_l H,\qquad V_lG(q)=G(q^l).
\]
They follow by counting the ideals \((\pi)\) and \((\bar\pi)\) dividing \(a\) with \(l\mid Na\). The intersection is \((l)\); at \(a=0\) inclusion and exclusion also gives the correct constant. Equivalently their local nebentypus values at \(l\) are \(xx',yy'\) when the corresponding unary form is nonzero. The product space is on the fixed old modular curve; take the fixed tame projection \(P_f(GH)\) to the full old cuspidal space of \(f\), zero on Eisenstein systems. The fixed weight-two cuspidal and Eisenstein eigenspectra involved here are algebraic and disjoint over characteristic zero. All these projections are defined over a fixed coefficient field, and are integral outside a fixed finite set of primes independent of \(l,p\).

Let \(P_{r,f}\) select the classical lifts of \(f\) in weight \(2+r\). With \(s_l=1+v_l(r)\), the following is a congruence of full Fourier expansions:
\[
\begin{split}
  pP_{r,f}M_{c,p}\ \equiv\ 
     \sum_j d_j\,
       \frac{(x'y'-xy)(2\alpha-x'y-xy')}
            {\alpha^2-xx'yy'}\,
       \frac{\alpha}{\alpha-\beta}
       (1-\beta V_l)P_f(GH)
                       \pmod{l^{s_l}}.                                          \tag{2}
\end{split}
\]
Only terms with \(xx'yy'=\varepsilon_f(l)\) can contribute. The formula is read with incompatible tame nebentypus removed *before* forming its denominator. More intrinsically the scalar obtained in eliminating the two return equations below only has to be inverted on each matching diamond-\(l\) eigenspace. Fourier subspaces of principal level give the same result after the fixed embedding and all tame translates. The equality concerns the actual signed numerator preceding the original division by \(p\).

## Integral transfer and the two old returns

The split-unit congruence \(a^r-\bar a^r\equiv{\bf1}_{\bar\pi\mid a}-{\bf1}_{\pi\mid a}\bmod l^{s_l}\) transforms the marked term into
\[
               (x'-x)(V_lG)H+(y'-y)G(V_lH).                                   \tag{3}
\]
Both products have weight two and Iwahori level at \(l\). The congruence holds for all coefficients in the complete ring of integral expansions.

We justify applying the same Hecke projection to (3) in the two weights. At Iwahori level take in both weights the joint ordinary idempotent with \(U_l\equiv\alpha\) and the prescribed residual system away from the full level. Include tame character operators as necessary. The target and the other blocks are singled out by finitely many integral generators. Indeed the image of this algebra on the direct sum of the two finite integral modules over the complete coefficient DVR is finite, and lifting the decomposition of its reduction gives the desired idempotent as a limit of polynomials in the common generators. Equivalently the target can be distinguished by away primes and \(U_l\) after grouping determinant twists and fixed tame degeneracies. The operators \(U_l\) on expansions are identical, and for all other Hecke primes \(t\) the factors \(t^{r+1}\) and \(t\) in their expansion formula are congruent modulo \(l^{s_l}\). On the principal-level components use the full tame diamond action on the expansions; the original indicator congruence can either be imposed on forms of the same tame nebentypus or tested on all tame translates. For the former, the nebentypus of each weight-raised unary eigenfunction agrees with its weight-one counterpart since the harmonic increment is a multiple of six and its rational-ideal twist is \(n^r\). Explicitly multiplication of a lattice variable by a rational tame unit acts on the mask by its character, with the same determinant factor \(\chi_K\) in both weights. The two conjugate angular polynomials have the same tame nebentypus. Thus comparison of polynomials in the Hecke operators respects the congruence to precisely the stated precision. The residual cuspidal system is irreducible for sufficiently large \(l\): the residual characters of the CM induction on \(G_K\) are distinct by their niveau-one inertia types at the split places. Eisenstein series cannot enter the residual joint factor.

By ordinary control and (1), at either weight this joint idempotent is exactly the ordinary stabilization of the tame CM projection already specified. For any member \(F\) of a characteristic-zero tame old eigenspace, its embedded ordinary component at Iwahori level is
\[
       \frac{u}{u-v}(1-vV_l)F
\]
for unit and nonunit Euler roots \(u,v\). This follows by writing \(F\) in its two stabilizations. At the high weight \(v\) is divisible by \(l^{r+1}\); this embedding therefore preserves the entire q-expansion of \(pP_{r,f}M_{c,p}\) modulo \(l^{s_l}\). The high-weight lattice image is saturated by the Hida dimension argument. Equivalently on any integral ordinary tame summand the two roots are functions of \(T_l\) by Hensel since the other root is zero modulo \(l\), and the displayed operator is integral and congruent to the identity to this precision. At weight two one must keep both factors involving \(\beta\) in (2).

To evaluate the right side, put \(F=GH,\ X=(V_lG)H,\ Z=G(V_l H)\), and let \(P\) be the ordinary Iwahori projection for \(f\). Exactly in characteristic zero,
\[
    U_lX=(y+y')F-yy'Z,\qquad U_l Z=(x+x')F-xx'X.
\]
This uses \(U_l((V_lG)H)=G\,U_l H\), an identity of coefficients including constant terms. On the full target old space \(U_l=\alpha\). Solving these two linear equations for \(P(X),P(Z)\), multiplying by the respective differences in (3), and collecting terms gives
\[
    P((x'-x)X+(y'-y)Z)
    =\frac{(x'y'-xy)(2\alpha-x'y-xy')}{\alpha^2-xx'yy'}P(F).
\]
The compatibility \(xx'yy'=\varepsilon_f(l)\) on a nonzero target makes the denominator an \(l\)-unit by (1). Stabilizing \(P_f(F)\) gives exactly the remaining factors in (2).

## One trace variable and a finite exterior test

Fix a ray class for the chosen generator \(\pi\bmod N_0\), one of the finitely many choices of place on the fixed coefficient data, and a fixed index \(n\). On this ray all \(x,x',y,y',\varepsilon_f(l)\) and \(\zeta=\psi((\bar\pi))/\bar\pi\) are fixed roots of unity. For \(l>n\), reduction at the selected place gives \(\alpha\equiv\zeta t\bmod l,\ \beta\equiv0\bmod l\), \(t=\pi+\bar\pi\in\mathbb Z\). In particular (2) yields a rational function over a fixed number field,
\[
   R_{f,c,n}(T)=
   \sum_{j}d_j [q^n]P_f(GH)\,
       \frac{(x'y'-xy)(2\zeta T-x'y-xy')}{\zeta^2 T^2-\varepsilon_f(l)}.         \tag{4}
\]
Remove the incompatible old characters in this sum. Its numerator after the indicated common denominator is a polynomial of degree at most **one** for each fixed constituent \(f\). The same formula holds for the chosen finite sum of constituents by summing their rational functions. The numerator coefficients are fixed algebraic numbers computed entirely on the original weight-two old curve. The equality is \(p[q^n]P_{r,f}M_{c,p}\equiv R_{f,c,n}(t)\bmod l\) simultaneously for every study \(p\) with \(l-1\mid p+1\).

If this rational function is nonzero, then all but \(O(\sqrt Z)\) split exterior primes \(l\le Z\) on the ray have nonzero residue in (4), uniformly over all the eligible study weights. To see this, clear the fixed algebraic denominators and take field norms of the numerator polynomial and of \(\zeta^2T^2-\varepsilon_f(l)\). In \(Z/2<l\le Z\) there are \(O(\sqrt Z)\) possible integer traces. At a trace that is not an integer root, each of the two fixed polynomials has size \(O(Z^C)\) and has at most \(O(1)\) prime factors of this size. At any exceptional integer root \(t\), the identity \(4l=t^2+3b^2\) gives \(O(\sqrt Z)\) possibilities. Dyadic summation proves the bound, also counting primes at which (1) fails. If the rational function vanishes identically, the first exterior digit is identically zero at the regular primes on this ray. The full congruence (2) still retains the next digits. The fixed first-coefficient test does not force its two numerator constants to be nonzero. It supplies the precise finite weight-two periods whose nonvanishing would make a single exterior prime a uniform anchor for the *characteristic-zero* marked coefficient on the entire stride. The extra divisibility at the study prime remains a separate question.
