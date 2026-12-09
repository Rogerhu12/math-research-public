# Nonzero rational Gauss differences for the two original sequences at inert study primes

Put \(K=\mathbf Q(i)\), \(S=\{2,3,73,137\}\), and retain the integral vector of R199(4). For \(\lambda=a,c\), let \(U_\lambda(n)\in K^\times\) be the one-factor-per-ideal product of R212 for \((n,S)=1\). Its factors are the actual \(Q(\gamma)/\overline{Q(\gamma)}\), \(Q(X+Yj)=X^2+3Y^2\), with the signed old exponent \(F_\lambda(\gamma)\). In particular \(\overline U=U^{-1}\). Write
\[
 d_\lambda(m)=\frac{U_\lambda(m^2)-U_\lambda(m^2)^{-1}}{2i}
\]
for \((m,S)=1\), with value zero outside that domain. All these numbers are rational. The letter \(P\) will denote the *study* prime, inert in \(K\), with \(P\equiv11\bmod12\).

The following assertions concern the actual rational differences
\[
 \Delta_{\lambda,k}(M;P)=d_\lambda(MP^k)-d_\lambda(MP^{k-1}),
 \qquad (M,PS)=1,\quad k\ge1.                                                     \tag{1}
\]

* Given \(H\ge1\), there are two fixed squarefree \(M_a,M_c\), and a positive-density Chebotarev set of study primes \(P\), such that both differences in (1) are nonzero at each depth \(1\le k\le H\). In particular one can take the very first depth simultaneously in the two rows. The cofactors, fixed before varying \(P\), may depend on \(H\).
* Choose any sufficiently large auxiliary prime \(p_0\). There are fixed squarefree \(M_a,M_c\) and one fixed \(N\ge1\) such that, for every study prime outside a finite set satisfying \(P\not\equiv\pm1\bmod p_0\), both differences are nonzero at **every** positive depth divisible by \(N\). The relative density of this set within the inert study ray is \(1-2/(p_0-1)\). One may use the same cofactors for both assertions by choosing \(p_0\) large enough for \(H\).
* For each prescribed \(P\equiv11\bmod12\) one can instead choose \(p_0,M_a,M_c,N\) after \(P\). Then the second assertion holds at that \(P\) in both rows. All statements keep the R199 vector and its two original old characters.

The distinction from the signed control theorem is essential. On this study ray R212 detects a zero of the original local derivative by congruences \(\Delta_{\lambda,k}(M;P)\equiv0\bmod P^{2k}\) for all unit cofactors \(M\) and all \(k\). Here we prove \(\Delta_{\lambda,k}(M;P)\ne0\) **in \(\mathbf Q\)**. The valuations at \(P\) of these nonzero rational numbers can still be at least \(2k\).

## Two fixed coefficient tests and integrality on Galois classes

Fix \(p_0>3\) large enough for R216, distinct from \(S\). For each row its proof gives a split Gaussian probe \(\ell_\lambda\equiv5\bmod12,\ \ell_\lambda\equiv1\bmod p_0\), an orientation over \(\ell_\lambda\), a homomorphism \(j_\lambda:\mathbf F_{\ell_\lambda}^\times\to\mathbf F_{p_0}\), and a squarefree integer \(M_\lambda\) prime to \(p_0\ell_\lambda S\) such that
\[
 C_\lambda=j_\lambda(U_\lambda(M_\lambda^2))\ne0.                                \tag{2}
\]
One can avoid a prescribed finite set of primes in \(M_\lambda\) and in the choice of the probe. The two rows may have different probes and cofactors. All factors evaluated at a probe are units at indices prime to it, since the rational norm of \(Q\) equals \(n^2-3z^2\) on the norm-\(n\) shell and \(3\) is nonsquare at the probe.

Use the characteristic-zero integral table of R211 obtained by lifting just the finite residue logarithm, with the true old vector at \(S\), as in R216. For good square indices its coefficient reduces to \(j_\lambda(U_\lambda(n))\) with the ideal normalization. The character-zero table has a finite expansion in normalized weight-two Hecke eigenvalues, with trivial central character and level prime to \(p_0\). This follows from the same definite Brandt module as in R211. The fixed primitive order-four type at 3 excludes norm-character constituents. At integers prime to the levels, old multiplicities simply give coefficients of the same newform; they are absorbed in the scalars. For this row write the expansion as \(\sum_i b_i a_n(f_i)\). Choose a common finite extension of \(\mathbf Q_{p_0}\) containing the coefficients of the two tables and the representations \(\rho_i\) of their newforms; denote its integers and maximal ideal by \(\mathcal O_0,\mathfrak m_0\). Give each \(\rho_i\) a stable lattice. Its determinant is the \(p_0\)-adic cyclotomic character, an arithmetic Frobenius at a good \(P\) having determinant \(P\). Individual \(b_i\) may have negative valuation.

For \(j\ge0\) define a continuous class function, suppressing the row from the \(i\)-indices, by
\[
 S_{\lambda,j}(g)=\sum_i b_i a_{M_\lambda^2}(f_i)
                         \operatorname{tr}\operatorname{Sym}^{2j}\rho_i(g).
                                                                                   \tag{3}
\]
Here \(S_{\lambda,0}\) is constant, integral and reduces to \(C_\lambda\). At every prime \(P\) away from the levels, \(p_0\) and \(M_\lambda\), the Euler recurrence and coprime multiplicativity identify (3) at \(\operatorname{Frob}_P\) with the actual lifted coefficient at \((M_\lambda P^j)^2\). Thus
\[
 S_{\lambda,j}(\operatorname{Frob}_P)\bmod\mathfrak m_0
             = j_\lambda(U_\lambda((M_\lambda P^j)^2)).                            \tag{4}
\]
All these Frobenius values are integral. Density of good Frobenius conjugacy classes, continuity and closedness of \(\mathcal O_0\) give integrality of (3) at **every** Galois element. The finite set of functions needed at any bounded set of depths is constant modulo \(\mathfrak m_0\) on sufficiently fine simultaneous conjugacy neighborhoods: one may reduce the lattices to a precision exceeding all the fixed denominators. None of this requires an integral Hecke eigenbasis.

For norm-one \(V,W\in K^\times\), direct subtraction gives
\[
 2i(\operatorname{Im} V-\operatorname{Im} W)=(V-W)(1+(VW)^{-1}).
\]
Thus equality of their imaginary parts requires either \(V=W\) or \(V=-W^{-1}\). The logarithm \(j_\lambda\) kills \(-1\), so the two equalities in characteristic zero would give respectively equality or negative equality of their probe readings. It suffices to avoid **both** signs at a probe. This observation needs no hypothesis on the leading unit of the original \(P\)-adic logarithm.

## The first depth and any prescribed initial range

Use the tame-inertia description at the auxiliary prime \(p_0\) in R214. We recall the hypotheses to specify precisely the simultaneous lift used here. Each \(f_i\) has weight two, trivial nebentype, and good level at \(p_0\); its residual constituents at inertia satisfy the finite-flat tame exponent bound \(0,1\) over the unramified base \(\mathbf Q_{p_0}\). This is Raynaud, *Schémas en groupes de type \((p,\ldots,p)\)*, Bull. Soc. Math. France 102 (1974), Th. 3.4.3 and Cor. 3.4.4, applied to the good reduction weight-two modular Jacobian, as in R214. With the determinant and the dimension two, the tame characters up to order are \(1,\omega\), or \(\omega_2,\omega_2^{p_0}\), where \(\omega_2\) is a level-two fundamental character and \(\omega=\omega_2^{p_0+1}\). This description allows residual reducibility and ramified coefficient fields.

In the product of the finitely many integral representations include the level-two fundamental tame quotient. The kernel in the image of inertia of its order-\(p_0^2-1\) quotient is pro-\(p_0\): after reduction in the individual representations it has unipotent image, and the lattice congruence kernels are pro-\(p_0\). A finite cyclic complement to this kernel exists by the coprime splitting theorem, or by compatible complements in its finite quotients. For \(s\in\mu_{p_0-1}\) choose an inertia element \(t(s)\) mapping to \(s\) in that complement, via the Teichmüller identification of the level-two quotient. In each characteristic-zero representation its eigenvalues are the unique prime-to-\(p_0\) lifts of the corresponding residual eigenvalues. Accordingly \(\rho_i(t(s))\) on the entire subgroup is diagonal with characters \(1,s^2\) in the first case and is the scalar \(s I\) in the second. The same choice works for both rows, all constituents and all \(s\).

Fix an actual complex conjugation \(c\in G_{\mathbf Q}\). Each \(\rho_i(c)\) has trace zero and determinant \(-1\), by oddness. Put \(Y=s^2\). In a basis diagonalizing the first tame action the diagonal entries of \(\rho_i(c)\) are \(x_i,-x_i\); for the scalar case put \(x_i=0\). Thus
\[
 \operatorname{tr}\rho_i(c\,t(s))=x_i(1-Y),\qquad
 \det\rho_i(c\,t(s))=-Y.                                                          \tag{5}
\]
No commutation between \(c\) and the local tame group is asserted. In particular the symmetric square trace equals \(Y+x_i^2(1-Y)^2\). The first-depth polynomial from (3) is
\[
  R_{\lambda,1}(Y)=S_{\lambda,0}Y+B_\lambda(1-Y)^2,\qquad
  B_\lambda=\sum_i b_i a_{M_\lambda^2}(f_i)x_i^2.                                 \tag{6}
\]
Its three coefficients are integral as soon as there are three distinct squares modulo \(p_0\): at their Teichmüller lifts the values (3) are integral, and their Vandermonde determinant is a unit. This justifies differentiating the reduced polynomial even though the individual terms in \(B_\lambda\) came from a spectral expansion with denominators.

At depth \(j\), the even symmetric-power trace is the coefficient of \(Z^{2j}\) in
\[
              (1-x_i(1-Y)Z-YZ^2)^{-1}.
\]
Its degree in \(Y\) is at most \(2j\) and its difference from \(Y^j\) is divisible by \((1-Y)^2\): in the even coefficient every term involving the trace involves it at least twice. Thus (3) on \(c\,t(s)\) is the value of a polynomial \(R_{\lambda,j}(Y)\) with
\[
 \deg R_{\lambda,j}\le 2j,\qquad R_{\lambda,j}(1)=S_{\lambda,0},\quad
 R'_{\lambda,j}(1)=j S_{\lambda,0}.                                               \tag{7}
\]
If \((p_0-1)/2>2H\), the corresponding \(2j+1\) distinct square residues give integral coefficients by the same Vandermonde argument for all \(j\le H\). At \(Y=1\) the difference \(R_{\lambda,j}-R_{\lambda,j-1}\) has derivative \(C_\lambda\) after reduction, whereas the sum \(R_{\lambda,j}+R_{\lambda,j-1}\) has value \(2C_\lambda\ne0\). Neither polynomial is zero over the residue field. For the two signs, both rows and \(1\le j\le H\), their roots exclude at most \(8\sum_{j=1}^{H}j=4H(H+1)\) square residues. Choose \((p_0-1)/2>4H(H+1)\) as well as the fixed R216 exclusions; one may also avoid \(Y=\pm1\) by enlarging this bound by two. Choose one allowed \(Y\) and its \(s\).

The inertia element fixes \(\mathbf Q(\mu_{12})\), so \(c\,t(s)\) acts on it by inversion. By (3), (6)–(7) and Chebotarev a positive-density set of good primes \(P\equiv11\bmod12\) has all the same reduced comparisons, in both rows, as this one element. Formula (4) and the two-sign observation prove (1) is nonzero over \(\mathbf Q\) at every depth \(1,\ldots,H\) on that set. If \(Y=\pm1\) were also excluded, then \(\det(c\,t(s))\equiv-Y\not\equiv\pm1\bmod p_0\). Imposing this determinant congruence on the same finite quotient simultaneously puts every one of these primes in the set of the next assertion.

## A uniform progression of depths at almost all inert residue classes

There is a shorter argument at an unbounded set of depths. It uses the characteristic polynomial over the *auxiliary* \(p_0\)-adic lattice at primes \(P\ne p_0\). Take \(d\ge1\) such that \(\mathfrak m_0^d b_i a_{M_\lambda^2}(f_i)\subset\mathfrak m_0\) for all constituents in both rows. For an integral trace \(t\) and unit determinant \(u\) the companion matrix of
\[
 H_0=1,\quad H_1=t,\quad H_{n+1}=tH_n-uH_{n-1}
\]
is invertible over \(\mathcal O_0/\mathfrak m_0^d\). The negative extension has \(H_{-1}=0,\ H_{-2}=-u^{-1}\). For \(n\ge0\), \(H_n=\operatorname{tr}\operatorname{Sym}^n A\) if \(t=\operatorname{tr}A,\ u=\det A\). Choose \(N\) so that every invertible two-by-two matrix over this one finite ring has order dividing \(2N\), for example take the order of its full general linear group. For every good \(P\ne p_0\), every constituent, and each positive \(k\equiv0\bmod N\) we get
\[
 H_{2k}\equiv1,\qquad H_{2k-2}\equiv-P^{-1}\pmod{\mathfrak m_0^d}. 
\]
Substitute in (3)–(4). The two actual readings are respectively \(C_\lambda\) and \(-P^{-1}C_\lambda\) modulo \(\mathfrak m_0\), at every such \(k\). They are unequal up to either sign whenever \(P\not\equiv\pm1\bmod p_0\). This proves the second assertion, with its relative density given by the Chinese remainder theorem and Dirichlet's theorem. Finally, for a prescribed inert \(P\) take \(p_0\nmid P(P^2-1)\) large and use R216 with \(P\) excluded from the probes and cofactors. The same finite companion argument gives the last assertion.

All detector coefficients use \(p_0\), the tame comparisons use the good representations at \(p_0\), and the inverses \(P^{-1}\) in the depth argument are units there. At the study place \(P\) the same companion determinant is a nonunit and the Gaussian product is being tested by its principal-unit precision. The proofs above supply rational nonvanishing while leaving that study-place precision open.

## Root verification of the two different prime roles

The root read the complete proof and fetched the exact UTF-8 blob 8af58b3b0996ddc4cc515cd3c279c8a7744f00d4 (13056 bytes). The coefficients are those of the original ideal product of R212, and the squarefree cofactors come from R216 without changing either old row.

In the bounded-depth argument the same tame complement is used across both complete spectral packets. Complex conjugation need not normalize its diagonalizing basis: only its trace and determinant enter. The even symmetric-power polynomial is \(Y^j\) modulo \((1-Y)^2\). Integrality is recovered for the whole polynomial from its values at distinct Teichmüller squares and a unit Vandermonde determinant; it is not imposed on separate spectral coefficients. At \(Y=1\) the difference of consecutive depths has derivative \(C_\lambda\), and their sum has value \(2C_\lambda\). The root count therefore excludes both possible norm-one solutions having the same rational imaginary part.

In the unbounded-depth argument one common finite coefficient ring pays all spectral denominators for both rows. The companion matrices are invertible at the auxiliary coefficient prime \(p_0\); one common finite group exponent works for every good study prime \(P\). The negative extension \(H_{-2}=-P^{-1}\) was checked in the same recursion. It gives the two genuine probe readings \(C_\lambda\) and \(-P^{-1}C_\lambda\), at every positive multiple of the common depth \(N\), with the cofactors fixed before \(P\) varies.

The relative density \(1-2/(p_0-1)\) is within the ray \(P\equiv11\pmod{12}\), and it refers to rational nonzero differences only. At the study prime itself, \(P\) is the nonunit determinant, so the finite-invertible-matrix argument cannot be reused with \(p_0=P\). No bound \(v_P(\Delta)<2k\), and hence no new whole-primary certificate, has been obtained from this theorem. The original R212 cofactor relation remains intact.
